SIG: .NET SDK SIG
Date: 2026-12-01
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Martin Costello (Raintank, Inc. – Grafana Labs)** 01:25 Hey, Raj.
**Rajkumar Rangaraj** 01:30 Hello, Martin.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 01:32 How's it going?
**Rajkumar Rangaraj** 01:33 Yeah.
Submiti, how are you?
**Martin Costello (Raintank, Inc. – Grafana Labs)** 01:36 Not bad. I was on holiday last week, so I spent all of this week catching up last week.
I don't know if Marillia's joining the call, or if she's just left.
A message in the… in the agenda.
**Rajkumar Rangaraj** 02:03 I did not check the agenda, right?
Do you know who is Maria?
**Martin Costello (Raintank, Inc. – Grafana Labs)** 02:31 She's, she's, on the GC.
**Rajkumar Rangaraj** 02:34 Oh, okay.
you know, pay close attention to this time. We all got through.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 02:42 I guess, I guess she's not going to join the call if it's 3 minutes past, and she's just left the feedback in the, the meeting notes.
**Rajkumar Rangaraj** 02:52 I think it's a feedback for the… kind of, I see as a feedback for the SIG.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 02:58 Yeah, I think it's from the contributor survey that gets posted for first-time contributors.
**Rajkumar Rangaraj** 03:07 Yeah, I think, yeah, if I see that value, it's all… it's because of your good work there.
the recent time.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 03:18 And I'm just drawn like a moth to a flame for unread GitHub notifications.
**Rajkumar Rangaraj** 03:27 Okay, I think we can move on to the next one. You have a few things to…
**Martin Costello (Raintank, Inc. – Grafana Labs)** 03:32 Yeah, so what… so one item is… there's the, the issue that, Andrew Locke opened, I think it was two weeks ago, about net standards not working for .NET 9.
**Rajkumar Rangaraj** 03:48 Yeah.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 03:49 That went to the .NET team, and they just said they weren't gonna fix it, because .NET 9's out of support.
**Rajkumar Rangaraj** 03:56 That's something we know it early, they are not going to… they are very strict about what they are going to do. I think we should just continue the… we should remember not standard 2.0 from the… Next version.
Like, Billy. Not it's gonna be… That's something we tried earlier at Aspen, but We are… like, a lot of old apps had a dependency on it. Now, I think we have moved years together, 3 more… 3 years?
Before this discussion has happened.
So this is after it. Maybe if we use, like, one of the LLM agents to just check that we will get that history from our repo.
What happened in the past.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 04:41 Right, okay.
Because it… because, yeah, it's like, we still support it, but it doesn't work in all cases. But also, part of the reason we didn't know it was going to break it is because we can't test net standard without targeting out of support things.
Because it would always resolve to the ones we actually target.
**Rajkumar Rangaraj** 05:03 Yeah, the idea is anyway, is not to support Net9. We say Net9 is not supported. Anything .NET does not support, we are not going to support that one.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 05:11 Oh, sure, it's just… there's a bit of a weird nuance to it, because it's sort of like, if we'd have known before it went… the day it went out of support, it was going to break it. Yeah. We could have argued it should have been fixed before it went out of support, but we didn't find out it didn't work until it already was.
But as its net standard, it's not really net 9.
But… when it's net 9, it doesn't work, so… It's sort of… from my perspective, it's sort of a weird grey area.
But they've said they're not gonna fix it anyway.
**Rajkumar Rangaraj** 05:47 Yeah. So, what are your thoughts, then?
**Martin Costello (Raintank, Inc. – Grafana Labs)** 05:52 Out of the two option… well, there's three options that have been proposed.
Which is, remove net standard 2, do nothing, or add an MS build target that emits an error that says, this won't work.
And, personally, I'm tempted to just do nothing.
Because… Net standard, we know it doesn't work for 9, but it does work for 8?
Like, as someone's continuing to use .NET 8, which is out of support, the SDK will still work.
Because the net standard stuff works. So if we remove the net standard build, even though we don't support .NET 8, we're actively, like, cutting that off.
completely, rather than just leaving it as though, well, it might work, but if it doesn't, that's your problem. Well, I… Conclusively breaking it, if we do that.
And if we add a broke, and I've put it as a comment in the issue, it's like, we could add an MS build target that says, hey, it doesn't work, but they already have to ignore a different warning.
before they would get to that warning, so… it just feels like if they were going to ignore the warning that tells them the version of .NET they're working with doesn't work properly.
then… sorry, is unsupported, then they're probably not going to pay attention to something we put in saying, oh, an hotel doesn't work. And also, if it genuinely doesn't work, and they don't detect that, they've got bad tests, because they should immediately find out it doesn't work.
**Rajkumar Rangaraj** 07:33 I agree with you. Doing nothing would be the right thing here, but what I would also consider is, like, if we have some FAQ section, just adding this as an issue there.
Would make it easier.
I believe.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 07:47 Hmm.
Yeah, I guess we could go down the documentation route.
**Rajkumar Rangaraj** 07:52 Yeah, that's an easier thing to do, I believe. We will work through the documentation and move on on that.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 07:59 Okay. Yeah, that makes sense, because, yeah, I think, I think just trying to… trying to do a warning is they're already ignoring the warnings, so I think it's just more work for us to do for them to ignore that anyway.
Yeah.
**Rajkumar Rangaraj** 08:13 Oh.
On the other topic, Martin, like you said about RC, right?
There has been, in general, I get internal feedback saying that, like.
The frequency in which we release is slightly unknown.
And… they want to establish the internal customers just gave a feedback. If we could establish some guidance on When we are releasing would help the broader community.
That's something I'm hearing, and as I'm seeing this one also, don't want to take your thoughts there.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 08:53 So, before I answer that question, so the reason I put this in here is pure… because Pyoto asked me over Slack today.
**Rajkumar Rangaraj** 09:00 Okay.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 09:01 this… the next release has got the async baggage change in it, and he'd asked for us to do a release candidate before shipping that stable, so he was asked… he asked me when I was planning to do that, to which my answer was, I don't have a plan for that right now, because I was off last week, and then I'm going to be off again next week.
**Rajkumar Rangaraj** 09:20 I would refrain from doing any releases now, because if accidentally, also, people take this during the holidays, like, if we are not there to address, it's going to pass a… like, panic across the customer. So I would re… just move all your releases to Jan first week, unless if it's a security.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 09:41 That's… that's true, but if we want a release candidate to get feedback on a breaking change, we should do it sooner rather than later, otherwise… Like, you know, if you do it the day before, no one's going to update it and find the problem in a day.
of having an RC.
**Rajkumar Rangaraj** 09:57 So that's where I want to understand, when is… when do we… we should plan on a… when we plan to release our next table.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 10:03 here, so… I'd say it would make sense for us to come up with a rough guide on how often we release, but… because I think we've been doing… for the last, maybe, 6 months, we've been roughly doing it monthly.
But I'd say it's also… it's an… there's an element of, when do we need to do a release?
Because we've had some patch releases, because we've had bugs we've had to fix.
**Rajkumar Rangaraj** 10:30 That is true. That we won't be able to… the security bugs, we don't have an option at all.
This one, what I'm planning is, like.
we just released the number. The next release, the next minor release of 122 could be in Jan N, and Jan first week is when we could do the IRC. So we'll have a 3 to 4 weeks.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 10:53 pizza.
**Rajkumar Rangaraj** 10:53 time to do.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 10:55 The… the only thing that makes me err against waiting till January is, at the end of January.
**Rajkumar Rangaraj** 11:02 Awesome.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 11:03 6.2 goes out of support, so we're gonna do another set of changes then. So…
**Rajkumar Rangaraj** 11:08 meh.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 11:09 If we have an RC at the start of January, and a release in mid-January, we'll then have another release two weeks later.
**Rajkumar Rangaraj** 11:16 Yeah, that makes a lot of sense. I think then we can proceed with it, whenever, like, maybe once you are back, or…
**Martin Costello (Raintank, Inc. – Grafana Labs)** 11:22 This week.
**Rajkumar Rangaraj** 11:24 It's fine. Any… anything is fine.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 11:26 What I'll do then is I'll suggest to Piotr, if he hasn't already watched this recording before tomorrow, before I get online tomorrow, suggest that he do… he can do the RC tomorrow for his change.
Yeah. And then we could do 1, 2, 2, Towards the end of next week.
And then not do another release until… unless we have to do a patch release, not do another release until we drop 462.
**Rajkumar Rangaraj** 11:54 Mix it.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 11:59 Cool. I think that was, that was on the agenda. I'm just gonna look at the PR dashboard. There's a… there's, we had a new bunch of contrib… anthropic findings today, so there's a few PRs.
**Rajkumar Rangaraj** 12:14 Yeah.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 12:14 for those.
There's a fee we haven't triaged yet.
**Rajkumar Rangaraj** 12:21 Are you sharing something, or
**Martin Costello (Raintank, Inc. – Grafana Labs)** 12:24 Oh, sorry, I'm not.
**Rajkumar Rangaraj** 12:28 I saw your comment, and, like, like, last night, a bunch of them, like, even I just opened most of them Seems to be a normal bug rather than…
**Martin Costello (Raintank, Inc. – Grafana Labs)** 12:39 Yeah.
We haven't had any that Piotr or I have thought were security yet, but, Robert was questioning one of them.
But the fix is already open, so if he does want to go again in the security route, it's a bit… it's too late to keep it a secret now.
**Rajkumar Rangaraj** 12:59 Okay.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 13:00 Seeing what I've got open in domain repo…
**Rajkumar Rangaraj** 13:07 If you want any peer that needs an immediate attention, I can just look after… After dropping off this SIG, is there anything that you want me to prioritize?
**Martin Costello (Raintank, Inc. – Grafana Labs)** 13:18 hype.
Don't think so right now, those rules draft.
These are external people.
Got it.
**Rajkumar Rangaraj** 13:29 I need to go through all your, OTLP-based changes, like, probably I'll get to this, I know.
I think you have solved the conflicts and everything, Kane, I believe.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 13:45 I think so. I think all the ones I had open in the main repo were closed.
Sorry, if they're not drafts, they're merged.
I think at this point.
And then… This one might be one, this is the… oh no, this is Piotta.
Third, left a comment on that one.
Maybe edit this one.
Oh, no, it's not this one, because you've approved it.
**Rajkumar Rangaraj** 14:15 Yeah, it's all waiting on the… yesterday I scanned through it, most of it were waiting on the merge conflicts or something like that.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 14:23 Yeah, I don't think there's anything… urgent at the moment. There's, there is an open one that isn't urgent, but you might be interested in, that, Where is it?
Oh, yeah. Yeah, Hasamar, commented on it last night. He's like…
**Rajkumar Rangaraj** 14:43 I'll take a look.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 14:44 there's, I had to look at unsafe V2 to try and get the unsafe code out of Geneva.
And I just pulled up a PR that did the changes and then closed it again, because I didn't intend to merge it. But then I asked Claude to extract some of the parts out of it that it had changed to remove unsafe code that was unrelated to unsafe V2.
And… what I didn't do before I went on holiday, but I ran them today, was run the benchmarks to see if there was any differences.
According to Claude's analysis of it, it's all within noise, so it's just whether you want to take the changes at this point or not.
**Rajkumar Rangaraj** 15:23 Okay, I'll take a look at it.
Today, initial.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 15:27 But yeah, otherwise, I don't think there's anything particularly urgent at the moment. I think there's another… let me just check… Just to be safe, I won't do it on the screen, but shared.
And there's 3 more… security advisories we need to look at tomorrow. One's… Kafka, one's one collector, and one's in FluxDB.
**Rajkumar Rangaraj** 15:56 Just opened it. One collector did not have anything this morning.
Yeah, I don't need to open it, like, let me take a look.
Yeah.
Don't know whether…
**Martin Costello (Raintank, Inc. – Grafana Labs)** 16:12 From a skin, it was probably a bug, but I haven't looked at it in detail yet.
**Rajkumar Rangaraj** 16:17 Okay, it's closed. I don't see the uncollectorist there in the code.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 16:21 Hi.
I guess…
**Rajkumar Rangaraj** 16:24 Probably I won't recommend you to open it now. Maybe offline you can speak.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 16:28 Yeah, I'll just slack you the link to it. Yeah.
But yeah, from the title, it looks more like a bug than, A security thing to me.
**Rajkumar Rangaraj** 16:44 Yeah.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 16:48 Cool, I think.
That's everything I'm aware of. Is there anything you wanted to discuss, Raj?
**Rajkumar Rangaraj** 16:53 I have some other question, maybe not related to this one. I heard, like, maintainers got some cloud access, ultra access or something, do you have any…
**Martin Costello (Raintank, Inc. – Grafana Labs)** 17:05 Oh, yes, if you go in the Hotel Maintainer's channel in Slack.
**Rajkumar Rangaraj** 17:12 Yeah.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 17:13 There should be a message in there from maybe a week and a half, two weeks ago, Okay.
if you contact Severin, I think… He'll open a… CNCF Help Desk on your… request on your behalf with Anthropic, and then they can get you a code that you can apply to get 6 months free Ultra access to Claude Code.
**Rajkumar Rangaraj** 17:42 Got it. So I'll try and reach him out. If you could just, if you find it in the chat, if you could help me with the date, that would be helpful.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 17:52 Why? Oh, I…
**Rajkumar Rangaraj** 17:53 I saw it, it's November 11th. It's from Daniel, I see it.
Okay.
Whom should I engage?
**Martin Costello (Raintank, Inc. – Grafana Labs)** 18:03 Should… should… severing his… the personal.
**Rajkumar Rangaraj** 18:05 They're in.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 18:06 To get, the code.
**Rajkumar Rangaraj** 18:08 Okay, I'll, I'll reach him out then.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 18:18 Anything else?
**Rajkumar Rangaraj** 18:20 I think that's all.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 18:23 Okay, cool. Yeah, I mentioned this in Slack as well, I'm not, here next week.
And I think we're in the meeting blackout period then.
If we don't have a SIG the week after.
**Rajkumar Rangaraj** 18:37 Yep.
The peak after that, next week.
Yeah, I'm not available in the last two weeks. Maybe next two weeks, I can send.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 18:50 So, is there…
**Rajkumar Rangaraj** 18:51 16th, do we have a seeker?
**Martin Costello (Raintank, Inc. – Grafana Labs)** 18:52 We might imagine, we might… 15 might be before the moratorium.
So, yeah, I think…
**Rajkumar Rangaraj** 18:59 We can meet.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 19:00 There'll be one more, I think, yeah, one more SIG this year that I can attend.
**Rajkumar Rangaraj** 19:03 Okay, cool then. 15th, we will meet.
**Martin Costello (Raintank, Inc. – Grafana Labs)** 19:06 Cool. Okay, cool. See you soon, Rob.
**Rajkumar Rangaraj** 19:08 Thank you. Thank you. Bye. Bye.
