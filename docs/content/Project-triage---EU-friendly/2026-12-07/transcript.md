SIG: Project triage - EU-friendly
Date: 2026-12-07
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Dan Gomez Blanco** 02:27 Hey, Severin.
**Severin Neumann (Bronto)** 02:27 So… So, how are you doing?
**Dan Gomez Blanco** 02:33 Good. Good. I was just having a look at the… And the licensing… thing of, EVP… the EVP… Oh, yeah.
**Severin Neumann (Bronto)** 02:43 Oh yeah, oh yeah, that's… it's a piggy.
**Dan Gomez Blanco** 02:48 It's okay, I think… I didn't know that we had a… that there was a blanket… apparently there is a blanket, exception.
**Severin Neumann (Bronto)** 02:55 Okay.
**Dan Gomez Blanco** 02:56 in kernel eBPF programs.
To have GPL.
**Severin Neumann (Bronto)** 03:01 Okay. Okay.
Boy, Don.
**Dan Gomez Blanco** 03:03 doesn't cover is that what happens if you've got a goal program that compiles those C… that C code into the goal binary.
**Severin Neumann (Bronto)** 03:13 Okay.
**Dan Gomez Blanco** 03:13 Apache license, right? So that's what I'm asking in the… in the service ticket, is… yeah.
**Severin Neumann (Bronto)** 03:20 I hope legal is responsive for you, like, with the darts thing, I'm still waiting, so…
**Dan Gomez Blanco** 03:25 Yeah.
Might need to ping them again, yeah.
Cool. I've not done this in a while,
**Severin Neumann (Bronto)** 03:32 Yeah, no worries. No worries, I can… I can open. Like, I mean, we… we basically do it the same way, like, I think when we… before you were not re-elected a year ago, I think… we did it very similar to how we do it right now, right? So, we just go through that list, and then we go through the follow-ups, and then that's it, so… Let me… there's the bookmarks.
GitHub issues… let me, let me, let me, let me, let me share that with you.
Can you see that?
**Dan Gomez Blanco** 04:09 Yep.
**Severin Neumann (Bronto)** 04:10 Yeah, position of a lot right now. I think the follow-up is maybe a few more.
So what I can do, I can open all of them at once, and then we can quickly go over them.
And at the end, it's really like, we really try to focus on triaging them, right? Not on, like, oh, let's talk about them more like.
**Dan Gomez Blanco** 04:29 Yeah.
**Severin Neumann (Bronto)** 04:30 is this accepted or not, like, something like that that David created.
It's, is most likely, yeah.
**Dan Gomez Blanco** 04:38 Yeah, so there's one, for example.
Seems to be already a CAG issue, right?
**Severin Neumann (Bronto)** 04:45 So, yeah, it's sampling, right? So this is, CAIC issue… And I think they even have… oh yeah, they have it on their dashboard already, so… Done.
clarify a dictionary is also a sick issue. It's just… It's the same, right? I mean, it's,
**Dan Gomez Blanco** 05:05 Yeah, it looks like… it looks like David's been tagging people. Yeah.
**Severin Neumann (Bronto)** 05:10 another sampling.
Second SKU… None of that. Oh, that makes it easy.
Methodist.
**Dan Gomez Blanco** 05:21 been…
**Severin Neumann (Bronto)** 05:22 Yeah, okay.
**Dan Gomez Blanco** 05:27 So if we tag things with SIG issue, then they don't show up again, right, in the report, in the… In the Queen.
**Severin Neumann (Bronto)** 05:33 Yeah, exactly, they are just as if they never existed. Okay, this one is… I guess triage accepted.
**Dan Gomez Blanco** 05:42 Yeah, replaceable occurrences Seems to be a… Yeah.
**Severin Neumann (Bronto)** 05:49 Accepted and ready, like, there's nothing, like… it just needs to be done, right?
**Dan Gomez Blanco** 05:53 Yeah.
**Severin Neumann (Bronto)** 05:54 I mean, there's a proposed solution.
**Dan Gomez Blanco** 05:57 Yeah, which is replacing the occurrences.
**Severin Neumann (Bronto)** 05:59 Yeah, but if it's proposed, is it still, like, something that needs discussion, or is it more like, yeah, we are definitely going to do that, and less like…
**Dan Gomez Blanco** 06:10 Well… It just seems to be a simple thing.
**Severin Neumann (Bronto)** 06:13 Yeah. Yeah.
**Dan Gomez Blanco** 06:15 someone opens up PR for that.
**Severin Neumann (Bronto)** 06:17 Yeah, I think the… the only challenge is what I see, like, it needs to be done across, like, 20 repositories or something like that, so… Yeah, but… It's accepted. So… That's Prometheus… sick issue again, and it's hopefully on their dashboard already.
**Dan Gomez Blanco** 06:39 Amazing.
**Severin Neumann (Bronto)** 06:40 disable individuals bans by name and keep their children in the trace? Oh, we had a sim… oh, that's one of those again, like… Hmm… was there?
**Dan Gomez Blanco** 06:51 like,
**Severin Neumann (Bronto)** 06:53 we never, like, remember, I also raced, like, the lock levels thing I raced, like, years ago, something like that. I think it goes back to that, like… I wonder how much we can now do this with configuration, like, that you can…
**Dan Gomez Blanco** 07:15 But this is at the SDK, right?
**Severin Neumann (Bronto)** 07:18 Yeah, what I will do, from the triage perspective, I will sell, like, community feedback.
**Dan Gomez Blanco** 07:24 Yeah.
**Severin Neumann (Bronto)** 07:25 And then I will ask them to bring it to the…
**Dan Gomez Blanco** 07:37 Do the spec meeting.
**Severin Neumann (Bronto)** 07:51 Oh my god.
Okay.
That shouldn't happen.
Add option and open metric support. Okay, that's Prometheus.
**Dan Gomez Blanco** 08:07 Yep.
**Severin Neumann (Bronto)** 08:08 But what led me to the phone? Prometheus… Let's take a look… And I turn it into a CIC issue. Should I put them on their board?
Yeah, I put it on their board.
**Dan Gomez Blanco** 08:24 Yeah.
**Severin Neumann (Bronto)** 08:25 Athena can handle that.
**Dan Gomez Blanco** 08:28 Cool.
**Severin Neumann (Bronto)** 08:30 There's custom, metric attributes… Question, okay, that's community feedback, if there's still… open discussions, right? So, so David has your, like…
**Dan Gomez Blanco** 08:43 To consider the question to resolve, yeah.
Perfect, yeah.
**Severin Neumann (Bronto)** 08:46 Cool.
Okay, I think we have done that part, and then the label… the follow-up could… B… And… oh!
Yes, open.
**Dan Gomez Blanco** 09:03 What was that one closed?
**Severin Neumann (Bronto)** 09:05 Yeah, I don't know.
**Dan Gomez Blanco** 09:07 It'd be good to… probably remove it or something.
**Severin Neumann (Bronto)** 09:10 Yeah, we should remove that label, like… Plus, this is completed.
I'm surprised that we don't have any follow-up issues.
Like, I'm a little bit worried that the automation is broken again.
Mark issues for follow-up? No, it's running.
**Dan Gomez Blanco** 09:36 Going to one of them?
In the logs, see if there's any… Run script, maybe?
Yeah, it was fine.
**Severin Neumann (Bronto)** 09:53 No.
**Dan Gomez Blanco** 09:54 I mean, there is a deprecation, but…
**Severin Neumann (Bronto)** 09:57 Okay, okay, that's… but…
**Dan Gomez Blanco** 09:59 You'll be fine.
Is it… should it be printed or anything else?
**Severin Neumann (Bronto)** 10:04 I don't know.
That's maybe go back… So they all take about 2 minutes, so they do something, right? They do, like…
**Dan Gomez Blanco** 10:15 Yeah.
**Severin Neumann (Bronto)** 10:16 They got slow… oh, they were… interesting, yeah, they were…
**Dan Gomez Blanco** 10:20 That's when it fails, okay, yeah.
And then it would start working again.
**Severin Neumann (Bronto)** 10:28 But we had some of them, like… Recently… But it seems like… I mean, 239 issues feels fairly healthy, right? I mean, for the size of the SPAC repo, right? So…
**Dan Gomez Blanco** 10:54 Yeah?
**Severin Neumann (Bronto)** 10:58 Updated 2 weeks ago, 2 weeks ago, 2 weeks ago… That's a sick issue. What about that one here?
**Dan Gomez Blanco** 11:11 Updated on November 6th, so that's over a month ago.
**Severin Neumann (Bronto)** 11:14 Number 6, did it ever get,
**Dan Gomez Blanco** 11:20 That's it.
If that's accepted with sponsor…
**Severin Neumann (Bronto)** 11:23 Oh, yeah. Does it… does the… does the… does the… does the follow-up workflow… Revisit them, I don't know.
**Dan Gomez Blanco** 11:31 I think I might just go for the ones that are in community feedback.
**Severin Neumann (Bronto)** 11:35 This one is community feedback.
**Dan Gomez Blanco** 11:43 And that was added on October 26th.
**Severin Neumann (Bronto)** 11:45 Yeah, that should have.
Been flagged as a follow-up.
**Dan Gomez Blanco** 11:49 Yep.
**Severin Neumann (Bronto)** 11:50 Okay, so… Let me… let's just ask Claude, like, I think I need to… Excellent.
I don't have a copy of the spec right now, that's weird.
Anyways, not right.
Okay, I asked just Claude to review their… Tripp.
**Dan Gomez Blanco** 12:54 I mean, I've just seen the… The script… the script itself… We don't run it with variables.
**Severin Neumann (Bronto)** 13:01 No, no, definitely not.
**Dan Gomez Blanco** 13:04 Otherwise, you should be printing things.
Hmm…
**Severin Neumann (Bronto)** 13:12 I think it's now running it itself, I don't know, now it's looking into some run locks.
Step output… Okay, you can run it locally, apparently, running read-only diagnostics.
Follow-up logic per issue… Because I'm surprised that some of those issues are not flagged.
**Dan Gomez Blanco** 13:47 Yep.
**Severin Neumann (Bronto)** 13:49 So there's a bunch of them, like… I mean, we have a cut-off date, I think, somewhere, but…
**Dan Gomez Blanco** 13:55 two weeks, I think.
**Severin Neumann (Bronto)** 13:57 Yeah, yeah, but especially this one, like, I mean, I don't know about the accepted ones, but… And the other one should actually… Give us some things.
It's puzzling.
I mean, it is running, right? So, flows… triage follow-up… oh yeah, this calls then a script, right? So…
**Dan Gomez Blanco** 14:33 Yeah, and just looking at the… Let me just put it in there.
Decision making… Put it in the chat.
**Severin Neumann (Bronto)** 14:46 Okay… Yeah.
First meaningful activity…
**Dan Gomez Blanco** 14:57 It only returns… true.
If the last meaningful activity was… so basically the one that you looked at, which was adding the decision label.
**Severin Neumann (Bronto)** 15:09 Yeah.
**Dan Gomez Blanco** 15:10 That wouldn't count as a follow-up.
Is only Someone… only when someone responds.
It's when… it only returned true if there was… been a meaningful activity.
Since the follow-up label was removed.
**Severin Neumann (Bronto)** 15:28 Okay, is there a reason why we are not running this in a repose mode?
Oh, shoot, bro.
**Dan Gomez Blanco** 15:35 We should probably be running it in verbose.
**Severin Neumann (Bronto)** 15:38 Yeah.
**Dan Gomez Blanco** 15:38 Yeah.
**Severin Neumann (Bronto)** 15:43 I mean… Can I manually dispatch it? Yeah, I could, but… I cannot set that I want to have it.
run verbose.
So that's maybe worth changing that, like, A, the question is, can we run it always verbose?
And if not, that if I do a workflow dispatch.
that it sets that variable to true automatically. So at least we could verify it, right? So… But let me see, like, my local thing is still, like… Running it in the background.
It's now… I don't know if Verbose takes a lot longer, because it's now taking, like, Almost 3 minutes.
Without any output.
Yeah.
Okay, but I don't know. There's nothing you and I can do right now, so I will keep this running.
Cool.
And if I find something, then I will just report it into the channel, but we did the most important part.
**Dan Gomez Blanco** 16:54 I'm, I'm still… I think I looked at this before.
And I was like, do we only set the follow-up if it was a follow-up?
Added.
As in, like… It just… the logic is a bit weird, it's like, you know… It seems to only, like, do a… Since, since you only do… Like, at the…
**Severin Neumann (Bronto)** 17:23 I think one thing is, like, that we said, like, we only do it if… I know, that's true.
**Dan Gomez Blanco** 17:31 No, that'.
**Severin Neumann (Bronto)** 17:31 I think that that's maybe the first step, right? That it says, like, hey, have we ever triaged this?
**Dan Gomez Blanco** 17:37 Yeah, no, that's fine. I didn't know, I just… I was just reading that wrong, but, like, the, Yeah, we should only add… we only add the follow-up label.
**Severin Neumann (Bronto)** 17:46 Oh, yeah.
**Dan Gomez Blanco** 17:47 Someone made a comment, basically.
**Severin Neumann (Bronto)** 17:49 Yeah, and I think it's looking for deciding. Like, now Claude says, like.
The diagnosis shows each of the 82 open triage deciding issues returning false. Two things to check, did the bot ever add the label, and there's no activity since labeling true for those issues.
Okay. Label should appear once someone comments on a… yeah, comments on a deciding issue. Okay.
That means, like, for the one that we looked at, like, we added that thing.
**Dan Gomez Blanco** 18:20 That label, yeah.
**Severin Neumann (Bronto)** 18:21 But nobody ever… Okay, but… but is this, like, the behavior that we want, like… Do I still have this open? This was…
**Dan Gomez Blanco** 18:35 There was one that was in… This one breaks off.
**Severin Neumann (Bronto)** 18:37 Right? I mean, it's… two weeks ago, whatever. Okay, there was a discussion on that one, so this technically would… Oh yeah, and then we removed it, like, nothing happened on it.
This was on the… Moves it.
Oh, they're supposed to…
**Dan Gomez Blanco** 18:54 It was that one, yeah, I think it was that one on October.
**Severin Neumann (Bronto)** 18:56 This one?
**Dan Gomez Blanco** 18:57 Yeah, that's the one that we… that we looked at.
**Severin Neumann (Bronto)** 19:00 Just a minute ago, right?
Yeah. No.
**Dan Gomez Blanco** 19:03 No, the one that is…
**Severin Neumann (Bronto)** 19:06 This one? No.
**Dan Gomez Blanco** 19:08 No, I wasn't that one.
**Severin Neumann (Bronto)** 19:08 The one that we had had only, like.
it had no comments at all, right? It was like, but it's not that one that's… Amazing.
**Dan Gomez Blanco** 19:17 Was it… if you scroll up, it was in November 6th, so if you look for November 6th… Nov. 6.
**Severin Neumann (Bronto)** 19:25 This one.
**Dan Gomez Blanco** 19:26 It was one of these. I know, I know that one.
**Severin Neumann (Bronto)** 19:28 But that's a… but that's a sick issue.
**Dan Gomez Blanco** 19:31 No, there was one there that was, like… And… 1, Tim, for…
**Severin Neumann (Bronto)** 19:39 That's November 6th.
**Dan Gomez Blanco** 19:41 Feedback, community feedback.
Nope. Okay.
**Severin Neumann (Bronto)** 19:44 Was it not maybe on the next page? Maybe I…
**Dan Gomez Blanco** 19:48 Maybe, yeah.
**Severin Neumann (Bronto)** 19:50 Let's see… this one? No, that's also the view.
Yeah, I think… No, this has also 13 comments on it.
**Dan Gomez Blanco** 20:00 I don't know. Anyway, I think it's probably…
**Severin Neumann (Bronto)** 20:04 Yeah, I think it's probably worth… To say, hey.
But is it? I don't know.
like… I don't know, whatever. But I think the logic that we had in place is working. The question is, like, is the logic that we have in place still The right logic. Okay. But anyways, not something you and I need to fix today.
**Dan Gomez Blanco** 20:27 That's fair.
**Severin Neumann (Bronto)** 20:27 That was a quick one. Talk to you. Yeah, bye-bye.
**Dan Gomez Blanco** 20:30 Awesome, right, see you, bye.
