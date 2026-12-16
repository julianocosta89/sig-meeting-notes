SIG: Arrow SIG
Date: 2026-12-16
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Laurent Querel 00:00:53 Hi, guys.
Joshua MacDonald (Microsoft) 00:00:55 Whoa.
Pierre Mariani 00:00:56 Hey, everybody.
Laurent Querel 00:00:59 Lulu.
Joshua MacDonald (Microsoft) 00:01:43 I feel ready to get started.
Great. I'm looking at the agenda, and I'm excited to hear what you have to say.
Let's see, so, write your names if you're here, I'll do the same.
I will be glad to share my screen, if that's… Unless anybody else wants to.
Here we are.
Okay.
While people continue coming on in, we can start the, usual stuff. Maybe we try and keep that limited. I know there's a lot of new things happening, though, so… -Oh, this is the one that doesn't work. Link is broken.
And… We don't have a triage needs discussion anymore. I forget what we replaced it with.
Somebody wants to figure that one out. Let's see, we were clicking to get needs discussion, and there's no more label. I forget how we… let's see, Drew would know…
Pierre Mariani 00:02:47 Yeah, it's true.
I can.
Aaron Marten 00:02:55 triage.
Laurent Querel 00:02:55 Don't you… don't you have to go to the… to the project now?
Joshua MacDonald (Microsoft) 00:02:59 Dude, I don't know how to do that. Here…
Laurent Querel 00:03:02 Click on project on the, yeah, there, and then, yeah, click there, hotel room.
And you have the… yeah.
Joshua MacDonald (Microsoft) 00:03:09 This is… this is the place, okay.
Good.
Now… Okay.
It's not my favorite way to look at this list, but, here we are.
Performance tests are failing… That seems to be ongoing, so… Someone's gonna have to look.
Laurent Querel 00:03:31 That's not.
That's, so, who created this one? Because I'm not aware of this, performance, pipeline performance testing.
It's a…
Joshua MacDonald (Microsoft) 00:03:41 If you have action. I guess it automatically files when the.
Laurent Querel 00:03:44 Oh.
Joshua MacDonald (Microsoft) 00:03:47 Doesn't… it's not your usual needs discussion, in other words.
Laurent Querel 00:03:51 Okay, because I looked at it yesterday, and maybe, I saw a nice chart, but I didn't pay attention to the… To the last update, and maybe that's,
Joshua MacDonald (Microsoft) 00:04:06 It's parsing Go collector logs, it sounds like.
Anyway… Let's move on from that. Automated.
issue. I know a little bit about… let's see, I can't tell how many people are here. Not very many. Great. I know a little bit about these next couple items, so I'll say time slice and… plan and execute. I don't want to go in depth here. I know that there's a couple of issues filed, this sort of connected distributed leased, receivers. What we're looking for here, as I understand it, is a kind of global work coordinator function. So, in this case, asking for ways to maintain replicas and have them have some sort of exclusion between each other, it made me think of Etsyd right away, so I put that comment in this one.
Laurent Querel 00:04:55 This work coordinator is distributed, or is it the one that we created recently?
Joshua MacDonald (Microsoft) 00:05:01 I'm using the term that you've invented, a work coordinator, to describe this feature. I think this would be a request that I… to me, is a request for a global form of work coordinator, potentially a work coordinator that allows multiple Processes across multiple machines to coordinate work.
I think that's in scope, but this here is a specific use case for that, and I wonder, eventually, when we… when we talk about, sort of, lease management, or coordinating across machines, and when… and what technologies we will use.
Laurent Querel 00:05:38 Yeah.
That looks like a natural extension of the work coordinator.
Joshua MacDonald (Microsoft) 00:05:44 Yeah, and it says so. So I think we can move past that. I don't think we need a discussion until we get closer to having a real proposal, and I do like the idea of etcd.
Ottl error modes, Albert probably could tell me about that one.
Albert Lockett 00:05:59 Yeah, sure. It's, geez, this is pretty light on details, but hopefully it's clear enough what we're gonna do. Basically, we're trying to support OTTL and the transform processor. I've been, you know, putting in a few small PRs as I go.
One of the nice things that Transform Processor has on the Go Collector is this thing called, like, error modes, which is basically, like, if you try to evaluate some OTTL expression on a given log, the default error mode is the ignore, which basically means, like, try to evaluate it. If it didn't work, don't do this transformation to this log and go on to the next one.
That's not how things work in the query engine today. Obviously, in the query engine.
if it encounters some error or an invalid type, it doesn't handle it like that. So, basically, what I was trying to do here is just have this, like, placeholder issue for posterity to basically say, as we go to support.
OTTL, we need to handle this, because users are going to want to come with their OTTL programs, they're going to want to stick them on our engine, and then if all of a sudden, you know, they were relying on this, ignore behavior, then it's not going to work the same. Their programs are going to fail, so… That's basically what we want to do with this one. How we're gonna do it? Again, not specified, but this is what we're gonna do, I think.
Joshua MacDonald (Microsoft) 00:07:26 Makes sense to me. I can imagine those programs.
So yeah, users will write those.
there's some older ones here. I don't think we should go back as far as December 11th, since I think some of these are already fixed. Memalek was a little bit, Boca, and I know some PRs there happened.
I'm sort of looking for something we really need to discuss.
Hmm.
Drew Relmas 00:07:56 Folks, sorry, I joined just a minute late. I just wanted to address one of Pierre's comments, was we can edit this triage view however we want. This was just my first go at it, and obviously we have a lot of backlog needs decision from weeks and months ago before we started doing this.
So, yeah, I'll talk with maybe Pierre offline and continue iterating on this. But for now, like, Josh, you should be able to at least see created dates. You can see, like, created November 19th, so the only ones I think we really need to triage are those created in the last few days, right?
Joshua MacDonald (Microsoft) 00:08:35 Yeah.
Drew Relmas 00:08:35 Also, GitHub's not populating needs decision for some reason when it should, so these are landing in no triage. I'm working with Trask to maybe open a GitHub support case for this.
Joshua MacDonald (Microsoft) 00:08:48 Got it.
Okay, well, I think we looked at all the new stuff, let's see… Rust, hash… oh gosh, that sounds fun. I love… I love optimizations. Ben filed that one, very good. I agree. And yeah, we've done… okay, how far back do we go? Till last Thursday, which was… Okay, I think we can call this one done.
Cause I…
Laurent Querel 00:09:14 Can you go back to just when… on the notriage, I see, because based on my understanding of what Drew said just before, looks like there are multiple things interesting, potentially, in the notriage. The first one, for example, ADX, Jason.
P. Data Encoder, can you…
Joshua MacDonald (Microsoft) 00:09:33 I was gonna end up back here, but let's just stay here. Okay. So, so… This is from Nev, and I'll say, ask Pierre if he might want to comment. I know Pierre has been working with Nev on the topic of, JSON, since I saw JSON, the keyword.
Pierre Mariani 00:09:55 I don't know this one particularly, I know that Nev is… Pushing to upstream a number of Features that they've been running for some time.
And I know that he's not particularly, or, you know, I think the expectation is the community will support it going forward.
Laurent Querel 00:10:17 So, so why I selected this one is for the following reason.
I didn't look at the detail of this one, but, the codecs infrastructure gives us a lot of flexibilities. I think the… there are pros and cons regarding that. I think we should. So, I'd like to avoid to end up into a situation where we have 10 or… 20 JSON-like, codec.
So we have the ADX, we have the… whatever JSON, I think we already… we already have the one for the… we have two, GSON and CSLOG JSON.
So then maybe ABX, and then maybe some others. So what I'm saying is.
We should, as much as possible, to have a very efficient, flexible.
our JSON codec that is configurable, because the codec infrastructure allows that.
And, when there is very… something very specific.
where, for whatever reason, it's not easy to express with the standard JSON configuration for the CADEC, or for performance reasons, there are some… something very specific that we need to optimize, then we can create a new GSON-oriented codec. But I think we have to avoid to create a new GSON codec for every variation, because there's a way that will be a… Probably a nightmare, and that will not exercise very well the generic JSON codec that we are trying to build.
Pierre Mariani 00:11:57 Laurent, I was looking at that, and I didn't get to any concrete point, but I had some questions.
JSON can be one of the lower layers, right? And then, when you encode some data into JSON, you make some decisions, and… Company A or Service A may encode dates this way, and another company may encode dates that way.
Yes.
Is the codec intending… intended to be… Okay, I don't know how to fit… So, GSON serization, and there could be multiple ways of encoding a date, with… configurable mapper to go from a data structure to JSON.
with… Service-specific… You know, design and constraints.
Do you… and so… the… the local maximum I got to is that… Kodak would understand how to convert from OTAP to service A or B, and then can use some… Simplish JS sensorization… The raw functions that… Or not, alright?
So, I don't know how to draw the boundaries between codec and JSON helpers.
In that serialization.
Laurent Querel 00:13:34 Yeah, so… I can provide the example we had with, with the CSLOG stuff, where we… we basically… so… so First Connect are about… Decoding and oncoding.
Both of them, or one or the other, depending on the codec.
So it's either format X for format JSONX to OTAP, OTAP to JSONX.
And, when we are, for example, parsing the G zone, the codec… the GZON… let's say the generate GSON codec could come with a set of paths to map, an open telemetry Field or attributes.
And you define a specific, She's an ex-pass.
For that, and knowing all those expats, we can… we know that there are some implementation, and… We, we discussed that with Jack, a few months ago, but they are a very optimized way to capture, basically, from any kind of JSON document.
big or small, just what we need, and we map that to the OpenTelMSP model. That could cover a lot of use case, and then we end up with just, configuration that you can copy-past, and you get, oh, support for AI ADX, JSON, just, it's just a copy-pasting, 100 line of, YAML file.
I think that will be the ideal solution for most of the cases, and the opposite is also true. We have, let's say we have an OTAP representation, and we want to map that to a JSON document that will… I think, maybe I'm wrong, but in the opposite direction, I think that could be based on exactly the same kind of configuration. XPass, and you basically drive the serialization based on that.
And, in my opinion, that's the thing we should favor first, and when there is a real need.
Then we, we, we accept very targeted, specific, at least in the core components. I mean, later, if we have an ecosystem and people are happy with creating a huge amount of codec, why not? But I think for us, that could be the… a nice approach.
Joshua MacDonald (Microsoft) 00:16:19 Cool, and I see that Nev is actually filing issues as we meet here, so some have come in while we've talked.
So, I… I want to reserve… I will do some research on the newer ones that he filed there. I will say that I filed a few of these, just to kind of close out some, like, nitpicky things in one of Nev's PRs. And then… as far as no triage, the last one here is actually one that I opened, this afternoon. So I've been starting to work on, like, what do we do to get to be official OpenTelemetry? I will have more to say next meeting, which is in the new year, but this was, you'll see where I'm going with this.
we don't have a very formal spec… like, correspondence matrix and feature completeness and verification for all the different variations of OTLP that have happened, and like, how do we get to where every one of these issues is rigorously settled? That's what I'm talking about here. So this is sort of like an overview tracking issue, and then I collected all the, like.
old issues that were under this umbrella of, let's figure out the nitty-gritty details, put them here. Mainly, a few comments from my agent, and… and, you'll see that I, So this is, like, just to kind of lay out the scope here. We have 12 releases of OTLP right now, and I put down some requirements for what we should be doing over the next 6 to 12 months.
So, I don't know if we need to discuss that here. I'm eager to get to the agenda.
Drew, would you say with our new process, we did it, or should we go back to this more…
Drew Relmas 00:18:01 I think… I think we did it. I think we… and I'm… this is probably the most pressing thing for me to do over the holiday break, is to actually go through and make the needs decision queue empty. I do think that there's needs discussion, which is, you know, things that I think are valuable or interesting for the maintainers to all look at.
So, yeah, I think I envision needs discussion being the primary column we look at in this meeting, instead of needs decision.
things and needs decisions should either be accepted or moved into needs information or needs discussion. So, I… I think we could… if anything in needs discussion looks interesting today, I think we should talk about it. Otherwise, hopefully the cues will look a little clearer when we meet in the new year.
Joshua MacDonald (Microsoft) 00:19:02 Got it. And I see some of these are old, some of these are new, I know that some of these are on the agenda as well, so this one here, I think, is gonna come up. And then I also want to just, since we're here, I want to, watch this one. Pierre wrote this following our Thursday morning meeting last week, and I thought it was a very good summary, so I recommend If you're worried or concerned about or thinking about how we do AI development, Pierre has written it down, and if you missed the meeting, also, that's good. Even has links to the recording, so very thorough. Thank you, Pierre.
Okay.
Laurent Querel 00:19:37 Excellent.
Pierre Mariani 00:19:38 Yeah.
Drew Relmas 00:19:39 I thought… one interesting thing I also want to say is there are a few issues opened relating to the Go implementation of OTAP.
Which we haven't seen a lot of interest in in a while, but I put a few of those in needs discussion, I believe.
Joshua MacDonald (Microsoft) 00:19:53 Oh, thank you. Truth be told, there were 250 issues filed against collector contrib… I mean, security advisories, these are coming from Anthropics.
OSS scanner in the last two weeks. I triaged all the ones for hotel Arrow components. I filed issues by downgrading the issues to plain old bug reports, and then there's lots of contributors out there.
I'm trying to steer them, but I was gonna ask for some help reviewing code if… If I don't find volunteers and need it, I may ask the group here for some code reviews. And I'm only halfway through, there's maybe 3 or 4 more issues I need to work out. But this is actually what got me thinking about that very rigorous compatibility promise that we need to make, how people are going to expect our Go component to match very well to our Rust components in the future, so… You will see more of that, Drew.
Cool.
So, yeah, so I'd love to turn it over to Laurent to talk about this multi-tenancy support. Of course, this is something I love to talk about as well, and I want to hear what's new. Mainly, I think it might be that we have this interest from Bartek.
on the same topic. So we have this one, at least.
Laurent Querel 00:21:09 Yeah.
So, I didn't yet, comment this, this one?
It was definitely a topic that we discussed many, many times in the past.
But we have some very nice, use cases, presented by Bartek, so that's great to be able to Yeah, to uncover the various approaches for different type of two scales.
I will try to keep everything under 15 minutes, just to make sure that, because I really like to see Jake and you, Being able to talk about entities and the blog.
So, I didn't prepare anything, but I can… can you move back to the Google Doc? I have some kind of, yeah, very basic plan. So, I try to… to enumerate here the… for me, the… What is in scope?
What we already have.
And, and what we have in preparation, and what I think We… we… we were, Developing, but in my opinion, is too complex, and there is probably a path for something more powerful and simpler.
looks nice, but I will explain why.
So the, the, the, what is in scope? So for me.
for this open source project, I think what is in scope is Something where we can leverage the… the… the model that we use, the engine, the group, and the pipeline, and, And it's not a multi-process approach, it's a single process approach, and inside the single approach, a single process approach.
we can try to do our best to do CPU memory isolation, and some form of network isolation.
So there are some of that that are… easy to achieve, especially on Linux, for the CPU isolation. You put, if I remember well, Joshua.
hierarchical, CPU, limit kind of thing, which could be achieved with a SIGO V2, or the various extension inside Linux. So, obviously, we need to leverage it. We are already leveraging CPU thread pinning, and, this kind of, nice approach. So we have currently, An internal design, a street parkour, share nothing approach, that is very, very well compatible with this idea of tenancy support.
What is not in scope, in my opinion, is something that will rely on some external controller mechanism.
For me, this project is focused on a telemetry data pass.
And… and nothing else.
Some more advanced controller outside of this telemetry data paths could exist, and we need to provide every kind of APIs to, let that happening.
And do our best inside this Talentry DataPass to do some MIP determinency support.
So I will personally left, outside of this project, everything that is… Controlling multiple of those things in order to achieve multi-tenancy with a stronger isolation.
Not saying that could not be revisited later, but I think at this stage, it's… Like, an additional project with other things outside of this one.
Joshua MacDonald (Microsoft) 00:25:09 Are you thinking of something specific, or have you seen a proposal? Because I can't quite associate what you're describing with a proposal that we've seen.
Laurent Querel 00:25:17 No, the… so the… I think the, I think it's… in… when I read the document, the GitHub issue that Bartek,
Joshua MacDonald (Microsoft) 00:25:29 Okay.
Laurent Querel 00:25:29 If I remember well, I tried to avoid to mix different things, but if my memory is not too bad, I think he was mentioning a multiprocess approach at some point.
I'm just saying that, For me, what is in scope is when it's inside the same process, the one that we manage, where we have already the street parkour and so on. We don't necessarily need today, shared memory to interact between and synchronize between multiple processes that will offer, a better resonation.
So that's what I'm seeing. The difference between what is in scope versus what is out of scope is… Everything that will require multiple processes.
For me, is out of scope for this project.
no… we already have a strong foundation in terms of model on which we should rely, the engine group and pipeline. We could, I think the concept of tenant is not explicitly done in the project, which is not necessarily a big deal.
As long as we can map the existing concept with whatever you think is alternate.
What the work that you did on the context?
is a good example. We can… Define a tenant based on multiple elements of this context.
It's not necessarily the presence of a tenant, either. It could be, just, maybe, some, Some identifier that we derive from the authentication, or combination of various things.
So leveraging the engine group pipeline slash context, I think we are already in a very good shape for that, and we have this concept of, hierarchical policies, so we could imagine that we have For example, we want to reserve a specific amount of CPU cycle and memory for a group.
And inside that, you have multiple pipelines, and then we can share those sources inside this group. So what we can easily achieve is yeah, limiting the CPU that… the mini CPU on which you can access for a specific pipeline, and using… leveraging this hierarchical representation model pipeline to define, how we distribute the initial budget.
That, I think, is very easy to achieve.
Now for the memory, that's where it's very complicated.
And so CP resolution, I think we are closed. We just have to basically implement the, Yeah, this 0075C that you, you basically, created recently.
For the memory isolation, I think we did so many, experiments.
I continue, making sure that… because… so, the complexity of the… The nature of the problem is… We are already able to… when we use GEMalloc.
to know how much memory has been allocated and deallocated per thread. And because we have a mapping thread pipeline.
We… we have, in some way, already some… some kind of, memory usage, that are… visible directly with the correct mapping. And then, because we have this logical grouping of pipelines, we could imagine that we have some memory limiter that will act per pipeline. The complexity is when we have multiple pipelines connected with a topic.
Then we are in a territory that is a little bit more complicated, because we have to… to account, a memory buffer or an Apache Arrow record that has been allocated in one pipeline, then that's been transmitted, but magically, the memory usage didn't disappear on the first thread. It's still there because of the way the memory indicators are designed.
They… they do this very nice optimization consisting to, when you allocate in thread A, and you deallocate in thread B, in fact, the thread B does not deallocate, just Batching the location, orders.
And sending that periodically to the… to the memory locator.
that will work on the thread A in order to remove every kind of synchronization across thread. That's basically the way it's working. So, we can't really rely on, what Memalloc or GEMALOC is giving us to determine if a specific pipeline reached a limit or not, because it's not the exact number. Except where we are in a situation where there is no communication via topics. In that case, I think we are in a good shape.
So… We… when I say we, Lalit and a few other people, worked on trying to Do that, even if there is a strong limitation in the memory allocator layer.
by iQuin Ting, and it's involving a lot of collaboration between the components, And the memory allocator.
Or just between the component and the engine?
So that's where I started to think that, whoa, that's becoming very, very complicated and error-prone.
Because, it will… it will require the collaboration of core component, and potentially later, ecosystem-oriented component, and I don't think that the story will, will play very well on the long term.
And even for the core components, that would be approximate, an approximation, and, I think very, very irropon. So then I started to explore, a different approach.
Can we use some very advanced, low-level API of the model, memory allocator, like PMALOC.
I think we can.
Is it the best approach? I'm not sure. I think there is another avenue consisting to create our own memory allocator customized for DFE, where we… we leverage the knowledge we have on this, fundamental design, and where we know the boundary… where are the boundaries. Pipeline equal one thread, Pipeline are organized by group, pipeline talk through only topics, and that are very, very strong it's a model that is, I think, now… Work well, that we… on which we can rely, and… and where we can basically integrate the memory indicator, so I started to… to… I started to create a proof of concept, it's far from finalized.
But there, there is, A good chance for that to work well, and without requiring a collaboration of at the component level. It will require a collaboration at the MGM level.
So, basically, more on the, the topic boundary.
And… and we could even reach this… the proof of concept I had was able to determine the number of allocation and the memory usage per node.
So that would be, if you think about it, it's something that… Is… in terms of instrumentation, very, very, granular. You can imagine, you know how much memory the batch processor consumes.
And… and that generically, for every, for every node. I think that will be great, and will give us A better way to implement the policies for the memory allocation.
that we want to achieve, without requiring collaboration of nodes, just the collaboration of the engine and a custom memory allocator. The just is maybe, underestimated, but that's the… That's where I think we should go, at least try.
Because that will be, in my opinion, a better, longer-term solution.
Got it. Okay, that's it.
Joshua MacDonald (Microsoft) 00:34:42 One of the first things I hear, I accept, your, hypothesis, which is that, you know.
So you're right that we've merged a couple of RFCs, and I'm not convinced we have it all the way right yet, even the context parts. And… but one of the things that I had been thinking we were after, you just expressly kind of stated that it's maybe too much complexity, and I'm ready to accept that. And that's to say that we have this context mechanism that is fairly complex on its own.
you could imagine doing a really fairly optimized hash function, we'll call it. So it's like, given a context, I want to, like, quickly hash it to determine who owns it.
Give it a tenant concept, and you're right that tenant is just what you make of it. It's like a feature set, not a thing.
So you could imagine having a tendency definition that computes ownership, and then for every piece of memory, you take the current context, and you count that memory, and you put it in a table somewhere. And I think what you're saying is that that will be error-prone.
And maybe too much complexity.
And instead…
Laurent Querel 00:35:51 Because you need the.
Joshua MacDonald (Microsoft) 00:35:52 I can write a malic library, which is also a complexity, but maybe simpler overall. I appreciate that.
Laurent Querel 00:35:57 Yeah, because I… I don't see… without, something very low level.
based on the values LFC, everything I saw was based on a deep integration into many components.
Not only the engine, which… Yeah, will not play very well when we will extend the ecosystem.
So the solution for me is the… if I had to summarize in a few words, we rely on, an asynchron time, like Tokyo. It would be any other runtime, in fact, but we don't really care. When we, when we… When, basically, the control is giving back to a task related to a component that will consume a channel.
We… we are… we know when that happened.
And we can… we can act at this point. And… and we already have, in the context of this task, because we… we did this deep integration for the instrumentation.
We know which pipeline, which group, which node.
And that's the entity. It would be a good transition for Jake regarding the entities. So we have, basically, the attribute of the entities.
And that could be, basically reused. We just have to, let's say.
Have an entity registration at the memory allocator.
So basically, this combination of things correspond to this, entity ID 123, so just a number.
And then we can basically, at the memory allocator level, when we switch the context, the logical context, corresponding to the assignment time.
We know where to increment the contours. It's no longer, something… a thread, no, no, it's, at the component level.
And then we can do similar things for the topic, and have a better understanding on what needs to be accounted on one side versus the other one.
So that's why I think it's generic, that should be… I think the proof of concept was… it was about 5% max, lower in terms of throughput.
at the memory allocation speed, I mean, in comparison with something like Mimaloc. It was not exactly the state-of-the-art, but close, but with much more capabilities. So, now, where is the… So, for me, it's acceptable. I'd like to spend a little bit more time on that, but if it's, if I can confirm that, I think that will be a better solution.
Joshua MacDonald (Microsoft) 00:38:53 Alright.
I am ready to accept that, hypothesis.
Well, any comments out there on that topic?
Pierre Mariani 00:39:05 I, I have a Nev question.
He found this incorrectly.
The system would allow us to do detailed accounting of the memory.
But what if… We relax the requirements, and we say we want a counting of memory at the, whatever, 8 kilobytes, or whatever, pick a number.
those… Does that allow interesting trade-offs in terms of still doing good enough in accounting, but having a simpler implementation?
Laurent Querel 00:39:42 I think that that's more or less what is happening, in fact, because the memory allocator is not… allocating, I mean, the… the… the… The pages that are… the value syscall done by the mirror allocator to the, to the kernel to get pages.
I think there is this, contour that is used, so that will be, yeah, Fixed-sized memory region.
But, the model memory allocator are already giving you something more… Specific, like, okay, how many bikes have been… has been allocated.
So I don't think we… I mean, we have the choice to be more or less precise, but I don't think that will fundamentally change a lot. It's, it's more, okay, are we, are we, implementing a counter, by page or per byte, more or less?
Or maybe I missed something in what you are saying, but
Pierre Mariani 00:40:49 No, no, thank you, Riah. I need to explore more.
Thank you for your answer.
Joshua MacDonald (Microsoft) 00:40:55 the way I took this presentation was that we should not expect to do per-tenant memory accounting. We should do per-node accounting, and we should get really good at it and keep it simple.
And if there will be tenancy related to memory isolation, you're going to try and get your requests into the pipeline where that tenant is the owner of the memory.
Laurent Querel 00:41:21 I don't want to over-promise anything, I think, but we… first approximation will be… The nice benefit is… was the component level, but I think, first, if we already have the pipeline level, I couldn't think of memory usage precise.
And if we say, okay, Someone wants to assign or to attach this concept of tenant to this pipeline instance, then we will be able to do even a tenant per pipeline control.
I think there is a chance, to be able to… do also the pertinent, in a more granular way, but I'm not sure, I didn't, I didn't, try to create a proof of concept of that, but I… I think it's very close to what I just described before. If we have an ID for a component.
And we combine that with the ID for a tenant, and when we do the… if we consider that the tenant is known when we is, like, a metadata attached to a PData message.
Then there is no real reason why we will not be able to account pertinent.
Joshua MacDonald (Microsoft) 00:42:41 Okay.
Laurent Querel 00:42:43 I didn't look at that enough, but I think there is maybe an option there. Okay.
Joshua MacDonald (Microsoft) 00:42:49 So, not excluding that… that potential. Okay, thank you.
Okay, very good. I want to get to Jake's topic. I just briefly put this, item on the agenda to share that I have a PR. Now, what was I trying to do with this? Well, we created a blog, and I was always worried, like, the first problem with having a blog is that someone expects you to update it, and we don't… And, like, unless we all do that, we will not have a very active blog.
So, the second thing is that I don't think it should take very long to write a nice blog post, and it's actually sort of an exercise in writing. I tried to make this a very fast post. Of course, I found a lot of problems, and it was not as fast as I wanted it to be, but I'm trying to, like, improve that muscle of mine. So, I took the images from the talk that CJO and I gave.
I think there's a few editorial comments we could make about this. Like, I'm drawing message objects, but we don't do that, so maybe I want to put a big X through it. But basically, my point was, I wanted to put those images up there, and the reason we need this is that if you're familiar with, like.
the OpenTelemetry website, like, there's a lot of information here, and you'll notice that there is no OTAP anywhere here, and we're gonna need to be able to, like, put OTAP in, and put the data flow engine in, and we will need, sort of, like, high-level, very user-facing documentation on what we're doing. So this blog post, for me, is like a placeholder for, we can put this content, like, into a super high-level document on the website eventually.
So it's practice in both ways. And the only other thing I would add to that is that in this, I was forced to… I was trying to say, we are 100% compatible, but that's where you get to this issue about how we're not exactly 100% compatible, and I did file that issue and put it we've already seen this today, but this is the new issue that I… that I just showed you earlier, which is covering the full compatibility matrix. And, so we aim for 100%, but we know we're not there yet, and we're… and that's another thing that's nice to see on the blog. So, that's all I wanted to say.
I'm trying to make my blog writing skills better and faster, but we'll see what happens.
And thank you for the thumbs up, I saw them all, thank you all. And Jake, I think we can turn it to you, and if you'd like to present, you're welcome to ask me, and I can find my share button somewhere.
Jake Dern (F5, Inc.) 00:45:04 Yeah, I think, it might be easier if I drive, if that's alright.
Joshua MacDonald (Microsoft) 00:45:08 Great, thank you.
Jake Dern (F5, Inc.) 00:45:17 Okay. Can you see my screen?
Laurent Querel 00:45:19 Yes. Yes.
Jake Dern (F5, Inc.) 00:45:20 Is this reasonably readable?
Laurent Querel 00:45:23 Yup.
Joshua MacDonald (Microsoft) 00:45:24 Hmm, I don't care why.
I see Joe.
Jake Dern (F5, Inc.) 00:45:27 I'm squinting. Well, that's about it, it's good. Does that work?
Joshua MacDonald (Microsoft) 00:45:32 Better, thank you.
Jake Dern (F5, Inc.) 00:45:33 Okay, sure. Anyway, so, just a quick update on some of this entity stuff that I've been poking around. I did push a pretty big update to this RFC.
I'm kind of trying to take what I learned, examining the existing entity stuff, talking with the entity SIG, and just kind of generally making some observations about the DFE and the metric sets that we have.
And I've kind of turned this RFC into some more concrete things that I think it would be worthwhile to do to further refine the entity model in the engine, so… I guess, like, the big headline thing here is, I kind of noticed we model relationships between entities in sort of an inconsistent way sometimes.
We kind of do this by defining these, like, compound entities, like node with topic or node with channel, and then sort of the way that we then assign metrics to, these compound entities can be a little bit weird.
And what I noticed is that if you standardize a set of entities, and you fix them to the real, kind of, I mean, real, it's a model, but the real concrete entities that we have in the engine, like node topic and that kind of thing.
And then you explicitly assign every metric set to one of those entities, and you collapse all of those scopes down. What you end up with is around a 42% reduction in, like, overall open, like, OTLP representation of the traffic.
Which I think is pretty cool, and pretty neat. And there's a handful of other things in here that kind of go along with that.
There's things about assigning a UID to every single entity, and that helps with modeling relationships efficiently and reporting on those. But this is all kind of, I think, you know, it's just additional bits and pieces that are kind of nice to have. So this… This RFC kind of outlines some of that stuff, it talks about, like, what entities, that we might want to recognize, it talks about.
things, changes to the registry that we have internally. It talks about a whole bunch of… well, I'll get to that in a second. It talks about a new API V1 Entities API, which is nice, because this is something that will explicitly report relationships between entities, and it gives, for example, the UI a stable way You know, to basically construct the topology of the engine internally, rather than trying to infer it from signals and sort of knowledge that it has about how the engine works.
And then we get all the way down to, this section here, which is the reference, level implementation, and this would cause a whole bunch of breaking changes to metrics, in short. And so I think that's the big thing in this PR that is worth discussing. Changing all of our scopes so that they correspond to an entity instead of a metric set, and then taking some of those attributes that used to be on those scopes and pushing them down to data point attributes so that we can collapse scopes together, that causes a whole bunch of changes, and I've tried to enumerate all of them.
Here, and you can see it's quite a lot. I don't know, 40 or 50 metrics or something like that, would end up getting updated by this change.
The good news, though, is that, in terms of implementation, this is actually relatively easy to do. Most of this can all just happen at the engine level. We don't really need many, many changes at all, to the nodes or the attribute sets or anything as they're declared. It's just kind of the output that we're shifting around and the modeling, so… Yeah, that's the gist of it. There's a thousand lines in the RFC that describe everything in more detail, but I'll kind of leave it there in case people have any questions or comments.
Laurent Querel 00:49:17 I think it will be nice, Jake, if you can, Characterize a little bit more the… The difference, the braking changes, Yeah.
Still limited, but, yeah.
Joshua MacDonald (Microsoft) 00:49:31 I would guess that not everybody here knows much about entities as a concept in OpenTelemetry, and I had to do some background research even before I reviewed your PR, and even though I know what entities are, and I know the work on entity scope that's been happening.
I couldn't actually explain what you've done here, and I bet the rest of us are in the same boat. So could you give us examples about the changes, or… or actually a background refresher on entities for, like, a minute, maybe? I don't know.
Jake Dern (F5, Inc.) 00:50:01 Yeah, for sure. So, I mean, you know, OpenTelemetry is working on the concept of entities and how that relates to resources, and that's kind of a tangential thing to what's going on in the RFC here. All the stuff on the OpenTelemetry side is very much in flux and being designed at the moment, but Some of the things on the OpenTelemetry side that are coming along with entities is just describing what an entity is, which they've, you know, kind of said is… a thing within your telemetry system, and they've included some recognition of entities in various places in OpenTelemetry. So, like, for example, on, all of the telemetry signals, there's now an entity refs on resource, so you can point into attributes on the resource and say, you know, for example, like, these two attributes, host ID and host name, describe an entity.
You know, they're… there's various other things that are being discussed. There's things like entity events as an alternative way to report entities to a backend and that kind of thing, but a lot of the concepts that I was talking about here with respect to describing relationships between entities.
What kinds of relationships that you can have, and explicitly, tying, like, for example, an OpenTelemetry signal to one specific entity.
Rather than just describing, you know, a whole bunch of entities that exist within a resource is all kind of still being defined. So that's… That's kind of what's going on in the OpenTelemetry world.
what I've kind of tried to do here is, more of just refine further the DFE entity model, which is a little bit separate, and then define how that model maps onto the OpenTelemetry concept of an entity, which, again, it's still being defined. So things like entities on scope, for example, that's something that I was talking with the entity SIG about.
Currently the only way that they have to report entities is on a resource by entity refs, or via this, this other thing called an entity event, which is just a log, a structured log like any other event.
There were some implications for the way that they were designing entity events, and the concept of, identity scope.
Namely, there is this restriction, and I think currently still is this restriction, that you can only have one entity of a given type within a resource, and that causes some efficiency problems.
At least for us, you know, for example, if you had, you know, two pipelines within an engine, which you obviously do, you'd have to declare two different resources in order to report on those, so that's something that I was pushing on the SIG about, and that relates to the idea of reporting entities on scope and not just resource, so there's kind of, like, a whole whole, like, system of stuff going on there.
Laurent Querel 00:52:47 It's basically… we can't… it's not practical, because, I mean, if we follow the… the concept of entity as it is defined by a telemetry, because for us, an entity is any node, any pipeline, any group.
And so on. So the edit channel. So the… we are granular enough where this limit of having only one type of entity per resource will not be practical. It will mean one resource, one scope, per every entity that we have in the system, which we Will not be, very scalable?
Jake Dern (F5, Inc.) 00:53:21 Yeah, yeah, and especially when, you know, you tend to have quite a few attributes on resource, you know, stuff like host, service, pod, container, cluster, you know, all of these different things, you know, that's, yeah, it's very costly, and so I think, like, the kind of, like.
You know, first thing that people would look towards or think to potentially do would be to also report entities on scope, which you could then say, oh, okay, well, you know, these are entities within that resource, they can kind of inherit some of those attributes, at least in terms of their identifier and that kind of thing.
But I think that's a complication that the SIG hasn't really, tackled yet, and they kind of intentionally punted on for now.
So yeah, this RFC kind of tries to skirt around that for the time being. And, you know, sort of regardless of what OpenTelemetry is doing with entities.
Modeling our internal telemetry in this way, and still sort of associating a scope with an entity, is valuable just purely, in my opinion, from the sense of, like, an overall, like, efficiency standpoint, just in how we model things, and… Being able to collapse scopes together and just reduce the volume of telemetry that the engine is producing.
Laurent Querel 00:54:38 I think that an important question, the one I was suggesting before, I think, needs to be discussed.
Because we… The modification that Jake is suggesting are not so big.
In my opinion, but need to be discussed because they… they will change.
The way that some… metrics or event are reported. And if there is an existing dashboard or whatever, Maybe they will have to be, they will be impacted.
So the, the… To summarize, everything related to nodes will not be impacted.
it's more relocated, if I remember well, Jack, and let me know if it's not true.
It's more related… it's matrix and even related to channel.
Right, the syndrome and the…
Jake Dern (F5, Inc.) 00:55:32 For sure. There is also some stuff related to Node. There's stuff related to channel, stuff related to topics, some stuff related to nodes.
But, yeah, the changes are relatively small in a lot of cases, and it mostly involves moving things from scope Down onto a data point attribute, and then, you know, by doing that, and sort of standardizing the set of attributes that you have on scopes for a lot of metrics, you can merge them all together.
And that gives you a lot of wins, yeah.
Laurent Querel 00:56:04 Yeah, so the question is for someone like Drew and all your other people inside, like, which are involved.
In the… how to leverage the instrumentation. We did a lot of work with Drew in this space a few months ago.
Like, we are looking for an approval on the Microsoft side, I think on the F5 side, I think it's okay.
So I don't quite a one that is… already using the DFE engine, in pod, and, looking at the changes suggested there to make sure that what we do will be, Approved, and we are not doing any modification that will hurt too much.
Joshua MacDonald (Microsoft) 00:56:48 So… example for this screen that we're looking at. There's a metric, we'll say named exporter.attempted, and currently it has a… it is in a node scope, and we are going to move it into a Topic scope.
Jake Dern (F5, Inc.) 00:57:06 Not, not exactly. So currently, it's, it's on this, this entity called NodeWithTopic.
Okay. So it's sort of this, like, combination entity, and so we're going to move it onto Node, and then we're going to push topic down to the data point attribute.
Joshua MacDonald (Microsoft) 00:57:21 Yeah, see, that's helpful. Now I understand. Thank you.
Jake Dern (F5, Inc.) 00:57:23 Yeah, baby.
Drew Relmas 00:57:24 Yeah, I would chime in and say I don't have… I think I need to do the additional background reading that Josh was talking about, but, I don't see an issue with this, as long as we're careful about the breaking change communication, because I can't envision someplace… like, for… for… transparency, like, we… inside Microsoft, our internal use cases, we do certain transformation on the OTel Arrow produced metrics. We make certain assumptions about where certain values are in the internal telemetry data.
So as long as we're careful and, like, we document the breaking change stuff, I don't think this will be a problem.
Laurent Querel 00:58:07 Excellent.
Jake Dern (F5, Inc.) 00:58:08 Sure, yeah. But yeah, please do review it, and take a look and see if there's anything here that's not accounted for. I think there's also probably an exercise to be done in renaming some, some of these, some of these metric sets or individual metrics. You know, I think as we sort of, like, reevaluate the semantic model of everything, some of the names are a little bit funny, but… That's not necessarily something that we have to do now. I think, like I mentioned before, everything maps relatively cleanly with just a couple engine changes in terms of how it treats, You know, various things.
But, yeah.
gone.
Drew Relmas 00:58:47 Oh, sorry, I didn't mean to cut you off. Some of… two points I would make, like, based on what we're seeing right now. Exporter.attempted, I recall that there's, like.
there's a node version, which is reported as a shared metric set from, like, the regular exporters, and then there was… export… there was a node with topic variant, I remember, which is used for the topic exporter specifically. So, that's where the confusion is there, but there's a version of it that is just… like, on every exporter node. The second thing is, I note all the extensions above. There's actually a PR out, from Dupenshu to… consolidate these metrics and not have a separate one per extension, so your list might get a little bit shorter, in this case.
Jake Dern (F5, Inc.) 00:59:43 Yeah, makes sense, thank you. That's good to… that's good to point out. I was definitely not aware of the…
Drew Relmas 00:59:48 Same thing with receiver.received. Like, there's a variant that's just on regular receiver nodes, and there's a variant that has included topic information, if you're talking about topic receiver.
Jake Dern (F5, Inc.) 01:00:00 Yeah, definitely. And yeah, the way that I was looking at handling that, I did notice, like, specifically those two that you called out, the receiver and exporter with topic.
The way that I was looking at handling that, and I'm not sure this is the right thing to do or not, but, it was still the same metric set and still the same metric, but in the case where we had, you know, the node, like, topic receiver.
I added an extra data point dimension that wasn't present for other nodes, and I'm not sure that that's necessarily the right thing to do, because that would have two metrics that have necessarily different, you know, different data point dimensions that look like they're the same metric. So maybe the right thing to do would be… To register two different metrics for that.
That would be one additional change to make.
Joshua MacDonald (Microsoft) 01:00:55 Whoa, fuck.
Laurent Querel 01:00:56 I think it's a nice, nice move, and we… if I, will make the existing on-city model even better.
Jake Dern (F5, Inc.) 01:01:06 Alright, I think we're… we're at time. But yeah, please, you know.
Joshua MacDonald (Microsoft) 01:01:11 but we don't have time. Get to my idea about printf libraries eventually, never mind.
Cool. Well, thank you all. We'll see you not next week, not the week. I don't think you're gonna see me for a while, at least. It'll be sometime in the new year. Thank you all.
Happy end-of-year time.
Drew Relmas 01:01:30 I guess… Are we planning on having SIG meetings? I know there's… there was some mention from one of the hotel governance or technical committee members that they typically suggest canceling SIG meetings for, like, the last two weeks of the year.
Joshua MacDonald (Microsoft) 01:01:45 Correct. Yeah, so the norm would be not to have any meetings until the first week of January.
Laurent Querel 01:01:53 Yeah, I think we can, we can live with that. Okay, put that.
Joshua MacDonald (Microsoft) 01:01:56 in the notes. Thank you all. Make it so.
Laurent Querel 01:01:59 Thank you.
Joshua MacDonald (Microsoft) 01:01:59 See you after the break. Happy holidays.
Laurent Querel 01:02:04 Thank you.
Drew Relmas 01:02:06 Bye, everyone.
