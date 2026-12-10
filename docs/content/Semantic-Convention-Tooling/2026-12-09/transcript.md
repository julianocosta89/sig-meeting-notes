SIG: Semantic Convention Tooling
Date: 2026-12-09
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Brendt Gerics** 01:48 Hello!
**Josh Suereth (Google LLC)** 01:51 Hey, how's it going?
**Brendt Gerics** 01:53 Pretty well.
**Josh Suereth (Google LLC)** 01:58 So we're, this meeting is usually about 5 minutes late, because it's very early for people on the West Coast.
**Brendt Gerics** 02:03 Yeah. Damn West Coast.
I, I work with Michael Burt, for some context.
**Josh Suereth (Google LLC)** 02:10 With who?
**Brendt Gerics** 02:11 Michael Burt, if you know him.
**Josh Suereth (Google LLC)** 02:13 Okay, yeah, yeah.
Yeah, the name's familiar, but I'm, like, forgetting how or what they… there's so many names in OpenTelemetry, I know.
**Brendt Gerics** 02:22 Yeah.
**Josh Suereth (Google LLC)** 02:22 But, yeah.
That's cool. So what brings you to Semantic Convention Tooling in Weaver?
**Brendt Gerics** 02:29 I'm just, interested in the work. I'm leading the effort on our team right now to do Semantic invention, like, telemetry contract testing and validation, creating the configs for our hotel collectors and stuff, so…
**Josh Suereth (Google LLC)** 02:43 beats.
Oh my god.
**Brendt Gerics** 02:46 Michael encouraged me to join this, so… and it's something I care about, so…
**Josh Suereth (Google LLC)** 02:52 Yeah.
That's fun. I definitely want to hear more. So we have an agenda, let me present it.
That… feel free to add, like, anything you want to talk about. We probably… Let's see, screen fixes,
**Brendt Gerics** 03:15 I mean, my plan today was just kind of be a fly on the wall and kind of… See, you know, see what this is about. Yeah, this is the first one I've been able to make it to, since he invited me.
**Josh Suereth (Google LLC)** 03:24 Yeah, totally fine. Like, be a fly on the wall. If it's just the two of us, we can just chat. But I think, Liudmila, I know, like, we were both at an in-person work thing yesterday.
So I… I think she's joining from that.
But I left yesterday night, so I got home and I'm here.
So we'll see. There she is.
And then I didn't see if Jeremy was joining me today, but we usually… it's usually, like, 3 or 4 of us here, it's not, like, a big meeting.
Okay.
Let me just check.
Maybe not.
**Liudmila Molkova** 04:05 Hi, folks.
**Josh Suereth (Google LLC)** 04:08 Hey.
Okay, so… I have to leave in, like, 25 minutes or so, so apologies that I can't make the full hour.
Ludmila, I have, two things to talk about.
What priority do you want?
**Liudmila Molkova** 04:35 I think we have time to talk about both, because V2 status is probably easy. Let's start with security fixes.
**Josh Suereth (Google LLC)** 04:42 Okay.
So, for context here, I'm trying to preempt the AI-induced hell of all the security vulnerabilities that are going to be reported our way, that is hitting the rest of the OpenTelemetry ecosystem, because Weaver's a build tool, and so eventually they will care, and they will come for us. So… what, what we have is… we have a security threat model in Weber.
Which, I'll just share that so folks can see it, but… Yeah, so this is… we have… we now have a formalized threat model, right? That covers, like, where untrusted inputs go… come from, what we think attacks look like in our architecture, and what our trust boundaries are for protecting people. So… the most important things that I've been focusing on is actually, Weaver Sencom Resolver, Forge, and Rego.
And any kind of security threat that might come from downloading things off the internet and reading them.
Since Weaver allows that. So that's… that's kind of been the focus of what I've been fo- from the model.
If we look at the security components and stuff, it's basically… a lot of it is just… path traversal, so if somebody sends you a zip file that expands into etcconfig, you probably don't want to expand it.
That kind of crap. So, we now have controls on that. Where I'm starting to go next is actually into… oh, I was… downstream code injection is also kind of… I don't know how much of this we can actually enforce, so this is more about, like, making sure packages download are signed, making sure that you don't download something that infinitely recurses or steals credentials through the environment, that kind of crap. There's been a few bug fixes there.
Leaking credentials, I think, would be kind of next.
That's, we changed how the allow Git credentials flag works, right? So that, you can't, like, you have to explicitly say it's okay to use my credentials.
so that if you download something, and then that script lets you get credentials, that sort of thing. Anyway, where I think things get more fun, this is the live check stuff, right?
we're opening up OTLP ports, people can do things with OTLP ports, and we want to make sure that whatever we expose is kind of, like, acceptable usage. So, by default, I think we only bind local host.
We do not bind 000, which means there's a class of things that we don't allow, but You know, do we want to give people the ability to expose this and have an auth?
to Weaver. It's kind of like open questions.
So, live check, I think, until Jeremy's here, maybe we can skip that discussion. The thing I've mostly been focused on next is complexity and resource exhaustion.
So this is where, you know, you download a Rego policy that consumes all your RAM, or all of your CPU, or, Someone updates the template so it takes all of your hard disk, and then everyone's builds break because that gets released somehow, we don't catch it.
So, that's where all the, like, reading, writing, buffer bound limits are.
And for every single one of those, I don't know, like, I can… I can switch to the PRs. We have 3 open PRs around this.
So this is the latest one about making, jack filters have limits.
One of the things that this adds… is in Weaver Config, which is actually technically under Weaver Common.
We have this ability to define limits in our configuration.
And there is this notion of unlimited, where we can parse strings that say unlimited. So basically, people who don't… who have Weaver generally secured can get back the behavior they have today, but by default, we'll have limits, and you can enforce them and all that kind of stuff. Same way, like, you usually limit Linux. That's generally what I'm doing.
So I just want to run that, make sure this all makes sense, and people are cool with it.
**Liudmila Molkova** 09:12 Yeah, I'll take a look at your PRS today.
**Josh Suereth (Google LLC)** 09:15 I have… so here's the next thing.
I don't know how you want to do this, but there are… I have… let's see, how many do I have open right now? I've been trying to slow roll them.
But we did get… because we made a security model, we then immediately got a security vulnerability reported against us from the security model before I was able to actually send the PR through.
I have 3 open now. I can immediately open another 15 if you want them.
But some of them, I think, are, like, design decisions around, live check.
And how we want to secure LiveCheck. Like, do we want to put credentials in front of it? What kind of bounds do we put on inputs that come from our server endpoints that we open? I think they're, like, lower priority a little bit, or need, like, an actual thought-out design for where live check is going.
**Liudmila Molkova** 10:09 But maybe for the ones that are… That need design decision.
You can open either a bug or open them in draft. Oh, and Jeremy's here.
**Josh Suereth (Google LLC)** 10:20 I'm just here so we can talk through it.
**Liudmila Molkova** 10:21 I will have a chance to take a look.
**Josh Suereth (Google LLC)** 10:25 Yeah, I… because they're, like, possible security vulnerabilities, I was being a little… I mean, we're talking on a public meeting, but it's not a well-watched meeting. So I was being a little bit safe with them. If you want to know what I have, I can… I can walk you through… actually… oh, I compressed it down to 8, so there's 8 more that I could push now.
One is around WeaverServe, about making sure that, query and filter parameters that you pass down in the API have a maximum byte size limit, so that you can't exhaust… you can't DDoS WeaverServe. Like that, you know… but live check, there's a few things around bounds that we have. So one is making sure that when you get a sample, that you actually have a bound on the max size.
The priority of that, I think, is a little bit lower.
Because the OTLP… like, I think if we… if we actually put bounded sizes on the OTLP input, so you can only send us an OTLP batch of a certain size, the Weaver live check sample should implicitly be bounded.
So I think this is, like, one of those hallucinations where the security review bot I was using, like, was going a little bit aggressive. I can send that, I cannot send that, right?
The other thing was, actually, the… Cardinality of stats collected by LiveCheck can actually exhaust all memory if you're good about… sorry, if you're bad about making attributes.
So, that's one where I think we could just easily put, like, a limit on the cardinality of maps when we calculate statistics, and if you get to a certain limit, we just cut off the metric at that point and have an overflow bucket, like we do in OTEL. Does that sound reasonable?
**Liudmila Molkova** 12:16 Don't we, like, collect all samples and keep them in memory?
By design.
**Josh Suereth (Google LLC)** 12:23 So, yeah, the difference is, I think we, We have to keep them in memory, but the memory would have the overflow bucket. So, like, we would have… we would create a map that's a particular size.
**Liudmila Molkova** 12:40 I mean.
**Josh Suereth (Google LLC)** 12:40 Add up into that.
**Liudmila Molkova** 12:41 Do we even need to collect things in memory?
**Josh Suereth (Google LLC)** 12:46 For… for stats?
**Liudmila Molkova** 12:48 No, no, no, for per stats, maybe, but I mean, even… Not for stats, we collect samples. Do we need to? They would exhaust memory before the stats was exhausted.
**Jeremy Blythe** 13:03 You know, the st… the… The s… The stats should be really low.
And they're accumulated while you go, there isn't something that runs at the end, it's accumulated whilst it's running.
**Josh Suereth (Google LLC)** 13:17 Yeah.
**Jeremy Blythe** 13:19 Yeah, if you're in report mode, you're much more likely to use up all the available memory in the machine through the recording of all of the samples.
Yes.
But what… why is that? I mean… Why is that a problem? Like…
**Josh Suereth (Google LLC)** 13:38 So, you can look at our security threat model, but I'm just going through all of the possible denial of service from resource exhaustion. I was focusing on things that would absorb your disk usage first, and then just putting limits on everything, where the limit, like, there's a limit by default, but you can set a flag to make it unlimited.
**Jeremy Blythe** 13:57 Oh, I see.
**Josh Suereth (Google LLC)** 13:58 Yeah, so it's just, honestly, like, the stats are, I think, are totally fine, and you're right, like, they're relatively bounded, but this would just be, we put a maximum that says, hey, you can have at max, like, a million cardinality on this one map.
Or something absurd, sure. So that we don't blow it out of the water, and then if you do go over, we have some behavior where we don't just crash.
**Jeremy Blythe** 14:19 Okay, I see. That's…
**Josh Suereth (Google LLC)** 14:21 That's… that's basically what it is. I can send… so that one, I can actually send out next if you want. The gRPC limits one is the other one that's important. So basically, in Tonic, we configure it that says, here's the maximum size of an OTLP message we're willing to accept, so that we don't, like, blow up effectively, right?
there's… there's… that's the most common security attack I've seen, is the… like, these models are all reporting that you don't put limits on the size of message you accept, and that… so I just want to get that fixed early.
But I think that actually If we just put it on the gRPC front end, we would also have to do, because we read from file as well, right? What are the other places we read from? Standard out, file, and GRPC?
**Jeremy Blythe** 15:08 Movka?
**Josh Suereth (Google LLC)** 15:09 Yeah, and live check.
**Jeremy Blythe** 15:12 We read from Standard Inn, We read JSON files, which are… Obviously, that's a file-in.
And then… gRPC and HTTP.
**Josh Suereth (Google LLC)** 15:27 Yeah.
So, I think we can consider standard in, like, trusted.
File, we probably want to put a limit on, and gRPC we should put a limit on.
That's what I would posit.
**Jeremy Blythe** 15:43 And so, what are you limiting there?
**Josh Suereth (Google LLC)** 15:46 the maximum size of a message. So once we hit a certain found in size, we say this message is too large, we won't process it. Unless you've put… unless you put Weaver Config in that says, I want unlimited message sizes.
**Jeremy Blythe** 15:59 What constitutes a message?
**Josh Suereth (Google LLC)** 16:03 The size.
**Jeremy Blythe** 16:04 isn't be able to.
**Josh Suereth (Google LLC)** 16:05 batch. Like, the.
**Jeremy Blythe** 16:07 Got those few points.
**Josh Suereth (Google LLC)** 16:07 to be, yeah.
**Jeremy Blythe** 16:08 Right.
**Josh Suereth (Google LLC)** 16:09 Yeah, it's… it's a gRPC setting that we can use for the OTLP endpoint, if… if I'm… remember correctly. I made, like, 20 or 30 of these PRs with agents and reviewed them all, and it's, like, gobbled in my head, so I'm just going through them in order. We've merged 3 of these fixes so far. There's 3 pending for review, and then I have 8 left to get through.
**Jeremy Blythe** 16:33 Okay, the ones for LiveDrack, if you want to assign them To me.
**Josh Suereth (Google LLC)** 16:38 Yes.
**Jeremy Blythe** 16:40 Then, go ahead.
**Josh Suereth (Google LLC)** 16:41 That's… that's, yeah, so the… The ones that I'm aware of are… Basically, any API endpoint, including the MCP server, we put limits around the maximum size of a message that can come in.
**Jeremy Blythe** 16:57 Yep.
**Josh Suereth (Google LLC)** 17:00 And then, the thing that I have pending right now is limits on the maximum generation size. So, like, what's the maximum size of the JSON that JQ can generate? So that you don't blow up Weaver by having a bad JQ expression that expands infinitely. We'd actually stop it after a certain amount of time.
And the same for, the Forge, right? So Forge can only generate files of a certain max size.
Those are the two limits that I have added.
Here's an interesting one that I don't know if we should have or not. They think we should have a indent boundary limit.
And the reason why is there's a bug Where, with our fancy formatter, if you indent your code enough, you can create an infinite loop of death.
Where we keep trying to make a new line, but we've indented so far that we make a new line.
That… you can blame me, because I wrote that code, but I didn't think, like, you know… you don't think about how… so that one, I'll send that one out now. But most of this is actually around, most of this is just around boundaries, right? Of making sure that someone… like, when we get data from an untrusted input, and untrusted in this case is things we download from the internet, or ports.
that we can't blow things up. And since we're reading files.
From things we've downloaded from the internet, we can… files get pulled into that untrusted boundary.
Okay, if we all agree to that, Jeremy, I'll send you… I'll send you the, Live check fixes, it's basically the two things are around sample retention boundaries for when you're in report mode.
There's a, input boundary for the gRPC input, and then there's a, stats boundary for, like, making sure cardinality doesn't blow up if you happen to configure things audibly.
Those are kind of the 3 big ones.
**Jeremy Blythe** 19:09 Sorry, I've been out of… I've not been in weaver mood for a few weeks, you've probably noticed, but… Are you saying that you've done that work? Or are these PRs, or are these issues?
**Josh Suereth (Google LLC)** 19:24 So, I did not open issues because I didn't want to open possible vulnerability issues publicly.
**Jeremy Blythe** 19:32 Okay, yeah.
**Josh Suereth (Google LLC)** 19:32 I have a thousand branches locally that I had an agent go to town on. These are the PRs that I've cleaned up and are ready for review.
**Jeremy Blythe** 19:41 Okay, so you're gonna tag me to be a reviewer on these ones.
**Josh Suereth (Google LLC)** 19:44 Of the PR, yeah, so I'll send it as a public PR, you can review it, and we can get through them.
then I'm hoping once somebody points Claude Fable at us.
that we don't get, like, a slew of hell the way all the rest of open source is right now. Yeah.
**Jeremy Blythe** 20:00 Okay.
**Josh Suereth (Google LLC)** 20:01 Cool. Alright, let me push that one right now while I'm thinking about it, because we can… Okay, let's go back to our agenda.
**Liudmila Molkova** 20:13 Should we have a mode, or maybe it should be a default in Weaver, life check.
That we don't collect samples.
Because, like, large… the infinite loop of death in… in Brightspace Control… It's fun, but this is the actual… Problem.
**Jeremy Blythe** 20:38 We don't… if you are in… We only collect the samples if you're in, report mode.
**Liudmila Molkova** 20:46 Yeah, so I want violations. I don't care about samples, let's say.
**Jeremy Blythe** 20:52 You'll get violations in the stats.
**Liudmila Molkova** 20:56 Oh, I get violations and stats.
**Jeremy Blythe** 20:58 If you want to have some kind of… Let's say you were running a horse.
you were flooding a whole OTLP thing at it, and the same violation occurred, you know, many, many times.
They do get… You'll lose… you'll lose some of the, context around, like, what time it happened, and the samples that surrounded it, and so on.
If you just have the stats. But it will say, this same thing happened 10 times.
So…
**Liudmila Molkova** 21:33 Yeah.
**Jeremy Blythe** 21:35 So if you switch report mode off, you'll get that.
**Liudmila Molkova** 21:38 Oh, is it on by default?
**Jeremy Blythe** 21:42 It is… Off by default.
**Liudmila Molkova** 21:46 So if we put it on by default, then by default, you're good. You don't… Have unbounded.
Collection of samples.
**Jeremy Blythe** 22:00 The default today is… That you wouldn't have unbounded.
**Liudmila Molkova** 22:06 Oh.
Because… okay, I'll check. Thanks. Sorry.
**Jeremy Blythe** 22:10 Yeah, you… you have to… what it does is… It will… it emits… So if you just run it up, it would… And you're doing, say, standard in?
every sample goes in standard out. Doesn't go to a file, doesn't go to memory, it just comes straight out to standard output.
**Liudmila Molkova** 22:31 I'm in the gym.
**Jeremy Blythe** 22:31 Do I want to report at the end?
that it has to collect them all, because at the very end, it goes, okay, so I'm gonna take this and push it through… the Jinja template to make whatever report it is that you want.
So if you… and you have to… you have to explicitly enable report mode to do that.
Otherwise, it's in streaming mode.
**Liudmila Molkova** 23:01 I'll check, because in Conformance Repo, we need the report mode, I think… But we don't need the samples.
**Jeremy Blythe** 23:15 Yeah, and that's probably a missing switch.
That you want the st… you want the stats reported?
Not the samples reported.
So I think that is a missing switch, yeah.
**Liudmila Molkova** 23:30 Okay. Okay, cool.
**Jeremy Blythe** 23:32 Yep.
It's a kind of all or nothing at the moment.
**Liudmila Molkova** 23:37 Yeah.
Then I'm good.
I'll double check, and I'll… Create an issue or send a PR.
**Josh Suereth (Google LLC)** 23:51 Nope.
**Jeremy Blythe** 23:52 You could, sorry, you could, I believe, if you… set it up, you could have it in streaming mode, which is the default, and it will stream in JSON-L.
So then your receiver, whatever your receiving thing is, can get every sample as it comes and throw them away. And then the very last sample is, in fact, the stats.
In JSNL.
So you… you could do that.
Then you don't need a report at all, you don't need files.
**Josh Suereth (Google LLC)** 24:22 It sounds like we should just add a flag.
**Jeremy Blythe** 24:27 This is just… there's, like, hundreds of different ways.
**Josh Suereth (Google LLC)** 24:30 Yeah.
Yeah. Cool.
So, Jeremy, if you weren't aware, there's 3 PRs currently in, here they are, in Weaver around, like, fixing some of the security things. These, I think, are the higher priority ones. So, there was one where, basically, I had a bug in how I was calculating maximum dependency depth, and you could find a way to infinitely pull in dependencies, because I wasn't memoizing, The Deadly Diamond?
So you could cause an infinite loop, if you were… if you did it right. And then this one is, just jack filter limits, so basically, the… If you use JQ, making sure that you have a maximum size of what comes out the other end, because it is possible for you to create much larger JSON that came in.
And that's just a memory boundary thing. So, by default, there's a limit, but you can make it unlimited. And then this is around YAML file size read limits. So basically, every time we read a YAML file in for… everything. There's a max bounded buffer size for how much… how many bytes we'll read.
That way, no matter how you get to us, like, if you send it on standard end, file, you download a file, we read it, we have a limit.
So, this is just to be… what do you call it? Defense in depth, where… In case the code gets reused somewhere else, we know that the limit's in the core of the code, so it shouldn't get applied elsewhere. Yeah.
**Jeremy Blythe** 26:06 What, what happens about… like, all the work we've done with the packages, we have a package project.
Where… you run Weaver, and you… you're specifically running it in a mode where you want to pull in remote things.
Yes. GDP, right.
**Josh Suereth (Google LLC)** 26:27 still work.
**Jeremy Blythe** 26:28 I could include an attack in something I can pull in remotely.
**Josh Suereth (Google LLC)** 26:32 Yeah, that's in our threat model. So the… I don't know if you saw the threat model markdown, but that's a thing that's there. So basically, there's two things we need to do around those packages. The first is we put… we just put limits. So, some of the limits, the one that submitted, a little while ago, we had a vulnerability report against Weaver, if you aren't aware. The last release fixed it. The vulnerability was, you could download a JQ filter that would allow you to do two things.
One of them is exposed environment variable parameters for anything on the machine, and put them wherever the hell you want.
And the second one was, actually, we were running the JQ filters on the current async thread, and we move it into a non-blocking thread, so that the rest of WeaverServe doesn't crash.
if JQ… like, if you… if someone sends you a filter that consumes all available resources, you could actually block a lot of the server, so it was a resource exhaustion bug. That was related to just WeaverServe, though, right?
If we end up with, Okay, so resource exhaustion bugs, making sure that, like, the… the… taking that untrusted input off the internet is limited, is part one. Part two would be, like, moss, sorry, SALSA compliance, like, open source safety type things, you know, so, supply chain attacks. That's where us having the ability for you to say, hey, I want this package, and here's the shot I expect the package to have.
So you make sure you download the same thing, and then we can have, like.
give you the GPG keys and that sort of thing, so you can set up… you could set up a Renovate workflow. We have that open bug around Renovate and Weaver, right? Of, like, can we make those packages work with Renovate?
that's… that would be, like, the next step that I'd want to go after as part of this whole security focus for Weaver, so we could get Weaver packages safe, if you will. Or… You know, that you have safety controls around them that you want.
But yeah, if somebody wants to go into Weaver at, like, any of our templates, and throw in code generation that does horrible things, they can.
That's not our respon- our responsibility is to make sure that they can't do it without you having some measure of control to prevent automatically downloading and getting that.
Right.
**Jeremy Blythe** 29:08 Okay.
**Josh Suereth (Google LLC)** 29:12 Okay, I do need to bail in, like, a minute. V2 status, from what I understand, Ludmila, you had a bunch of stuff going on, there were a bunch of Weaver packages to resolve?
I did some code review on Weaver packages. I'm not sure… what other, Weaver package updates we need here?
**Liudmila Molkova** 29:34 the V2 status is probably more about Weaver, right? The Weaver packages, we don't… are not blocked on… blocked on this.
there is an issue, so if you go to issues, and you get the issues with V2-blocker, there are still a few.
And some of them affect the syntaxes of the definition schema. So, the requirement levels on signals turned out to be controversial, so I think we should rob them.
Okay. And then we'll get them back in some other form. And there are a few minor bugs, that probably need fixing.
So, if anybody is interested in taking any of this, go for it. I will probably grab a few and continue working on them. But I don't think we… we are ready to declare the… any of the stables just yet, but we are very close.
**Josh Suereth (Google LLC)** 30:41 Yeah.
Okay.
None of these are hard blockers, a lot of this is just cleanup, or… No record referencing… I thought this was fixed, or is it not?
**Liudmila Molkova** 31:00 Don't think so.
Oh, you… you were afraid of fixing it, because GenAI depended on it, and I updated GenAI, so we can now… Just…
**Josh Suereth (Google LLC)** 31:15 now remove it. That's what it was. I remember we had a big discussion on it. Okay, that's cool.
Doesn't support unresolved attribute refs in unused internal attribute groups.
**Liudmila Molkova** 31:26 There was a PR about this, I didn't check, but I think you gave some reviews on the PR.
**Josh Suereth (Google LLC)** 31:33 Yeah, when we split the resolution engines, I thought we broke all this, but it looks like maybe it got updated?
**Liudmila Molkova** 31:41 Okay, I'll… I'll review.
**Josh Suereth (Google LLC)** 31:44 Okay.
Very cool.
And then, oh, here's our burndown, right?
So, don't know how to refine refinements.
**Liudmila Molkova** 31:55 Yeah, so I…
**Josh Suereth (Google LLC)** 31:56 Yeah, go ahead.
**Liudmila Molkova** 31:58 So for this one, I was thinking… Don't… Do we really don't want to allow them?
Because I think eventually we will.
And we already do.
And… there are… I think the problems there are, like, in lineage, or something like this, but… We probably can't keep it.
**Josh Suereth (Google LLC)** 32:25 Yeah.
**Liudmila Molkova** 32:25 Yeah, unless you're strongly opposed and want to cut it.
**Josh Suereth (Google LLC)** 32:29 No, so the only problem is if we want to keep lineage, because lineage is broken there, but if you consider refine over refinement basically as if it's a refinement of the original signal, where all of the other one's refinements get pulled in as well, it's fine.
But yeah, did… did we… did I implement refining refinements in V2? I think I did, right?
**Liudmila Molkova** 32:53 You did, it works, and there are repos that leverage it, unfortunately.
**Josh Suereth (Google LLC)** 33:00 Well, I mean, it worked because of V1 previously, and I think when I redid V2, I added it in because of that, because otherwise everything's broken.
**Liudmila Molkova** 33:08 Right.
**Josh Suereth (Google LLC)** 33:09 Yeah.
I didn't intend to do it the first time, it's just because everything was going through V1, you have no idea what the hell is actually happening, and the code was really hard to understand. So now, at least, I think it's first class, and you see that we're doing it, you know?
**Liudmila Molkova** 33:26 Yeah.
**Josh Suereth (Google LLC)** 33:27 Okay,
**Liudmila Molkova** 33:28 It just… I don't think he's going.
**Josh Suereth (Google LLC)** 33:31 fix. Yeah.
Alright, cool.
That's all I had, and sorry I have to drop. Yeah.
I don't know if you guys want to discuss anything else. I think we're probably, in terms of, like, meetings, I just want to call this out. We always… there's usually a no-till break for the holidays, so if we meet, I think next week is the last meeting.
For this year.
If we want to take a break, I'm also fine with that, like, it's up to the rest of y'all, but I don't know if we want to cut another release this year or not.
it depends on how much we get done, so I think we should anticipate either next week being a discussion about if we cut a release and if we get V2 things done.
Or, if we call it a hiatus until the next year.
Up to y'all.
**Liudmila Molkova** 34:22 I would like to try to get… stability this year, or at least RC.
**Josh Suereth (Google LLC)** 34:29 Do we want, like, a Christmas Weaver 1.0 for everyone?
**Liudmila Molkova** 34:34 No, no, no, no, no, no, just for the schema, not the binder.
**Josh Suereth (Google LLC)** 34:37 I was joking, but…
**Liudmila Molkova** 34:40 Yeah.
**Josh Suereth (Google LLC)** 34:41 What if we cut a release every day from the 25th to the 6th, and we call it the 12 Days of Weaver?
**Liudmila Molkova** 34:48 Weaver Advent Calendar.
**Josh Suereth (Google LLC)** 34:51 Yeah.
**Brendt Gerics** 34:51 I love it.
**Josh Suereth (Google LLC)** 34:54 Yeah, instead of Advent of Code, we have Advent of Weaver.
**Brendt Gerics** 34:56 Design?
**Liudmila Molkova** 34:57 Security fix every day.
**Josh Suereth (Google LLC)** 34:59 Yeah.
**Brendt Gerics** 35:00 On the first day of Weaver.
**Josh Suereth (Google LLC)** 35:04 Awesome. Alright, I will see you all later.
**Liudmila Molkova** 35:08 Okay, bye. Nice to meet you.
**Brendt Gerics** 35:10 Joe, have a great day.
**Liudmila Molkova** 35:11 Dang.
