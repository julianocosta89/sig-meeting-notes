SIG: FaaS WG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Tyler Benson (Mainwave)** 02:00 Howdy, mate.
Welcome, welcome.
**James Thompson** 02:11 Hi.
**Tyler Benson (Mainwave)** 02:22 Anything you wanted to cover today?
**James Thompson** 02:25 Not really.
**Tyler Benson (Mainwave)** 02:27 Okay.
Doesn't seem like, there's gonna be a whole lot happening today, so… We can probably cut it short, but…
**James Thompson** 02:37 Nope.
**Tyler Benson (Mainwave)** 03:01 Sorry it took so long for me to get you, promoted as a… Maintainer.
**James Thompson** 03:09 Yeah, that's fun.
**Tyler Benson (Mainwave)** 03:11 Glad we could get it done.
I think it's well earned.
**James Thompson** 03:17 swing.
Yeah, I've gone through and done all the random bit PRs, they're all being merged through, etc.
**Tyler Benson (Mainwave)** 03:27 What's that?
**James Thompson** 03:29 I've gone through and merged the renovate PRs that were open.
**Tyler Benson (Mainwave)** 03:32 Okay, great, great.
**James Thompson** 03:34 and fix the JavaScript.
PRs, so they actually work now.
**Tyler Benson (Mainwave)** 03:40 Awesome.
**James Thompson** 03:41 Yeah.
Yeah, that was… the JavaScript was strange, why it's an issue.
**Tyler Benson (Mainwave)** 04:02 Was there anything that needed my attention?
**James Thompson** 04:06 The only thing we need to decide on is, before we release, are we okay with the braking change for the deprecated hook, or do we put back in a workaround for one version.
It's the issue that I posted in the Slack channel.
**Tyler Benson (Mainwave)** 04:30 Right.
**James Thompson** 04:32 Yeah.
I'm inclined to just document it as breaking change, because we're removing it anyway.
**Tyler Benson (Mainwave)** 04:39 Yeah.
I did agree with that.
**James Thompson** 04:42 They had 500 lines of code, For one version.
**Tyler Benson (Mainwave)** 04:47 Yeah, that makes sense.
**James Thompson** 04:49 Yeah.
Yeah, have a look and comment on it, and then we can close it out.
But, yeah, I think we're close to a good position for releasing.
**Tyler Benson (Mainwave)** 05:02 Okay. This is, 2769 you're talking about, right?
**James Thompson** 05:07 Let me check… that sounds about right. Let me just check, so… Hmm… Where is it?
**Serkan Özal** 05:23 Hello, guys. Hello, Tyler. Hello, James.
**Tyler Benson (Mainwave)** 05:26 Hey, Serkan!
How's it going?
**Serkan Özal** 05:32 It's fine, I mean, I was just pulled off, I mean, the… another meeting, so… so sorry for that, I was just late, just a couple of minutes.
**Tyler Benson (Mainwave)** 05:43 No worries.
**Serkan Özal** 05:45 Just busy, all the things, you know, with the startup world.
**Tyler Benson (Mainwave)** 05:51 It's all good. Yeah, 2769s.
I can put that on the meeting notes.
**Serkan Özal** 06:02 Tori?
**Tyler Benson (Mainwave)** 06:03 Jane, what company do you work for?
**James Thompson** 06:05 I'm self-employed.
So, I didn't put an employer down.
**Tyler Benson (Mainwave)** 06:15 No? Okay.
**James Thompson** 06:16 No, yeah.
**Tyler Benson (Mainwave)** 06:25 Let's see… We should do… I'm just updating the meeting notes.
**Serkan Özal** 06:49 By the way, congratulations, James, as promoting to the maintainer role.
**James Thompson** 06:55 Thank you.
**Tyler Benson (Mainwave)** 07:02 Yeah, we very much appreciate all the work you've been doing.
**Serkan Özal** 07:06 Yep.
**Tyler Benson (Mainwave)** 07:23 So, James, you said it is 2769 you're talking about?
**James Thompson** 07:26 Correct.
**Tyler Benson (Mainwave)** 07:28 Okay.
**James Thompson** 07:43 Yeah. It was prompted by the review you did of GAPS.
**Tyler Benson (Mainwave)** 07:54 Nice. Okay.
Okay, I will approve the PR.
**James Thompson** 08:27 Do we need 2769, though? That's the question.
**Tyler Benson (Mainwave)** 08:33 Do we need what?
**James Thompson** 08:36 for 2769, do we need to add it in? Given the intention is to… that we deprecated the hook.
Do we need to preserve the behavior for one release?
**Tyler Benson (Mainwave)** 08:48 Oh, I see. So, what you're saying… I misunderstood. So 2769 is just a temporary fix for one release that would get removed later? Is that what you're saying?
**James Thompson** 09:01 Yeah, like, we've already decorated the hook in this release, Right?
Do we need to preserve the behaviour?
**Tyler Benson (Mainwave)** 09:12 Okay, I misunderstood. So you're saying… and I'm in favor either way, really, like, I don't have a strong preference here. I think that it does make sense to… if we're already deprecating and removing, just documenting it, which I think we already did, right, in the release notes?
**James Thompson** 09:33 We haven't done our release notes for it, right? Because we haven't done the release yet.
**Tyler Benson (Mainwave)** 09:38 Oh, right, right, right. Haha. Okay.
**James Thompson** 09:40 Yes.
**Tyler Benson (Mainwave)** 09:41 So I am, totally on board with just documenting it in the release notes, and, And… making the breaking change.
**James Thompson** 09:52 Yeah.
Yeah, because, like, if it was a little change, I would say, okay, include it, but that was a massive change.
**Tyler Benson (Mainwave)** 10:02 Yeah.
**James Thompson** 10:03 Yeah.
Yep. Okay.
Yeah, nothing else from me.
**Tyler Benson (Mainwave)** 10:14 Serkan, was there anything you wanted to bring up?
**Serkan Özal** 10:19 Not from my side.
**Tyler Benson (Mainwave)** 10:22 Okay.
James, would you like to take the opportunity to do your first release this time?
**James Thompson** 10:38 I'll look at the process tomorrow, and I'll see if I can trigger the release.
**Tyler Benson (Mainwave)** 10:42 Okay. Can you… can I suggest circling up with, Juare, to get the latest, process, in case anything else has changed.
**James Thompson** 10:55 Yep.
**Tyler Benson (Mainwave)** 10:56 He's the one that's been doing it more recently.
**James Thompson** 10:58 Yep, sure.
**Tyler Benson (Mainwave)** 11:00 But my understanding is it should be basically just, tagging the releases and updating the notes.
Yep.
So, if I… If you want my suggestions on how to do the release notes, let me know.
**James Thompson** 11:18 Yep.
**Tyler Benson (Mainwave)** 11:19 I usually just use the, the auto-generate thing, but…
**James Thompson** 11:24 Yeah. Yeah, that's what I would probably do. I'll start with that, and then build it out with a bit more, especially considering we've got the deprecations, braking changes.
**Tyler Benson (Mainwave)** 11:33 Yeah, so I start with the auto-generate one, and then I trim out all of the unrelated stuff for that specific, thing, because it's gonna get all jumbled together, but that's why we have the labels, to make it easier to identify.
**James Thompson** 11:50 Yep.
**Tyler Benson (Mainwave)** 11:55 Awesome.
**James Thompson** 11:56 Okay.
**Tyler Benson (Mainwave)** 11:59 Well, good work. Keep it up.
**Serkan Özal** 12:01 Baby.
Thank you guys. Bye. Bye.
**Tyler Benson (Mainwave)** 12:03 Seriously.
