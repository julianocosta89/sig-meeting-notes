SIG: Zig SIG
Date: 2026-12-09
Duration: 45 minutes
============================================================

## Zoom Recording Transcript

**Francesco Gualazzi (OpenTelemetry)** 00:46 Hello?
Hi, Giovanni.
**Giovanni Panice (IBM)** 00:51 Hey, hi, sorry.
**Francesco Gualazzi (OpenTelemetry)** 00:53 I signed, like, in the Linux Audition account.
**Giovanni Panice (IBM)** 00:59 sorry? What you said?
**Francesco Gualazzi (OpenTelemetry)** 01:02 Did you hear me okay, or is it too low?
**Giovanni Panice (IBM)** 01:04 Oh, no, yes, no, no, no, it's okay.
**Francesco Gualazzi (OpenTelemetry)** 01:05 I had to sign back in.
**Giovanni Panice (IBM)** 01:07 Oh, okay.
**Francesco Gualazzi (OpenTelemetry)** 01:08 Foundation account, because it was logged out, otherwise… Oh, okay.
**Giovanni Panice (IBM)** 01:11 Yes, me too, me too, me too, yes, okay. Me too. No, but, I mean, I was a bit unsure that, Yeah, it was the right meeting, because, like, one.
One weekend or another, I joined the previous link, so I don't know why.
**Francesco Gualazzi (OpenTelemetry)** 01:30 Yeah, the one.
No, there was a mess with the time zone, if I'm not mistaken.
**Giovanni Panice (IBM)** 01:35 Yeah.
**Francesco Gualazzi (OpenTelemetry)** 01:36 We are out of it.
And, how is the parenthood going instead?
**Giovanni Panice (IBM)** 01:41 nice. She has a kind of, multigura, I don't know how to say in English.
**Francesco Gualazzi (OpenTelemetry)** 01:50 Sore throat.
**Giovanni Panice (IBM)** 01:51 I'm excited.
And then we beat, you know, when, A bit sad.
**Francesco Gualazzi (OpenTelemetry)** 01:59 But who, who, which one? The daughter or the wife?
**Giovanni Panice (IBM)** 02:05 Love it.
**Francesco Gualazzi (OpenTelemetry)** 02:06 Depends who you're sad for.
**Giovanni Panice (IBM)** 02:09 Exactly.
**Francesco Gualazzi (OpenTelemetry)** 02:12 Anyways… Other than that, everything good.
**Giovanni Panice (IBM)** 02:21 Yes, cool. I'm gonna go driving back from, travel.
**Francesco Gualazzi (OpenTelemetry)** 02:28 Oh, where did you go?
**Giovanni Panice (IBM)** 02:29 Perugia.
**Francesco Gualazzi (OpenTelemetry)** 02:34 SCT.
Something funny.
A couple of times.
**Giovanni Panice (IBM)** 02:38 Sorry, can you repeat?
**Francesco Gualazzi (OpenTelemetry)** 02:40 I have a couple of friends there.
**Giovanni Panice (IBM)** 02:42 Okay.
It's a very.
**Francesco Gualazzi (OpenTelemetry)** 02:44 Not many.
**Giovanni Panice (IBM)** 02:44 Meetings.
Very nice.
**Francesco Gualazzi (OpenTelemetry)** 02:48 Alright, I don't know if Antoine will be joining, probably this is the one Tuesday where he's, Conflicting?
Meeting?
**Giovanni Panice (IBM)** 03:01 I don't know.
**Francesco Gualazzi (OpenTelemetry)** 03:02 I don't have much, I just wanted to say… To ask you if you were able to progress the conformance tasks in the…
**Giovanni Panice (IBM)** 03:13 Yes, I have one on me, which is related to, if I recall correctly, I plan to work this week on it, so… Let me check, So… the support for any value, attribute value, error map, byte empty. Yes, I think that I'll work on it on, this, week. I hope to have an, A solution for the end of the week.
So.
**Francesco Gualazzi (OpenTelemetry)** 03:51 Very good. One… One PR that I opened yesterday is fixing one of them.
**Giovanni Panice (IBM)** 03:59 Cool. We have, ABI, B, ABI, public API.
Meditation, no… Hmm.
Okay… Don't remember the…
**Francesco Gualazzi (OpenTelemetry)** 04:36 So, I commented one… so I was looking again at the alpha release, because again, we are approaching end of year, and I would like to gauge… How far we are.
**Giovanni Panice (IBM)** 04:49 Hmm.
**Francesco Gualazzi (OpenTelemetry)** 04:50 And, considering that my PR addresses number 186, then the… I think the biggest hurdle is just… the 126, or the one… That you are assigned.
No, it's not your sign, but the one that you volunteered.
**Giovanni Panice (IBM)** 05:11 Well, yeah.
**Francesco Gualazzi (OpenTelemetry)** 05:12 So… the SDK declarative configuration…
**Giovanni Panice (IBM)** 05:17 Can you share the screen so I can follow you.
It's possible.
**Francesco Gualazzi (OpenTelemetry)** 05:20 Excited for that.
No, it's.
**Giovanni Panice (IBM)** 05:26 Yeah.
Hmm?
**Francesco Gualazzi (OpenTelemetry)** 05:35 I think this is it, right? Do you see it? Oh, no.
**Giovanni Panice (IBM)** 05:39 Okay.
**Francesco Gualazzi (OpenTelemetry)** 05:40 Is it working? Okay.
I have limited, resources on mine.
**Giovanni Panice (IBM)** 05:45 No worries. So, this one is, the declarative configuration.
**Francesco Gualazzi (OpenTelemetry)** 05:50 Yeah, this is marked as a sub-issue.
**Giovanni Panice (IBM)** 05:53 Aww…
**Francesco Gualazzi (OpenTelemetry)** 05:54 I mean, unless… I don't know if the Claritis configuration is… part of, stable, stable, specific.
**Giovanni Panice (IBM)** 06:04 If I recall, yes, so…
**Francesco Gualazzi (OpenTelemetry)** 06:10 Yeah, it says the declarative configuration schema is stable. Parts of it that are still experimental are suffixed with slash develop. Okay, so this needs to also go… Unbelievable.
And by the way, Yash had offered this help here, but I… Completely missed this notification. Oops. I'm bad.
**Giovanni Panice (IBM)** 06:32 Okay, duh…
**Francesco Gualazzi (OpenTelemetry)** 06:34 I mean,
**Giovanni Panice (IBM)** 06:34 You can assign it to him.
**Francesco Gualazzi (OpenTelemetry)** 06:38 Yeah, yeah.
Maybe.
What is that?
Yeah, mine.
So, yeah, this one needs to be… Which, by the way, should not be too much, because, my friend, you should know.
I have a working YAML library that passes 100% of the tests of the YAML.
**Giovanni Panice (IBM)** 07:02 Absolutely.
**Francesco Gualazzi (OpenTelemetry)** 07:03 to test. Yeah.
Again, I have to admit, 50% of it… yeah, yeah, in Zig, yes. It's called yaml.zig. Actually, let me pass… Oh, wait, wait, wait, I should probably… I should probably put it in the… Indeed.
Oh my god.
I cannot speak. In the card. So here, I can say, Is that the clarity configuration.
**Giovanni Panice (IBM)** 07:26 B.
**Francesco Gualazzi (OpenTelemetry)** 07:26 Is… note… That.
B… How was that?
Able.
To build a fully… 2.2, YAML specification compliant.
Library for Zig 0.171 in here.
So if you look at the… if you look at this… Billing.
I'm gonna also share it here in the meeting.
**Giovanni Panice (IBM)** 08:01 And I can hear you.
**Francesco Gualazzi (OpenTelemetry)** 08:02 Yeah.
Okay. So I posted here also in the meeting chat, the library that I did. It's not too long ago that I, you know, really took a stab with clothes. With cloth onion.
End.
And yeah, and Claude did a very good job, because 50% of that I… no, more than 50… 70% of that I wrote it myself.
And, and no, and no use of cloud, but… the nasty part were those anchors… you know that YAML has this weird syntax where you can use, like, an ampersand, and then, A wildcards here.
**Giovanni Panice (IBM)** 08:45 So… so Yash said that you didn't, read the first two cards.
**Francesco Gualazzi (OpenTelemetry)** 08:54 No.
It's on my reading list, but I've never read it. It's nice that you have the book cover, so the paper cover.
**Giovanni Panice (IBM)** 09:01 Yeah, there are the two… the two first chapters that are related to passers, so…
**Francesco Gualazzi (OpenTelemetry)** 09:06 Okay.
**Giovanni Panice (IBM)** 09:08 Didn't…
**Francesco Gualazzi (OpenTelemetry)** 09:08 Did they do a second edition also of that one, or…
**Giovanni Panice (IBM)** 09:11 Should be, yes, the last one, yes.
**Francesco Gualazzi (OpenTelemetry)** 09:15 Let me see… That's a book that, it's been years that I'm in to read Crafting entirely.
**Giovanni Panice (IBM)** 09:22 Very nice. Crafting interpreter.
**Francesco Gualazzi (OpenTelemetry)** 09:24 Say it.
**Giovanni Panice (IBM)** 09:26 Very nice book.
**Francesco Gualazzi (OpenTelemetry)** 09:27 No, there is no second.
**Giovanni Panice (IBM)** 09:29 It's the last, the last one, so…
**Francesco Gualazzi (OpenTelemetry)** 09:32 The one and only, no?
**Giovanni Panice (IBM)** 09:34 They only do one, and the only… I don't see… I don't see any… any second edition inside, so…
**Francesco Gualazzi (OpenTelemetry)** 09:39 No, it must be the only, the only thing.
**Giovanni Panice (IBM)** 09:42 Yeah, probably, yes. I don't know.
**Francesco Gualazzi (OpenTelemetry)** 09:45 Okay.
Anyways, yeah, so, no, I haven't read that, but, but I was still able to do a decent parcel.
**Giovanni Panice (IBM)** 09:55 Yeah, the Chapter 6, Passing Inspressions.
**Francesco Gualazzi (OpenTelemetry)** 09:59 And Claude did the final touch by adding some,
**Giovanni Panice (IBM)** 10:04 Hmm.
**Francesco Gualazzi (OpenTelemetry)** 10:05 let's say, useful, but a bit obscure rules to make all the tests possible. So, now we have a fully conformant API, but I… say, I only understand 80% of the code, not 100%. So I probably should reread it once more, but at least it's working, it's out there. So, the point that we have to discuss is, just like we did with, Antoine's gRPC wrapper.
is it sustainable? Is it, like, is it a dependency that we want to… bring into each user of the SDK, Or no, because, you know, supply chain attacks, maintainability, right? So that becomes a single point of failure if the feature is a core one. But in this case, you know, SDK declaratory configuration is not Core, for sure, but it's also probably not used as much as gRPC, of course, which is the default.
So, yeah, we should just discuss that.
Mmm… Yeah, just to mention this, let me actually… Discussed.
**Giovanni Panice (IBM)** 11:23 Anyway, put your mouth near the microphone, because, I mean, sometimes I…
**Francesco Gualazzi (OpenTelemetry)** 11:30 Delaware. Okay.
**Giovanni Panice (IBM)** 11:31 No, because, I mean, your voice is cut because there is a… it's very strong, the noise cancelling, so… I know. Better, better, better.
**Francesco Gualazzi (OpenTelemetry)** 11:40 Is it better?
**Giovanni Panice (IBM)** 11:41 Yeah.
**Francesco Gualazzi (OpenTelemetry)** 11:42 Okay, so…
**Giovanni Panice (IBM)** 11:45 Yeah, we can discuss about that. So, honestly speaking, you know, I prefer to go ahead on the alpha, and then we, you know.
If there are things that we should, fix, or, I mean, I mean, it's a very big, Thing to do, so… it's okay for me to, to evaluate, how… what's next, so…
**Francesco Gualazzi (OpenTelemetry)** 12:11 Okay. So this one goes, should… I see.
**Giovanni Panice (IBM)** 12:17 I still see the tab related to SDK declarative configuration, if you are sharing something, okay.
Okay, so I can follow your opinion.
**Francesco Gualazzi (OpenTelemetry)** 12:30 Reclinative configuration, which is number, 14, if I'm not mistaken.
Yeah, 14. Number 14.
Feeling at that.
Damn.
Number 14… Should we allow… New dependency.
In… That would be… In Japan.
Press… yeah. Zig.
Okay, sorry, let me… So this is where I'll get them out.
slash hinge.
Let's see.
Yeah, there you go.
Okay.
Other than that, what's on your… what's on your mind?
**Giovanni Panice (IBM)** 13:41 Nothing, I need to discuss the stuff that you put on Slack, but I don't know if something that we should put on our.
**Francesco Gualazzi (OpenTelemetry)** 13:49 No, that's a good point, actually. Zig wrote about my internalance. So, the thing is, like, is this. Because… Because… Raub is such a core component of OpenTelemetry. I mean.
**Giovanni Panice (IBM)** 14:04 It's, it's.
**Francesco Gualazzi (OpenTelemetry)** 14:05 it's bolted into every part of OpenTelem, right?
**Giovanni Panice (IBM)** 14:08 Genius.
**Francesco Gualazzi (OpenTelemetry)** 14:09 the entire… the entire serialization is done with product. Unless, you know, for… even for the Avro, I don't know. No, I know, Avro has its own schema, I guess, but… Protobuff is, like, the default, and… And it's what most people will use.
So… I mean, unless you want to use JSON, but… Okay.
So, because there is no official support for gRPC, we already have this workaround with Antoine's library, which is not Inerrantly wrong, but it's not ideal.
A second relevant thing is… Zig Protob, which is a good, great piece of software by Laurent.
**Giovanni Panice (IBM)** 14:55 At the same.
**Francesco Gualazzi (OpenTelemetry)** 14:56 At the same time, Laurent seems to be by himself, in… maintaining this library, in fixing the bugs, reviewing the PRs, you know.
Basically, he didn't ask for it, but when I offered my and our help, he didn't say no. Actually, he said, please join the Discord.
And let's sink over there.
For me, as an individual, it's not… it's a no-brainer, like, I can jump in and also when I do my open source work, I can also do dedicate, you know, a tiny bit of that to Zig platform, like, triaging the issues, and Because I've worked on the codebase already, I've sent several, so I already contributed to the project. Now.
My question is, should we, as Zig Special Interest Group, be also devoting some official time to helping out the project? Because if there is no Zig protobuf, there is no SDK. So, when a new version of Zig comes out.
until we… we don't have a new Zig Protob version that supports it, we cannot even compile the SDK, let alone, you know, do a development, you know, so… It's a core dependency, and as such, my question is, should we try to invest In also helping out the creator, and apparently only maintainer.
What do you think?
**Giovanni Panice (IBM)** 16:31 Honestly, based on my experience, if we have some blocker that depends on the proto, So, to, yes, to Prado, we can, do some contribution, for sure, so…
**Francesco Gualazzi (OpenTelemetry)** 16:46 We've had this in the past, so…
**Giovanni Panice (IBM)** 16:48 Yes.
**Francesco Gualazzi (OpenTelemetry)** 16:49 The hex encoding of the… of the trace ID and span IDs has been going back and forth, you know, remember, we have had some… some issues with that, so… Yeah, that's the perfect case.
**Giovanni Panice (IBM)** 17:04 No, yes, but, you know, I think, also that, for sure, I mean, the… the time for this open source project is very tiny, because, I mean, it's always volunteering work, so, it's okay to get an end. In order to, I mean, to train a bit, to… to move on with our, with OpenTelemistry, it's okay, so… I'll, say that, key, I joined the, the Discord, and, let's see, let's see, issue by issue.
Okay.
This is my… my…
**Francesco Gualazzi (OpenTelemetry)** 17:49 We say no strict commitment, but…
**Giovanni Panice (IBM)** 17:52 Yeah.
**Francesco Gualazzi (OpenTelemetry)** 17:53 is, like, pressing on us, we try to contribute to steer the direction that we want.
**Giovanni Panice (IBM)** 18:02 Yeah, especially because, I mean, as I think that is a project which is with a single contributor, my suggestion, if there is no… It's, still, ongoing, I think, the decision around how to develop the things. Let's follow what we found on OpenTelemetry, and then jump, in a discussion with, I guess the name is Arwalk.
Yeah, go on. Nickname. Okay, go around, go down.
**Francesco Gualazzi (OpenTelemetry)** 18:38 So, more than other… than anything else, I'm worried about the bus factor, you know? So, if anyone… if none of… none of us is a maintainer for that library.
and… and Laurent… you know, goes away. We have to fork, basically, and…
**Giovanni Panice (IBM)** 19:01 Yeah.
**Francesco Gualazzi (OpenTelemetry)** 19:02 Nobody.
**Giovanni Panice (IBM)** 19:02 you know, you know, it's, you know, it's, it's normal, but, it's, a kind… I think that is a kind of, library which is… let me check, it's, It's personal, mostly, so we can only follow the… You know, we can do contribution, and then, Ask, Ron if it's okay for him, so… There is… what I'm saying is that there is no… it's a tiny library without any, you know, governance. I don't know if you get my point.
**Francesco Gualazzi (OpenTelemetry)** 19:41 Yeah, well, again, it's such a… it's such a small project, it's more for him, but big for us.
**Giovanni Panice (IBM)** 19:48 Big, big, big for us, and big for, I mean, honestly, for… for… if someone wants to work with Proto and Zig…
**Francesco Gualazzi (OpenTelemetry)** 19:58 I mean, there is… there is another… Well, it's not entirely functional, but there is another library that I found which also has gRPC. I found it over the weekend. It's this one? Baking… It's bad.
Yes… It's not this one.
You miss out on? I, I… Basking spot.
Besting spot… GRPC.
And there's also part of that.
Walmart and Codex?
So, the competing, let's say, the other… the alternative is this one.
But… I don't know, I mean, it doesn't seem to be… well, first of all, it seems to be entirely web-coded, but… No, if you look at the GitHub, there are two contributors, some random fork and Clone.
But…
**Giovanni Panice (IBM)** 21:09 Cool.
**Francesco Gualazzi (OpenTelemetry)** 21:11 She's not… he's not bad, but… In the air.
**Giovanni Panice (IBM)** 21:17 talking about reputation and, you know, commitment, is a bit, oh, I'm joking, but in any case, yes, we can, you know, step by step, I don't know, but if you… if you think that we should ask, to… to be maintainer,
**Francesco Gualazzi (OpenTelemetry)** 21:35 I had…
**Giovanni Panice (IBM)** 21:36 Maybe they are.
**Francesco Gualazzi (OpenTelemetry)** 21:36 asked.
**Giovanni Panice (IBM)** 21:37 Yeah.
**Francesco Gualazzi (OpenTelemetry)** 21:37 He was a little bit reluctant, honestly, but…
**Giovanni Panice (IBM)** 21:40 Exactly, so I, French, I was, I mean, I suppose that it was… this is the approach, without knowing that, so… No, but I mean, you know, when there are these kind of things, the suggestion is to keep… if we… I mean, my suggestion, from my experience, is to do a contribution when it's needed, and if Ron asks us some opinion related to, you know, the design direction, which is the most important things, we can.
**Francesco Gualazzi (OpenTelemetry)** 22:11 I'm gonna be.
**Giovanni Panice (IBM)** 22:11 there, for him. So, instead, if, he, I mean, is reluctant to… add some stuff that is a necessity for us, well… We can fork it, and
**Francesco Gualazzi (OpenTelemetry)** 22:25 Let's see.
Alright.
**Giovanni Panice (IBM)** 22:28 So, my opinion on the…
**Francesco Gualazzi (OpenTelemetry)** 22:30 That's good to me.
**Giovanni Panice (IBM)** 22:32 The license is… the license is also meat. The only thing… the only thing is, I mean, I see a copyright on our work, but I think that doesn't mean anything on that, so…
**Francesco Gualazzi (OpenTelemetry)** 22:45 Alright.
Good.
I… don't have anything else, I don't know about you.
**Giovanni Panice (IBM)** 22:53 From my side, and I think there is a Yash that joined the…
**Francesco Gualazzi (OpenTelemetry)** 22:58 Oh, I know Yash!
**Yash Raghubanshi** 22:59 Hi, how's a…
**Francesco Gualazzi (OpenTelemetry)** 23:00 Welcome.
**Giovanni Panice (IBM)** 23:01 Ayy.
How are you?
**Yash Raghubanshi** 23:04 Buy and so.
**Francesco Gualazzi (OpenTelemetry)** 23:07 It's the first time you two speak, right, Giovanni and Yash?
**Giovanni Panice (IBM)** 23:09 Yes, nice to meet you, Yash.
**Yash Raghubanshi** 23:12 Yeah.
And those are nice and water.
**Francesco Gualazzi (OpenTelemetry)** 23:16 And, yeah, yes, we were just discussing about, Zig Protobuff, and, If we want to contribute more formally to it, because it's such a core component of, of the Zig SDK.
And the… the outcome was that we… do not.
We will not have a formal commitment, but simply, you know, we try to contribute best effort if we need something from the library, which, right now, we don't… we don't have a necessity, specific necessity to… to steer.
**Yash Raghubanshi** 23:53 Okay.
**Francesco Gualazzi (OpenTelemetry)** 23:54 Other than that, I have actually one thing for you, Yash. And I left a comment right now in issue number 14. Oh yeah, I've seen. And apologies for missing your earlier comment on November 4th. It's been more than one month, but I completely missed that.
And, obviously, if you want to start working on that, please go ahead. So… yeah, if you have some bandwidth to spare, yeah, I'm happy to review what's gonna be… What's gonna be produced?
It is something that we still want to do for the… for the Alfare, so it is something that we should work on as soon as possible.
**Yash Raghubanshi** 24:43 Sure.
Okay.
**Francesco Gualazzi (OpenTelemetry)** 24:48 Yeah, basically this is what I was talking about.
Probably I will have to expand this a little bit.
So give it a little bit more context, but, mainly… mainly what we want to do is, Yeah, just ensure that we can parse the YAML that would be used to configure.
And then for the YAML parsing, we will discuss that it's fine for now if we use a piece of code that I built with the help of Claude.
Recently.
And this one, I released V1, like, yes, last week.
Yeah, when the 49s, 10 days ago.
And… and the cool thing about this is that it actually passes the entire YAML suite test, so… this is compliant, right? It was very satisfying to see all the greens down here, guys, I'm not gonna lie.
But without Claude, I wouldn't have been able to do it.
Anyways, so… yeah, if you want to start that, parsing should be done with this.
And then we probably need to create the configuration structures that we want to dispatch behavior with, so if I go and look at this one… There's probably going to be, let's see, environment variables… I think it's just, you know, mostly… attributes and gRPC and exporter configurations, right? I believe.
**Yash Raghubanshi** 26:36 Nuh.
**Francesco Gualazzi (OpenTelemetry)** 26:37 Oh, yes, service name, yeah, the usual stuff. Okay, so attributes, traces, yay.
Alright, so probably just gonna… This is probably the opportunity To extract a configuration component out of what's currently being used in OTLP. So, if we go… because my PR is actually changing that, because I needed to… Parce… signal-specific overrides, so I have a PR opened here.
Where I've been using, the configure in OTLP. Let me chat.
**Giovanni Panice (IBM)** 27:23 Sorry guys, I have to leave.
**Francesco Gualazzi (OpenTelemetry)** 27:25 Okay, thank you very much.
**Giovanni Panice (IBM)** 27:26 Bye.
**Francesco Gualazzi (OpenTelemetry)** 27:26 It expires.
**Giovanni Panice (IBM)** 27:27 to an extent, bye.
**Francesco Gualazzi (OpenTelemetry)** 27:29 So you see, I created this struct here, which lives inside config options.
Let me expand.
There's a thing in, in OTLP, that is called… config options, so I don't know why I don't… Yeah.
Yeah, here we go.
So, config options is really the entire layer, the entirety of fields that are needed to configure the exporter.
at least the OTLP exporter, both HTTP and gRPC. I guess the declarative configuration Is a chance to extract this to its own component, like, maybe a file, and then, like, a compilation unit on its own, like, configuration.
So then it can do the three layers, you know? So, it has to do environment, then YAML, then something else merging, right?
Welcome.
I… what I will do to… is the work your work, if you don't mind? I will try to, you know, write some design… Some… High-level design in the issue, and then we can get started from there.
So that would be number 14.
That's one.
**Yash Raghubanshi** 29:15 Yes.
**Francesco Gualazzi (OpenTelemetry)** 29:17 So, can I assign this to you, also?
**Yash Raghubanshi** 29:20 Yeah, true.
**Francesco Gualazzi (OpenTelemetry)** 29:21 Nice, okay, thanks.
All right, beautiful. So, actually, let me write this down.
Okay. England?
Everything good around, by the way?
**Yash Raghubanshi** 29:50 normal.
Like… Nothing. Currently, I have my ANSEM going on, so… Probably I'm busy and tears.
**Francesco Gualazzi (OpenTelemetry)** 29:58 It's okay. Don't worry, I mean, we're not pushing you to do anything, so take it easy, take your time… We have time, no, so we're not in a rush.
Okay.
**Yash Raghubanshi** 30:12 Okay.
**Francesco Gualazzi (OpenTelemetry)** 30:13 Beautiful.
Do you have any questions or topics to discuss?
**Yash Raghubanshi** 30:18 No, not it.
**Francesco Gualazzi (OpenTelemetry)** 30:20 Nice.
**Yash Raghubanshi** 30:21 If I have a problem on doing this issue, like, you assigned to me, then I can ask Kubate.
**Francesco Gualazzi (OpenTelemetry)** 30:27 Yeah, either via Slack or, you know, some… Okay. Some comments in the issue. I will try to look the issue more closely this time.
Awesome. Dan, I think this is the end of the meeting.
Thanks!
Enjoy the day!
**Yash Raghubanshi** 30:46 Bye.
**Francesco Gualazzi (OpenTelemetry)** 30:47 We have to fight.
**Yash Raghubanshi** 30:48 Nice.
