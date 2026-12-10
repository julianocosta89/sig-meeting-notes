SIG: eBPF Instrumentation
Date: 2026-12-09
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Gregor Zeitlinger** 02:01 Hi, folks!
**Tyler Yahn (Splunk)** 02:05 Hey, how's it going?
**Gregor Zeitlinger** 02:14 This one of the last meetings for the year, are we… Winding down, or not yet?
**Tyler Yahn (Splunk)** 02:21 Yeah.
I mean, yep. Yeah.
How about you? Are you taking time off at the end of the year?
**Gregor Zeitlinger** 02:30 I, still have… This week, next week, and two days, the week after, yeah, but, yeah.
And there's inside…
**Tyler Yahn (Splunk)** 02:39 I know, right? Yeah.
It's, I'm most important.
**Gregor Zeitlinger** 02:43 So is this… Last meeting, or next week? Last meeting?
**Tyler Yahn (Splunk)** 02:47 I think next week's the last meeting. Yeah, I did want to talk about that, because I won't be here for that, But, yeah.
I think that's the… that's the plan.
Do you know if, mario's gonna make it today?
Oh, no.
**Gregor Zeitlinger** 03:06 I…
**Tyler Yahn (Splunk)** 03:08 I couldn't… I don't think I saw him last week.
**Gregor Zeitlinger** 03:11 I see that he's online in Slack.
**Tyler Yahn (Splunk)** 03:14 Oh, okay.
**Gregor Zeitlinger** 03:14 But I know that Nikola is not, working today.
**Tyler Yahn (Splunk)** 03:18 Yeah, right.
**Rafael Roquetto** 03:20 There, there he is.
**Tyler Yahn (Splunk)** 03:24 There he is.
**Mario Macías** 03:28 Hello.
**Tyler Yahn (Splunk)** 03:30 P.
Cool! Alright, yeah, I guess we're 2 minutes in. So, yeah, I guess if folks wanna go ahead and add their names to the attendees list.
And if they have agenda items they wanted to talk about, we can go ahead and start here in just a second.
Okay… Cool. Well, welcome everybody. I guess first up, Gregor and I were just talking about end of the year schedule, so we've got 3 meetings left, as of last week, so now we're down to 2, including this week, so next week is the last meeting of the year.
I do have to double-check that the GC did cancel the last two meetings of the weeks of the year. I'm out next week, though.
Is there someone else on the call who's open to leading next week's meeting?
**Mario Macías** 04:32 I can do it.
**Tyler Yahn (Splunk)** 04:34 Okay I figured. Thanks, Mario.
Well, cool. Alright, so then, that'll be the last meeting of the year. Yeah, so, super excited to see you all in, 2027. Again, just a heads up, we do plan to talk about the roadmap, in 2027.
Talk about, progress that we made on an existing roadmap, talk about, what we want to accomplish for the, upcoming, 2027 year in goals.
Okay.
That being said, last stuff for this year. So, decide on the Auto SDK repository and module layout. So, this is a, issue from OTELGO. This is something that, was opened up. I wanted just to bring some light to it. Mike, over here has been leading and doing a really great job with this. One of the things that happened, though, is that we moved this module, this Auto SDK, which OB also instruments. This is the thing that we use in Go to get our, like, complete SDK, our complete API coverage of what's going on, in our instrumentation.
It was moved over to the OpenTelemetry Go project at a top level. It's not a module anymore, it's its own package. There was a design question on whether we should do that, or if we should go in a different direction.
So one of one is keeping the marriage design, so keeping it as a package in the root of the hotel module. This is going to change the, package import path, so, OB will have to start importing this new module.
I'm sorry, yeah, this module, and then, it will also have to, like, instrument with different offsets for that.
Another one was reviving the original repository and keeping it in this SDK. Obviously there are some downsides to maintaining that old repository, mostly also just split repositories.
Creating another new repository, again, similar, downsides to the fact that, like, it would have to be a split repository.
this should potentially allow us to keep this, vanity URL pointed to one place. It would be complicated, given the fact that, like.
This is, still needs to provide the old, tagged releases, because this is still gonna point to this thing, so we'd have to find some way to split requests, essentially, across a previous module to the new module, so… I don't know if this is even viable. This sounds, hard, if not, maybe impossible.
Or recreating all those things, essentially, in the other repository, which is also maybe problematic.
So moving on, keeping a separate module inside of the Go Open Celebrity Go, currently we only have it as a package. I don't know if this is actually gonna… We could use the original address. Again, this comes to the same problem where we'd have to do this migration of old, releases. It would also maintain, like, a separate module with a different release schedule. Keeping the new module as a separate module, er, sorry, keeping the new address as a separate module. So, like, we would also do the same thing, just rename it. This… Has a hard split with the rename, and it doesn't really weigh anything, because it actually, It's gonna progress at two different, like, rates. And then, last was move the SDK to the OB repository, so move it over here as a separate module. This is, again, viable, we'd probably want to rename it, again, just because, like, if we did the same name, we'd have the same Versioning… versioning thing, going on here.
I don't know if this is really helpful, though, because, like, a lot of the coordination that actually needs to happen is in the open should go module. So, I wanted to bring it up here.
mostly because I wanted to, like, run these ideas past you, and get people's thoughts on this. I know Mike's… thoughts on this, he's… put them down. If other folks have, like, strong thoughts on this, it'd be ideal if we could get those, so we can probably close this and progress the… the solution here.
I've spoken a lot. Spoken 7 minutes already, so… Mike, I don't know if I missed something. Is there more, something that you wanted to say?
**Mike Dame (Odigos)** 08:32 No, I posted a lot in the thread, and like you said, I don't want to talk too much about it either and bias people. My thoughts are in there.
I think a couple other people, like, maybe Robert has, chimed in too, or Ron, Yeah, it's a lot of different options. I think some of these options do have a lot more cost than benefit.
And, yeah, I, I… I think I'd let people kind of make their own decisions and see what I wrote in there already, so… Please take a look if this is something that you are strongly interested in, and try to read or have your agent distill it down for you.
But yeah, it'd be nice to have it settled. I kind of, sorry, I brought this up on the call last week, and I think I sort of misunderstood, like, the sort of lazy consensus on what we were gonna do, and me and Robert kind of went through with moving it into the new repo, and hopefully it didn't cause too much problem there. But it does need to happen. There's something, you know, you'll see there's things that need to get fixed in the Auto SDK that, like, it needs to either move out of the old repo, or the old repo gets reconfigured, which I think the community all had kind of decided that we don't want to have two, multiple eBPF repos, so I'd really rather not Open up the old repo again and try to, like, reposition it, but… This is something that needs to happen, for Go Manual with eBPF support, so please take a look.
**Tyler Yahn (Splunk)** 10:10 Yeah, so I think, it's more just a call to action. As Mike kind of pointed out, there's a lot in there, mostly it's just me blabbling about each one of these options, pros and cons, so, like, if you want detailed breakdowns of what each of these things mean, that'd be great.
If you would like to provide feedback, we would appreciate it. If not, silence is going to be just the majority ruling there, which is… Currently.
kind of… it's going on option one, so I'll just say it, but, like, yeah, so, like, if you don't like option one, get in there, and then… re-chat about the whole thing. So, yeah.
Okay, cool. Thanks for that, Just wanted to get some visibility on that. Moving on, this next PR, it needs review.
This is a review PR for the last PR for our, milestone, so the 1.1 release is gated on this. Mario, I just saw that you left comments, so you have actually taken a review.
I haven't read through these, sorry.
Not much.
**Mario Macías** 11:20 No worries, whenever you have time, like, I can take another look tomorrow, if you… or whenever you address them.
**Tyler Yahn (Splunk)** 11:27 Yeah, I will take a look, and I will address these at the end of the, after the meeting. But yeah, others on the call, please take a look as well. This is the thing that's going to block the 1.1 release. I would be happy to get it done this week, if I can. If not, it's gonna have to go to somebody else next week.
So, yeah, just a kind of a heads up on the overview of this, what it's doing is, like, currently, right now, we have some resource detectors that are being configured inside of our OB configuration.
I can show you if you're not familiar, but essentially.
it's in this one-off place, that's not really the idea that we want to have, these in a specific section in our cloud enrichment section. This is way too much. So yeah, our cloud enrichment section has these sectors.
There's another PR that was there to try to spell out which detectors that are here. The declarative configuration already has a section for these, and that section is in this top-level resource detectors. It's in development, so there isn't a stability guarantee on this yet, so it may change. Just a heads up.
For… for those adopting this, but… this is, like, the de facto way to do this, so I'd rather we go that direction, and that's what this PR is doing, is it's removing that old configuration, that we were going in that enrichment section, and just using this detector, section here.
It should be pretty straightforward. There are some caveats, like, things like, like, container and other, like… the way that this is structured is, like, you can have these one-off named, detectors here.
There's also these grouped detectors, like a host detector, which we try to support, but, like, these container detectors and other things that are going to be run inside the process are still not supported, so there is a support contract that is here, it's documented, in this PR.
Please, yeah, I think that the idea is to take a look at that.
If I remember correctly, sorry, I've got, like, a lot of PRs on my mind. This isn't as bad as the 6,000 lines, makes it seem. Yes, because, in the process of doing this, we're actually gonna use this package called AutoDetect. It's from the contrib package, and that pulls in, like.
50, different license files, so the 6,000 lines, it's a big PR, I'm not gonna say it's not, but it's not 6,000 lines. I think it may be, like, 1,000, a little over 1,000 lines, so it's, like, it's a big PR, but, like, it's definitely not, 6,000 lines. So, yeah, please do take a look. This is something that is blocking the release, and we need some eyes on it. And Mario, thanks again. I will… I will get back on this.
Okay. Also, next up, align the eBPF, source licenses. So, this is just a heads up on this one. I'd love some feedback, on here, especially if you're, lawyer, which I doubt any of you are. But essentially, all of our eBPF, files that are importing are, standard eBPF header files. Those imports are GPL, 2.0, or some of them are 1.0, or 3.0 as well. That's a… not a permissive license, it definitely, like, bleeds in and means that we need to re-license things, because we're currently licensing them solely on Apache 2.0.
I, as far as my understanding of this goes, or a dual MIT GPL, but, given, CNCF is an Apache 2.0 licensing foundation, that's… what we should probably do. There is CNCF guidance on this, and it pretty much says to re-license the way that I've, laid out here, but, Yeah, I think that, like, sorry, it was somewhere in here.
I thought it was in here, no, this is not the right link.
Yes, BPF licensing. Sorry, it's… There is a… there's something that lays it out. But it's something that was brought up from the profiler as well.
I think we should do this, but it is a relicensing of our code, so I wanted to get some more eyes on this. I actually don't think it… technically, is going to change it, because it should be licensed this way already, but I want to get more eyes on it and get people to think about it. Also, the Profiler team has the CNCF lawyers looking into this, to try to get feedback, so ideally we get some go-ahead on that as well, but yeah, if folks have some thoughts on this, please, please go ahead and… Comments in here.
Giuseppe, I think you have a reference to this.
**Giuseppe Ognibene (Coralogix)** 16:15 Yeah, I just, created a, draft PR.
Am I using some code from, Tether one?
But I think it should be okay.
Okay. I mean, anyway, I just, added that question, the PR description.
**Tyler Yahn (Splunk)** 16:39 Oh, I see, licensing. Okay.
Is it, a GPL?
**Giuseppe Ognibene (Coralogix)** 16:44 Oh, I see.
Yeah, and it's… It's Apache, but I… Oh, I don't remember, actually. I added, anyway, like, the… yeah.
Oh, dear.
**Tyler Yahn (Splunk)** 16:56 52 clause.
Oh, I see. So this is just a direct copy of the file?
**Giuseppe Ognibene (Coralogix)** 17:04 Some of them, yeah, it's, I mean, the ideas from… from Tetragon, like, the rule, the Kochino rule, and then I just changed it, for Robin, because we have, like, Marcro and other stuff, but I think it should be good to, like.
Saying that I took from… From there.
**Tyler Yahn (Splunk)** 17:27 Oh, 100%, and like, especially if… if this is the original file and this is the original license, this needs to persist, right? Okay. The only question I have is whether, like, you need to do something like this, where you take, after what we're gonna copyright it as, right? And so you do something like, sort of that, like… This, right? I… again, this kind of comes back to, like, I'm not 100% sure on this, but, like, all of our other Go code that we do this, where we copy, essentially, from, like, the standard library, those are also BSD2, or MIT in some sections.
And we'll do this, we'll add our own header on top of it, which is what you're supposed to do, like, we are now… Relicensing it under the, rules of the BSD2, licensing agreement, and it does retain, like, the original licensing, so I think that that might be the way to do it, but I'd have to take a closer look. But I think… thanks for calling this out, though, that is something we should probably get right.
**Giuseppe Ognibene (Coralogix)** 18:24 Okay, thank you. Again, I'm not, as you say, a lawyer, so… I'm not an expert on licenses, just to be sure. I can check again.
**Tyler Yahn (Splunk)** 18:33 Okay. Yeah, yeah.
Okay, that sounds good.
Okay, moving on then. Giuseppe, moving on to your issue, you want to talk about Jaeger?
**Giuseppe Ognibene (Coralogix)** 18:45 No, I mean, so, basically, like, yesterday, I think, I was on LinkedIn, and then I found, there was a post from a guy.
Which is not, this one. But basically, the post was about, a GitHub profiler who basically added a malware inside a lot of PRs, piece by piece.
And then this guy opened the… an issue on Jager, just to say, like, heads up, be careful.
And, I don't know, I just want to let you know this, I don't know if we need to do something, in order to avoid, problems.
So basically the history was that there was this guy who was, like, a contributor, after, like, 200 PRs or something like that.
And, then he added a malware.
on, I don't remember the project, it's not Jager, it's the other one.
then they contacted GitHub, and GitHub removed all the PRs, but they didn't, Inform the maintainers.
So, you can read the issue, I mean, I just want to let you know.
Maybe it's usable, maybe not.
**Rafael Roquetto** 20:10 That's definitely, I get to know. I keep my eyes open. Like, I had… I don't remember which PR or issue I got in Obi. It was not necessarily malicious, but there was… you know, people coming into… I think it was initially saying, I'll take this. And then I went to look at the contributor. Like, yeah, the guy had something like this, like, 200, PRs opening, 200 different repos and everything, and… and I'm not sure everyone… those people contributing to OB, because they don't… they don't… they do not aggregate a lot to our project, I guess. Just because they're not committing to the project, so…
**Tyler Yahn (Splunk)** 20:50 I want to be careful saying things like that. Like, we're an open source community, and we don't exclude people.
based on, like, some sort of biases here. If people want to come contribute to our project, like.
We're based on merit. I'm happy to say, like, if they are, you know, malicious, or they're doing, like, negative things, or, like, they're hurting the project, like, we can absolutely tell them, no, we don't want.
**Rafael Roquetto** 21:15 dope.
**Marc Tudurí** 21:15 In any case, I think, in any case, I think it's a separate conversation, huh?
**Rafael Roquetto** 21:21 Yeah, just to clarify, I wasn't saying that this guy was particularly malicious, I'm just saying that it kind of, you know, I've seen… there is something going on in Obi, where, in my opinion.
where you have a lot of, like, passerby contributors who are throwing AI at it, so maybe this is the part that I left out.
And if I'm gonna look at an issue and just throw away, I can do it myself. So… I guess what I'm saying is it's all merit, and you gotta… you have your biases, but you… that's why you have to keep an open mind. But you also shouldn't ignore, I'm gonna call them yellow flags, not red flags, yellow flags. That's more or less where I'm coming from.
**Tyler Yahn (Splunk)** 22:05 Yeah, I mean, I go back to just, like, I like to evaluate the code being presented to me on merit, so if what is being presented to me is… is just, you know, slop that actually isn't adding value, then that's… like, let's not do that. If it's AI-generated code that, like, is resolving an issue, like, I mean, I definitely… I'm talking to a group of people that have a lot of experience in writing code, and you all are very good at it. You have a lot of years of experience of doing this. A lot of people that think you're describing don't.
And they're coming to the project with their own desires and their own reasons, right?
And I'm not here to tell them that they're right or wrong, for those reasons, but I am here to say that, like, you know, we can be stewards and we can help them participate in the community, that, like.
Rafael, I know you've done this, right? Like, there's definitely new people that have come here, and, like, you've been a great steward. Like, you've really shown them, like, you know, the ropes, you've shown them how to, like, contribute effectively. So I definitely, like, I want to be cautious in saying that, like, that was great. Like, let's use Rafael's example, and, like, let's try to emulate that.
let's… let's also, like, emulate the examples of, like, other people that have came on and said, like, look, you're just pointing, like, AI here, you haven't even reviewed your code, like, you're just, you know, adding more work here, like, let's close this issue. Like, that… I agree with both those camps, right? I definitely want to say that, like, and I think you're saying the same thing, Rafael, like, let's… let's try to, like.
**Rafael Roquetto** 23:31 You bet.
**Tyler Yahn (Splunk)** 23:32 be cautious, when we see those kinds of things. But again, like, let's just not… yeah, let's… I think, just to be clear, I don't think you were saying it either, but, like, let's not, you know, just…
**Rafael Roquetto** 23:41 No, of course.
**Tyler Yahn (Splunk)** 23:42 Tell people they can't come to the project because they've done other things in the past, right?
**Rafael Roquetto** 23:47 Yeah, no, 100%.
**Tyler Yahn (Splunk)** 23:48 Yeah.
That being said, to… Giuseppe, your point around, like, this… You know, even… that policy alone would let these people come in. Like, if we want to, like, let them come in on merit and say they're using us as a springboard, even, like, look, I had these great PRs accepted into OB, and now I'm going to go some other place and, you know, put some malware somewhere? Or try to put malware here.
Like, that's definitely something that we want to try to avoid. One thing I did want to say that is, like, recently we merged PR to get rid of the, committed binaries for the Java agent that were committed to our project.
We've tried to have just placeholders there, and I think this is another really good reason for that, right? Like, that's a great place where we have binaries in the project to have malware.
In fact, our decision to not commit, like, our eBPF-generated, like, binaries, like our object files, is… probably a really good one at this point, given the fact that we can't, like, review them effectively. And there's definitely ways that we could try to do some automation to do that, but, like, I think to your point, like, this is… this is maybe one of those things that we should try to be really strict about, like, when we see binary files in our, PR descriptions, like, or diffs, like, let's… Let's be careful, I guess, on that one, or reject them, I guess is a better way to say it.
**Giuseppe Ognibene (Coralogix)** 25:04 Yep.
**Tyler Yahn (Splunk)** 25:05 Yeah.
**Giuseppe Ognibene (Coralogix)** 25:06 Yeah, yeah.
**Tyler Yahn (Splunk)** 25:10 But yeah, thanks for raising this to the, the group's attention.
**Giuseppe Ognibene (Coralogix)** 25:14 Yeah, no problem.
**Tyler Yahn (Splunk)** 25:21 Okay, moving on. Giuseppe, you also had this other thing you wanted to ask about adding a… looks like a bot to OpenTelemetry eBPF Instrumentation?
**Giuseppe Ognibene (Coralogix)** 25:30 Yeah, we have, I don't remember who, but, someone added it to the other network channel. It's just a bot that says, like, look, there is this meeting.
I don't know if it can help to have more people.
Again, just an idea.
**Tyler Yahn (Splunk)** 25:50 Do you know how to add it, or are you asking how to add it?
**Giuseppe Ognibene (Coralogix)** 25:53 I don't know about it, I can search, no problem. I don't know if you want, like, all of you wants to add something like that.
It's just more or less a spam bot, I mean, but it's one week. Every week it will, Write a message on… No, that's gone.
**Tyler Yahn (Splunk)** 26:14 Yeah, I mean, I'm… that sounds… to be… yeah, to be direct, like, that sounds fine to me. You're talking about putting it in, like, the main public channel? That sounds… yeah.
**Giuseppe Ognibene (Coralogix)** 26:24 Yeah, yeah.
**Tyler Yahn (Splunk)** 26:26 Are there any other thoughts from folks? Like, is this too spammy for folks, or is this something they would appreciate?
**Mario Macías** 26:31 Once a week is… I don't think it's too noisy.
**Marc Tudurí** 26:39 I think it's good, because always I have to click… Four different places to the meeting, so…
**Giuseppe Ognibene (Coralogix)** 26:47 Yeah, okay, cool.
**Tyler Yahn (Splunk)** 26:50 Well, Giuseppe, yeah, if you can… you can find out how to add it, please do so, maybe in the Hotel Maintainers channel, ask there, and then, if you have any issues, like, let me know, I'm happy to help.
**Giuseppe Ognibene (Coralogix)** 27:00 Okay.
Thank you.
**Tyler Yahn (Splunk)** 27:02 Yeah.
Okay, next up, Mattia, you wanted to… talk about ConfigV1 and V2 having two different YAML libraries?
**Mattia** 27:14 Yes, I just found out that the config V1 and V2 have two different libraries for handling YAMLs, and this is introducing some silent bugs and, For example, hi everyone here.
NPR4529.
If you go… If you search for the config V2, There is the, case-sensitive, thing for the headers.
And, that changes the behavior for which we, obfuscate some headers.
And Yeah, I don't know if we should change it completely to be the same library, because that would be a breaking change.
But, I also don't have any other solution. We can try to unmarshall twice, or some kind of workaround.
I don't know. I'm… suggestions. There's also another bug with open ports, which fails to… to unmarshall a list of ports, like we did with Config.mev1.
Yeah, I haven't looked for other ones.
**Mario Macías** 28:39 Why do you say that the, removing one of the… of the YAML libraries will… will create breaking changes.
**Mattia** 28:52 Because people are, started to use the config v2 right now with some configs, and maybe changing library would change their behavior, and even if it's right, it will change the behavior, and I don't know if we should do that.
**Mario Macías** 29:09 Okay, so we can't assume that both libraries will Rs and the code YAML the same way.
**Mattia** 29:18 No, there is a difference between these two libraries, so there are some methods that we call on, On methods of the library.
Marshalling and marshalling, and that works only for one.
**Mario Macías** 29:33 Okay, okay, so if… but if we remove one of the… One of the libraries… I mean, there's… for example, in the library using V2, there's no way to… to provide your own… Your own un-martialers, even if we have to change the code.
**Mattia** 29:56 Yahn.
**Mario Macías** 29:57 We can do that.
**Mattia** 29:57 but that would duplicate the work we did with Configure1, and would also change the behavior, which is something we don't want for V1.x. So, I don't know.
**Mario Macías** 30:12 Okay.
**Mattia** 30:13 I would, I would prefer to just use one library.
**Mario Macías** 30:18 Yeah, me too.
**Mattia** 30:18 We should find a way to mark this as a bug and have a breaking change in between versions.
**Rafael Roquetto** 30:27 Do we have a… do we know, I mean, exactly what those fields are already, or otherwise?
We could just By… by investigating and getting a better idea of the impact.
**Mattia** 30:41 Yeah, we should do an audit, definitely. I know two for sure. One is the header, header enrichment, I think it's called. The obfuscations.
The other one is OpenPorse.
**Tyler Yahn (Splunk)** 30:57 What are these… sorry, can you explain those?
bugs? What… so, if I'm configuring the header enrichment, if it… deserialize, or, decode the, the YAML In V2 versus the P3, what's the different behavior I get?
**Mattia** 31:11 So V2 against V1 is that one is, wait, the VV1?
Yeah, config V1.
**Tyler Yahn (Splunk)** 31:22 Oh, okay, I'm sorry. I'm talking YAML v2, V3.
**Mattia** 31:25 No, like.
**Tyler Yahn (Splunk)** 31:25 You're talking config V1? Okay. Alright, sorry, go ahead, yeah. Yeah, alright.
**Mattia** 31:29 So one is the… one is case sensitive, and the other one is not. So… so if you have… if you have a config with a header, which is… Uppercased, for example, it… it won't work, won't work in one way, and in the other way, it would work.
Don't ask me which library supports it and which one doesn't.
**Tyler Yahn (Splunk)** 31:54 Okay.
Yeah, ideally, Okay.
Yeah, that's a good question. And then for the port stuff, it's just decoding, I'm guessing, numbers. Sometimes they get decoded into not numbers, in certain ways?
**Mattia** 32:10 Oh, it just fails to, to unmarshall it on second. I have here, or somewhere here.
It's very hard to find it in this… on all this slot.
Yeah, anyway, I think just one breaking change is enough to generate a discussion here, I think.
I will, will open an issue regarding this.
**Mario Macías** 32:50 Yeah.
**Mattia** 32:50 And maybe it's better to audit and see what's the… What are all the fields? And, discuss this,
**Mario Macías** 33:00 I do.
I'll have a look tomorrow offline and see if I can… Under… have a better understanding of each… Error, error, or failure, or breaking change.
**Mattia** 33:15 Yeah, so this one in the chat is the… is the error that you… that you see when you do config migrate.
Yeah.
**Mario Macías** 33:25 Yeah. Okay.
Huh. Yeah.
**Tyler Yahn (Splunk)** 33:29 Interesting.
**Mario Macías** 33:30 Probably we can provide both… maybe this other library has another way to override the marshalling… our marshalling, and we can provide both.
both APIs for… for custom on marshalling.
**Tyler Yahn (Splunk)** 33:46 Yeah, that's a good point.
**Mattia** 33:47 Let's… let's… I'll look at an issue. We can discuss this.
**Mario Macías** 33:51 Okay, I'll have a look tomorrow.
**Tyler Yahn (Splunk)** 33:55 Yeah, that sounds great, Mattia. If you could open the issue, can you just tag, Mario there as well?
**Mario Macías** 33:59 Yep.
**Tyler Yahn (Splunk)** 34:00 he doesn't miss it. Okay, perfect.
Okay, next up.
Steven, you want to talk about the 1.45, update? Semantic convention update?
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 34:14 Yeah, so I went down a rabbit hole with a, trying to fix a renovate PR for Weaver.
So it turns out the Weaver 0.28 to 0.29 update was broken, so I just thought I'd go ahead and fix it.
And I found that the OB registry As it's currently generated.
As not compatible with the latest version of of Weaver.
So… I had a look into it, and I thought that, oh, actually, this… requires a newer version of semantic conventions, so I thought, I'll just go ahead and update the semantic conventions.
There's quite a lot of changes.
But the… if you look at the co-pilot review, there's one thing in particular that I wanted to highlight, and it shows a braking change.
Which is around the, the HTTPS handling.
**Tyler Yahn (Splunk)** 35:11 This one here, right? Yeah.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 35:14 Yeah, so apparently… This update actually changes plain text.
export.
So, there's… the real question here is, Is this really a breaking change? Does this mean that we're blocked on semantic convention updates?
that's kind of what I wanted to highlight. In terms of the Weaver issue, we could either, you know, pineaver at 0.28 and just leave updates for now until we can get onto the latest semantic conventions, or there's a potential workaround I can do.
**Tyler Yahn (Splunk)** 35:53 So.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 35:53 with some of the, some of the registry config in Weaver.
**Tyler Yahn (Splunk)** 35:58 I will try to steelman this.
I'm just going to come out and say that I was not in favor of this change, but… The idea is that at the specification level, we now allow security fixes within minor releases, to be allowed, that Our breaking changes.
And this is something that the OpenTelemetry Go project as well adopted, and I think that the idea is that, like, it should probably be something we allow here as well, based on the OpenTelemetry itself as a project.
The insecure state of this by default was something that, was seen as a security vulnerability, and… It was shown to cause issues for folks, and that's why the default was changed here.
I'm… I'm happy if we want to classify it that way. I also think that, like, there are ways we can work around this, in our setup.
I… I do also wonder, though, is that, like, I don't… I don't… does Obi actually use this exporter?
That's, I think, maybe something we need to verify.
Because I'm pretty sure, like, by default, we use gRPC to export to a collector, and it's OTLP, but, like.
Our metrics export, I don't think, uses the HTTP… Oh, I guess it would be gRPC as well, because, like, okay, sorry, GRPC can also use TLS, and that's not on by default.
Yeah, I think it, like, we could… we could accept this, is what I'm saying from the hotel level, if folks on the call are also, open to that classification of… of this Of this bug.
I'm sorry if I'm not steelmanning that appropriately, but…
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 37:59 I mean, it's fine by me, but I didn't want to make the decision in isolation, hence I wanted to bring it up on the call.
If anybody else has got opinions.
**Tyler Yahn (Splunk)** 38:08 No, thanks, that was a good, good call.
Yeah, I'm happy to go along with what we've done in OpenTelemetry Go here as well, and use TLS by default. I think that we should include it in our release notes, and if we need to update our versioning .md to accommodate that, then… we need to follow, probably… I thought we already did, where we have bug fixes, but if we don't have, like, a call-out for security fixes in our versioning… We should, we should add that as well, because that's what this is going to be classified as, yeah.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 38:42 Okay, I can do that as part of this, VR.
**Tyler Yahn (Splunk)** 38:45 Other maintainers on the call? Does that seem… Like, a right idea?
Getting some nods with some frowned faces as well. So, sounds like everyone feels the same way as me.
Okay, yeah, let's go in that direction.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 39:02 Okay, thank you.
**Tyler Yahn (Splunk)** 39:03 Okay.
Okay, cool. Steven, sorry, that was yours. Giuseppe, we did just talk about this. Did you want to go a little bit more into detail here, or is this something we've already covered?
**Giuseppe Ognibene (Coralogix)** 39:18 No, I mean, it was just a message to let you know this, new proposal. It's, something that Rafael, advised me some time ago.
It's called Cochinella.
And, basically, you declare, like, a step-by-step rule, and, It should check the eBF code.
And apparently, actually, I just found that we have some, bugs in our eBF crops.
And… So, I mean, just to let you know this, in the future, I will add more, more viewers, to it, and it should also help us to find, like, race, condition, or… Stuff like that.
And I thought it's really cool, actually.
**Tyler Yahn (Splunk)** 40:12 Yeah, I'm… it's a little out of character for me, but I, like, it's one of those things where I actually wish that we had more guardrails, in the eBPF code, so, like, this is actually really helpful.
I can't always rely on Rafael to come in afterwards and be like, here's your guardrails, because you wrote this completely wrong. So it'd be nice to just have, like, CI or something like that, help me, instead of bothering him.
**Giuseppe Ognibene (Coralogix)** 40:34 Obviously, Coacinella will not, remove Rafael.
**Tyler Yahn (Splunk)** 40:43 Yeah, I don't think that's ever possible. He'll probably submit some bugs upstream to them.
So, yeah, no, I'm a big fan. Yeah, that sounds great.
**Giuseppe Ognibene (Coralogix)** 40:54 Thank you.
**Tyler Yahn (Splunk)** 40:56 Cool. Alright, well, with that then, we're at the end of the written agenda.
Are there things, or topics folks wanted to talk about?
**Giuseppe Ognibene (Coralogix)** 41:09 Did someone get into KubeCon Europe?
Yesterday, it was the… the…
**Tyler Yahn (Splunk)** 41:16 I did not.
**Giuseppe Ognibene (Coralogix)** 41:17 excuse me.
**Tyler Yahn (Splunk)** 41:18 Although the zero day has not been announced yet, but all of my talks for KubeCon main track.
were declined.
**Mario Macías** 41:26 I'll attend as a… regular attendee, since it's close to my city.
**Mattia** 41:34 Mine was declined as well, for the third time. That's almost.
**Tyler Yahn (Splunk)** 41:39 Really?
**Mattia** 41:40 Yeah. I…
**Tyler Yahn (Splunk)** 41:41 I thought, for sure, EU would have accepted it, but that's…
**Rafael Roquetto** 41:47 What was your talk, Mattia?
**Mattia** 41:49 Oh, still the same, trace log and trace profile correlation.
**Rafael Roquetto** 41:52 and we'.
**Mattia** 41:53 The Florian.
**Tyler Yahn (Splunk)** 41:54 Man… Let's…
**Mario Macías** 41:56 Keep all… all of them for KubeCon Japan. KubeCon Japan is the… is the event.
**Mattia** 42:02 No, we are still waiting for the observability day. Maybe, maybe that one is the lucky one.
**Tyler Yahn (Splunk)** 42:10 Yeah, I think that I… I… it's gotta get in there. Like, it's gotta get in there.
**Rafael Roquetto** 42:17 You guys gonna be at Fosden and Hotel Unplugged? I think.
**Tyler Yahn (Splunk)** 42:23 Is that Brussels in February again?
**Rafael Roquetto** 42:25 Yeah.
**Tyler Yahn (Splunk)** 42:26 Yeah, no.
**Giuseppe Ognibene (Coralogix)** 42:29 Maybe force them.
Not sure.
**Mattia** 42:33 Probably, yeah, it's…
**Marc Tudurí** 42:35 be the…
**Mattia** 42:35 95%, sure.
**Rafael Roquetto** 42:39 Cool.
**Tyler Yahn (Splunk)** 42:41 Rafael, are you going?
**Rafael Roquetto** 42:43 Yeah, yeah.
**Tyler Yahn (Splunk)** 42:44 Oh, nice.
**Rafael Roquetto** 42:46 Meaning, we were giving a talk on FASM about OB context propagation.
**Tyler Yahn (Splunk)** 42:53 Oh, cool.
**Rafael Roquetto** 42:53 And… Yeah.
So, I mean…
**Tyler Yahn (Splunk)** 42:56 Super exciting.
**Rafael Roquetto** 42:57 I've met a few of you.
**Tyler Yahn (Splunk)** 42:59 Beforehand, I might have actually… yeah.
No.
**Rafael Roquetto** 43:04 I met a Filipino… I've had a few of you in person, but not everyone, so the more the merrier. So, if Mattia shows up, it would be cool, and all the rest.
**Mattia** 43:14 Yeah, for sure.
**Roy Reshef (Kubex)** 43:18 Yeah, same here. I was also declined for KubeCon main event.
Still waiting on the holiday… Notification, I think it's next week.
**Tyler Yahn (Splunk)** 43:29 I think so, yeah.
Yeah, it's a… it'd be nice to know.
For travel planning, especially, yeah.
But yeah, Mattia, if that doesn't get accepted to the observability today, we gotta find you another venue for that, like… Yeah, cause that's a… that's a talk that needs to happen.
Cool.
**Mattia** 43:53 will get accepted, for sure. This is the right time.
**Tyler Yahn (Splunk)** 43:57 It has to.
**Mattia** 43:58 Okay.
**Rafael Roquetto** 43:58 Maybe… maybe it's time that we, you know, be done with this bullshit and start our own OBC or something, that we can do all the talks.
**Tyler Yahn (Splunk)** 44:06 Yeah, did you see that, like, year in review from the LFX thing, where it actually showed the contributions to OpenTelemetry actually outpaced Kubernetes?
Oh. Yeah, yeah, we're, like, the number one contributor to CNCF project now.
**Mike Dame (Odigos)** 44:22 That's crazy. I knew that we were number two for a long… that's, like, why I was really interested in Hotel to start with, like, oh, this is a big project. I didn't know that it had passed Kubernetes.
**Tyler Yahn (Splunk)** 44:32 I… I was surprised to see that as well. It was crazy.
But I think to Rafael's point, we need our own conference at this point.
HotelCon instead, yeah.
Awesome. Okay.
Well, cool, good to see you all. I, again, out next week, so I'll see y'all, next year, but excited to work on that stuff and see you all then.
Until then… Happy Holidays!
**Rafael Roquetto** 44:58 It's the human, yeah.
**Tyler Yahn (Splunk)** 44:59 Bye.
