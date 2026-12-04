SIG: Sampling SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Otmar Ertl (Dynatrace)** 03:18 Hello.
**Joshua MacDonald (Microsoft)** 03:24 Hello.
**Peter Findeisen** 03:25 Hello?
**Joshua MacDonald (Microsoft)** 03:26 Briefly joined the wrong room again. Here we are.
Well, I put some agenda. It's not much. Maybe someone else has. Hi, Chris. Hi, Otmar. Hi, Peter.
And I have the Sampling SIG notes ready to go. Here they are.
All right. Well, hello. You know, we don't always have a great agenda, but this topic that we were discussing last week.
came up… And the specs said yesterday.
So I just copied the block of text from the notes. The question came up exactly like what we were talking about, previous week, span priority verbosity question, and then David Ashpole was here talking with us about it, so he said, well, Sampling SIG is a good place to talk about that, and then a few people said, no, that's not a good place to talk about that.
So it's, an open discussion.
The presentation was actually pretty good, obviously a little bit assisted, There was some… oh yeah, 100 million issues talking about this particular topic, or close.
Long list… long list of issues.
I can tell you are an AI writer now, for sure.
But pointing out that metrics have levels.
And choices… have some controls.
Well, okay, here's a nice diagram.
The requester was saying, in this example, you have some kind of noisy spans about the… from the middleware layers, and you have some user spans that are blue.
And you might want to run without those middleware spans, but you might want to run with them if you're debugging something, I guess, is what was being presented.
Seemed like a pretty nice… Presentation.
And, so… It is true that this is a good place to discuss the issue, And I guess I'll go back to the notes to remember what was said.
Jack actually tried to… steer this conversation towards a related conversation, but I don't think very related. This is about instrumentation stability.
Which is, more of a question about how we add a new signal, like a new span, when it's experimental for a while and finally becoming stable. This is more of a question, I think, for instruments, but… Metric instruments, but, this, this is… truly not exactly related to what we're talking about. It's just sort of connected by that virtue of the Feature that instrumentation disappears and reappears, depending on the configuration.
So, I… I don't know. I don't think it's exactly related, and there was some disagreement about that.
But we asked for an OTEP, which means that the author of this PR may come back with more detail.
and, yeah, we invited them here, but that's not necessarily gonna happen.
gosh, if I was to… if I was asked to comment on the spot on this topic, which I wasn't, but maybe I will be, we already have tools and techniques for putting different probabilities on spans, independently, so that's, like, I feel like a building block, and in my opinion, if we're looking at this type of diagram.
That… instead of thinking of this as an on-off… an on-off decision about whether the blue and the orange spans are going to record, what if I just said that I want blue spans at 100%, and I want orange spans at 70%, or something like that? That would be a sampling problem, and then we know how to do that at some level, but… As we've discussed in the past for years, we lose information and we end up With, information about parentage kind of broken.
And… Let's hope that that's what the spec… this OTEP is going to be about. I think if you tie everything together with, independent sampling.
some sort of configuration control, which is probably the hardest part, and a little bit of work. We've talked about how we need to think about When you are a grandchild and you have skipped a span, how do you… Do you encode anything?
I think that that leads to ambiguous traces that have weird shapes, if you don't know when you're skipping a level in the trace.
And I think, Otmar, your one proposal you made on this topic long ago was that if we just counted the number of steps we skip between blue and Blue.
Then you might at least… Have some information to reconstruct.
The fact that two traces, one with the orange traces, one with the orange spans, and one without the orange spans, are the same structures, but different levels of detail.
That's about as much as I have to say.
And, so I brought that to the group here. I don't know if there's a conversation, if anyone has thoughts.
And hello, Juan. I think we've seen you in this group before. Welcome back.
**Juan Vega (New Relic, Inc.)** 09:22 Hello. Thank you.
**Otmar Ertl (Dynatrace)** 09:25 Yes, sir. Sorry.
**Joshua MacDonald (Microsoft)** 09:28 Go ahead.
**Otmar Ertl (Dynatrace)** 09:29 Yeah, there are two things. The first is, you know, to make It's possible to connect, a spam to the… grandparent or grand-grandparent. If the parent is not there, right, this is, what Peter proposed.
And the other thing which is even more information is then also to… Maybe record the numbers, levels we train between.
So, I mean, this is even more detailed information. But I think the first is, a must, in my opinion.
The other one we can discuss is…
**Joshua MacDonald (Microsoft)** 10:14 And, to make that crystal clear, so I think… I think there… we're alluding to a spec problem, where the intermediate span, I've called them the orange spans, Depending on tracer configuration, we'll create Trace… can span IDs.
And no spam.
I feel like this is the corner of the hotel spec that I know, but I don't remember, so… I think the problem is that we are inclined to When there's a no-up tracer.
to create contexts, but not spans. And then you have these contexts, and you lose the parentage because you create several… you create the span IDs for these two spans, you just don't create those spans.
And then when you get to the blue grandchild, you… Think your parent is a missing orange band, instead of thinking that your parent is the grandparent.
And so, it seems that this would call for… Maybe a new operating mode of the tracer?
that… instead of creating new span IDs.
dozen to create new span IDs, but… Modifies context to know that We're skipping spans.
I've always kind of wished for… Well, one of my big ideas in tracing instrumentation is that it's really just two logs per span, right? And, like, if we think of these spans as heavyweight logs.
What… what I… what I kind of would prefer is if, instead of creating spans, we… Make annotations, somehow.
saying that this server, Bluespan, Skipped over a middleware for cores, and then a middleware for auth.
making them maybe playing log events. Not so heavy, just sort of lightweight. Here we are.
Entering and… entering the child of a span, but we're not creating a span.
In other words, I'm trying to make these look like normal events, rather than spans. And… And then, if you were to just say.
Oh, okay, that's an incomplete idea, and I've just said it out loud.
**Otmar Ertl (Dynatrace)** 12:57 What would be nice is if… if… You know, an orange span, you know, we have the Sampling decision.
But we're not collecting it, right? And so it would… B… good if… if it propagates the context, which, yikes.
Tells the child that its parent is not It's actually the grandparents.
So… it doesn't make sense to propagate a SPAN ID if it's not collected, right?
So it would be better to… take the… Yeah, the grandparent instead.
I don't know if this is possible and how compatible this is with the current spec, but it would be good if, you know, if the sampling decision is not to sample.
then not to propagate its own span ID, But the parents.
Well, what comes in, actually? Yeah, what is on the context?
**Joshua MacDonald (Microsoft)** 14:07 Yeah, this makes me think about how one thing I've… wanted, tracing instrumentation. This is connected with my past comment, but… Is that when you're in a traced context, in a context without without a sampled span.
And currently, today, we have only an awareness of the trace ID and the span ID. I really wish I had information about the name of the span that I'm in, even without a span. Like, the context name, essentially. Like, I'm thinking that when you're in this Orange… when you're in the first orange child, the core span, you are… and you're not… and you're not going to record a span.
you are… effectively in a span that is named CORS, But… doesn't have its own span ID, and so… Is like a… a lightweight wrapper around the grandparent at this point, saying, I'm the same span as my grandparent, I'm just doing some Coors work right now.
And then when it gets down to the second orange, it's like… if traced, it would have created a new span and a new context, but it's not, so it's going to, like, enter the name off into its current context, but keep the span ID of orders, because that's the true recording span.
That's a half-baked idea, but I've always wanted to be able to know my contact's name.
Like, what's the parent span, even when I'm not sampled?
what would the parent span be named if I were sampl… if I… if it was sampled, is exactly what I'm asking. And I feel like that would help, and it feels… Go ahead.
**Otmar Ertl (Dynatrace)** 15:59 be some lightweight sampling, you know? You Sampling at least a name, right?
**Joshua MacDonald (Microsoft)** 16:04 Yeah, so it's almost…
**Otmar Ertl (Dynatrace)** 16:07 I'm not sampling is collecting anything, yeah? So, if you're not sampling a span, you're actually collecting no information.
To supply chain.
So you have then… that's my understanding. If you start sampling name, and then maybe something else, you know, then it's maybe a lightweight sampled span, whatever it means, which needs its own probability, maybe? I don't know, it's, Well, but you said, let me explain the…
**Joshua MacDonald (Microsoft)** 16:38 My reaction is something like, instead of having a new span created for Coors middleware, We could, instead, log and I'm gonna say span event, which is also, like, under… under scrutiny, but if you just had an event saying, I started course, I finished course, and it would go in the parent span, it's lighter weight, and that… and you didn't need a span ID, and so it's sort of like you degraded this whole… this child… verbose span into a pair of log events, maybe.
And that's not really.
**Otmar Ertl (Dynatrace)** 17:11 Would you propagate this information?
**Joshua MacDonald (Microsoft)** 17:12 So I take your point. If you're not sampling, it means no information. That's what we're supposed to be doing.
**Otmar Ertl (Dynatrace)** 17:18 But how would you propagate this information to the… To the next span.
**Joshua MacDonald (Microsoft)** 17:24 So you were logging, it's not in context.
**Otmar Ertl (Dynatrace)** 17:27 this,
**Joshua MacDonald (Microsoft)** 17:27 I won't.
**Otmar Ertl (Dynatrace)** 17:28 Meh.
**Peter Findeisen** 17:30 There is also an issue of attributes, right? So, our instrumentation, Whether it's manual or automatic, doesn't matter.
is prepared to add some attributes to a span. If a span is not sampled, these operations are simply empty, they don't do anything.
If we skip those orange, spans entirely, we might end up adding wrong attributes to the wrong spans.
If we really have The blue span as the current span.
I think it'll become very messy.
**Juan Vega (New Relic, Inc.)** 18:10 it's, sorry, it's similar to when you have a span only on recording, no? Like, you have to locate a fake span to be able to record On that span.
Because if not, you're going to record its parents, so here you have the same issue.
**Joshua MacDonald (Microsoft)** 18:26 Yes, I agree.
So, in that sense, what… what was stated earlier is that if we could instead just view these truly, technically, as non-recording spans. They still exist, they are in memory, they have a span ID, You can set their attributes, they just don't record.
then… At least we're getting the right data out for the grandchild and the grandparent.
And… then I think all that, then… then… What?
then you just need a grandparent that was sampled operation. Instead of capturing the current span as your parent when you create a new context, you're asking.
Who's my most likely to record, or expected to record, parent?
I say record, and don't mean it. I mean export.
I mean, sampled.
Record usually means not sampled, okay, so… So the question is, I'm creating a new context, I want to… And my parent is a verbose span, it's not going to exit the process, and I need to know my grandparents' first sampled… first sampled ancestor.
is my effective… Connected parent span.
And so it seems to call for propagating the sampled parent.
**Peter Findeisen** 20:10 Yes. So… Today, we have… The notion of a parent for a span, and we would have to add the notion of the past sampled ancestors.
It's ancestor, and… You would use one or the other, depending on what you are trying to do.
That's definitely an extension of the specs.
**Joshua MacDonald (Microsoft)** 20:45 Yeah.
**Juan Vega (New Relic, Inc.)** 20:49 But who is carrying, like, the… The last sample ancestor will be carrying the removed information.
or the… lost spans are not… like, the ID you generate for the lost span is missing, no?
And then, at some point down the tree, you still point to the last sample ancestor, something like that.
**Peter Findeisen** 21:16 Y-yes, if I understand you, yes. So… Keeping the last sampled ancestor in… in, In the context of a span, we'll allow the collector to rebuild the trace without these orange spans.
But that tree would be still in a good shape, and nothing would be missing.
**Juan Vega (New Relic, Inc.)** 21:43 And you should be able to tell how many spans you omit, you know?
**Peter Findeisen** 21:48 Well, we can add this. This is… this is independent.
**Juan Vega (New Relic, Inc.)** 21:52 Okay.
**Joshua MacDonald (Microsoft)** 21:55 But that's been mentioned in the past, exactly.
**Peter Findeisen** 21:57 Yes, yes.
**Joshua MacDonald (Microsoft)** 22:02 So, yeah, well, it doesn't sound like a tremendously large change, now that we've talked about it.
If it's… but… but can it be implemented?
So…
**Peter Findeisen** 22:16 Right, right. So, I think we could, we could propose something for… along these lines, and, and build a prototype. We could, of course, use, The trace, state for… for passing this, span ID for the last sampled ancestor.
**Joshua MacDonald (Microsoft)** 22:44 Right.
Does it need to propagate across the wire?
**Peter Findeisen** 22:53 Yes.
**Joshua MacDonald (Microsoft)** 23:05 Yes.
I'm trying to picture what it looks like when that happens, and I came up with a blank.
**Otmar Ertl (Dynatrace)** 23:20 If it's possible, I mean… Currently, it's a current ID is propagated, but it has no value if the current is not sampled itself, right? So the… if you're propagating the current ID, even though the… the parent spend is not sampled, so the parent ID Does not show up anywhere, right?
And… So…
**Joshua MacDonald (Microsoft)** 23:49 I, I agree.
**Otmar Ertl (Dynatrace)** 23:50 I'm wondering if it's… If it makes sense at all to propagate a parent ID to the child if it's my sample.
So instead, it would be better to replace it by the ancestor which was sampled.
So that's my point, but I don't know…
**Joshua MacDonald (Microsoft)** 24:09 Yeah, I understand.
**Otmar Ertl (Dynatrace)** 24:11 possible, according to the spec. Maybe it's not compatible at all, I don't know.
But the… Or do you see any… value in propagating the parent ID. If it's not sampled, I do not think… That this is meaningful at all.
**Joshua MacDonald (Microsoft)** 24:32 say, last sample, I think I want to say… Nearest sampled ancestor.
Yeah, that made sense.
Well, I would… I would say that that is good… good conversation. I… I'm gonna, Ping the person who wrote the document, and point to these notes, and the recording, even.
That might be useful to them as an OTEP material.
I think we did our work. Very good.
I love knowing that there's someone else out there interested in this, and hopefully they want to do some work on it, so I would leave it there.
What do y'all think?
That would leave us with room for more topics.
I couldn't think of anything else today before the meeting for topics.
And it doesn't have to be.
Chris.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 25:55 I'm close to having Jaeger Sampling, like.
server-controlled gig or Sampling rate's working. I'm hoping to have a show and tell next time, but… it's not quite there.
So, that's just… update on that work. It's coming along.
**Joshua MacDonald (Microsoft)** 26:14 teasing us that we'll be here next… next time.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 26:18 Hopefully, hopefully, yeah.
**Joshua MacDonald (Microsoft)** 26:19 Right before the holidays for me, but I think I'll be here on the 17th of December.
I'll just pick… make a note.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 26:47 Fingers crossed next time. It's close.
**Joshua MacDonald (Microsoft)** 26:49 rule.
I'll take it.
Well, alright. I say that was very good, and short meetings are better, especially when we have things to talk about. So, thank you. I'm gonna ping, Juliano, I think was the name.
Who, started this, and I'll, let him see what we talked about.
Thank you all.
**Juan Vega (New Relic, Inc.)** 27:13 One question, like, meta question on the process, like, usually with this kind of proposals.
because I am new, so maybe this is a stupid question, but, with these kind of proposals, do you now go to a spec repo, and then SDKs we'll implement once the spec repo has approved, or once the.
**Joshua MacDonald (Microsoft)** 27:32 Yeah… The way I would put this, this is a pretty tricky change. We don't… we just came across some uncertainty of our own, that, like, we don't even know what it's gonna look like. Either when you go looking closely at the spec, what the spec says, if you have to break the spec, it gets harder.
And so what the ordinary process in OpenTelemetry would be, what we… what we requested was an OTEP, So, like, asking for an OTEP is an open telemetry change proposal. Usually that means, like, a 2- or 3-page document, maybe 4 or 5, hopefully not much longer, seeing what you expect suspect change to look like, so a little bit more detail, proposing, like, the outline.
And then, it has to be basically realistic, so usually we're gonna request one or two or three. Ideally, you get to about three. You can accept the OTEP before you have the prototypes, but if you don't see a prototype coming, like, you shouldn't do it. So, you probably want to have one prototype with the OTEP, and then, like.
Get that merged.
Two or three more prototypes while you work on spec changes.
And then you've got enough prototypes to show. You can get the spec change as experimental.
just saying, we think this works, it's not yet finished, and then you get a few more implementations to show that your experimental stuff works, and then you're good. We recently reached that point with the OTAP 235, which was the consistent probability Sampling. I used to write, I used to write OTEP235 all the time, but now it's, proposed, at least, I gotta think there's a PR I have to merge, but we're taking it out of experimental. We've got 4 implementations now of OTEP235, and we're… we're happy with it, so congratulations to us. So that's… that's the process.
**Juan Vega (New Relic, Inc.)** 29:22 Okay.
**Joshua MacDonald (Microsoft)** 29:23 So…
**Juan Vega (New Relic, Inc.)** 29:23 Nice.
**Joshua MacDonald (Microsoft)** 29:24 we better start thinking about what the trace SDK looks like when we do this. That's the big idea. And if we're gonna have trace state fields, we want to, like, draft those specs and such.
Cool. That reminds me, Chris, there was a… you wrote something about the zero count, and it slipped my attention in the past couple weeks.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 29:47 Yeah, I wrote… I opened up One spec for that, I've also implemented it in a couple places already, and I am using it.
**Joshua MacDonald (Microsoft)** 29:57 Okay.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 29:58 So, it seems to be working well for my use case so far.
**Joshua MacDonald (Microsoft)** 30:06 That one is a little bit lesser as far as, like, change proposals go. I… maybe we could just put… propose a change to the spec, and…
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 30:14 Cool.
**Joshua MacDonald (Microsoft)** 30:15 Call it experimental, and…
**Juan Vega (New Relic, Inc.)** 30:17 Can you share the issue, please?
**Joshua MacDonald (Microsoft)** 30:20 Yeah, let me find… I was gonna fight it.
Find it. Here, here it is.
**Juan Vega (New Relic, Inc.)** 30:25 Oh, nice.
**Joshua MacDonald (Microsoft)** 30:27 And, you know, like… this… this has a long discussion history, and so… and it's not as large of a change as what we've just discussed, so I would kind of say, for example.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 30:47 Yeah, okay, so I should just… I should just go and open a spec change for that, then.
**Joshua MacDonald (Microsoft)** 30:51 And I think.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 30:52 There hasn't been any objection on the PR, or on the issue, so we could just.
**Joshua MacDonald (Microsoft)** 30:57 Anyone who's gonna object is in this room, I think.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 30:59 Honestly.
**Joshua MacDonald (Microsoft)** 31:00 honestly, but…
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 31:01 Yeah.
**Joshua MacDonald (Microsoft)** 31:03 Yeah, I gave you a thumbs up. I support that, and I don't think you're gonna have pushback for an OTEP on this.
Call it experimental, get some more implementations, and then let it sit for a while, and… Go from there.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 31:17 Yeah, on this, there was actually, since we're talking about this, there was one thing in here that isn't, I think I mentioned it was not defined in this originally. Is it okay having kind of, like.
There is undefined… effectively, there's undefined behavior for if both threshold and zero count are present.
Should we def… do we want to define that behavior, or just say.
**Peter Findeisen** 31:43 Well, that's up.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 31:44 To whoever.
**Peter Findeisen** 31:44 Let's cut this, and it's not supposed to be permitted.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 31:48 Yep.
**Peter Findeisen** 31:49 what we are doing with… The computers. Yeah.
**Joshua MacDonald (Microsoft)** 31:53 This is what you wrote.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 31:55 I'm happy.
**Joshua MacDonald (Microsoft)** 31:56 okay with that.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 31:57 Cool. And then we don't have to say, if you did it wrong, do this.
**Joshua MacDonald (Microsoft)** 32:02 Yep.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 32:03 Cool.
**Joshua MacDonald (Microsoft)** 32:03 Right, Yeah, do we have to specify what to do when that happens? In the past, we've just said erase TH whenever it looks wrong, and I would Maybe that's the right thing to do, erase TH?
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 32:21 I think that's… I think that's what I'm doing internally, is if zero count's present, I… because it's more likely for, like, something to add ZC, And then something that doesn't know about ZC yet adds TH back.
Is the failure.
**Joshua MacDonald (Microsoft)** 32:36 remote.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 32:36 that I've, like, that's the only way I've seen this happen so far. I think it's correct.
**Joshua MacDonald (Microsoft)** 32:42 For some note.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 32:44 Erase TH again.
Okay.
I can provide that guideline or something in there.
**Joshua MacDonald (Microsoft)** 32:52 Yeah, that's… that's enough, I think.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 32:55 Sounds good.
**Joshua MacDonald (Microsoft)** 32:56 Very good.
Oh, right. Now it feels like real progress.
Thank you, Chris. Yep.
I always look forward to more topics. I can't think of what's next for me, but I appreciate it, so thank you all. I'll see you next time.
**Chris Marchbanks (Raintank, Inc. – Grafana Labs)** 33:13 Right.
Bye.
**Peter Findeisen** 33:16 Yeah. Who knows?
**Joshua MacDonald (Microsoft)** 33:16 Nope.
