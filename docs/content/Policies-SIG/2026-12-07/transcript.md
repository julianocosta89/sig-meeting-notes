SIG: Policies SIG
Date: 2026-12-07
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Raphael Menderico** 01:01 Hello.
**Jacob** 01:06 Hello.
**Raphael Menderico** 01:07 No, okay, it worked.
**Jacob** 01:11 Let's get right to it.
I'm gonna hold off, David, as you, recommended on merging the policy provider stuff. I think it makes sense to just wait until after the fact. Mostly that just came out of discussion with Jack from 2 weeks ago.
Yeah.
Well, there is. About just making sure that we have that specified, so that as we begin implementation work, it's clear that we all sort of agree on the path forward there, but I think it makes sense to merge that after the fact, somewhere in the, like, spec repo.
Which feels like probably a better place for it. So, I'll take all the feedback there, and then just, like, move that… once we merge the main proto stuff.
I can merge that.
Separately into the spec repo.
**David Ashpole (Google LLC)** 02:06 Sounds great.
**Jacob** 02:07 This will be merged into the spec repo.
After the… Cool. Going to the actual… PR for… Proto.
How do we feel about the current state?
for what we have for the spec right now? Do we feel that it's sort of, like, good for a final review so we can get that merged in, or is there more stuff outstanding?
**David Ashpole (Google LLC)** 02:45 I think I'm pretty happy with the current state as a starting point. I know we have a few other miscellaneous policies that we've been discussing in some of the, like, side PRs. It would be nice to have those as actual PRs on the actual repo.
**Jacob** 02:58 Yeah.
**David Ashpole (Google LLC)** 03:03 Jack, did you wanna…
**Jack Shirazi** 03:05 No, I'll give it one further pass, and check, but I think it's… It's okay as a starting point.
**Jacob** 03:13 Cool. Yeah, I figure, like, we should just get this merged in so that every… PR going forward can just be… To that, rather than… Off of my branch.
But it feels like we're in a good place with it.
Someone sort of left a drive-by review, I don't know this person.
Thompson Tomo.
**David Ashpole (Google LLC)** 03:41 Oh, yeah.
**Jacob** 03:42 But that's another thing that I need to go through.
So, David, it seems that there are… a few outstanding comments from you, and a few outstanding comments from him. Maybe today, I will just go through and update any language that you recommended, go through this other person's comments, and see if there's anything interesting there. And then after that, I think it should be good for… Like, a final review and merge.
**David Ashpole (Google LLC)** 04:13 Yep.
**Jacob** 04:13 That sounds like a plan.
**David Ashpole (Google LLC)** 04:14 Let me know if you want help with any of that, or…
**Jacob** 04:17 I think it should be fine. Your outstanding stuff is all relatively small.
**David Ashpole (Google LLC)** 04:22 Yeah.
**Jacob** 04:23 So, that's easy.
this other… Guys' stuff are mostly… Just, like, random thoughts, it seems?
A lot of, like, hey, what does this mean for declarative config?
Which, I don't know.
So…
**David Ashpole (Google LLC)** 04:49 I think, I think some of these are just thinking ahead to, like, oh, how are we gonna do this in the… In the SDKs.
**Jacob** 04:58 Yeah.
But I think a lot of that's, like… or go ahead.
**David Ashpole (Google LLC)** 05:02 Sorry, I think we'll get there.
**Jacob** 05:04 Yes, yeah.
It's… it's a little, preemptive.
But… No, otherwise it's reasonable. I think that sounds like a plan.
So that's all I'll do today. And then hopefully we can get this merged in, end of week.
By the end of the week, which would be great.
I'll see if I can get that.
**David Ashpole (Google LLC)** 05:27 Look.
**Jacob** 05:28 Yeah, yeah, that'd be great. Thank you.
Is there anything else we want to go over today, or is that just a fine… Sort of, like, thing to do.
**David Ashpole (Google LLC)** 05:41 That's good. Jack, I don't know if you wanted to talk any more about Enabler policies of that, or we can defer that till after.
Till 2027.
**Jack Shirazi** 05:54 Yeah, I mean, I've put what I… what I think in the comments.
**Jacob** 06:02 Cool.
Yeah, I think, Jack, it'll be easier to merge that after we have the… the base thing merged, and then we can kind of go in and… the diff does not look so insane to me. Every time I've had to make a PR, it's, it's been so challenging to read my, like, like, my changes versus David's changes versus, like, everything else, so… I think once we have, like, small PR, it'll be easier to review in… totality.
But that'll hopefully be easier by the end of this week, so… That sounds like a good goal.
Cool. Well, if we don't have anything else, we… I know we're all in meetings a lot, so we could just call this early, and then I could go make the final changes and get this done.
**David Ashpole (Google LLC)** 06:51 Sounds good.
**Jacob** 06:52 Cool. Sounds good. Thanks, everyone.
Like a week.
Yep.
