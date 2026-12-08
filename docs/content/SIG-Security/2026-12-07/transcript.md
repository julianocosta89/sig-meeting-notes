SIG: SIG Security
Date: 2026-12-07
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 02:04 Hey, Jonathon.
**Jonathon Klobucar** 02:07 Oh, good morning. How are you?
**Trask Stalnaker (Microsoft Corporation)** 02:11 Doing alright so far. How about you?
**Jonathon Klobucar** 02:15 I'm good.
See if Riley makes it.
**Trask Stalnaker (Microsoft Corporation)** 03:17 Yeah… I think this is probably… Interesting PR to look at.
I think it spun out of…
**Jonathon Klobucar** 04:05 Oh, the last meeting, kind of?
Yeah… Yeah, we can talk about this.
I have… I have thoughts.
Probably good ones?
Sorry, let me, let me read some of this.
Yeah, I mean, I think, like… if you aren't… if the path to exploiting you is difficult, I think that this seems kind of fine? Like, if it's below a high, like, oh, I could DDoS, like, your open telemetry, not great, don't get me wrong, but… it would solve the, like, temporary fork thing, I would just… you know, I would still create the advisory and keep the advisory private, and then… I know it's getting into, like, shadow… like, shadow fixes, but we don't have to put in the PR, like, how, you know, it ties to, like, a giant ex… like, to an exploit chain, right? You can leave all the PAT, the rest of that in the GitHub security advisor, and then the rest can just be, like.
you know, tidying some improvements, and then after, I think, the the security fix goes out or whatever, we could just, in the PR, the changelog, be like, oh, yep, that's what this was for.
So it's…
**Trask Stalnaker (Microsoft Corporation)** 05:30 And I've… I haven't read this…
**Jonathon Klobucar** 05:34 Yeah, I'm reading it now, to be kind of honest. I'm just reading this in… like, thinking about this in sort of an abstract way of, like, what we get versus what we don't.
**Trask Stalnaker (Microsoft Corporation)** 05:44 Yeah, I was curious if… so it's still… Yeah, anyway, I just thought it would be something good for us to…
**Jonathon Klobucar** 05:53 Yeah, we can talk about it.
I can put my feedback in the… an actual PR, too, and we can keep that all.
**Trask Stalnaker (Microsoft Corporation)** 06:00 Yeah.
**Jonathon Klobucar** 06:01 very open, If we don't… if we have… if we don't have much else to talk about, I can, you know… take the time I get back to look at it right away. But I think this is good. I was actually gonna also open up a PR, That's like a… Bit of a… I didn't quite see it there, I wanna… maybe I… it isn't here, but, like.
What we can give maintainers is, like, a, a, like, template of, like, things that they should consider in and out of scope for, like… getting is security things, like, you know, upstream dependencies, like, unless, like, aren't really in scope for, like, getting reported as, like, a GitHub service security advisory, right? Like, stuff like that. We should… Just kinda… Just something that, if it's not in the repos, we should… tell me it is, I should probably put it in, because a lot of AI triage will be like, oh, let me read your security MD, and let me look at the threat model before it files a giant report to just send you.
I've caught myself… in my own research, where my agent will be like, cool, I found this issue, and I was like, did you read the threat model that's in the repo? And it's like.
oh, it has one, and then it's like, oh, never mind, all the things I found are definitely, like, out of scope. Moving on.
**Trask Stalnaker (Microsoft Corporation)** 07:21 Yeah.
**Jonathon Klobucar** 07:22 I'm just trying to help us keep noise sort of down.
**Trask Stalnaker (Microsoft Corporation)** 07:29 Yeah.
**Jonathon Klobucar** 07:29 Yeah. I don't know if it's a big problem, but I just… it's one to avoid.
**Trask Stalnaker (Microsoft Corporation)** 07:36 Yeah, I haven't… Heard, That being of people opening, lately at least.
I feel like that had been a thing at one point, where people were… But it got better.
I think so, but I'm not… I'm not sure.
**Jonathon Klobucar** 08:01 Okay.
Yeah, good.
**Trask Stalnaker (Microsoft Corporation)** 08:03 It's worth, writing down anyways.
**Jonathon Klobucar** 08:06 I'm trying to look at what we have in SIG Security, and just see if I can start, like.
One way I'm trying to contribute right now is, like.
you know, here's this set of templates that you can choose to use or not as, like, a quick start. If they're not in your repo, you could maybe lift up if you… have them, you can check these to see if there's any, you know, discrepancies, and… or you just not use them, right? Like, they're… They're optional, but… It should allow people to… Hopefully, just import… like, you know… like, I think this is a good example, like, the security response, I think, is a good one of, like, if we go this route of, like, what constitutes, like, it being a hike, because, like.
scoring… I've got some comments in here, like, I think scoring is, like, a reasonable rubric, but if it also, like.
dumps memory and is still, like, not a high, maybe we… maybe you don't want to just do that work all in public, right? You know, that kind of stuff. And so, well, yeah, but I think that, like, I think this is… this is sort of how, you know.
to how I understand how SIG security works, like, this is the… giving everyone good recommendations and baselines they can just easily adopt is sort of what I'm trying to help with right now.
**Trask Stalnaker (Microsoft Corporation)** 09:24 Yeah, yeah.
Yeah, that's great.
**Jonathon Klobucar** 09:27 Perfect.
Awesome.
**Trask Stalnaker (Microsoft Corporation)** 09:30 Cool, then.
**Jonathon Klobucar** 09:31 Yeah, man.
**Trask Stalnaker (Microsoft Corporation)** 09:32 Get some time back.
**Jonathon Klobucar** 09:33 Yeah.
This is awesome. Also, I haven't ranged stuff, like, the recommendations in here are great, like, this, like, do Zizmo, like… Yeah.
Some other integrity stuff, perfect. Yeah, this is awesome. I'll see what I can add, and if it's… if I, I open PRs, and it's, like, laid out in ways that, I just don't understand how this is supposed to be laid out, like, I'm always… I'll always take whatever feedback, and, like.
Honestly, like… It's very easy for me to take that feedback, interpret it, and then have the agent do, like, all the work to, like, you know, relay it out or whatever.
**Trask Stalnaker (Microsoft Corporation)** 10:09 Yeah, yeah.
**Jonathon Klobucar** 10:10 So, no big deal.
**Trask Stalnaker (Microsoft Corporation)** 10:12 Cool.
**Jonathon Klobucar** 10:13 Alright, man.
**Trask Stalnaker (Microsoft Corporation)** 10:14 Alright, then… till next time.
**Jonathon Klobucar** 10:17 Yeah, you have a great day.
**Trask Stalnaker (Microsoft Corporation)** 10:19 You too. Bye.
