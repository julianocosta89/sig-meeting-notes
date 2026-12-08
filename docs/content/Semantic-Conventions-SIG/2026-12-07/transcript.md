SIG: Semantic Conventions SIG
Date: 2026-12-07
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Christophe Kamphaus** 02:29 Hello.
I don't think too many people will join today. Looks like there's holidays.
All over.
**Lewis Lewis** 02:43 I don't mind waiting around. I won't be helpful for any discussions, otherwise.
**Christophe Kamphaus** 02:50 If there's anything I can help you with, I can try.
**Lewis Lewis** 02:56 I have one pull request, which is currently an ongoing discussion with Trask, and I'm just waiting to see if Oh, there you go.
Hey.
**Christophe Kamphaus** 03:12 Hello?
**Trask Stalnaker (Microsoft Corporation)** 03:15 Hey, folks.
I just… Barely woke up, so I was hoping somebody else would drive the meeting.
**Lewis Lewis** 03:31 It doesn't seem like… I mean… Hi, I'm not an official maintainer or anything. Do people have topics to add to the agenda?
Other than me, who is here to talk about the same thing that I'm always here to talk about.
**Trask Stalnaker (Microsoft Corporation)** 03:50 Oh, I'm so sorry.
**Lewis Lewis** 03:54 Don't worry about it. I left you a comment with diagrams.
I still feel like either of the options that I've been talking about are good options.
**Trask Stalnaker (Microsoft Corporation)** 04:06 Okay. At your convenience.
**Lewis Lewis** 04:07 I guess.
**Trask Stalnaker (Microsoft Corporation)** 04:08 For the… let… let's actually… let's… since we have no other topics, let's… do this, I can share.
And we can look at it together.
Okay.
Sir Dyla added a diagram…
**Lewis Lewis** 04:45 Should be on the thread all the way down.
Oh. In the PR, sorry. Yeah, all the way down.
**Trask Stalnaker (Microsoft Corporation)** 04:52 Oh, PR. I'm on the PR…
**Lewis Lewis** 04:54 there's a direct link in the meeting notes, if you want it, to the right comment, because there's so many comments.
Okay. So the two things that we're discussing are, if we want the… Azure's, app service metric version of the instance.
To be appservice.instance.name or appserviceplan.instance.name.
**Trask Stalnaker (Microsoft Corporation)** 05:22 Right.
**Lewis Lewis** 05:24 So, Azure's API puts it under the plan.
Existing attributes, put it under the app service.
There's sort of 3 things that we can think about in the hierarchy, which are the stamp, the plan, and the thing that the metric uses as the instance.
Which… there are two things we call instance, so calling it an instance is ambiguous.
for me, if I just was picking based on myself, I prefer app service the way that the PR is now.
Because I think you can use that consistently across Stamp, Plan, and this.
Whereas if you start putting a hierarchy in, I have to say, okay, well, should the hierarchy be stamp.plan.instance?
Which… Seems like a lot.
And isn't consistent with what the SDKs are doing.
And, so we could partially put the hierarchy by putting plan back in.
Or we can just have them each be their own.
attribute. And since I do see that workers move around.
And I don't know what that represents on the Azure backend.
Whether it's two different workers that just generate the same name because they're under two different stamps, or an actual similar piece of instance.
To me, I feel like… If a person wants to identify the unique worker under a plan, they'll have the tools to do that, as long as all the data is there.
we don't need to specifically provide the hierarchy. If you feel otherwise, I'm good going otherwise.
**Trask Stalnaker (Microsoft Corporation)** 07:04 I clearly have very… I clearly don't have strong feelings on this.
I mean, like, Just going with your, what's your… Your preference at this point, and…
**Lewis Lewis** 07:20 And that way we don't have to have another discussion with, Thompson.
Also.
**Trask Stalnaker (Microsoft Corporation)** 07:31 Cool, Nice.
Thank you for this.
Okay, anything anybody else wants to… discussed today.
**Christophe Kamphaus** 08:14 Just a quick question also on this PR.
Does it make sense to add such diagrams also to the markdown?
It helps visualizing So, concepts.
Or was that now just to help the discussion on the PR?
**Lewis Lewis** 08:37 Well, obviously it is to help discussion on the PR. I don't think I've seen a lot of diagrams in other hotel markdown, Is that a thing you'd like me to add?
**Christophe Kamphaus** 08:51 It's not a request, it's just a question for you.
Joao and Trask?
What do you think? Would it help?
Any users of this convention?
**Trask Stalnaker (Microsoft Corporation)** 09:04 Probably not. I mean, I think… I think the text… K… is… I think it's just… for us to decide, and then the text, I think, Should… Explain what it… What it is, is kind of the question of whether… how we name… more about how we name it.
Plus, I don't… I don't think we have many… Yeah, I don't think it's as complicated as… As I'm making it.
**Lewis Lewis** 09:45 It's possible to want to be sure when this is affecting, you know.
Everyone who uses this hotel is large.
**Trask Stalnaker (Microsoft Corporation)** 10:05 Alright, well, If no new… if nobody has anything else they want to talk about?
Going… Triple checking here.
Otherwise, we will have a short meeting.
Alright.
**Christophe Kamphaus** 10:30 Thanks, everyone.
See you next time.
**Joao G. (Dynatrace)** 10:34 Right.
