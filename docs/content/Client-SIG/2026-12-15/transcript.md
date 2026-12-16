SIG: Client SIG
Date: 2026-12-15
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:32 Craig. I agree Cleo.
**Cleo Schneider** 00:34 Hey, long time no see!
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:37 How are you?
**Cleo Schneider** 00:38 I'm doing alright. Back, back from medical leave?
Getting back into things.
Been a little wild.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:46 Yeah.
**Cleo Schneider** 00:48 How are you home, Joy?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:50 I'm doing alright, yeah. Getting ready for the holidays.
**Cleo Schneider** 00:54 Nice.
Gonna take some time off?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:57 A little bit, let's, let's… Not going anywhere, but taking a few days, yeah.
**Cleo Schneider** 01:03 Nice.
How about you, Jason? I see you're already in the spirit. I love to see it.
**Jason Plumb (Splunk Inc.)** 01:12 Yeah, taking a couple of weeks off, starting next Monday.
But nothing, nothing crazy planned, just… Kinda chill.
**Cleo Schneider** 01:24 Great.
**Jason Plumb (Splunk Inc.)** 01:28 Martin, I heard we might get a dusting of snow, potentially, over the weekend?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:32 Yeah. Do you go… do you ski, Jason, or do you go up to the mountain?
**Jason Plumb (Splunk Inc.)** 01:38 No, it's too expensive. I'm too… I'm too cheap for that, but I like to snowboard, I just don't do it.
**Cleo Schneider** 01:47 I see you're getting snow, though, it's… we're on the East Coast, it's 66 degrees here today, it's like… It's really freaky, honestly.
It should not… it should be cold.
I should need a jacket.
**Jason Plumb (Splunk Inc.)** 02:02 Are you in New England?
**Cleo Schneider** 02:04 Yeah, yeah, I'm in Massachusetts.
**Jason Plumb (Splunk Inc.)** 02:07 It should not be 66. No.
**Cleo Schneider** 02:11 No.
**Jason Plumb (Splunk Inc.)** 02:18 Well, no agenda. Hanson's not gonna make it. I don't know about other folks, but…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 02:26 Yeah, I think Bishop can make it really quick, I have just one thing that's just… FYI, I just opened this PR to require checks on… on PRs that are… before they… They're merged. There was one thing that was missing.
**Jason Plumb (Splunk Inc.)** 02:49 Oh.
Yeah Oh, interesting.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 02:54 Yeah, I've been going through, like, some old issues that we had from September that never got closed, and… Just Work had been closing them.
And this one, there's, well, just, like, one about the configuration of the repo that I think this thing is missing, but… This, if you can… if you can stamp this and merge this, I can close the issue.
**Jason Plumb (Splunk Inc.)** 03:18 I merged… I… sorry, I approved it, but I don't have the ability to merge it.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:23 Yeah, I can do that, yeah.
**Jason Plumb (Splunk Inc.)** 03:30 Yeah, it's wild that that was not part of it initially.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:33 Yeah, yeah, something we forgot, so…
**Jason Plumb (Splunk Inc.)** 03:36 Cool, yeah, no worries.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:40 Yeah, other than that, I opened… I did open 2 PRs for… to brows Events that we merged instrumentations for lately.
Not urgent, you know, can be… can be… can wait until… January, And I guess my… my plan for January is gonna be… Gonna think about, the, The frustration signals, signals that we talked about?
Last week, just, like, seeing if you can… Make them work for both mobile and… Browser.
And…
**Jason Plumb (Splunk Inc.)** 04:23 Cool.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:25 Nothing to dis- we need to discuss today.
**Jason Plumb (Splunk Inc.)** 04:29 Okay.
**Cleo Schneider** 04:31 I'm kind of curious how are things in the semantic conventions a new repo, like, where… if you could give a quick status update, I would… I would love to just get a sense, and then if there are any small things I can help out with.
I should have a little bit of bandwidth, because things are gonna slow down, so… I hope, I hope they're gonna slow down.
As long as we don't get a security vulnerability that comes in.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:03 I mean, I think the quick update is that we have been mostly focusing on migrating existing semantic conventions from the core registry to here, which has been largely done at this point.
I think the two that are missing are mobile-related.
But I think everything for browser has been moved.
**Cleo Schneider** 05:27 Okay, sweet.
**Jason Plumb (Splunk Inc.)** 05:30 Martin, I'm noticing on the releases that… So we've had two releases out of the… out of the repo so far, and they're both marked pre-release.
I'm not sure if this is a gap in the releasing process or what, but… I'm assuming, like, when the release is done, they should no longer be a pre-release.
You want me to show you what I'm seeing?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:54 Yes, yeah, I know what you mean.
**Jason Plumb (Splunk Inc.)** 05:57 Okay. I'll just share just because.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:01 I think I wasn't clear… I think I wasn't clear whether, because we called them dev, like, they technically are pre-releases?
But…
**Jason Plumb (Splunk Inc.)** 06:11 I see what you're saying, yeah, but I think it makes it look like… so I think if you do this, which I don't have the ability to… oh, maybe I do, maybe I can edit.
It's just this thing, right?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:21 Yeah, yeah, yeah.
**Jason Plumb (Splunk Inc.)** 06:23 Yeah, and this kind of, like, guidance… yeah, I don't know.
So the intention was to continue Releasing dash devs, and just mark them as a pre-release, is that the idea?
Like, that's intentional.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:41 Maybe we should clarify that, just so that we're all on the same page. Like, that's… that was my assumption.
**Jason Plumb (Splunk Inc.)** 06:45 Okay.
I just haven't seen that as a practice in other repos, but maybe other repos are slightly more mature, or… like, I'm just gonna pick on Kotlin for a second. What are we doing in Kotlin?
Okay, that's… I did that release yesterday, so I don't want to look at that one, let's look at a different one.
That I didn't do.
The last one.
Yeah, so, I mean… Obviously, from the SMVR, there's an indication that it's, like, A very young project.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:17 Yeah.
**Jason Plumb (Splunk Inc.)** 07:17 And it hasn't reached 1.0 yet, so I think that carries enough information that we didn't feel the need to, like, put alpha yet, or… To declare it as a pre-release, but… I don't… I mean, this is fine if this is the intention, I just hadn't seen it elsewhere.
As a tool.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:35 Yeah, I should check what the other semantic conventions Registries do.
**Jason Plumb (Splunk Inc.)** 07:41 There's the Gen AI one.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:43 and AI, and mainframe.
It's, it's at the end, so some of the conventions dash, Jennai.
**Jason Plumb (Splunk Inc.)** 07:49 Of course it is.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:50 zip.
**Jason Plumb (Splunk Inc.)** 07:54 See what they do.
They don't use it, they say latest.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:57 But they don't have a dev. I don't know, so… we have…
**Jason Plumb (Splunk Inc.)** 08:01 Yeah.
That's a big release. Do they have others?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:08 So they actually have done a release. They didn't have a release for a very long time.
**Jason Plumb (Splunk Inc.)** 08:12 Yeah, they did.
November 20th. Anyway, okay.
I mean, maybe if no other repo in OpenTelemetry is using that, maybe we should not, but it's also…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:29 No, that's a good point.
**Jason Plumb (Splunk Inc.)** 08:30 At this stage in the game, it's a very minor point.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:36 But we should clarify that so that people are not confused.
**Jason Plumb (Splunk Inc.)** 08:41 Yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:44 Alright, yeah, so anyway, going back to your Cleo, back to your question, we did have two releases, so, things are out there. I think, next thing, we're working on templates. I wasn't really thinking about this very much, but… Yeah, Hansen was kind of… I don't know if the goal is to actually publish some artifacts, or just make templates available that, like, other, repulls could, or other projects could pull and use.
Yeah.
And… Yeah, we briefly talked about, like, the next steps for this, for this, For this sake, I mean, it's been… it's been actually pretty slow, I think stabilization, like, trying to stabilize the conventions was one.
And then, I think working on sessions is… is too, like, making that…
**Jason Plumb (Splunk Inc.)** 09:47 Yeah, we also need to bring over some Android stuff.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:50 Some Android stuff, yeah.
And then, I guess, on a case-by-case basis.
**Jason Plumb (Splunk Inc.)** 09:58 Yeah, but getting it started would be nice.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:00 Hmm.
**Jason Plumb (Splunk Inc.)** 10:00 Yeah.
**Cleo Schneider** 10:02 And do we have those kind of chunked up, easy to, like… that I could, like, pick up one of those and help out, or is… There's some pre-work to do.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:19 I don't for the Android, so…
**Jason Plumb (Splunk Inc.)** 10:22 For Android, there is an issue, about migrating the core Android namespace, and what that has looked like historically is, like.
deprecating it up there, and then adding PRs here to… To bring that same… it's basically just, like, copying it over to this repo.
**Cleo Schneider** 10:40 Okay.
**Jason Plumb (Splunk Inc.)** 10:40 And… I forget the merge order, Martin, I think they want it merged in the… In this repo before deprecating it in the other one.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:51 Well, I think it's the other way.
**Jason Plumb (Splunk Inc.)** 10:53 Is it the other way around?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:54 We have to pin… pin our dependency to the merged.
**Jason Plumb (Splunk Inc.)** 10:58 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:58 CommitHash.
**Jason Plumb (Splunk Inc.)** 10:59 Okay, my head backwards. I'm not surprised.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 11:04 coordinate that moment.
We want to have the right dependency.
**Jason Plumb (Splunk Inc.)** 11:08 Yeah, yeah.
**Cleo Schneider** 11:12 I mean, merge order, I don't think I'm allowed to merge anywhere anyway, so if I can just queue everything up, I'll let you all handle that.
**Jason Plumb (Splunk Inc.)** 11:20 Yeah.
**Cleo Schneider** 11:24 But yeah, if I can be helpful there.
**Jason Plumb (Splunk Inc.)** 11:27 I'll just put a link to the, Android… There's only, like, one issue that talks about Android, but I'll just link it in the doc.
**Cleo Schneider** 11:35 Okay.
Cool.
**Jason Plumb (Splunk Inc.)** 11:45 Yeah, I don't really have anything else. I mean, I've been kind of mostly trying to ignore the repo.
Honestly.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 11:54 Yeah, there's nothing super urgent here, so… Alright, well, I guess… Cleo, do you have any other… anything else, or… Or… If not, then… Happy holidays.
Yeah, enjoy your time off, and… Looking forward to working next year.
**Cleo Schneider** 12:18 Happy Holidays!
**Jason Plumb (Splunk Inc.)** 12:19 Yeah, same.
Nice to see everyone.
See you next year!
**Cleo Schneider** 12:24 See you next year.
