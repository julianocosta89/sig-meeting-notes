SIG: GenAI SIG (APAC)
Date: 2026-12-15
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 01:41 Hey, Ziming.
We'll get a couple minutes, see if… Anyone else joins?
**Liu Ziming (Abalia)** 02:28 Hello?
**Trask Stalnaker (Microsoft Corporation)** 02:38 Fox?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 02:40 Yeah. Yeah, fair.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 02:42 running Trask.
**Trask Stalnaker (Microsoft Corporation)** 02:43 Good to see you.
How are things going?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 02:52 Yeah, I'm good. Thank you for asking.
**Trask Stalnaker (Microsoft Corporation)** 02:58 Looking forward to… What's the holiday situation for you all over the new year?
Is it, I guess it's not your new year, so, is there… Is it just quiet time because everybody in the US and Europe is not working?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 03:19 Okay.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 03:21 We have a short, short holiday, I think, for New Year. One day, we take one day break.
Plus the weekend, so we got 3 days.
**Trask Stalnaker (Microsoft Corporation)** 03:37 Cool. We're gonna shut down all of the OpenTelemetry meetings, For 2 weeks, starting… Next.
Next week, and the week after.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 03:52 Okay, so, 2 weeks.
You have no meaning, right?
**Trask Stalnaker (Microsoft Corporation)** 03:56 Yep.
And then we will meet again on the 4th.
January 4th.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 04:04 Okay.
**Trask Stalnaker (Microsoft Corporation)** 04:16 Let's see, alright, Steve.
clarify… Task Attributes.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 04:34 I found, yeah, in, hotel, semantic convention, GenAI, there is a, semantic convention for H2A protocol.
But, yeah, in some, other multi-agent system, they don't use A2A protocol.
how to, capture the observability data in, this, multi-agent system, I think it's a problem, so I want to discuss with, you and Ludmila.
Whether we should clarify, task attribute for non-H2A.
**Trask Stalnaker (Microsoft Corporation)** 05:26 Yeah, what else, do we… task ID and task…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 05:33 Yeah. Date… Yeah.
You can… Yeah, this is, related to the Commission.
**Trask Stalnaker (Microsoft Corporation)** 05:47 Okay, so no, no task name…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 05:53 Mmm…
**Trask Stalnaker (Microsoft Corporation)** 05:56 Just the ID and a state.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 05:59 you can scroll down… I'm not sure, this… okay, it doesn't matter, yeah. And… but, there are some other, attributes something like, reference data ID, something like that, and the data ID,
**Trask Stalnaker (Microsoft Corporation)** 06:29 So let's look at the other systems that… where you want to capture this.
So… Multica and Crew AI?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 06:45 Yeah.
I'm not sure, do you, do you know about the multi-car?
**Trask Stalnaker (Microsoft Corporation)** 06:52 No…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 06:53 Yeah, the Multicar, yeah, maybe I can, do a very, short, introduction. The Multicar is a, open-source, multi-agent, software.
Yeah, in the system, there is a dashboard, like a GitHub dashboard, and the people can, can write some task in the system, just like we have done in GitHub dashboard.
And we can assign the task to an agent.
Managed by the, system, and the agent can, finish the task and, notify the, process, result, something like that.
**Trask Stalnaker (Microsoft Corporation)** 07:42 And so, what is the… You put the task ID onto a… Ban…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 07:54 Hmm.
**Trask Stalnaker (Microsoft Corporation)** 07:56 onto the agent, like, the invoke agent span? Or, like, is it a one-to-many relationship between… Agent invocation, and it can run multiple tasks, kind of like.
**Liu Ziming (Abalia)** 08:07 Yeah.
All the spans need to be stained.
**Trask Stalnaker (Microsoft Corporation)** 08:13 All the spans need to be what?
Oh, stamped?
with the task ID.
**Liu Ziming (Abalia)** 08:21 Yes, I think all the spans…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 08:26 Yeah, maybe all invoke agents bans.
**Liu Ziming (Abalia)** 08:29 Right? It's something similar to a bag.
It stains all the spans.
**Trask Stalnaker (Microsoft Corporation)** 08:35 Oh, so it's… it's one-to-many from one task to many agent invocations?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 08:41 Yeah.
**Liu Ziming (Abalia)** 08:46 Yes, a single task may involve collaboration among multiple agents. It's not necessarily just one agent. And the spans of multiple agents may all need to be marked with this. This makes it easier to look up.
You can find all the execution records corresponding to this task.
**Trask Stalnaker (Microsoft Corporation)** 09:11 Okay, okay, that makes sense. So it's… it's more like a session ID… Yeah. It's something that…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 09:20 Conversation ID.
**Trask Stalnaker (Microsoft Corporation)** 09:22 Yeah… Is that the right way to think about it?
**Liu Ziming (Abalia)** 09:35 It's a bit like that.
I think it's quite similar.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 09:45 I think the… I think the task ID is, however…
**Liu Ziming (Abalia)** 09:49 A single task may consist of multiple sessions.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 09:56 Yeah, I think in the task IDs are concepts that are above the conversation ID, so… It should be of a more higher level concept.
In multi-agent collaboration scenarios.
**Trask Stalnaker (Microsoft Corporation)** 10:15 And, so is that, with 8 to A… Do you, when you… call, when you make an 8-to-8 call.
Do you pass it the task ID?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 10:36 To, to the sub-agent.
or collaboration.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 10:40 Yes.
**Trask Stalnaker (Microsoft Corporation)** 10:42 And what does… what does the sub-agent do with that task ID? Anything, or it's just, like, for tracking purposes?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 10:51 Hmm… yeah, the scenario is like that, yeah, maybe in the multi-agent system, there is a manager-agent.
that the agent can process some simple, things, such as, clarify the task, and to assign the task to, a sub-agent. The agent is responsible for the task.
And if the sub-agent finishes the task, they can reply the result to the managing agent.
Something like that.
**Trask Stalnaker (Microsoft Corporation)** 11:25 I see, so they could actually look up information about the task somehow?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 11:31 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 11:33 Contextual clutching… So, yeah, I mean, it may have been one of these cases of, you know, it only… was related to A2A, that was the only use case we saw initially, and so… We didn't generalize it.
And just, you know, stuck it on A to A.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 12:03 Hmm, but…
**Trask Stalnaker (Microsoft Corporation)** 12:03 If it is a more general concept, we could definitely consider… Let's see…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 12:17 Yeah, you can, yeah, you can scroll down. I also discarded this question with, with, author of the, PR.
He also taught me, yeah, that, yeah, maybe this is, The TC, the A2A protocol is, scoped to the A2A.
protocol.
A to asymmet dimension.
Yeah, maybe, we can… Clarify the scope again.
**Trask Stalnaker (Microsoft Corporation)** 13:05 Yeah, I mean, the key is if… The key is the… the, really, the reference scenarios.
the, if we have… Multiple… implementations. Like, if you can send… I mean, I would just, you know, send a PR to propose you know, GenAI task ID.
And… show the… You know, do the reference scenarios, And that will help us evaluate if those, you know, it looks like we have maybe 3 reference scenarios now, Crew AI, Multica, and, A2A.
And, you know, we have to look at… Those tasks… is it semantically the same thing?
In all 3 cases.
If so, then, you know, it makes sense to have a single attribute for them.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 14:17 Hmm. Okay.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 14:23 Yeah, I think… I think we already have some… implementation for the GenAI tasks in our scenarios. We, we proposed, a version from Alibaba, semantic convention, I think.
And we tried to implement the multi-car.
instrumentation with the… Jane, I tasked, cement commission I know we want to, like, make try to… make some practice before proposing to the community. I think that may be more reasonable for us to do… to do so. It's kind of, Something that has been work… working out to, to be proved that… that's been… A way… a way to… then we can… can implement it like that.
**Trask Stalnaker (Microsoft Corporation)** 15:22 Yeah, in the PR that you send, you should definitely cite that as, you know, prior art and, you know, prototype.
We'll still want the reference scenarios filled out in the PR.
Because that will help us to see, you know, right here in the same PR, sort of, what the APIs are, ensuring that, you know, these… are… there's kind of practical instrumentation. We can capture this data It helps it make… it helps make it concrete in the, in the PR with the proposal.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 16:13 Okay.
**Trask Stalnaker (Microsoft Corporation)** 16:29 I can bring it up tomorrow also, just… and see if anybody's, has… Off the top of their head.
Thoughts about it?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 16:41 Okay, thank you.
**Trask Stalnaker (Microsoft Corporation)** 16:43 It sounds to me like… Just a case of… showing, you know, if you can show that… and I think a PR is the easiest way, just because you can PR it along with the reference scenarios, and that'll give us one place to really concretely look at If it generalizes well beyond only 8 to 8.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 17:12 Hmm… yeah, okay, yeah, I can, I can do it after the meeting.
**Trask Stalnaker (Microsoft Corporation)** 17:20 Cool.
Yeah, if you don't mind, then, if you do send it, we would drop a link in the meeting notes, because I can highlight that in the call tomorrow.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 17:35 Hmm, okay.
Sinking.
Yeah, yeah, the second, the second one is, PR, yeah, maybe, Liu Damila helped me to, review, it before, and I, hope he can help me to review again. And I, Solve the problem, yeah.
on the PR.
**Trask Stalnaker (Microsoft Corporation)** 18:06 Okay.
Cool, I will… Ask… In the meeting tomorrow about that. Also… GenAI user ID, yeah.
I don't, what… Let's see if… If there was anything… Too substantial here.
Sensitive information, so they're recommending… We don't really know if it's an application user… Right.
Right, okay.
Okay.
Cool, yeah, I mean, it looks like there was nothing too fundamental there, and, hopefully… what Milla will have.
Time to… Take another pass.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 19:35 Okay, thank you.
**Trask Stalnaker (Microsoft Corporation)** 19:42 Alright, anything else?
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 19:45 Yeah, I want to, like, add some explanation to what we are doing right now in the Ziming.
Today, join today's meeting, and we're trying… he's trying, live translation… Soft… software.
**Trask Stalnaker (Microsoft Corporation)** 20:03 I know.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 20:03 Yeah, yeah, yeah, and I hope you, understand, and he… we want to help our… from our colleagues, they… they're not quite very well speaking Chinese, especially in a live.
**Trask Stalnaker (Microsoft Corporation)** 20:18 Yeah.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 20:19 So we try to, like, speak in Chinese, and then they will help translate into English in real time. So we write this software, and we… this is the first time we try in this meeting, so I hope you understand about that.
**Trask Stalnaker (Microsoft Corporation)** 20:36 That's super interesting. Yeah, yeah, it, it totally worked. Yes.
**Liu Ziming (Abalia)** 20:43 There might be some delay with this.
**Trask Stalnaker (Microsoft Corporation)** 20:47 Yeah, but it was not bad. Like, it was… And especially when people know that, you know, that's happening, it was… Very manageable, conversationally.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 21:06 I hope you will not, think that it's the agent behind. It's not that agent, it's a… it's,
**Trask Stalnaker (Microsoft Corporation)** 21:15 Oh, that's funny.
Yeah, yeah, I mean, it certainly helps that, you know, I know, Ziming has been around, for a while, it… But I think that as long as folks… Introduced themselves in the chat.
And… date, say that, you know, they're using live translation software, Hopefully. I'm very supportive of that. I think it's a… it would be a great way to… for… non-English… Our people who, you know, aren't fluent, aren't comfortable speaking, in English, to participate.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 22:09 Yeah, yeah, yeah, I think that's a good way for us to have more collaboration with the community, and in a way, we definitely can encourage more people To join the meeting, and for most of our colleagues, they may not be confident I, like to communicate.
directly in the meeting, so I think it's, our… Another way for them to better collaboration, to have better collaboration with the community.
**Trask Stalnaker (Microsoft Corporation)** 22:44 Cool. We… if only there was a live translation software for the time zone difference.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 22:56 Yeah, yeah, yeah. Now, can maybe…
**Trask Stalnaker (Microsoft Corporation)** 22:59 Time travel… some time travel, back and forth.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 23:05 Yeah, I hope, next, maybe we can solve this problem. So next, frontier model, help us to do that.
**Trask Stalnaker (Microsoft Corporation)** 23:17 Cool. Yeah, I'll definitely share, with Some folks that, that you all are trying that out, because, in case anyone else is interested and wants to… Ping. It would… but, I mean, if it, if that works, Yeah, definitely keep me posted. I'm gonna let the GC know, just so they're aware, and I think that it would be, you know, it could be a cool, like, blog post.
In OpenTelemetry, if, you know, if you all try it out, and it… if it feels successful, both for you and for the community.
It would be a nice way to sort of… Advertise that we're… trying to… Reach out to broader community.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 24:12 Yeah, I think this is the first time, so we want to, like.
Try it out a few more times, and just see if we can improve it more.
I think there's latency, a little bit of latency there, so we can see if there's anything we can improve. And after that, we want to, like, to advertise this approach more.
**Trask Stalnaker (Microsoft Corporation)** 24:39 Nice.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 24:41 Okay.
**Trask Stalnaker (Microsoft Corporation)** 24:41 Yeah, thanks for sharing.
Alright, anything else?
for… Otherwise, I will see you all in January.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 25:03 Yes, seed.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 25:05 Have a nice New Year, nice Christmas, thank you.
**Trask Stalnaker (Microsoft Corporation)** 25:08 Thank you.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 25:09 That's very strange.
**Liu Ziming (Abalia)** 25:09 business in advance.
**Trask Stalnaker (Microsoft Corporation)** 25:13 Yes, and happy, happy… I don't know, do you all… What do you call it?
Since it's not your new year, do you highlight it?
Do you have a term for the non-Chinese New Year?
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 25:30 No, it's just New Year, it's a global New Year. Yeah, we also celebrate the New Year.
Okay. But we don't have vacation for Christmas, so, yeah.
**Trask Stalnaker (Microsoft Corporation)** 25:39 Yeah.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 25:39 We have that for the new year.
**Trask Stalnaker (Microsoft Corporation)** 25:42 But do you call it the Global New Year?
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 25:44 Yeah.
Yeah, as soon as… yes, it's in the new year.
Just the new year, and the New Year. Oh, just the… Chinese New Year is the Chinese New Year, yeah.
**Trask Stalnaker (Microsoft Corporation)** 25:55 Oh, okay, okay.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 25:56 Yeah, Spring Festival, or also we can call it Spring Festival in China, the Chinese…
**Trask Stalnaker (Microsoft Corporation)** 26:02 Oh, Alright.
Enjoy!
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 26:09 Bye-bye. Bye.
**Trask Stalnaker (Microsoft Corporation)** 26:10 Bye.
