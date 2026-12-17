SIG: Community Demo App SIG
Date: 2026-12-16
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Juliano Costa (Dash0)** 01:17 Hello, I know.
**Som Banerjee** 01:20 Ayy.
How are you doing?
**Juliano Costa (Dash0)** 01:22 aren't you?
Good, how are ya?
**Som Banerjee** 01:26 I can't…
**Juliano Costa (Dash0)** 01:28 One sec,
**Som Banerjee** 01:31 Give me a minute, I'm trying to… Microphone?
**Juliano Costa (Dash0)** 01:38 What seems to be working on my end?
**Som Banerjee** 01:44 I don't know.
Let me try my headset.
**Juliano Costa (Dash0)** 01:56 I… I can hear you properly.
Hi there.
No, I love it.
**Som Banerjee** 02:03 Okay, now I can.
**Juliano Costa (Dash0)** 02:05 Cool. Yeah, I was hearing you, and, like, on Zoom, you have this, the microphone bar that moves when it cap… Captures your, your sound.
So it was working, so I think something was on your end.
**Som Banerjee** 02:23 Yeah, probably, probably. Yeah, I mean, because as soon as I connected this one, it started working, right? So… Yeah.
**Juliano Costa (Dash0)** 02:32 How are you doing?
**Som Banerjee** 02:32 I am… I'm very well, how are you?
**Juliano Costa (Dash0)** 02:35 Good, good, yeah. Counting the days for holidays, so, yeah.
**Som Banerjee** 02:40 Yeah.
**Juliano Costa (Dash0)** 02:40 Can't complain.
**Som Banerjee** 02:42 Nice, yeah, yeah, this is… this is the good time of the year. Did you guys have a week off, during holidays?
**Juliano Costa (Dash0)** 02:51 I'll be off from next week till the 14th of, Jan.
**Som Banerjee** 02:57 Nice.
**Juliano Costa (Dash0)** 02:57 Wow, yeah, okay. Yeah, I'm traveling to Brazil, so it's a long trip. It doesn't make sense to stay just a couple of days off.
So that's…
**Som Banerjee** 03:07 Oh, yeah, yeah.
Yeah.
That's… that's a… that's a good point. Yeah, yeah, good. That's a nice 3-week break at a very nice time. How's, the weather in Brazil now?
**Juliano Costa (Dash0)** 03:23 It's summer? Yeah.
Oh, I'm living… I'm living cold Austria to the war.
**Som Banerjee** 03:30 I'm in Brazil.
Yeah, I mean, can't be better, right?
**Juliano Costa (Dash0)** 03:35 Yeah. Elements…
**Som Banerjee** 03:37 Direct favor.
**Juliano Costa (Dash0)** 03:38 But yeah, I mean, maybe I could go, like, in a mid-season, so I don't get, like, the hell.
Like, yeah, like, 35, 40 degrees in Brazil, but anyways, it is what it is.
What?
**Som Banerjee** 03:52 Yeah, I don't know, I like the heat to the cold anytime. Like, extreme cold, can be really crazy.
Yeah, yeah, and I live in California, but, you know, this is already, it can get cold enough for me.
So… Yeah. Oh, man.
**Juliano Costa (Dash0)** 04:16 It's pretty early for you, then.
**Som Banerjee** 04:19 No, it's 8.
**Juliano Costa (Dash0)** 04:21 Okay, yeah.
**Som Banerjee** 04:22 Not bad, yeah. It's actually a good time.
Yeah.
**Juliano Costa (Dash0)** 04:27 Cool.
I don't think I have many things to discuss, maybe as I think just the two of us will join, maybe we can talk about the issue that we have ongoing. We had a little bit of back and forth this week.
Oh, there we go. Oh, the raise thing there,
**Som Banerjee** 04:49 Yeah, yeah.
Yeah, so, what I was thinking, and, and, you know, this might be… sort of very disconnected with the reality in there, is if we could sort of cut the release into a separate branch.
And, And sort of tarball the release from there, or tag the release from there, you know, whatever the release process is. So… That way, the individual release commit and tag sit on… Like, a release branch, with a… with a numbered tag.
And the main branch just stays the way it is right now, so anybody who pulls from the main branch gets, Demo version latest.
Whereas anybody who pulls a release tag from the release branch gets the specific demo version that, that release.
matches.
**Juliano Costa (Dash0)** 06:01 So, I think… I think we have two… two… two ways to tackle that. One is the suggested one that you suggested, like, releasing from the… from the branch.
And I… I think what we could do as well is… Updating the demo version and… and the release version, whatever, to… to the… to the version. So, let's say 3, 2, 1, and then, having the release, cutting the release.
As soon as the release is out, then we go.
**Som Banerjee** 06:38 We're fucked.
**Juliano Costa (Dash0)** 06:39 with, latest on May.
Because then, whenever someone pulls from 3 to 1, they will… they would have the demo version set to 3 to 1 as well. Would that work?
**Som Banerjee** 06:55 So, so there's just… I mean, this is, this is,
**Juliano Costa (Dash0)** 06:58 I, I agree.
Yup, go ahead, go ahead.
**Som Banerjee** 07:00 Yeah, yeah.
Yeah, yeah, this is… this is definitely something that's done, and, you know, this is a pattern, and, there's… and this is something I did think about. There's just one drawback to this, that there is a period of time You know, between the, between the commit of the, release tag and the rollback.
when all the images are being built, that, you know, your system is not working. So if somebody pulls at that time, they will get a non-working, demo.
So that's… that's the only drawback.
**Juliano Costa (Dash0)** 07:47 But… isn't that… Wait.
No, yeah, I was about to ask if that wasn't the case for today, but not, because today, if they pull 3 to 0 and the images weren't pushed yet, they would run the latest, which was, like, the nightly build.
Okay, yeah.
**Som Banerjee** 08:19 So, this kind of one brand…
**Juliano Costa (Dash0)** 08:20 team.
**Som Banerjee** 08:21 Yep.
**Juliano Costa (Dash0)** 08:21 Maybe we should actually drop?
They might live weird.
Because… I don't think anyone is actually using it.
**Som Banerjee** 08:36 I… so this is, this is, you know, a sort of principle matter to me. I… Don't like dropping… tests or anything automated that is working? You know, so… so let's say nobody's using the nightly, but if you roll in a few integration tests into it, it could always make sure nothing's broken.
So, you know, I'd much rather keep that as a stepping block to the next than to, sort of take it away.
I mean, especially since it's there and it's working.
**Juliano Costa (Dash0)** 09:17 I see, yeah, makes sense.
**Som Banerjee** 09:21 Yeah, I don't have a strong reason for it, it's just, like, you know, it's just one of those, religious sentiments.
**Juliano Costa (Dash0)** 09:32 Cool. Yeah, I feel that we… we're gonna have a new release soon, because of the front-end change, and we're gonna drop the chatbot.
So… I think we can… discuss that with a broader group. I don't have strong opinions. I was just confused because I thought the problem was solved.
**Som Banerjee** 10:00 Mmm, I, I, I got it.
**Juliano Costa (Dash0)** 10:02 It isn't. So, now I understand fully the issue, and yeah, I think we should, address that. I, I just don't know how, like… the… I don't know how the release from the… release from the branch will actually change the workflow.
As of today, but yeah, we can see, and we can always go back to what we have, if it doesn't work, so, yeah.
**Som Banerjee** 10:40 Yeah, yeah.
**Juliano Costa (Dash0)** 10:41 I don't have.
**Som Banerjee** 10:41 It…
**Juliano Costa (Dash0)** 10:42 In the end, it is a demo, so, yeah.
It's hard.
**Som Banerjee** 10:46 That's fair.
**Juliano Costa (Dash0)** 10:47 production-ready system.
**Som Banerjee** 10:51 Right, right, yeah, absolutely. I mean.
Yes, I 100% agree to that, but what I'm sort of seeing this as is a way to enter all sorts of OpenTelemetry products.
So, I mean, you know, this is kind of the front door that leads into all the OpenTelemetry products. So… I mean, so this is an actual situation I faced. One of the… one of the OpenTelemetry backends their vendor demo, the fork on their REPL, that… Had a non-working version.
So… so basically, somebody told them, you know, I'm just gonna pull your OpenTelemetry and run it, and it doesn't run.
And they're like, what's going on?
And then finally, it's like, oh, okay, okay, this is the problem. Alright, fine, we fix it on our end.
So…
**Juliano Costa (Dash0)** 11:59 Okay.
Yeah, no, no, if it is a problem, we should address it and try to fix to everyone.
Sounds like a… sounds like a blend. Okay, do we have… We have an issue on that. We do.
**Som Banerjee** 12:14 Yeah, yeah, we do. Yeah.
Yeah.
Yeah, I was, also planning to catch up with, with Shanoi on, on the, on the audit that he's posted. I think it's, beautiful, and I… I had not used Weaver.
I, you state it's quite the tool.
**Juliano Costa (Dash0)** 12:48 Yes, Weaver is… It's awesome, yeah.
**Som Banerjee** 12:52 Yeah.
So, so I did see some mismatches in the GenAI, you know, in the, in the GenAI SEMCON, following in… OpenTelemetry. But I got the general feeling that, most of that is in the… contribs, like, you know, it's in the OpenL Elementary and, you know, that kind of libraries. So… so yeah, I was… I was hoping to pick his brains on, you know, what Demo can do, or is it, like, a demo-led PRs into, other repos.
So, I was, yeah, I was thinking what the plan of action should be.
**Juliano Costa (Dash0)** 13:51 Whenever… so I, I really like the demo.
because it… provides a reproducible way of, like… a way of reproducing the issue. So, whenever I raise issues in… in other repos, I always refer to the demo and say, hey, here are the steps to… to reproduce it. So, recently, Piotr, the user Kilak, one of the Demo Approvers, he noticed that whenever the .NET service was losing the connection with OPAMP, with the open server, it wasn't retrying.
And then he opened the issue on the demo. I did some digging, and found out that the issue is actually on the… on the… from the .NET side. So I went to the .NET contribute REPL, opened, like, detailed the issue, and said, hey, to reproduce this, you can run the demo, kill the server.
And you will see that the two other services that connect to the… to the OPAM server will reconnect, but the .NET, no.
And according to the semantic conventions, they should reconnect. So, like, you have all the instructions, everything that the maintainer and, like, contributors to .NET need to reproduce.
**Som Banerjee** 15:23 Right.
**Juliano Costa (Dash0)** 15:23 And it's, like, it's a living thing.
**Som Banerjee** 15:27 Right, right, right.
**Juliano Costa (Dash0)** 15:29 So it… I, I… I also did that, just so you know, I also did that with a trace loop, so I opened the issue over there at the.
**Som Banerjee** 15:40 I think that was last week.
**Juliano Costa (Dash0)** 15:41 Yep, and we had a couple of, back-and-forth issues with, open feature.
So we use FlagD, which is another CNCEF project, From the Open Future community, so… like, this integration across projects, cross, SIGS, is what really motivates me to continue contributing to the demo, because, like, I see it as a, like, an ecosystem where we test all the latest stuff, and whenever something breaks, we can report. So, yeah.
**Som Banerjee** 16:21 I know, yeah, exactly. I mean, you know, that's… that's, very close to my thinking. So I was… Yeah, so I was actually, hoping to sort of… triage the SEMCON violations on that, audit of Chenoise, and sort of, come up with, okay, this needs to be fixed inside, this needs to be taken outside, that kind of, triage.
Yeah, so I'll probably document that and, Yeah.
Let him get back when he can.
Yeah.
**Juliano Costa (Dash0)** 17:02 Yeah, he just posted that he… he's on holidays this… this week. I don't know if next week he'll be here, most probably not.
And then I'll be, I'll be off for some time, but yeah, we can,
**Som Banerjee** 17:22 Yeah, yeah. I mean, you know, as soon as, everybody's on again.
Yep.
Yeah, we should be able to take that out.
**Juliano Costa (Dash0)** 17:34 Cool.
**Som Banerjee** 17:35 I did have a little bit of grush with the Flag D service as well. I think there's, there's, again, a meta issue on… Actually, not a meta issue, it's like a… it's like a bunch of, services affected by the same issue. The… The… the OFREP, port not being used.
So yeah, I… yeah, I just… wanted to try out the Flag D.
Server, and see how that works, so… So, yeah.
I think I'll solve a bunch of those as well.
**Juliano Costa (Dash0)** 18:17 Cool.
Cool. Yeah, and appreciate, appreciate the help.
**Som Banerjee** 18:23 Hey, anytime.
**Juliano Costa (Dash0)** 18:24 Yeah, we… we… we need all the help we can… we can take, so… Third.
**Som Banerjee** 18:30 That's… yeah, I'm happy to.
Yeah.
**Juliano Costa (Dash0)** 18:34 Cool.
**Som Banerjee** 18:35 Yeah, I think this is a very interesting project, and more importantly, you know, there's another pattern that I see happening is, you know, suppose you've got a setup to do for an experiment. You can tell Claude to do that.
And, when you have to transfer that setup, earlier you would have to transfer a script and instructions. Now you can actually transfer the agent prompt.
And, you know, if you tell Claude to make an agent prompt that is, reproducible outside of your computer, and… It does a pretty good job of it. You know, communicating with versions of itself in different people's computers.
**Juliano Costa (Dash0)** 19:22 I think… I think you did that in one of the comments, right, on the… on the.
**Som Banerjee** 19:26 I know, yeah.
**Juliano Costa (Dash0)** 19:27 Yeah.
**Som Banerjee** 19:28 Just, you know, don't read this, just, you know, read it for security. Don't have to understand it, just, you know, put it into your cloud, and… it's going to get the setup ready. Then, you can check the setup.
**Juliano Costa (Dash0)** 19:45 Yeah.
**Som Banerjee** 19:45 You don't have to…
**Juliano Costa (Dash0)** 19:48 Yeah, it's weird how the… how the industry's changing.
**Som Banerjee** 19:52 I know, yeah. Yeah, I mean, I mean…
**Juliano Costa (Dash0)** 19:55 That's interesting.
**Som Banerjee** 19:56 Yeah, the way I like to say it is, you know, you can now get a lot of the… the boring stuff, A, and I like to think the, you know, high friction stuff.
**Juliano Costa (Dash0)** 20:11 Please.
**Som Banerjee** 20:12 So a lot of times, testing wouldn't happen because I didn't have an automated test. I can't have an automated test for everything, right?
So, now you've got your custom test builder, test engineer.
**Juliano Costa (Dash0)** 20:27 Yeah.
**Som Banerjee** 20:29 I haven't… You know, the prompt is the script.
Fair.
**Juliano Costa (Dash0)** 20:37 Yeah.
Cool, cool. Yeah, I got… we got a bunch of, Dependabout, not dependapot, Renovate PRs. My Claude spent the whole day trying to… Peaks are the… all the CIs and stuff, Yeah.
Hopefully we… Yeah. I mean, we are in a really good shape, regarding… security issues, so, yep.
Yeah, let's see.
**Som Banerjee** 21:20 Good, good. Is there, like, a security, audit that keeps happening?
**Juliano Costa (Dash0)** 21:26 So Renovate has, so we have a weekly… A weekly… renovate bump?
But, Renovate has a rule that if there is a security found, a vulnerability found, it opens a security PR, bumping the dependency, or, like, with the fix that is expected.
And, yeah, and we also have the FOSS automation validating the REPL.
So, I don't know what FOSI stands for, but, like, yeah, I know it's there, and for the first time, we are agreeing with passing, so… That was a lot of work from… from Keylec, so, yeah.
**Som Banerjee** 22:18 Awesome. Right, yeah, that's cool.
Okay.
**Juliano Costa (Dash0)** 22:26 Then I think I'll call it a day, call it a day, and yeah, we can… We will see each other again. I don't know if next week I'll be here, most probably not, so yeah, I'll see you in a couple of weeks.
**Som Banerjee** 22:41 Next month, yeah.
Awesome.
Happy Holidays! You take very good care.
**Juliano Costa (Dash0)** 22:46 Yep.
**Som Banerjee** 22:48 Bye-bye.
**Juliano Costa (Dash0)** 22:48 Awesome.
**Som Banerjee** 22:49 Bye.
