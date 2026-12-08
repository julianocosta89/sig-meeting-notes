SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-07
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Max Ind (Google LLC)** 02:35 Hello?
**Mikolaj Knap (Google LLC)** 02:37 Hello. I hope, I guess it's.
**Max Ind (Google LLC)** 02:40 Hey.
**Mikolaj Knap (Google LLC)** 02:40 I guess it's just us.
**Max Ind (Google LLC)** 02:42 It's just as. Okay, we have the Stability though.
**Mikolaj Knap (Google LLC)** 02:46 Okay. Well.
**Max Ind (Google LLC)** 02:50 Okay, so we're going home, I guess.
**Mikolaj Knap (Google LLC)** 02:53 Yeah, we could probably discuss.
**Max Ind (Google LLC)** 02:55 Are we…
**Mikolaj Knap (Google LLC)** 02:56 We can wait for, like, a minute or two. I was gonna say… I looked at the wording for Invoke Runner.
**Max Ind (Google LLC)** 03:04 Yeah.
**Mikolaj Knap (Google LLC)** 03:05 And it specifically says that Invoke Runner is supposed to be there if there's no workflow, workflow, workflow or agent.
**Max Ind (Google LLC)** 03:14 That's right.
**Mikolaj Knap (Google LLC)** 03:15 So it isn't an agent.
**Max Ind (Google LLC)** 03:22 If no.
**Mikolaj Knap (Google LLC)** 03:24 Yes, I, like, I checked the wording, I was so conf… because I was, like, going home, and I was so… I was, like, so confused, because there's no way that runner is agent. Like, it is… it is… like, it's… it's called invoke agent, but the actual semantics define it as specifically not being an agent.
So I don't know if that really helps.
**Max Ind (Google LLC)** 03:48 So, wait.
Because this is, I was writing it, but whatever.
I think it's, like, it should be, like, invoke agent… It should be invoke.
Wait, I'm looking for the exact…
**Mikolaj Knap (Google LLC)** 04:04 Let me find the ball.
**Max Ind (Google LLC)** 04:05 It's so confusing.
**Mikolaj Knap (Google LLC)** 04:08 Because I was going home and I just typed it into Google to see the search overview.
It's like, I asked, is Runner an agent? Is ADK Runner an agent? And, like, the first thing that popped up was no.
**Max Ind (Google LLC)** 04:19 Okay.
**Mikolaj Knap (Google LLC)** 04:21 Here.
**Max Ind (Google LLC)** 04:26 Okay, I don't think it matters that much. I found it. I don't think it matters that much because, Because then, you still get the… You still get the… Main agent is under the root agent.
**Mikolaj Knap (Google LLC)** 04:42 Yeah, okay, maybe, I don't know, okay, it doesn't help, it just doesn't… it doesn't make it fully dead, but whatever.
**Max Ind (Google LLC)** 04:49 It's… Sure.
**Mikolaj Knap (Google LLC)** 04:51 But if there's no subconf, we can do this tomorrow!
**Max Ind (Google LLC)** 04:59 Oh yeah, wait, tomorrow is Tuesday, which is our meeting.
**Mikolaj Knap (Google LLC)** 05:05 I mean.
After an hour.
**Max Ind (Google LLC)** 05:08 Sorry?
**Mikolaj Knap (Google LLC)** 05:09 You don't have to be for an hour.
**Max Ind (Google LLC)** 05:10 That's… that's true. We don't… I'm definitely not gonna be there for an hour.
100%.
**Mikolaj Knap (Google LLC)** 05:18 Or we could go Friday. I don't mind anyway.
**Max Ind (Google LLC)** 05:21 Yep.
That's also possible. Okay, anyway… I'm gonna, I guess I'm just gonna message with Miwa offline and see if she… It's gonna… she's in Atlanta?
**Mikolaj Knap (Google LLC)** 05:34 Waterloo.
**Max Ind (Google LLC)** 05:36 Waterloo. Okay.
**Mikolaj Knap (Google LLC)** 05:37 Let me double check that if that's actually fine. It's a Chicago town, I think it's like.
I think it's two hours or one hour from New York, so…
**Max Ind (Google LLC)** 05:47 That's what… anyway, it's, anyway, that's… it's fine, I think.
**Mikolaj Knap (Google LLC)** 05:55 It's fun, and tomorrow, probably, she'll also be busy, so, you know.
**Max Ind (Google LLC)** 06:00 Okay. Yeah, how long… what's that event name, and how did you even find out about it?
**Mikolaj Knap (Google LLC)** 06:05 It was, I found out about it because of your dog.
For conformance, they linked the summit document there.
And it's until Thursday, so… yeah.
**Max Ind (Google LLC)** 06:19 Okay.
Oh, yeah. Until Thursday or until Tuesday?
**Mikolaj Knap (Google LLC)** 06:25 No, until Tuesday, but she's in Waterloo until…
**Max Ind (Google LLC)** 06:30 Until first AI, okay.
Hmm, okay, sure.
**Mikolaj Knap (Google LLC)** 06:36 Yeah, time to think.
**Max Ind (Google LLC)** 06:39 Yep.
**Mikolaj Knap (Google LLC)** 06:39 Okay, okay, good. Okay.
**Max Ind (Google LLC)** 06:42 Yeah, we can go.
**Mikolaj Knap (Google LLC)** 06:43 Okay, sounds good. Alright, see you tomorrow. Yeah, see you tomorrow. Yeah.
**Max Ind (Google LLC)** 06:49 Bye bye.
**Mikolaj Knap (Google LLC)** 06:50 Bye-bye.
