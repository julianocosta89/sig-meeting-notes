SIG: Swift SIG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Nacho Bonafonte** 00:56 Oh, bloody mess.
Hi, Jos?
Welcome to the… Strive SIG meeting.
**Josh Suereth (Google LLC)** 02:16 Hey, yeah, sorry if I introduce myself quick.
Can you hear me?
**Nacho Bonafonte** 02:24 Yeah, yeah, you… we can clear you.
**Josh Suereth (Google LLC)** 02:29 Yeah, I just want to say hi, and thanks, thanks for having me. I'm the, I'm the new governance committee liaison for the Swift SIG, so here to help answer questions, or wanted to say hi and be a friendly face. I have a lot of conflicts with this time, so I'm probably only going to make it about once a month, is my guess. But really looking forward to seeing what you guys are up to and how I can help.
**Nacho Bonafonte** 02:50 Okay, yeah, great, yeah.
That will be, more frequent than what we were using.
In this… in this SIG, so yeah, that sounds great.
**Josh Suereth (Google LLC)** 03:02 Oh, and I am available on chat, in Slack, so, like, feel free to ping me anytime. Like, not even during SIG Meetings if you need me.
**Nacho Bonafonte** 03:13 Okay, so I think we are, all of us.
At least the usual suspects already, right?
so, yeah.
And that means, this document… Yeah, last week, I couldn't join, so probably… I don't… I have seen that it was a short meeting, with… the people here, so… Yeah, anything that, from last week that… You think should be from these topics?
Yeah, you drop early, and Billy was looking for comments for this PR.
that PR was already approved, merged?
Yes, it was March, right?
**Billy Zhou** 04:15 Yeah, it was merged. I have a bunch of, stuff, like, I need to raise, over for my fork, I fell a little behind on the contributions, but, like, I hacked together, like, things like, session replay, jitter, I got a lot of the, It's like, I also did a lot of the, like, debugging environments, like the lab tools instrumented, that may… like, that may be able to, like, be put in the repo somewhere. It's, like, a little different than, you know, everything else is, like, you know, at runtime, but, maybe some of the lab tools can also go in here, because it's, like, useful stuff.
Yeah, there's just a bunch of stuff in flight that I need to raise, that I have on my fork.
So, I'll just ping you guys.
**Nacho Bonafonte** 05:12 Okay, yeah.
Great, so… Okay, yeah, apart from new topics, yes, I think I… we should… probably do a quick introduction of the people in this meeting, to yours. I can… I don't know if you prefer to, present yourself.
I… if not, I can… I can more or less say, Yeah, I'm… I'm Nacho the maintainer, of… With… in theory, we are three maintainers, but as I told you, just… just… sorry, two of them have been very busy with changes in their jobs, during this, half… last half of the year, so… yeah, they are a bit disappeared, but we… we… we try to… to keep up. Also, another person who helped a lot in the past, who's been not… has been joining a bit more, but he's still… he's… he has some, yeah, personal duties that, were difficult for him. So, yeah, it has been… quite a long time, also. The rest of the people you see here, except for Vladimir, all of them are, currently approvers in the, in the project.
Vladimir helps us a lot, having the deep knowledge and the deep contacts there for helping, with some of the things here, but, I, I can let the rest of the people to present if they want, Here.
**Vladimir Kukushkin (Apple)** 06:55 I guess I can go, as Nacho has mentioned me already, I am Vladimir, Workframpo.
I'm in what could be an unusual Team Swift server ecosystem. We work on the open source Swift packages.
And I mostly, contribute from the Swift Observability APIs, packages with local metrics, distributed tracing, how they connect to the OpenTelemetry SDK, yeah.
**Billy Zhou** 07:27 Yeah, sure, I'll go next. My name's Billy, I'm… I came from AWS, and, now I just joined a startup called, Rebel. But, still making my, contributions there, and, Yeah, nice to meet you.
**Josh Suereth (Google LLC)** 07:49 Nice to meet you both, yeah.
**Nacho Bonafonte** 07:52 Yeah.
**Ben Joseph** 07:53 I can go next. Hi, my name is Ben. I work at Grafana on the mobile observability.
Yeah, I'm based out of Toronto.
Primarily an Android developer, but, like, working across the board right now.
Cool. Okay.
**Josh Suereth (Google LLC)** 08:14 I forgot to mention, I'm out of Pittsburgh, so not too far from Toronto.
It's about, like… I was just up that way, by the way, in Waterloo.
Like, last week, so…
**Ben Joseph** 08:23 Oh, yeah, that's… that's very close by.
**Josh Suereth (Google LLC)** 08:26 I agree.
**Vishwan aranha** 08:27 Next, I'm Vishwan, I work with Ben in Grafana, and I… I was initially an Android developer, but now I have been a staff mobile engineer for Grafana for, like, over 7 months now.
I'm from Saratoga Springs, New York.
**Josh Suereth (Google LLC)** 08:44 Oh, cool. Cool.
**Nacho Bonafonte** 08:47 Yeah, I forgot to say, I… I work, for CrowdStrike, but… None of my time at CrossFit is on this project, so I do it currently on my free time.
Only.
And, yeah.
And yeah, basically, I… the first set of code, I wrote it and contributed to the community, and since then, I have tried to help maintain it, but yeah, I… I am usually extremely low on time for this. I usually connect. Before joining my job every morning.
But yeah, don't have, lots of time currently, so yeah, we will have to… rethink a bit, what to do, when… when next year comes, in terms of, maintainers and helping people. But these guys here have been really helping a lot during these last months.
or, yeah, reviewing, creating peers, and reviewing, and helping a lot with that, and coming to all the meetings of that, that, that has been great. He has to say.
So, For the rest of the new topics, we have something dangling here. It's the release of B3.
It has been in pre-release for… several, weeks now, I think three, if I'm not wrong.
as we… as we have Thanksgiving in between, probably, I don't know if you have had time testing it.
We have not received any bad feedback about it.
So, did you have any bad feedback or not? If not, I think we should.
Release it.
And… Fix whatever appears, if that's the case, right?
And we… Any objection about that?
**Vishwan aranha** 10:46 It sounds good. No feedback is good feedback, I guess.
**Nacho Bonafonte** 10:48 Yeah, that's right, we cannot… So, let's see… Yeah, okay… Maybe I can do it already from here.
I mean, it's like a… coming to version 3 is like a big change, right? We really changed lots of things, thanks to these guys.
I want to repeat again. So, yeah, probably, do we need now life? I, I, I, I think the release notes are quite complete, and yeah, and… Most of you are stunked here.
I think I didn't forget any one of you. If I did, sorry. Desperate whamping.
Oh, sorry, I just detected I forgot this one, sorry, you are not here, right?
No. Oh, yeah, yeah, yeah, sorry, yeah.
So cute.
That's great, yeah. Yeah, so I… the thing that you're… Alias is not exactly your name, it's a…
**Vishwan aranha** 12:00 It's my last year.
**Nacho Bonafonte** 12:01 Someday.
**Vishwan aranha** 12:02 Yeah.
**Nacho Bonafonte** 12:04 So let me… Okay.
We are officially released now. Great.
Okay… So… Once that, we can still start working on the next one.
But yeah, this has been… it has many, many, many changes. I think, yeah, some of them are really good, and also we unified, again, the repository.
Which I think has really given us back a lot of… time for maintenance and for keeping things in order. So yeah, that was something we really needed. Shown, how fast it has been working recently, so that's great.
More. We had also during this week, basically, I think, or maybe starting the last one, but I couldn't join, last meeting.
We, we had a security, security concern in OpenTremetry Swift Core.
Does it… this is this one here?
Yeah, there is, the W333C trace context, put grass with malform trace parent header. That's fixed in version 3.
And as you know, this is the repository we wanted to just close, right? As… as we say here. So, I mean, anyone who… because, as the RTMS says.
Clearly, this is post, and move to the other library.
I don't know, yeah. I have offered… They have been asking about it at the maintainers, just knows. And I have offered fixing it and maybe creating a 2.6.1 here, if anyone can take that. This is fixed already in the main repo, so it's just backporting here and releasing a 2.6.1.
The bad thing is that Cocoa pots.
Won't be supported because it's already… Rosen?
So, that's bad news for CocoaPots users, because we cannot report anything more to CocoaPods, but… We might… release that small fix, or we can just don't do it, and just ask them to move to 3.0 in the main repository, and just write his answer.
Yes.
**Josh Suereth (Google LLC)** 14:42 Yeah, yeah, just because it's… we probably should talk a little bit about that thread in the community, about archiving your Swift Core repo as well. Yeah, I think releasing 2.6.1 is good. I want to understand the CocoaPod and the 2.6.1 release with the merge. Are you the… Where you've moved all of your modules to the same repo.
Is that only available for 3.0, or are you able to actually, like, release a 2.6.1 with that?
I'm just kind of curious for you on mate, no? Okay.
**Nacho Bonafonte** 15:14 Yeah, it is something that we have changed with 3.0 again. It was originally in that other repository, everything was there.
and the problem was that Some users of the library But never… reported… never held back anything, to this project, just for clarity. They asked that that had to be in a different repository because the spec said so, which… the spec says it has to be in different dependencies, and that was… but the main problem was, that the dependencies in the Swift Package Manager, that is the way we, distribute the project, Downloaded all the dependencies of all the… projects and all the supporters and all the third-party libraries that were included in the package. So it made their CAIC download many things when building. So for us, I don't know if you were in the Committee already, like, one or two years ago.
Yeah, they even opened a, a… breaking spec, with us, because they tried to force us, to have that separated, so we moved that. But that brought so many maintenance problems that we put it back into 3.0. And also, we added a new thing that comes with Swift now.
that allows to just download whatever you want to download. That's something that Apple Added more recently.
And that's one of the reasons we also moved and changed to 3.0.
So that's the reason we moved it out, and why we have moved it back, because maintenance with two projects and not having many resources on people, was a complete nightmare.
So that's the reason. So, originally, it was… In one repo, we had to move it to a second repo. But most of the people use directly the main repo now, and was already doing that, because only the API and the SDK were in the core repo. So everyone Who was not… implementing their own SDK, or their own everything on top of the very basic SDK. If they had any kind of exporter, or genetic exporter, or instrumentation, or whatever they had, they had to also… they were including that, but through the main repository. So, for those people only, Changing the version will… Change it automatically, because they don't need to… To change the… the link to the core repo, because it comes through the main repo.
I don't know if I explained correctly. Yeah, so, you're…
**Josh Suereth (Google LLC)** 18:10 Yeah, yeah, that makes a lot of sense. Okay, so, yeah, for context, who I am, I used to be on the technical committee for, like, 4 years or something, and I sat down in June, and then I joined the governance committee, just recently, in, like, October, November, after the election.
So I… I'm familiar with the, technical committee side, and, yeah, now I'm your liaison from a governance committee, just like project management, project help, that sort of thing, what we can do to help out here. So the… the… The technical reason why the split is there is actually… that is a hard requirement for OpenTelemetry APIs and SDKs, but it's not… it doesn't have to be GitHub, and so from what I understand.
With your new thing, where you can actually, like, take from the same repository and just take a piece of what's compiled, that's…
**Nacho Bonafonte** 18:55 Yeah.
**Josh Suereth (Google LLC)** 18:55 That's exactly.
**Nacho Bonafonte** 18:56 Yeah, that is right. Yeah, but they forced us to move it out.
Because… and it was people that were in the governance and were in Datadog. It was Datadoc. I worked in Datadoc years ago.
**Josh Suereth (Google LLC)** 19:08 Fuck.
**Nacho Bonafonte** 19:09 The thing is that they forced us to have a different repository, because if not, they even open a… I don't know, it was, like, a official, complaint about the SIGH.
not having that is indifferent, because, data.wa person is in the committee, and it has a high level, and tried to… to create a lot of problems to us. So we finally did it, just because of all the burn, maintenance, burned, and all the problems they created us. But it was a failure for the project.
So, yeah, so…
**Josh Suereth (Google LLC)** 19:44 Yeah, the context here, though, like, I want to make sure the spirit of the spec, to me, is what's important, like, what we're trying to do in the ecosystem. Yeah.
**Nacho Bonafonte** 19:51 I mean, we support it, I know. You currently can only take API, SDK, and always have had that separated in the same repository, but as a different target, so you can only depend on one of those, yes.
**Josh Suereth (Google LLC)** 20:06 So here's the implication for you as maintainers, right? The API, our stability requirements, if you call it stable, is 3 years of fixes.
backported. 3 years, right?
**Nacho Bonafonte** 20:17 Okay.
**Josh Suereth (Google LLC)** 20:18 the SDK is only a year.
And if you need to, like, redo your SDK or rebuild it, the idea is that your users when they depend on the API pieces, it's very clear to them what's API and what's SDK, so that people know, if I rely on the API, and I'm only doing API-ish things, like, my code won't change, and writing instrumentation into other pieces, embedded everywhere, right, it's safe for me to take that dependency.
Like, that's… that's the goal, right?
The SDK, if you guys need to re-architect it, or make 2.0s, 3.0s, 4.0s, whatever, to change its performance characteristics, or, like, rethink it as you go on, we want you to be able to do that, and that's why it's, like, a one-year release, maintenance cycle for the SDK versus the API. So we want to make sure everyone can depend on the API and we don't break it, so that we can get instrumentation everywhere.
And the SDK is, like, that's where we want you focusing on your core maintenance burden and things. So the API needs to be very, very lightweight, you know, really easy to download and that kind of stuff. If you're seeing maintenance burden because of the GitHub split, I'm fine putting it together, but I just want to call out with your… process and performance, right? Or your process and release cycle. I just want to make sure you're set up for success there, because if you release them all with the same version numbers.
And you ever need to bump the SDK, like, implementation.
Right? That requires a major version comp.
But the API, you would have to keep providing the API for that full 3 years in our, like, release management cycle. That's, like, the goal that we have. So, What I want is just to make sure you guys are aware of that commitment.
And that, like, you have signed up for that with, like, how you're expecting things to go. That's why, in that thread, Nacho, we, I mentioned the versioning and releasing markdown file, where you can say, here's how we do our maintenance.
Again, the goal is people depend on your API, and that you can change your SDK implementation as needed. That's what we're trying to go for here.
And so I don't want to do just the letter of the law, I want to do the spirit as we talk about this. Like, in my mind, you having one repo versus two isn't important. As long as people can depend on the API, there can be alternative SDK implementations.
And that we are abiding by, like, the stability policies we have, because if we don't have those policies, people won't depend on us, right? That's what we saw previously. So those are the important things here.
And I don't want that to get lost in all this discussion. So, from my perspective, as long as you guys have a, you know, this release.
the new setup, you guys understand what it means to have breaking dependencies, when you can break the OpenTelemetry versioning policy rules around APIs.
And you're comfortable with them.
Right? Like, you're signing up and saying, yeah, this works for us, this is good. You can write that file to say what that looks like for this project, however you guys want to fit into, again, the spirit of it.
Not necessarily exactly how it's written.
You can go to one repo, not a problem.
However, for existing people, that split where you went to another repo and came back, we do have to sort out what the hell we're going to do with that. And, I want to be reasonable here, personally, so I'm willing to advocate, we can have discussions.
if you guys release at 2.6.1, I think that'd be great for the vulnerability patch, and if you take that approach for vulnerability patches for the next, you know, end amount of time as people move.
to, 3.0. The other thing I want to call out is if you don't have, like, download statistics or whatever, we can actually guide our deprecation policy by that as well. Even though we say we will keep, you know, release 2.6 stable for X amount of time after you mark it deprecated.
If nobody is downloading it.
at all, or they're always downloading it through some other means that you are keeping stable, the important part is they have a channel where they're getting security fixes, right? So that, again, the goal is they depend on the API.
I think a lot of this is probably communication and writing, because I don't think a lot of people know how the Swift ecosystem works. I'm still learning from you guys and from discussions.
the last time I touched Swift was, like, way back in 2000… some… 2010, 15, or maybe, maybe, maybe 14 even? So it's been a while for me, I'm, like, really out of date. So if you guys can help us understand the Swift ecosystem, I think it's just a communication barrier.
**Billy Zhou** 24:51 Did this impact some of your, like, projects or, services? Is that where this is all coming from, Josh?
**Josh Suereth (Google LLC)** 24:59 Did this impact some of my projects and services? No, no, I'm trying…
**Billy Zhou** 25:03 So, we're just gonna work backwards from, like, you know, customer issue. This project's still in, you know, kind of early stages, sometimes… Like, it's these, you know, those best practices you listed are, you know, obviously, really important, But we haven't really had many reach-outs, you know, about The friction's there.
**Josh Suereth (Google LLC)** 25:28 This… so… I'm here as the Open Telemetry Operator, or Open Telemetry Governance Committee, around, like, what are the standards are. So, if a project in OpenTelemetry wants to declare itself as stable, there's a bar that we set.
If you guys want to reduce and say, we're beta, we're not stable, none of that applies. You can do whatever, right? So, but it's if you say, we're stable, and you start getting people to depend on you, we have a bar that you need to meet as maintainers. So that's all I want to make sure that you understand what that bar is, and that we're signed up for that bar.
Because it… when you look at the documentation, when you look at, like, what's public, it does say that OpenTelemetry Swift is stable, so you're in scope for our stability policies. Now, has anyone complained? No, I think a lot of this is two things. I think a lot of this is all theoretical, and a lot of this is people with, people talking past each other a little bit, is what I'm seeing in this community issue. So.
what I'm asking for from the SIG is if you tell us how you guys are maintaining compatibility and stability, I think that resolves a lot of this, and I'm happy to advocate for you guys, both in the GC and in the TC, in our discussions with them for, like, what you need to do this. But I do want to make sure you understand, like, the bar, right? Like, what the bar is for… that OpenTelemetry holds before you can say, I'm stable in the OTEL ecosystem, right?
**Billy Zhou** 26:55 Yeah, yeah, that makes sense, and I think some of the maintainers probably have the adoption metrics. It's kind of hard to get it for this Lyft ecosystem, but, I think you can just count the number of gate clones. Nacho, do you have access to those numbers?
**Nacho Bonafonte** 27:12 No, I don't know.
**Billy Zhou** 27:14 Really? Oh, okay. It's probably just in the settings tab. I can check if I have it too, but,
**Nacho Bonafonte** 27:20 I have… if you tell me how to get there…
**Billy Zhou** 27:25 In Insights… oh, actually, I can see it, too. Wait, let me double-check that.
Oh, I can see it, too.
A lot of Gitcoins. Gitcoins are pretty healthy. Let's check, let's check core… Cool, Core is actually still getting cloned.
That's really interesting.
And it's getting cloned more than… In the main reboot.
Is that…
**Nacho Bonafonte** 28:20 Where does it show in?
**Billy Zhou** 28:22 Yeah, I can show you the links. I think all the approvers have access to this page.
Yeah, based on this data, I think we do have to keep patching it then.
Because it's, it's actually still getting cloned.
**Nacho Bonafonte** 28:39 But isn't it because the main repository Downloads it.
You know what I mean?
**Billy Zhou** 28:45 I don't think the main repository depends on it anymore, does it?
Let me double.
**Nacho Bonafonte** 28:50 I mean, not currently, but for 2.6, it does, right? Because it takes API and SDK from here.
**Billy Zhou** 28:59 For 2.6, let me see if we can…
**Nacho Bonafonte** 29:04 All the public releases now?
**Josh Suereth (Google LLC)** 29:06 Oh.
**Nacho Bonafonte** 29:07 That, like, the main repository, need to download this.
**Josh Suereth (Google LLC)** 29:10 One thing I want to say real quick is I'd be careful Showing your screen on a publicly recorded meeting with private security vulnerability things, just FYI. If you want to have that discussion, I would… I would use a private Zoom call, if you're going to show private vulnerabilities, just as a context, and I saw one of those fly past, so…
**Billy Zhou** 29:33 Okay, yeah, good shout-out, yeah.
**Nacho Bonafonte** 29:36 I… in my… Okay. Oh, this one? The report? Okay, but it's in the document, the link, right? But yeah, probably.
Okay.
Yeah, I don't know, I think that the traffic that comes now here, it's from…
**Billy Zhou** 29:53 Okay, thanks.
**Nacho Bonafonte** 29:54 to… from the main repository, to be honest. I think…
**Billy Zhou** 29:59 I see.
**Nacho Bonafonte** 30:00 Because it has to download from here, currently.
so, yeah, that's… I, I would like to probably… oh, I'm… I think… Can you see me?
**Billy Zhou** 30:17 Yeah, yeah, we… yeah.
**Nacho Bonafonte** 30:19 Okay.
**Billy Zhou** 30:21 Yeah, I guess based on this, yeah, we should just keep, you know, patching it, Should be no problem.
**Nacho Bonafonte** 30:28 Sorry, I have to… My thumb is just… frozen.
I have to restart, sorry.
**Josh Suereth (Google LLC)** 30:47 Yeah, so, again, we're not trying to be onerous here, like, it's… it's just a matter of… it did, it did end up getting created to get released. I understand it's, like, a pain, and we are in the AI vulnerability apocalypse right now, where everybody, like.
what can I say publicly? Let's say you're not on a project that got, like, a dump of 300 vulnerabilities, so you're doing pretty good.
just for context of, like, how much those are going. But from a… from an OTEL standpoint, the thing that we want is that if somebody takes a dependency on the API, Right? There's no risk to them, they don't get a lot of churn. If we mark it as stable, there's no fear in taking that dependency. So, from that standpoint, like, policy-wise, if you've marked it as stable, cutting to 2.6.1, I would recommend, and I think that sounds like it needs to be in both repositories, but let's try to archive the 2.6.1 Swift core as soon as we can. The concern from the TC is that, and I'm trying to get you guys the link, the current rule for security, and stability is that you would maintain that API for a full 3 years.
Yeah, and so, like, let's have… let's actually negotiate that and what that looks like, because if it's just doing, like, back-pointed security patches, maybe that's okay.
I don't know if you guys are gonna get flooded with the same flood we saw when Anthropic, like, opened up their OSS scanner thing, but I don't want this to just cripple the SIG, you know what I mean? So let's have it…
**Billy Zhou** 32:23 I think it's going to. I think based on the numbers we just saw, this is definitely something we should do. If it was, like, down to zero, I would have, like, you know, definitely appealed to, like, you know, go in a different direction, but, you know, I think the numbers for themselves, and it shouldn't be too big of a problem.
**Josh Suereth (Google LLC)** 32:40 Cool. And then, if you guys can make the versioning stability doc on how… like… the other thing to kill the Swift Core repo so that you don't get people complaining about not having a separate API SDK repo, just… I would write that version instability document that's recommended in here.
About how you're planning to do compatibility and stability and all that junk, and what it means in Swift, and then we can use that to kind of, like, answer when the TC is like, oh, you have to do it this way, but it's… they don't understand Swift, we can push back, right?
Alright, I do need to drop apologies, I will be here again in a month, so that's my plan, and I'll be available online if you want to chat with me. I'm on the Hotel Swift, CNCF Slack channel. I don't do anything, but I'm there if you need me.
Send me a message.
**Nacho Bonafonte** 33:37 Thinking if it will be better for us, just put everything in development instead of in a stable.
And…
**Billy Zhou** 33:44 Yeah, that could be another.
**Nacho Bonafonte** 33:44 Only… Yeah.
**Billy Zhou** 33:46 I don't really care about the civil status either,
**Nacho Bonafonte** 33:49 I don't know, what, you know, what you are doing now, in order, but… Yeah.
**Josh Suereth (Google LLC)** 33:56 if you guys want flexibility to make a lot of changes quickly and kind of figure out what this needs to look like, I would recommend staying in development.
Again, the idea behind splitting the API and the SDK is you can have the API be in stable, and people take dependencies on the stable piece, and you have a development piece that you can do crazy stuff with, right? But it really depends where you are with the maturity and health of the ecosystem, how much adoption you have. If you think it's pretty light.
You know, that's… Sustain development makes sense, because you can move faster and meet where people are, what they need, make changes quicker, that sort of thing.
**Billy Zhou** 34:36 I think that makes a lot of sense. We should definitely discuss, yeah, stable API development, you know, SDK. That makes a lot of sense.
**Nacho Bonafonte** 34:45 Yeah, the main problem about the 3 years development is if we maintain an old version, probably the tools from Apple doesn't support that old version anymore.
just building or testing means that you need an old machine with an old version of Xcode, with an old version of… That's gonna be a nightmare for sure.
I think we can just say we are in development mode, and it will be… I don't know. For those who use it in their production code, we try to keep stability in the versions and just Create… just increasing depression when there is a breaking change.
Trying not to do breaking change, and just adding minor updates, or major updates, or just following that.
I don't know.
**Josh Suereth (Google LLC)** 35:37 I do want to call out that the version number you use for your, like, CocoaPods or whatever, that does not have to… like, you can have a version stability requirement on your version numbers there that you give users, which is different than the OTEL versioning rule. Like, that's fine.
It's better when they line up, but, like, that's… again, that's fine. So, if you want to say, we keep our things stable within a major version number, but we will break faster than OTEL's policy allows, so we're in development, you're fine.
Right.
**Nacho Bonafonte** 36:12 Okay, yeah, I think we have to talk a bit about that, and think a bit more. Yeah, thanks.
**Josh Suereth (Google LLC)** 36:17 Great, thank you all, nice to meet you all. Hopefully we can resolve this quickly, yeah. It's funny, the first time I meet you is there's an issue, and apologies, I wanted to meet you before we had an issue, but yeah, we'll get through it.
I'll see ya.
**Billy Zhou** 36:30 Yeah, small potatoes. Thanks. Thanks, Josh.
**Nacho Bonafonte** 36:33 Yeah.
**Billy Zhou** 36:37 Yeah.
**Nacho Bonafonte** 36:38 Okay, so anyone, wants to take that, I… Just to be sure you have access there.
It's already solved in the main repository. If you want to take that PR, we will just merge it when ready, and release at 2.6.1 of core.
And regarding the rest of stability, I think we need to talk a bit, or… I don't know where we appear as stable or not stable. I'm sure when we started this, there was not that rule of stability, or the three years thing, yeah, I don't know.
We have been for so long here that they changed the laws without, you know… if you are not The whole day following what they decide is a bit difficult to follow them.
Especially if no one tells you about that.
So, great.
So, anyone wants to take that, it should be an easy PR if you want. If not.
**Billy Zhou** 37:40 Yeah, I have to do some PRs this afternoon, so I can take that. I do have to drop, I have to go to a dentist appointment, but…
**Nacho Bonafonte** 37:46 Ca- can you, can you… Check if you can access that… the… the pointer.
Oh, wow. The link I posted? Maybe you don't have access, I don't know.
**Billy Zhou** 37:58 Yep, that's it. Could you paste it in the chat? I don't have the.
**Nacho Bonafonte** 38:01 It's… it's in the… in the document.
**Billy Zhou** 38:04 Okay, so let me see…
**Nacho Bonafonte** 38:08 I can copy also in the chat if you want.
**Billy Zhou** 38:11 It says there aren't any published security vulnerabilities.
There's just some… basic code scanning thing that's actually not an actual vulnerability, but I can touch that, and then… For the main repository… I'm not gonna say what they are, because we just got in trouble for that, but Okay. It looks like it's also not prod-facing.
Yeah, okay, I'll pass them, but they're not serious, yeah, okay.
**Nacho Bonafonte** 38:45 Okay, then I think I would try to address that.
But I will need someone who also I mean, we need someone who have approval rights there, and I think the other maintainers who have approval rights are… have been disappeared recently, as you know. So, okay, Yeah, maybe I will share the information with you.
In private. Okay, Billy?
**Billy Zhou** 39:15 Okay.
**Nacho Bonafonte** 39:17 Yeah, great. I will copy it. It's already solved in main, so it should be something quite easy to draft. But the thing is that we need an approval, right? And I don't think you have those Right in, in the core.
**Billy Zhou** 39:33 Probably not. Yeah, that's a…
**Nacho Bonafonte** 39:36 Probably don't either, I don't know.
They did something weird with the settings there.
**Billy Zhou** 39:42 Oh, okay. Okay.
**Nacho Bonafonte** 39:44 And regarding the meetings in… I was gonna say just to cancel next one, and the one after, because it's… Prisma's ETH, I think, in English, and, 31.
No, I don't have permissions to achieve it. They have to achieve in the… in the… in the committee, or whatever they are called. Okay.
So yeah, I will have archived it. They are also saying that we cannot archive. Yeah, it has been a wild week.
with… with this topic, sorry. Yeah. So I have offered to, to do that fix, and hope they just archive it.
With the fix, at least there.
I don't know.
**Billy Zhou** 40:31 Oh, okay. So you're gonna do the fix for Core then, and then I'll do the one for, The main one? Is that…
**Nacho Bonafonte** 40:37 No, no, no, no, no, main works. Main works. We have no issues in main. It's only in core.
**Billy Zhou** 40:44 Okay, yeah.
**Nacho Bonafonte** 40:45 In many, it's solved.
E…
**Billy Zhou** 40:47 Yeah, I just meant for that, too, you know.
**Nacho Bonafonte** 40:50 Yeah, it's just for maintenance of the people that Could be using only core.
And not moving to 3.0.
Do you know what I mean?
Yeah. So that's the thing. I will send you the… you can create a PR for CORP.
I think. So I will send you the information so you can read the PR. Is it okay?
**Billy Zhou** 41:11 Yeah, yeah, that's fine. I gotta get. Thank you, thank you so much.
**Nacho Bonafonte** 41:15 Thanks, thanks to you.
Okay, so the other topic I had here was about SIG Meetings during Christmas.
My proposal was… I'm gonna… I'm not gonna be here on the 24th, on the 31, and I probably do…
**Vishwan aranha** 41:33 Same makes sense, like, I'll be away for the next two weeks, too, so…
**Ben Joseph** 41:38 Yeah.
**Nacho Bonafonte** 41:38 And for the week after, I don't know if it's… what day it.
In…
**Vishwan aranha** 41:46 Oh.
**Nacho Bonafonte** 41:47 Oh, he's the 7th, okay.
I'm not sure if I will be available, because I have to bring my daughter to the airport.
I don't know. But yeah, I will say at least these two following, we won't be here. I won't try to be that other, but not so, okay?
probably I'm back.
At that time, yeah.
So,
**Vishwan aranha** 42:17 Time to rest a bit after a busy year.
**Nacho Bonafonte** 42:22 Oh, God.
Off, and… First Okay, so for the rest, do you wanna… Do we take a look to the… to the issues, and… and… In the project?
This one.
V.
**Ben Joseph** 42:49 We can, if there is any pressing items. Otherwise, I think, like.
**Vishwan aranha** 42:56 For small PRs, but nothing pressing, just some minor updates.
It could be done anytime, it doesn't…
**Ben Joseph** 43:04 Yeah, it can be reviewed offline as well, I think.
**Vishwan aranha** 43:07 Yeah.
**Nacho Bonafonte** 43:07 Okay.
Yeah, any… thing, there was a problem with a library from Apple here, I think that they solved already in the library.
About building in Xcode 26, I think?
That was… Creating problems, probably coming from…
**Ben Joseph** 43:27 Yeah, that was fixed, right, without any changes.
**Nacho Bonafonte** 43:30 Yes, I think that was fixed on the repository itself, with a new version.
yeah, I think that's what he said.
Yes.
**Ben Joseph** 43:42 Yeah, that's what I meant. I don't think we needed any changes on our end.
**Nacho Bonafonte** 43:46 Okay, yeah.
Great. For the rest… We have… Some… Yeah, did these Harold already? You already talked about this?
Last Meetings, or… Yeah, they are basically… IDS from… Billy, most of them. Lots of them.
**Ben Joseph** 44:15 Yeah.
**Nacho Bonafonte** 44:16 Yeah, probably we can talk with him next time. But yeah, they look like… nice. I think some of these are already tracked in some PRs already. So for the PRs, The usual suspect here that never, rudy, Chile.
directly never SIGLA, we have some open… Here, with change as requested here, it has been a long, also, for that.
some, opens PR.
One dependency that's failing?
Hmm.
That's… Some other open PRs.
Still in draft.
For, session instrumentation and app lifecycle.
Do you want to take a look in any of those?
**Ben Joseph** 45:20 Vishwan do, you know, if these are, ready to review?
**Vishwan aranha** 45:23 Yeah, I think the ones that are marked ready for review, I either reviewed them already and posted my response, or he updated afterwards. Some from Batuhan from our team.
And I think you might have updated, so I'll take a look again for the ones that have addressed comments.
**Ben Joseph** 45:41 Yeah. Bhutan is a new engineer on our team, working on the I.O. side.
**Nacho Bonafonte** 45:46 Oh, okay, okay, yeah. Yeah, he was being very, you know, productive recently on that.
**Vishwan aranha** 45:54 He's from Germany, so he cannot make it during this time, but yeah, he will add some stuff.
**Nacho Bonafonte** 46:01 Great.
So yeah, I think, yeah, some of them are… Bring… I think I already retried this, this morning. I usually take it very early in the morning, yeah, reviews and merch.
This, approved already.
**Ben Joseph** 46:26 Yeah, this was straightforward, I think.
**Nacho Bonafonte** 46:32 Yeah, this was the problem. This one had the problem with the CI route and the library.
**Ben Joseph** 46:39 Yeah, there was another PR, I think it's already merged, I don't know who merged that.
**Nacho Bonafonte** 46:45 Okay, this… Let's review, I think… Okay.
And these obsession events in North America stuff, that also Meetings reveal.
Okay.
**Ben Joseph** 47:05 Body.
I might have misspoke earlier when I said, like, that issue was resolved,
**Nacho Bonafonte** 47:14 You mean the…
**Ben Joseph** 47:17 the CI issue, I… And the one I saw as, like, closed is, like, on somebody's fork.
Not, not in our repo. Vishwan, do you know if this… this issue still exists?
The one… the one that caused failure on your, conduct type, PR?
**Nacho Bonafonte** 47:37 It will have failed.
**Ben Joseph** 47:41 But it's, it's resolved now.
**Nacho Bonafonte** 47:45 I mean, it will have failed on the CI, right?
**Ben Joseph** 47:48 Yeah, yeah, that's, that's fine.
**Nacho Bonafonte** 47:49 any.
**Ben Joseph** 47:49 It does.
**Nacho Bonafonte** 47:50 Any of them will have failed, I think, if they… if they run… Because we… are we ruining now?
These tests are running with all the… on… sorry, on… All the projects, right?
I don't we… We, we changed the build.
And test to run with all the… Sorry, what's dang?
With all the variants, how… what's the name for that? Sorry, I just… With all the trades, right?
**Ben Joseph** 48:35 That is my understanding, yes.
**Vishwan aranha** 48:37 Yeah.
**Nacho Bonafonte** 48:37 our iOS build, for example, builds with all the traits.
**Vishwan aranha** 48:43 Yeah, it did.
**Ben Joseph** 48:44 Yeah, yeah.
**Nacho Bonafonte** 48:44 Okay, yeah, great. Yeah, that, yes, we got a bit.
Let's get it, Mark.
Okay.
Great. So then, then it should be failing, right, in any of those, PRs, if, if that… Library had not been fixed.
Yeah, I can imagine.
**Vishwan aranha** 49:03 also take a look at the other PRs and cross-check everything.
**Nacho Bonafonte** 49:07 Okay, great.
**Vishwan aranha** 49:08 Any comments, yeah.
**Ben Joseph** 49:10 Yeah, I think it is because it was a patched version, it automatically resolved that, and, like, the issue is fixed.
That's… I see a comment from Bertan about that.
**Nacho Bonafonte** 49:23 Yeah. Yeah, for example, this one was opened 3 hours ago.
It will have failed.
**Ben Joseph** 49:29 Yeah, yeah.
**Nacho Bonafonte** 49:30 repeat the Westman.
**Ben Joseph** 49:31 Express. Right.
**Nacho Bonafonte** 49:33 Okay.
Great, so I think we are probably… Done for today?
Probably done for the year or so, so, yeah.
**Ben Joseph** 49:44 Yes.
**Nacho Bonafonte** 49:46 Happy holidays, everyone!
Happy holidays.
**Ben Joseph** 49:49 It is.
**Vishwan aranha** 49:49 Merry Christmas and Happy Holidays, and a Happy New Year.
**Ben Joseph** 49:53 Excuse me.
**Nacho Bonafonte** 49:53 Yeah, that's… See you next year, or…
**Vishwan aranha** 49:56 See you next year. Bye.
**Vladimir Kukushkin (Apple)** 49:59 Great holidays.
**Ben Joseph** 50:00 Bye.
