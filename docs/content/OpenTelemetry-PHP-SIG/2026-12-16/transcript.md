SIG: OpenTelemetry PHP SIG
Date: 2026-12-16
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Tobias Bachert** 02:21 I'm muted, so…
**Brett McBride** 02:22 Oh, Hi, how are you?
**Tobias Bachert** 02:25 Good, and you?
**Brett McBride** 02:26 Yes, I'm really well, thank you.
I can tell it's a nice sunny day where you are.
**Tobias Bachert** 02:34 No, it's… A bright light right next to me.
**Brett McBride** 02:38 Oh, that's disappointing.
How have you been?
**Pawel Filipczak** 02:45 A.
**Brett McBride** 02:47 Hello, Pawel. How are you?
**Pawel Filipczak** 02:50 Could be better. I was sick a bit.
**Brett McBride** 02:54 You look very sick, actually. You look very sick and miserable.
**Pawel Filipczak** 02:58 Maybe because it's… it's my laptop cam, so…
**Brett McBride** 03:04 Be seancy.
I'm sorry to hear that.
**Pawel Filipczak** 03:10 So, how are you guys?
**Brett McBride** 03:13 I'm well, thank you.
**Tobias Bachert** 03:14 I'm good.
**Brett McBride** 03:15 Whoa.
**Pawel Filipczak** 03:17 Let's go to heat.
**Brett McBride** 03:30 Let's give Chris just, like, One minute, and then… There we go.
Morning, Chris, how are you?
**Chris Lightfoot-Wild** 03:45 Hello, morning. Sorry, what?
**Brett McBride** 03:48 So, alright, let's do a bid here, mate.
**Chris Lightfoot-Wild** 03:51 Yeah, it's pitch black here.
**Brett McBride** 03:53 That's go.
**Chris Lightfoot-Wild** 03:54 A few years ago.
**Brett McBride** 03:57 I'm so sorry to hear that.
Let's… let's push on. So… Was just reminded I think yesterday that most SIGs sort of shut down for… for a couple of weeks over the break, so I assume everyone's amenable to us doing the same, and I figure, let's take… sort of skip the next two.
Meetings and come back in the… in the new year.
For those that are around, feel free to take more weeks off, but, officially, everyone's happy to do that.
Let's do…
**Pawel Filipczak** 04:38 Okay.
**Brett McBride** 04:39 Excellent. The only other thing from me was, I've got one pull request in, which I think's the last thing that I wanted to do before getting a declarative config.
1.0 out.
So, I'd like to just, yeah, get that done in the next day or two, if I can. Let it sit as an RC for… Maybe a week or two.
Yeah, see if anyone… Finds any… finds any issues.
That's… That's probably it for me. I've been doing lots of little things, you'll see the pull requests, but… Nothing. Nothing too notable.
Does anyone else have anything they'd like to add to the agenda or raise for today?
**Pawel Filipczak** 05:27 From my site, I start to work on support for the… ZTS mode? I mean, TradSec mode.
So, I created a draft pull request, and… It works, so… I'm close to finish, so I have to… To reorganize some parts in the code, and… Maybe add some comments?
And so… And the most important part I have to… implement the test with the web server, I mean, the FPM. FPM is actually the non-trade safe, but… But, to Apache.
And FPM plus maybe NGINX to cover, let's say, web server tests with the web server installations.
And I'm wondering if I should do that in separate PR.
Probably in the same, because it will, you know, introduce a lot more configuration files and the… all of… all of those, you know, infrastructure things. So maybe I will do that separately.
But at least I will test it manually.
Ant-to-end.
then I will decide which PR should go first, I mean, the test, or the ZTS employee location.
**Brett McBride** 06:58 Yeah, that's a good idea. I mean, you would assume that the current setup would also work with, you know, Apache and…
**Pawel Filipczak** 07:06 Yes.
**Brett McBride** 07:07 That probably could go first.
**Pawel Filipczak** 07:09 Yeah, I want to make the MPM, I mean, the process manager or worker manager configurable in the Apache, so then we'll be able to choose the pre-fork or worker.
Which is, trade-safe, yeah.
So, I'm… Close to finish.
And I hope before the Christmas, I will create some pull requests.
**Brett McBride** 07:34 That's exciting. I'll be around to review it for at least another week. Yeah, that's really exciting. Congratulations. It sounded like that was going to be a very, very big job.
Did it end up not being as hard as you thought, or have you just been working very hard?
**Pawel Filipczak** 07:51 It was difficult, but I was planning it for a few weeks, so I had planned, and I was reviewing the code, and of course, agents helped me.
With the, with the refactoring, so… It went quite well, and it wasn't so bad as I thought.
And, yeah, so… I'm happy that it's close to finished, and I also made, a few tests with the Renken PHP.
Yes. And it also works with Franken.
I'm not sure if I tested all of the ways how it's working, so it has 3 modes.
And… and I'm not… familiar with the Frankl PHP, frankly speaking.
So I'm just… I'm just, you know… Trying to learn how it works, and fantastic content.
In parallel or so.
Yeah, it works.
So I'm… I'm double happy.
**Brett McBride** 08:57 That's great. That reminded me of something, maybe a question for you, Chris. Have you had a look at Laravel Rust?
**Chris Lightfoot-Wild** 09:06 Yes.
**Brett McBride** 09:07 No? Okay.
**Chris Lightfoot-Wild** 09:08 No.
**Brett McBride** 09:09 That's right. I just noted with interest that that's… that's a thing now, and
**Chris Lightfoot-Wild** 09:15 The live will go as well.
**Brett McBride** 09:17 Sorry?
**Chris Lightfoot-Wild** 09:19 And larval go.
**Brett McBride** 09:21 what's Laravel Go?
**Chris Lightfoot-Wild** 09:23 The other…
**Brett McBride** 09:23 Oh, the place go as well.
**Chris Lightfoot-Wild** 09:26 Yeah, one a day.
**Brett McBride** 09:29 Yeah, sure. I mean… I guess the real…
**Chris Lightfoot-Wild** 09:33 I don't know.
**Brett McBride** 09:33 LLM. That's really interesting.
**Chris Lightfoot-Wild** 09:37 Maybe we need to ensure this is branded as LiveLPHP, just to not confuse people.
In case the names of the authority, but yeah.
**Brett McBride** 09:45 Yeah, yeah.
**Chris Lightfoot-Wild** 09:47 No, I've not played around with it. Is that something you were tinkering with, or…
**Brett McBride** 09:52 No, no, no, and look, we're not a Laravel shop, I'm… Probably not, no. I've tried… I've used Eloquent, and it hurt my… brain, it's kind of… You just have to accept that it works without understanding how it works, has been my experience with Laravel.
No, I'm not planning on.
working… I was just wondering whether there was anything that OpenTelemetry PHP needed to be, sort of, aware of to interop with it.
Bye.
**Chris Lightfoot-Wild** 10:22 This is its own standalone thing, from what I understand, from what I've seen of it.
**Brett McBride** 10:27 Hmm.
**Chris Lightfoot-Wild** 10:28 Taylor All's opinionated way of doing stuff.
With the name Laravel on it.
**Brett McBride** 10:34 Sure, cool.
And I see you've been very, very busy smashing out, pull requests.
This week?
**Chris Lightfoot-Wild** 10:44 Well, the agent has, yeah. Sorry, there's just a massive wave of them. Like, there was one of Bob's older PRs that was a bit stale, and I just said, can you go and split this up? And it made about 10 PRs, so apologies. Maybe… I'm not… I'm not sure I'm doing the right floor here, because… Seems very noisy, so… have we got, like… Preferred way of working with this,
**Brett McBride** 11:10 No.
the film.
**Chris Lightfoot-Wild** 11:11 Me being a pain in the backside.
**Brett McBride** 11:12 No.
No, and yeah, it's a lot to get through, but… you know, I just treated them as one batch and got one agent to review all of them in conjunction, because there were a lot of similarities.
Yeah.
No, I don't… I don't have any… I don't… I don't have a better idea.
Except maybe for… Just plan them out and, you know.
rank them, you know, what's the most important. As I was looking through some of them, I was thinking.
I don't think anyone actually uses these, why are we maintaining them? Which I mentioned in, in Slack before, and I went and looked, you know, one of them's been downloaded 30 times, the OpenTracing shim, and probably.
**Chris Lightfoot-Wild** 12:08 Okay.
**Brett McBride** 12:08 It's real, zero times.
Sorry.
Yeah.
**Chris Lightfoot-Wild** 12:16 I mean, do we have… has our stance changed from the past, where other larger SIGs that obviously maintain things like the Hotel Collector.
**Brett McBride** 12:24 Hmm.
**Chris Lightfoot-Wild** 12:25 Do deprecate packages and ultimately remove them if… There's no antennas, or no active interest in them.
We also don't do that.
**Brett McBride** 12:35 We don't, but maybe we should, because it's… it's just more surface area.
Boris. Admittedly, we're probably a bit better equipped to handle that, in recent times. But I've… I still have it.
I still have a preference of not having to worry about you know, things that are unused, it's just extra work for us. So, I think the three I called out, I'm fairly confident. I just… Redundant or unused.
So…
**Chris Lightfoot-Wild** 13:12 Do we need to mic them as such, perhaps, then? And then…
**Brett McBride** 13:15 Yeah, so we don't have a processor As far as I'm aware.
I mean, it's easy enough to mark them as abandoned in packages, which will obviously get some attention, Yeah, maybe we need to… maybe we need to just think of a process, or invent a process.
to do that. Just put an issue up or something, leave it for a… period of time. You know, we are going to abandon this… We think it's unused.
Here are the stats, we think we're going to abandon it in… I don't know.
A period of time.
Or do we even need that? Can we… can we just… Just say that we're going to do it because… You know, small number of downloads, not currently working, no one's complaining.
**Chris Lightfoot-Wild** 14:13 Yay.
**Brett McBride** 14:14 That's… that's probably my aggressive stance on it.
Sweet, bye.
Yes.
What's that?
**Chris Lightfoot-Wild** 14:30 I did have another, I guess, related-ish question when I was thinking about… You've added the, like, scheduled runs, haven't you? So, obviously, at the moment now, the… you could trigger a lot fewer, sorry, there was a… contradiction. You could trigger fewer, workflows if you… the diff is only smaller in the PR, so it only affects, like, things that have actually changed.
**Brett McBride** 14:55 Yes.
**Chris Lightfoot-Wild** 14:56 Obviously, previously, all the instrumentation used to run, but they've added in a scheduled kind of, Runs where the ferry might pop up.
**Brett McBride** 15:05 That's a good…
**Chris Lightfoot-Wild** 15:06 So…
**Brett McBride** 15:06 It's… yep.
**Chris Lightfoot-Wild** 15:07 how… how do we get, kind of, notified of those better? Because at the moment, I guess you have to just kind of seek them out, just looking at the actions.
Like, it's a shame there's not, like, some other Plus, like a dashboard, like a… like a health dashboard or something of all the instrumentation that we can see stuff's failing. I don't know if it's just me not… But when you… when you go and look at, like, the main repos, like, And if it's got a green tick on the last run.
It seems fine, but, like, actually there's other instrumentation potentially failing, and we don't have a single player for it.
**Brett McBride** 15:42 Well, what does Contra… I thought we… hang on,
**Chris Lightfoot-Wild** 15:49 Quite a lot of the time, country has been… Red, but often with code coverage being the thing that fails.
Oh, okay.
So there is.
**Brett McBride** 15:57 I've got this… Hmm. Is this…
**Chris Lightfoot-Wild** 16:01 That's a… that's a… Yeah. Does that update… I presume that would update if one of the scheduled jobs had failed. The last failing one there…
**Brett McBride** 16:11 Yeah, I believe so. If…
**Chris Lightfoot-Wild** 16:17 It's just that I guess it should be, like, a mental note to check this, there's no other notifications, and maybe that's fine. We don't want to be pinged all the time.
One random package is broken.
**Brett McBride** 16:25 Alright, so… this is… this is the closest we have to a dashboard. I mean, I get emailed about it, but I also tend to bulk delete.
Those sorts of emails, yes, so…
**Chris Lightfoot-Wild** 16:43 I'm not looking to… Oops, sorry.
**Brett McBride** 16:45 So I was gonna say, I also think that, like, you know, spamming, Slack will probably… Just annoy people, or annoy us, or drown us in, yeah, drown us in notifications.
**Chris Lightfoot-Wild** 17:10 Yeah, I think it was more… it came to mind, because on one of the PRs, it had other failures outside of, like, its remit, and I was like, oh, I wasn't… I wasn't actually.
**Brett McBride** 17:18 Really broken for you.
**Chris Lightfoot-Wild** 17:19 It was a little bit broken.
**Brett McBride** 17:20 But you didn't know, because it hadn't run for weeks, or… yes.
**Chris Lightfoot-Wild** 17:24 Yeah, exactly that, and I was like, oh, right, I realize I've not gone unchecked anywhere, and it was a bit of a surprise.
**Brett McBride** 17:29 Yep.
Oh.
**Chris Lightfoot-Wild** 17:32 But that's fine. Cool, yeah, that works, I can just check that at times.
**Brett McBride** 17:36 Yeah, so it might be just worth verifying whether… so… I don't know this off the top of my head, but do we have a… You know, a weekly or a night… a scheduled run of all packages across Contrib.
So they are wrong, or maybe that's.
**Chris Lightfoot-Wild** 17:55 I think…
**Brett McBride** 17:56 We need, because then at least we could know that this dashboard, or this list, is recent.
**Chris Lightfoot-Wild** 18:03 I think you've set that up already, haven't you? Did you have…
**Brett McBride** 18:06 I don't know.
Damn.
**Pawel Filipczak** 18:11 Goku.
**Chris Lightfoot-Wild** 18:14 Sorry, Paul.
**Pawel Filipczak** 18:15 I think we don't have the weekly run.
I'm…
**Brett McBride** 18:19 It's waiting.
**Chris Lightfoot-Wild** 18:22 If you look at one of the workflows, I thought they were scheduled.
**Brett McBride** 18:26 Yeah.
**Chris Lightfoot-Wild** 18:27 Like, in the actual workflow files.
**Brett McBride** 18:29 Oh, gotcha, yep.
U-I-B.
**Chris Lightfoot-Wild** 18:38 I mean, no, in workflows.
**Brett McBride** 18:41 In the wrong spot. Oh, right.
Sip.
**Chris Lightfoot-Wild** 18:47 Internet Actually, one of those projects.
**Brett McBride** 18:52 Oh, just any project.
**Chris Lightfoot-Wild** 18:54 Yeah.
**Brett McBride** 18:54 Sure.
Cool.
**Chris Lightfoot-Wild** 18:58 Yeah, schedule airlines.
**Brett McBride** 18:59 Cool.
**Chris Lightfoot-Wild** 18:59 Awesome, thank you.
**Brett McBride** 19:01 Okay. Well, then it is fairly accurate, then.
**Chris Lightfoot-Wild** 19:06 So we can maybe rely on that for…
**Brett McBride** 19:08 Knowing? Yeah.
**Chris Lightfoot-Wild** 19:12 You forgot you added that part. What you did earlier.
**Brett McBride** 19:15 I added, yeah. It was added, and I was there.
Yes.
I, I, I do lose track of it.
Yes, I'm just looking at this, and I was actually thinking this independently today, but it would probably be good if we had our code coverage generated per package. I assume that this is the entirety of Contrib, which is… not as meaningful. You know, I'd expect.
**Chris Lightfoot-Wild** 19:46 Thank you.
**Brett McBride** 19:47 A released, stable version of something to have a higher coverage than a, you know, a 0.1 alpha.
Release, so that might be worth, sort of, exposing and publishing.
Oops.
**Chris Lightfoot-Wild** 20:05 Maybe that can give us a better argument as well for the things that you're saying.
Or maybe… Maintained, and the more coverage, and bringing our number down.
You don't come in.
**Brett McBride** 20:16 Oh my goodness.
Yeah. I'll take a look at that.
Peace.
Thank you.
**Chris Lightfoot-Wild** 20:27 How are we feeling about the Redis instrumentation? Is it getting a bit closer? There's still… obviously, there's a few back and forths, I think. Pawl, your,
**Brett McBride** 20:36 God.
**Chris Lightfoot-Wild** 20:37 Your views have been helpful.
Do you think it's getting closer and closer? There's still a few points now, I think, in the last round to address, but…
**Pawel Filipczak** 20:46 So, it looks very good, and you saved me a lot of work. I was also planning to implement it, at least, so thank you for that.
And, let's say, so it's… it's missing execute role.
But if you are not planning to include it into this pull request, then it's… Let's say, from my point of view, it's ready to merge, so… If you… I found some small issues, but they are not blocking.
So, so if you.
**Chris Lightfoot-Wild** 21:21 Well, I mean, so…
**Pawel Filipczak** 21:23 Yeah.
**Chris Lightfoot-Wild** 21:26 Yeah, well, obviously, I just prompted an agent to do the work anyway, so I'll give it an outline. Yeah, I'm happy to give it another round and see if it can get… executeRow in there.
**Brett McBride** 21:37 Yeah, just, I mean, this is gonna be the first dot release for it, like, 0.1, so,
**Chris Lightfoot-Wild** 21:43 Yeah.
**Brett McBride** 21:44 No one's expecting perfection.
In… in the first… The first release, either.
So…
**Pawel Filipczak** 21:50 Hmm.
**Brett McBride** 21:51 It's… it's quite acceptable to… I suppose… look, I suppose document if there are any known, shortcomings as, you know, things that could be fixed, but if they're not critical, and, you know…
**Pawel Filipczak** 22:07 Fair enough.
**Brett McBride** 22:07 Yup.
Yeah.
That's fine by me, I'm very supportive of that.
**Chris Lightfoot-Wild** 22:18 Awesome.
I'll, yeah, I'll try and do another round with it.
**Brett McBride** 22:21 Hi, And then…
**Chris Lightfoot-Wild** 22:23 Sorry, I just… I tried to slow down a little bit over the last couple of days. I just opened so many PRs, I thought, oh god, I'm just drowning everyone, so apologies.
Wow.
**Pawel Filipczak** 22:31 It was a busy week. I made a.
**Chris Lightfoot-Wild** 22:34 Don't forget.
**Pawel Filipczak** 22:34 Previews, and I was trying to understand each, so…
**Chris Lightfoot-Wild** 22:38 I'm sorry, I'm so sorry.
**Pawel Filipczak** 22:41 It's good.
**Brett McBride** 22:42 It's a good problem to have.
**Pawel Filipczak** 22:44 Yeah, 5th.
**Chris Lightfoot-Wild** 22:49 There's a few other SPI-based ones, and then, so I don't know if we've got time off, if anyone's had time to look at those. Sorry, I've… like you said, Brett, I've just woken up with mine, so I've not checked.
Yeah, I'll go through in that, see if there's anything, kind of, in that backlog.
**Brett McBride** 23:05 Yeah, just had, I don't know if… did we talk about this last week? I just… I just had this thought that, with SPI, maybe you could add some, sort of, top-level agent instructions on… how we… how you've, believe that we should be using SPI in all these packages, so that we can… But unless you're planning on implementing every single one to a pattern, just so that that pattern is known.
If… if others are going to… to… to do it?
**Chris Lightfoot-Wild** 23:40 Yeah. I think… I mean, it's picked up on Tobias' pattern as well, I think, so I could formally get the agent instructions in there for… to follow that, but unless anyone's got objections to what they've seen so far, I guess I could document that bit, and… Use that as a leading example.
**Brett McBride** 23:59 Yeah, well, yeah, I mean, if we've got something out in the wild now, which I think we do with Laravel, and we think that's a, like.
That's working, then let's at least codify what we have.
**Chris Lightfoot-Wild** 24:14 Yeah, there was another question around that, where… Maybe… It was the introduction of… obviously, like, with Agentic development, it's just decided, oh, come up with a new environment variable, which I thought was kind of the point of declarative config To move away from that.
So in places, it's like, oh, if I want support of both, env-based and file-based, I'll have to introduce a new MVAR for this.
**Brett McBride** 24:44 Why not for that.
**Chris Lightfoot-Wild** 24:46 I can't remember if I'm imagining this or not, but should we just not have that capability in MVAS? Because otherwise, we've just got a growing list.
**Brett McBride** 24:53 I think we should discourage it, but, I mean, there are legitimate needs, but I think for the same reason that, that… the… OpenTelemetry spec discourages, you know, just the explosion of, of environment variables. You know, we should… Discourage it, so maybe the instructions are… You know, you need to have a good reason.
Like, it's… it's not… Yeah, it's not fairy dust to sprinkle all over everything, just in case.
You know, our preference is declarative.
config for… for any… anything non-standard.
I think configuration of auto-instrumentations is preferentially done through declarative config.
**Chris Lightfoot-Wild** 25:48 So, we're happy, I guess, then, that we would keep the default configuration… Why did the flexibility then go to declarative?
I think so.
**Brett McBride** 25:58 That's… yeah, I think that's where to steer people, so yeah.
Package some bolts, and then… Yup.
Yes. Yes.
**Chris Lightfoot-Wild** 26:08 But that's the ecosystem, like, preference, isn't it? That's what we're… and we're just following that, so if we can…
**Brett McBride** 26:12 Yes.
**Chris Lightfoot-Wild** 26:13 I can't remember, we might need to, I guess, signpost that a little better, potentially, just to say why we're doing it.
**Brett McBride** 26:21 Yeah, yeah,
**Chris Lightfoot-Wild** 26:23 At least on our packages, then people have got an idea.
**Brett McBride** 26:25 Yeah, and look, I don't know if there's any… Anything concrete in the spec that… says either way. I think it's… yeah, I suspect it's more of a case of, environment variables.
Aren't a… aren't a rich enough, Means to… to do some of the… configuration that we need to do. You can do a lot more with declarative config, which is why it exists.
Yeah.
Yeah, so I do think that's worth… again, codifying.
If we can, even if it is as agent instructions.
Possibly also worth, and I haven't… I haven't looked at this at all, but can we influence the co-pilot code reviews in any way? Like, it's… I think it's probably doing a fairly general you know, built-in code review tool, but can we tell it to also read our agents' files? These are the rules that we'd like.
Code to follow, and so that could… that could just help to improve and enforce Or at least be aware of some of our, some of our own rules.
**Chris Lightfoot-Wild** 27:50 Do we know, how long do we have co-pilot?
Budget. Is it just always gonna be there?
Oh.
**Brett McBride** 27:57 Leafs are, yeah.
**Chris Lightfoot-Wild** 28:01 So, is that the… the trial of, Claude we've been given, you know, it's not a forever thing, is it? So it's just.
**Brett McBride** 28:08 Try to use it.
**Chris Lightfoot-Wild** 28:09 Well, it was available, but… At least the per- you know, personal one,
**Brett McBride** 28:16 Yeah, the co-pilot one seems more… Or at least long-term, if not… if not permanent.
Yeah, a few. Claude, Claude, I'm not so sure.
Like, it's very much marketed as a 6-month trial. It may be a continuation of Extensions, but we don't know that.
And, I mean, at the end of the day, it shouldn't matter. They can both read. They can all… Agents.md is a… Standard.
Yeah, I think it's fairly well implemented by most, sort of most LLM, sort of, coding platforms now.
So… That would be the place for Buddhas.
as the most… that seems the most accessible place to do it, so I'm not… I'm not suggesting we, sort of, twi… I'm suggesting we, if anything, we find a way to point or make Copilot code review aware of our agents.md. Wow.
**Chris Lightfoot-Wild** 29:19 Yeah, maybe just more… again, my own… thoughts and feelings, perhaps, but just not trying to put people off unless they've got an agent, they can't contribute, because there's so many rules, and… things to follow, and, like, there's a lot of context to pick up on. Obviously, it's nice to still… Dip your toe, pick up a small fix or whatever with a few lines, you know.
**Brett McBride** 29:42 Yeah, but yes.
**Chris Lightfoot-Wild** 29:44 do that way as well.
**Brett McBride** 29:45 That's true, but again, that's… that's fine, because I think we're only talking about the code review aspect, so, you know, we will probably… One of the first things we tend to do when we're reviewing a pull request, whether it was written by a human or another agent, is get a co-pilot review going on it, or I'll use my own LLM, or both. So that doesn't… Yeah, I don't think that locks… locks anyone out. You don't have to know that, up front, but it might save you a couple of… You know, follow-up commits for rules that you didn't know about.
is my fuel.
**Chris Lightfoot-Wild** 30:31 Yeah, true.
**Brett McBride** 30:32 That's not what I'm forgetting about.
Easily.
**Chris Lightfoot-Wild** 30:37 Then the final bit, sorry, was the… you said about the RC. There's two PRs that, again, can be closed if we… but that touch that stuff with, sanitization.
That are in core? Have you seen them, Brett? Do you… obviously, if you've already got… the baseline… settled, and you don't want to change it, then maybe those PRs are just redundant. But there was some comment there from Tobias about Using, like, a general instrumentation, and… Providers for the different components to be dropped in.
But…
**Brett McBride** 31:14 I'm not entirely sure which… Request you're talking about.
**Chris Lightfoot-Wild** 31:22 Of the sea of many of them, so yeah, it's hard to…
**Brett McBride** 31:27 Cool.
**Chris Lightfoot-Wild** 31:28 In color, yeah, there's, like, two. I think one of them was, like, 2172, maybe? 2197?
numbers off the top of my head, but you filter it by…
**Brett McBride** 31:39 sanitization option, yep.
**Chris Lightfoot-Wild** 31:41 Oh, yeah, that was the first one, and then…
**Brett McBride** 31:43 Oh, and there's a follow-up.
**Chris Lightfoot-Wild** 31:44 boom.
Well, there was a split, because it kind of went in two directions.
Mmm.
**Brett McBride** 31:52 General section.
**Chris Lightfoot-Wild** 31:53 Yeah, that was the other one, yeah. So there's a… But neither of them, obviously, they can just both be shut. They're just drafts, and so the first one was added in, then Tobias had made a suggestion about doing it differently, then the agent got himself in a muddle, and there was a bit of back and forth between… agent reviews and whatever, and I decided I'd just split to give the… Because my agent got to a point where he was like, oh, I think we've gone too far now, let's try and, you know, dial it back a bit, and decided that was the point to create a second alternative, and then… Again, maybe neither of them are goers, but…
**Brett McBride** 32:30 Okay, I'm not… I'm not sure that I've even looked at this before. It doesn't…
**Chris Lightfoot-Wild** 32:37 Oh, sorry, not to put you on the spot, it was like, if you could have a look and decide, like, maybe it's something you don't want to do, at all, but…
**Brett McBride** 32:43 Yeah, yeah, happy to have a look at both of them.
**Chris Lightfoot-Wild** 32:47 He was trying to get the baseline in for the contribHTB config for the sanitization options through. Yep. I think you've already got something that might support it in there or not, but sometimes it looks like things get dropped if… Yeah, if you just have a… if you would mind having a look.
**Brett McBride** 33:04 It might be related to something I was… starting to… plan to do, or was going to do next, or just did. Yes, I will have a look. I'll have a look at both of them.
**Chris Lightfoot-Wild** 33:17 I tagged Niamh, sorry, Nive, Randall, I tagged you, Tobias, as well, on the first one, just saying I wasn't entirely sure.
It headed in the right direction from your initial thoughts.
**Brett McBride** 33:31 So…
**Chris Lightfoot-Wild** 33:32 Apologies, if you've not…
**Brett McBride** 33:33 Okay, yep.
Yeah, I think… Yeah, okay, well, there's a bit of… Content in there to give me some context, so, I will… yeah, I'll have a look and see how that fits in with, sort of, what I was planning for declarative config as well.
**Chris Lightfoot-Wild** 33:56 Again, if not, like, you can close them off, it's not…
**Brett McBride** 33:58 Hmm.
**Chris Lightfoot-Wild** 33:59 Yeah. Null of Lost. It was just trying to get the contrib thing in, and, yeah.
**Brett McBride** 34:04 I don't get a lot of chance to do. Yep, understood. I will… yep, we'll look at that in the next 24 hours.
Tobias.
**Chris Lightfoot-Wild** 34:13 Virtual.
**Brett McBride** 34:16 Here.
Cool. Does anyone else have anything else to add?
Today, to close out the year.
Opportunity?
Oh my god.
**Chris Lightfoot-Wild** 34:29 Thanks very much, everyone. It's been a good, working with you all. Through to you.
**Brett McBride** 34:33 The rock outside, please, Ruby.
Yes, thank you for all of your inputs this year. Don't forget to turn your computers off, and disconnect if you're able.
I plan to.
**Chris Lightfoot-Wild** 34:47 When's the next… when's the first one back then? Are we doing…
**Brett McBride** 34:50 What is it off.
**Chris Lightfoot-Wild** 34:52 employment.
**Brett McBride** 34:52 30th off… is that about the 5th or so? 5th of June?
**Chris Lightfoot-Wild** 34:57 Okay. I won't be back until the second week, then. I've got, time off already in early next year, so… See you a week later.
**Brett McBride** 35:06 Alright, but one little tiny bag of fun, but…
**Chris Lightfoot-Wild** 35:09 I think it'll be the sixth one, the ones that are…
**Brett McBride** 35:13 Is that a 6? Spent off, so we've got 8.
Code, code. Yeah.
60ish.
You're gonna be your wife. Alright.
I think we're done. Thank you for your time, everybody. Have a great break.
Sit online, and see you next year.
**Pawel Filipczak** 35:31 Same too.
See you next year, and Happy New Year!
**Tobias Bachert** 35:34 Through that.
**Brett McBride** 35:35 Thank you. Goodbye.
Much worse.
Not really.
