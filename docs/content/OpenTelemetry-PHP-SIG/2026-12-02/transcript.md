SIG: OpenTelemetry PHP SIG
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Chris Lightfoot-Wild** 01:44 Oof.
**Tobias Bachert** 01:49 Hello?
**Chris Lightfoot-Wild** 01:50 How you doing?
**Tobias Bachert** 01:52 Good, and you?
**Chris Lightfoot-Wild** 01:54 Okay, thank you, yeah.
Hello, bro?
**Brett McBride** 02:06 Hi, Chris. Hey, Tobias.
**Chris Lightfoot-Wild** 02:19 We have terrible lighting here.
Stood right under a spotlight, so…
**Brett McBride** 02:26 Yes.
Yes, you're very bright.
From behind. The top of your head.
**Chris Lightfoot-Wild** 02:33 Terrible positioning.
**Brett McBride** 03:02 Getting closer to working out why my meeting reminder's not firing. Seems to be off by one day.
Which is unhelpful.
It's always time zones.
I think it's correct, so… I don't know, I'll do some testing.
**Chris Lightfoot-Wild** 03:20 It's the classic off-by-one error, wasn't it?
**Brett McBride** 03:22 It's the… it's the unsolvable problem of IT, I think.
Would you like me to drive?
**Chris Lightfoot-Wild** 03:39 Yeah, so I was just waiting… I was wondering if Pawel was rocking up, or… They're gonna stop?
**Brett McBride** 03:45 I would expect him to, but we can start without him anyway.
**Chris Lightfoot-Wild** 03:49 Sure, yeah, if you're happy to do that.
**Brett McBride** 03:53 Do that?
Maybe. Shit.
**Pawel Filipczak** 04:02 Hey guys.
**Brett McBride** 04:03 Hey, Paul, how are you?
**Pawel Filipczak** 04:06 Okay, thank you.
**Brett McBride** 04:09 beef.
**Pawel Filipczak** 04:12 is it going?
**Brett McBride** 04:15 Yeah, I'm going well, thanks.
Just got back from an all-day meeting in town, which was, 5 hours of PowerPoint presentations. Wow. Ugh, just felt like punishment.
I don't know what I did to deserve that, and I was silly enough to go.
So, that's on me.
Alright, shall we get started? This is probably all… all that we're going to have, and I didn't have… I didn't have a lot today. We can see my… my screen with the agenda.
**Chris Lightfoot-Wild** 04:49 Hmm. Yep.
**Brett McBride** 04:50 Great.
So I managed to get myself admin access to our repo, so I could set up, a secret to do… tag on Merge, so, Chris, some of this might be familiar to you. There's a… OpenTelemetry PHP bot, which I think contributes now, and there was already a secret in our, sort of, shared 1Password.
for that. So I've created another secret for that, and added it into OpenTelemetry PHP's… Sort of secrets and settings, so that we can… tag in our… sorry, in our GitSplit repos after… after merging. So that works as… As expected, then that should be the entire, Work… workflow of… Releasing new, new code.
Being a, automated process with, just sort of one… one approval from… from any of us required, in the move. So, I'm excited about that. There's one PR to… to be reviewed to get that done.
Look, the only… the main other thing for me is, we have had some… some new contributors who have been… sort of pretty good and responsive for… for working on… on new issues. So just trying to feed them some work, so I sort of went through my, sort of, plans and picked out some of the… sort of the medium-sized, low-hanging fruit, just to… To get them going while… while we've got some… some eager… eager developers.
That's… that's it for me, apart from any pull requests that you'll have seen through the week.
Does anyone else have anything that they want to talk about?
**Pawel Filipczak** 06:51 So, from my site, I updated the WeaveSpan implementation in the distro to follow up the changes you made last tweaks in extension.
And I will start work on threadstips supporting the distro, so…
**Brett McBride** 07:10 Let's move on.
**Pawel Filipczak** 07:11 for them.
Next, next week.
**Brett McBride** 07:14 Yeah, you said that was going to be quite a big… quite a big job, didn't you?
**Pawel Filipczak** 07:18 Yeah, at least… maybe not a big job, but a struggling job.
So… Be careful, you know, with the…
**Brett McBride** 07:26 Yes. Yes.
**Pawel Filipczak** 07:28 Perfectly, but… yeah.
**Brett McBride** 07:29 Yeah.
I mean, I guess if the test suite passes, that's a good… start.
**Pawel Filipczak** 07:36 Yeah, I… I wish they will pass, and I hope they will be at least.
**Brett McBride** 07:40 Maybe.
**Pawel Filipczak** 07:41 We'll cover everything, so we will see.
**Brett McBride** 07:43 Yes, fun.
**Pawel Filipczak** 07:44 And anyway, we do, you know, end-to-end testing with some Apache, or… Maybe I would try with front-end PHP.
**Brett McBride** 07:58 Excellent.
Yeah. Bruce, I was just having a quick look at, my notifications before the meeting, I see…
**Chris Lightfoot-Wild** 08:07 Sorry about that, yeah. I was gonna mention, apologies.
**Brett McBride** 08:11 No, not at all, not at all. I'm happy to have these strong.
**Chris Lightfoot-Wild** 08:13 Obviously, I got… I got the, Claude Ultra, sort of, trial thing off Severin, so I was just… Playing around with it, so apologies.
So much.
Turned out.
**Brett McBride** 08:25 Happy to have things to review. It's really no… No drama.
Yes, yes, it's good. I've got… well, I haven't switched it on yet, but I have.
Got my, Got my copy as well, on my license. The other thing I was trying to chase up was, Copilot credits. At some point, I just got some for being an open source contributor, but then I received an email today telling me that for some reason, I'm on a CNCF mailing list, Telling me that all CNCF contributors are, sort of, eligible for $500 worth of… co-pilot credits, which I think would be helpful, just because I have… I would like to use it for code reviews.
But I tend to only be able to get one or two code reviews out of whatever credit I currently have, so I was just trying to… I sent a message to Severum just to find out about that, but that could be useful.
For us, so… I would say… send some PRs from Chris. But yes, I've seen those, and I'll… I'll try and get onto them, sort of in the next… Day or so.
**Chris Lightfoot-Wild** 09:45 If you went totally against it and doesn't look alright, I'll continue on, like, obviously just sort of prompting Claude to try and… Clean some stuff up and, you know, rapidly, develop things that would otherwise take quite a long time.
Just one of the PRs was like, you know, said about the SEMCONF, sort of, audit last week for the Laravel stuff.
Obviously, gave it a crack at doing that.
And if, you know, if that seems to… look okay. We could maybe potentially use it elsewhere as well, I suppose.
**Brett McBride** 10:17 Yes, yeah, yeah, I think…
**Chris Lightfoot-Wild** 10:21 But…
**Brett McBride** 10:21 Did we… did I… did I create an issue? What did I do? I thought…
**Chris Lightfoot-Wild** 10:26 The Apostle.
**Brett McBride** 10:27 Really strong hold on, what we should do with… with SEMCOMF, sort of in… in one particular… from the perspective of a project, I might have just planned it and not done anything. But yes, if we can sort of write that down in a way that, you know, we agree on and, Then it should be fairly easy to get.
an AI to… Just apply that.
Apply that rule and test it out.
**Chris Lightfoot-Wild** 11:04 Yeah, I guess I've not done anything in a reusable way yet, so, like, I guess adding them to our cloud skills or whatever, in the repository might be… the better way, right? So we can do that going forward.
Mmm.
**Brett McBride** 11:16 Yes.
Yeah, and that probably possibly belongs in the… in the contrib repo. Yes, and yes, when you do come across things like that, where, you know, it's a standard that is, if not universally applicable, then at least widely applicable, then I think that is worth adding to the agent's instructions.
**Chris Lightfoot-Wild** 11:40 I mean, only from myself personally, I've got, obviously, this trial for 6 months, but I can't imagine wanting to pay for it after that, so that… I'm not trying to back myself too much into a corner or anything that I can't do anything in the future. I think it'd be good to try and get things updated from where they've been a bit stale through lack of time and whatnot, but… not totally dependent on a tool that will be removed, and then we're stuck again, I think. Obviously, you guys might have through work, etc, and I've got… I do have a work cloud, but I can't use it for open source, obviously, so…
**Brett McBride** 12:13 Okay. I'm not sure if I'm allowed to use mine for open source, but no one's told me.
**Chris Lightfoot-Wild** 12:18 You're getting away with it so far?
**Brett McBride** 12:20 Yeah.
**Chris Lightfoot-Wild** 12:23 Yeah.
**Brett McBride** 12:25 Cool.
Tobias, did you have anything that you wanted to… to speak about today?
**Tobias Bachert** 12:31 Nothing from my side.
**Brett McBride** 12:33 Okay. Thank you, though, for the reviews and, sort of, issue comments that you have put in. That'd be… Very helpful.
**Chris Lightfoot-Wild** 12:42 The top one, Brett, where you mentioned about the final PR, what are the secret… No, because…
**Brett McBride** 12:49 They're all
**Chris Lightfoot-Wild** 12:50 Boom.
Yeah, are they within the OpenTelemetry PHP organization, or are they just in OpenTelemetry PH.
**Brett McBride** 12:59 Yeah, look, I can show you. I wonder if it was similar to…
**Chris Lightfoot-Wild** 13:03 How it was done previously, or…
**Brett McBride** 13:06 Look, I'll show you where it is. You can still see my screen.
**Chris Lightfoot-Wild** 13:09 Yeah, yeah, yeah.
**Brett McBride** 13:10 soon.
Make that a bit bigger. Can you read that? Okay.
So I put it in an environment.
And so most of this you can't see without higher level access than you have. So, as… as just myself as a maintainer, I could see almost nothing here.
So we've got a release… Environment?
And it has… So this client ID is the same client ID that you'll be familiar with.
from… On Group's workflows, and the value of this secret is Not the same, but… a PEM generated off that same bot.
**Chris Lightfoot-Wild** 13:56 Yep.
**Brett McBride** 13:57 So… so, yes, so it's not visible.
Outside of being an administrator.
Which, once I test this works and I surrender my administrator access, I won't be able to see it.
**Chris Lightfoot-Wild** 14:15 Cool, yeah, that makes sense. I think on the other one, the secrets are just under the workflows.
In concert with Think.
Looks slightly different, are you gonna…
**Brett McBride** 14:28 Beautiful.
**Chris Lightfoot-Wild** 14:29 with you, sorry.
**Brett McBride** 14:29 I would call.
Sorry, what are we looking at?
**Chris Lightfoot-Wild** 14:33 If you look at… if you were to look at Contrip.
**Brett McBride** 14:36 Yeah.
**Chris Lightfoot-Wild** 14:37 the secrets and variables section, rather than this environments bit.
**Brett McBride** 14:41 I'll probably get my neck.
Yeah, I don't have access here.
**Chris Lightfoot-Wild** 14:45 There's another bottom left, on the security, secrets and variables.
**Brett McBride** 14:49 Oh, it's just in there, is it?
**Chris Lightfoot-Wild** 14:50 And actions…
**Brett McBride** 14:54 Oh, yeah.
**Chris Lightfoot-Wild** 14:55 Yeah, so that's… that's where it was added before. Then there was some old ones for the old hotel bot, PHP bot.
**Brett McBride** 15:03 Yep.
**Chris Lightfoot-Wild** 15:04 But I didn't know if we could remove it.
What was that, sorry?
**Brett McBride** 15:08 Is that the git split token?
**Chris Lightfoot-Wild** 15:11 Well, there was some of the original, yeah.
**Brett McBride** 15:14 Without…
**Chris Lightfoot-Wild** 15:15 Then the original bot user.
**Brett McBride** 15:16 Yes.
**Chris Lightfoot-Wild** 15:17 that we didn't have access to, I think it was probably Tidal?
**Brett McBride** 15:21 Yep.
**Chris Lightfoot-Wild** 15:22 But obviously, radio silence for a while, and we didn't… So that's why I just made the new one.
**Brett McBride** 15:29 I… don't know anything about that bot either. I hope it's not being used.
**Chris Lightfoot-Wild** 15:36 Yeah, I mean, should we… are we looking to be able to try and remove it? Because I guess… If we don't know who's got access and how it could potentially… like, in the world of, like, zero-day exploits and stuff like that, it seems to be… Risk.
**Brett McBride** 15:53 Is it even… is it even referenced anywhere? I mean, my first guess would be, let's just mangle a variable name or something so it doesn't work.
And then… See if anything breaks, do the scream test.
**Chris Lightfoot-Wild** 16:06 It was in… at one point, it was in core, in the Git Split stuff there. I don't know if you've recently changed it or not.
**Brett McBride** 16:12 It's been a…
**Chris Lightfoot-Wild** 16:13 And then.
**Brett McBride** 16:13 I haven't changed it, no.
Yeah.
**Chris Lightfoot-Wild** 16:18 Because we could obviously just then, yeah, fix it the new way to…
**Brett McBride** 16:23 Yeah. So, you know, I've never looked in this secrets and variables thing, though.
Doppler token, huh.
**Chris Lightfoot-Wild** 16:34 We're not those.
**Brett McBride** 16:35 Pretty good.
Doppler is a… Like, a secret storage.
thing, I think. So that's the thing we were trying to unlock.
a few months ago with Bob, and we discovered that we had access, but it was being paid for by Title's private.
credit card, and he hadn't paid the bills, and it was just locked.
**Chris Lightfoot-Wild** 17:02 Okay.
**Brett McBride** 17:02 We just thought, I think that was the point at which we decided, let's just create a new bot.
**Chris Lightfoot-Wild** 17:09 Okay.
Yeah, that get split token one is used, I think, in the workflows, and the…
**Brett McBride** 17:18 Yes.
Yes.
**Chris Lightfoot-Wild** 17:20 Probably then the old bot account, I think, isn't it?
**Brett McBride** 17:25 Yeah, it probably is. So it's on my list to stop using that, and use this bot.
**Chris Lightfoot-Wild** 17:31 Mostly.
**Brett McBride** 17:31 account, the OpenTelemetry PHP one, at some point.
It's, yes, it's on my to-do list, it is actually written down somewhere, but yes, agreed that we probably need to rotate that, especially because it's a 4-year-old.
Secret.
**Chris Lightfoot-Wild** 17:50 Cool.
Well, we're on a similar subject, at least in my head. Hi, I see we've got another person join us. Hi.
V-ish.
**Brett McBride** 18:01 Vishnav.
**Vaishnav Verma** 18:03 Welcome.
**Chris Lightfoot-Wild** 18:08 Sorry, what was I saying there? Yeah, I'd seen there was a PR from the automation, Emeritus bot.
Indeed.
**Brett McBride** 18:18 Mmm.
**Chris Lightfoot-Wild** 18:20 Obviously.
**Brett McBride** 18:21 Yes.
**Chris Lightfoot-Wild** 18:21 Not seen Sergei for a little bit, unfortunately, so, In a similar vein, I guess we expect one in future from, that bot for Bob.
**Brett McBride** 18:30 Yes.
**Chris Lightfoot-Wild** 18:30 in Packagist, Bob's list is still… Is the intent, obviously, to… remove them as part of that, under the Emeritus thing.
**Brett McBride** 18:41 Yay!
Yes.
**Chris Lightfoot-Wild** 18:43 Not saying… you know, not bothered either way. Again, it's just the security thing, if… I think, should we be doing that to keep the ecosystem sort of cleaner?
**Brett McBride** 18:53 Yes.
Yes, we should.
Yes, so PackagesNow has the API to let me do that, so, I think I've even… Yep, so… I mean, I've not…
**Chris Lightfoot-Wild** 19:07 I've not done anything with it either, I could obviously look at it, too, so…
**Brett McBride** 19:11 Oh, beautiful.
**Chris Lightfoot-Wild** 19:13 Doing all the groundwork already.
Oh, yeah.
**Brett McBride** 19:17 with opened a tree PHP.
Do we call that a… do we call that a bot account, or just… just an account?
**Chris Lightfoot-Wild** 19:27 Well, it's still just a regular account, isn't it? It's just, it's… the secrets for it are in, like, the shared 1Password, and it is used in the workflow.
We've got the original hotel bot as well, which, again, is not within our control, so it's probably… Worth moving.
**Brett McBride** 19:44 Yeah.
**Chris Lightfoot-Wild** 19:45 as well as…
**Brett McBride** 19:45 It's safest to just remove that Because we… I don't think we're going to be able to get access to it.
**Chris Lightfoot-Wild** 19:57 I don't think we need it if we can replace it, do we? We just… now you've given that API.
**Brett McBride** 20:01 Mmm.
**Chris Lightfoot-Wild** 20:01 Same level of access, but we've got this other grey area of an account where we don't know who's got it, if anyone.
**Brett McBride** 20:10 I think it's called OTLPHP Bot, but I'll know what it means.
Yes. Alright, well, I will attempt to do that, probably after this meeting, then.
That should be a fairly, fairly quick one.
**Chris Lightfoot-Wild** 20:22 Cool, thanks. And the other bit that, just came to mind, then, the, security advisory PR, sorry, I'd seen… Pawel and your, requests, comments on there, so… Don't know if I had time to overlook those, but… That was one that was, I guess, in the… in the review list as well.
**Brett McBride** 20:43 Yes. Yes, it is. And just let me know if you need any… any help with that.
**Chris Lightfoot-Wild** 20:50 Well, I guess, I don't know, I don't know what actually happens with it.
Like, if you review it, and we just merge it, does it then appear in the main… Because obviously it's in some sort of private fork at the moment, and… I don't know what the flow is, like, I guess we'll probably want to do your tag release thing pretty quickly after publishing.
**Brett McBride** 21:08 Yeah, that's right.
Yes, yeah, yeah, we just… we just do it quickly. And that's… so I did one of these a couple of weeks ago, and I had the assistance of, sort of one of the core or the security team. Yeah, it was literally just a matter of… Merge it, and just get it out quickly, and just keep that, sort of, time period, small.
So…
**Chris Lightfoot-Wild** 21:34 Are you okay in doing that as well? Sorry, not… I'm not trying to pile onto your plate, but obviously I don't want to open it up and get it wrong, kind of thing, if… If you've got familiarity…
**Brett McBride** 21:43 Absolutely. Well, yeah, if someone can review my PR, then, well, actually, I'd like to do a test before… Beforehand. I mean, it's still… it's still quite doable.
Manually to tag it. But yes, I'd like to do a test run of the full release, and then… This would be a good one to… to… to… Test.
Then it should be a good way to get it out quickly, so we can just sync up at… At a time when we're both awake and working.
**Chris Lightfoot-Wild** 22:17 Cool.
Yeah, thank you.
**Brett McBride** 22:25 Vishnav, welcome.
**Vaishnav Verma** 22:28 Yeah. Hello.
**Brett McBride** 22:30 Hey, are you just… are you just listening in, or did you want to… did you want to contribute?
**Vaishnav Verma** 22:34 selling.
**Brett McBride** 22:35 To our meeting today?
**Vaishnav Verma** 22:36 Yeah, I will be contributing to, like, OpenTelemetry contributes.
I was contributing, but I was also looking to, some other places to contribute, and I found, like.
Meetings that's going on, so I just… figuring out that, like, I'm looking out for to go, like, where to start in this.
Project.
Where to start, ultimately, is power.
again?
**Brett McBride** 23:06 Yeah, absolutely. So, also remember that we… or…
**Vaishnav Verma** 23:10 the homework.
**Brett McBride** 23:11 just be aware that we have a, a Slack channel where you can sort of talk to us offline.
Yeah, so there are a number of, sort of.
requests or issues that are tagged with, you know, good for a first timer. If you… if you just want something nice and easy.
**Vaishnav Verma** 23:31 To get, to get started with. And for your meeting agenda, can I, like, look at that, some issue and, try to… From the agenda.
**Brett McBride** 23:48 Sorry, you're breaking up a little bit. What can…
**Vaishnav Verma** 23:51 For the meeting agenda? Yeah, could I just pick the meeting agenda issue and work on that? If there is any empty issue that you need to assign to someone, you can just tell me what to look right now.
**Brett McBride** 24:07 Okay, look, I'd prefer you go and find some issues. We'll start with one, if you haven't contributed anything, and if you just comment on it, please assign to me.
I or one of us would see it.
You already have one.
**Vaishnav Verma** 24:22 Yeah, I contributed some issues.
**Brett McBride** 24:25 Oh, okay. Yep. In that case, just pick.
**Vaishnav Verma** 24:28 Magnet.
**Brett McBride** 24:28 Yeah, just continue that way.
**Vaishnav Verma** 24:31 Pickle.
**Brett McBride** 24:32 one that you like, and ask for it, and we will assign it to you. It's yours, you're welcome to them.
**Vaishnav Verma** 24:38 Okay. Thanks.
**Brett McBride** 24:42 Pleasure.
Does anyone else have anything for today's meeting, or shall we wind up?
**Chris Lightfoot-Wild** 24:52 I guess only on that similar note, in the past, Bob had started, like, a project backlog. Don't know, obviously, if that's something we wanted to carry forward or not. That might be something to… Consider.
It's just obviously an extra thing to maintain, though.
M.
But… can be useful if we're getting a lot of requests.
And give it any kind of indication of a prioritized, sort of, workflow.
**Brett McBride** 25:21 Yes, yes, I always forget about that, and I'm not enthusiastic about maintaining it myself, either.
**Chris Lightfoot-Wild** 25:27 I think we were collectively the same before as well, when you were,
**Brett McBride** 25:30 Yay.
**Chris Lightfoot-Wild** 25:30 Only…
**Brett McBride** 25:32 Yes.
I see…
**Chris Lightfoot-Wild** 25:34 I thought it would, sunset that, then.
**Brett McBride** 25:39 Yeah.
Yeah, I… I think so.
I think so. I've… I can't think of a time when we've ever used it properly, and… Consistently.
Yeah, I'm… I'd probably be… I think I'd just prefer that it wasn't there. I don't… if we're not going to use it properly, I'd prefer to not have it.
No, it…
**Chris Lightfoot-Wild** 26:06 I don't want to be too much lightwork.
**Brett McBride** 26:07 Yeah, we've got, we've got issue filters, we've got, you know.
help wanted, good for first contributors, etc, which I think is a good way for people to find things. And I… yeah, I don't think that the swim lanes add a lot of… value. And they're not accurate. Like, they don't… they don't relate to… There's nothing you can do in an issue or a pull request that… Sort of move something along the swim lane, so that all seems quite manual.
**Chris Lightfoot-Wild** 26:40 That works for me.
As in to get rid of it, yeah.
**Brett McBride** 26:44 Yeah.
What's it even called? The board.
**Chris Lightfoot-Wild** 26:52 Prioritize.
**Brett McBride** 26:53 Project law.
**Chris Lightfoot-Wild** 26:55 Yeah, the oldest one.
**Brett McBride** 26:58 I'd say yes, enthusiastically. Yep, sorry, Bob.
**Chris Lightfoot-Wild** 27:07 No, I mean, we tried it. We just tried it a little bit, didn't we?
**Brett McBride** 27:10 Yeah.
**Chris Lightfoot-Wild** 27:11 Quite long.
**Brett McBride** 27:12 Bye.
Yeah, if we had some sort of project coordinator.
Who… who… who wanted to do that, but we've never had any… anybody like that, so, Yeah, I'm not hearing any volunteers.
In our meeting.
**Chris Lightfoot-Wild** 27:27 I'm gonna die.
**Brett McBride** 27:27 Don't blame you, so… Alright, I'll take care of that.
**Chris Lightfoot-Wild** 27:38 Awesome.
**Brett McBride** 27:38 Excellent.
Alright.
Sounds like we're done, so… Very happy to call it. Thank you for your time and your attendance, and… Hope to see some of you next week.
**Chris Lightfoot-Wild** 27:50 Thanks very much.
See you later.
**Brett McBride** 27:52 Okay.
Bye-bye.
**Tobias Bachert** 27:54 Right?
**Vaishnav Verma** 27:56 you'd like.
