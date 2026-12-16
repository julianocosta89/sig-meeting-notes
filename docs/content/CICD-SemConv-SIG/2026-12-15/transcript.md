SIG: CI/CD SemConv SIG
Date: 2026-12-15
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Christophe Kamphaus (jemmic sarl)** 00:15 Hello.
**Dotan Horovits (Amazon Web Services, Inc.)** 00:15 So, how's it going?
**Christophe Kamphaus (jemmic sarl)** 00:17 Finally, Anto, how are you?
**Dotan Horovits (Amazon Web Services, Inc.)** 00:21 I'm fine, thanks.
Congratulations on the, on the talk acceptance. Now I can tell you, of, of their correspondence.
**Christophe Kamphaus (jemmic sarl)** 00:40 Oh, yeah, what was it?
**Dotan Horovits (Amazon Web Services, Inc.)** 00:44 The, the target forsdam, I mean.
**Christophe Kamphaus (jemmic sarl)** 00:48 Yum.
**Dotan Horovits (Amazon Web Services, Inc.)** 00:50 We corresponded so much, but finally I can, have a opportunity to actually say congrats in the voice.
Oh.
**Christophe Kamphaus (jemmic sarl)** 00:58 So yeah, yeah, congrats to you, too.
**Dotan Horovits (Amazon Web Services, Inc.)** 01:01 Yeah.
**Christophe Kamphaus (jemmic sarl)** 01:03 I don't know.
**Dotan Horovits (Amazon Web Services, Inc.)** 01:03 Yeah, I don't know if you know, Chris from, He's now at, Perkona.
He was, like, writing me, hey, I'm after you in the… In the dev room schedule.
So that's how I realized that they published the schedule.
**Christophe Kamphaus (jemmic sarl)** 01:23 Oh, I haven't seen it yet.
**Dotan Horovits (Amazon Web Services, Inc.)** 01:25 Yeah, it's about 2… 2PM, something like that.
I see, we don't have a lot of, attendance today.
So, we'll have some time to, to talk about this one.
**Christophe Kamphaus (jemmic sarl)** 02:07 Yeah, I see there was one point on the agenda, but Vivek doesn't seem to be here yet.
He probably just wants a review on, on his pull request.
It's the one about the test case intent ID.
**Dotan Horovits (Amazon Web Services, Inc.)** 02:24 Okay.
**Christophe Kamphaus (jemmic sarl)** 02:27 Oh, really?
**Dotan Horovits (Amazon Web Services, Inc.)** 02:27 Yeah, true.
**Christophe Kamphaus (jemmic sarl)** 02:29 Yeah, he added it to the agenda.
**Dotan Horovits (Amazon Web Services, Inc.)** 02:30 So I guess they intended to, No, to the channel or to the agenda for today?
**Christophe Kamphaus (jemmic sarl)** 02:37 Or the meeting.
**Dotan Horovits (Amazon Web Services, Inc.)** 02:39 Oh, okay.
**Christophe Kamphaus (jemmic sarl)** 02:39 He added it to the next one.
**Dotan Horovits (Amazon Web Services, Inc.)** 02:43 Gotcha.
So, if there's no other item, do you want to start, discussing, this one? And, if he joins, then we can switch, context?
**Christophe Kamphaus (jemmic sarl)** 03:00 Oh, I see that Vivek just joined. If you want to discuss your pull request, feel free.
**Dotan Horovits (Amazon Web Services, Inc.)** 03:07 Hey, hey, how's it going?
**Vivek Krishna Choppa** 03:09 Hey, going good. Hi, Dayton. Hi, Christophe. Ellen.
**Dotan Horovits (Amazon Web Services, Inc.)** 03:15 You're the first item on the agenda, so the stage is yours.
**Vivek Krishna Choppa** 03:20 Okay, okay, sure, yeah. Nothing, so I'll explain my use case. So, basically, we were, building, Agentic automation tests for, workspaces applications.
And, as part of that, there is a lot of self-healing activity that happens around the Agentic tests, and that tend to modify, throughout the evolution of those tests, that tend to modify almost all the prompts and fields associated with each test.
So, we tend to lose the history of what happened to a test. So, at that point of time, we wanted to have an immutable identifier associated with each test construct.
So that we can track the evolution of each test across added cardinals, added, behavior, change, not behavior change, in the sense, like, execution steps, prompts, and everything.
But we want to capture the intent that will not change over the course of what the test case was originally intended to do.
So, that's where, I wanted to have this, in this, yeah, intent ID in that test constrict, yeah, small change, yeah.
**Dotan Horovits (Amazon Web Services, Inc.)** 04:47 Can you… can you elaborate further how you like to… obviously, on top of the existing, ID and everything, what, the addition, and apologies if you're… I'm not in front of the pull request, so I can't really see the details, but if you can walk us maybe a bit through what you had in mind?
**Vivek Krishna Choppa** 05:08 Yeah, so it is just for the… in the existing test construct that has, like, a test name and everything.
I'm just adding intent.id, as one additional field.
That intent.id, is supposed to be immutable, unique identifier.
That will capture what is the original intent of the test case, that most likely wouldn't change for the test case throughout its evolution. so that's what it is. So, yeah, so I just added one field, intent.id.
And, customers can choose to generate that ID as per their needs. So, the PR itself does not establish how the intent ID needs to be generated, or all of that detail.
It just, provides a field for an immutable identifier, yeah.
**Dotan Horovits (Amazon Web Services, Inc.)** 06:12 Okay, so it's more… Technically focused on the field to, rather than the broader… how it… what's the origins, or which entity generates it, and how it's maintained over there.
Right.
**Vivek Krishna Choppa** 06:25 Yeah, yeah. So the generation part and those things are custom to each organization and team, how they want to generate it.
So, that's why we're not pulling in that detail into this platform. So, customers can decide how they want to do the intent fingerprinting, semantic hashing against the intent of the test case and behavior here.
**Alan Clucas** 06:49 What does it mean for a test that… Evolves radically from its original Test.
**Vivek Krishna Choppa** 07:00 Yeah.
**Alan Clucas** 07:00 track it linearly and own… I'm imagining that a test that evolves is also going to get four.
So you're going to end up going, well, actually, now this test has got massively complex, and there's a new… a new fork in the process that this test was originally testing, and now we need two versions of the test, and things like that. I… I'm… I must admit that I'm not in a world where I'm agnically evolving tests, so I'm asking perhaps really stupid questions, but it feels to me like you might be… you might have generated a test that tests this very simple path, and now the path gets more complicated, so your agent is improving it, improving the test case for it, but then eventually, at some point, that test is going to be have to be two tests, or just a massively complex bad test, which is not what we want here, so I'm wondering why… I can understand you might want to track it But isn't there a better way of, like, storing it as a path, and then… Formerly known as, or something along those lines.
**Vivek Krishna Choppa** 08:11 Yeah, so, to expand on that, right? So, think of it like, let's say 1,000 Agentic tests, right?
So, in this 1000 Agentic tests, you want to kind of… if you can identify the intent precisely of what each test is supposed to do, or intended to do.
So the path, like you said, will keep evolving on how we reach the verification point, or different verification points. The path and the process to reach that verification point will keep evolving throughout the test case, but that does not mean what the original test case was intended to do, and what it was supposed to verify, that will remain same as long as the test remains valid, right? Think of it like there is one feature, and there is one test. Maybe there will be a lot of tests for each feature, but there is one verification point for each feature.
And, there is a specific intent, with which a particular test is written.
And the execution part, and the other details, like the cardinals, like where all the surfaces where this test is valid, where it is not valid, all of these things can evolve.
Over time, but the core, the core verification and the intention of the test will remain same.
Either the test will, the whole behavior or the verification will, end up being not valid anymore. At that point of time, the whole test is not valid. Or if the test is valid, and it's just increasing the surfaces, increasing the, UI flow to reach that verification point and all of that.
In that sense, we need an immutable identifier to track the evolution, despite how the, execution points and all of those change, right?
Did that answer your question?
You're on mute.
**Alan Clucas** 10:17 I'm good at Zoom. I use it every day, and I'm still really bad at it. If you could reach that verification point, originally you could only reach it through one path, and now we've got two paths we can reach that via. We're still wanting to test that one intent, but we now potentially need to… two tests.
They can't have the same intent ID, or can they? What's the… I'm trying to see where this, like, this immutable thing that feels very… Mutable, and perhaps the… the… the… it feels like I want to track history.
Rather than… some single immutable ID.
**Vivek Krishna Choppa** 11:02 Yeah.
**Alan Clucas** 11:03 We can now reach it via, you know, we can… we can onboard through… one path, or we can onboard via, you know, via the web or via email or something, I don't know. Yeah.
**Vivek Krishna Choppa** 11:14 So, yeah. So, I would add one more point, like, history is one use case. The second use case is the uniqueness, right? Let's say there are a thousand Agentic tests, and you want to see, like, there are no duplicate tests trying to verify the same thing. So, one way for Agentic tests, agent to verify that I'm not rewriting the same test that already exists is to go through all the execution steps, all the test cases, and see if there is any uniqueness. But that's a very large, thing for agent to do, to traverse through all thousand cases. But if you can do some kind of semantic hashing.
and get an intent ID for each use case, then if you can match the intent ID or the closest intent IDs in the space, and see… and then you can try to do the similarity search on that limited space.
That would be, more optimal, in that, in that way. So, uniqueness is, uniqueness and similarity search in a limited space is, one more use case, apart from evolution that we can track with this immutable identifier.
**Christophe Kamphaus (jemmic sarl)** 12:33 I guess for that, it depends how you construct the intent ID.
**Vivek Krishna Choppa** 12:37 Yeah, it all depends on how you construct intent ID, but that was not… that is intentionally not baked into the PR, yeah.
**Dotan Horovits (Amazon Web Services, Inc.)** 12:49 I think that, this is the reason I asked about it also before. On the one hand, I understand that you kept it intentionally outside. The thing is that there is… I guess this is… this is an emerging practice, in a way, so that we have, like, industry, best practices, or, or, you know, ways to go about it, so… we really need to make sure that you understand the generalized case. Understand, I think, I think, to the extent, the way that you make use of that, but to make it as part of the semantic conventions, we really need to understand the generalized case and how it is used in other similar cases, and in that context, I think.
the, additional context of how, semantics is determined, and the… this ID, or hash being generated, and later being used.
Is, useful, at least as a context.
And maybe, perhaps, some, some, you know, existing practices, even if they're not, standardized yet, or even tool-specific, but to see where the, Industry and the tooling, heads in this direction, or how they model it.
To better understand how we can sort of construct the generalized case, and then make the best semantic conventions to serve it.
**Vivek Krishna Choppa** 14:18 Yeah, yeah, that makes sense, Dayton.
So, to add a bit more context, maybe this will add a little more detail. So, there was, to give you a context, there was an Agentic AI test case standard that I've authored.
In QRS 2026, that kind of, breaks the whole Agentic test into four fields. One is, like, context, intent.
And, guardrails, and execution. So that is breaking down single prompt as an Agentic test case into, multiple prompts or multiple fields.
So that, each one has its own unique purpose, serving its own unique purpose across wherever the test case traverses through. So, in this particular thing, if we take it as one example.
Here, the intent field was specifically carved out to identify the purpose of the test case.
Apart from the context, apart from the guardrails, apart from the execution flow that it needs to follow through the agents and all of that.
And, hashing on that intent to identify the purpose of the test case, would end up, I believe, would generically apply to the industry as well. Like, everything we do with agents, even beyond test cases.
Is being driven by intent in a way, like what the agent is trying to do in the first place, defining the requirements and stuff.
So, I see this as an evolving, trend or pattern. Yeah, that's my understanding.
**Christophe Kamphaus (jemmic sarl)** 16:20 one thought here. If you would do a hash on the intent, or on a part of the test case to generate the intent ID.
**Vivek Krishna Choppa** 16:28 Yep.
**Christophe Kamphaus (jemmic sarl)** 16:29 You could not use that for similarity.
Because each hash would be… Radically different from each other.
So even if just something small changed in the test.
on the values that the ID is based on.
the intent ID would be, different.
**Vivek Krishna Choppa** 16:50 Yeah, I mean, that depends on the choice of hashing that we choose on the intent, right? So, for example, I will give you one simple example. For example, let's say you have an enum for a list of verifications. You have a list of enums.
And then you have, maybe a list of enums for all the, cardinals, or, like, the surfaces and all of that. So, for example, intent captures, one… picks one of the enum for the verification point, and then there is one more dimension.
And it picks one more enum, value for another dimension, another dimension. Let's say 3 to 4 dimensions, we could capture the intent of the test case.
And it comes out to be a combination of a specific set of values.
And that functions as, like, the similarity search for, like, the intent hashing, right? So, it all depends on how we choose to, kind of design our intent hashing here. But there are some, papers that I have read, related to this, like semantic hash, SemHash.
And,
**Christophe Kamphaus (jemmic sarl)** 18:07 Okay, so more like an embedding…
**Vivek Krishna Choppa** 18:10 Yeah.
**Dotan Horovits (Amazon Web Services, Inc.)** 18:13 Yeah, sounds like dense vector embedding, and and then the question begs, embedding would be good for similarity search, but then again, the uniqueness that you need out of an ID.
a global unique identifier may not be preserved, definitely. In the example that you gave, that you have a very limited set of enums. Sounds like, in a large enough set.
that two tests may fall into the same category, and then ID is not really a unique identifier, so… The question is, are we looking for a similarity search characteristic, or a real UUID in that sense, I guess?
**Vivek Krishna Choppa** 18:58 Yeah, Yeah, it could be the UU idea as well, like, I… for now, we can keep this field open for, for customers on how they want to interpret it and use it. That's why I kept the definition a bit broad, in the sense, like, an immutable identifier, for your test case to serve tests.
so that customers can choose to have that definition in terms of, like, whether they want UUID, whether they want semantic caching on the text, on a particular part of text, or whether they want to build… you have a set of enums, and you are building the ID out of them.
And maybe they are reading… yeah.
**Christophe Kamphaus (jemmic sarl)** 19:53 Do you want to say something, Dotan?
**Dotan Horovits (Amazon Web Services, Inc.)** 19:56 Yeah, I'm just thinking that… I think, again, the context is important here, Especially, especially for, like, again, ID, naming something as ID, I think, implies UUID in that sense, so if you're looking for something that has different, Context, likely, to have… Sorry, currently probably having a different, maybe naming convention, but all this, I think, is a context that I would put into the proposal, including, by the way, the article that you said, even if not following, ultimately, the exact same Hashing, but just to show what kinds of types of hashing, the article or whatnot. I think this is a good context that will help determine what's needed here.
**Vivek Krishna Choppa** 20:49 Yeah, yeah. Maybe I am… maybe I'll share, few more, Relevant papers, related to semantic fingerprinting, if they are relevant.
Yeah, just in case… Yeah, that makes sense, Dotan, yeah.
**Christophe Kamphaus (jemmic sarl)** 21:21 Yeah, another sort from my side… And so why I think it's important to specify how the… intent IDs.
computed.
it's to have portability across tools. I think that's an important part of systematic conventions, so if we can say.
How it should be done consistently that helps with it.
**Vivek Krishna Choppa** 21:49 Okay, so we want to also provide a direction for customers on how they are intended to be used, this particular field, correct?
**Christophe Kamphaus (jemmic sarl)** 21:58 Yeah, because if they are using several tools.
**Vivek Krishna Choppa** 22:02 Yeah.
**Christophe Kamphaus (jemmic sarl)** 22:02 they would like to have the same ID if the task tracks the same thing.
**Vivek Krishna Choppa** 22:08 Right.
Yep.
Yeah.
**Christophe Kamphaus (jemmic sarl)** 22:22 From my side, I think it's fine to add this attribute if we… Reflect a bit.
On how the value is… computed.
And maybe add a few more, sources, Like we discussed now.
**Vivek Krishna Choppa** 22:40 Yeah.
**Christophe Kamphaus (jemmic sarl)** 22:41 One thing that will probably come up if we try to stabilize it later is that, as this is the case for all test attributes.
Is that we don't have a signal for them.
So.
**Vivek Krishna Choppa** 22:53 You'll cover it?
**Christophe Kamphaus (jemmic sarl)** 22:54 No, we don't have a signal for test attributes yet.
**Vivek Krishna Choppa** 22:59 Okay, okay.
**Christophe Kamphaus (jemmic sarl)** 23:00 So… We basically say, here are attributes we can use.
To describe tasks.
But how it should… they should be used in a signal, like in an event, in a metric, in a trace.
We didn't see.
**Vivek Krishna Choppa** 23:17 Hmm.
**Christophe Kamphaus (jemmic sarl)** 23:19 So, that's something we will have to improve on.
**Vivek Krishna Choppa** 23:22 Okay, yeah, makes sense.
**Dotan Horovits (Amazon Web Services, Inc.)** 23:26 And again, if there are other tools that you're familiar with, or frameworks that make use of similar, notions, even if not standardized, even if tool-specific.
This could give us, especially in the lack of, other signals, at least we can learn from, you know, other things in the industry that try to tackle the same or similar, It's definitely going to be a useful interim, let's say, until we have more solid signals of our own.
**Vivek Krishna Choppa** 23:59 Yeah, I will add some context on some papers related to semantic hashing, or intent fingerprinting-related things.
To the issue, so that we can have the context. And also, Christophe, feel free to add any comments for additional details that you need. I'll address them, yeah.
**Christophe Kamphaus (jemmic sarl)** 24:19 Yeah, I will… I will try to still review it today.
I will be off the next few days.
**Vivek Krishna Choppa** 24:27 Yeah, of course, hardlys.
**Christophe Kamphaus (jemmic sarl)** 24:29 Yeah.
Also, just to get back to it, it's something that comes up in the SemConv SIG.
Again and again.
The value we give with the semantic conventions come from the implementations that users can Use some.
So if we just define something and there's no implementations, there's not much value in that.
So that's also why we insist on… Having prototypes, having something that uses it.
**Vivek Krishna Choppa** 25:00 Okay.
Got it.
**Christophe Kamphaus (jemmic sarl)** 25:05 Yep.
Any questions?
And I think we can move on to the next topic, and I'll try to review it still today.
**Dotan Horovits (Amazon Web Services, Inc.)** 25:26 And thanks for bringing it up. It's definitely an emerging field that, we, we probably will have to look at it sooner rather than later, so thanks for leading this with the information.
**Christophe Kamphaus (jemmic sarl)** 25:43 Yeah, and if you do want some feedback, more from the GenAI side, there's a GenAI SIG, so… If you want feedback from them as well.
**Vivek Krishna Choppa** 25:55 Sure, sure, I'll check that.
**Christophe Kamphaus (jemmic sarl)** 26:02 Yeah, so, Dotan, our talk was accepted at first term.
sees that.
**Dotan Horovits (Amazon Web Services, Inc.)** 26:12 Alan, are you coming?
**Alan Clucas** 26:14 I'm trying to, not sure. Might be there.
**Dotan Horovits (Amazon Web Services, Inc.)** 26:19 Okay, let us know.
**Alan Clucas** 26:22 If you cooked.
**Dotan Horovits (Amazon Web Services, Inc.)** 26:22 get together.
Again.
**Alan Clucas** 26:26 Yes, yeah, that'd be…
**Dotan Horovits (Amazon Web Services, Inc.)** 26:29 So, yeah, we got, just for a bit more context, so we got, we submitted a talk for the CAICD, it's like testing in CAICD, dev room.
And, we got accepted. The topic is essentially to share, the updated state of the, the SIG.
So, we're really excited, Christopher and I, that we're getting the stage to, showcase the great work that has been done here. And yeah, now… Very, very little, lead time because of all the holidays, to, get, get it up and running, so, Thanks, Christophe, for already taking a swing at, An outline.
And, yeah, we wanted to use the opportunity to, sync both with the, with the members here, get any, feedback.
And, maybe even, think together what, what's the best approach in some of these things. So, that's on my side, but, Christophe, please, chime in.
**Christophe Kamphaus (jemmic sarl)** 27:36 So, I'm preparing the demo.
To start with, I'm setting up my local environment, so thank you a lot, Adriel.
For sharing the manifest there, it's helped.
I don't have it yet integrated with OpenSearch, so it's still ongoing.
**Dotan Horovits (Amazon Web Services, Inc.)** 28:02 Adriel, any chance that we can get you, over?
**Adriel Quinn Perkins (Liatrio)** 28:06 Sorry, that's a no-go for me this year.
**Dotan Horovits (Amazon Web Services, Inc.)** 28:10 Yeah, yeah, he told us. Anyway, definitely be singing of you, and a lot of inspiration from the stuff that you've done. We also want to cover as part of that also the, I guess, eating your own dog food, or drinking your own champagne, like, with the hotel, leveraging the SemConv for its own pipeline, so we'd greatly appreciate your feedback and insights on this. I even thought about, like, something like what we learned out of You know, putting it to use ourselves, maybe sort of lessons learned, or insights taken from our own experience as end users, although, of course, we're, like, power end users, not the average, but still, anything interesting that the broader audience can learn from.
Again, these are initial thoughts, but we're more than happy to get more feedback from you folks. I know, Alan, that you were on stage presenting some of the work, especially around the environment variable context propagation. This is definitely something we want to highlight as well, so… Happy to learn from you.
**Alan Clucas** 29:26 Yeah, yeah, happy to have a read-through.
**Adriel Quinn Perkins (Liatrio)** 29:29 Yep, absolutely happy to contribute to the talk, for sure.
**Dotan Horovits (Amazon Web Services, Inc.)** 29:38 Christophe, maybe you want to, use the time to share a bit what you had in mind for the demo? Maybe we can… I know that it's based on, so Adriel knows the manifest, obviously, and everything, but, we can think what, what we can achieve, feasibly in, in a demo, what we want to cover, How best to show it, and so on.
**Christophe Kamphaus (jemmic sarl)** 30:02 Yeah, I thought, to show one of CE release, or… deployment workflows, there's not that many, and I guess for a release, it needs some coordination to have one ready.
And ideally, I would also show it with in-progress spans, so that will take a bit more… Effort to get set.
Other than running in time.
Yeah.
I will try my best for that.
**Dotan Horovits (Amazon Web Services, Inc.)** 30:34 Yep.
**Christophe Kamphaus (jemmic sarl)** 30:38 So yeah, what I wanted to show, was, yeah, that workflow.
First, showing it in GitHub, how it's defined.
how we define the… Transparent.
And then, on the receiver side, I wanted to show it in the backend.
I don't think we need to show the exact infrastructure, how we have set it up.
Maybe we can say it, maybe later in the Q&A.
But I think what most are interested in is how it looks.
The attributes that are on it.
And, potentially, if we see something strange in it, we can say, This has taken longer than usual, maybe something to look into later, so… They, everyone sees sales value in it.
Yeah, I don't have anything to show yet, so hopefully for next time, I will have something ready.
**Dotan Horovits (Amazon Web Services, Inc.)** 31:49 Cool.
Maybe on the infrastructure side, I agree with you, there's no point in showing, but definitely this would be an opportunity to mention that this uses the receiver. We'll probably be covering these earlier in the talk. We need to talk about the flow, but… Sort of, to, to highlight, the existing, integration that we have with, with, with the framework, with the GitHub, and… A recall to, to what we have currently in the… implemented, and then we'll reconnect to that also on the call to action that we… we call on other tool, authors to, To follow suit and to, adopt it in their, in their own tooling.
**Christophe Kamphaus (jemmic sarl)** 32:39 Yeah, definitely. I think it makes sense to…
**Dotan Horovits (Amazon Web Services, Inc.)** 32:42 in the demo. Hopefully, this will give them the appetite to, to invest in that.
**Christophe Kamphaus (jemmic sarl)** 32:47 Yeah, I think that part is mainly for the environment variable context propagation, and to start doing, trace instrumentation of CLI tools.
**Dotan Horovits (Amazon Web Services, Inc.)** 33:04 Sounds good Again, on the broader call to action, I would like to also, of course, mention also HTTP-based to adopt. I know this, we treat it already as, like, given, but… We still have, so many tools that we hope to see more integration. Definitely first-party integration, not collector-receivers.
I think we're going to even touch upon the, at least on the, draft that we, We brainstormed that, like, the lack of consistent ID is a challenge, of course. So, again, looking back to when you have the native integration, you get these extra benefits.
So, that's why I want to, sort of.
**Christophe Kamphaus (jemmic sarl)** 33:53 Hmm.
**Dotan Horovits (Amazon Web Services, Inc.)** 33:54 create the sense of the need, through the demo, to hopefully get… and because it's Forced them and it's the CAD dev room, I'm hopeful that someone from the audience is relevant to, Maybe to, to pick it up and say, hey, I can help, or at least connect you to the right people, or something like that, that would be, Definitely something on my wishlist for this.
**Christophe Kamphaus (jemmic sarl)** 34:21 Yeah, it was one of the points I put for dogfooding our own GitHub actions.
instrumenting them, that was one of the pain points we encountered, and then… Microsoft, if you're listening, give us a call.
**Dotan Horovits (Amazon Web Services, Inc.)** 34:39 Yeah, so that's what I'm saying, that, hopefully not making it a theoretical pain, but actually showing, and say, now imagine that you have this Consistency, given in the… in the traces and everything, that's, like, what you can achieve with that, and then… If anyone in the audience is the right person, I can take it as a follow-up, but, yeah, that's it.
Okay.
Anyone else has any thoughts? I know it's very, initial, so, we don't have yet something, very finalized, but on the other hand, this is a good place to, get any input and see what we can incorporate. And you folks really, went deep into this, and the use cases, and the usage patterns, and best practices, and pitfalls, and whatnot, so… Anything that you can, share, and if you think it's worthwhile highlighting, and how to deliver, more than happy to, to get your, your thoughts on this.
**Alan Clucas** 35:58 Nothing springs to mind, sorry.
**Dotan Horovits (Amazon Web Services, Inc.)** 36:01 No, no worries, it's okay. Anyway, yeah, you can take it also offline, like, think about it, and any thoughts that you have, feel free to, ping us, and, I'm happy to, take it in.
And yeah, and I'm definitely wanting to see where else, it could fit. Maybe we can, first off, I suggested maybe even I looked at the… the CFP, and I saw that there is an open CFP for, Sorry for the noise, for, what was that? Opensearchcon Europe, which is in Berlin.
In beginning of April, and I thought maybe another audience that, can relate to this.
If we're already putting in the effort to put, put up the content… And given that, anyway, like, OpenSearch is somehow used here for, for the stock, it could give the… another point of relating to it, and maybe this can help bring these communities together and get more, collaboration there. It's definitely something that I've been trying to, chase for some time.
Maybe just showing that on… on stage to the whole community can get some more, traction, so,
**Christophe Kamphaus (jemmic sarl)** 37:17 Yeah, I am.
**Dotan Horovits (Amazon Web Services, Inc.)** 37:18 For more, more stages where we can, show it for a relevant audience.
**Christophe Kamphaus (jemmic sarl)** 37:24 Yeah, it's fine with me to show it there as well.
**Dotan Horovits (Amazon Web Services, Inc.)** 37:29 Amazing.
**Christophe Kamphaus (jemmic sarl)** 37:29 Check my calendar, and I should, have some time those days.
**Dotan Horovits (Amazon Web Services, Inc.)** 37:36 Great, great. So I'll look further into the, what they need in terms of the, I know that you're going on… on PTO, so I will take it and see what, we need to get it in, because I think it's until, like, beginning of January, somewhere. They're going to wrap it up, so have it in.
And yeah, and afterwards, you know, if we get accepted, then we can see if we fine-tune specifically for that audience.
as I said, I think, like, CTA, that is more concrete to, let's see how we bring, the community more involved in the SemConv, or something like that, that will be… resonate best with them. This is the fine-tuning that we can do, but based on the same… same content, I guess.
With, of course, any additional milestones that we can achieve by then, that, of course, we can update.
**Christophe Kamphaus (jemmic sarl)** 38:26 Yeah.
**Dotan Horovits (Amazon Web Services, Inc.)** 38:27 Stabilization, or something like that.
**Christophe Kamphaus (jemmic sarl)** 38:31 I'm thinking more the long-running spans.
**Dotan Horovits (Amazon Web Services, Inc.)** 38:35 Yeah, that'll be a great win, definitely.
**Alan Clucas** 38:40 Yeah, I need to preach all… And try your stuff out.
I still haven't.
It's not likely to happen until January now.
**Christophe Kamphaus (jemmic sarl)** 38:49 No worries.
maybe something practical for the next two weeks, I think.
OpenTelemetry will be off for the holidays, so… No Meetings for the next two weeks.
**Dotan Horovits (Amazon Web Services, Inc.)** 39:13 Okay.
**Christophe Kamphaus (jemmic sarl)** 39:16 And we'll see each other in the new year.
**Dotan Horovits (Amazon Web Services, Inc.)** 39:21 Yeah, so at least on this opportunity, Happy New Year, everyone, and, enjoy the, downtime a bit.
And, I'd like to, thank everyone for the great, 2026. It's really, been a great year.
**Christophe Kamphaus (jemmic sarl)** 39:38 as well.
**Dotan Horovits (Amazon Web Services, Inc.)** 39:39 forward.
**Christophe Kamphaus (jemmic sarl)** 39:39 was a platform.
**Alan Clucas** 39:41 Have a good holiday.
**Adriel Quinn Perkins (Liatrio)** 39:44 Cheers, see you next year!
**Christophe Kamphaus (jemmic sarl)** 39:46 See you.
Bye-bye.
**Dotan Horovits (Amazon Web Services, Inc.)** 39:47 Thank you. Bye-bye.
**Vivek Krishna Choppa** 39:48 in your…
**Dotan Horovits (Amazon Web Services, Inc.)** 39:50 Happy New Year.
