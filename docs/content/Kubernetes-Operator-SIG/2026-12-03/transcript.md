SIG: Kubernetes Operator SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Jacob Aronoff (Tero)** 02:37 Boop.
**Mikołaj Świątek** 02:38 Yeah, what's up?
Where are you wearing a hat indoors?
**Jacob Aronoff (Tero)** 02:42 It's pulled out, and my hair is very messy because I've been wearing a hat all day.
I already merged your… I merged your time cluster PR. I jumped the gun, because I was like, this just is a no-brainer to me, we shouldn't do that.
**Mikołaj Świątek** 02:58 I mean, I was going to ask if this is, like, maybe secretly meant for some kind… like, the kind thing is whatever, but, like, I also deleted part of a test that I had a thought that maybe this test is actually functional in OpenShift or something, but…
**Jacob Aronoff (Tero)** 03:15 OpenShift would lock down even more. They would never let you have these ports open.
**Mikołaj Świątek** 03:22 Mmm… Gotta test ingress in some way, right? Except in kind, we don't even have an ingress controller, so…
**Jacob Aronoff (Tero)** 03:29 Yeah, it just doesn't make sense to me. I don't think that we should have that open.
**Mikołaj Świątek** 03:34 I didn't even know this existed, to be honest. I noticed because I made an AI agent write a short guide about this before Country Fest, and then the guide contained, hey, watch out for part conflicts. I was like, what?
**Jacob Aronoff (Tero)** 03:49 Yeah.
**Mikołaj Świątek** 03:49 conflicts? What are we… what are we even doing, right?
Another thing that it wrote, which I also want to fix, is that you have to run naked reset twice for it to work.
Just so…
**Jacob Aronoff (Tero)** 04:03 Yeah, that also was weird in those docs.
**Mikołaj Świątek** 04:05 It is true that the document is a correct amount of what you need to do.
Yeah, basically the point of that document today is basically that we don't have a way of, like, I wanna… I wanna, you know, I wanna build the operator and then deploy it on a kind cluster. There's not really a… a guide telling you how to do that.
Yeah. And the kind of thing where you go, like, oops, you know, nothing works because you didn't pull tags from the upstream repository is, like, the kind of thing you only run into once.
But that we should also probably, like, have a more gray… graceful way of communicating.
**Jacob Aronoff (Tero)** 04:52 Yeah.
I agree.
It looks like it might just be us today.
**Mikołaj Świątek** 05:01 Alright.
**Jacob Aronoff (Tero)** 05:03 I'm done to keep it short. I have, like, a million meetings, and I'll have otherwise no chance to get lunch, so… Let's, let's, continue on.
I like the idea of the PR dashboard. I like it in Contrib. I like the tagging that it does. I don't see why we shouldn't do it.
I hate getting notifications, and it'd be great to have just a tracking thing, so I'm definitely for it.
**Mikołaj Świątek** 05:26 So you want to enable notifications, too?
**Jacob Aronoff (Tero)** 05:30 Let's start just by enabling VR and then notifications. I don't need.
**Mikołaj Świątek** 05:35 Yes.
**Jacob Aronoff (Tero)** 05:35 spot.
**Mikołaj Świątek** 05:36 Yeah, yeah, I mean, I do want… I do want notifications about things that actually are for me, rather than just… generic weird stuff that GitHub puts in front of me, or that I have to unsubscribe from the whole world.
Right. Okay, I'm gonna wait until, like, at least one of Pavel or Benet, also.
**Jacob Aronoff (Tero)** 06:00 Yeah, no.
**Mikołaj Świątek** 06:01 their opinion. I'm gonna post about this on Elite's channel.
feature gate stability is whatever. I don't think there's anything in there that we need to move.
I think so.
**Jacob Aronoff (Tero)** 06:12 So,
**Mikołaj Świątek** 06:13 Issues… issues to discuss at SIG has… Well, there's this issue about supporting auto-instrumentation version tags via notations, and the answer is yes. It is just a question of What should the field names be?
And I just put it in here in case any of us has, like, I think image tags.
**Jacob Aronoff (Tero)** 06:34 That's fine. I think that, like.
**Mikołaj Świątek** 06:37 But is it, like, is the tag per… it has to be per instrumentation, right? Per language?
**Jacob Aronoff (Tero)** 06:44 I don't know why you would do this, like, isn't the whole point of having instrumentation, like, having a central place to update the tag?
**Mikołaj Świątek** 06:51 Or maybe if you want to have central configuration.
you want to have the mechanism for injecting it, but you want the team that owns the application to control which version it is, because there might be incompatibilities in languages like Python, for example.
I was made aware that there's problems in there.
**Jacob Aronoff (Tero)** 07:12 I guess it's a fine override, I just don't like it. I don't know. I talked to Pavel this week, and I'm gonna take over the injector stuff that he was doing, because I really want to get that done. So, I think this is fine, but I think it's gonna… I don't know if we'll do this for the… I accepted.
**Mikołaj Świątek** 07:28 I can… I think I can put up my injector request.
**Jacob Aronoff (Tero)** 07:32 Okay, yeah, if you can put it up, that would be great.
**Mikołaj Świątek** 07:35 just for .NET, because that's the only one where we don't need the other architectures. I was waiting for it to get an image, but I think Mikhele convinced me at KubeCon that this actually should not be the case.
**Jacob Aronoff (Tero)** 07:51 Yeah, in that case, I think just go for it.
**Mikołaj Świątek** 07:54 Lisa, maybe it's gonna be the case in the future, but it shouldn't be the case yet. Let's put it this way.
Like, it's not… this is not stable enough for us to do that.
Yeah, so that's one thing. The other thing… is that Go… the Go, instrumentation is now archived, so we should deprecate our part of it.
**Jacob Aronoff (Tero)** 08:25 Yeah.
Is that because everybody uses DBPF?
**Mikołaj Świątek** 08:31 Yes, they are suggesting EVPF, and as we deprecate it, we should probably… we'll probably also need to say, well, instead of doing… using this, you should instead use OBI.
**Jacob Aronoff (Tero)** 08:44 Yeah.
**Mikołaj Świątek** 08:46 We do have a guide for OBI.
**Jacob Aronoff (Tero)** 08:48 be smart, but I don't think we do right now.
**Mikołaj Świątek** 08:51 Yeah, this is like an argument to have something, some specific CR for OBI, but… I am… I know that you don't want to do it because you don't like the security surface.
**Jacob Aronoff (Tero)** 09:04 Yeah, I…
**Mikołaj Świątek** 09:05 Of the ice.
**Jacob Aronoff (Tero)** 09:05 It's more than, like, I think if we do it, we should just have somebody from their SIG be the owner of it in our codebase, rather than us owning it, because I don't want to be responsible for security stuff there, you know?
**Mikołaj Świątek** 09:16 I mean, you know… you're the maintainer of the project. Even if you make them code owner, like, you're going to be the person replying to the security advisories, so that doesn't.
**Jacob Aronoff (Tero)** 09:26 Yeah, I know.
**Mikołaj Świątek** 09:27 this kind of thing.
**Jacob Aronoff (Tero)** 09:28 But I can bring in an approver if I need to. It's more that I just want somebody to be responsible for doing security advisories that isn't us, if it's OB-related. It's like, somebody should be on the hook for it, not us.
**Mikołaj Świątek** 09:42 For the record, I kind of have something in the pipeline. I have, like, a… the FRET model document for the operator.
Which I am hoping is going to stop some stupid,
**Jacob Aronoff (Tero)** 09:58 Yeah.
**Mikołaj Świątek** 09:59 Unnecessary, unnecessary security advisories as well.
By the way, are you gonna handle the documentation update for that proxy?
**Jacob Aronoff (Tero)** 10:08 I am, yeah, I have a, I have a PR I've been working on locally for that, I just haven't gotten it out yet, but I am handling that.
**Mikołaj Świątek** 10:18 Alright, share, if you're, like, if you're too swamped, you can pass it to me.
**Jacob Aronoff (Tero)** 10:22 No, no, I can do it. Don't worry about it. Today, I have a lot of meetings, but I'll be able to do it during one of my meetings.
**Mikołaj Świątek** 10:28 Yeah, yeah, have you considered… have you considered that as you have meetings, you can have coding agents writing code for you?
**Jacob Aronoff (Tero)** 10:34 It's such a novel idea.
**Mikołaj Świątek** 10:36 Yeah, it's insane, isn't it?
**Jacob Aronoff (Tero)** 10:38 I know.
Anyway, I will have that out today, hopefully.
**Mikołaj Świątek** 10:44 Alright, for the… we don't have to hurry with this application. It's not like we're even using the latest version, I think.
**Jacob Aronoff (Tero)** 10:51 Yeah.
**Mikołaj Świątek** 10:51 But… but, like… We should kick it off, because we don't want to support it beyond…
**Jacob Aronoff (Tero)** 10:57 Yeah.
**Mikołaj Świątek** 10:58 We're, like, upstream support.
Bye-bye.
Yeah. And that's… that's all.
I had… I think.
**Jacob Aronoff (Tero)** 11:07 Cool.
Yeah, if you want to open up the injector PR, I'd love to get that in.
**Mikołaj Świątek** 11:15 Oh, for the record, we have an image volumes PR, in case you weren't aware.
**Jacob Aronoff (Tero)** 11:21 Is that the one that we were talking about waiting on until, like, January?
**Mikołaj Świątek** 11:26 No, no, the one for January was for sidecars and, like, the Go instrumentation, which we're going to be deprecating, I guess, so maybe there's not even a point in fixing that. No, there's a PR for adding image volume support PR in the feature flag that is, like, separate from it. Cool.
If you… in case you… in case you want to look. I'm reviewing it, slowly, but… but I am doing it.
**Jacob Aronoff (Tero)** 11:49 I can take a look.
**Mikołaj Świątek** 11:51 Alright, and I think that's…
**Jacob Aronoff (Tero)** 11:53 Cool.
**Mikołaj Świątek** 11:54 All of it.
**Jacob Aronoff (Tero)** 11:55 Ervin, do you have anything you want to share with the group before we head out?
**Mikołaj Świątek** 11:59 called out.
**Jacob Aronoff (Tero)** 12:02 Alright.
Just wanted to invite you in.
Okay. Thank you.
**Ervin Wallin** 12:11 Thank you.
**Jacob Aronoff (Tero)** 12:11 Have a good day. Good night.
Bye.
**Ervin Wallin** 12:16 Goodbye.
