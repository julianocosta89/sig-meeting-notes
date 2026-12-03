SIG: Arrow SIG
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Laurent Querel 00:03:08 Are you a gun.
Hi, guys?
Joshua MacDonald (Microsoft) 00:04:39 Hello.
Here we are. See, we have an agenda already forming.
Pierre Mariani 00:04:45 Hello, everybody.
Laurent Querel 00:04:47 Perono?
Joshua MacDonald (Microsoft) 00:04:53 So as people arrive, maybe put your agenda item up, put your name up, anything that looks good.
Make this smaller.
Okay, I haven't looked at the issues today. I'm afraid of what I'm gonna see.
Laurent Querel 00:05:16 Me too.
Joshua MacDonald (Microsoft) 00:05:21 Oh, this is, one that Drew wanted to discuss… not…
Drew Relmas 00:05:30 We can do it in regular agenda if you want, I just put it in the triage section because it's very related.
Joshua MacDonald (Microsoft) 00:05:36 Sure, maybe we should start here.
Drew Relmas 00:05:39 Sure.
So, hey everyone, I opened this issue, I had seen an announcement out there about, native GitHub work and GitHub projects, which is a thing that the OpenTelemetry org allows us to create for certain repos. We actually had an OTel Arrow project, but It wasn't really used for anything, and it had a lot of old, unused configuration.
We've kind of done a lot of our own work using the, like, label system as our way of doing issue triage.
But there's a lot of built-in tools in GitHub that should make this a lot easier. One example is, this is… There… you can have, like, boards for specific views of your work, And they have a state well, they have a way to have, like, custom fields on issues that satisfy much the same need as a lot of our manual labeling. So, for example, I took a couple of issues here that were labeled needs discussion.
And you can actually set, like, a real state, and it would help us, like, visualize what needs decision, information, discussion. You can drag and drop issues over to accepted, whatever. It's just a little bit easier for us to work through than the native, like, issue list in the repo.
We can have a similar list for stale, active work. If you go to Open Backlog, Josh, if you're sharing, it's the fourth tab over there.
Another thing it would let us do is basically look at every single open issue, which we have way too many right now. I think there's 300-something. And we can have… Priority, which if you… could you click on, like, one of the priorities that's not, filled in?
So, there's a built-in… actually, this priority comes from the OpenTelemetry organization level. They have, like, a definition of priority that we can use. Triage is obviously those triage values that we Today we do in labels, but we can have a certain field for it. And then finally, status is, again, what you would think.
some of the options you see here are actually, like, a little left over from the original project config, but the ones I think we would stick with would be to do in progress, in review, and, obviously done. So.
this is… if everyone agrees, this is gonna be my kind of, homework over the December timeframe, when things are pretty quiet.
I went ahead and, like, the first 15 issues I saw here, I tried to classify them as, you know, how important are they? Are they ready to be worked on, and is… are they, you know, active? So… To me, I think as the project grows, this might help us, but I'm also… I would also definitely understand if people are scared about, like, introducing unnecessary toil in the way we do issue management, so I'm open to feedback if there's things here that look too structured.
But, yeah, this is… it's not quite ready for today. I just put a few issues in to see what it would look like.
And… If we agreed, I could go through and basically, you know, every issue that's marked needs discussion, I can mark the proper needs discussion field. Like, I can do the migration work myself if we all agreed.
Laurent Querel 00:09:36 I really like the… This project integration, it's really cool.
My opinion, that will add.
We have more and more contributors, more and more issues, and so on.
Drew Relmas 00:09:50 Great. But if anyone else who has, like, worked with GitHub in this way before, if you have ideas or anything, feel free to just DM me on Slack. I don't know if we need to go super into it today, because it's not, you know, fully ready, but this is just… A thing that I thought would help as we approached the 400, issue mark.
And to be clear, like, Josh, on the right-hand side, where it says, like, hotel Arrow prop… where there's the projects link on the side. So that's where you would set status, and then if you open that expander bar, like, there's an arrow.
This is where you do triage.
Oh, and I wanted to say one more thing with Workstream. If you go back to the project tab.
That one?
active work. So this is kind of my attempt at a typical, Scrum board, so we have different work streams. Like, for example, I'm very involved in observability, so I like to be able to see all the different, issues related to observability that are being worked on. So this is just another lens, we can have. So, for example, there's a couple work… like, we can have as many work streams or as few work streams as we want, it's just another way to kind of organize work, and maybe help develop, like.
members of the community who are interested in certain aspects of the project. Maybe, like, owning one of these work streams would be a good Way to, you know, declare ownership.
So, like, I imagine there could be an extensibility work stream. I know Aaron is doing a lot of work on plugins. I know Gokhan is interested in, some of the extensibility things, like extensions, So, anyway.
That's what I got to share.
Laurent Querel 00:11:52 Where are you going?
Joshua MacDonald (Microsoft) 00:11:55 And I've used a epic issue with a bunch of children to reflect a work stream, but I could see putting up a board here for the context propagation work that we're doing.
I also…
Drew Relmas 00:12:09 An example like that… oh, sorry, if you go back… Go ahead.
Joshua MacDonald (Microsoft) 00:12:12 Oh, I just noticed that I pulled from one issue from needs discussion into the one we were into accepted, although it still has triage needs discussion on it.
Drew Relmas 00:12:24 Yeah, so I'm probably gonna go back and, like, remove all the triage labels, because they're not gonna be necessary anymore. It'll just flow with the movements in the project.
Joshua MacDonald (Microsoft) 00:12:37 That makes a lot more sense. Thank you.
Drew Relmas 00:12:42 Okay, but, we don't need to spend more time on it today, we can continue on.
Joshua MacDonald (Microsoft) 00:12:47 And is it true to say that we could use this board as the way that we visualize the triage work ahead of us? Like, these three links take us to various.
Drew Relmas 00:12:57 Yes, absolutely. We would only need one link to the one board page.
Joshua MacDonald (Microsoft) 00:13:02 S.
So, needs discussion for this week. This, I just pulled up while we were talking. Like, this has been discussed two weeks ago.
Looks like Laurent made a comment, and there's no more… Progress on that.
It looks like now we are able to discuss the fact that it is possible to Fail to log during shutdown and report success, even though a log was about to be logged.
That you may have missed.
And it's not really clear how to solve this problem, but at least we have discussed it now.
And we can remove needs discussion.
Okay.
Drew Relmas 00:13:51 Sounds good. So, you can go back to the, the regular links that you use, for this week. I haven't marked everything that's, like, new in here, I was just experimenting. So, I would go back to using the regular issue view that you've… Okay.
Joshua MacDonald (Microsoft) 00:14:08 This looks correct, though, this view of stale.
Okay.
Drew Relmas 00:14:21 So, I.
Joshua MacDonald (Microsoft) 00:14:21 undefined.
Drew Relmas 00:14:22 I'll come back, like, probably in the new year with a… fully ready,
Joshua MacDonald (Microsoft) 00:14:28 Okay.
Then this is the same view… As the one we just had.
Does anyone think we should do this synchronously?
Drew Relmas 00:14:43 Stale? Probably not. It's probably more of a maintainer-triager responsibility to…
Laurent Querel 00:14:49 Yeah.
Joshua MacDonald (Microsoft) 00:14:50 The anxiety is that if we don't do something now, they go away.
Laurent Querel 00:14:57 The, the binary size arm, build training on…
Joshua MacDonald (Microsoft) 00:15:07 Seems like we've made progress on that one.
Laurent Querel 00:15:09 Yes, I think so, yeah, proposal, adoptional, Luma aware. Yeah, this one, I think we should keep it that, the… Yeah, the proposal had optional demo where SOU support, TBPF, blah blah blah. We never finalized this one, but I think it's still interesting, definitely.
Joshua MacDonald (Microsoft) 00:15:30 I think Lalit would agree,
Laurent Querel 00:15:33 Yeah,
Joshua MacDonald (Microsoft) 00:15:35 I don't think we should go through this whole list.
Laurent Querel 00:15:36 Yeah, I think there is way too much there to discuss. Maybe we, yeah, we can, on the… Just send the link on the hotel, Arrow Maintener Plus, as a reminder, and we can work on that.
Joshua MacDonald (Microsoft) 00:15:51 Will do.
Okay, let's move on. And… I think that… There… this is usually an old list that we're… You have been updated.
I don't know what we're expecting to do, but I do see this. Ethan is not with us today, but he's someone who is going to be coming forward with some work on Pluggable arrow representations for us.
So he's been picking up work on Quiver. It looks like… I'm I don't know why this triage deciding label is here.
Laurent Querel 00:16:37 I think it's, Because he posted a message on Hotel Arrow Dev saying that he will create GitHub issue first.
With all the work that they'd like to… integrate Based on the experiment that they did, with this, how it's named? SQL Server, or Flight… Arrow Flight Server, or… For the SQL, the SQL Server team at Microsoft.
So, I think he is just following what he was saying, creating it a visual, making sure that we all agree with that. I think we should read them, not necessarily now, but, We should look at the detail, provide some feedback.
Making sure that it's going in the right direction.
So maybe you can assign, No, I can… I can take care of it.
Joshua MacDonald (Microsoft) 00:17:33 Well, it's a lot of work to go through all these decidings, but I don't think we have enough time to do it in this meeting. I think that probably we should go to the agenda.
So, we'll proceed. So, there was an issue posted on the topic of an OTEL Arrow technical blog. No one's really said no to that, and there has been a request or two in the past that we dug up, on the OTEL Community Repository. We're not the first person to make this request.
And at the same time, there has been some sort of, like, trouble finding maintainers for the OpenTelemetry blog.
So whether we were to use the hotel blog proper, or the hotel community site, the OpenTeometry.io website.
is part of an ongoing discussion. No one's saying, no, we shouldn't have a blog, though, and so at the very least, we could put one together using the GitHub Actions mechanism to publish to sites.
That we control at least our own site.
I think it would make things complicated with our benchmarks, which also use publishing to the sites, but from a different branch than main. So, there's some technical challenges there. I think… I'm following up. My main concern is that there won't be a lot of drive to write content or review content.
But I think we're all open to it.
Laurent Querel 00:18:57 Yeah, in my opinion, we should, so the… I was not aware of the… Possible conflict with the pages regarding the… The benchmark, the different benchmark pages that we already have.
But definitively, I think we… we should, create this technical blog.
As, gitled pages in this project.
And, encourage maintainer and contributor to, to have their, Obviously, the… under… with a review mechanism, but making sure that we can, Publish, very interesting, Technical solution, design, and so on.
That will be definitively great, in my opinion.
Joshua MacDonald (Microsoft) 00:19:50 So, the collector maintainers also asked this question once.
And… Does anyone here have a strong interest in maybe being involved in this type of work? The site's automation that we might want to create a blog?
Laurent Querel 00:20:11 If there is no one, I can try to work on that, but I will definitely appreciate anyone that wants to work on that.
Gokhan Uslu 00:20:20 I would like to look into it. I don't know what it takes, but I'm gonna look into it and see if I can comment.
Laurent Querel 00:20:28 Okay, great.
Joshua MacDonald (Microsoft) 00:20:30 Thank you, Gokhan. Alright.
Laurent Querel 00:20:32 True.
Joshua MacDonald (Microsoft) 00:20:35 Cool. Alright, next item up, we have a new stack of PRs about semantic conventions. Laurent.
Laurent Querel 00:20:43 Yeah. Can I share my screen?
Joshua MacDonald (Microsoft) 00:20:45 Yes, please.
Laurent Querel 00:20:49 Okay, Let me resize a bit… Okay, so there is, not this one, this one.
So there is, this new stack, that started a long time ago, in fact, and, and recently, Bartek started to create a PR Focused more on the metric side.
Generating semantic conventions for the internal matrix.
And seeing that, I was, thinking, okay, why not, Continue the work that we initially created, which was broader, with a broader scope.
Because the goal was to cover To cover every… every signal, from matrix, events, and also including the definition of the entities, and the relationship.
So what I did is, basically, based on this, old PR, which, needs to be closed now, I will do that later, I basically, split that into… 5… Branches, part of the same stack.
The first one is about, Some automation that will look at the values, declaration of events and metric set, and create, the corresponding, semantic convention V2 registry, compatible with Weaver.
So, what you see here, this gigantic Pierre for this first part, this first branch of the stack.
Is… is mostly, a long list of, semantic convention, for the events and, and for the metrics. So that's… or relatively mechanical, so the… in terms of review, in fact, this, this Pierre is not too complicated.
So once we have that, we… the goal is the following. Second step is to make sure that we… We basically check that the semantic conversion is correct, and also, we check that, during the unit test and the integration test.
We… we can… Figure out if there is a mismatch between the existing instrumentation And, this declared the semantic Convention Registry.
So we are sure that we are in sync between the semantic convention registry and whatever signal produced by the system.
And for that, we can use the Weaver LifeShake system.
The… the SERP Pierre is an entity graph, I think it's… what I want to do with that is, To use that as a way to let people discover the internal, instrumentation of this project.
So there is an example here.
So this entire SVG file is fully generated via Weber.
on the semantic convention.
That we, we have now for this project.
And the way that it's organized, it's not a classic way of organizing a semantic convention. It's because we are following an entity-based model.
So everything in our case, every signal, matrix, and event are, in fact, attached to a specific entity.
So the… in order to create this signal catalog, we can first represent this entity map.
entities, or I should say, internal entities are, they have some relationship together.
So we have, at the top level, we have the engine, then we have the controller, controller of pipelines, pipelines have multiple nodes, they have flow, they have extension, and so on.
So… So it's not, it's not like in the embedded UI, where you have a representation of pipeline, and they are represented effectively, a pipeline that is running. Here, it's more a static representation of those entities and how they are related together. And then you can select a specific node into this, into this hierarchy of entities, and look at the various signal, either event, metric set.
So if you look, for example, at the flow, you will see that there is no event, but there is four metrics set. You click on that, and you can… you can look at the various attributes, and if this attribute is… Defined as an enum, you can see the various values.
You can look at, So there is a search box, so you can search either per entity or globally, and you can see the… The chef cool text.
So in this case, the attribute related to this hierarchy of entities, so flow being part of the pipeline, being part of controller, being part of engine, you will retrieve here all the… the identifying attributes, and if there is any descriptive attributes. Right now, we don't really have this, differentiation between descriptive attributes and IoTifying attributes, but that's something that will come With the work that, Jack is doing also regarding the, the RFC, on the entity, entity, work.
But there's, yeah, so I think that's enough on the quantity map and signal catalog.
Then, the… the next two PR are… once we have this semantic convention registry, That is initially derived from the code that we have.
then what we can do is remove the code related to this existing client SDK, which was… initially manually implemented, then AI-assisted implemented.
To become fully generated from the semantic convention.
And, that's the PR4 and PR5, where, with Weaver, we could take the semantic convention, so when we have to add a new event, or a new metric, or a new metric set, we can just go to the semantic convention, declare that as a YAML, a set of… signal or entities, and then automatically, Weaver will generate the type-safe client SDK, Which initially will basically mimic, exactly what the microsystem was doing today.
So we… I don't expect any change in the behavior or in the performance.
And we could imagine that, some follow-up after this stack, where we could start to have some improvement in the SDK, in terms of implementation? Reducing even more allocation, or improving the way that we define the… the code of this SDK, for example, bypassing the OTLP representation for events and going directly to a tap, this kind of thing.
So that's, the focus, or the goal of this stack. I don't know if there is any, Feedback on that, or question?
Joshua MacDonald (Microsoft) 00:29:10 support this?
Drew Relmas 00:29:11 but it's awesome to see. That's all.
Laurent Querel 00:29:14 We talked about that for a long time in this project, and I think now we are ready to… To go in this direction, And, yeah, I think that would be great.
And that… that's… once we… we… we have those things, the two, SDKs, type-safe SDKs, I think we are not too far from having a fully functional client SDK.
that people can use in the Rust ecosystem, leveraging some… I mean, we still have a lot of work to do in order to isolate the client SDK part of this project, but I think we won't be too far from Adding, a type-safe-oriented client SDK for the Rust ecosystem, and letting some other people maybe implementing the… For other languages.
Joshua MacDonald (Microsoft) 00:30:13 as you know, I have an interest in how the logging SDK would look in a type-safe world. Yeah.
and how… how a Rust, like, an OTEL user of Rust would look at creating entities themselves. That's another interesting one. But I think this is all really good work.
And thank you.
Laurent Querel 00:30:34 Yeah. And, just on that, my intent is… to attach this SVG, Directly into the… Into one of the MacDon files that we have in the project, probably in the landing page of the project, so people can explore directly, because that is, just a usable SVG file with JavaScript inside.
hopefully the rendering of this SVG inside a MacDon page.
will be effective. I didn't check that, to be honest. I hope that the JavaScript is enabled in that case.
But if it's the case, then people can just consult the… directly the documentation and navigate that. And I also intend to put this SVG file directly into the embedded UI that we already have.
So… We will have two view, the one-time view and the catalog view.
I think that would be nice.
See that?
Joshua MacDonald (Microsoft) 00:31:42 Diagram makes me want to have, like, a pivot into logs view for those specific logs, so you could find your logs through the.
Laurent Querel 00:31:49 Yeah, yeah, me too. I mean, we should be able to go back and forth between the runtime and the catalog. That would be fantastic.
And the structuration that we have with this entity model is… has so many, ramifications and, and, very interesting properties, I'm sure that we didn't, Finalize, all the… The nice thing that we can derive from it, that, Strong believer of this approach.
The next one is performance check, stack. So this one is, I don't remember if I already talked about that. Let me know if that's the case.
I don't think we talked about.
Joshua MacDonald (Microsoft) 00:32:39 I don't think so.
Laurent Querel 00:32:40 Yeah, so… One of my, let's say, fear, as for people working for Microsoft, people working for i5, we do this work to… to use the… this open source project, internally. Not only, but, definitively, we have already internal teams using the… this hotel Arrow project in different places inside F5, and I know that's, again, also for Microsoft.
One of my, fear, is when we have a new release, a new… Pr.
I'm always afraid of introducing potential Compatibility issue with those dependencies.
And obviously, once more, this project will be, used by a different, person, even out of this small group, the same problem will happen. So, I'm working on a set of PR to… Be more comfortable, and having more, automatic control.
directly integrated into the CA pipeline.
To, simplify this, to reduce the risk. And it's not… so basically, the idea is to define… to extend this concept of API contract, but apply to Many, many things.
And… and also to codify properties, guarantees, invariant in the project that we want to, to, to… To, to satisfy or to see, followed in the project. And once we codified them, then trying to double-check for every PR before merging that those guarantees, properties, invariants, and so on are effectively there.
So, it looks on the issues, but I think, with this, new AIR, This kind of complicated things can effectively be done, in my opinion.
So the first Pierre is about, a new… task in the cargo east task, which we'll name… which I, I was thinking naming, conformance.
how a PR is… in conformance with, the project. And basically, one of the first, things that this performance command is doing.
And we will add more and more, element to this, confirm and check. The first, is about, live reconfiguration.
Is your PR, not preventing live reconfiguration of pipelines?
And, is your, Pierre also participating properly to the component inventory?
So that's the first PR.
And that is… It's… I will not say complicated, but it's not too… I mean, it's a big Pierre, definitively, with a lot of things. I try to do my best to document that, so if you're interested, I encourage you to go. It's still a draft, but very close to be ready for review.
Then the next one is we have already an embedded admin UI.
One of the problems that, I can imagine that we… I don't think we saw it… But, we are probably close to have some kind of problem at some point. So… changing the… let's say, when we did with Drew and a few other folks, a lot of work on changing the internal instrumentation, rationalizing the naming.
changing the attributes and how they are designed and so on, those changes can have an impact in this embedded UI. So this embedded UI is using some convention and knowledge on the project to determine how to recreate For example, the pipeline topology.
So if we don't want to see anything breaking there, we have to make sure that, whatever we do in this PR, in a specific PR, will not break the embedded admin UI, so that's the second Pierre. This one is fairly simple.
Then, oh, yes, then the third Pierre is about… This one is more important for… Well, I think Microsoft and, aside, because we are… the only thing where we currently, I think we have a strong Compatibility issues is under the configuration model.
We, we did, we never, agree on making the API stable.
But we try to say, okay, the configuration models start to be relatively stable.
And we have a lot of dependencies internally on that. So the self Pierre is about making sure that Whatever we do at the configuration model level, does not break, potentially, downstream dependencies.
And I'm trying to achieve that in a mechanical way. I'm still not sure of the right approach, so I'm still exploring this PR3, but definitely the goal is identifying compatibility issues On the configuration model.
Then PR4 is making sure that when we implement a new node, the graceful drain for admitted records and so on. So the… all the… the shutdown story is, is, at least, a set of, based on… implemented generically.
On every node, and we observed that this shutdown capability that is defined at the engine level is at the minimum, observing the set of guarantees that we… we qualified in this PR.
evidence and maternal respect-ish exception.
Yeah, this one is, is basically a report. That's, I like to integrate automatically, I don't… so I have some element of that, it's not fully integrated into the GitHub.
Thread, or up here.
But, my intent is to do something similar to what is, for example, here, the CutCub.
Honestly, I don't know how to do that, but probably my AI agent know how to do it. So, the intent is to take this performance report and convert that into something we can inject directly into a clear thread.
Which will be extremely valuable for… Maintainer and approver.
So they, they will… every, every property I mentioned before.
will be reported and properly exposed, and if there is anything problematic, the PR author will know and will get some help to fix the problem.
Yeah, so that's the… I think it will be a long, a long adventure. I'm pretty sure that the first two will be relatively easy to get, and That will take the time that will be required to implement the… to finalize the last three, but that's the goal.
Any question?
Pierre Mariani 00:41:21 Yeah, good question, Laurent. So… many of those checks would be typical unit tests that are… that we ensure that we run through Xtask, or… and I understand that there will be many things that are not testable via unit tests, but as far as, you know, interfaces, and stability of V1, and things like that. Is that what you have in mind?
Or it's… or it's very different from unit tests.
Laurent Querel 00:41:53 It's, it's, it's a little bit different from the unit test.
So, what I'm looking for is every kind of generic control.
That will not require Any intervention of… the auteur of a specific PR.
Because… we never know, we don't really have a way to determine if a specific unit test in a specific domain has been really implemented. There is always a chance that a maintainer or an approver didn't look at the… in the detail of the PR, and, we just missed that, a unit test, checking that the embedded UI is still working, or checking that, I don't know, the graceful drian is working, or the shutdown is working well, or the live configuration is working well. So… That's why I'm… obviously, we encourage people to implement for every PR, Unit tests related to their work, that still is mandatory.
But, I'm looking… because we have this, discovery mechanism, For nodes, extensions, we can, in fact.
Create a tool that will, whilst compiled, containing, in fact, the entire, Code of this project.
We'll discover all the nodes.
And we'll exercise the nud in some… we have this, I don't know for people that didn't follow the project from the beginning, but… there is this thing, on which I'm Mariani That has been implemented by, Shanli. She's part of my team.
It's an invalidation… Yeah.
So… This validation framework is… A framework where we basically have, A system under test, or a system under validation, SUV.
Which is, in fact, a pipeline.
And we… we… Could this pipeline, between… something generating… Signals.
And something observing the… the output, the outcome of the pipeline.
Exactly like we are doing, for example, for the benchmark, but for a different purpose. The goal here is not to benchmark, but to evaluate, to validate.
a pipeline. And a pipeline could be as simple as… just, let's say, a traffic generator and an exporter that you want to test, or, it could be a traffic generator, processor that you want to test, and an op, exporter, this kind of approach. So the… the, what this… I don't know where it is.
Sorry. So now that you have that in mind, the… What the performance check command is doing is using this validation framework, and systematically.
validating some specific properties, guarantees, invariant, mechanically. I mean, there is no need to create a unit test.
We can encode that any node needs to be Or, if it's not declared, like, we could imagine that we… We let an author define that a specific node could not participate to a level configuration, or is not compatible with an automatic chain node.
But it needs to be, if this property is not… supported yet. That has to be defined by declaration.
With the microsystem.
And then, because we can discover all those nodes.
We look at the property that are guaranteed. By default, every property will be guaranteed, except if there is an exception.
And then the system will use the validation framework, put this node inside this pipeline under validation, exercise the different guarantee.
and… and generate the report. So there is no room for issue, or there is no room for, oh, I forgot to add the unit test. That's the goal.
Pierre Mariani 00:46:46 And does that leverage the internal telemetry that you opened?
Laurent Querel 00:46:52 Duh.
Pierre Mariani 00:46:55 I think I… I'm getting a clearer picture. Thank you.
Joshua MacDonald (Microsoft) 00:47:00 Yeah, and I think this is good. I want to add that, one of the reasons we're doing or talking about this is that I almost broke Laurent's code.
2 or 3 weeks ago. So, More, validation and testing is great, in my opinion.
Laurent Querel 00:47:17 Yeah, and I think that could happen to everyone.
And, when we look at that.
And the number of issues. But when we look at that, and we are honestly doing a great job in terms of reviewing, I don't know how many review we do per day, globally.
But it's huge.
There is no way There is no world where we will be able to guarantee all those nice properties, invariant, and guarantees that we are trying to keep inside this project systematically without error.
And… First, because the project has more, is more successful, we, we, we have more, more contributors, but more importantly, when you look at… I don't know, just click on one. Now, this one is super small, but Let's look at, yeah, now having a PR with 20 UK line is no longer, unusual.
And I think that's definitely a trend. And we know why, because, because of AI, because we… So we have to keep control on what we are doing, And, personally, where I want to spend my time is not to check every PR and making sure that each individual property and so on is there. If I can encode those properties and making sure that it's systematically checked.
that will be better for me, and then I can… focus on the global design. I can focus on the direction where this new Pierre is moving the project. Is it moving the project in the right direction? And so on. Is it the right approach? Is it the right user experience?
I think that's where we, personally, I want to focus my time, and, more I'm able to encode.
the… the… Those properties and guarantees and variants, the better that will be for me.
Joshua MacDonald (Microsoft) 00:49:37 Thank you. I want to call attention to time and look at giving over to Pierre and then Gokhan.
Laurent Querel 00:49:44 Yeah, I just stopped sharing, and
Pierre Mariani 00:49:49 Actually, it… I can share my screen, hold on, or if you want to reshare.
Joshua MacDonald (Microsoft) 00:49:56 I'll bring it back up, make sure it comes.
Pierre Mariani 00:49:59 It should be quick.
I was going through pending issues. One of the issues, if you want to… thank you, Josh.
This issue calls for a, resource Monitoring and Refresh Helper.
And the way I understood it was that, you know, it would be different than the pipeline configuration files that are already supported, and that it would be a pool model Where the, you know, the project would, monitor resources and get reloaded.
And that felt redundant to me with, pipeline configuration, and it also felt a little bit dangerous in terms of, You know, how would you progressively roll out a new configuration, region by region, or step by step, ring by ring, if the… If the project was, proactively pulling some arbitrary resource.
And, so this looked already… accepted, but I, you know, I don't know, if that was discussed in enough technical details.
So that's why I felt like maybe we wanted to discuss again.
Laurent Querel 00:51:24 I don't remember that we accepted this one globally,
Joshua MacDonald (Microsoft) 00:51:29 I remember asking him to split this feature request out of another PR, and I don't remember which one it was at the moment, but, it, now that we have it as an issue, I do agree it probably shouldn't have been accepted, And maybe I did it… yeah, maybe I did it.
So, we can remove the accepted label and talk about it now. To me, this is a request for, dynamic configuration, and the way, it was imagined here, it creates a whole new apparatus, and I don't think we want that.
Laurent Querel 00:52:09 You know, and I don't see if we need to read at that in detail, but… I think we… we… it's… In intersection with multiple things, and we need to see what of those things, so I'm thinking about the telemetry policy project.
which is an ongoing work. I'm thinking about the OpArm project, which we already integrated, at least partially.
I think it's also related to, for example, for the… For the authentication mechanism, we already have some extensions that Gokan and Fusers already implemented to to get updated information related to authentication or related to certificate. So there are many, many aspects in the project.
Which are ongoing work, well identified that… Most likely overlap with that.
What would be interesting, in my opinion, is to determine What is not covered by those three initiatives I just mentioned?
that could require some attention. That I don't know, I didn't read this, issue, Oh, I don't remember, at least.
Joshua MacDonald (Microsoft) 00:53:30 you can imagine this was filed in association with a geo-IP annotation facility he wanted. So I was, as I recall, thinking about this might be, like, an extension that just loads a table of data, and then I think.
Laurent Querel 00:53:44 Thank you.
Joshua MacDonald (Microsoft) 00:53:44 we end up in a place where you can write an OPL function that refers to a table of data that you loaded from somewhere, perhaps, for example.
Laurent Querel 00:53:53 Hmm.
Joshua MacDonald (Microsoft) 00:53:53 So it makes sense to me what's being requested, I just don't think it needs to be a standalone mechanism. It seems like part of an existing node's configuration to me that just.
Laurent Querel 00:54:02 Oh, okay, so it's like a data source more than… A dynamic data tool that could be used in a node or in an OPL program, Oh.
Joshua MacDonald (Microsoft) 00:54:15 That is closer to my understanding.
Laurent Querel 00:54:17 Okay, okay, so it's not a configuration levels, I mean.
We are not dynamically changing the configuration, the pipeline topology or this kind of thing. It's more, okay, there is a data source. I think we… yeah, if it's really that, what is… what he's looking for here, maybe we can… we can change that and refine the goal and… and specify what could be…
Joshua MacDonald (Microsoft) 00:54:46 There is actually here a little bit more than just dynamic data. Like, the reason why he's asked for this is that There is a third-party library that provides a file, and you have to update it, like, contractually.
Laurent Querel 00:54:59 Mmm…
Joshua MacDonald (Microsoft) 00:55:00 And… but it, to me, is still a configuration of an extension that might be a provider.
Laurent Querel 00:55:06 I think I remember… yeah, I remind… I remind… that reminds me a little bit of discussion with, with, Neve, yeah, this MaxMind thing, yeah, I remember something about that. Okay, I think we should, at the minimum, We, we should, comment and, and add some, Some advice and direction to the… to this thing, I'm… I'm okay to work on that, and… If you have any ideas, in this area, don't, don't, Don't hesitate also to do it.
Joshua MacDonald (Microsoft) 00:55:50 Thank you. I hope, Pierre, that that satisfies you, at least for now.
Pierre Mariani 00:55:55 Yeah, yeah, I just… yeah, that's great. I'm glad I brought it up, and that's what I was expecting.
Thank you.
Joshua MacDonald (Microsoft) 00:56:01 Thank you.
Alright, now I know a little bit about these next issues, and I'd love to hear Gokhan talk about it.
If he's here, yes.
Gokhan Uslu 00:56:10 Yes, I'm here. Thank you. So, I created two issues, both of which are related to core availability.
in runtime. So, when I was looking into, Solving a performance issue by changing some configuration.
I realized that, we couldn't select… We couldn't, make it so that multiple pipelines share a set of chorus.
that are not determined ahead of time which course there are going to be. So, like, say they need to share two courses.
But don't know which tool cores are available.
Laurent Querel 00:56:56 Mmm.
Gokhan Uslu 00:56:57 So, what I'm suggesting is that, because… and I report it such that it could be such that, for example, a cluster with three nodes, one node can have CPU123, the other can have 2, 3, 4, and if a node… if a pod is scheduled in another node.
then… If we were to use Corset, Then it wouldn't work, because… it is hard-coding the CPU ID.
So, what I'm trying to achieve here is to come up with CPU pool, or something like that.
could be… we can have multiple angles to it, but what I'm trying to make it do is to, at its startup, figure out Which cores are available based on some rules, because it needs to respect to still other rules that might precede it, such as a reserved course for pipelines that… Require count configuration, stuff like that.
And be able to… Assign cores, to runtime based on what is available.
As a result of… Running them through the whole configuration.
say, there are 4 cores available, I need 2 cores to be shared by 5 pipelines, but then 2 other pipelines want their own cores, so the ones that want their own cores, reserve it first, and then remaining is to be shared by the rest of the pipelines.
If available, stuff like that. So…
Laurent Querel 00:58:39 Yeah. For me, that makes sense.
Definitely, it's a missing, capability.
The controller and scaler that we have for that, was designed initially to support this kind of thing, so we… Yeah, for me, there is no question. We should work on that, now the detail.
We need to review it. I see that you already provided, some approach.
I will be interested by looking at it and, helping to finalize the… The configuration model.
Gokhan Uslu 00:59:20 Okay, yeah, that would be great. I would like to start working on it also as soon as possible, because that is going to allow us to have more predictable performance.
On… on our… on this… on the edge where we deploy. Yeah, great.
Laurent Querel 00:59:37 The other one on durable, that's funny, because if I'm interpreting correctly this one.
I had a question for Aron, in fact, on that, coming from someone internally.
Can you describe this one? Because I think it's related to one of the problems we have,
Gokhan Uslu 00:59:57 Yeah, so the problem here is, again, related. Because the quivers are based on core ID, the paths where the data is persisted is constructed using the core ID. Now, if during a restart, like I told, you know, in this previous example, in a separate node that doesn't have that core ID, But we can still mount the volume.
the data is orphaned, so how are we going to drain it? So what I was suggesting is, we can combine it with the CPU what I was suggesting, so that CPU IDs are selected dynamically.
Then, each… durable buffer instance, obviously, can still own their core ID, but based on, again, startup information that is shared with the durable buffer, there could be a pre-negotiated way of how to drain the orphaned, quivers. So… But yeah, based on, like, hey, I'm running on two cores, maybe previous configuration was running on 4 cores, and now I restarted with 2 cores, and based on that, you know, distribute between each, like, based on that, know which orphaned instance you would be picking, and then they drain it with fairness to not store it, starve it, but once they are drained, then they are gone, they are not being used. The new data still keeps going into the… Yeah.
Laurent Querel 01:01:45 The problem identification is exactly the one that we had internally, and I was, thinking… talking with Aron on that, but I'm super happy to see the… the issue. Now, regarding the solution, I… no idea what would be the best, I need to think about it, and I think Aaron and you can probably also provide a lot of, thoughts and… And we can… yeah, we have to fix this issue, basically, that definitely.
Gokhan Uslu 01:02:16 Yeah.
I talked with Aaron, he seems okay with it, and I thought about not using CPU IDs, etc. as well in the paths, but either way, there are going to be multiple scenarios where there's going to be orphaned quivers, so they need to be drained.
And there's going to be indexing either way, 1, 2, 3, 4, 5, whether it's a CPU number base, whether it is not. So, that doesn't change the problem or the solution.
I think what the folder name is based on, but as long as we can drain the orphaned ones.
Laurent Querel 01:02:50 Aaron, you have any additional thoughts on this one?
Aaron Marten 01:02:56 No, not really. Like, I think Gokhan captured it. I think the way I phrases the Gokhan is, like, I… I completely acknowledge the problem.
And that, yeah, there's definitely this assumption that, like, you're… you're restarting on the same CPU configuration as you… as you shut down with, and so that… that assumption is, you know, doesn't hold.
In this case, so, but as far as the… the specifics and the solution, yeah, I think that's still… That's still up for discussion.
Laurent Querel 01:03:29 Okay.
Aaron Marten 01:03:32 But, you know, generally speaking, yeah, as long as you… I think Gokhan said it… said it well, that we need to have a way to recapture those orphans.
In a predictable manner.
Laurent Querel 01:03:43 Yep.
And, and maybe the…
Joshua MacDonald (Microsoft) 01:03:48 Is that a work coordinator issue?
Laurent Querel 01:03:50 Yeah, exactly, I was thinking about that, because… The Workaz theater will, let's say, you create An implementation of the work coordinator.
Which will only be there to discover the existing partition, or… don't remember the name of that, yeah, maybe partition per core ID. Once you discover that.
You basically interact with the different instances, of the… the doable processor.
And, and there is this negotiation in the work coordinator, the protocol, that basically provides or distributes Unit of work, in that case, that will be a partition.
To the different available instances. That will give also us a way to… To scale up and scale down, potentially, if you restart and you have less, or… We could imagine that the work coordinator will… will assign the work to or several work, unit work to the same pipeline instance, individual processor instance.
Joshua MacDonald (Microsoft) 01:05:15 Alright, beautiful.
Gokhan Uslu 01:05:17 Hmm.
Joshua MacDonald (Microsoft) 01:05:18 Go ahead.
Gokhan Uslu 01:05:20 I was wondering… I was thinking about something that, like, it's some other mechanism that can be aware of it, but… I was thinking, and I'm not against it, I'm just trying to share if I misunderstand anything. If… Engine needs to know about certain components that need to be taken care of, based on something.
I was trying to avoid that, and I was trying to make it so that It is self-contained, the… draining of.
Laurent Querel 01:05:51 Yeah, that's… the work coordinator is a simple tense thing, because that's the whole purpose of the work coordinator approach. It's not like extension, where you have to specify a binding between an extension and… a nud?
In this work coordinator RFC that is not yet implemented, the component, or the node auto.
Can implement, a specific implementation of a work coordinator, and there is no declaration existence For that, it's purely in the code, but it's… you inform, basically, the engine that you would like to have an independent thread, Where this Work auditor will run.
One per, pipeline, logical pipeline.
And then, there is a channel that will exist.
between the work coordinator and the values pipeline instances, and the protocol that I mentioned that will take care of distributing the work, and also taking care of Pipeline or configuration and or distribution of work.
Gokhan Uslu 01:07:08 Okay.
Laurent Querel 01:07:09 It's a complicated piece, because… You have to think about it, also in the context of LIVO configuration.
So I don't remember, which one… I think there is a… there is a… still a PR that I opened a few weeks ago.
With the description of that, I can definitely send you the link.
Boy, you…
Gokhan Uslu 01:07:36 Okay, thank you. The engine internals, before… since the time I was working on it heavily, and now has gotten increasingly complex. So, I'm not looking forward to seeing it maybe more complex, but, you know, if that's necessary.
It's gonna happen.
Laurent Querel 01:07:56 I mean, there is no magical solution, in my opinion. If we have to do this kind of thing, and redistribution of work, something has to do with it, and better to make it in the engine than letting every node author to create some specific implementation.
Because every hotel will come with their own way of doing it, with their own errors, and… So that's why I think, okay, the engine is more complicated… more complex.
But for… to solve this kind of issue, to make sure that we are not… Multiplying the different type of issue and the same problem.
Gokhan Uslu 01:08:35 Yeah. When I heard the live, reconciliation, I was like, yes, there's… yeah, now we have to wire it as this one as well, but yeah.
I will… yeah, I'll need to catch up with it mentally, still working on it.
Joshua MacDonald (Microsoft) 01:08:51 I think Lalit will have thoughts as well.
All right.
Laurent Querel 01:08:56 Great.
Joshua MacDonald (Microsoft) 01:08:56 We are at time. Thank you all.
See you next time.
Gokhan Uslu 01:09:01 Bye.
Pierre Mariani 01:09:02 Thank you.
