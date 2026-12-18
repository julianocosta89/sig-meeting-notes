SIG: Kubernetes Operator SIG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Israel Blancas 00:00:11 Hey, how are you doing?
Mikołaj Świątek (Elasticsearch B.V.) 00:00:14 I… I'm tired.
Israel Blancas 00:00:18 Well, The end is ending. The year is ending, right? So at least we're gonna get some vacation or something for risk.
Mikołaj Świątek (Elasticsearch B.V.) 00:00:28 Look what happened. I, like, lowered in my seat and then zoom auto-adjusted, so…
Israel Blancas 00:00:34 Oh, yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:00:35 I'm still fully in frame. I was trying to escape the camera, but… And now you can't see my face. I'm gonna wait until the AI… Understands. Okay, there we go.
Ervin Wallin 00:00:54 Hello.
Andy Keller 00:01:07 Hello?
Mikołaj Świątek (Elasticsearch B.V.) 00:01:09 Hmm.
Ishwar Kanse 00:01:09 So…
Mikołaj Świątek (Elasticsearch B.V.) 00:01:17 I know Pavol's gonna be here, so I'm gonna wait until, like, 2… 2 or 3 minutes until he comes back, especially since… Okay, there we go, since his item is the only item.
Pavol Loffay (Red Hat LLC) 00:01:33 Oh, hi everyone.
Mikołaj Świątek (Elasticsearch B.V.) 00:01:39 You don't know if Bene is gonna be here, Pavol?
Pavol Loffay (Red Hat LLC) 00:01:42 I… don't know, but I don't think so.
Mikołaj Świątek (Elasticsearch B.V.) 00:01:47 In that case, I think we can just get started. Before we actually get started, I wanted to welcome Ishwar as a new approver in the Operator project.
Ishwar Kanse 00:01:58 Thank you.
Mikołaj Świątek (Elasticsearch B.V.) 00:02:00 It's good to have you here, some of the best contributions ever. Like, our original instrumentation and two-end tests were contributed by you, and that was one of the biggest Improvements we ever have.
To be honest.
Ishwar Kanse 00:02:16 Yeah, I mean, there's still, like, room for improvements, but yeah, thank you very much.
Mikołaj Świątek (Elasticsearch B.V.) 00:02:22 Good to have you here.
Wow, this is a big meeting this time. All right, let's get to it. Like, people, if you've arrived here to talk about specific topics, you know, there is the agenda doc, I can actually… put this in chat. And we can add stuff here. We have one topic right now, and it's going to be a contentious one, so we'll probably have time to add more in here.
As we go.
Right.
Pavol, you wanna take it?
Pavol Loffay (Red Hat LLC) 00:02:55 Yeah, okay, so the stage is mine. So, I think it's a very simple request, what we have, Essentially, we want to perform authorization when injecting collector or instrumentation across namespaces, because right now.
In, multi-tenant clusters. Someone can define their collector or instrumentation.
They can put their token, which shouldn't be there, but it can be there. It should be in the secret, but someone might kind of hardcode it in the CR.
They can put there as well… Additional containers with their, with their image.
And then a tenant B that doesn't have access to the namespace where the original collector and instrumentation is created.
can essentially inject it into their own namespace, and… this… is a security concern, essentially. So, this tenant B will get access to The entire collector spec, that can presumably have the secret, or they can run some container or some image from the tenant A.
And so… We want to solve it by doing the subject access review.
on the… in the pot mutation webhook.
To check if this… If the service account of the pot that is injecting the collector instrumentation has access to that resource.
We, as well, discussed, the… another solution.
Which is… Using the label selector on the… on the collector or instrumentation CR, But… there is a possibility that Tenant A will set the label selector to match all the namespaces, and then… Tenant B will still be able to… To inject the collector.
the way… okay, and the… the PR is in the… in the agenda, but… essentially, the way we're solving it is an additional… it's like a new features enhancement, in the CR, there is a field to… to enable the authorization, by default is open, which means the current behavior is preserved, and users can flip it to… I think it's called authorized.
And then the SAR will perform the check in the injection.
Mikołaj Świątek (Elasticsearch B.V.) 00:06:08 Okay, so I actually, like, my first… my first kind of thought… I didn't really put this under the pull request, but my first thought about all this is really that we should… explicitly say in the documentation that putting secrets inside, like, sidecar collectors or instrumentations is just a bad idea. Like, you should just not, regardless of what you think, like, you're… the actual boundary, security boundary model is in your cluster, you should just, like, send it to a gateway collector without any secrets, and your gateway collector should be in charge of, like, making… and you can, you can, if you really want to, you can control things using, like, a network policy, or have whatever, a, you know, some kind of network layer encryption or something to do that. Like, either way, like, putting secrets in instrumentations and these sidecars is never going to be a good idea, because, like, no matter what you do, whoever is allowed to inject it will always have access to them. Like, realistically, there's no other way this can work.
With sidecar injection, anyway. So, that's one thing that I think we should just put in our documentation, and And warn that, that we don't recommend doing this, just architecturally.
The other bit is, like, I kind of… get why you want to use Airbac for this, because Airbac is kind of, on the face of it, the obvious, you know, that's what it's intended for, or authorization.
But specifically with the Subject Access Review API, it kind of, like, it makes the Operator act as this weird proxy, or the error back.
Right? Because it's not actually the… it's not actually the control plane checking it, right? We are checking it. We are acting as a special airback proxy to make it work.
And I am… Not convinced we're not going to get, like, a bunch of problems about… with this, because of the fact that you're just introducing a… just a synchronous call to the API server inside the injection webhook. And that has historically not worked well for us. And SAR in particular, is not very fast, because authorization in Kubernetes is just not super fast in general.
So, I think there's gonna be scalability.
problems with it, because you have to do the check all the time. There's not really any way you can realistically cache it locally.
Whereas the… The selector approach.
It's nice because it's fast and really obvious and standard.
You can… you can… if you have the workload in one hand and the instrumentation or collector in the other hand, it's just, like, a complete pure check that you run.
In that respect. So… So I think it's better in that… in that sense.
And the argument that somebody can set it wrong doesn't appeal to me, it doesn't, like, speak to me in the same sense that it feels like saying somebody can disable HTTPS during the collector or whatever.
Yeah, sure they can, right? It's their thing.
So that's kind of where I stand. I'm not super opposed to the current feature, but I'm kind of… I feel like it's gonna duplicate something else that we're going to merge.
Soon-ish, or eventually, anyway. Because we want the, like, what we're calling the… Rules-based selection engine.
for… at least for instrumentations, and probably for sidecar collectors, too, anyway, right? We want to have that. Even if it's not for security reasons, we want it just for, like, selection reasons. There's… we have, like, we have had, like, several asks.
firm, from, like… users who want to centrally control the instrument, they don't want each workload owner to be able to put a… to have to put the annotation on their thing, what they want instead is to centrally say, we are instrumenting that, you know, and you don't have… you don't have a say in it. So in some sense, it's a different… they have a different use case than this one, but the mechanism is usable.
just as well, right? You just say, these are the things that were going to work. And in my mind, this is like… similar to what Prometheus Operator does, where… You can create a service monitor, but someone else who's running an actual Prometheus gets to decide whether they want your service monitor or not.
It's not exactly the same thing, but it's, like, close enough.
Pavol Loffay (Red Hat LLC) 00:10:57 I think I should dissect your, what you mentioned. The… I think the mechanism of selecting what gets injecting… is… is one kind of feature, and the second feature is, like, the authorization on it. Like, those are not mutually exclusive, right? Like, we can still have the label selector to decide what will get injected, and at the same time, around the authorization on it.
I was looking at Prometheus… Operator, and I don't think it has… the, The same vulnerability that someone can get Kind of access to… to resources from…
Mikołaj Świątek (Elasticsearch B.V.) 00:11:51 Oh, they do, they absolutely do. They even have a special… like, not specifically this one, but they have a vulnerability where the service monitor owner can get access to files on disk inside Prometheus.
and there's, like, a specific setting to, like, disable that, and it disables a bunch of features, because there's no other way to make it work. So, like…
Pavol Loffay (Red Hat LLC) 00:12:15 Do you have a link for it, please?
Mikołaj Świątek (Elasticsearch B.V.) 00:12:17 We have… we even have this, we even have this implemented on our side as a specific field, because It's not exactly tenants, although it does come up in, like, if you have a multi-cluster tenant when you want to offer service monitors as, like, a service that you, you know, give.
to your tenants, then you do run into this problem. Let me quickly find it. It's, like, called Deny… Jacob, do you remember it? Deny FS access through SNs, I think that's what it's called.
Jacob Aronoff 00:12:49 Yes, that's exactly right.
Mikołaj Świątek (Elasticsearch B.V.) 00:12:53 And we have another advisor about this, and posted anyway, because, like, people just love this setting.
Pavol Loffay (Red Hat LLC) 00:13:05 Anyway, so I think… if I could even comment on it, I would need some time to… to dig deeper. But essentially, what I'm trying to say is the label selectors will not solve the vulnerability.
As it is proposed on the project.
Mikołaj Świątek (Elasticsearch B.V.) 00:13:22 I disagree, it will, like, how does it not solve? You set it to, like, only run in your namespace, and you're done.
Pavol Loffay (Red Hat LLC) 00:13:30 Okay, but what if someone puts the label selector to match all the namespaces?
Mikołaj Świątek (Elasticsearch B.V.) 00:13:35 What if someone disables the feature that you're adding? It's the same thing.
Like, if they have control over the instrumentation.
Pavol Loffay (Red Hat LLC) 00:13:48 Yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:13:48 collector, they can disable it. It's like, you're not going to stop them, unless you add a feature where you say at the operator level, in config, this is forced, right? That's not really what you're doing right now, right? That's not really… that's not really what you want to do.
is…
Jacob Aronoff 00:14:04 So, we could do a mix, no? Where you have the selector, and then you just check that you have permissions to work on the namespace that you are, doing the work on, right? Where… The selector is just for, You know, mechanically, it's so that the operator's webhook gets Only the payloads that match that selector.
Right. And so, if we did a check during that process for the subject access review to ensure that the thing that we are going to inject, we have permission to do so, I think that should also be sufficient for both cases, right?
Mikołaj Świątek (Elasticsearch B.V.) 00:14:47 I'm fine… I'm fine having it as, like, an option, but like I said, I think people who actually enable it are gonna have a bad time. Like, I think it's the footgun, which is my, like, main problem with it. It's, like, quite… It's not that straightforward to understand how you should configure it, because the way you configure it, essentially, is that you, as the resource owner.
create a role in your namespace, where you allow access to, like, whatever, you know, your instrumentation resource, and then you start creating role bindings per service account in other namespaces, which allows them to actually get to you. Like, this is like a… kind of somewhat indirect chain of things that is not… doesn't really match that well how you do things in Kubernetes, normally. So it's a bunch of effort. And I also, again, I think that we're going to have some issues filed about this, saying that somebody enabled this in, like, a big cluster with a lot of… with a lot of movement, and it just, like, DDoSed their control plane, or… or something, or, like, they… they have a long queue backed up of blocked admissions.
Because you have to do an SAR check on each admission. Like, we're already… we already had issues posted about the webhook as it exists right now, and the only thing the webhook does synchronously right now is, like, it fetches deployment or something, I think, right?
Pavol Loffay (Red Hat LLC) 00:16:20 Yeah, but the SAR is performed only after the acknowledgement that injection should happen.
The problem we have right now that it caches all the, like, all the pods go through the webhook.
Mikołaj Świątek (Elasticsearch B.V.) 00:16:32 it's… it's not even… it's not even just that. It's also… because we drop it before… because generally speaking, we… we drop the request before we do any I.O, like, before we do it, but we also later do, like, a request to the API server, which is unnecessary, but it's, like, a breaking change to remove it. That's beside the point, but… I am very reluctant to do things which put, like, synchronous requests to the control plane in this kind of, like, hot path of injection.
okay-ish if it's disabled by default, and we have a better mechanism for it. I think, in general, I would… if you ask me what I would… suggest users do, then I would tell them, here we added a selector you can set, if you should… you can set it to just your namespace, or just the namespaces that you want, and you're going to be largely okay doing that. If you want to do something more elaborate, like, if you want to specifically grant access to specific to specific service accounts outside the namespace you're in, but not to others, then you can enable this feature and do it, but be aware that there are certain downsides to working this way. Like, that's… That's a… an approach I would be okay with. I would… I'm not… I'm just not okay recommending this as, like, for anyone who wants to limit… cross-namespace injection, essentially. I don't think this is, like, a… robust mechanism to do that. Like, it's more like an escape hatch for someone who really wants this to have this specific effect. That's like… my view.
Pavol Loffay (Red Hat LLC) 00:18:23 Yeah, I think regarding the enforcement of the fields, we could have the… the option as a flag on the operator, so the cluster admin, when they… When they deploy it, they would set it, like, as a… as an enforcement on the CR to have always the authorization.
Right now, there is only, like, what is the default value? A flag for the default value.
Right, but we could kind of extend it for… For what's… what value can actually be.
Mikołaj Świątek (Elasticsearch B.V.) 00:18:55 That, that, that, like, in my view, that makes it more… adding that flag justifies it more, because doing the same thing with selectors is… I think, not very viable or difficult. Like, it's… I guess, technically, you could have a flag that defaults the selector to, like, only your own namespace or something, forcefully, but… I don't know, that doesn't make a lot of sense with selectors, because a selector is just not just a yes-no setting, right? A selector is, like, a structure that you set to something more elaborate, potentially.
Jacob, what do you think? As me and Pavol are arguing, you have to…
Jacob Aronoff 00:19:42 That was…
Mikołaj Świątek (Elasticsearch B.V.) 00:19:42 You have to… you have to… you have to decide. Your vote is decided.
Jacob Aronoff 00:19:45 I have to decide. I think that this should… I think that this should be opt-in, and we should just do it We should still go for the selector path, which is just the more efficient path.
Entirely, like, Mikola, part of the reason that… I think part of your concern for doing this automatically right now Around performance, I think, is super valid.
Where this will definitely hinder performance, given the amount of webhook requests we get today, right?
And so doing, like, a SAR for each of those would be absurd, and would, like, maybe even take down a cluster.
Pavol Loffay (Red Hat LLC) 00:20:23 I don't think that's the case, because this is gonna happen only For the pods that have the annotation.
The issue we do have right now.
Jacob Aronoff 00:20:34 But probably, we need to… we still need to get all of the requests, no?
Pavol Loffay (Red Hat LLC) 00:20:40 No. I mean, we check the SAR, okay, I want to inject this part, and I'll check.
the SAR.
Mikołaj Świątek (Elasticsearch B.V.) 00:20:48 You can have.
Pavol Loffay (Red Hat LLC) 00:20:49 It's a sticker story.
Mikołaj Świątek (Elasticsearch B.V.) 00:20:50 So you want to inject the pod everywhere. That's the problem.
Pavol Loffay (Red Hat LLC) 00:20:53 Is this a realistic case?
Mikołaj Świątek (Elasticsearch B.V.) 00:20:55 We have, we have, like, the… the dash zero people keep championing that, inject everything all the time, instrument everything in the cluster all the time, everywhere, you know? I also find this weird, but apparently there's tons of people who want to do these kinds of things, you know? That's part of the… that's actually part of the… sorry, I just want to finish, okay? I just want to say this is part of the… this is part of the motivation, because people behind the rules-based selection approach. It's so you can say, instrument everything without having to add an annotation to everything. Like, that's a large part why they want to do it.
Pavol Loffay (Red Hat LLC) 00:21:29 I get it, but, like, To me, the questions about performance are valid, but at the same time.
If you haven't proved otherwise, it's like a speculation, and… we don't know what the performance impact will be. At the same time, we as well worked on making the webhook HA, so you can scale it independently.
So if it becomes issue, you could have multiple replicas of the book.
Mikołaj Świątek (Elasticsearch B.V.) 00:21:55 Unless the API server is your bottleneck, then you can't. Are you making the argument that we shouldn't merge this pull request until you measure the performance? It sounds like it.
Pavol Loffay (Red Hat LLC) 00:22:09 We could, we could look… no, I'm saying you shouldn't… I'm saying something opposite, on your end, but anyways.
I think it's something we should again.
Jacob Aronoff 00:22:20 I think we should measure the performance regardless of the implement… like, regardless of the user experience, we should definitely measure the performance impact of this.
I think that adding this in as a, like, feature gate that we make stable is one option, where we started with disabled by default.
Then we also add in a… we can do disable by default, have that run through, for… have that run enabled, Pavol in the cluster that you are working on, ensure that there's actually no performance concern here.
And then we add in a separate flag to… Enable this explicitly for people.
And then… no, what's the right way to do this? I just don't know that we should do this by default for everybody.
Mikołaj Świątek (Elasticsearch B.V.) 00:23:09 I don't know.
Pavol Loffay (Red Hat LLC) 00:23:10 No, this is the… this is the case, like, already, we don't want to have this enabled by default.
Jacob Aronoff 00:23:17 Yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:23:18 I am willing to hear you out, in the sense that, like, I am willing to, in the future, I don't know, half a year from now or something, I'm willing to hear out a proposal for adding a feature gate that changes the default.
But it should stay an option. To me, it's saying it's a feature gauge means eventually this should be always on and impossible to change, which I don't think should ever be the case.
Jacob Aronoff 00:23:43 Yo.
Mikołaj Świątek (Elasticsearch B.V.) 00:23:43 always be.
Jacob Aronoff 00:23:44 Yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:23:44 to disable this, this feature if someone wants to. Maybe it should be enabled in the future by default, I don't know, right now.
Pavol Loffay (Red Hat LLC) 00:23:52 It's… I think it should be an optional feature. Someone wants to enable it on the operator in multi-zone clusters with, kind of, high security concerns. This is how it's positioned right now in the PR. What I think we should put there is the enforcement of the value.
Mikołaj Świątek (Elasticsearch B.V.) 00:24:11 And we should… and there should be documentation. I don't think you have, like, documentation for it right now, but there should be, like, a section somewhere saying… You can, you know, in the security… security.md.
Jacob Aronoff 00:24:23 Yeah, and the Security MD. Yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:24:25 which explains, like, A, how to use it, as, like, because right now, I don't think it explains itself that well. You have to read how the… read the PR description to understand what it does, so there should be, like, a way. You enable this.
And then, if you want someone to be able to inject your thing, then you need to do these things with the airbag primitives, right?
Pavol Loffay (Red Hat LLC) 00:24:46 I think you should document the airbag explicitly, it's not there at the moment.
Mikołaj Świątek (Elasticsearch B.V.) 00:24:50 Yeah, okay. In that case, in that sense, okay, so I'm fine, then.
Jacob Aronoff 00:24:54 I think that's good. I think that, before we do… so, I guess the two things that we need more for the PR, documentation, and then some amount of, performance.
Review, as well.
I think with those two things, it would be… good. I also do want us to do the selector still, though. I think that that still is pretty vital to this.
Yeah. Sorry.
Mikołaj Świątek (Elasticsearch B.V.) 00:25:21 I think… I think you should be able… I think you should be able to try this, at least, like, even in, like, a kind cluster, I think you should be able to just… You know, send a mass of sent a mass of, like, pod creation events or something, and see what happens to the API server, or what happens to the latency if you do that. Just, like, this kind of simple test to see.
To see how it behaves. So at least we have, like, some notion of, you know, at… you know, don't enable this if you're, like, a thousand requests per second on the webcook or something. Yeah.
Part of the problem with webhooks is also, right, a lot of the time, the traffic is very bursty on them, right? You often create lots of stuff.
At the same time. So… so it's not like it's… it's a sustained thing, it's more like you have these, like, bursts, and… and, like, you don't want your burst to… to overwhelm the API server, ideally. Like, it's better to… It's better for you to wait for admission on your pod than to make the whole cluster unstable, generally speaking, right?
Pavol Loffay (Red Hat LLC) 00:26:37 Okay, I will update the PR with the docs and the Air Force, like, hard enforcement of the value instead of, like, defaulting.
And we'll look at the pair of tests.
Jacob Aronoff 00:26:55 Yeah, that sounds like a plan, Pavol. Thank you. These security things have been very, frustrating.
Yeah.
So, so thanks for being on it.
do we fill those in?
Pavol Loffay (Red Hat LLC) 00:27:14 We got reported this issue a couple times already, internally, that this is not okay to have it open like it is right now.
Jacob Aronoff 00:27:21 Hmm.
Do we wanna… is there any more discussion on that, or should we move on?
Mikołaj Świątek (Elasticsearch B.V.) 00:27:32 I just want to register that I think that, in general, having any kind of Like, it kind of… the feature kind of exists so you can do cross-namespace injections, so… so it's… So it's a little bit weird. Like, I understand why someone would want to restrict it, but I don't think, like, it should really be restricted by default.
at any point, or if we ever get to a point where we want to restrict it by default, I'm wondering if you just say, there's no cross-namespace injection. You know, if you want to inject, you can create an instrumentation resource in every single namespace on your own, right?
That sucks, but it, like, I don't know if it sucks more or less than having to do this, like, air back stuff in every single… for every single application that you want to instrument, right?
Jacob Aronoff 00:28:25 Yeah, I mean, I think that in the world where we do that… I mean, in the world that we have, selectors, we could probably require an instrumentation in each namespace to do that.
But… I don't know. That also sounds less than ideal. I wish that there was, like, better guidance on, like, the API design for how we should be doing this. It feels like all of the options are, like.
Have… there's so many trade-offs with each option.
So…
Mikołaj Świątek (Elasticsearch B.V.) 00:29:01 Maybe instrumentation should be, like, you know.
cluster-wide object, and not namespace, but then you run into the problems that you want to attach namespaced stuff to them, right? And you can't. Yeah.
Yeah. So it's like… I don't know that there's, like, a good way. Originally, I think these are namespace objects to begin with, because that's just more convenient.
I wonder if we would get these issues if… If it was not a namespaced object.
Like, go on.
Jacob Aronoff 00:29:31 We would get the reverse of these problems, where somebody would say, I want to make this cluster, Cluster instrumentation object, not target this one instrumentation that's cross, you know, that's in a name… a restricted namespace for this tenant.
And I'm like, how do you do that?
Mikołaj Świątek (Elasticsearch B.V.) 00:29:47 Maybe we should consider a cluster instrumentation resource separately.
I don't know, like, maybe I'll play around with it. I'll ask a really smart AI to tell me, like, to, like, build me a prototype and see what kind of problems it actually runs into.
Jacob Aronoff 00:30:05 Well, I think before we do that, we should just get the injector PR, the draft PR that you have into… into, like, mergable… state, so that we can, get that done. And then my… Injector group will be a lot happier. Stop asking me.
Pavol Loffay (Red Hat LLC) 00:30:23 Since we're already speaking about instrumentation, I have the PR that adds the declarative config, if someone could take a look.
Mikołaj Świątek (Elasticsearch B.V.) 00:30:32 I reckon.
Jacob Aronoff 00:30:33 Yes, I will also review this.
Mikołaj Świątek (Elasticsearch B.V.) 00:30:35 I did review it.
Pavol Loffay (Red Hat LLC) 00:30:37 How did you already?
Mikołaj Świątek (Elasticsearch B.V.) 00:30:38 Yeah?
I can ask my questions now, maybe, since it was mostly questions, but, like, my main question was that a… How did you… do you have some process for generating the… Those structs that implement this.
and be… is it possible for us to import some stuff from the Go SDK, which essentially does the same thing, right? Because there's a spec, the spec is a JSON schema for this, and then the Go instrumentation not the contribute one, the actual base SDK one has the same need, right? Because they also have to implement the stack, so they also have to load those configurations, right? And they have a bunch of… public structs for it. I was wondering if it's possible for us to… to do it.
And the other question I had was that it's… is this extension stuff that we're doing actually necessary? And why is it necessary?
If you don't want to answer now, or you don't remember, that's okay too, but…
Pavol Loffay (Red Hat LLC) 00:31:50 Yeah, I think, I think that's a very valid question.
I'm not sure… I… it's… it was not, like, I don't have any tool that generates it, it was, like, with AI, created pretty much the, the struct. I'm not sure if we can directly consume it from their code, and then put it as, like, a CRD API.
Mikołaj Świątek (Elasticsearch B.V.) 00:32:10 Yeah, it's like the same problem as always, right? They might evolve it in a different way than we do.
Pavol Loffay (Red Hat LLC) 00:32:16 Yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:32:16 Then we want to.
Pavol Loffay (Red Hat LLC) 00:32:18 But I can take a look at how we could kind of automate the… The creation of the structs from the… from the schema, I think that it would be helpful in the long run.
It depends how long it changes. I don't know what is, like, their velocity of adding the features to the…
Mikołaj Świątek (Elasticsearch B.V.) 00:32:38 I don't know, but it would be nice, and the Go SDK had to figure it out, had to do the same thing, so maybe they already have it figured out, and we can just steal their… steal their automation.
Pavol Loffay (Red Hat LLC) 00:32:49 And for the… extensions. I just wanted to have it complete, so I thought it's… they're like… some of the fields are stable, and some of the fields are not stable, and those are in the extension. That's why it's there.
Mikołaj Świątek (Elasticsearch B.V.) 00:33:05 Yeah, I was mostly curious about whether this, like, extensions field is something that is required by anything, or is it, like, our own invention?
Pavol Loffay (Red Hat LLC) 00:33:14 It's our own invention.
Mikołaj Świątek (Elasticsearch B.V.) 00:33:16 Okay.
Pavol Loffay (Red Hat LLC) 00:33:17 To be able to get the unstable fields from the schema.
Mikołaj Świątek (Elasticsearch B.V.) 00:33:20 Yeah, so basically the… because the idea there is kind of something like… There's some set of fields which are part of the struct, right? And those go into the struct, and the rest of them, which aren't part of the struct, go into extensions, right?
Pavol Loffay (Red Hat LLC) 00:33:36 Yep.
Because we… I think… My intention was that the unstable fields we shouldn't put into the struct.
Because they may change.
Mikołaj Świątek (Elasticsearch B.V.) 00:33:49 Yeah, I agree. My main… my main kind of, like, I guess I don't really know this, but my understanding was that it was, like, the distribution Field, which was specifically for this stuff.
or at least I looked at the Go SDK version of this, and they don't have anything like that. Like, they don't really allow anything experimental, they just have the distribution field, and that distribution field is, you know, freeform, so it's, like, just a map.
With some stuff, so you can put whatever you want in there.
So I'm wondering if this, this, like, This idea of… Having fields in there which are not mapped is really something we have to care about, necessarily.
Like, my view was also something like… In this field, in this specific, you know, structured… structured declarative config field, we just accept things as the spec says are there.
And… If you want to, as a user, you can also put this in as, like, a raw text field, and then you can put whatever you want, and it's up to you to ensure that it's correct for whatever, you know, image or artifact that you're using.
And then that second field, which would be, like, you know, declarative config raw, or whatever we want to call it, that would be the escape hatch, whereas the structured one would be just the stable bits.
Like, maybe that's easier, because I started reading this code, this code, and I was, like, not very happy with all of the custom unmarshalling. Like, I think I'm traumatized, and whenever I see a custom unmarshalled method in Golang, I just, like, don't… I don't want to do it. There's been so many weird bugs we've had over the years by trying to do that stuff, so I don't trust it.
Basically.
Pavol Loffay (Red Hat LLC) 00:35:48 Yeah, I think… I think that's a… that's a great point.
Regarding the Go, I… like, maybe they need to support the fields, what they support in Go, and our situations may be a bit different, because we need to support all of the languages, so we're, like, some percent, like, yeah.
Mikołaj Świątek (Elasticsearch B.V.) 00:36:05 Amanda?
Pavol Loffay (Red Hat LLC) 00:36:07 But, yeah, maybe… If someone wants to use unstable fields, they… Kutz… Set the, kind of.
untyped config in a different field in the CR.
Although, I think it's a question of, like, user experience as well.
Like, if… then there won't be any… any validation at all, right?
Which…
Mikołaj Świątek (Elasticsearch B.V.) 00:36:33 With this case.
Pavol Loffay (Red Hat LLC) 00:36:34 At least it's at least the validation for stable fields is there.
Mikołaj Świątek (Elasticsearch B.V.) 00:36:38 There won't be validation at, like, the… at the CRD level, as in the CRD doesn't force their config to be structurally correct, right? But they would still have validation in the sense that we would actually load it.
Right? In, like, a validation webhook, and, and track If it can be loaded into the struct, which is, like… Or rather, we can validate it with the JSON schema.
Right, that's something we can do without really worrying about anything else.
I don't know, like, I just… I think… I think there would be… I think there would be… this would be a problem in one case. It would be a problem when… if there's, like, some unstable field that people really, really want.
And it's really popular, and everybody wants to set it, but it's not in the base spec yet, and in that case, we're going to force everyone to use the… unstructured part of the spec, which would be a pay.
Right, for them. I think that's, like, the risk of the alternative.
Approach.
Pavol Loffay (Red Hat LLC) 00:37:46 Like, it's…
Mikołaj Świątek (Elasticsearch B.V.) 00:37:47 It forces them to give up all of the validation just to use a single field.
Pavol Loffay (Red Hat LLC) 00:37:52 I think what we can say is, regardless of this, we can already do the validation against the schema in the webhook.
Mikołaj Świątek (Elasticsearch B.V.) 00:37:59 Yeah, we can. Unlike the hotel, unlike the hotel collector, right, configuration, which you can only validate up to a certain point, in this case, there's just a spec, and you can just run the validation against the spec and get some outcome, right?
Pavol Loffay (Red Hat LLC) 00:38:15 And so… the difference between the structured and unstructured field is then only about, like, documenting the fields in the CRD, essentially.
Mikołaj Świątek (Elasticsearch B.V.) 00:38:27 I mean… The unstructured field is, like… I thought it would be, like, a… Make a text field.
Essentially, like a string.
So… you would put literally whatever you want.
In there. I guess, as an alternative, it could be, like, a map.
that I kind of don't like putting untyped maps in CRDs, that also…
Pavol Loffay (Red Hat LLC) 00:38:52 Yes, well, let's talk about the user experience. Like, they… there won't be documentation in the CRD, what fields are, but we still would get the validation.
Mikołaj Świątek (Elasticsearch B.V.) 00:39:02 Yes.
Pavol Loffay (Red Hat LLC) 00:39:04 So, is there any… is there any benefit for us to do… the structured fields.
Mikołaj Świątek (Elasticsearch B.V.) 00:39:12 Mmm, well, for us, no. For users, like… the benefit is that they actually… like, it's impossible for them to write an incorrect config at the CRD level, essentially.
Right? They don't have the ability to… to… to, like, have incorrect spacing in their YAML or JSON or whatever, right? Which is a problem. And it's just… it's just nicer to write these things, right? The reason we used from… we moved from that for the collector to a more structured format is that it's just… nicer to work with than, like, a blob of text. Blobs of text kind of… kind of also suck, and which is why I would, like.
Like, this kind of split makes sense to me. If… if the blob of text, if the raw version is really just a, escape hatch, or would you really need it, but the vast majority of our users use.
Pavol Loffay (Red Hat LLC) 00:40:10 We could still have it… we could still use a similar approach that we use for the collector config, like, have it, like, an object, so it wouldn't be, like, a string config.
Mikołaj Świątek (Elasticsearch B.V.) 00:40:21 But then the collector… the collector… our collector version is actually a struct. It only becomes, like, an object when you get down to, like, individual…
Pavol Loffay (Red Hat LLC) 00:40:29 Exactly.
Mikołaj Świątek (Elasticsearch B.V.) 00:40:30 component configurations, but it's not…
Jacob Aronoff 00:40:34 Would we do that for the fields that we know are stable in the config structure, and then for anything else, we just do generic map?
Mikołaj Świątek (Elasticsearch B.V.) 00:40:43 But you have to… if you… if you want to have all of this in the same thing.
Then you have to put the generics map… generic maps literally everywhere.
Jacob Aronoff 00:40:52 But I thought the schema is 1.0 for, like, a fair amount of fields, right? Like, couldn't you do something where… For an experimental field, It is treated as generic map, no?
Israel?
Israel Blancas 00:41:10 Yeah, so it was… it was thinking that, also… While living, we can have… 1.0, right, for the schema. Depending also on the language and things like that, right, you are gonna have to support one field for others, right? Like, for instance, the resource detection thing, not all the languages are supporting exactly the same ones, right? Things like those.
So, in that case, for instance… in the case, for instance, of the collector, when we wanted to use the SDK package.
for doing the self-telemetry. Some resource detectors.
where, I mean, are support, right, by the GoConTrip SDK, but are not supported by the other thing, right? They are in development, but at some point, right, there will be some divergence between the languages, too, right? So it's something that also we need to take into account.
So even when the field is stable, maybe there are things that are values, right, that are not gonna be there between languages and things like that.
Mikołaj Świątek (Elasticsearch B.V.) 00:42:11 I think the languages that don't implement it just ignore it. Like, this is just not just a problem for us.
Like, the whole idea of the clarity config is that you can write one of them for all the instrumentation, so if you could, like… write one with the research detectors, and then a language which doesn't have them implemented crashes and doesn't work, that would be, like, terrible UX. I don't think that's what happens, although I haven't checked.
Israel Blancas 00:42:36 Yeah, I was thinking more on the validation side, right? The validation thing, and this part, because also there are, like, it's not just, like, you enable the detector run, and you have it's like enabling or disabling, right? Also, they have sub-options, right, that sometimes can be tricky to manage. But yeah, it's like… the example of this, of the resource detectors, is just an example, right?
I am… what I mean is, like, inside the languages, right, even when we have some stability things, there will be differences that also we have to take into account.
Mikołaj Świątek (Elasticsearch B.V.) 00:43:10 I mean, do we have to take them into account?
Israel Blancas 00:43:13 Maybe.
Mikołaj Świątek (Elasticsearch B.V.) 00:43:14 We don't take into… what happens if we don't take them into account?
Israel Blancas 00:43:18 I would say that not super good user experience, right? Because you are expecting to have the thing validated, right, and later… well, not just validated, right, 100 and everything, right, and later…
Mikołaj Świątek (Elasticsearch B.V.) 00:43:30 I don't think we're… I don't want to be in the business of tracking all the possible instrumentation features and who supports what. I'm gonna say this right now. I am not… interested in doing that. Just tracking, like, the very basic compatibility right now is a big pain. I am not interested in being the gatekeeper of this. Like, I am fine helping the user by validating their… that their config is up to spec.
as the spec exists and is published, I'm not interested in being the arbiter of, oh, this feature… hello user, did you know that this feature that you put in your, like, Go instrumentation config is actually not supported by the Go instrumentation in this version? I am not interested in, in maintaining this, like, massive, implicit, matrix.
Pavol Loffay (Red Hat LLC) 00:44:23 is the JSON schema, and if this would happen, I would expect that it will be handled on the schema itself.
Mikołaj Świątek (Elasticsearch B.V.) 00:44:32 Yeah, kind of. Like, our main concern is essentially this, like, our constraint is that We cannot do braking changes.
in a CRD.
That's not alpha.
And even in alpha, we try, really try really hard not to do it, right? So, the moment we put something in a beta CRD, we cannot change it. So, we have to have a guarantee that it is stable.
That's kind of… The situation we're in, and this is something that we have to… follow, the rest of it is whatever we think is best for the users and for the project, right? So, I don't want to… I really don't… I really don't want to promise things to users that we won't be able to keep.
is my thing, like, I'm concerned when it comes to this that… like, I want to validate as much as we can, and also on the CRD level itself, as much as we can, because I think that's a good user experience.
But I also don't want this to be, like, a… Limitation.
for users. Like, I want them to be able to do things that they want to do.
I don't want to be the gatekeeper of what can possibly appear in their configuration, so… and that kind of… The set of principles that leads me to this, like, structure config, which follows what is in the stable schema, absolutely.
and also an unstructured config, whether it's, like, a map, or a string, or whatever, it doesn't… that's, like, less important. There's an unstructured config where they put everything they want.
We will validate that it's, like, structurally correct, the same way we validate that the collector config is structurally correct, but we're not going to… go in there and try to figure out whether some feature or another is, you know, supported or not. That's, like, the user's responsibility to make sure that their configuration works with whatever version of the SDK they put in.
Yeah, so… Is… do you disagree with any part of that, Israel?
For anyone.
Jacob Aronoff 00:47:01 I don't disagree. I think that, I would like us to just avoid needing to repeat the mistakes of, what we did with the target allocator.
So if we could rely on what is stable, we should rely on what is stable. Maybe we should version… I don't know if this is possible.
But… It would be ideal if we could do, like, an… You can do this in SIG, I don't think you can do this in Go.
Ideally, like, we should be able to do… Have an enum for the version, and then… the… Schema is based on the version enum.
Such that if there were to be a upgraded change or a braking change to The structure, we wouldn't need to destroy the old one, we would just have a new one.
Mikołaj Świątek (Elasticsearch B.V.) 00:47:56 I think if that happens, like, because they can't break it in the 1.0, really. They have to do a V2, right? They have to do a braking release of the spec, if they want to do that, and in that case, I think we also do the same thing.
Efinada.
Jacob Aronoff 00:48:09 Yeah, the…
Mikołaj Świątek (Elasticsearch B.V.) 00:48:10 a…
Jacob Aronoff 00:48:11 That's what I'm saying.
Mikołaj Świątek (Elasticsearch B.V.) 00:48:11 true of our own CRD. I think that's the only reasonable way to do this.
Jacob Aronoff 00:48:15 O1 does not support the old one. That's fine, never mind.
Mikołaj Świątek (Elasticsearch B.V.) 00:48:19 I think that's what Kubernetes wants you to do.
Pavol, you started this topic. Are you happy?
Pavol Loffay (Red Hat LLC) 00:48:37 Yeah, I've…
Mikołaj Świątek (Elasticsearch B.V.) 00:48:38 I don't be willing to argue.
Pavol Loffay (Red Hat LLC) 00:48:40 I think I have a couple of things to check, and then we could probably have a conversation again.
Mine, like… I think if we could offer the untyped config, and still provide the validation.
Of the config?
Then maybe that's the easiest… Puff for us.
Mikołaj Świątek (Elasticsearch B.V.) 00:49:06 Maybe, but… there's, like, this problem, right? If it's text, it kind of sucks to use. As we've learned. It's easy to make mistakes with YAML that's embedded in, like, a Kubernetes text field.
Pavol Loffay (Red Hat LLC) 00:49:20 It would be a… it would be a struct, it wouldn't be a text field, in a similar way how we did the collector V1 Beta 1.
Mikołaj Świątek (Elasticsearch B.V.) 00:49:28 the collector part, where it is good when it's a struct, and when it becomes an untyped map, it also sucks. Or at least it sucks for us. I guess it doesn't suck for users that much, but it sucks for us to manage it, like.
Pavol Loffay (Red Hat LLC) 00:49:40 Like, we could, we could, I think, literally start with the… untyped version as a struct… as a simple struct, and then if we need to… And then kind of decide if we want to change that in a non-breaking way.
Mikołaj Świątek (Elasticsearch B.V.) 00:49:58 Adding new things is always non-breaking.
Right? If we, like, one of the things I like about having two different mutually exclusive fields is that You can start with one, and then add the second, and say they're mutually exclusive, and that's not a breaking change, right? It breaks no one to do something like that.
So… so we have some ability. We can even do things where we say, this is just the V1 spec.
You know, no experimental fields, no nothing, this is the only thing you get.
And just add that, and see if anyone complains. We can… that is, like, an option. We don't have to do both at once.
Or you can just say, no extensions, no experimental fields, you know, only what's in the spec, only what we can validate is in the spec, done.
this is what we have, and we can add something else later, once we have a better sense of what… of how people are using this thing, which I currently don't, really, or that I don't have a great sense of how they're using it.
And that would make things simpler. I think it would, like, remove, like, at least half the code from your pull request.
Pavol Loffay (Red Hat LLC) 00:51:14 I think the reasoning here is, at the moment, I don't see… Maybe there are… I don't know what ca… how we would need to use the config inside the operator. Maybe what we need to do is just the validation and pass-through to the bot, and in that case.
Maybe we don't have to define the kind of typed fields.
Mikołaj Świątek (Elasticsearch B.V.) 00:51:38 Maybe. I think the type fields are just a better user experience, but I am… Okay. Like, it's a shame if it's, like, a structured schema.
That… and we, like, don't use the structure in any way.
But… but I'm also, like, kind of okay with that. I also… I'm also not sure if we need to modify it in any way. If it, for example, if it so happens that we need to read some field from in there, that's an argument in favor of it being structured, right? Correct.
Pavol Loffay (Red Hat LLC) 00:52:09 This is… I need to check, I don't remember. I think there might be some… Some use cases for it.
Anyways, I think I'm good for this point. We can move on.
And you're… you're muted, Mikolaj, you're speaking.
Mikołaj Świątek (Elasticsearch B.V.) 00:52:40 Right, so we don't have anything else. We have feature gates, which… where there's nothing.
to do, I don't think. I don't think the network policy feature gates are ready.
There is a default telemetry shape feature gate that should be removed.
And… Yeah, there's one thing that Ishwar opened that I wanted to… talk about.
Because there's this problem, right? We have auto airbag.
And we put… put the SAR check for the auto-air bug, so that's okay. But there's a problem with this. The problem with this is something like this.
1.
You have a collector, It… it was created.
Then somebody enables auto-hireback, And the check is therefore… You know, elided, right? We don't check, we only check this at admission. So suddenly you enable auto-airback, and for all of your collectors that exist, suddenly all of those resources are created, even though whoever created that collector might not have had the permission to do it under the auto-airback.
verification. Or, and also, there's a case where somebody has a collector, they have Auto Arabic enabled.
And then we do an upgrade, and in the upgrade, we do something that creates more rules in their configuration.
So these are, like, the two places where you can potentially get It's how someone can potentially have a collector with more permissions than they, as a user, have.
Right?
And it's, like, a question of… How far do we want to go to fix this?
Jacob Aronoff 00:54:35 I have some thoughts, but I'll have to put them in the channel, I have to run.
Mikołaj Świątek (Elasticsearch B.V.) 00:54:39 There's an issue.
Where there's already my.
Jacob Aronoff 00:54:42 Okay, I'll.
Mikołaj Świątek (Elasticsearch B.V.) 00:54:43 Let me actually, let me actually link, Here it is. It's this one. I know, Ishwarh, do you wanna… do you wanna talk about.
Jacob Aronoff 00:54:52 I'll, comment on it. Thank you.
Mikołaj Świątek (Elasticsearch B.V.) 00:54:54 Okay, thank you.
Jacob Aronoff 00:54:55 Okay, that's cool.
Peace.
Ishwar Kanse 00:54:58 Yeah, so… we just, like, looked into two approaches where we can solve that. So, one is the… authorization minting with, using the HMAC, keys, And the other one that you suggested is, like, having a, annotation, Shah, in, So… So, I have, like, added a comment on, detailed, approaches that we can have to solve this, so I would like to have your opinion on, Which method we shall, like, implement to get this resolved, because… this is another, part of the CV that we were talking about, and… but since this is an opt-in feature, so I'm not concerned about that much, but I think we should need… we need to get this resolved, as well.
Mikołaj Świątek (Elasticsearch B.V.) 00:55:50 Yeah, it's not that urgent, because, again, you need to enable it, but… Doubtless, if we don't have a security advisory opened about this yet, we will eventually. So we might as well.
I don't know, maybe the… maybe the HMAC thing that you're… that you're suggesting is… is better. I'm not 100% sure yet. The… So the problem with this was, generally speaking, so, like, I think I wrote this under the issue. The… The thing that we want to enforce is that You get the… Airbag resources created.
that you were approved for by the admission webhook, right? So at the time where your collector definition is admitted, there should be some set of ERBAC rules.
Right? And then that's the only set that you have.
Until, again, until you're admitted again, and then you may have a new set of rules, because, you know, the operator was upgraded, or whatever, or you changed your config.
And then the check runs again, and if you're approved again, then you get the new set of error back rules. That's how it should work. The big question is… about implementation, right? Because if you do an, like, a signature of this, then… The only thing it can track is whether… is whether what you have right now is equivalent to what you used to have, to the new thing, right? But if they're different.
you don't really have a way of comparing them, right? The only thing you know is that they're different.
so, I'm not sure if that's, like, enough.
He would be able to tell.
what happens. Like, maybe it's okay if, like.
Or, though, I know what the problem is, actually, and maybe you've already solved it, so you can tell me. But from my perspective, the problem is this, right?
Let's imagine I have a collector, it has Kate's attributes processor in it, right? So I created it, it got admitted, it exists, airbag is on, so I got a bunch of… I got, like, a cluster role, a bunch of permissions for my collector.
And everything's good, right?
the… an operator… an operator upgrade happens, and suddenly, like, I have a new… a new rule that would appear.
In there.
How does the operator know what It should… what should be… created.
Like, let's say somebody goes and manually deletes the cluster role. How can the operator recreate it now, after the upgrade? It has to have… like, the HMAC is not enough.
Has to have… It has to know exactly the things it needs to create.
So, that's, like, the problem to me, like, we have to store that somewhere, and annotation might not be enough… enough data.
Is… is the problem here.
Does that make sense?
Ishwar Kanse 00:59:12 Yes.
Mikołaj Świątek (Elasticsearch B.V.) 00:59:14 And I don't know what the solution is, and I don't expect you to know it, but that's, like, to me, the main technical problem that needs to be solved. Maybe it's unsolvable, and we'll have to do something else, or, like, compromise.
I'll think about it more and post on the issue, again, alright?
Ishwar Kanse 00:59:32 Okay.
Mikołaj Świątek (Elasticsearch B.V.) 00:59:34 Yeah, so… but that's, like, the… to me, that's, like, the main question. How do you… how do you reconcile If the current code for the operator is telling you something.
Right? How do you know if that's… if whatever the current… your current… code is generating as a manifest. If that's not right, how do you know what is right?
If you need to know, right? That's, like… That's… that's where I see the problem. And maybe there's… maybe the… maybe the operator upgrade problem is unsolvable.
That's, like, acceptable. And in that case, we just say, this is unsolvable, it might happen, you know.
delivered, and we only try to solve the problem where you enable Erbach.
And suddenly you have a bunch of collectors which might get some stuff, because that problem is much easier, because the, like, you know what the current state is, it's nothing, right?
Ishwar Kanse 01:00:32 Yeah.
Mikołaj Świątek (Elasticsearch B.V.) 01:00:34 So, that's… that, to me, we have to decide.
Anyway, we're… the meeting is over. By the way, did anyone else want to have some topic?
That you didn't put in the agenda, that you would like to ask a question or talk about something?
Andy, I see you unmuting your microphone and trying.
Andy Keller 01:00:52 Yeah, I don't know what's up with my video, but, no, I just do not have a topic, but I figured that rather than just being awkwardly and silent, I would say that I do not have a topic.
Mikołaj Świątek (Elasticsearch B.V.) 01:01:03 Thank you. Thank you. Thank you for, for attesting, to that. There we go, there we go, right.
All right, so in that case, if there's no… there's no impromptu topics, I think we can conclude. Thank you, everyone, it was nice to have this meeting, have so many people, again.
It has not been the case, even recently. So, thank you all for coming, even if it was boring.
Andy Keller 01:01:29 Enjoy the holiday break.
Mikołaj Świątek (Elasticsearch B.V.) 01:01:31 Yeah, everyone, you know, enjoy, enjoy our holiday break. Happy New Year's.
Israel Blancas 01:01:36 No.
Pavol Loffay (Red Hat LLC) 01:01:38 Enjoy your break, and yeah, thank you for discussion.
Mikołaj Świątek (Elasticsearch B.V.) 01:01:42 as well.
Andy Keller 01:01:43 Right.
Pavol Loffay (Red Hat LLC) 01:01:44 Thank you, bye.
