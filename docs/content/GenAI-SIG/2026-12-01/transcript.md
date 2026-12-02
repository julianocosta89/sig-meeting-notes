SIG: GenAI SIG
Date: 2026-12-01
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Liudmila Molkova 00:01:32 Hello, hi everyone.
Let's give people a few minutes to join.
Tammy Baylis 00:01:39 Hey, everyone.
Liudmila Molkova 00:02:01 Okay, so feel free to add topics to the agenda, and if you… Yeah, if you have anything to discuss, please add it there. Also, please add your name. Here is the agenda doc.
And… I think… We have Pereira here to talk about AGV2.
how folks feel if we, wait a little bit longer, because I think… Felix was going to be here, and I would love him to be here for this discussion.
And while we are waiting, I can… Under ties.
some refactoring I've been doing.
So… I want to organize dogs better, they are a little bit chaotic and not grouped.
So what I'm proposing… That in Docs, this RIDNI file… with list operations.
For models, this is mostly handwritten.
This is the agenda cooperation, so we can organize and group it however we want.
These are some common sections that we used to have among all the generated stuff.
But then we can jump into some specific operation, and then specifically list everything that's related to this operation.
So this is handwritten.
But these tables are… Generated, essentially, an index.
So, the only generated parts are just ones that is hard to keep up to date.
But we can still write some… Whatever the handwritten text we want.
But then, if we jump into a specific metric, Or a specific span.
It is only the span. This file is fully generated, there is nothing handwritten here.
And there is a document per span, so that, like, it's easy to navigate within one document.
Same for metrics.
events are… And then, essentially, we have this… Registry folder with everything, all signals.
This is just also a generated index.
we don't have to have it, but it's easy to navigate.
And… R… All the handwritten… sorry, all the handwritten text goes… to these operations.
and READMEs.
something to think about, but I think we need to figure it out before we declare stability, because currently our dogs are hard to, even Marcus, with any stability level, it will be mixed, and it's hard to navigate in that.
Trask Stalnaker (Microsoft Corporation) 00:05:51 So, what's the first grouping, if you go to the top README?
Liudmila Molkova 00:06:03 The first is… preparations?
So, listing all the operations we have.
With some additional grouping by model, by, the Agentic ones.
the protocols, Relations is its own category.
And listing all the technology-specific stuff.
Trask Stalnaker (Microsoft Corporation) 00:06:25 And then, inside of the inference… Operation…
Liudmila Molkova 00:06:34 So these are the different spend types, essentially.
Trask Stalnaker (Microsoft Corporation) 00:06:39 Okay, so operation doesn't mean span type.
Liudmila Molkova 00:06:45 It is one-to-one.
Usually.
Trask Stalnaker (Microsoft Corporation) 00:06:48 Gorgeous, okay.
What's in the client inference? Could you… Yeah.
So this is… oh, okay, this is the… the one span, and if there's a metric associated with it.
Liudmila Molkova 00:07:08 all the metrics, right? So, we currently have a problem that it's not clear which metrics are associated with which operations, and it solves it. It says, okay, this is everything associated with this operation, do not report anything else.
Trask Stalnaker (Microsoft Corporation) 00:07:23 I like that.
Yeah.
I also like that the, the… how to count tokens ended up on a main… on, like, the main page.
Liudmila Molkova 00:07:37 By accident.
We had surprisingly… Small number of, like, handwritten things.
So, they… landed on the top page, we can change it however.
We want, it's just that we never touch the registry, it's fully generated.
Trask Stalnaker (Microsoft Corporation) 00:08:03 And in the registry, what's under the… what do we put in spans here?
And how… is this different from your showing, oh, this is what you're linking to directly, so we don't have… Yeah. Okay.
I like that, also. Yeah.
Liudmila Molkova 00:08:24 Cool. So, Dan, I'll send the PR, it will be awful, but… I'll get straight.
Okay, so… I think we have the quorum for the discussion about ATIF.
Should I hand it over to Pereira, or to Sujay, who wants to present, or… Do you want to present, Pereira?
Pereira Braga (Google) 00:08:56 So, Jake, if you can present the slides, I think I'll prefer.
Sujay Solomon (Google) 00:09:00 Yeah, I can present, and then you can talk to it.
Pereira Braga (Google) 00:09:03 Yeah, so, so just to, to give, a quick, so, so we're here, there's, Suit, Sujay, and myself.
We work with Lu DiMila, but, we're working also in this kind of, like, project for, for some time on, on, focus on trajectories, for Google.
I'm the observability TL for Google.
And the… just give a little background here. We were working in a format for… we were focusing really on observability for trajectories.
And we're, we're, discuss across the company and trying to agree with, like, a format for, trajectories, that we have many, many different, definitions of trajectories in Google.
across Google DeepMind, and Cloud AI, and AI infrastructure teams, and so on.
And we tried to align in a format, and we're trying to kind of open source that format, and we said, oh, it's really, like, annoying that we open source this format, and Sujay as well, one that came up with this framing as well. It's really annoying that we come up with this proposal, and We have this working harbor with ATIF that's going for quality, and we have another way to do it for observability.
So we prepare our work, prepare all our open source of this kind of format. We have everything approved and stamped.
So… but then we engaged with, and by the way, during this process, I don't… I think Felix is here. I don't know if you joined that meet, Felix, but, some other people from Entropic joined that meeting. If you didn't, I don't recall. We have some people from, OpenAI and Entropic that joined our original meeting on the original protoproposal. We have as well some people that joined later, from Hugging Face on that discussion.
So yeah, we had all this format, we're like, let's open source, we're trying to focus how to solve observability, and we sat with people in Harbor and discussed, what about instead of we have open source this other format.
We avoid, yet another open census, open metric, who open the kind of story, like, let's… let's try to figure out from the beginning, right? Like, can we… are we open for creating this as ATV2?
And… and our board team was very open to that, and they were very engaging, and give a lot of good feedback, and so on, so we kind of, like, re-engaged with them. We redefined this as ATV2, and we had a, RFC that I shared, in KubCon with Ludmila and Trask.
And some other people that were there.
in how we're approaching this to define this ATV2. So mostly ATV2 is the way that we're trying to define. AT4 region is used as a way for me to, as I run my agent, and I can kind of, export that trajectory, format.
Which is open, vendor neutral, and so on, to do quality analysis.
But our goal, that we work together with Harbor is saying, hey, can we do in a way that we can solve as well the quality and training perspectives, but can we solve as well, like, observability goals? Can we solve as well, like, other type of, like.
Analytics that we use in analytics, reinforced learning, benchmarks, etc.
Can we do this together in… with one format, right? So, ATV should become the proposal that we convert from our internal format to this kind of, like, proposal, as you see there. The link in the RFC is in the bottom of the slide deck, by the way.
is how we can grab from any of those agents, generate this kind of, like, event type, which is called HATV JSONL, which is append only.
Can we use this as to define our consolidators as our trajectories? And it can use for all the benefits and all the goals that we have across the board here, right?
The key part that ATV2 is different, let's say, from the previous versions, like V1.7, V1.8, is really the focus that we want to have that solution for streaming capture.
For quality, it's not that important to have the live capturing of the data.
But for observability, it's really important that we have this streaming capture, right? Like, so we really build from that perspective.
We want to make sure that we support, as well, not only linear runs, we want to support, like, a tree lineage, so this is something that we kind of, like, focus, because the agents nowadays with harnesses and microagents, or the agents, when they have a swarm of agents working together, it doesn't really fit in the way that the TFV, I don't know, 1.8 or 1.7, was defined. Before we say it was a bit better on that, but it was not a full tree, lineage.
We want as well to define those kind of action records for two calls, results.
and names that vary by harness. So we… how we kind of deal this across harness, we… is something that we want to redefine, and make sure that this works, in, with… with a big payload, in line, so we have this kind of, like.
Basic understanding of your agent directly from the harvest there.
So this is what we kind of, like, proposed as a native feature, and… and luckily, we got a really good alignment and a good partnership with Harbor, and, we got kind of, like, a previous approval, and now we're working to define that in a separate report.
the ATV2 dataset, and this is happening since last week, although if, like, the US holidays, there was a little bit delay, on delivery here, but hopefully we have this week, or next week, we have that, landed, fully landed there. It still followed the same, RFC that you see linked below.
It's just on the Harborframework slash ATIF now. We're writing up… there's a kind of a, a branch, with the… all the codebase that you write in there, with the site, instructions, documentation, etc, etc, etc.
I think we can… next… So, yeah, and then it goes to the part that I kind of, like, working with Sujay and, and Liudmila here to, to, to figure out, is really, like, how… how… so we see ATV2 as really, like, the, the, let's say, the storage format of this trajectory, right?
We don't want to ever depart as hotel as the wire format to receive this dataset, right? The datasets that you need to observe it.
And the way that we're approaching here is that there's a really clear relation, some kind of, like, hotel semantic conventions, and there's also some ATIF definitions that we have here.
Those concerts are very lined up.
We have two approaches that we… we… we… we are considering here, right? Like, how I can, really use, let's say, those trace pans and events, and convert them in this AT format. And as, in a way, as well, if harnesses, they have a very rich, trajectory format, I could consider that from, ATF to, to auto, like, streaming.
access of that event as well, right? So we're trying to kind of, like, figure out how this connects, and this started a conversation. The first conversation that we had in the open was in Kubukon, Trask was there, Liudmila was there, and we're trying to figure out, like, hey, how we approach this problem? We see benefits here and benefits there.
And… and that's the part that we kind of, like, come into this forum and… and start this discussion and figure out how we do this open discussion to, partner, on… on this work here, yeah.
Maybe I should do a pause here. I don't know if Sujay Liudmili wanted to add something in the meantime, and…
Liudmila Molkova 00:17:15 Thanks for the presentation. I… I'm curious what the community here thinks, and what you think about how we… what is the intersection between OpenTelemetry and ATV2? And it's… it's not this… I don't think it's simple. It's my understanding that ATV2 is mostly focused on the storage, while There are the trajectory events that are streaming events.
And at least I think about them as telemetry, and there are a bunch of attributes, as you're showing, that are… probably have a good place inside semantic conventions and open telemetry, and probably more.
There is a lot of intersection in small things, but essentially the trajectory is more of a storage concept, so it my impression, it does not belong in open telemetry fully. What I'm curious about from the community, from people working on harnesses, or instrumentations.
How we would work together. What is the… would we support both OpenTelemetry and trajectories, and so on. Yeah, Chris, thank you.
Chris Larsen 00:18:35 Hi, sorry, I wish I could have made it out to KubeCon and Hyper. I'm kind of curious, it seems to me like ATIFF events are sort of spans, in essence, so why not just… Consulate on tracing as the instrumentation path.
and make sure all of the new ATIFF V2 fields or structure is present in the attributes, or wherever it needs to be. And then, if you need to store it in a specific way, you could, you know, convert it into the ATIFF format. But for instrumentation.
I don't know that it makes sense to have two different formats, so I'm curious about what people think are the divergences that… Really need it, and whatnot.
Pereira Braga (Google) 00:19:20 Yeah, great question, Chris. So, I think from the perspective of the, the… what Tuli Mil said, right? Like, I see the ATV2 as the storage format and SDI format, right?
how we transfer the data from the agent's RTEL, right? And how we… how we store these to… to… for quality analysis for someone who's ATP2. That's the way I see those.
The… The part that I think… the other part I want to kind of go to your comment is that, yes, I believe the first step that we have here is really to understand the small difference that we have in the semantic conventions, GenAI semantic conventions, and figure out how we close that gap. Those are very small things, and then they can be done with spams.
and maybe some, some, some events, existing log events that exist, right? I think that's the step.
zero, right? Like… The other part that I left as a question, to the group.
And, when I talked to Trask and Liudmila, and, and again, I… Ludmila, Liudmila keep talking about that in different, venues.
is that there is a… there is a need to really kind of, like, fastly, in… from the observability perspective, I need to really fastly understand the whole view of a trajectory. And from that perspective, it's much more optimized understanding the whole set of turns and that the harness understands. So, in an agent that's formed by a harness and multiple micro sandboxes running, right? Like, the brain, the hands.
There's a huge benefit to understand that as a one blob that comes, and we stream that through the dataset.
And as I point as a question, again, like an exercise that we need to do that you… I'm proposing to do that together, is really, like, is there… I… my gut feeling is that there's a really good benefit to get those.
Upstreamed, and then enrich it with more spans.
But this upstream would happen probably as, like, a nice event, hotel event type, maybe a specific event type that we will discuss.
And then we can augment over time as more, kind of, traces happen through the calls in the box and so on, we can augment those.
as extra data appears. So that's really, like, the part that I kind of, like, push into… for us to discuss and analyze, and… and maybe as an exercise, as practical exercise, that you go through it and figure out the benefits here and there. Yeah. I will hand off to maybe if Chris or Sumit want to add something else here.
Summit Tuladhar (Google) 00:22:09 Yeah, I think that's right. So, the ATV2 would be the stories and analysis format. However, we need a clean transformation from hotel to ATFV2. And to do that today, there are some, semantic gaps in hotel.
Where you cannot exactly define what a step is.
we don't have a step number or step ID in OTEL. We have basically the trace hierarchy, but it's kind of a loose definition because there are existing issues around what a… what a reasoning step is, which… which, Generate content called… resulted in certain execute tool calls. I think those need to be part of the same step. So those kind of, like, we have to add a few identifiers, that have meaningful things in OTEL. What is a trajectory ID? How does it differ from the conversion ID, which is the session ID?
There's also, kind of, how do we go about breaking the existing prompt responses, which are, you know, keeps on adding to the history? How can we have, like, delta changes, for each prompt instead of carrying the full history? So there are, I think, a few changes like that that'll help in that translation. Otherwise, what happens is.
the translation requires an intermediate storage, where you store everything, and you have to do a kind of a tree traversal of the trace to generate the trajectory. And we want to simplify that, and actually make the hotel GenAI semantic conventions better by adding a few changes.
We will likely support, both adding more stuff in the spans, or use hotel events as a log record to store the ATIF event data.
So I think there's a compatibility between these two standards and the translation between them as well, that we'll have to kind of hash out the details.
Chris Larsen 00:24:10 Yeah, I think it's my turn again. Yeah, that makes sense. I think, A couple of questions. One, on the streaming path, you can definitely drive a lot of useful information from the streaming of the raw spans, right? And then, as you mentioned, you have the intermediate step where you have to collate it to then make judgments about the actual trajectory, or a subgraph of the trajectory, or whatnot.
So, on that aspect, I wonder if there… if everybody already does that intermediate step and develops their own monitoring around that observability, if it makes sense to also emit another Format or event that could conflate or… You know, collide with that intermediate step, or… If you run into problems, if people just switch to observing from ATIF, then do you lose some of that real-time visibility, because you're waiting for trajectories that may take, you know, minutes or hours to complete.
That kind of stuff. So that's just a trade-off.
Summit Tuladhar (Google) 00:25:13 I think they provide orthogonal values. Trace is definitely important for that end-to-end tracing across agents, across systems, across applications. It's not only… agents only are not operating by itself, right? There's a whole system So, I think that end-to-end system and measuring latency errors and all those things are valuable. However, trajectories provide a different value in terms of The actual context window changes what tool calls are being made in a better format.
So, and again, we do need to make a few changes, which actually fixes some of the long-running open issues in hotel GenAI, which will hopefully close them out.
improving the semantic meaning of these things, and if we can do this before all of the stabilization work on GenAI, that would be great.
And, you know, ATF is also very popular on the eval benchmarking side, and the community's excited there to adopt the V2 version. But production instrumentation will still be hotel, but we'll find these kind of translation mechanisms And we are also doing the same inside Google, you know, InstrumentDon with Hotel, but we want to make that translation easier by adding more semantic attributes.
Chris Larsen 00:26:35 But even on that, the, like, what tools are called and whatnot, I think you can get all of that from the spans, and I'd be worried about waiting for a full ATEF trajectory to catch things like agents that are stuck in cycles, that kind of stuff. So it's just one potential drawback.
But I still, yeah, see how it's very useful for you, though.
I'd love to learn how more other companies are doing online observability for these kind of things, too.
Go ahead, Limila.
Liudmila Molkova 00:27:08 Yeah, thanks.
So, in my mind, the trajectories are… Something that harnesses a meat?
It's not, like, you cannot emit it from the regular hotel instrumentation, because it doesn't know when trajectory starts, it doesn't know about, like, checkpointing and rewind… well, some of them know, but, like, they're rewinding to some previous state and working from there.
But mostly… Like, on why not just hotel?
if… We could.
Sweet.
make everybody… so there is an AI community that is not aware of Hotel, but they are aware of ATIF.
And, like.
if I have the magic wand, and everything that I tell would be stable and great, and we already had it all figured out, and the AT wasn't there, I would love us to go to this, to the AI community and tell, okay, this is how you do this.
But it seems they already came up with something, and, like, maybe down the road, I want, this to be just total, but today, we kind of have these two communities, and, like, what are the small steps we can do today, how we can support each other and work together? That's, how I'm… Thinking about it.
Summit Tuladhar (Google) 00:28:38 Yeah, and I think the world of agent harnesses are evolving so quickly, and what it can do, long-running harnesses, that can survive crashes and do rewinds and forking, all those require, You know, changes in… In hotel, semantic conventions.
But, as you said, like, the… harnesses emitting trajectories directly. That's also a pattern, especially for coding agents, you know, they do write these trajectories as JSON files. Cloud Code has its own version, codecs has its own version.
And anti-gravity also has one. So those could be all transformed into ATV2. We have those translation. And those are larger payloads, and those could be transported using log events.
Separately, but, you know, we do want to… correlate that with the trace spans and the trace ID span ID, so I think the right correlation between these two, data sources, that also needs to be established.
Pereira Braga (Google) 00:29:54 Yeah, one, one thing, just to, to, to leave, something to, to think through here.
that, so, so one, one possibility, as we think over time, right, is, is that… We are in this crunch of, like, too much telemetry data.
And… and as we get all those trade… all those spans, and all these logs, and all this trajectory events, and so on, right? Like, as we have these trajectories well formed, maybe from an Agentic perspective, we could even drop faster.
retention of other signals, right? Because then we really have the right data set of observability to understand what's going wrong with the agents and so on, in a more let's say, an analysis, and then you can gather the right insights without meeting all the data set there, right? So it's something that's all for us in the future, as we kind of get aligned that way, we can, from the observability perspective, pivot to this word, right? I think that's another thing that we can push over time.
Just to leave this, thing to think here, yeah.
Trask Stalnaker (Microsoft Corporation) 00:31:10 As far as work…
Liudmila Molkova 00:31:11 Oh, go ahead, sorry.
Trask Stalnaker (Microsoft Corporation) 00:31:13 As far as working, sort of, together, sort of, next steps, like, I… I like the, I like the idea of working on the mapping from… OTEL to ATIF, that seems… am I understanding it? Like, I noticed you… there is a… there's an ATIF to OTEL mapping. I was kind of wondering what… what's the value… what… what's the value there? Like, it feels like the other mapping is the main… One that's interesting.
Pereira Braga (Google) 00:31:49 I agree on that. What I would suggest that the other mapping that's interesting here is for us to see this need of this more richer event.
If we understand what is really, like, the extra data that's coming, that maybe they don't come with a spam, or they come in a different time.
window.
It's a nice thing for us to consider if we need a richer event for that, right? But again, it's just more as an exercise for us to kind of go through here. For now, we need, because again, we don't have this connection, but for long term, it's more about really to kind of understand the data set here, understand where is the gap, and how we can close that gap in observability, yeah.
Trask Stalnaker (Microsoft Corporation) 00:32:27 Yeah, so I like that focus of working on the hotel to ATIF, mapping.
And I like the idea that that would, as you said, that will expose or help us fill known gaps or unknown gaps in the OTEL semantic conventions themselves.
So that… that feels like a… a… Pretty clear, like, wins for both… for the… both communities, and way to… At least initially move forwards.
Pereira Braga (Google) 00:33:07 Makes sense, yeah.
Liudmila Molkova 00:33:08 Task in order to… I feel like the most important things would be to start with something like trajectory ID definition.
In Autel, because this is the primary… the key… the thing by what you group, you query, like.
Equals trajectory, you know.
We would probably need to do some prototyping in harnesses. I have some prototypes with Codex, because it's open source. I can do some prototypes with OpenCode, but it would essentially be the prototype somewhere external, because It would be hard to do this with the instrumentations that we traditionally have… But essentially, we will do the normal round of Research and prototyping.
It's a blending, not total.
Yeah, Felix, go ahead.
Felix Becker (Anthropic) 00:34:07 So, it makes total sense to me that there's, you know, to have, like, kind of a separate format than OTLP and, JSONL makes sense to me, too. But, the one thing I'm wondering about, if there could be interoperability or kind of shared schemas is that both GenAI, the hotel and, and this trajectory format, are, like, JSON-based in some places, right? Like, the… the, prompt content and responses and, how, like, different content blocks are modeled, and GenAI have JSON schemas, that are used for certain attribute values, and I wonder if there is, an opportunity to define or, like, reuse a shared JSON schema that could be… even if, like, kind of the outer envelope is different, that can be, like, reused in parts, and that would also probably make the, like, conversion between the two easier, or if you have, kind of, UI that can render both of them, it could, like, reuse.
Sub-components of that.
Pereira Braga (Google) 00:35:26 I think it's definitely, yeah.
We should do that, yeah.
the… I think the part that, I would, as I said, we open source not only the format, right, but there's more that we open source in as follow-up from this.
And I think those will open the door for us to kind of figure out how, from an observability perspective, how we can reuse more, and even from a data presentation and data analytics part, yeah, yeah.
Felix Becker (Anthropic) 00:35:56 So currently, is it… is it a different schema, or what does the format look like?
Pereira Braga (Google) 00:36:03 It's.
Liudmila Molkova 00:36:04 Slightly different.
Pereira Braga (Google) 00:36:06 Yeah, slightly different.
So, so, as I mentioned before, the way we did that is that we, we, we got, we had that meeting, I think, Felix, I think you invited to this meeting, I forgot when, back when.
Felix Becker (Anthropic) 00:36:18 I think I might have been on PPR, like, there was some reason I couldn't.
Pereira Braga (Google) 00:36:21 Oh, yeah.
Felix Becker (Anthropic) 00:36:21 But I know that's somebody else from Anthropic who's,
Pereira Braga (Google) 00:36:24 Yeah, there's two people from… well, one person joined, yeah, yeah. But mostly, the part that we, we're trying, like, all these problems that we have in Google that we're solving with this trajectory, that we already have this kind of, like.
type of event happening here, right, that we kind of get from the harnesses. We got some feedback, a lot of feedback from OpenAI as well, that it incorporated through.
And we got this feedback as well from… from… from that. So, so the format became… it's different, and again, it was more based on the needs of the harnesses than necessarily the… Our hotel is now, and so on.
But then now we're trying to figure out how we kind of close that gap, because we still see that this is a storage, and one is the storage that's really pivot to the analysis, analytics part, and the other one is, like, really, like, the wire format, right? And how we can make sure to tell we use the wire format for that. So again, we're trying not to bring those stories together as we have a clear alignment to that This beneficial format for the harnessing, for the analytical works well, and scales well, and we're closing the gap now together here, yeah. Again, and just to be very clear, we already have prototypes using the spams and the logs and make it work that way, we're just trying to figure out how we can optimize further here, right? Yeah.
Felix Becker (Anthropic) 00:37:41 That makes sense.
Liudmila Molkova 00:37:44 On the related note, so, in the perfect world, we have very similar data structure, right? We have, same schemas, if we… if trajectories are emitted as events.
my stance is that this event should go over OTLP. They would benefit from all the OTLP goodness, the resources that describe environment, users, and whatnot. It's consistent with the spans that hardnesses also meet, right? And this is our… just part of the hardness observability, it's just the focus. This is, like, the ideal picture I can draw.
And we can define mappings. I'm the question to, Pereira, Samit, and Sujay. Do you think ATV2 are open to a line A little bit now, so if there are small steps now, we can take Would… is there interest in taking them to make it closer to a hotel, given, like, whatever the time constraints and whatnot?
Pereira Braga (Google) 00:38:51 Yeah, I think definitely we can discuss those. We just need to kind of align those and discuss, right? Like, that's all fair and that's all good, right? Like, We can revisit those. And I think as if we start the ones, I think Zoomit started, like, some mapping, we can share a little bit the screenshot of the… of the slide deck and the doc.
As well, so the ones that we already see the alignment, we can discuss, start with those, and then we can move forward. Or even, like, if you go through the RFC and the check-in code there, that'll help, yeah.
Trask Stalnaker (Microsoft Corporation) 00:39:20 And conversely, if you… and or convince where there's gap, there's mismatches, you know, and you think the ATEF format would be better in OpenTelemetry, come and, you know, try to convince us of aligning in that direction.
Because I think, like, it's… I'm not too worried about there being two different formats initially. I mean, at this stage, we're all, like.
Trying to get something in the ground stable, and that's better than nothing, and doing the mappings is, a great way to still keep them aligned, and then, you know, a future major version for each, we could potentially bring much more alignment. But if there are some things that would make sense in the short term, let's definitely discuss those.
Summit Tuladhar (Google) 00:40:19 Yeah, definitely. I think, adding the trace ID, span ID, as a metadata within the… the trajectory and step data model, I think that's definitely… we can do. Right now, it's not included, but it can be added as an extension.
That'll help you kind of go back and forth, because trajectories itself will not tell you the full story, especially in a distributed system. So I think we'll have to kind of go back to traces and logs as well.
On the JSON question, yes, I think If we can find a way, Although the data comes in as JSON, you know, as a key value attribute, today.
But, like, prompt response data in blob storage as well. Like, there are a couple of different ways today, and what is the most optimized way, to transport this data? Because the data volume is only going to grow.
So we'll need to kind of also think about the best efficient model to transport this, you know, if JSON is the right way.
Trask Stalnaker (Microsoft Corporation) 00:41:21 And the less we have to transform that data, the cheaper.
Summit Tuladhar (Google) 00:41:26 Exactly, yeah. And again, this… the prompt response is being rather large, so, you know, even multimodal as well, so how do we make sure that we can support all of that?
Liudmila Molkova 00:41:46 Cool. So, any… anything else on this topic?
Pereira Braga (Google) 00:41:55 And just to add here, like, we're happy, now that we have the separate, Rapple, we're happy to get, as well, under… Harbor Framework, we have ATIF now, if you want to create issues there for suggestions and so on, we're already… of course, we started having the first batch of check, branch, hopefully pushed soon.
But, you can already create the, any issues there, as you see need now that the, the format is getting more structured and, and, and somewhat there.
I'll put also the link in the chat here. We're still, as I said, it's really… we're checking stuff there, so it's still kind of, like, moving, fast. But, yeah, this is the… the REPL there.
the new report that we're checking out the code and everything. If you see the branch, you can see all the code and all the documentation where you're getting there. Still a lot of things to get checked in, but we want to interact with Autel as close as possible, because for us, really, OTEL is the core of the center of our wire format, so, yeah.
Trask Stalnaker (Microsoft Corporation) 00:43:05 And the 35,000 lines of code PR.
Pereira Braga (Google) 00:43:09 Yes, yes, yes. It was in the other PR in the RFC, but yes, yes.
Jamie Danielson 00:43:16 Yes, a question that I have, and I apologize if this was already talked about earlier, is, generally the same issues that we have right now for how agent conversations and things take place is sort of the same issues that we've had already with, like.
client interactions, browsers, even things like general batch processing things. Is there… I guess one thing that I would want to be mindful of, if possible, is I haven't really kept up recently on where we're at with some of those things and entities and all of that, but I think that whatever we're able to do to sort of solve this should be, sort of reusable in other similar situations. So, like, if we find a way of… converting things or, like, using session ID and stuff like that, I think we would be able to have a similar solution For other, other places as well.
Pereira Braga (Google) 00:44:14 Makes sense, yeah.
For the moment, I think we didn't spend that, but, like, from the session perspective and from a client monitoring perspective, makes a lot of sense, Jamie, yeah.
Liudmila Molkova 00:44:32 Okay.
Wonderful.
Just keep it an awkward pause in case anybody wants to.
Continue.
Great.
So… then let's move on to the next topic. Thanks for coming! Thanks for talking us through it. Well… Continue making progress on this.
Pereira Braga (Google) 00:45:00 Excellent.
Liudmila Molkova 00:45:00 Okay, the next one on our list is Pranav, Do you want to talk us through, Pranav? Are you here?
Pranav Sharma 00:45:11 Yeah, yeah, I'm here. Just, wanted to ask, if there are any… if there were any prior discussions about, like, how to deal with cached responses?
Particularly the spans, like, do we emit the spans if the response is coming from a cached, if the response is coming from a… is basically a cached response or not? So, this came up when I was doing an instrumentation for BAI framework in TypeScript. Apparently, it, when the responses were coming from cached, the token counts were kind of getting double-counted, so I had to account for it and, like, reduce the token counts accordingly, but I was wondering if they… but I couldn't find any explicit, semantic conventions around these, cached things.
Like, do we emit cache spans or not, or how do we do it?
I think I spoke to Dylan, about this a little bit, and he may have a little bit more prior context on it, but I just wanted to bring it to the attention of the community and see what the guidance is.
Aaron Abbott (Google LLC) 00:46:23 Pranavan… when you say cache, do you mean cached in the client, or cached in the server? We do have, like, this fetch response convention where we kind of ran into the same issue. It's not, like, strictly a cache, but… Kind of acts like one.
Pranav Sharma 00:46:39 I think in this case, the provider was not being called, so I think it was client.
Aaron Abbott (Google LLC) 00:46:46 Yeah.
I think there was also, like, an issue for general semantic conventions for, like, in-process caches. We're still in… Dug up, Yeah, were you gonna say something, Ludmila? Sorry.
Liudmila Molkova 00:47:03 No, I was going to ask pretty much the same question that, we're talking about the cache. So, if provider was not called, if the operation just returned something from the memory, it doesn't sound like we should meet a span, the inference span for it at all.
But, like, what do we emit?
Pranav Sharma 00:47:21 Yeah, the… again, this is like a… yeah, I was thinking through the same scenario, and I was like, okay, let's say there's an example application where, you know, a lot of your calls are these local cached responses, where you're not calling the provider. So when you take a look at the telemetry from this interaction with such an application, you'll basically see no spans.
Is that… is that something that is what the user would expect, or would you… would it be better to show those spans, but those spans would be ending very quickly because, you know, there wasn't any provider call?
Liudmila Molkova 00:48:02 And then, essentially, we need something that would tell that they came from cash, and let's say the token counts are not applicable, or there are maybe some other things that are not applicable.
trajectories would work here better, because you're saying, okay, there's output was produced. You're not saying how it was produced.
But, like, yeah, we'll probably need some convention that would, Either introduce an event of some sorts, or, it would be… Potentially a span, but with some indication. But, like, since it's just point-in-time thing, it would probably be an event.
Pranav Sharma 00:48:48 Okay.
So, is this, the issue tagged here, number 1747? That's where we should continue, discussion around this?
Liudmila Molkova 00:49:02 I don't think so. This is for talking to caches.
Pranav Sharma 00:49:06 Okay, well…
Liudmila Molkova 00:49:07 The cache… the cache clients, this is still probably a remote call.
Aaron Abbott (Google LLC) 00:49:13 They had… they listed in-memory HashMap here also. I think… I think the goal was, like, to… maybe there's a more specific issue, but yeah.
Pranav Sharma 00:49:27 Yeah, it's similar.
Trask Stalnaker (Microsoft Corporation) 00:49:31 So, it doesn't… it doesn't feel to me like an inference operation. I mean, like, our inference operation, as defined, at least, is a client operation. It's something that makes, you know, we're expecting it to make a call to… a provider… If that is… short-circuited… Locally, for some reason, I mean, at least… as these semantic conventions are written today, I don't think I would capture anything.
If we think that's a common, you know, it's something that we should capture.
Then, you know, we could introduce something for that.
Pranav Sharma 00:50:18 I think… Oh, sorry, I was just saying, yeah, I think Ludmila did mention a few options, and one of them was, like, we could emit a span, but, you know, there should be some attribute on there that shows that this was cached.
What do you think about that?
Trask Stalnaker (Microsoft Corporation) 00:50:42 I guess I'm not… like, if we model it as an inference span.
Currently, I mean, the inference span is a client span, and it is modeled as a call To, a provider.
That's sort of, like, the underlying thing. There's… there can be wrappers around that.
But that's not sort of what that… span… mean semantically today.
I feel like expanding that would be… Potentially more confusing.
Than introducing something else. First, like, what… what do you… you feel like it's an important piece Like, generally from a, say, broader OpenTelemetry perspective, we're thinking of monitoring performance, Things were, at least initially, generally focused on those wire interactions, the client-server, producer-consumer, So, we probably wouldn't capture it. Now, GenAI, there's certainly differences here in what we want to capture.
We do capture internal stuff as well.
So I'm not sure.
GLDR.
Pranav Sharma 00:52:21 I see. I guess, I guess I was looking at this from a user perspective, and again, I could be wrong, I haven't interacted with too many GenAI applications, but here's what I was thinking. So, a user is interacting with a GenAI application, and the first time, it goes to the provider, and it emits a normal span, right? But throughout your interaction with the application, certain responses You, you are inferencing… From the user's perspective, they are still inferencing. The fact that it was short-circuited and returned from a cache, is kind of unknown to the user, is what I was thinking. And so, if I, as a user, was later looking at Trace Waterfall for this interaction.
It would be weird for me not to see, most of my responses… most of the spans for my messages, if most of those messages were cached. Now, I don't know how much of a practical example this is, but… but that's… that's basically… what I was thinking. So, if I see short spans there, with, like, some milliseconds, just because it was short-circuited, and a trace attribute that says that this was cached, that would make a lot of sense to me.
Trask Stalnaker (Microsoft Corporation) 00:53:41 So, just taking it out of the GenAI world, like, other worlds are very used to that, like database cat, like.
Pranav Sharma 00:53:48 when you have?
Trask Stalnaker (Microsoft Corporation) 00:53:48 record caches, often in applications, and we don't capture spans for those. We only capture spans for the database operations themselves.
Pranav Sharma 00:54:00 That's a fair point.
Trask Stalnaker (Microsoft Corporation) 00:54:02 Is… yeah, go ahead.
Aaron Abbott (Google LLC) 00:54:04 I was gonna say, as kind of a counterexample, like, it's pretty similar to browser caches, and they… they show you the… the duration it still took to serve from, like, disk cache or whatever, and they break it down, they also show, like, the protocol that was used for the cache response, because there's some saved data, potentially, in the response code and stuff like that. So I think there's some kind of prior art both ways.
Pranav Sharma 00:54:30 It says…
Felix Becker (Anthropic) 00:54:31 This would require, kind of, storing spans for later to re-emit them, that's… Not always easily possible, because the system may not even.
Aaron Abbott (Google LLC) 00:54:42 Yeah, no.
Felix Becker (Anthropic) 00:54:43 I may not be allowed to store it for compliance reasons.
Aaron Abbott (Google LLC) 00:54:48 No, I think more like… more like in line with what Pranav was suggesting about saying that it was served from a cache as a spin attribute or something like that, and then having… emitting a new spin.
Pranav Sharma 00:54:59 Yep.
Trask Stalnaker (Microsoft Corporation) 00:55:00 Maybe that's more aligned with that issue, then, the 1747, or just general, like.
how to… and that… that does come up even in… outside of GenAI, is, like, you do have caches, and… Some people are interested in measuring the cache performance and how often you hit the cache, and those, either spans, which can be very verbose, or at least metrics from those caches.
But they are different operations. For example, a database, a local database, your record cache in memory is very different from your operations to your database.
Liudmila Molkova 00:55:48 And Don?
Don Branson 00:55:51 Interesting topic. A lot of times, it's, like, reminds me of old school AIOps, in essence, telemetry analytics. So, some of the things you measure in… Need to see in real time, but then after the fact, it's, like, whether or not, like, which path did it actually take?
So, in this case, it sounds like there's a routing decision before. Can we… is it easy to kind of, at that routing decision, to capture that? So, at least after the fact, you can more easily, sort of, determine the metrics?
In terms of percentage of the time that it took the cash path versus non-cache path.
Pranav Sharma 00:56:42 Is that me?
Don Branson 00:56:42 Makes sense? Is that the right question? So, like, I understand it's a bigger sort of picture thing, but to me, some of this stuff isn't solved.
Easily, it's like, almost like you need to have a medallion architecture kind of approach that you're gonna solve it eventually, in terms of true, sort of.
metrics, but what I'm wondering here is, you know, if we can instrument the routing decision, at least if we capture telemetry related to that.
Then, after the fact, that we can sort of aggregate the data.
So, is there a writing decision that's similar that you guys have instrumented?
Okay, I found this on the web, for is there a writing decision that's similar that you guys have instrumented? Check it out.
Jamie Danielson 00:57:33 I was gonna… But Ludmila, you have your hand up.
Liudmila Molkova 00:57:37 No, Responte, I wanted to ask some of that.
Jamie Danielson 00:57:39 Okay, I was mainly thinking, I agree, I think, with the question and wondering if it's possible to address it at that layer, because, like, that's how I would do it if I was manually instrumenting my app, is, you know, if it's a cache, it does this, if not, it does that, so that would still be captured at least as a span attribute or event.
So I'd be curious about the same question if… There's a place that we would… Instruct maybe that's non-normative guidance, but, the thing that we might recommend.
Liudmila Molkova 00:58:12 Yeah, I'm thinking what it could be, because if it's a generic cache, like, I don't know, you do, for example, imagine in databases, like we do in AI, we would capture the actual, the returned rows.
Dan… If we… in GenAI, it's important what was… Produced, right?
And the scenario I have in mind, the evaluations, you want to evaluate what you gave user, but if you don't have it recorded at all, then it kind of sucks. Probably you do through some other means, probably you don't just return something from cache to your end user, but it's just a… theoretical, it's possible. So then, it's kind of important to have an option to capture the content.
But then, the cache operations would need to say that, okay, they are somewhat GenAI-specific, and this is the data they returned that's GenAI-specific, the output messages, for example.
Trask Stalnaker (Microsoft Corporation) 00:59:18 That's a good point, though, towards… I mean… Towards overloading the inference band is that it makes the analysis side easier.
Liudmila Molkova 00:59:31 We have an event, right? We have an event for the inference operation details. We can… we don't have to report things that are not spans as spans, and the trace viewers can show events as well, and they usually do.
Jamie Danielson 00:59:52 And the event would be the cash hit.
And the respon- the… Cached response, or whatever.
I guess, what's different from… This might just be a naive question, but what's the difference between wanting to know what was returned from a cache with AI operations versus what's returned from a cache from my database.
Trask Stalnaker (Microsoft Corporation) 01:00:17 We have a lot of use cases in… in GenAI, like, the trajectory stuff, like the…
Jamie Danielson 01:00:24 Just to be able to follow the whole thing, yeah, yeah.
Trask Stalnaker (Microsoft Corporation) 01:00:26 Yeah, all the eval stuff.
Jamie Danielson 01:00:29 Yeah.
Liudmila Molkova 01:00:34 I think it needs some more thoughts, Pranav, I would recommend to maybe… If you want to solve it, to, have some, maybe, proposal on how I would explore options with events, but also, if you want an answer on what to do in instrumentations, according to current semantic conventions, you just don't instrument those.
Pranav Sharma 01:01:03 Okay, I'll take a look. But to be clear, that would mean that if I'm instrumenting, like, a GenAI framework, that would mean to figure out, while instrumenting, whether the response returned from the framework was actually cached one or not, and if it was cached, then do not instrument it.
That's… that's what you're suggesting, right?
Liudmila Molkova 01:01:26 Yeah, or instrument at the layer that… Just… just under the cache.
Pranav Sharma 01:01:34 Yeah, that, yeah, that might get creepy. Yeah, that's… that… Yeah.
okay, I'll…
Trask Stalnaker (Microsoft Corporation) 01:01:45 I don't… if you don't know if it's cash… Then you already have the… Token double counting problem.
Pranav Sharma 01:01:57 Yeah.
Yeah.
See, that's… that's how this problem surfaced. Like, someone pointed in my PR and mentioned that, you know, this is double counting, and that's what led me to discover this, yeah.
Liudmila Molkova 01:02:13 Wow, he… Oh, go ahead.
Dylan Russell 01:02:16 I was just gonna say, we have this problem in Langchain, where we're instrumenting the callback.
And we can't tell if, like.
Something was served from a cache.
But… Ugh.
Liudmila Molkova 01:02:32 We don't know, we cannot solve it, but we are out of time. I want to be respectful of the time. Let's keep talking about this.
Pranav Sharma 01:02:41 Thanks, everyone. Thank you for all the inputs. Thank you.
Aaron Abbott (Google LLC) 01:02:45 Bill.
