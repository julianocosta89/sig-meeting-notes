SIG: GenAI SIG (APAC)
Date: 2026-12-01
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Liudmila Molkova** 03:33 Hello, happy to meet you.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 03:37 Hi, I didn't mean a…
**Liudmila Molkova** 03:53 Do we have any agenda?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 03:57 Yeah, I think, yeah, there are two, issues listed by my colleague, but, he have problems to join today. Yeah, can you, take a look for him?
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 04:12 I think he will update in a Google Doc.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 04:16 Yeah.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 04:18 He's, difficulty accessing the Zoom meetings because of the company policy, you have to bypass it.
So he has, has, he can't join today.
**Liudmila Molkova** 04:36 Yeah, steve, didn't we talk about this last time?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 04:40 Yeah.
Yeah, in some, coding agent SDK, they can provide, the API to get credit.
Or something like that, and They want to capture related attributes in… Geni.
**Liudmila Molkova** 05:22 I don't know, I guess there is so many issues related to the billing and costs.
And we don't have anybody driving it, so, like, the way forward would be to… Like, consolidate all these issues.
And find the common path forward of the proposal that addresses them coherently, and takes into account how to actually do this in the instrumentations.
Just adding some attributes, I… I wouldn't commit to review in the SPR.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 06:19 Okay, Steve, are you talking? We can't hear from you.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 06:23 No.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 06:25 Oh.
I think Trask has, last week, or maybe 2 weeks ago, he said that we… we should, like to appeal this PR in GenIC call, and see if there's any other people who are… who is interested. Do we have any… update.
**Liudmila Molkova** 06:52 I don't… I don't think so, I… there are a lot of people who are interested in costs, but nobody knows how to do it.
coherently, and, like, As a general problem, rather than individual things.
It's like, if you… Search for similar issues. There are probably 10 where… Something like this.
And the proposal that can be successful is something that Builds up on all the proposals.
Okay, so maybe there is an Uber issue already.
Oh no, this is something else.
So… It's currently… it seems there are no people who even comment on these issues, or share some, actionable steps forward or feedback.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 07:56 Okay, so what you mean is, to, like, summarize from all the issues we have, and to try to find the common patterns, or… Make it more general.
**Liudmila Molkova** 08:10 Yeah, so find the… what is the problem space, build some prototypes, find the problems. The problem number one, where this information comes from. If it's about costs, where the costs come from, how to get the actual costs, not the static, random, hard-coded things.
how it can all work together, what does it need from the instrumentation, from additional components? There probably is some… Collector component.
Yeah, just tell the story end-to-end, how would it work?
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 08:49 Okay, sure. I think we… we can look into this issue and try to make it more general, describing the… Problem and, aground.
And, try to, like, summarize, all the issues we have.
maybe across the issues on the GitHub repo.
**Liudmila Molkova** 09:10 Yep.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 09:16 Okay.
So this is not from you, right, Steve?
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 09:23 N, no.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 09:25 Okay.
I'll let him know about this.
**Liudmila Molkova** 09:35 Thank you.
Is there someone on the call who can summarize?
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 10:03 Oh, okay, yes.
Hi, Ludmila.
Huh.
**Liudmila Molkova** 10:07 Hi.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 10:08 Yeah, yes, I'm Tom, and I, I have, proposed this issue, and I know there is… A field that records if the request is… compacted.
in the GenAI semantic convention now. However, that that single attribute, Cannot solve some… and then take problems.
For example, we don't know how big is the context window? And we don't know how much we have used it. So, in some scenarios, our customs want to… Analyze if the… Inference, does not… work as expected? Is that because the context utilization is too large.
For example, if the first request, request to use to… Too much context, and then the compress may come very soon, and And maybe information will lose very fast. Maybe there are… maybe this means the system instruction or tool definition are too… too long.
And so, I think added some attributes to… To describe how, how the context is used, and will be helpful.
And for… for the performance, analytic.
And the context compaction process may take a long time. However, there are no spend, to describe them.
So… I think this… Lack of information, also prohibits the agent performance analytics.
So I think that, event would… Would be… Hmm.
Quite necessary to, to record.
So this is… what is proposed in this issue. So we want to record context window.
Size and the utilization, and we want to record the compact, process.
**Liudmila Molkova** 13:00 Isn't the compaction, if it's initiated by the application, this is just a regular inference call?
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 13:09 And… I, I, I'm not quite sure, because the compaction may have a dedicated endpoint and, and current… We can't see any, I mean, any attribute that can indicate that RM core is… Dedicated for the compaction.
**Liudmila Molkova** 13:39 So what you're saying that, you would like to have an attribute that… or some indication like… It is the same scope as inference, it's just against some other endpoint, but it's… It lags the indication that it's specific to compaction.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 13:59 Yes.
**Liudmila Molkova** 14:03 I see.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 14:05 So, yes, you see, the compaction… Decompaction, span can be an… Inter… internal span, if… this… Can be explicitly, recorded by the agent.
And it can be a… Client, Kind of spend, if it is just a… A client core to, to the… to, to, Compact to endpoint.
So, this is why this looks like, the… The compact, context to spend is, is a parent of the, Yeah, chat, model span.
**Liudmila Molkova** 15:01 Yeah, so then this is reported by, harnesses, or by some… Frameworks, who would report it?
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 15:13 Yes. So, because, some… Some of the… A spam, maybe generated by… by, Agent Hooks, so maybe… the compact context, Span can be recorded, but it, It's… The… the charts model a smear, Cannot.
So… I think this structure can… Even if the chart models, is missing. We can still record the contact suspension.
**Liudmila Molkova** 15:56 Yeah, I'm asking who would record it.
like, which… Library… for which libraries, frameworks, harnesses would this be recorded?
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 16:09 Mmm… There are quite many, common agents have such hook, or, or transcript, that record, compact context. For example, cloud code, codecs, or, or, or even… coder.
and open cloud, they all have hooks to record, or transcript to record the compact context.
**Liudmila Molkova** 16:39 So it's more like harnesses.
Not, like…
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 16:47 Right.
Yes, not, like, rivalry, I think.
I think the most, the one that, I mean… I think they are about, huntes, because even deep-seek harnesses are also harnesses, they are not like libraries, I think.
**Liudmila Molkova** 17:11 Yeah, so then, essentially, in order to do this, we would need some prototypes. Do you have any prototype of this implemented somewhere?
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 17:23 Oh yeah, yeah, I think there are, we have… We have, a loan collector pilot that, is working on this, and I think the previous issue also pasted a link to the loan collector along with pilot. So… so these two issues, do… does have prototypes, I think.
**Liudmila Molkova** 17:57 Okay, cool, so then, if you want to move forward with it, it would make sense to, find, like.
Information you can collect from multiple harnesses, and then… Send, some small PR to, let's say, introduce this internal.
Compaction span.
And the attributes, and then a link to the prototypes on how it can be reported.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 18:32 Okay. Does it mean, it would be better to paste some spam collected under this issue?
And, and show how… how this is corrected, right?
**Liudmila Molkova** 18:52 I… I mean, like, if you want to contribute this.
then the password would be to send a PR.
And the PR has a section to lease the prototypes.
If you just want the discussion, then we can just keep this open and wait if anybody comes and comments on this.
I think the… The… whatever you prefer.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 19:23 I understand.
Yeah, I would like to contribute and push forward.
**Liudmila Molkova** 19:33 Yeah.
Awesome.
Okay, should we move on?
The… Python GenAI.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 20:02 My colleague Ziming, he can't join today, so I will… I will… proposes for him. We just want to, like, follow up with the… PRs that, we want… want to follow up with the status.
How… how… what is the next steps, and how come… Move that forward.
**Liudmila Molkova** 20:31 So, it seems by the time the PR was closed, it was waiting for some actions from him.
Just reopened it.
So, it seems there are some… issues here…
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 20:48 Okay, I see that. I see our failures.
**Liudmila Molkova** 20:51 Yeah, so, like, we used the, the… this thing called Dashboard, for the PRs?
And it shows the status, right? So… it seems it was waiting on him, and, like, when I look at it.
There are quite a few PRs to review. So, like, when I look, I pay attention to what's waiting for maintainers or approvers.
And if something shows up here, I don't usually have capacity to look into this, so…
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 21:22 Okay.
**Liudmila Molkova** 21:23 And if he believes that, the status is not right, he can just point that there is an instruction here and.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 21:31 It's crying.
**Liudmila Molkova** 21:32 Saying how to forward let's just leave this comment, and then it shows up in the waiting for… reviewers.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 21:45 Okay, I think we need to make that all look green, right? So, before you take a look.
on a dashboard.
**Liudmila Molkova** 21:53 Yeah, so, like, if he can make it, back to the status where he is happy and he thinks that either the dashboard is wrong, or it says that it's waiting for… for reviewers.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 22:06 Okay.
Got it.
**Liudmila Molkova** 22:09 Thanks, so let's see… This one…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 22:14 Okay, yeah, Ludamina, I found you… Left a comment, just now, and,
**Liudmila Molkova** 22:23 Oh, the user ID. Yeah, sorry.
Yeah. So this, this…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 22:29 Yeah, I think I don't have, comment now, yeah, maybe I can, yeah, check your comments, and, yeah, reply.
It's just…
**Liudmila Molkova** 22:43 Cosmetic, it looks good in general.
So, for this VR, PR, as Ziming mentioned, it is… blocked, I left some comments. Oh, he addressed them, but then there are some… Comments from Copilot, So, either he can reply to them and say it's not relevant, or… and resolve them, or, like, address them if they are relevant.
So, if you can, Huxing if you tell him to pay attention to these comments from the PR dashboard.
That would be awesome.
Okay, and then we talked about the user ID…
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 23:45 I don't have more comments now, yeah, maybe I need to check your comments la- later.
**Liudmila Molkova** 23:54 Yeah, sure. And I don't think there is… I'm just checking if there is anything we have to discuss, but it doesn't seem so, it's mostly some cosmetic stuff.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 24:03 Okay, yeah, thank you. Yeah, appreciate your comments.
**Liudmila Molkova** 24:08 Yeah, thanks, sorry, it took me a while.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 24:12 No bubble.
**Liudmila Molkova** 24:16 Okay.
Anything else we need to talk about?
Dan, thanks for coming.
See you next time.
**Steve Rao (Alibaba Cloud (Singapore) Private LTD)** 24:28 In that time.
**Huxing Zhang (Alibaba Cloud (Singapore) Private LTD)** 24:29 Next time.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 24:29 I mean…
**Liudmila Molkova** 24:30 Thanks, bye.
**Tom Yu (Alibaba Cloud (Singapore) Private LTD)** 24:33 Bye bye.
