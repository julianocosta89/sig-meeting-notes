SIG: GenAI SIG
Date: 2026-12-08
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 03:10 Gam… Is this better? Can you hear me?
**Josh Bonczkowski** 03:15 Yes.
**Trask Stalnaker (Microsoft Corporation)** 03:16 Alright.
Looks like we are… Starting to wind down for the holidays here, possibly.
Not much on the agenda today. A couple, looks like a couple… Issue… issue in a PR… from… Steve requesting… Folks to look at… Anything anybody… Here wants to discuss today?
**Jeff Leva** 04:13 Hey, Trask, yeah.
Jeff here, I, I left a comment on, I should have put it back on the agenda, sorry, but from a week or two ago, the issue, that I had created, it should be on… Last week's agenda, the week before… You guys asked me to create a, recorder.
Collector.
And so, I did that, yeah.
I think it was just deer. I saw it just a second ago.
**Trask Stalnaker (Microsoft Corporation)** 04:50 Oh, yeah.
**Jeff Leva** 04:50 Yeah So, yeah, I… Let's see… I should have put a comment here with the… Yeah, here we go.
So I answered the scenario question.
And I think I asked a question or two, but I did… Provide some stuff here.
I just wanted to see if this was acceptable to… Begin to,
**Trask Stalnaker (Microsoft Corporation)** 05:44 So, yes, just remembering here, so we're talking about two attributes for now.
**Jeff Leva** 05:53 Yeah, huh.
**Trask Stalnaker (Microsoft Corporation)** 05:55 Where collection happens… So, yeah, was this going to be… I forget, we're talking about… Capturing this in the instrumentation, or as a… Somewhere else…
**Jeff Leva** 06:16 So, I… yeah, I mean, I… I don't know if that's the question I put at the bottom, sorry, it's been a few days, but I mean, I… I built a collector… for this, and I could provide the details, or I could do it however you… you want to do it. Let's see…
**Trask Stalnaker (Microsoft Corporation)** 06:35 Well, possibly on your… on the PR, right, the PR asks for, Reference scenario, which could be… Either, you know, if it's not intended to be, instrumented.
Instrumentation, if it's intended to be, like, a collector-receiver or something.
You could… link… to that here.
**Jeff Leva** 07:03 Okay. Yeah, that's… I think that was my intent, just to do it as a collector-receiver, and… Provide the… Content for you.
**Trask Stalnaker (Microsoft Corporation)** 07:13 Yeah, yeah, I think that's… that's the key thing, is we want something here to… Understand, sort of.
Practically, that this is sort of, can be captured in… practically, not just through, like, a… Purely custom, something that everybody has to, instrument themselves.
**Jeff Leva** 07:40 Yeah, no, it's basically built around the OCSF specs that we have now, and then it's flexible, so, because that's the whole point, is to… see if we can get in alignment with you guys. So, can you go back to the questions for the group that I had? Just want to make sure that, we're okay here.
**Trask Stalnaker (Microsoft Corporation)** 08:06 On user-initiated runs… What do you mean by user-initiated run?
**Jeff Leva** 08:16 So, you're expected on users… yeah, so basically… a user, Engages the app and tells it to do something.
**Trask Stalnaker (Microsoft Corporation)** 08:29 This is, like, an autonomous…
**Jeff Leva** 08:31 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 08:32 It's autonomous.
**Jeff Leva** 08:33 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 08:35 I mean, if it only applies in one scenario, that's okay.
**Jeff Leva** 08:41 Okay.
Okay, and then the… Yeah, number 2, or Zoom to run.
**Trask Stalnaker (Microsoft Corporation)** 08:55 Yeah, again, I mean, I would… Say, you know, Propose what you think Makes sense.
**Jeff Leva** 09:09 Okay.
**Trask Stalnaker (Microsoft Corporation)** 09:10 I don't know if any… like, it's gonna be hard… for me to sort of give off-the-cuff sort of answers, I think the… the… PR and the reference scenario or prototype is gonna, sort of.
**Jeff Leva** 09:32 Gotcha.
**Trask Stalnaker (Microsoft Corporation)** 09:33 Mia.
Chance to understand the… Understand it better.
**Jeff Leva** 09:39 Yeah, that's kind of a big-ass sorry, yeah, so I can build that out and show you the math, basically, and how it looks, and back it up, so, okay.
And then number 3, I think I'll do the same thing. I just… being a little… cautious with your group, because I'm new here, and I just didn't want to, you know, just kind of asking questions. So yeah, I think I'll just build it, best assumption, and show you the work, and go from there.
**Trask Stalnaker (Microsoft Corporation)** 10:06 Cool.
**Jeff Leva** 10:06 Okay.
Alright, well that's what I needed. Thank you for the time.
**Trask Stalnaker (Microsoft Corporation)** 10:10 Yeah.
**Prashant Srivastava** 10:15 Hey, hey Trask, I have a quick one, since we have time here. So… A colleague of mine is actually, trying to contribute this crew AI instrumentation. I just posted the link in the Zoom chat.
And… Just wanted to know… actually, I came across this blog on OpenTelemetry regarding, like, the Agentic harness to write instrumentations now.
I tried it out, like, at a high level myself, and it spits out, yeah, a pretty elaborate plan. So what I want to know…
**Trask Stalnaker (Microsoft Corporation)** 11:03 Sorry.
**Prashant Srivastava** 11:04 I posted the link in the…
**Trask Stalnaker (Microsoft Corporation)** 11:06 Oh, thanks.
**Prashant Srivastava** 11:07 So… It's, Yeah, what I wanted to know was, is this kind of the right direction to now, like, contributing instrumentations? And kind of if it helps in, like, moving this forward, faster? Like, how does the group, kind of, look at it.
Go ahead.
**Surya Teja** 11:39 I can take this task, because I have been reviewing, PR from Eric. It's, yeah, you are referring to Crew AI PR, right, Prashant?
**Prashant Srivastava** 11:49 Yeah, yeah.
**Surya Teja** 11:51 that's the right direction. Eric actually volunteered for this on a master issue where We are tracking the open inference migration, and, he was, assigned with, the, crew AI. The earlier contributor was not, responsive, so the PR is pretty much in review, Prashant. Okay.
two jobs are failing. The last I checked. If Eric can fix that.
I took a quick look yesterday, and the overall, gist of it looks good. I can give one more review, and I can approve it, and I can work with Lutmila to merge that.
Did this answer your question?
or,
**Prashant Srivastava** 12:44 Yeah, yeah, and thanks, Surya, for taking a look. I'll let Eric know, that it's, like, he can fix those failing tests, and, like, it's almost pretty close. But I think this is still not… I mean, it's, like.
the… probably the first PR in the chain of PRs to support.
**Surya Teja** 13:03 Yeah.
**Prashant Srivastava** 13:04 the Crew AI completely should we just do, like… and probably, like, another… it would be a big pull request. Should we just go with a big one, given that we are using this agent harness to write the instrumentation. Like, does the group have confidence in this harness, and… To help it move forward faster.
**Surya Teja** 13:27 Yeah, it's totally fine. If the conformance tests and the VCR-backed tests are looking good, we are good with it, and I don't know what other reviewers feel. If Radhika is on the call, she can chime in, because she's the other one, or… If… I forget the name, sorry. One minute. Dylan is on the call, he can also chime in, but we are fine with the size of the PR if it has, some good tests and stuff over there. But if… you want to cut it down more, like, say, for each span and metric type, and you want to do it, that's also fine with us.
The choice is yours.
**Prashant Srivastava** 14:11 Okay, got it. I think, yeah, that answers my question. And, if anything, I'll… me or… either me or Eric can work with…
**Surya Teja** 14:19 Yeah.
**Prashant Srivastava** 14:19 You, offline over the slide.
**Surya Teja** 14:22 Yeah, sure. You can ping me on Slack. Sorry for cutting your Trask, but I hope…
**Trask Stalnaker (Microsoft Corporation)** 14:27 No, no, thank you.
**Prashant Srivastava** 14:31 Alright, that helps. Thanks a lot, guys.
**Surya Teja** 14:34 Thanks, Grace.
**Trask Stalnaker (Microsoft Corporation)** 14:41 Cool, anything anyone else wants to… Bring up today.
**Josh Bonczkowski** 14:48 Trask, this is just a general question. I know we've got, like, there's a couple days a week prepping for the next release of the spec.
How are we doing on the progress towards that? Like, it hasn't really come up in this meeting to understand where that is going.
**Trask Stalnaker (Microsoft Corporation)** 15:03 Oh, the stability?
**Josh Bonczkowski** 15:04 Stability, yeah.
**Trask Stalnaker (Microsoft Corporation)** 15:12 Yeah… So… I can… Share, just kind of high level here what we're, so, our, sort of.
our backlog, that we're trying to burn down is, so we've got issues and PRs now labeled with stabilization wave.
Which are related to that effort.
And so… And kind of get a sense of… PRs in flight, and, we can look at… I've discovered this very… handy.
Query… did that work? That is… that didn't change the number.
Let's try that again.
Not yours.
Oh, it's not… come on.
Hmm.
There was supposed to be a way… I had a way to… it would remove the things… oh, it's not ISPR.
Because it's not a PR, it's, Here's, has, has… Aw, jeez, I can't remember what this was now.
There was some way to pull out… filter out things that have a… PR link to them.
Anyway, so you can kind of see the things that are on our mind for remaining stuff.
The scope… Duh… Is pretty much the same scope.
As we… defined here.
I think we're not necessarily… we're not really… these are sort of… Out of scope, for the most part.
So we're just, you know, really focusing on the core stuff for now.
**Josh Bonczkowski** 17:35 Right.
**Trask Stalnaker (Microsoft Corporation)** 17:37 Timeline, I don't… We have… I think we have… At KubeCon, we said that we were… hope… we were targeting the KubeCon EU for stability.
I think we were hoping to get a RC out.
At one time at the end of the year, but I don't know if that will… Happened or not.
**Josh Bonczkowski** 18:06 Okay.
When is… I'll look it up, but do you happen to know when QCon EU is at?
**Trask Stalnaker (Microsoft Corporation)** 18:14 Late March, early February, usually.
Let's see…
**Josh Bonczkowski** 18:21 Let's say mid-March this year.
**Trask Stalnaker (Microsoft Corporation)** 18:22 March. Okay. Yeah, alright.
**Josh Bonczkowski** 18:26 Sure.
Thank you.
**Trask Stalnaker (Microsoft Corporation)** 18:29 Yeah.
Alright, anything else?
Otherwise, let's get some time back.
**Leighton Chen** 18:57 Hi, thanks everyone.
**Surya Teja** 18:59 Thanks, Chris.
**Trask Stalnaker (Microsoft Corporation)** 18:59 by…
