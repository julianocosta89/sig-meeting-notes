SIG: Semantic Conventions SIG
Date: 2026-12-14
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Trask Stalnaker 00:02:41 Let's give… another minute to see if Ludmila is joining, since… Couple of the agenda items are hers.
Hello, hello.
Christophe Kamphaus (jemmic sarl) 00:04:10 Hello.
Trask Stalnaker 00:04:16 Josh, I specifically… Wanted your thoughts on this.
Issue.
And, of course, anybody else, and your cat's thoughts, too. So… We have a, We have a stable metric.
In the Semantic Conventions.
for, JBM Electrics… Jvmgc duration.
So this is stable.
A while ago, we added a new attribute to it.
It's… In development, it's opt-in.
In the upcoming 3.0 Java Instrumentation 3.0 release, we want to… Stabilize this and make it no longer opt-in.
So… from… I know that we can't make it recommended, like.
So it's tricky, then. Like, we can do that in Java.
Technically under, because it's a major version bump.
It's… We can make that breaking change.
But how do we… how do we reflect or allow that In the Semantic Conventions.
Josh Suereth (Google LLC) 00:06:01 I mean, a major version bump.
That's… that's where things get a little awkward here, of like, you're doing a major version bump in Java, you're the only ones that actually deal with the JVM metrics as well. I mean, there is the Go Collector, but, you know.
I… don't they… don't they collect metrics about Java? I don't remember.
Trask Stalnaker 00:06:25 They… if they don't currently, they may choose to in the future. Or the… also, there's the OB.
Josh Suereth (Google LLC) 00:06:33 Yeah, well, there was… there was the JMX thing that I… I think technically you own as well.
Because they used a component from Java to cool job of metrics, but yeah. So that's… that's where, yes, you can do it totally safely in your agent, because you're bumping the major version.
In SemComf, that gets into our age-old, we have one version number for all these things.
So… should we bump our major version number of SemConv for this kind of a change?
It'd be nice if we could just do so for the JBM metrics, because that's really what you're doing.
Trask Stalnaker 00:07:15 Right.
So what was my… I… Proposed something… weaker.
Just… Basically documenting in the, Semantic Conventions that, you may emit it by default.
If you, you know, take a major version bump.
Josh Suereth (Google LLC) 00:07:49 I… like, I'm actually fine with that, because that matches our stability requirements, right? Like, stability requirements is, if you're going to make a change that could break your learning setup, it has to be a major version bump. You're saying instrumentations may do this if they do the right thing for their users by putting that major version bump so they know it's coming.
Like, I'm totally on fine with this as an exception, and then if we ever do a major version bump in Semcov, we can remove the exception and pop it to… Recommended, or, you know, required, or whatever you need.
Trask Stalnaker 00:08:24 Cool.
Yeah, I think, because, I mean, that's a good point about, If we took the… Semantic Conventions into Java, on the JVM Semantic Conventions, I guess we'd have to decide if we want to take it into the core Java repo or the Java instrumentation repo, where we do the major version bumps.
But I'm not sure I want to tackle that right now, if this exception is good enough.
Josh Suereth (Google LLC) 00:09:05 It does render fine on the markdown, right? Sorry, my cat really wants attention now, so if I get disconnected, it's because she pulled out all my cables.
Trask Stalnaker 00:09:13 Yeah, it just updates the, the note on the JVM GC cause, so, we would stabilize it.
But it would stay as opt-in on the metric.
With an exception That instrumentations may… Emit it by default in a new major version.
Josh Suereth (Google LLC) 00:09:42 I mean, that… this seems like the best… the best of all worlds to me. The only thing I would say is maybe we want to, in our stability guidelines around SEMCOM, I don't remember where… how easy they are for normal people to read, because I think it's split between our repo and the spec repo.
But we could just make this be a thing that you're allowed to do with metrics, right? So if you have an opt-in.
and you're gonna stabilize it. You can allow instruments to treat it as recommended or required.
after a major version bump, even though SemComf will reserve the previous thing so that consumers of the data know that, you know, you might see for the same SEMCOM version, you might see it not there or there.
Trask Stalnaker 00:10:26 Yeah, I will… I'll do that. I think that's a good idea, because, as you can see, even Copilot didn't like my, language, because it cites the, the, That this is not allowed.
Currently under the guidance.
Josh Suereth (Google LLC) 00:10:47 doing a schema transformation moratorium… oh, that's from the mor… the mor… the way the moratorium.
Trask Stalnaker 00:10:52 It's great.
Josh Suereth (Google LLC) 00:10:54 Yeah, we need to get rid of the moratorium, I think shortly, so… That's fun.
It's okay.
Trask Stalnaker 00:11:03 So that was… I misread that, yes.
Josh Suereth (Google LLC) 00:11:06 No, it'd be totally allowed if it wasn't for the moratorium, but the moratorium literally says you can't make any changes.
Trask Stalnaker 00:11:14 Okay.
Liudmila Molkova 00:11:16 I think moratorium says that you cannot rename.
Or do I rely on schema transformations, but schema transformations would never… Solve this problem.
I was going to say, or Trask, remember I created some issue for the database.
And I cannot remember what it was, but it was the same story.
We were saying that for this, like, we wanted to make a braking change.
And it's…
Trask Stalnaker 00:11:43 Was that the error code, status code?
Ding.
Liudmila Molkova 00:11:48 I think so.
Trask Stalnaker 00:11:51 I think we changed… we might… I think we changed our mind, there was something about only omitting… Yeah, I think maybe we changed our mind about that.
If I'm remembering the right one.
Liudmila Molkova 00:12:13 Yeah, I think, what I'm saying, that it's a common… Story.
Probably this exception will happen over and over again.
Trask Stalnaker 00:12:25 Okay, so let's give me, action item… oh.
So this one is… Post background is that.
Cool.
Thank y'all.
Let's go on, Ludmila.
Liudmila Molkova 00:13:08 Yeah, so I have a giant, Monster PR that is, mostly generated, and, it switches the… registry.
2… Schema V2, sorry, not the YAMRO, but the output. So it switches the… Weaver registry generate two V2 templates from the Weaver packages.
There are… some, changes, Yeah, so the… the core… the core thing to call out, we don't render attribute groups anymore, we render the… The REM file.
Sorry.
Let me start over.
So the… most of the things you see in the MD is a change of… links. There should be no substantial changes, and there are 4 PRs there, and we can review PRs one by one, because all the generated stuff is in the last two.
Sorry, not PRs, commits.
Only two first commits are substantial, from… Yeah, so, these are the things, the changes to templates. We keep the snippets for now, just to separate things, and we switch to the Weaver packages templates.
for the registry.
The registry changes its shape to, different structure.
So, we used to have… Duh… Yeah, maybe, you can open the… PR description?
Hmm.
Trask Stalnaker 00:15:23 Sure.
Liudmila Molkova 00:15:27 Yeah, so what we have today, that we have docs Registry, and there is a handwritten README, and then everything under attributes, and everything under entities.
is generated.
The change, is that we have per namespace.
So we have the, I think everything under registry is generated.
There is an index in README, there is some index in entities, and then It's what we had before.
to just keep it close, we can reconsider removing it or whatever. But anyway, so the substantial change is that we generate the READMEMD file. It contains index of attributes and signals under.
And then there is entities which contains a list of entities.
This is what we have today in the viewer packages, and this is what we've been discussing before. In parallel.
In GenAI, we kinda landed on slightly different layout.
So maybe, Trask, would you mind opening, or I can drive however you prefer? Maybe I wanted to show the Semantic Conventions PR, and layout there.
as the.
Trask Stalnaker 00:16:50 Yeah, I'm here. Why don't you drive? Yeah.
Liudmila Molkova 00:16:52 Okay.
We miss shook?
Okay, so this is the design we are lending in Semcon Gen AI.
So… there is a registry.
And… let's pick something substantial.
So, there is the namespace folder.
And there is a registry under.
And… Everything under registry, most of it is generated.
So, it's… handwritten docs, For example, here… Let's pick something more interesting.
So, the handwritten docs to not contain Amy… generated Signal definitions. This describes an operation.
This says, okay, for this operation, here is an example of this operation, here's what this operation is, and here are the signals that we defined for this operation.
And if we click here… Then we get to the individual span.
Which is the fully generated.
What we found is it makes much easier… it's currently hard to navigate in the dock, which contains all the spans, or all the metrics.
Like, if you search for an attribute, you don't know which signal it is. The GitHub doesn't show you which signal you are reviewing, if it's generated stuff.
And also, like, mixing handwritten and generated things in one file.
Makes it harder to review and see, okay, what was the source of the truth.
So, essentially, Because it's so huge, everything we generate, we kinda discussed that we want per signal.
in the registry.
And here, we're also generating everything in some conf. We also should But… It's just not what we do today, and I don't want to, like, redesign the world and, do things.
That were… are not there.
Anyway, so this staff is generated, this is the index of everything.
And the handwritten things intend to only link there.
Snippets are still supported, but Josh, you will like it.
The… this… the… we have JQ modules now, and here I'm defining the repo via JQ module. That simplifies the softball query that otherwise I would need to write.
Josh Suereth (Google LLC) 00:20:39 That's…
Liudmila Molkova 00:20:40 Hajjesh.
Josh Suereth (Google LLC) 00:20:41 Oh, I was gonna say, that… that actually makes me really happy that that's working now, because… it's… it means that you can make it even nicer, and I don't have to write any more code in Weaver. Anyway, Main thing I wanted to ask was, more about OpenTelemetry I.O.
I did approve this, because I think this is awesome. This is really good work. This is, the culmination of what we've been trying to build towards, right? But, redirects.
from the existing OpenTelemetry I.O. links. I know that they care about that, and there's, like, a bunch of errors from OpenTelemetry I.O. Are we worried? Like, is this… Is that something you already had in here, or is that something that we need to just… Have something go through and look for all of them and make a redirect header in all of these files.
Liudmila Molkova 00:21:32 It should already work. I don't remember the exact place, but… Oh, there is some, some place for the redirects.
Josh Suereth (Google LLC) 00:21:45 Yeah, you can specify it in the head, like, the front matter.
Right?
I was just curious, I spot-checked, like, 2 or 3, and I didn't see any, I just might have looked in the wrong file.
Right.
Liudmila Molkova 00:21:57 There is this central place we can put them in.
Josh Suereth (Google LLC) 00:22:01 Oh, okay.
Liudmila Molkova 00:22:03 And they, they are there. I think it's some README, somewhere in the registry.
Josh Suereth (Google LLC) 00:22:09 It's at the top level or something, yeah. I'll look it up and look at it offline. That's all… as long as you have them, that's all I wanted to make sure of, because I know that that breaks the OpenTelemetry I.O, like, pipeline if we don't do that.
Liudmila Molkova 00:22:22 Oh, I think this… this are the…
Josh Suereth (Google LLC) 00:22:26 Yeah, there they are. Okay Cool.
Liudmila Molkova 00:22:31 Yeah.
So, I was thinking, for… For us here.
Do we want to… try to do more, and adopt, what we've done in GenAI, we are fine. Let's pick something where we have some entities.
Kubernetes.
entities.
So, how many entities do we have in Kubernetes?
A few.
Quite a few.
So… On one hand, it's okay to navigate.
On the other hand, it's… it would have all the same problems.
do we want to switch to per signal?
Do we prefer… All the signals in one file here.
Or we don't care.
Trask Stalnaker 00:23:45 I really like where the GenAI repo landed for the GenAI repo.
Because we have so many spans and so many, under a single domain.
But I feel less strongly in the core repo.
Liudmila Molkova 00:24:07 Yeah, the reason I.
Trask Stalnaker 00:24:08 I would be happy either way here.
Liudmila Molkova 00:24:10 Yeah. The reason I didn't pursue it… So remember, in Gen AI, we have the… Top level, namespace, Aww.
Like, the folder.
Gen, needs to exist for everything.
Because there are the handwritten stuff and generated stuff under each namespace.
If we did it here… So, notice how many we have. Well, maybe one and a half pages.
If I look here… We have way more namespaces.
And some of them only contain attributes like security rule, or, I don't know, signal, or… And then, if we did the same structure.
completely the same in this repo, then we would end up with a lot of clicking through and not finding what you're looking for. So this is why I didn't pursue it right away. I think we can still figure out how to do it better.
But maybe we'll stay… Close to what we have, and we can switch over.
If we want.
Later on.
Trask Stalnaker 00:25:29 Sounds good.
Christophe Kamphaus (jemmic sarl) 00:25:32 Yeah, makes sense.
I have another question related to Hotel I.O.
Does this also work towards the, federated, documentation, reorganization.
Liudmila Molkova 00:25:49 Not quite… doesn't contribute directly, so I… it contributes in a sense that as we're moving to V2, we are making federation easier.
And, VWERP working on V2 as a dependency of V2 is a little bit easier than when you mix things, but in general, it doesn't help. It's just that I… I probably dropped the ball on the Federation, because… I decided to finish the previous efforts first.
On the tele federation.
But if you would like to work on this, Christophe, I think where we landed is that we probably need an Uber registry somewhere here in Semconf. We wouldn't publish it, but we would have it, we would, generate it all, we can check it all.
And this is what would go to a teleo, and this is where we would merge namespaces and definitions from different registers together.
Maybe you've lost Christoph.
He hated the idea so much.
Okay, I'm not working with these people anymore.
Okay, hope he will come back… So, it sounds like… We're moving on with… this?
I…
Trask Stalnaker 00:27:32 Looks like you've got approvals to merge.
Liudmila Molkova 00:27:35 Okay.
There are conflicts. There will be a lot of conflicts, but… Yeah.
Trask Stalnaker 00:27:42 Yeah.
Liudmila Molkova 00:27:45 Cool! So, is Kristen back?
That's good.
So, while I have you here, I have a couple of other topics slightly related.
So, signal requirement levels. We added signal requirement levels in V2.
But they've got, some reasonable pushback. David Dash Paul was… Pointing out that they describe something ambiguous.
So I think this is the issue, and if we can summarize… Then that, when we say that, let's say.
A span is opt-in. What does it mean? It can be opt-in because it's experimental in stable conventions, it can be opt-in because it's part of… it's too noisy, and it's part of the, like, verbose operation.
That we don't want on by default. It can be obtained for… Whatever other reasons.
And… it's not something, like, the devit's point was that we should be grounded to something defined in the spec.
For example, for metrics, we now have obtain advisory parameter, and… This advisory parameter is a different thing than, let's say, instrumentation configuration option.
So we probably want to express it more precisely than just the requirement level opt-in.
And what we, essentially landed on.
is, In a sec… Sorry.
I thought I… I did it.
Oh, I did.
So… Ideally, we should have this.
as first class… property in Weaver. But.
This is experimental. This is not stable in spec.
we should not put it in the Weaver schema, and we also know that there are some discussions, me and David are… we had a lot of discussions on the design for this API, because ideally… well, this is where opinions differ. This is what's currently in the spec.
But we kind of want to pursue, in the TC we discussed it, some form of the design that's more expressive. We don't know if we want it to be more expressive, we don't want if it should… we don't know if it should apply to all signals, but ideally, maybe… The… we should have some form of level, thinking about, let's say, collector metric levels, the detailed the… Something else… And, they have 3.
Default, on by default.
Trask Stalnaker 00:31:25 Minimal.
Liudmila Molkova 00:31:26 guilt and something else. A minimal, oh yeah, essential.
Trask Stalnaker 00:31:28 I don't know, I'm just guessing.
Liudmila Molkova 00:31:31 So this is probably not the final design that we will have in this pack, because it's controversial.
Giuliano, I think Costa wanted to send an OTAP to discuss it for Spence as well.
So, all this to say that I don't want to make it the first class property in Weaver, because we don't know how this would look like, and this makes it a good candidate for the annotations.
For now.
So the proposal is we drop the requirement level, from the schema. We will keep supporting it in Weaver, it should not be, like, totally breaking, we would just probably ignore it for the signals only.
We would, in SemConf, we're already switching to annotations like this.
They would apply to both versions of the schema, because they are notations.
We would render them with templates rather than with pros, as we did today.
And we will polish this design over time, but… We also document that… For metrics, this opt-in means advisory parameter in metrics.
Trask Stalnaker 00:33:03 Did we, is that stabilized yet?
Liudmila Molkova 00:33:06 - no, and that's the point why it's not… in the.
Trask Stalnaker 00:33:11 Oh, okay, I see.
Liudmila Molkova 00:33:14 Not stabilized and controversial, this is probably not the final shape of this API.
Trask Stalnaker 00:33:20 Okay.
And this is, what… Where are… what's the motivation for adding it into SEMCONC at this point?
Liudmila Molkova 00:33:34 It's already in someconf, it's just not formalized.
And…
Trask Stalnaker 00:33:40 Oh…
Liudmila Molkova 00:33:42 And it applies to metrics and entities. We have plenty of entities that are also opting in text, not in schema.
The motivation, so my main motivation is that, we would like to call the definition schema in Weaver's table soon.
I think we want RC this year, and we're super close, and this is one of the Cleanups, and the final decisions we need to make.
Trask Stalnaker 00:34:15 We can't make it… Until it's been decided at the spec level.
Liudmila Molkova 00:34:24 The decision I'm trying to make is to drop her signal requirement level from the schema.
For now. Maybe it'll come back later.
Once the spec is stabilized.
Whatever it would be.
Trask Stalnaker 00:34:40 But currently, You're showing it's manually rendered here.
Anyways… Oh, in the YAML, you just want to have some place… somewhere to represent it in the YAML. Can we look at…
Liudmila Molkova 00:34:56 Yes, I want to settle how we represent it in the YAML.
Trask Stalnaker 00:34:59 bikini.
But what are you taking away in the YAML versus…
Liudmila Molkova 00:35:06 Oh, actually nothing, because the schema V1 didn't have requirement levels. It's only the schema V2.
But…
Trask Stalnaker 00:35:16 So I guess what I'm trying to ask is, like, this versus nothing.
Like, do we need to do anything?
Not that I'm against doing this, I'm just trying to understand what's the… why… Where we're trying to go with this.
this PR in particular, because it sounds like it doesn't, this PR doesn't.
If we're not already using that feature, it's not blocking removing it at the Weaver level.
Liudmila Molkova 00:35:44 It's not, but… okay, think about, let's say, Semco and Gen AI, which are on V2U.
And there, we already have requirement levels for metrics, I think.
So we, we don't have to do this in the core repo, but here we probably need to figure out how to do this. It's all over the place here.
And if we agree on that, use an annotation for this. This unblocks Weaver and everybody else who is using V2 Conventions.
Trask Stalnaker 00:36:21 Okay, that makes sense to me.
The other question I have is, can we look at the markdown diffs?
Or one of those.
Liudmila Molkova 00:36:36 Yeah, sorry.
I've lost it.
Christophe Kamphaus (jemmic sarl) 00:36:43 This would also get us closer to completely auto-generate the signals page.
Liudmila Molkova 00:36:50 Right, yes. Thank you, Christophe. You're back.
We've been talking about the generation, the federated registry and Autel.io.
Do you… Want to continue? Or maybe we'll finish this topic, and we will come back to the…
Christophe Kamphaus (jemmic sarl) 00:37:09 I don't know if I, if you heard me, I, just, said one sentence, and then I was gone.
Liudmila Molkova 00:37:19 Oh, okay.
Christophe Kamphaus (jemmic sarl) 00:37:20 I think we were pretty much done on that topic.
Liudmila Molkova 00:37:24 Okay, so let's… let's finish on this one, and if we have time at the end, we can, return back to the Uber registry.
Trask Stalnaker 00:37:35 Okay, thanks. So what's this, in signal requirement level, doc? Do we… I guess what I'm trying to… do we talk about the advisory parameter here?
In Semantic Conventions and, if we do, I mean, do we need to? Like, given that we, like, Should we just describe it?
Not in terms of… the… advisory parameter.
Since that's… I just don't know how much we want to push on, I mean… What are… what are people going to do with that right now?
they're gonna look, and they're gonna see that that advisory parameter's not available in their SDK.
And if we think that might change anyway.
Liudmila Molkova 00:38:34 Okay, so… This one… does not… So what changes?
It used to point to this dog.
Now it points to the… this document.
So… Imagine it's stable, and imagine there are… You can implement TopTIN in 3 different ways. One is… Metric Advisory Parameter, or whatever we will have for spends.
You can write… You can invent instrumentation configuration for yourself, or you can leverage, let's say, experimental opt-in that is more global.
And you… so you either use declarative, configuration, or API, And within declarative configuration, you have a choice. So I think over time, we want to express requirement level more precisely.
do we… are we ready to point to the metric advisor parameter now? Well… you can't convince me that probably it's not a good idea. We can, we can skip it. But… This document itself is in development.
And it kind of makes sense for it to mention. If it's not available, they would switch back to the instrumentation configuration.
Trask Stalnaker 00:40:12 Cool, that… that works for me. I just wanted to… Understand.
Through, I guess the… It makes… only makes me a little nervous, given that there's… Controversy about that.
spec… the future of that spec one, but I kind of like it. I mean, and yeah, we need… we need something to solve that at the spec level, so… If anything, this pushes people to… Think about that.
Liudmila Molkova 00:40:48 Okay.
Trask Stalnaker 00:40:50 So, I'm good with it. Thank you.
Liudmila Molkova 00:40:54 Great.
Thanks, Dan. I will proceed with the VWA changes, and we can keep discussing how it looks like, but I would appreciate reviews and approvals, if you like it.
And, there are a couple of related PRs that are… that don't need a lot of discussion.
So, turns out… If we want to generate the, signals better.
Turns out that we don't render entity notes today.
And they appear in YAML, but they don't appear in Markdown.
And they are… We… there is already a drift, so usually the note we put in the handwritten text and this, so this PR tries to consolidate it, it takes what's written in the markdown, moves it to YAML, and removes the duplication, and summarizes, so it's not, like, a fully mechanical move, it needs some, Review?
But it's, just moves nodes around and adds the entity rendering.
And GT note rendering to mark down.
And the final one, which is probably the smallest and the least controversial, we don't document entities that we use.
So, I, sent a PR to… Document them as a part of our… model README. So it lists… All the annotations, what they control, and where they are defined.
That's it.
Trask Stalnaker 00:42:51 The first one, the, the opt-in PR, looks like it has approvals to merge.
Liudmila Molkova 00:43:02 Nice.
Trask Stalnaker 00:43:03 So…
Liudmila Molkova 00:43:03 I'll merge it then.
Trask Stalnaker 00:43:07 And I will look at the other two.
Liudmila Molkova 00:43:12 Thank you.
That's all I had, passing it back, Lewis or Ethan, do you want to present?
Ethan Gracer 00:43:23 Sure, hi everybody. I know I'm a new face. I work with Lewis, on the Datadog side.
She wasn't able to make it today, but I know she has this PR open, and I've… looks like there's some discussion on it, just curious where, Like, where we are in the flow, and if there's anything y'all need from us to… To keep it moving forward.
Trask Stalnaker 00:43:57 I think Lewis has done… Everything… Here, it's just waiting on reviewers.
Myself included.
Ethan Gracer 00:44:13 Gotcha. Is there, like, I don't know what I'm asking, necessarily, but, like, what is the process for, like, do we need to reach out to folks?
like… do we… do we wait? Like, is there anything for us to do? How… how does… how does a PR approval work?
Trask Stalnaker 00:44:35 Yeah, for this one, I would say just ping me on Slack, bug… you may as well just bug me async on Slack. I feel bad that Lewis joins this meeting every couple weeks to check in on this, and I think I suspect the other approvers are just waiting for me as the so-called Microsoft representative here.
Ethan Gracer 00:45:02 Oh, interesting, because it's an Azure-related change.
Trask Stalnaker 00:45:06 Right, right.
Ethan Gracer 00:45:07 Yeah. Okay. Is that the… on the hotel Slack, is that the best way to…
Trask Stalnaker 00:45:13 Yeah, the CNCF, yep.
Ethan Gracer 00:45:15 Okay, perfect. I'll let her know.
Awesome.
Cool, that's all I had.
Trask Stalnaker 00:45:28 Alright, last we've got release prep.
I think, Joao, or Christophe?
We're working on it? Yes.
Joao G. (Dynatrace) 00:45:41 Yeah, put it together, put it in the PR today. There were some small issues that I… that I… that I found, but it's already merged, so the prep PR is good to… good to review.
Christophe Kamphaus (jemmic sarl) 00:45:54 Yeah, I reviewed those.
Trask Stalnaker 00:46:00 Yeah, looks like… yeah, looks like you can approve it, and oh, Josh just… Beat you to the second approval.
Joao G. (Dynatrace) 00:46:08 I was going to do that, but it felt weird still, so I didn't do it.
Trask Stalnaker 00:46:12 But okay.
Joao G. (Dynatrace) 00:46:15 Okay, I'll… I'll move forward.
Trask Stalnaker 00:46:18 My theory on that is we have approved the workflow, like, for workflows that open PRs, we've approved those workflows, and therefore, when you dispatch one of the workflows to create a PR, that's not You. That is.
Joao G. (Dynatrace) 00:46:38 Yeah, exactly a lot, so…
Trask Stalnaker 00:46:40 Yeah, yeah.
Joao G. (Dynatrace) 00:46:41 Exactly right.
Excuse me.
100.
Liudmila Molkova 00:46:49 If you leave a comment on this PR to fix something in the changelog?
And you auto, you apply the suggestion from yourself.
Can you still approve? Is it still gone?
Trask Stalnaker 00:47:00 Yes.
Joao G. (Dynatrace) 00:47:02 Yeah, I almost did it, because it found some small issue with the change log.
And then I was like, okay, I'm just gonna close and open another one. It's gonna look so weird.
Brutal.
Trask Stalnaker 00:47:15 Yeah, I think it's fine.
Joao G. (Dynatrace) 00:47:19 It was also the first time that, this, dash dev structure shows up in the schema, so I also was a bit confused by that, but looks like it's all intentional.
Everything seems to work as… it was only, it was only all that the fix was that, The link in the manifest was rendering, because the link is so long, it runs in the next line, and then the check… check failed, but that's also fixed now.
Liudmila Molkova 00:47:55 Oh, interesting, okay.
Joao G. (Dynatrace) 00:47:58 Yeah, yeah, it's this, you know, like, this, either the pipe or the… The greater sign, so it goes to the next line, and then it failed.
Liudmila Molkova 00:48:08 Oh, so we probably… How did you fix it?
Just manually updated?
Joao G. (Dynatrace) 00:48:15 No, no, the fixed script that generates the…
Liudmila Molkova 00:48:19 Oh, nice.
Joao G. (Dynatrace) 00:48:20 The script that does the checking, you know, checks for also the link in the next line.
Christophe Kamphaus (jemmic sarl) 00:48:25 Yeah, I had to,
Joao G. (Dynatrace) 00:48:26 AI did it.
Christophe Kamphaus (jemmic sarl) 00:48:27 Brush up my org knowledge on that one.
Joao G. (Dynatrace) 00:48:30 Yeah, yeah, exactly.
Yes.
Christophe Kamphaus (jemmic sarl) 00:48:37 Yeah, I saw Adriana's message in Slack.
for the one-minute video for Graduated.
projects.
I thought about recording a video where I present the Semantic Conventions Conformance Project.
Trask Stalnaker 00:48:54 Yeah, do it.
Christophe Kamphaus (jemmic sarl) 00:48:56 Will do.
Trask Stalnaker 00:48:59 Cool.
Liudmila Molkova 00:49:06 Yeah, should we talk about the hotel AO, or are we good?
So mostly what we've… what we want is to figure out how to render the different semantic conventions that are hosted in our tel together, and I dropped the ball there, We discussed that… were wanted.
an Uber registry in Semconf, or Hotel.io? Well, probably not. We would render it there, we would apply checks there, that there are no conflicts, for example, or whatever, and then the outcome of this registry would go to Hotel.io.
I didn't build any prototypes yet, I dropped the ball, I worked on other things, but if anybody wants to pick it up.
It's all yours.
Josh Suereth (Google LLC) 00:50:03 I ended a different agenda topic, which is also something I dropped the ball on, Ludmila, so… I don't want to detract from what you have, but I… I will say with that, Is… can we split that in half, or is that, like, all one thing?
the OpenTelemTrio work. Do you think it's, like, a one person has to do all of it end-to-end, or is it, like, something you can take a piece of and split apart?
Liudmila Molkova 00:50:33 Oh, it's probably splittable.
So I can, I don't know, write a plan and try to split it up, and if people want to work on this, they can work on smaller pieces.
Josh Suereth (Google LLC) 00:50:43 If you get the plan and an issue, I might be able to take a small piece of it.
is what I am offering. I don't think I can take the whole thing, though, with all the stuff I put on my plate.
Liudmila Molkova 00:50:57 Yeah.
How do we feel as maintainers? So we have, the big project that we started, and it's slowly… we're slowly burning through it, is the switch to V2.
And also, this would be a smaller, but still big project to make it work with Hotel.io.
how do we feel about having two of those big projects together? I… I'm guilty of starting them together, but, like, I myself cannot, Do both at one time.
I'd rather… well, I'm saying, I'd rather finish the V2 switch.
Trask Stalnaker 00:51:37 what happens if we switch to V2 and we don't do anything on the Otello I.O. side? Does everything just still work as normal?
Josh Suereth (Google LLC) 00:51:49 So, the main… the main thing we want from OpenTelemetry I.O. is, When you see… schema URL.
in telemetry, we want to give you access, like, a fast, efficient way to access that data. So it is optional, you can still get access to it, but it's a little awkward right now, because the URLs are, like, going to be somewhat fake, right? Or, like, what's in there is going to not really be Semantic Conventions. So, I think this is more a, I think in terms of sequencing, what Ludmila's doing is the highest priority thing, and the OpenClump Trio is, like, the next thing, but… Yeah, it's, it's, it's… It's a nice-to-have, I guess is what I'd say. The only thing it breaks is it makes using Weaver for, distributed SemCom things a little awkward, because you can't just point at the schema URL straight up as your dependency.
you have to point at our repo, and then a version number, which is not quite the same thing as the URL that shows up in your OTLP.
Liudmila Molkova 00:52:54 Well, maybe this we can pursue. So, like, it's a smaller change, and we can probably, convince our tele people to just host the schema URLs properly. Also.
I think this will happen with this release.
Because we will start publishing the schemas.
in the dash dev thing, in the schemas folder, and it would just magically make it hosted on a tele. So we will have published, properly published schema URL with this release.
Josh Suereth (Google LLC) 00:53:29 Oh, okay.
Liudmila Molkova 00:53:29 But… So I think what's the problem? First, nobody else can, right? We still need to figure out for Gen AI, and we'll figure it out.
But the problem today is that when… since we federated some parts of semantic conventions, GenAI does not have anything on that LIO. It's just the old SUMConf pointing to the new repo. Same for the client, and this is bad, but maybe this is the hard dependency for GenAI to get stable.
So could they… we should have public docs.
Josh Suereth (Google LLC) 00:54:11 If you have an issue that describes this Liudmila, I can pick up a piece of it.
And see if I can start making some progress.
Liudmila Molkova 00:54:18 I have, yeah, I'll send it your way. I have the whole PR that I just need to tell all your people to bless.
Josh Suereth (Google LLC) 00:54:25 Yeah.
I'll see what I can do.
Liudmila Molkova 00:54:28 Okay, thanks.
Josh Suereth (Google LLC) 00:54:29 If it's okay with the last 5 minutes, can we talk about Cloud Semantic Conventions?
Liudmila Molkova 00:54:36 Yeah.
Josh Suereth (Google LLC) 00:54:37 Okay, so I have a, I spent time, obviously, with agents, trying to collect all the open issues we have, and then yell at them when they would, like, hallucinate crap. Here's the four priorities I think we have for cloud Semantic Conventions after doing that research.
But I haven't made it super human-readable yet, but I plan to post this… My plan was to do it in the new year, but I'm fine talking about it, because I don't know if I will be at the next meeting that we still… I don't remember if this is our last meeting or if next is our last meeting, but I plan to take a very long holiday break.
And then pick off all the things I want to kick off. But here's the proposed priorities, which is we want to.
Trask Stalnaker 00:55:16 We're off next… we're off next week.
Josh Suereth (Google LLC) 00:55:19 We're off next week. Okay, so this is the last time for me to talk to you about it, yeah, before the… Before the new year. But, the proposal is we want to stabilize things that people actually depend on. So, cloud provider, cloud availability zone, cloud region, cloud account ID. We want to look at the ones that are actually used by users and try to stabilize those, even if maybe they don't look super great, or we're not kind of happy with them.
Because I think it's better to be stable than to be perfect.
is, like, is priority number one. By the way, some of these priorities are literally at odds with each other, okay? Priority number two is we want to centralize and formalize cloud resource IDs. So right now.
We just want to make sure that the description for what a resource ID is, is normalized in OTEL, so if you're going to use, cloud… Whatever, that we don't have a different I… that we have some sort of consolidation around how you talk about an ARN, or a GCP resource, or an Azure ARM resource ID, or OCID, OCIDs, that kind of crap. Like, it'd be nice if we're going to say there's a cloud convention that you reuse, where there's a cloud.resource ID, that it means the same thing across all the clouds.
And that we have a way for you to account for the different actual resource ID across all the clouds.
The third thing is to figure out how to model availability zone regions and cloud components. Right now, the resource attributes are somewhat awkward about when… how they interact with entities and what they really mean. The biggest one is, it turns out for, at least in GCP, You can have more than one availability zone for the same resource.
So you can have a managed instance group that you are a part of, which is an Availability Zone A, and you can be in Availability Zone B, and the A is Managing B, We also do this with Kubernetes clusters, apparently, where you can have… A cluster that has a node in a different resource, or zone?
That's… things I learned that are exciting that we need to figure out what we want to do and how we want to model them. So that's… that's priority number three. And the last one is, we want a sustainable triage around onboarding.
cloud. So we want to make sure we have people who can review these cloud PRs, and we want to make sure that we have people who can review Azure, so it's not just Trask for everything.
We want to make sure that we have people who can do AWS, people who can do GCP, people who can do Heroku, people who can do, what, the HashiCore stuff, you know, IBM, whatever, Alibaba. So we want to make sure that we have a way to pull these in, and that there are owners on all the repos. So that's… the four things. So, real quick.
Are we missing anything you think is high priority? Is there anything here I should cut?
And, is there anything here you disagree with?
Liudmila Molkova 00:58:27 We usually discover hairy problems once we start.
Trask Stalnaker 00:58:33 Oh, I was gonna say…
Josh Suereth (Google LLC) 00:58:34 Great problem, by the way. That's the one I'm not looking forward to trying to figure a solution to. Go ahead.
Trask Stalnaker 00:58:39 I 100% agree with getting the ball rolling and getting a… a SIG Established for it, and getting people, you know, try to build up staffing and get it kicked off.
Josh Suereth (Google LLC) 00:58:55 Do you think the scope is too large? Like, that's the… the main thing I was trying to figure out is, do we make the SIG limited to only cloud.x, or do we take ownership of cloud.x, Azure.x, gcp.x? Like, do we… do we… where's the line here?
Trask Stalnaker 00:59:14 I think we can, I think it's good to have a Phase 1, Phase 2, like, breakout of the SIG roadmap.
And so we could break it out that way. I think we still…
Josh Suereth (Google LLC) 00:59:29 Well…
Trask Stalnaker 00:59:30 Want and need representation from different… cloud providers for the… even just the phase one of the Cloud Dot.
Josh Suereth (Google LLC) 00:59:39 Well, let me be honest, I think I am only going to be able to propose a Phase 1, so I want anything that you would consider Phase 2 out of scope. So if there's anything in here you don't think is part of Phase 1, it's cut, right? Like, I want the proposal to be highly Highly optimized to what we think we really, really need to get done here.
Is, is my, my intention.
I… because I think a Phase 2 is just, effectively, you're going to make a second proposal.
And things will change. So, like, it's not even worth writing down. It's worth just saying, we're not going to do that right now.
Go ahead, Ludmila.
Liudmila Molkova 01:00:17 So it sounds like, this is mostly… stabilizing, like, practically speaking, from the user perspective. So, they should be able to install some cloud detectors, and they would be able to produce some stable stuff by default. And maybe it's just the cloud.star, but, we should still have a very good idea of how… what this cloud.resourceID looks like in different providers, and probably we should still stabilize some refinements for the cloud entity for these providers. Not necessarily anything custom for these providers.
Josh Suereth (Google LLC) 01:00:59 Yeah, okay, so I think the way I'll phrase this is what's in scope is trying to stabilize the resource detectors that are in the collector around cloud.
And then cloud-based resource detectors that are in key OpenTelemetry instrumentation libraries. I want to limit that one a little bit, because when I did some research, there's a lot of differences to how those work. So I actually start with the collector being the foundation.
And my cat unplugged my audio, so that's probably a good time for us to quit, because I can't hear anything anymore.
Have a great holiday, everybody!
Trask Stalnaker 01:01:36 Alright.
Bye, y'all.
Christophe Kamphaus (jemmic sarl) 01:01:38 Bye. You too.
Armin (Dynatrace) 01:01:40 Bye-bye.
