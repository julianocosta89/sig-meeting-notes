SIG: OpenTelemetry on Mainframes Weekly Sync
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Matt Hogstrom (Broadcom Corporation)** 18:53 Hi, Rudiger.
**Rüdiger Schulze (International Business Machines Corporation)** 18:58 Hey, Matt! That's, I didn't expect you anymore. That's great.
**Matt Hogstrom (Broadcom Corporation)** 19:03 Well, I apologize, I… I was on a call, and I'm like… I'm like, gosh, this is… this was supposed to be a short call, and I realized, oh my gosh, yeah, we went way over, so I'm… I'm late. Did you guys… are you guys done? Was Jim already here?
**Rüdiger Schulze (International Business Machines Corporation)** 19:16 No, Jim was not there, and obviously, Matt said, no, not Matt, Antoine said, his meeting is running over as well.
So I was hoping, actually, that he might join as well.
Maybe just a few things that I wanted to bring up, and maybe let's start with the first one. Looks like it would be actually good to do a voting if there's maybe a better time slot. As you can see, I'm sitting again in the car, which is also not the best way. And the reason why I ask is… I think we have now these PRs out there, and I think we will have more.
It would be good, actually, to turn this meeting into a work session, where in the end, we can at least say, okay, we approve this, or we want to rework this PR, we want to have a different naming. And I would put a vote to the Slack channel.
for me personally, Tuesday, same time wouldn't be so bad, but yeah, let's see what, you know, what other availability is, right?
**Matt Hogstrom (Broadcom Corporation)** 20:20 Yeah Tuesday… I'm just… I'm looking ahead. I would actually… vote for… I don't… where's Antoine located? Is he on the East Coast? West Coast?
**Rüdiger Schulze (International Business Machines Corporation)** 20:36 I'm not sure, actually. I would almost put him on the West Coast, but I don't know.
**Matt Hogstrom (Broadcom Corporation)** 20:41 I was gonna say, if you could move it, like, an hour earlier, like, to 11, that makes it, you know, well, just still kind of at the end of your workday.
Or make it 9 o'clock, something like that, Eastern. Yeah. It depends on where Antoine is at, because, I mean, it's… Obviously, the hard… You're 5, right? 5 or 6.
**Rüdiger Schulze (International Business Machines Corporation)** 21:02 It's 6622 now for us.
**Matt Hogstrom (Broadcom Corporation)** 21:06 Yeah, okay, so… well, at least for the teams that I have that are over in Prague, I try to meet with them, like, by 8 o'clock in the morning.
**Rüdiger Schulze (International Business Machines Corporation)** 21:16 Yeah.
**Matt Hogstrom (Broadcom Corporation)** 21:16 So it's still kind of midday for them, my day's just starting, and if I need somebody from the West Coast, then I make it more like 10.
**Rüdiger Schulze (International Business Machines Corporation)** 21:25 Yeah, yeah.
**Matt Hogstrom (Broadcom Corporation)** 21:27 But I think that would make, you know, or 9.30 Eastern, I would shoot for that, and that way it adjusts it to be a little bit better than, you always taking the short end of the stick.
**Rüdiger Schulze (International Business Machines Corporation)** 21:39 Yeah, and it actually works also better with my kids, if I have to put them, or take them somewhere.
**Matt Hogstrom (Broadcom Corporation)** 21:45 Yeah, I agree.
**Rüdiger Schulze (International Business Machines Corporation)** 21:46 Okay, good. The other two topics that I just wanted to briefly, touch on is… what are all my notes here? You ask about namespaces, and I had a few discussions. I'm not saying this is conclusive in any way.
I put a couple of other names there into the notes, so obviously Mainframe, and Mainframe is still… I would say, you know, one of the top choices. Somebody said C, just as a single letter. I'm not sure if this is convenient.
S390X, like you proposed, I'm actually wondering if there are other… Conventions which would also put the platform in front.
I… I think the platform is more put on as an architecture, as an attribute.
But yeah, we can revisit this. Then, Linux one…
**Matt Hogstrom (Broadcom Corporation)** 22:43 I mean, I'm okay with Mainframe, it's just… it's almost synonymous, it's like.
if you have Mainframe as the front, but then you want HMC, then you want ZOS, there needs to be some intermediate Regardless of whether you change it or not, you still need to qualify the domain that your data is… you're talking about, right? Yeah, right. HMC is different than ZOS is different than…
**Rüdiger Schulze (International Business Machines Corporation)** 23:06 What would you…
**Matt Hogstrom (Broadcom Corporation)** 23:07 I don't know if we ever do CVM.
**Rüdiger Schulze (International Business Machines Corporation)** 23:09 just MF as an abbreviation, is this something.
**Matt Hogstrom (Broadcom Corporation)** 23:13 That's good.
**Rüdiger Schulze (International Business Machines Corporation)** 23:14 That's good as well, okay.
**Matt Hogstrom (Broadcom Corporation)** 23:16 Yeah.
**Rüdiger Schulze (International Business Machines Corporation)** 23:17 Maybe put, just take, take proposals here.
Let me put this here, maybe that's… That's an option as well.
**Matt Hogstrom (Broadcom Corporation)** 23:24 Or just say, well, yeah, I could say IBM ZE, but that then makes it proprietary, right?
**Rüdiger Schulze (International Business Machines Corporation)** 23:30 Yeah, and I'm actually not a big, supporter of that. I actually wanted to have it more community-focused.
**Matt Hogstrom (Broadcom Corporation)** 23:39 Yeah.
**Rüdiger Schulze (International Business Machines Corporation)** 23:40 But yeah, let's see. Okay, I put a couple of, you know, I put also COS and TPS there, just to have… that we have a complete view, and then we can… we can make a conclusion on that moving forward, or a vote.
Right, and the other thing, just for your awareness, there is this tool, Wivo.
Which, actually, Wivo gives you quite good features for semantic conventions in general. You can also, you know, do live testing of your telemetry data, but the main focus here, obviously, is to generate the doc.
It has some sort of templates, this is a different repo than the semantic conventions, it's called OpenTelemetry Wivo Packages. I had some updates made there for refinements, now with the schema, too, we have… Version 2, we have also these… refinements, and I learned something there from the cement conventions team. So, obviously, the way I put the refinements in our repo, that's not completely according to the standard. I will update that probably during the week now.
Okay. But that shouldn't affect any revenues, or if you, you know, have somebody looking at the current PRs, it shouldn't, you know.
**Matt Hogstrom (Broadcom Corporation)** 24:58 Okay.
**Rüdiger Schulze (International Business Machines Corporation)** 24:59 the comments. It's more about how we, how we name these refinements.
Right.
That's all what I had for today. Obviously, getting into a mode where we, you know, if we have really an hour, then we can take a specific PR.
**Matt Hogstrom (Broadcom Corporation)** 25:17 Yeah.
Yeah, I think that would be helpful, and then, I don't know what is… I don't know what Jim's conflict was, if it was just a vacation or something.
**Rüdiger Schulze (International Business Machines Corporation)** 25:27 Yeah, actually, you were on Raleigh, right?
**Matt Hogstrom (Broadcom Corporation)** 25:32 Normally, I'm in Raleigh, I'm in Pittsburgh today.
**Rüdiger Schulze (International Business Machines Corporation)** 25:34 Okay.
I mean Jim somehow said that he is also in the New York area. I don't know about the weather, but it sounded like there's quite some winter storm.
Ongoing…
**Matt Hogstrom (Broadcom Corporation)** 25:46 That's possible. I know that it's, we got hit with a lot of rain ourselves, so maybe that was it. He said he was down there for Thanksgiving, maybe. I thought he was normally up, Up in, massachusetts, but maybe I was wrong. That was just an assumption on my part.
**Rüdiger Schulze (International Business Machines Corporation)** 26:03 Okay, good. Then I think we leave it for today, Matt. Thanks for joining.
**Matt Hogstrom (Broadcom Corporation)** 26:09 Oh, there's no problem, and as far as the kids' things go, I…
**Rüdiger Schulze (International Business Machines Corporation)** 26:12 Yeah.
**Matt Hogstrom (Broadcom Corporation)** 26:14 of it myself, so…
**Rüdiger Schulze (International Business Machines Corporation)** 26:15 Yeah, nope.
**Matt Hogstrom (Broadcom Corporation)** 26:16 No worries about that. If we can help get you out of that situation, happy to do it.
**Rüdiger Schulze (International Business Machines Corporation)** 26:20 Okay, thank you, then talk to you next week. Bye.
**Matt Hogstrom (Broadcom Corporation)** 26:22 Alright, by the way, hey, by the way, how's your Jurgen doing?
**Rüdiger Schulze (International Business Machines Corporation)** 26:25 Oh, he is doing well! Yeah, so, actually, I don't know how much you know, but we moved to a new location in Einingen, which is close by to our old location.
Okay. And, we are all sitting now on one floor. It's not like, you know, we had these offices with windows and usually just two people in one room, so it's more like that we have the big spaces now. And, he is doing well.
In fact, he is just organizing our Christmas concert at the location, so he is the… I don't know what the English name for this is, but he is the one who is actually having the… he is giving the tone, right?
**Matt Hogstrom (Broadcom Corporation)** 27:06 He's the conductor.
**Rüdiger Schulze (International Business Machines Corporation)** 27:07 He's the conductor, right?
**Matt Hogstrom (Broadcom Corporation)** 27:11 Okay, well, when you see them, tell them I said hey.
**Rüdiger Schulze (International Business Machines Corporation)** 27:13 Yeah, I would do that.
**Matt Hogstrom (Broadcom Corporation)** 27:15 Yeah, okay. And Enigan, is that where Main Store Concepts are?
**Rüdiger Schulze (International Business Machines Corporation)** 27:20 This is probably… this was, The storage location. No, this is a different location. This is.
**Matt Hogstrom (Broadcom Corporation)** 27:27 Oh, okay.
**Rüdiger Schulze (International Business Machines Corporation)** 27:28 lines, probably, but I don't even know if they still exist, to be honest.
Okay. So, I haven't followed what on the storage side is going on.
**Matt Hogstrom (Broadcom Corporation)** 27:38 Okay, alright, good enough.
**Rüdiger Schulze (International Business Machines Corporation)** 27:40 Okay, I will say hello to him.
**Matt Hogstrom (Broadcom Corporation)** 27:42 Alright.
**Rüdiger Schulze (International Business Machines Corporation)** 27:42 Okay?
**Matt Hogstrom (Broadcom Corporation)** 27:43 Thank you, Rudiger.
**Rüdiger Schulze (International Business Machines Corporation)** 27:44 Bet. Bye-bye. See you then next week. Bye.
**Matt Hogstrom (Broadcom Corporation)** 27:46 Yes, sir.
