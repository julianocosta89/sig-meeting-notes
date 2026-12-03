SIG: OpenTelemetry .Net Auto Instrumentation SIG
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Piotr Kiełkowicz (Splunk Inc.)** 05:40 Hi, guys.
**Zach Montoya** 05:45 Hello.
**Piotr Kiełkowicz (Splunk Inc.)** 05:48 Can your drive Meetings today, Zach, or not?
That's reading.
**Zach Montoya** 05:54 I prefer not to.
**Piotr Kiełkowicz (Splunk Inc.)** 05:59 Okay.
**Zach Montoya** 05:59 I, I was out all last week, so I kind of missed a lot of things.
Still catching up.
**Piotr Kiełkowicz (Splunk Inc.)** 06:07 Preparing myself to do this.
I'm sure the school… Okay, so… let's start… Maybe we have, kind of.
New member? Mikas? Sorry, I'm not sure if I pronounced it correctly. Hey, Mikas, do you have a name?
**Miqueas Herrera** 06:48 Yeah, Miqueas.
**Piotr Kiełkowicz (Splunk Inc.)** 06:49 MKS, sorry.
**Miqueas Herrera** 06:50 Hit you guys, yeah.
So…
**Piotr Kiełkowicz (Splunk Inc.)** 06:54 Do you have any specific topic for us, or…
**Miqueas Herrera** 06:58 So I did, I did, create an issue, the plugin API to expose it, but it looks like, Matt said that we're opening up a PR, so I'm assuming that we'll have a discussion whenever I open up the PR there.
**Piotr Kiełkowicz (Splunk Inc.)** 07:13 This one.
**Miqueas Herrera** 07:16 Yeah, Issue 5705.
Yeah, exactly.
So, I'll probably just open up a repair, a PR, and then, if anything, we'll probably have an open discussion about it, the next SIG meeting. I just kind of wanted to join and, get a feel for it. You know, it's my first SIG meeting.
Period and all that stuff, so just, you know, thinking to get in touch with you guys, and since I'll probably be one of the main maintainers in the .NET repo for our SDK there, I'll probably be in contact with you guys a lot, so…
**Piotr Kiełkowicz (Splunk Inc.)** 07:48 Great.
Looking for your contributions here.
**Zach Montoya** 07:52 Yeah, glad to have, your involvement and, you know, get some additional real-life usage so we can make this better.
**Alexey Pukhov** 08:01 Welcome on board!
**Miqueas Herrera** 08:04 Thank you, thank you.
**Piotr Kiełkowicz (Splunk Inc.)** 08:06 One comment related to plugin API, I'm not sure if you read it, It is shipped in the stable packages.
But we are treated, kind of, as a heavily unstable, and… You can expect breaking changes from release to release.
**Miqueas Herrera** 08:25 Gotcha.
**Piotr Kiełkowicz (Splunk Inc.)** 08:26 It is… heavily tied to… to the particular release version.
**Miqueas Herrera** 08:33 Gotcha, okay, I guess we'll… once we, We could probably talk about that a little bit more next month, not next month, next week. My, mine has been kind of pulled away from this. I opened it a couple weeks ago, so I haven't really looked at it too much, so it'd take a second for me to revamp my memory.
**Piotr Kiełkowicz (Splunk Inc.)** 08:57 So, I think we can go to the, let's say, standard stuff.
We have… One Renovate issue.
The good stuff, you… I've made, kind of, huge clean-up in the… Renovate configurations, and we should have less, noisy PRs, which we were never able to merge.
Wow. So now… After the cleanup, I do not see anything, I just need to just skip and… Or close, or ignore. So, everything should be… should be verdict right now.
And we can go through other stuff.
So… there is a request to document cell environmental variable.
**Zach Montoya** 10:23 Interesting.
SDK… Is this something that the SDK should do, with parsing that… M variable, and applying it.
**Piotr Kiełkowicz (Splunk Inc.)** 10:32 I think it is applying, but if I read correctly, the default is not the OpenTelemetry standard.
That's it.
Need to double-check this.
**Zach Montoya** 10:56 Okay.
**Piotr Kiełkowicz (Splunk Inc.)** 11:14 this… the issue and the PR occurs while we were working… while Petar was working on Siri lock.
And he detected that some issues occurs also on other blog bridges?
And it is one of them. I didn't have time to look into… Details, but, I suppose, based on, kind of, just scheming, it looks valid.
**Zach Montoya** 11:47 Yep.
**Piotr Kiełkowicz (Splunk Inc.)** 11:54 So, if we're speaking about the serialog, serialog natively from some version. Natively, propagate context, trace context, and span… trace and span ID to the… let's say, serial log properties.
And, but kind of couple… Are there… versions.
Lack of this support, so this draft should cover this… the missing, functionalities.
It is kind of our typical, scenario we provide for Log4Net, and, I forgot the second one. Nevermind.
Hmm… I'm pretty sure this… that this peer is ready to merge. Mata was prepared, Extend hours, continuous integration stuff, and native codes.
Test will be executed also on Linux and macOS, finally.
**Zach Montoya** 13:12 Cool, I can take a look as well, but…
**Piotr Kiełkowicz (Splunk Inc.)** 13:14 Right.
**Zach Montoya** 13:15 That dog's fine.
**Piotr Kiełkowicz (Splunk Inc.)** 13:16 If you are fine, please, please merge, otherwise I will probably merge tomorrow morning, our time.
**Zach Montoya** 13:22 Okay.
**Piotr Kiełkowicz (Splunk Inc.)** 13:27 Whoa.
Hmm… Matayush, are you with us, or no? No.
So, Mateus finds that if the yarn is not well formatted.
It can crash whole process, and he's working… To be more user-friendly, and kind of… Gracefully informed that something went wrong while parsing the… Yammer.
He mentioned on the internal meeting that code is more or less finished, but he would like to simplify a couple things, so… No rush with reviews.
It is related to file-based configuration, as I see Evgeny.
Left kind of a couple comments, but no response so far from the contributor.
And I do not recall this listening, to be honest.
Need to wait for the… for the contributor.
Hmm… This one is related to improving our, startup hook, and avoid, kind of crashing when… other profilers are used, but Igor would like to provide other way to…
**Igor Kiselev** 15:16 You'll do the seek.
**Piotr Kiełkowicz (Splunk Inc.)** 15:18 to serve it. Cool.
Yeah, this one's still waiting for review. I've started… Just skim through it, and if you have time.
Feel free to pick it up.
It is waiting almost 3 weeks for good review.
I have some doubts. I have some doubts if it's, really want to disable… I don't that… Always for… for these cases.
Give me a second.
If… always, if this… If it is using Entity Framework 6, I have doubts.
But I don't have proof that it is… It is really needed to change.
**Zach Montoya** 16:21 Interesting. Okay. Yeah, I can take a look at that.
**Piotr Kiełkowicz (Splunk Inc.)** 16:25 Cool.
And it is kind of a pet project for… from Robert.
He would like to instrument process.
To propagate context for, let's say, short-living, External process executed, from… from .NET, or short-living .NET processes to executives from other… technologies.
it is, well defined now on the OpenTelemetry specification.
**Zach Montoya** 17:07 Did that reach, stable? The, environment variables as…
**Piotr Kiełkowicz (Splunk Inc.)** 17:13 I think so.
**Zach Montoya** 17:13 Okay.
**Piotr Kiełkowicz (Splunk Inc.)** 17:15 Yes, and I think there's cap… For user, it's one question.
Typically, the fast path for… Bytecode Instrumentation allows only 9 arguments, as I remember.
**Zach Montoya** 17:34 Yeah, I mean, that's just an artificial constraint. We didn't see any other cases where we needed more,
**Piotr Kiełkowicz (Splunk Inc.)** 17:40 Okay, s… So, if you can put a comment that's extending this about one more argument is fine, it will be great.
**Zach Montoya** 17:48 Yeah, yeah. Okay.
**Piotr Kiełkowicz (Splunk Inc.)** 17:58 Hmm… This is the main serialog PR, related to, really, for the bridge part, it sends, serial logs, to… through our, OpTLP infrastructure.
So, it is also ready to review.
**Zach Montoya** 18:25 Wow, we've got a lot of activity in November.
**Piotr Kiełkowicz (Splunk Inc.)** 18:29 Yes, the cure!
**Zach Montoya** 18:32 That's great, actually, but… so much more activity than I'm used to.
**Piotr Kiełkowicz (Splunk Inc.)** 18:36 It is great, but Q for… blah, let's say.
hip of the PRs to review is long for me.
Kafka traces… I'm not sure what happened here, the… the outer stopped responding. We can consider resurrecting this PR ourselves, or closing it, and… opening in the future. I don't have any preferences, to be honest.
I think it will be better to wait until the messaging step is fully stabilized.
But if you have time to review it now, it is also fine.
I'm pretty sure the semantic conventions is not ready for this PR yet. Or yet? Or it is?
It is.
So it also needs additional review. I don't know nothing about… I don't remember nothing about this PR, to be… to be honest.
It is related to new semantic conventions on… for the rabbit… for the machine stuff.
And… One more for Kafka, so if you look into one, you should look… check also the second one.
Yep.
And I think we have here, kind of, general agreement to MERS.
this PR.
I'm not sure.
**Zach Montoya** 20:50 Yeah, I should see if my concerns are addressed.
But, yeah.
**Piotr Kiełkowicz (Splunk Inc.)** 20:55 Yeah, I have some concerts, but… If it is… if it improves stuff, we can have trustees, probably.
So, I will try to review and finally merge it.
Other arm drafts, so I will skip it for today.
And, again, a lot of new issues.
The log for net and log can duplicate exception type and exception message and exception structures attributes while converting native… blocks to… to iLogger, and this issue should cover this better with Agreed to… to fix it.
I think we can put it into, 22.
Or, let's do it another way.
I've released today morning, RC version of 122.
for Core SDK.
packages.
there is kind of small breaking change, and we have a plan to make the savories before 15 December.
And I think we should, as a follow-up, release… Also, OpenTelemetry out of Instrumentation.
So, we do not have, kind of, a lot of time before this, so, I would like to add one additional milestone, and I think it would be good to Put all… all this stuff to the next plus one version.
**Zach Montoya** 23:36 Yep, that sounds good.
**Piotr Kiełkowicz (Splunk Inc.)** 23:40 Locations… modes things… This one we have discussed earlier, I think, as a PR, so putting into the same milestone.
This one also was discussed, so put a link into the… Correct.
version… I will put into the same release.
**Miqueas Herrera** 25:47 Yeah, I would assume so. I don't think it'll be too long, because it looks like Matt already took a look at the POC that I had, so I think that it already agrees on the shape and everything, so…
**Piotr Kiełkowicz (Splunk Inc.)** 25:58 Sure, if we will kind of able to include into earlier release, it is fine, but I will not block on this.
**Miqueas Herrera** 26:06 Yeah, sounds good.
**Piotr Kiełkowicz (Splunk Inc.)** 26:19 Zach, this one?
**Zach Montoya** 26:22 Yes, I think we have… Where did this show up?
**Piotr Kiełkowicz (Splunk Inc.)** 26:30 It was related to this stuff.
**Zach Montoya** 26:33 Okay.
**Piotr Kiełkowicz (Splunk Inc.)** 26:34 typing methods.
**Zach Montoya** 26:35 Yeah, I can, I can do that. I should be able to get that in for this release.
Let's add that to committed.
**Piotr Kiełkowicz (Splunk Inc.)** 26:43 it is kind of cherry-picked from Datadog stuff, or…
**Zach Montoya** 26:47 I think, yeah, I think we should be able to cherry-pick it from, from Datadog.
And if so, I mean, that would have been tested pretty… pretty extensively, so…
**Piotr Kiełkowicz (Splunk Inc.)** 26:59 121 or 122?
**Zach Montoya** 27:02 122?
**Piotr Kiełkowicz (Splunk Inc.)** 27:21 So… This one?
Late January.
Microsoft drop support for .NET Framework 4.62.
And we need to decide what to do with this. I think SDK have planned to drop its in the… in January… am I correct, Raj?
**Rajkumar Rangaraj** 27:50 Sorry if you hunter.
Yes, that is correct.
**Piotr Kiełkowicz (Splunk Inc.)** 27:54 So, I will put it into this one, also.
Do you know what's about .NET 4.7 and 471? It is also end of life, or…
**Rajkumar Rangaraj** 28:07 Mmm, have to check on that.
Let's bring up… let's see the .NET framework lifecycle, end of lifecycle.
**Piotr Kiełkowicz (Splunk Inc.)** 28:18 seats…
**Chris Ventura (New Relic, Inc.)** 28:20 I haven't seen it officially called out as EOLing.
They still left no assigned dates.
**Igor Kiselev** 28:29 as I understand, all of them are, system-level support operation systems, but as I… there is no operation system that still support that included it. So, despite, strange.
**Rajkumar Rangaraj** 28:47 Yeah, only 462 goes out, and everything else stays in. The reason is the 472471 are all tried with the… directly with the operating system. So until that operating system is supported, it's going to stay there.
**Piotr Kiełkowicz (Splunk Inc.)** 29:01 I think…
**Igor Kiselev** 29:02 Traditional.
**Piotr Kiełkowicz (Splunk Inc.)** 29:03 There is no systems, so I'm… I'm asking about this specifically.
These two versions.
In general, it will be great to have, kind of.
Recommendations from the Microsoft .NET Framework team.
if you cut.
**Rajkumar Rangaraj** 29:24 fantastic.
**Piotr Kiełkowicz (Splunk Inc.)** 29:25 internally.
**Rajkumar Rangaraj** 29:27 I will check with you, Bertrand, I will update you through Slack, I'll reach out to them. I, myself, don't know, I don't want to give a false date here, so I'll check with them and update you.
**Piotr Kiełkowicz (Splunk Inc.)** 29:38 Okay, thank you.
**Rajkumar Rangaraj** 29:39 And the next thing we can discuss has with them.
**Piotr Kiełkowicz (Splunk Inc.)** 29:49 It is related to the same stuff, we should be able to upgrade NuGet versioning package.
We have discussed during the PR reviews.
I think we can put it also in 122.
No rush with fixes.
Teftikar, do you want to work on this, or… Not so much.
**eftiquar** 31:09 Okay, I'll… I'll assess the magnitude of the work involved.
Can't assign it to me.
**Piotr Kiełkowicz (Splunk Inc.)** 31:20 I'm not sure if it's… is possible. You are still not open till… you are still not open till I'm at, remember.
**eftiquar** 31:31 Oh.
What needs to be done to make one?
**Piotr Kiełkowicz (Splunk Inc.)** 31:38 You need two sponsors, one from two different companies, and open the PR… open the issue in the, OpenTelemetry Community Repository. I will send you the link later.
**Chris Ventura (New Relic, Inc.)** 31:52 Yeah, you can tag me, eftikar.
**eftiquar** 31:55 Thank you.
**Piotr Kiełkowicz (Splunk Inc.)** 31:57 So, me also, so you have to sponsor, so…
**eftiquar** 32:02 Okay, so there's a procedure, he'll send me the link.
**Piotr Kiełkowicz (Splunk Inc.)** 32:05 Yes, there is that procedure.
**eftiquar** 32:08 Okay. Thank you.
**Piotr Kiełkowicz (Splunk Inc.)** 32:10 I will show you the… if you are not aware, because we have kind of more… New people here, so… you need to create just the issue.
Based on this template.
No, sorry, not GC… this one.
**eftiquar** 32:33 Membership first.
**Zach Montoya** 32:50 Oh yeah, this one, ended up merging into Data.Repo, so I can port that.
Should be able to get that done pretty quickly.
**Piotr Kiełkowicz (Splunk Inc.)** 33:00 This release, or no?
**Zach Montoya** 33:02 I can… yeah, let's target this release. The one thing that this does do, though, is… Which… we haven't really followed up on the Datadog side. This basically means that if we have a null ref that results from having a… So, so this has to do with the duck typing, so, like, if we have a source object, and then we create our proxy so that we don't, so we can just access the fields, if that source object is null, previously we would throw a null ref on, trying to… Creates the… the type.
But now what happens is we can create the type successfully with Acknowledging that the inner object is null, but then whenever you go to access it is when you hit the null ref, so probably a little bit more expected behavior, but, it still means that, you know, you could still hit the same issue, it's just it changes the location at which it happens. So I think that's probably better for us anyways, because, like, we should be checking, whenever we're doing the accesses. So this just prevents, like, accidentally, like.
when we're building the infrastructure and the type for it. So, just want to acknowledge that. That'd be, like, the result of this change.
**Piotr Kiełkowicz (Splunk Inc.)** 34:23 Cool.
Sensor is unable to meet.
Yeah, it is kind of AI.
issue. I'm not sure if we really need to do anything with this right now.
I'm considered putting it to VNEXT.
**Zach Montoya** 34:48 Yeah, I don't see a strong need.
**Piotr Kiełkowicz (Splunk Inc.)** 35:04 I think it also needs some kind of advice from… from you, Zach. I'm not sure if you have…
**Zach Montoya** 35:11 Yeah, nothing yet. I would recommend… we don't have any usage of this right now anyway, so a fix wouldn't improve anything, but I would recommend just waiting until we have it switched on the Datadog side, which, I've been told that some of my colleagues are working on that, so… Just a matter of time.
**Piotr Kiełkowicz (Splunk Inc.)** 35:30 So, I will keep it, without Maison to review.
Next time, probably.
**Zach Montoya** 35:36 Okay.
**Igor Kiselev** 35:37 By the way, quick research on, on the goal of, Microsoft Operation System shows that at least declared So, after January, 12, all operation systems would be, either out of support, all would be in, extended security updates.
But extended security updates would end only in 2030.
So, once again, I don't know what it means for us.
**Piotr Kiełkowicz (Splunk Inc.)** 36:12 Okay.
**Igor Kiselev** 36:15 plus some pressure system, Windows Server 2016. Yes.
Technically.
includes .NET Framework or C, or 7.
Whoa.
**Piotr Kiełkowicz (Splunk Inc.)** 36:29 Can you share the link with me in private channel?
**Igor Kiselev** 36:32 Yes, yes, I'll share my finding.
**Piotr Kiełkowicz (Splunk Inc.)** 36:35 Thank you.
And plugged in API, it was already discussed.
No new discussions?
iPhone 115.
This one should land on our board.
Do you want to make any updates here, or we are good right now?
**Zach Montoya** 37:44 Thought we added a bunch in progress.
Did that not get reflected?
**Piotr Kiełkowicz (Splunk Inc.)** 37:50 You'd have status… Yes, it is not reflected yet, sorry.
**Zach Montoya** 37:57 Yeah, well, I mean, we added a bunch, like, when you assign the issues, you assign the status, and those look correct to me, with some of them in progress and some of them committed, so I don't think we need to fret about the project board at the moment.
**Piotr Kiełkowicz (Splunk Inc.)** 38:11 I think we need to check tomorrow, or… So, and it should be fixed. The milestone, the issue, I've… filter I used also was not refreshed when I added to the correct milestones, and… still displays them on the non-ison, let's… It's like you… Once again, yeah. It is not processed. No milestone, and it is displayed here.
**Zach Montoya** 38:41 Cool.
eventual consistency, I guess.
**Piotr Kiełkowicz (Splunk Inc.)** 38:46 Yes.
That's all I think.
**Miqueas Herrera** 39:03 Cool, thank you.
**eftiquar** 39:04 Thank you.
**Miqueas Herrera** 39:05 You guys…
**Piotr Kiełkowicz (Splunk Inc.)** 39:06 True.
**Rajkumar Rangaraj** 39:06 Thank you.
**Zach Montoya** 39:08 See ya.
**Alexey Pukhov** 39:09 Thank you.
