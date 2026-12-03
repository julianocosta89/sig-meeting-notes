SIG: Zig SIG
Date: 2026-12-02
Duration: 45 minutes
============================================================

## Zoom Recording Transcript

**Francesco Gualazzi (OpenTelemetry)** 03:12 Best. Yash, can you hear me?
**Yash Raghubanshi** 03:15 Yeah, hello, hello, sir.
**Francesco Gualazzi (OpenTelemetry)** 03:17 Hi! Good day. How you doing?
**Yash Raghubanshi** 03:20 Yeah, have a great day, guys.
So… Going, doing good, yeah.
**Francesco Gualazzi (OpenTelemetry)** 03:28 Very good.
Thanks for raising the PR. I was looking into that.
**Yash Raghubanshi** 03:35 Thank you, huh?
**Francesco Gualazzi (OpenTelemetry)** 03:36 We are very close to… Ultimate, work as it should.
So, yeah, I just, I just sent a Copilot review.
And it says approval recommended, which is good. I will go through the code once more, with my… in-person review, and then I think this one is out of the door.
**Yash Raghubanshi** 04:03 Okay.
**Francesco Gualazzi (OpenTelemetry)** 04:04 Which means that after this one.
We have just one last step.
Go back to the… To be able to see.
So, that one is 190, right? Yeah.
Which means that, when we… when we have… That's step 3, sort of.
**Yash Raghubanshi** 05:00 Awful.
**Francesco Gualazzi (OpenTelemetry)** 05:08 it in the storage. Cumulative storage is another collect and keep their stuff. Yes. This was a bug fix from what we have today.
And once this is done… Which European looks pretty good.
Then we need to possibly close this one and just work on 9.
**Yash Raghubanshi** 05:30 Okay.
**Francesco Gualazzi (OpenTelemetry)** 05:30 Because, maybe that one is more of a… of a refactor where we… Just, maybe, introduce an interface, remove the implementation of meter provider outside of the API, but again… we… we can probably work through that through 9, or do one more here, but I'm not worried, because that's not… fixing bugs… I mean, the real bug right now is this one.
**Yash Raghubanshi** 06:01 Okay.
**Francesco Gualazzi (OpenTelemetry)** 06:03 Which looks… result. And if we can manage to do that, Then Missing for the alpha phase.
Will this one… imagine this one will be closed, though?
We have this one… And this one I assigned on me?
Excellent.
Oh, no, you already fixed another one, but this one should be easy to do.
And then I think we are good to start at least exploring how we do the documentation.
**Yash Raghubanshi** 06:41 Okay.
**Francesco Gualazzi (OpenTelemetry)** 06:42 It's a lot more work, but it's… I don't know what happened to look.
**Yash Raghubanshi** 06:52 Like, this thing are done, so we have to move to the, like, issue number 9, right?
**Francesco Gualazzi (OpenTelemetry)** 06:58 Yes, yeah, yeah, yeah, I mean, we can choose if we can progress, the… the… The work of splitting the meter provider outside of the SDK in the same 190, or we can move to 9. I guess we just move to 9 and, you know, closed 190, because 190 was purely on the, let's say, on the bug that we faced when we added multiple readers.
And that is almost a zone.
Yeah.
Hey, this is beautiful.
**Yash Raghubanshi** 07:39 Nope.
Thank you. Thank you.
**Francesco Gualazzi (OpenTelemetry)** 07:42 Are you enjoying, reading and writing the code?
**Yash Raghubanshi** 07:48 Yeah, yeah.
I've enjoyed… I've learned a lot from this, like.
**Francesco Gualazzi (OpenTelemetry)** 07:56 Good. That's the whole purpose, I think, of doing contributions, no?
**Yash Raghubanshi** 08:01 Whoa.
**Francesco Gualazzi (OpenTelemetry)** 08:02 Even if a language you may not be super familiar with, because I'm not sure you will, Using Zig for a long time, right?
**Yash Raghubanshi** 08:10 No, no, I'm not using it, I'm actually learning it and implementing, like, some of this.
**Francesco Gualazzi (OpenTelemetry)** 08:18 It has a nice syntax, so… For example, there was this thing here in the previous PR, I don't know if you noticed, but… This one that we merged the other day, I think what… It's… There is a comment here by me.
**Yash Raghubanshi** 08:42 Okay.
**Francesco Gualazzi (OpenTelemetry)** 08:47 I don't know if it's one or the other.
where I've used a… probably not this.
Where I've used the tuple expansion That, is not known to most Zig users, unfortunately.
Oh, it's the other one.
This one.
Yes.
There you go.
So, when you… when you… When you define a function.
With an anonymous… with an anonymous struct as return type.
then you can call it like this. Wait, let me zoom in.
You can call it like this, and expand, distract as a tuple.
Which is super cool, no?
So, you see, you see what I did here?
**Yash Raghubanshi** 09:53 Right.
**Francesco Gualazzi (OpenTelemetry)** 09:54 This is… this is usually… this is the norm in goal, right?
So in Go, you can have a function that returns multiple types, and you just assign You lose it.
in order in which they are returned. Now, you have this return… argument that is a tuple, and you get the same here. But… In Zig, if you want to do that, you have to pass Through an anonymous track.
**Yash Raghubanshi** 10:22 Awful.
**Francesco Gualazzi (OpenTelemetry)** 10:23 And this is… this is something that is not very well documented, I guess, in the Zig, language reference, but it's possible, and it's very pleasant, I think, to use.
Yeah.
You see, it's returning the anonymous track.
And then it is able to… Expand it automatically, this one.
Super.
Anyways, enough bragging.
What?
Yeah, I don't have any more topics, honestly.
Do you have anything for me? Do you want some clarification? Do you want to discuss something?
**Yash Raghubanshi** 11:14 like, I want to ask that, like, do you, in future, you have a proposal to submit this on LFX or something like that?
**Francesco Gualazzi (OpenTelemetry)** 11:23 Hello again, please? I didn't understand.
**Yash Raghubanshi** 11:25 like, in future, like, in, in January or something, like, you propose, like, you want to propose a jig on the LFX Proposal to submit it.
**Francesco Gualazzi (OpenTelemetry)** 11:38 LFS. Linux?
**Yash Raghubanshi** 11:39 LFX, LFX.
**Francesco Gualazzi (OpenTelemetry)** 11:42 Okay, what is that?
**Yash Raghubanshi** 11:44 Like, it's an open source contribution, like, OpenTelemetry has proposed every year, the project on that.
Okay.
**Francesco Gualazzi (OpenTelemetry)** 11:54 It is something from the Linux Foundation, I guess.
**Yash Raghubanshi** 11:57 body?
**Francesco Gualazzi (OpenTelemetry)** 11:59 Is it something from the Linux Foundation? Because LF usually is Linux Foundation.
**Yash Raghubanshi** 12:05 Yeah, it's a foundation like GSOC or the Google Summer of Code. There is LFX also.
Alright. So…
**Francesco Gualazzi (OpenTelemetry)** 12:14 is happening in January.
**Yash Raghubanshi** 12:15 yeah, January, there is a proposal, so every… everyone and every org has submitted their proposal to the So they select the project for the upcoming… session.
**Francesco Gualazzi (OpenTelemetry)** 12:27 Okay.
**Yash Raghubanshi** 12:28 Yeah, so, like… In future, you have any plan or something like that?
**Francesco Gualazzi (OpenTelemetry)** 12:36 No, I haven't been… planning any of that, so… For now, I'm just mostly concerned about the state of the Zig SDK as part of OpenTerm.
Okay. So, the goal for the… for the SIG Special Interest Group is to bring the SDK on par with other SDKs, update to the conformance, resolve most, if not all, the bugs that are currently reported.
**Yash Raghubanshi** 13:06 Okay.
**Francesco Gualazzi (OpenTelemetry)** 13:07 And, make a first alpha release.
Of the entire thing.
by end of January, I mean, early next year, we don't know.
**Yash Raghubanshi** 13:18 Okay.
**Francesco Gualazzi (OpenTelemetry)** 13:19 So that's… that's the goal that we, you know, SIG maintainers are committing to.
Oh, cool.
Other than that, I mean, if you're mentioning, like, a scholarship or something like that, and if you want to use your contributions in this repository as, like, as a… As a reference, I mean, feel free to do that, I… I cannot oppose any of that, because you did contributions.
**Yash Raghubanshi** 13:45 Okay.
No, I just need a clarification like that, so… Yeah.
**Francesco Gualazzi (OpenTelemetry)** 13:53 Quite good luck for that.
**Yash Raghubanshi** 13:56 No, no, just need a clarification.
**Francesco Gualazzi (OpenTelemetry)** 14:03 Thanks.
And, enjoy your evening, and, see you next time.
**Yash Raghubanshi** 14:09 Yeah. Bye, sir. Thank you.
**Francesco Gualazzi (OpenTelemetry)** 14:11 Bye, thanks.
**Yash Raghubanshi** 14:13 What?
