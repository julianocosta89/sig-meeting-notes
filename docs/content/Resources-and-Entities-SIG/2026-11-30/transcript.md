SIG: Resources and Entities SIG
Date: 2026-11-30
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Kalaivani Patel (KV) - Google LLC** 00:11 Hey!
**krajo (Grafana Labs)** 00:16 Okay.
**Kalaivani Patel (KV) - Google LLC** 00:18 Hey, hi, myself, Kalaivani, I just recently, joined, started contributing to OpenTelemetry. Just thought I'd join the SIG and, get some more info and see how I can contribute.
**krajo (Grafana Labs)** 00:34 Cool, thank you. I'm not the one leading the meeting, I'm just usually early, because it's, half past PM?
**Kalaivani Patel (KV) - Google LLC** 00:44 Oh, okay.
Nice meeting you.
**krajo (Grafana Labs)** 00:51 Nice meeting you. Do you know, David Ashpol or Bartak, by any chance?
**Kalaivani Patel (KV) - Google LLC** 00:56 Yes, I do, I do.
**krajo (Grafana Labs)** 00:58 Okay. Yeah, I work, especially with Barta Cowart.
**Kalaivani Patel (KV) - Google LLC** 01:01 Oh, nice!
**krajo (Grafana Labs)** 01:04 On the promoter side.
**Kalaivani Patel (KV) - Google LLC** 01:06 Oh, okay.
**Jan Korona** 01:52 G'day, everyone.
**krajo (Grafana Labs)** 01:56 I know.
**Josh Suereth (Google LLC)** 04:44 Hey folks, how we doing? Sorry I'm a little late.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 04:48 Hello, Josh.
**Josh Suereth (Google LLC)** 04:54 How is everybody?
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 04:58 Good.
**Sven Cowart (ElastiFlow Inc)** 04:58 or no.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 04:59 Hope you have recovered since last week.
Yeah.
**Josh Suereth (Google LLC)** 05:03 Yes, I am better, my entire family is now sick, so…
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 05:06 Wow.
**Josh Suereth (Google LLC)** 05:07 We just passed it off.
Yeah.
Sorry, I'm a little slow today, we're at the office, so let me get, set up, I'll start presenting the notes. Looks like folks have some agenda items, so awesome.
Alright, is this visible?
**Daniel Dyla (Dynatrace)** 05:42 Yes.
**Josh Suereth (Google LLC)** 05:43 Okay, beautiful.
Alright, Braydon, do you want to kick us off?
**Braydon Kains (Google LLC)** 05:50 Sure. So, between the, network SIG and the system SIG, we're kind of running into a challenge with entities that we're not sure Exactly how we're going to manage, like, how we're going to model this in the future, and we want to try and come up with something, since… we want to stabilize the system.network metrics, but now we're starting to second-guess them a little bit with the networking lens. Essentially, the problem is… I sort of wrote a summary of it here, but essentially, the problem is that right now, these are metrics like How many… well, like, like I.O. on an interface that you get from slash proc slash net per network interface, network device, we… right now have network interface name as a dimension on the metric, like, as an attribute, and that was fine for us for the most part, because I was only thinking of it from, like, a… like, a host monitoring perspective, and you're just trying to look at the throughput on each of your interfaces, and maybe some across all the interfaces to get the whole information on your host, and as a result, the interface name being an attribute was fine. But now that we're looking into expanding Attribute collection about interfaces and getting much more than just the individual interface name as configured on a host.
And so we want to introduce a network interface entity Instead of making it a metric attribute, the… it's… led to kind of a sticky scenario where network interface as an entity doesn't make sense in open air. Like, you kind of need to know what host this is attached to, so you would almost always use network interface as, like, part of or configured on a host, whatever the relationship would be called.
And then how we report those metrics exactly gets a little bit strange, because now the… The usage for an interface would be reported against an interface entity that is hopefully associated with a particular host, but the way that we actually… the ergonomics of reporting that from the host metrics receiver get really awkward.
So we're not sure if we're on the right track in terms of Defining the future of these entities and how we should be using them, and that's why we're here to discuss.
**Josh Suereth (Google LLC)** 08:19 So, let me address the first question. What's the difference between this and process, where the definition of a process really doesn't make sense outside of, like, a host or a container?
**Braydon Kains (Google LLC)** 08:32 Well, right now, I mean, we kind of need to solve it the same way. It's kind of the same problem.
The… the difference is that For process, we already sort of moved all of that stuff into resource attributes, and… We just kind of assume that… like, it was already reported per resource anyway. Like, the PID and command line and all this stuff was always resource attributes anyway.
The difference here is that now we're changing from reporting something as, like, a metric attribute is the dimension to reporting against individual resources. But that whole problem of, like, the entity only makes sense if you have it associated is still true.
**Josh Suereth (Google LLC)** 09:15 Right, but our… so I guess what I'm saying about that is, from an entity modeling perspective, we already kind of support that. That's why we have the notion of local identity, and this… that's what, Dimitri's pull request is about, with that, like, context thing that we talked about in the spec SIG last week. That is, like… So, effectively, there are entities where you can know about them and see them and visualize them, but they only make sense in the context of something else.
And so, you can report them, you can give them an identity that's only local to that other context.
And that's totally fine. We want to be able to, like, support that for you.
So, if somebody wanted to have, like, a tree hierarchy that would list things out, you could say, this host has these network interfaces, and that's a valid You know, thing to view.
Okay, so that's from the pure modeling perspective, or if you were to ask whether or not you could put it in resource, okay? The second question you're asking is much harder, and is something that I think the networking folks in general will need, and something that, We kind of deferred, but that is the notion of… Are entities modeled in a way we can understand them on the signal, not just the resource?
Right? Like, could I… for metrics, could I say this metric is about an entity?
And have that be a dimension of the metric, as opposed to dimension of the resource. That's something we talked about, what, like, 2, 3 years ago?
I don't remember where everything landed besides we said we're gonna defer and focus on resource for now.
I think Daniel's here. Do you have any better recollection than I on those, or Nathan, I think you were here for those discussions, too.
**Daniel Dyla (Dynatrace)** 11:04 No, nothing…
**Josh Suereth (Google LLC)** 11:07 Yeah.
**Nathan Smith @ Elastic Observability** 11:09 So, is… Then, would this kind of be, like, the reverse of the… Entity associations… on the… Semantic convention definitions?
**Josh Suereth (Google LLC)** 11:23 No, no, this would be, like, in addition to that. So… the, The way we talked about it before was around, like, network metrics that talk about edges.
where I have, like, a network… like, let's say I have a proxy, like, HT, sorry, Apache HTTPD, or NGINX, or Envoy, or something that is reporting data. And it has a resource that it is the proxy.
But it's reporting data about two things communicating.
And those two things communicating are entities.
And today, what you do is you report, like, a metric or a log where you have a bunch of labels on it that would say, like, here's the from thing, and here's the to thing, right? And you have to reverse engineer the semantics from it.
With Entities, we could actually have that as a thing, where you have a log that says, here's the from, and here's the to.
That was the discussion we had, like, 2 years ago.
But we didn't… We… We decided to focus on just the resource modeling aspect and the kind of resource ownership, resource hierarchy aspect of entities.
Which is where we are now. So, to your point, Braydon, of, like, moving the data into resource, from a pure data modeling perspective, I think that's fine.
We had all those debates with process metrics about whether the PID belongs in the resource or belongs in the metric.
Before?
**Braydon Kains (Google LLC)** 12:54 Yes, so the one… the one difference here… is… you didn't often want to, like, some individual data points across all PIDs. Like, you wouldn't necessarily grab every PID's CPU usage in Summit, or something like that, like, that's kind of silly. There's other ways to get that information, but… For interfaces, there is a use case where you sum, like, the I.O.
For direction in… across every interface, and those living in separate resources makes that operation… Weirder? Maybe it's fine?
But it's… we're going to substantially change how we report the metric in host metrics receiver, is what I'm trying to think.
And… you know, we're going to be doing that before this whole entity association thing is really part of the collector. And so, practically what we'd have to do in the short term is probably make a resource that is, like.
the network interface. Basically, what process does right now is a resource for each network interface, and then expect resource detection to plug the host Into… attributes into each resource as well.
So every resource would have both host information and… And interface information.
**Josh Suereth (Google LLC)** 14:18 Yeah.
**Braydon Kains (Google LLC)** 14:19 Maybe that's fine?
because we're already doing it for process, so I guess there's a precedent for it, but…
**Josh Suereth (Google LLC)** 14:29 I mean, I guess, do… which… There's a few different things to talk about here. One is, like, the aggregation consumption experience. In Prometheus, they don't care, because, like, resource doesn't matter.
In OpenTelemetry Data Model, one thing I'd love to see is the… the… if you aggregate away, a… entity, so I can take a resource and say, actually, I want this aggregated up to just this set of entities. That should be a thing we support naturally. So I actually think it shouldn't be weird in the future, it's just we don't have any of that tooling now. And so if somebody's aggregating today, how are they doing that? Krajo, sorry, I didn't notice your hand. Go ahead.
**krajo (Grafana Labs)** 15:10 Yeah, yeah, perfect timing, because you said we don't care about resource in Produce, and that's not exactly true. I mean, if you move… And identifying a, you know, metric attribute into a resource.
Then the metric that we store in Prometus might not be unique anymore and collide, and people usually… what they do currently is they figure out what Resource attribute to then promote it back to a metric attribute, basically.
So they… they will just… Revert what you do.
On the, on the user side.
Unless we give them really, really good… Support on, like, seamless support of resource attributes, which we are working on, but it's not quite there yet.
**Braydon Kains (Google LLC)** 16:01 You know, the collector itself It… it can group away individual item attributes, so data point attributes, but the grouping on resource attributes, I don't know how well that works, so… We might not be able to give people a good… Sort of escape hatch.
Here.
**Josh Suereth (Google LLC)** 16:25 Yeah.
**Braydon Kains (Google LLC)** 16:27 I can already say that, like, we… so we use those system.network metrics in one of our other solutions, and… we will unbreak it by promoting interface name back, which is fine. Like, we could do that. I don't want to block us making a change in NoTel just because of the way we use it, but that is going to be the case for us, because there isn't the proper support to do the aggregation that we want to do.
**Josh Suereth (Google LLC)** 16:53 Yeah, for Entities in resource. I'm just trying to keep some notes here of what we talked about, so it's not lost.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 17:03 I just wanted to mention, I don't know if this is taken into consideration here, but… But… resource identity is supposed to be part of metric identity. It's like when you… when you convert also metrics to Prometheus metrics, The… the resources identity is supposed to be part of… part of the metrics identity.
Does that… does… does that make sense?
**Braydon Kains (Google LLC)** 17:34 Yes.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 17:35 So, like, if you… so I don't really know the details here.
But, at least in theory, if you… if you move, An identifying attribute from a metric to the corresponding resource, and if it stays identifying on the resource.
It shouldn't, take away from the metrics… the metrics… identity. Like, like, if everything works the way it should.
**Braydon Kains (Google LLC)** 18:04 I can't quite visualize how… the Prometheus version of this would work. The identifying… The way to, like, properly identify the metrics still… It still works in the OTEL model, where if you take, like… if you just take the interface name and pretend that's the only identifying attribute, and we say we move that to the resource instead of being a data point attribute.
You can still properly identify between them because the resource is supposed to be part of the identity, so we can properly… identify them separately, but I don't know exactly how the the change to Prometheus… It's… I can't remember how the…
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 18:48 Yeah, I can explain. So, it's a bit spotty, So, how do I say this? Like, the translation of resource identity in Prometheus is a bit spotty at the moment.
So, like, at the moment, Prometheus has this fixed idea that There are 3, identifying resource attributes.
And those are service.instance.id and service.name joined with service.namespace.
When… Prometheus adopts support for entities, though.
Prometheus will use… The definition in entities as to what are resources, identifying attributes.
So, let's say in your case, your resource has at least one entity saying that, Interface is an identifying attribute.
And assuming that Prometheus supports Entities, voila, Prometheus will include the interface attribute from the resource.
In the metric identity.
as some label, like, it could be… we're playing with the idea of having, like, a special label, for example, called Autel underscore resource.
That, has a hash of all the resource, resources identifying, attributes.
Does that kind of mesh with your idea, Braydon?
**Braydon Kains (Google LLC)** 20:28 So, that… That would work. I think the concern I now have is that, like, the current model of only taking those three attributes for the resource identity might not be nicely representable here.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 20:42 Yeah, exactly.
**Braydon Kains (Google LLC)** 20:43 So I would be worried about breaking people in the short term.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 20:45 Yeah, yeah.
**Braydon Kains (Google LLC)** 20:46 this model before Prometheus was ready.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 20:48 Yeah, yeah, so, that, that is kind of the problem at the moment, that the, the, it's kind of, spotty, how it works in Prometes at the moment. But I think, but I think that long, long term.
There should be, like, a workable model with Entities support.
So I just want to do it, kind of, to raise awareness of this, that, the resource identity is supposed to be part of the corresponding and metrics identities.
in Prometheus.
**Braydon Kains (Google LLC)** 21:21 Yeah.
This is probably something we have to… the host metrics receiver wants to go 1.0 relatively soon, like.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 21:28 We're working.
**Braydon Kains (Google LLC)** 21:28 on it, and… being able to work properly with Prometheus is something I want to figure out.
And our process is already in a weird place for this.
And then, if we're gonna… Make this change in network, then network suddenly becomes problematic for this, too.
I don't know. This might have to be something I think about outside of this meeting.
**Josh Suereth (Google LLC)** 21:53 Yeah, network would be the same as process then, right? But process is already weird, so for Prometheus, how are they doing process metrics today?
From a hotel.
**Braydon Kains (Google LLC)** 22:04 I think we have a flag that… changes how the… how the metric is reported. I have to check this again.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 22:16 I just wanted to mention that, pre-entities, or in, like, an entity-less world, Kryon, I, we did have this idea of adding a flag to Prometheus.
Where it would be fully compliant with the resource model, and treating all resource attributes as identifying.
Because, that's, to my… or to our understanding, at least, that is actually, like, the definition in the hotel resource model itself.
that all, as a Josh notes, that all attributes are identified. That is not how Prometheus treats it, but we have talked about, kind of, to add, like, a flag for that model, and maybe that would solve Braydon's problem.
I don't know if Kelly wants to say something.
**krajo (Grafana Labs)** 23:11 Yeah, yeah, our problem is that there's… other things that we want to break, and I would try to advocate for doing one big breaking change and not forcing people to migrate several times.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 23:24 Yeah, well…
**krajo (Grafana Labs)** 23:25 It's very tricky to time it.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 23:27 I thought of this as an opt-in.
like, we cannot make it… we cannot make it the default before a new major version of Prometheus, regardless.
**krajo (Grafana Labs)** 23:43 Yeah, that's fair.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 23:46 And so I just wanted to, kind of, you know.
be clear that this is just, like, an idea at the moment. It's not something we are… Concretely planning.
But, but may, maybe… Would that help you, Braydon, for example? Would you… do you think that model would make sense, where all… where Prometheus treats all resource attributes as identified?
Or do you see any, like, major, major, trade-offs with that?
**Braydon Kains (Google LLC)** 24:17 It would line up with my understanding of the pre-entity world, and it would fix the problems that I currently see with Host Metrics Receiver.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 24:25 Okay.
**Braydon Kains (Google LLC)** 24:26 I'm sure there are downsides that come with it, just in terms of Prometheus usage, but as far as, like, usage for the host metrics receiver is concerned, I think that would address the problems that I'm seeing.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 24:36 Yeah, I think what concerns us about this is that you kind of ex… you, expose yourself to churn by… all by having all attributes affect Prometheus' time series identity. So, like, if… so if you have one attribute that churns like crazy, let's say it's just pure trash, and normally you would ignore it, it will… it will, you know, affect your, time series' identity.
**Braydon Kains (Google LLC)** 25:03 The only thing I'll say to that is that we… are very careful in the host metrics receiver not to make something a resource attribute if we think it will churn. So hopefully, specific… I know this is specific, it's not for all things that might… like, if you turn this flag on in Prometheus, there are all kinds of other time series that might not be as carefully designed as ours.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 25:21 Facebook.
**Braydon Kains (Google LLC)** 25:22 We assume… we are very careful about that, because we… Expect backends to… follow that.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 25:29 just the pre…
**Braydon Kains (Google LLC)** 25:30 entity resource model of every single one is identifying, and thus it changes your identity, and, you know, all the other things about, like, parts of the collector that cache metrics by identity and stuff, you know, we…
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 25:41 Hmm.
**Braydon Kains (Google LLC)** 25:41 Try and make sure that we're… we're very careful not to blow those up, and there's some where… there's some things, like processes, where if you turn it on, the individual attributes won't churn in the lifetime of one process, but you might have thousands on your VM, and so you'll get lots of new time series, but they are, like, valid. They're, like.
you know, it's a new time series because it's a new process. That's the way we try to make it work.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 26:06 Yeah, so maybe if, like, like, hypothetically, if we were to introduce this flag, and it's off by default, then you, I mean, you could refer to that flag as kind of fixing the problem.
**Braydon Kains (Google LLC)** 26:20 Yeah, I think we would… we would probably put something in the host metrics receiver documentation that explains if you plan to export this from Prometheus format, we recommend.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 26:28 Okay, yeah, so maybe there's…
**Braydon Kains (Google LLC)** 26:29 Petr flag it, however.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 26:30 Maybe it would actually be a good solution, even if it's off by default.
Josh, would you comment on this? Do you think this would be, kind of, sort of, like, a good mold to add?
**Josh Suereth (Google LLC)** 26:43 I mean, yeah, it would match the OpenTelemetry data model for sure.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 26:48 Yeah, I…
**Josh Suereth (Google LLC)** 26:49 The thing that you ran into that we also see in OpenTelemetry is, for folks using traces and logs, the notion that you have to be identifying and churn in resource is not a big deal, and so people are really sloppy with resource attributes today.
Even though the data model requires them to be identifying, right? That's why… one reason we went after identities, so that we don't have metric systems get impacted so negatively.
But… so I think having that mode would be a good thing, honestly. Because it matches the hotel data model, it might help people out. But anyway, Sven, you've had your hand up forever, just jump in.
**Sven Cowart (ElastiFlow Inc)** 27:25 Yeah, sorry, I was going a little bit of a different direction, so I wanted to let that conversation finish, but I think we're there now. So, I think the rub here for me is, back to Braydon, your point earlier, is it seems like there's something logically there that is a standalone entity that is a network interface. The problem is, is that there's really no uniquely identifying attributes of a network interface without some host-level information. Like, imagine the number of time series that are gonna have… if it's just network interface name, it's gonna just be E0, or loopback.
LO, right? Like, it's gonna… That… doesn't work, so you need something like host name or IP addresses or something, MAC addresses of a host to say that this is a unique interface in a larger environment.
And… So maybe the rub here is that What is awkward is it feels like network interfaces should be a standalone entity, but… There's no way to uniquely identify it outside of a host.
So… The natural home, then, should be.
To be in the system.
Inside of a… the, it should be inside of system.network.
**Braydon Kains (Google LLC)** 28:51 Yeah, there is kind of a separate debate happening of, like, these metrics, should they be in the system namespace? Because they are kind of about a host, but they're also… they're about an interface on a host, and, you know, that's separate from the entity discussion, but it is still a debate that we're having where we're not sure, like, who… who does this metric… really belong to. Because it's about something that is not a host itself, but only makes sense in the context of a host.
**Sven Cowart (ElastiFlow Inc)** 29:19 And there's also the opposite side of that. If you go into a Kubernetes environment where you get a VETH pair, on most CNIs, you get a VF, VETH interface per pod that gets spun up.
Well, those are gonna churn rapidly.
So you actually… that's more akin to, like, the process problem where you have PIDs probably spinning up all the time.
M.
Creating a whole bunch of unique time series.
But I think that's the part that… where there's the most rub for me, is what Braydon just said, which is the… I can only… Yeah, bye.
I almost don't have the words to describe it.
**Josh Suereth (Google LLC)** 30:01 No, yeah, but that, like… what you're describing was a decision we made early in the entity data model, was that we need the ability to model things that don't make sense outside of someone else's context, right? So that is why we only require a local ID, not a globally unique ID.
is why, like, again, I'm gonna harp on this, but review Dimitri's PR about global ID versus local ID, because we need the ability to model these things, to talk about them.
But if I'm a network interface, I can say, cool, I have a local ID, and I am globally unique within the context of some host.
Right? And you would self-report yourself in that way, so we can still uniquely address the thing, it's just to address it, we have, like, a chain of, you know, look for the host, then look for the network.
So you report the two together.
**Sven Cowart (ElastiFlow Inc)** 30:53 So, like…
**Josh Suereth (Google LLC)** 30:54 Another way to say it, if I'm talking about a process, I'm not talking about a process in lieu of a host, I have to talk about the two at the same time to get a unique ID.
And I think the same is true of these network interfaces, right? You're not going to report the network interface by itself as an entity, you're going to say, here's the host, here's the network interface, together, all the time. And that's what people in practice do in OTEL with, like, resource. They have the two at the same.
In fact, this is kind of how I think about resource. You know, I don't know if you saw the notion of telescoping, right? It's a telescoping identity of, like, okay, I'm in this region, this cluster, this host, this network interface, and then a set of data about it, right?
So the resource is that telescope of how I get to the various pieces. So it's not, like, what… everything you're going through is kind of like… our first year and a half of discussions in the SIG was kind of… calling out that this is enough of a problem, we're gonna have a weird data model where not everything has a unique ID, where we have this notion of local ID. And then the last two years of this SIG have been… sorry, the last year of the SIG has been, okay, now that we have local IDs, how do we deal with the complexity?
Because it's not, you know, it's a trickier data model to interact with.
Okay, so in terms of… what… some of the things you were saying, that I think I agree with, that I really want to call out.
was… the network interface does really seem like an entity. Like, the, the, like, that… If it wasn't awkward to interact with entities in OTEL, you would model this as an entity. Is that fair, Braydon?
**Braydon Kains (Google LLC)** 32:36 Sorry, I lost mute button. I think so, yeah. I think, because… so the… the reason… that I say this is because before, System.network only had the interface name, and that was the only thing we cared about at the time, was we just needed to have it as a dimension. But now, as we expand our network observability scope, all of a sudden, we want to know way more things about that interface.
And the only way to do that is to group them as an entity, and so that's why we would want… we would inter… we would make this an entity, and now we're just running into these other, sort of, identity problems once it becomes an entity, rather than just a name dimension.
**Josh Suereth (Google LLC)** 33:16 Gotcha.
Yeah, I… I think the thing that I heard that resonates with me most is just it, like.
it sounds like this is actually… would be an entity, and if I were reporting an entity signal about a host, a host would send an entity a relationship event that would say, hey, I'm host X, and here are the network interfaces I have. You know, like, for example, like, here's my network interfaces, here's my CPU type.
here's my disks that I have connected, that kind of crap. If you're reporting that kind of information in, like, an entity relationship.
signal.
it would make sense to put it there, right? So, I feel like… this is an entity, but there's a set of concerns now around how this shows up in OTEL that we probably need to continue the discussion on, and kind of work through all the warts, and all the modeling problems, and kind of figure those out.
Is that fair?
**Braydon Kains (Google LLC)** 34:08 Yeah, I think so. I mean, I particularly am thinking about this more than the rest of the network group, just because there is an immediate need for us to instrument these as we make… as soon as we make the decision. So that's just… that's why, like, I'm trying to think about the practical way that we're actually going to report this before The future where we can properly model things with entity events that properly network themselves until that exists.
**Josh Suereth (Google LLC)** 34:33 Yep, yep, yep.
Okay, cool. So, I feel like I'm gonna put a pin on this one, then.
It was a great discussion, and I think there's follow-up here. Do you have a, like, issue or pull request that folks can follow up on this discussion with, if they want to follow up further and offline?
**Sven Cowart (ElastiFlow Inc)** 34:53 There is… I can… I can attach it, I'll find it.
**Josh Suereth (Google LLC)** 34:56 Awesome, thank you. Let's move on. Jay Korona, Entities Configuration in MDATA, Jen.
**Jan Korona** 35:03 Yeah, so, the mDataGen is that tool we have in Collector that allows generating various interfaces to configure stuff.
And, yeah, this work started by Dmitry around a year ago.
was to introduce some entities configuration to mDataGen and Metadata YAML.
And I wanted to continue that work. So basically, he already introduced Entities for resources, but there's one thing that is not implemented yet, which is ability to enable, disable.
The entity in that configuration.
And, yeah, I started working on the prototype, and I have, like, two issues that I'd like to get your input on. The first thing is that if I disable the entity.
Or, sorry, if I have my entity enabled, but its identifying attribute is disabled, How should I handle it?
So I have, like, few thoughts about it. For example, I can validate and throw an error during the configuration load.
And another idea would be to ignore the attribute, enabled option.
But I'd like to know your thoughts on that.
**Josh Suereth (Google LLC)** 36:28 I can jump in immediately. From a pure data model perspective, if they don't send the identity, you would… you can report all the attributes, but they'd be raw, they'd be loose. Like, don't report it as an entity, because you'd have no way to identify it anymore, right? You're just sending descriptions.
**Jan Korona** 36:44 Okay.
There's that logical conflict between the configuration for the entity and for the attribute.
**Josh Suereth (Google LLC)** 36:54 Yeah, yeah, like, one of the goals with entities is that we have a common set of identifying attributes that we use across OTEL and the.
**Jan Korona** 37:03 processes.
**Josh Suereth (Google LLC)** 37:03 And so if you're reporting, like, hey, I want to know about Kate's node.
or a Kate's pod, or a Kate's whatever, or a VM, right? There would always be a consistent identifying attribute that you can use to find that thing and talk about it, right? Even if it's one of these layers, right? Because if it's a layer, there'd just be two things that you look at instead of one, but… So if you, if you allow the identifying attribute to be removed.
we lose that, and there's no value anymore in even saying it's an entity. You just have an attribute that you use to filter and do crap, you know, remotely. You've lost the ability to do the correlation and stuff that we want for entities.
**Jan Korona** 37:43 Yeah, that I understand, but I just wanted to know how to handle it in the mDataGen. Should I, like, throw out some validation error to get user feedback that is, like, simply misconfiguration?
**Josh Suereth (Google LLC)** 37:56 Oh, like, should… yeah, should we allow users to the… yeah, should we allow users? Let's see.
Continue.
I don't.
Don't allow this.
Or collector.
This gets into kind of a backwards compatibility thing, I would say, for the collector. If you think folks legitimately are sending attributes and you want to support that as a use case, then I think you can allow this. Like, I think that's fine, because there are use cases where people just want to throw descriptive labels.
Right? But if they're engaging with it as an entity, as like a wholesale thing, like the whole host, and they want to interact with our ecosystem, we should kind of discourage that, because it makes the whole entity thing, like.
Less useful across the board.
I'm not giving you a great answer, I'm kind of asking, like, do you think people want this in the collector?
**Jan Korona** 38:54 Yeah, I have to do a research and see, maybe.
And I'll also maybe, rise it on the collector's SIG as well.
**Josh Suereth (Google LLC)** 39:03 Yeah.
**Jan Korona** 39:04 So there's one more thing, if you can go back to the issue,
**Josh Suereth (Google LLC)** 39:10 Yeah.
Do I have it open here still?
**Jan Korona** 39:13 Yeah, there's that question at the bottom that wasn't really answered.
About, yeah, yeah, yeah, exactly.
So, that's also my question, how to deal with that. What if we disable the entity?
The metric and,
**Josh Suereth (Google LLC)** 39:35 Oh, this is a fun one. So… This is where, we… I think you just emit it with no entities, and that's fine. It's kind of like… it's a degenerate use case, so if somebody, Is reporting a set of metrics, and they just don't fill out the resource with anything?
do we stop that in hotel, and say, you have to provide something? We actually don't. We kind of allow it.
So, an empty resource is uniquely its own thing.
So, like, I think you should probably issue a warning to users that that's really weird, like, hey, you have no entities, you're reporting this, like, dead metric with, like, no data, but that might be what they want.
**Jan Korona** 40:31 Okay, and what about the resource attributes, that are, like, descriptive for identifying attributes for the entity? Should we include them as normal resource attributes?
**Josh Suereth (Google LLC)** 40:43 Yeah, so, have you seen our data model?
**Jan Korona** 40:48 Yeah, I did.
**Josh Suereth (Google LLC)** 40:49 Okay, the, yeah, so, so when you write entities into, I think it's actually called out here.
When you write entities into resource, you… all of the attributes go into resource.
Right?
So every single one gets put there. And then there's that new protocol buffer field that gives you the layer of understanding which attributes are part of which entity is a separate thing.
**Jan Korona** 41:27 Yeah, I know that.
Okay, so… If I understand correctly, we still, like, put all the attributes into the resource, but I just removed the entity.
If it's.
**Josh Suereth (Google LLC)** 41:39 Oh, oh, I see, if they removed the entity ident… yeah, you can put all the other ones in, yes.
**Jan Korona** 41:44 Oh, okay, yeah.
**Josh Suereth (Google LLC)** 41:46 Yeah.
**Jan Korona** 41:47 Okay, that's… I think that's… that, Sufficient to continue working on that.
**Josh Suereth (Google LLC)** 41:54 Yeah, sorry, I didn't understand your original question.
**Jan Korona** 41:57 No problem.
**Josh Suereth (Google LLC)** 41:59 Okay. Cool.
Good questions. So, you're continuing this work, that's awesome.
**Jan Korona** 42:06 Yep.
**Josh Suereth (Google LLC)** 42:08 Alright, I'm a bit out of sorts because of the holidays, and I didn't have a chance to take a look at some of the other work we have going on. This was a lot of good discussion. Does anyone else have any other topics for the last 15 minutes?
**krajo (Grafana Labs)** 42:28 I don't have a topic, I just wanted to ask Braydon if he has a… A timeline for when you want to move those attributes from Metric, labels, metric attributes too, resource attributes, just for our… Application developers, as a heads up.
**Braydon Kains (Google LLC)** 42:46 Yeah, So I think what our plan is, is for host metrics, we're going to… what it's currently reporting right now, which is mostly not compliant with semantic conventions, we're planning to essentially freeze that schema for V1 of host metrics receiver.
So, what's gonna happen is the hose matrix receiver will go V1, And the metrics and attributes that it produces at that time will be… will be exactly what they are and won't change. And then we also won't add any new features to that schema, so that'll be the trade-off.
So… At the very least, it should be that… folks who are using host metrics receiver right now, and then want to use Host Metrics Receiver V1, by default, with the semantic conventions feature gates turned off, they will get the same metrics as always. And we plan to support that for the lifetime of V1, that lifetime of which is kind of still in flux, but we expect it to be, like, a year after V1 is tagged, we… We will still support that schema.
So, you probably don't need to… probably don't need to panic.
**krajo (Grafana Labs)** 44:05 Yeah, thank you.
**Josh Suereth (Google LLC)** 44:13 Cool.
Alright, so I think… in terms of next steps for the SIG, I love that you're making progress on networks and things. It's unfortunate Daniel had to leave. I think we need to finish up some of the SDK prototypes, and… get those out the door, and then Dimitri's, his last PR around, the, the identity attributes in the protocol. So… I think those are still ongoing. If no one else has any other topics.
I haven't had to make time to make… haven't been able to make progress since last week on anything, so apologies, it's kind of a big holiday here. Look, glad to have awesome conversation, and thanks everybody for joining, but I think we can end early.
Okay.
**Braydon Kains (Google LLC)** 45:08 Everybody.
**Josh Suereth (Google LLC)** 45:09 Alright, we'll see y'all.
**Arve Knudsen (Raintank, Inc. – Grafana Labs)** 45:10 Appreciate it, bye-bye.
