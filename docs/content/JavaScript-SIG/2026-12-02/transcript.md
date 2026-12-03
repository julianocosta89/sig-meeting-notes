SIG: JavaScript SIG
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trent Mick** 00:25 Light agenda, too.
**David Luna Bistuer** 00:28 Yeah.
**Trent Mick** 00:31 Are you the armadillo or the coyote?
How's it going?
**David Luna Bistuer** 00:39 Well, doing well.
Just doing some… Well, Gad, if you are curious in some sentences in the, EDAT, Keep pushing on the idea of having feature-separated things.
Based on the extensions that you proposed.
**Trent Mick** 01:00 Is that that PR that I saw? Shizad was…
**David Luna Bistuer** 01:02 Yeah.
**Trent Mick** 01:02 Looking at? Okay, I… yeah, me and I haven't taken a look, but yeah, okay.
**David Luna Bistuer** 01:11 Hi, I'm Marylia. Hi, Marc. Rakuten.
**Marylia Gutierrez** 01:14 Hello? Hello.
**Jackson Weber** 01:16 Yep, good morning.
**Trent Mick** 01:18 Well, that's why I thought there was no agenda. I was looking at the template, I'm like, oh well, okay, I guess we're not gonna talk about it.
**Marylia Gutierrez** 01:23 We are done! Bye!
**David Luna Bistuer** 01:25 Yeah.
**Marylia Gutierrez** 01:26 next week.
**Trent Mick** 01:26 Yeah.
**Marc Pichler (Dynatrace)** 01:47 I have too many windows open today again.
Let's see, where is…
**Trent Mick** 01:54 Do you want to cheat and uncheck that security checkbox?
Nothing's changed in this PR that's gonna affect those security reports, but…
**Marc Pichler (Dynatrace)** 02:03 Yeah, it kind of feels wrong to do it, Did you try to rerun the,
**Trent Mick** 02:10 I haven't. I haven't yet. I can do that, and then we can wait another 15 minutes for them to fill, but, sure, might as well. I'll see if I can.
**Marc Pichler (Dynatrace)** 02:29 Yeah, I think the cores to the Trex API are getting lost. This has happened before as well, back a few months ago, I ran into the same issue.
Sometimes a rerun helps with that.
**Trent Mick** 02:48 So I'm rerunning the CodeQL build, and you think that's the thing that will update the CodeQL… check status? Is that right? Because they show up as separate checks.
**Marc Pichler (Dynatrace)** 02:59 Yeah, they show up as separate checks, and then,
**Trent Mick** 03:03 But is it the same thing for… oh, it is for Zismor, there's this… because it's just way at the bottom, but yeah, okay.
**Marc Pichler (Dynatrace)** 03:09 Yeah, usually it, creates a check.
with the checks API, then gets an ID back, and then it, or is another, makes another call with that ID to update it as, finished, or failed, or whatever.
**Trent Mick** 03:30 Okay.
I mean, I understand there's a separate checks API to call back, but I'm surprised that they're listed as separate items in the list of… Checks here.
**Marc Pichler (Dynatrace)** 03:41 Yeah.
**Trent Mick** 03:41 Why would you do that separation?
Okay, I marked those to rerun, we'll see what happens during this meeting.
**Marc Pichler (Dynatrace)** 03:57 Alright, I guess we can get started with… regular topics. Marylia, you have the first topic here.
**Marylia Gutierrez** 04:06 Yeah, it's been a couple of months since the last time I got replies, so yeah, just sharing the feedback for the past couple of months. We got 8 replies. That is both for the, like, core and contrib, with the average score, like, 4.5.
Yeah, the majority of comments are saying, like, they have a good experience, but there is a recurring team of, like.
taking, like, long for reviews, and some people saying, like, if you're not already, like, a maintainer or a provercharge, like, you don't have a role, they're not feeling as appreciated, like, I feel like those, like, those that don't have a title are taking longer to receive any feedback compared to others, so that has been, like, a recurring comment between the feedback. And one suggestion, so that one was brought, like, the last time, and someone brought again.
So just bring it here, like, yeah, there was one about, like, if there's any way to automate the changelog generation, because I think people keep forgetting. And the other is the documentation for running, like, browser and the Weber, like.
things locally, because, yeah, I think a lot of people say, like, I tried this locally, everything passed, I created my PR, and everything keeps failing, but they don't see any documentation on how to test things locally, so that is also one that people brought up last time, and yeah, the… it got up, again, for new people. But yeah, so these are, like, the feedback in general, like, good people talking about, like, it is very, like, receptive and things like that, so good feedback. It's just, like, the frequency and how long it's taking and stuff.
**Marc Pichler (Dynatrace)** 05:45 Yeah, I think the, review cycles being longer is also a bit of an… a bit of a problem with the volume that we have right now on PRs coming in. I try to close a few of them out every week, but then, more take their place.
**Marylia Gutierrez** 06:13 Yeah, because I feel like I also… I dedicate, like, sometimes every week to review, and I use, like, the PR dashboard to get ones that are older as well, to get something like that. But because I was out for a little while, I feel like I'm still behind on those things, but yeah.
**Trent Mick** 06:32 I still feel that the volume that I have in the last months changed from a mode of try to look at everything to… prioritize before even really getting a chance to know the PRs or issues, and like… Yeah.
where prioritization is going to fall to if… if and when we pick, focus topics. So… or things like, there's a bug here, and that's something we gotta fix, that's going to be priority, versus something that's just, like.
Yeah. I don't know, new features or other things that can be prioritized away. So yeah, I mean, I understand it's going to be hard for someone who's coming in, doing a thing that's important to them, but isn't on focus topics necessarily, or… certainly, I could see that happening.
Not getting attention.
**Marc Pichler (Dynatrace)** 07:17 Yeah, I was gonna say…
**Jamie Danielson** 07:18 We have a breakdown of, like, the ones taking longer of what type of PRs they are, between, like, feature, fix, or things like that.
Because that, I think, will help, too, probably. I wonder… what I… I wonder if we can come up with a way, like.
Where the robots help, or whatever, but, like.
One, if… not to respond to them, necessarily.
But even maybe, like, trying to think of, like, is there a more automated way that we could say, like, this is on the radar, but since it's not a focus topic or bug, that it might take a little bit longer? But I don't know if that feels any better, if it… There's, like, a bot saying that versus…
**Marylia Gutierrez** 08:04 When there is… when they are contributing for the first time, they do get a message explaining this.
Like, saying, like, if, like, for example, if it is not a topic, like, things might take a while, like, and also.
**Jamie Danielson** 08:16 Explain it.
**Marylia Gutierrez** 08:16 because we were getting people just, like, opening and tagging maintainers right away, so that message is pretty much to say, like, it's gonna take some time, take a while, I think, like, you just have to also understand how open source works, and talking from my own, like, perspective. So, yeah, I am a maintainer, like.
8 repos, and I basically give priority to, like, bug fixes, and things that I can see was a human who created. If somebody came with, like, the description that is all AI, for me, they go to the bottom of the list, because that is already breaking our policy.
they should not be doing this. So that is also why if I see there is an actual human behind that wants to contribute and kind of, like, be part of the community, I give priority to them, pretty much.
**Jamie Danielson** 09:04 Yeah, I feel like… yeah, there's two things here. One, I think the score is actually pretty good, maybe even higher than I would have anticipated. And then there's the… the part that will be… I guess, like you said, there's only so much you can do in open source repo if we have a lot of things going on.
being aware of it, I think, is useful, though.
**Marc Pichler (Dynatrace)** 09:27 I wonder if this course is also, like, a case of survivor bias, because I think the, The survey only goes out to PRs that have been closed or merged.
**Jamie Danielson** 09:44 Oh…
**Marc Pichler (Dynatrace)** 09:45 So…
**Jamie Danielson** 09:46 That's a good point.
**Marc Pichler (Dynatrace)** 09:47 I think that kind of skews the score a bit more towards it looking good, because, of course.
when you… Usually, we don't close that many PRs, and then when your PR gets merged, you're happy anyway.
**Jamie Danielson** 10:03 That's true.
**Marc Pichler (Dynatrace)** 10:04 So…
**Jamie Danielson** 10:13 For a little while, we had, like, a… like, an hour session where we'd try to review a few PRs, together.
I wonder if there's a way that we can find… the problem we ended up having, right, is we'd go through some of the really complex PRs, or, like, not straightforward ones, and it would kind of take a while to… decide what to do, and it might have been, like, oh, we don't have an answer to this yet. So I think that's the hard part, is like, is there a way that we can… do that more, efficiently, I guess? Especially if it involves, like, hey, we want to get feedback from each other.
like, you know, hey, I'd love another maintainer to chime in, or another person familiar with the area.
The part that I know I struggle with is GitHub notifications. I can't really rely on them.
very much because there's so many.
But, like, I think it is useful sometimes in Slack, even if we're like, hey, I was looking at this PR and I'd like another set of eyes, even if it's in the hotel.js dev channel, so it's still a public channel for whoever's around and involved. If we keep doing that, maybe that's useful.
**Marylia Gutierrez** 11:27 Yeah, I think, like, the thing we were doing, like, have part of this call at the end, like, take a look at PRs, making sure that not necessarily they are reviewing the call, but it's somebody at least looking at those, kind of like this. We see whoever has the knowledge to review, but yeah, I think, like, then continue to just… Having async conversations on the other channel, yeah, seems fine to me.
**Jamie Danielson** 11:54 And then how about the… the tests?
Sweets.
I haven't tried running browser and web worker test suites in a while, so…
**Marc Pichler (Dynatrace)** 12:03 Yeah, I think that came up last time as well, and then we checked ContributingMD, and it actually says how to run them.
**Jamie Danielson** 12:10 It has, like, npm run test browser, doesn't it?
**Marc Pichler (Dynatrace)** 12:13 I think so, yeah.
**Trent Mick** 12:16 And I think that's all the documentation you need to run them, unless… They're making some assumptions of dependencies that… like, I don't know. If you don't have Chrome installed, then it doesn't work, I think, right? Because it's running headless Chrome, but…
**Jamie Danielson** 12:30 That could be. Another thing… we probably talked about this before, and my apologies if I'm re… rehashing old things, but is it worth us… having, like, an Agent's MD or something like that in there, even if it's something like.
If you're using an agent, go look at the contributing guide or something like that.
**Trent Mick** 12:55 Read the docs.
**Jamie Danielson** 12:56 people are…
**Trent Mick** 12:57 RTFM is the whole content of…
**Jamie Danielson** 12:59 It is, but even if you, like, do we have to be more direct about telling people's agents to RTFM?
Because even if we don't… we don't want… okay, I agree we don't want full AI bombardment of PRs and issues and all of those things, but also being realistic, most people are using some kind of AI in their stuff these days, especially if they're new contributors. And that's not necessarily a bad thing. If it's full AI, that's a bad thing, right? Like, you should have your name all over that, but… having something that does guide whatever agent they have to better practices. Is that worth… Adding in there.
**Marc Pichler (Dynatrace)** 13:41 F?
long been wanting to add an HMSMD, And in general, maybe structure the whole thing a bit more agent-friendly. Usually agents do an okay job right now, anyway.
But… I think also things like pointing people towards the spec.
And, which package uses which semantic conventions is already very helpful to People that are trying to do things, because it catches things that wouldn't be SPAC compliant would be not SAMCOMF compliant early.
So when a person is trying to make whatever feature they want to get in happen, it would tell them that, hey, this is probably not spec compliant, and there's maybe another way to implement another feature that's already in the spec that We'll get you what you want.
So… I think that the first step in AgentsMD that just binds people towards stocks is a really good idea.
And then we can expand on that, maybe.
**Jamie Danielson** 14:55 I mean, those things would…
**Trent Mick** 14:57 Get in any generic developer documentation as well, right?
Yes, ideally, like, the target could be humans as well.
**Jamie Danielson** 15:04 as an example, recently someone had asked a question for an internal repo, where it was like, hey, I noticed these two things have drifted out of sync, right? Or, you know, or I have a change that I want to make, should I make it in… you know, the README or the contributing or whatever, or should I make it in Agent's MD? And the point that I've been bringing up more and more lately is generally, people are keeping their agent MD files more up-to-date than any other docs, because it's more obvious and more fast when a robot gets it wrong versus a human, or at least, I don't know, people deal with it, quicker? I don't know, for better or for worse. But even if the Agent's MD just very specifically points to, like, here's the focus, like, the kind of an index of important docs, right? Like.
be sure to review the focus topics. If it's not a focus topic, then give a note to the contributor of whatever, why this might take longer. Here's a link to the contributing MD that includes development steps. Here's a link to, like, just a couple of things using the Agent's MD as, like, an index, just to really emphasize to whatever agent… because I think most… Do they all use AgentsMD now, or… I don't remember if any of them use something else, but, like, that… that could be at least a good… first step.
I think we need to have that in there.
I'm happy to, like, submit a first draft of one, and see what we wanna… Tear apart on it, or add on it, or whatever else.
And see if it helps at all.
**Marc Pichler (Dynatrace)** 16:44 I think it's a good idea.
Because I think it will filter… I think it will filter things before they become a problem, and then… people will.
like, one, hopefully we'll get, some PRs that will be somewhat easy to merge.
And two, people will know things before, they actually open the PR.
And it might help set the expectation properly.
Sorry, go ahead, Marylia, you wanted to say something?
**Marylia Gutierrez** 17:23 I'm just gonna say, like.
just don't think this is… will, like, really solve the problem, because the collector tried this, they created an Asian file, they're like, yeah, this is it, and then, like, people are not… still not reading, so…
**Jamie Danielson** 17:37 We've solved it!
**Marylia Gutierrez** 17:39 I kind of, like, joked that we're like, we are trying to talk with the contributors, they're like, we are ignoring you, and then, like, we are using agents. I'm like, okay, let me talk to your agent, and then our agent is also ignoring us. I was like, okay, then I'm just gonna sit in a corner and cry, but yeah, we are getting ignored by everybody, but, like, it… It wears… like, it wore… like, we can try it and see what happens, and the good thing is, like, we can always point enough for people that don't follow, and just, like, say, see, you're not following, just close, like, don't waste time trying to discuss with, like, AI things that are not well, like.
People don't put their, like, their time to it. It's not worth it.
**Jamie Danielson** 18:19 I would love to try a thing, because, again, similarly thinking, like.
okay, a lot of models are very verbose. Some of them have gotten better now, right? But, like.
lots of people, even internally in previous roles, we've had, like, you know, an extra thing in there that says, you know, go reread your PR description, and, you know, there's, like, a simple English skill, or there's, like, certain skills that are, like.
Like, make this more human consumption.
consum… consumptable? Consumable?
**Trent Mick** 18:51 consumable.
**Jamie Danielson** 18:51 But, like, something in that, even to help in that regard.
I'm trying to think of how to do that without… Using up everyone else's tokens when they're trying to… something reviewed, also. Because that doesn't seem fair.
**Trent Mick** 19:10 Don't take on any guilt about using other people's tokens.
**Jamie Danielson** 19:12 If they're…
**Trent Mick** 19:13 Ramming, if they're pointing their agent to… Yeah, anyway. Okay.
I'm… Never gonna be the cheerleader for… AI?
stuff, but putting agents.mde sounds fine if it's a focused way of someone to come up with a bunch of bullet points on Here's how to… Better contribute?
My gut is, but again, this is without a lot of experience, is that, like, if you're feeling like Agents.md is a great place to put some stuff, then it probably belongs just as well in some other dev… Of course it does. Of course it does, but… but… but… whatever, if agents.md, some stuff in there seems… is a way that might improve some of the PRs coming in, then, like, go for it. We can… Then move stuff out to other developer docs at some point.
**Jamie Danielson** 20:07 If my talk gets accepted at KubeCon, you will hear me go on a full-on rant for probably 25 minutes, where it's literally all about this, but… I'll have to write a blog post either way. But yes, it's… ideally, our contributing guide is up to date, and people are reading it, the whole thing, top to bottom. However, I think… We need to be more realistic.
**Trent Mick** 20:28 What Marc's gonna show here is literally, like, the fifth thing…
**Jamie Danielson** 20:31 Girls, girls.
**Trent Mick** 20:32 Running… running tests… in the running tests section there, though, is…
**Marylia Gutierrez** 20:36 Hmm.
**Trent Mick** 20:36 How to test for browser and web workers.
**Jamie Danielson** 20:38 Yeah.
**Marc Pichler (Dynatrace)** 20:39 Maybe… maybe it's a bit too verbose, though.
The whole guide. Yep.
**Trent Mick** 20:43 Yep.
**Marc Pichler (Dynatrace)** 20:44 It could probably just be a development quick start.
do this.
**Jamie Danielson** 20:50 That's why we added.
**Marc Pichler (Dynatrace)** 20:51 the development.
**Jamie Danielson** 20:52 Quick start at the top, so that you do have…
**Marc Pichler (Dynatrace)** 20:55 And then…
**Jamie Danielson** 20:56 Having… sorry.
I'm gonna mute myself.
**Marc Pichler (Dynatrace)** 20:58 No, argued. Then we can do…
**Trent Mick** 21:02 Is there a reason that…
**Marc Pichler (Dynatrace)** 21:03 And also, if you want to run the other tests, this is how to do it.
If they fail, your PR won't get accepted, and that's it.
**Jared Freeze (Palo Alto Networks)** 21:13 Can I make it a suggestion? So, the test should be unit tests.
And test should be absolutely everything.
Like, just let it storm, just, like, collect everything in prefix or postfix, what, you know, whatever.
That way, test colon browser is just part of test, and if you just launch it and it starts installing Playwright, then… good, because that's what you're… that's what… probably what you intended, right? The only reason we didn't do that is because it's super heavy, but I think that's what that word would mean to me, which is… it's not a subset if it's such a short verse word.
**Trent Mick** 21:52 So, I was… okay, yeah, when… I started to speak at the same time, I was gonna ask why test browser, test web worker are not part of… NPM test, because it…
**Jared Freeze (Palo Alto Networks)** 22:01 because it…
**Trent Mick** 22:02 But…
**Jared Freeze (Palo Alto Networks)** 22:02 starts out.
**Trent Mick** 22:03 But then you said it installs something on my machine, and I'm like, oh god, okay, maybe that's fine, but yeah.
**Jared Freeze (Palo Alto Networks)** 22:08 Well, NPX Playwright install may or may not be in the commands. It's better to not do that and let it warn and fail, so we'll make sure that it does that.
**Trent Mick** 22:19 If it's an NPM dependency, then why is that not part of, like, NPMCI? That's just in our Pichler log file. Like, I would want to re-review that, but let's… let's look at making test browser, test web worker, just part of running npm test. Awesome. I shouldn't have to know to do that separately if it happens to be a module that… Targets the browser as well.
**Jamie Danielson** 22:37 Even another thing even adding in here is, like, you know, commented outline. If a browser change, npm run test browser is still part of a quick start if you're making a browser change.
So either one, I think, is… Reasonable.
**Jared Freeze (Palo Alto Networks)** 22:52 You know, NX is supposed to solve this. We may need to adjust the NX.
watch changes… The thing, because it's not supposed to run every package.
If it's cached. I mean, the first time, yes, but after that, when you're working, it's just supposed to sort of run the right thing.
We can check that out, too. Maybe that helps.
**Marc Pichler (Dynatrace)** 23:17 Capital.
So we have a bunch of ideas.
I guess the easiest one for now is, Updating the docs, second easiest is probably also including all the other tests in test.
And then we also have the HMSMD.
Thing that we can do, which might be a larger impact thing.
Personally, I think I prefer 2 and 3.
Because the NPM run test, I think that's one of the things that everybody runs into, where, They expect all the tests to run, but they don't right now.
I'll move.
I can look into making that change.
It should be fairly straightforward as well.
And Jamie, if you're interested in getting started on HSMD, would also very happily review that and see that we can get that in.
**Jamie Danielson** 24:43 Tried to put a few notes.
There, so we don't lose them.
**Marc Pichler (Dynatrace)** 24:48 Thank you.
I guess for the sake of time, we can move on to the next topic.
We can continue the discussion, async on the… Ideas here. And then, we'll follow up next week.
David.
**David Luna Bistuer** 25:09 Okay, smaller one.
I hope it doesn't involve any agent.
But actually, I was wondering if, that's okay, so we had a conversation with Trent yesterday. No, sorry, last week, I think it is.
And sometimes when you're building a… with the SDK, and you want to build a pipeline for purposes in the spans, and that has seen something, you actually… having the multi-spam processor comes handy. So, usually what happens is, like, the user ends up making its own ver… his own version of the… Multispam processor.
So, my question was wondering if that could be okay, actually, to export that, and actually make it that public and… into the SDK trace, packets.
So, implementers… Distribution implementers, even users, can leverage that and import a multi-spam processor, and then inject the list of processors that they want to use.
What do you think about it? It's a good idea, bad idea? Or…
**Jamie Danielson** 26:10 doing…
**David Luna Bistuer** 26:11 some alternative.
**Trent Mick** 26:13 I'd be fine with it. It's not in the spec, so I don't know if that raises people's hackles a little bit. The other thing is naming. In the… the only thing that I see in the spec talking about grouping multiple things into one thing uses the term composite, so composite propagators is a requirement. Composite samplers, but that's a… that's a bigger thing, that's… that's meaning something else, so… But I'd be fine exporting it. I don't know what other people think.
**Jamie Danielson** 26:37 I thought that we did… is where I'm…
**Marc Pichler (Dynatrace)** 26:40 Did we.
**Trent Mick** 26:41 Maybe a multi somewhere, but it's not exported in the source index there.
**David Luna Bistuer** 26:45 Do you mean, maybe, Jimmy, in the, in the, the, former packet.
ZK3 snout or ZK3 Space.
**Jamie Danielson** 26:57 SDK trace-based, so, like… I put a link in the… Chat.
My brain's a little bit slow still today, so I could be confusing.
Something.
So we're exporting it for other things, but we're not exporting it I see.
Like, we're exporting a simple span processor from, like, that export directory, a no-op span processor and all those things, but we're not… Exporting multi-span processor.
**Trent Mick** 27:34 That's right, it's only used internally in here.
**Jamie Danielson** 27:36 Oh, yes.
I am in favor.
**Marc Pichler (Dynatrace)** 27:41 I'm also fine with exporting it. I think this is the one thing that never changes, essentially. I don't think I've seen it change much over the past…
**Jamie Danielson** 27:53 Can you knock on wood, please, Mark?
**Marc Pichler (Dynatrace)** 27:58 I think this is, not actual wood, but some,
**Jamie Danielson** 28:03 Particle board, it's the same.
**Marc Pichler (Dynatrace)** 28:04 particle pod, yeah. Yeah, I think I'd be fine with, exporting it.
I wonder if we… Ideally, I'd like to avoid exporting the class, and maybe we can do, like, a create, Sequential span something, or a composite something.
**David Luna Bistuer** 28:30 Mine's better, yeah.
I agree.
**Marc Pichler (Dynatrace)** 28:33 But other than that, I think I'm fine with, with doing it.
I think we have one already, but it's a propagator or something.
**Jamie Danielson** 28:46 I was gonna say, that sounds really familiar, composite.
**Trent Mick** 28:49 There is a composite propagator, which is generally… been required for users to do, because you need to register Set a global propagator, singular, but you almost always want to.
Because he won.
Trace context and baggage.
**Jamie Danielson** 29:07 Yeah.
Yeah, so we have a propagator and a sampler.
Although sampler isn't exported, I don't think.
Oh, I'm a liar, yes.
**Trent Mick** 29:16 That sampler is.
**Jamie Danielson** 29:17 create, export, create, composite sampler. So yeah, we'd want, like, export… create composite.
Processor, or something?
Basically.
**Marc Pichler (Dynatrace)** 29:30 Yes, I'm thinking, Naming is difficult, but…
**Trent Mick** 29:41 I… okay, yeah.
Similar thing, I may want this for a resource detector as well at some point. I just made a private one, but right now the… for the new component provider stuff in SDK Node.
the… the interface is a name.
In a declarative config file maps to a single resource detector, when you're talking about that component type.
But some of the names… In… suggested in the declarative config spec. So, for example, the post… resource detector is meant to provide host.star resource attributes and OS.star resource attributes, so that means merging what our host detector and the OS detector, that's… Not an example where it needs to be used, but that's an example where you want to merge multiple resource detectors that you have into a single one, and so having a… An exported mechanism from the resources package to help you do that, rather than having to write your own thing is kind of handy.
But… Just to give… Okay.
Credence to the idea that this is a reasonable kind of facility to export.
**David Luna Bistuer** 30:52 Okay, now that we agreed, maybe can I ask also for block record processing?
**Jamie Danielson** 30:59 So…
**Marc Pichler (Dynatrace)** 31:01 Okay.
**Jamie Danielson** 31:02 Actually, a question I have then in regards to that, but yes, like, should we then propose an update to the spec if it's not in there currently?
Maybe we don't have to.
**Marc Pichler (Dynatrace)** 31:16 Yeah. I can.
**Trent Mick** 31:18 I mean, the spec, this was an API, and that's because the API requires a single prop… global propagator.
you're not going to need a composite trace provider, for example, but this is getting into deeper SKA elements, so I'm not too surprised that it didn't exist in the spec, but sure, yeah, it's something to maybe bring up to the spec.
**Jamie Danielson** 31:39 I don't think we should hold whatever we do on that,
**Trent Mick** 31:41 No. No.
**Marc Pichler (Dynatrace)** 31:44 Worst case, if the spec actually says something different, we will align it in order, though.
So…
**David Luna Bistuer** 32:01 Okay, thank you.
**Marc Pichler (Dynatrace)** 32:05 Thank you.
**Jamie Danielson** 32:06 But yes, I was… I was kidding. Log record processor, for the record.
**Trent Mick** 32:09 We do.
**Jamie Danielson** 32:09 Makes sense. Yes.
**Trent Mick** 32:11 We know you're a kid.
**Jamie Danielson** 32:14 Just in case.
**Marc Pichler (Dynatrace)** 32:19 Alright, I guess we can move on to the next topic.
**Trent Mick** 32:26 Oops.
**Marc Pichler (Dynatrace)** 32:28 It's this, AI radius… Test fix.
**Pranav Sharma** 32:33 Yeah, I just wanted to signal boost this PR. It's a very short one, and I think it affects almost all the CI for any PR that touches packagelog.json.
So, and I note… I put it in my description a few PRs that I found that were blocked on this, so, I was just wondering if folks could, have a look.
I think it's in the issue description.
the PRs that were blocked on this issue.
So…
**Marc Pichler (Dynatrace)** 33:09 So… If I read this correctly, then… Like, all the tests that are, that actually have this, environment variable gate where they skip over the tests when the services are not running, are not actually running right now in tester versions, is that correct?
**Pranav Sharma** 33:28 Right, right, right. So, that's how the CI missed it, and then IO Redis updated their dependency, and then their tests broke.
**Marc Pichler (Dynatrace)** 33:38 Depending.
**Pranav Sharma** 33:39 update, but this option to load the environment config was missing from the test all versions file, and so it never was caught.
So…
**Marc Pichler (Dynatrace)** 33:51 Yeah, one concern that I have right now is that Probably with this set of changes, the tester versions I'll just go here.
probably is not running for all packages, so there might be other tests that are failing, which we don't see on this PR yet, and once we merge to main, all of them will run, and then we will see which ones actually fail.
**Pranav Sharma** 34:20 to be.
**Marc Pichler (Dynatrace)** 34:21 Good thing.
So… I wonder if we can… cheat the current workflow somehow to have it run all the things on the PR, so that we have a comprehensive overview of what will fail when we merge it to main.
Because, otherwise, all other PRs are blocked.
Because of unrelated changes elsewhere.
**Pranav Sharma** 34:49 I think, I think based on, like, if you open, the issue description.
For this one. You'll find, a list of PRs that I found were currently blocked on this. And, based on that failure, I guess… we could see if there are any other breaking changes, if there are any tests that are broken, but I think I only found this IO Redis one.
So…
**Marc Pichler (Dynatrace)** 35:22 Yes.
So, in general, I think this is a good thing that… To serve this, Because we want to have the coverage that we're missing right now. This is… it's bad that this is not running.
And we should make that run. Maybe we will wait… With merging this… we will wait for the current release that's in progress, because otherwise our release might be blocked by failing tests that we'll introduce by this. But if we merge this, we can then just go through the tests that are failing sequentially, if we find any.
And then, deal with it this way, and then it should be fixed for good.
So, thank you for finding this.
I will try to merge this PR, hopefully tomorrow, once we have the release out, and then we can address the rest of the, Of the issues, if we find any.
**Pranav Sharma** 36:33 Sounds good.
Thank you.
**Marc Pichler (Dynatrace)** 36:35 Yeah, and also, yeah, as I said before, thank you for, finding this, this is… Good thing to have fixed.
**Pranav Sharma** 36:45 Yep, no worries.
**Trent Mick** 36:57 There… there is a… You talked about sheeting this thing. There is a… Workflow dispatch trigger for testallversions.yaml.
That allows you to pass in the NPM workspace args, which I think if you manually put that together, we could get it to run for all packages, so there might be a quick way to do that without having to change any code in the PR.
Sorry, I'm being hesitant, because I'm still… I'm halfway through the steps of denial here. How did this ever work?
Because Did this just never work? Anyway.
**Marc Pichler (Dynatrace)** 37:33 I think it never worked, yeah.
**Trent Mick** 37:36 Okay.
**Marc Pichler (Dynatrace)** 37:41 Yeah, I'll look into, which… Looks good to take it.
**Trent Mick** 37:49 work afterwards, too.
**Marc Pichler (Dynatrace)** 37:54 Should be, fairly simple to run this one, then.
Alright, any other topics?
If not, then we have some time left for, issue triage and PR triage.
Anyone who's interested in that can stick around. If you're not interested, feel free to drop.
**David Luna Bistuer** 38:33 I do have another topic, if you…
**Marc Pichler (Dynatrace)** 38:35 Yeah, you have another book.
**David Luna Bistuer** 38:41 about… this is more related to browser, but maybe it has, some touch points with the SDK log, so… That might be the possibility, I don't know, it's like, it's something that we haven't discussed in the processing, but maybe I want to bring this conversation in tomorrow on the processing as well, which is that in some situations in the process, maybe you want to cut off the lock, so, let me put you some example.
some ROM… products, what they do is, like, they do something, but not by signal, but by session.
So there is something, another logic that is different, at least not directly related to the signals itself, that actually they have some sampling or some mechanism to actually say, okay, I just want to record this, get the information from… from this time, from this point of time to this point of time, and then just… Cut things, cut the signals, and I don't have it. So… Now, for traces, we have come… we could have a mechanism like sampling, so we can say, okay, we have a sampler that did shut down low.
Rejects or drops any spend that is created.
But for logs, We don't have, similar thing, there is a… we… we… There is a logger configurator, but it's something that is static, it does not really the suit. You can configure the loggers.
With the global configuration, but it's just done… it just computers or loggers.
At some point, that value gets static, so there's no other way to configure it than say, okay, now logs shouldn't emit any Log at all, so it shouldn't have… it should… it shouldn't go to the pipeline, to the processor's pipeline.
So, I think that on the spec, it says that maybe a logger configurator could be updated, and then that configuration should apply to the loggers that have been created.
That's not the case on the JavaScript.
Jason?
Or maybe there is another case that maybe you can… bring up the December.
concept for logs, but I don't know, So, I'm just phrasing off here, what do you think would be kind of the best approach, so…
**Marc Pichler (Dynatrace)** 40:58 the spectr.
**David Luna Bistuer** 40:59 And have it configured, so update the configurator.
The escort that gets, you know… X.
Transfer to the loggers, and then we… we control that by the configurator.
Or…
**Marc Pichler (Dynatrace)** 41:15 I think the, back about the logger configurator was… If I recall correctly, it doesn't specify whether you could reconfigure things or not.
Oh.
**Trent Mick** 41:28 It allows for it.
It does allow for it. It says… I think it says implementers may allow.
These things to be updated.
**Marc Pichler (Dynatrace)** 41:37 Yeah.
**Trent Mick** 41:37 dynamically. I didn't use that language.
**Marc Pichler (Dynatrace)** 41:40 I think the initial implementation I'm not sure if it had it or not.
Or if… I think the… The initial implementation had some things that could be reconfigured and some things that couldn't be.
So we opted to, like, make everything not reconfigurable, because it would be confusing.
So maybe… Retrofitting that feature would be a way to go.
The other thing that I'm thinking about is… I'm not sure if there's any… Way to do this in a log record processor.
where you, like, kind of have a nested log record processor.
That avoids forwarding things that, have, like, certain attributes on there, or something like that.
The reason that the sampler is needed, I think, is because the spans are kind of net… they're, like, kind of linked together.
But we don't have that issue with logs, usually.
Because they're not parented to each other, so, I guess the sampler component wouldn't be needed necessarily for it.
Could be done in the log record processor.
yeah, I think the log record processor approach might be the simpler one that's easier to implement.
But it incurs the cost of having the log validated before it actually reaches the processor, so you take a performance hit from that.
As it goes through the whole SDK and then ends up in the processor.
That's something that would be better suited for the logger configurator thing, because it applies before all of these validations run.
So, depending on, like, what your use case is, you might choose either or the other.
Personally, I'm a fan of the processor approach, usually, because, I think everything that can be done with a logger configurator can also be done with a processor.
it's just a bit more involved to, like, get the structure the same.
**David Luna Bistuer** 44:34 Okay.
Yeah, thank you.
I'll take the option, then.
**Trent Mick** 44:47 I was wondering if it's programmatic if you can't already do this with the logger configurator.
Hit the logger config. Does that generate… that gets logger config?
Config is a static object, is it?
**David Luna Bistuer** 45:03 Yeah.
**Trent Mick** 45:04 Instruction time. Anyway, I'm looking. Yeah, no, otherwise… otherwise, you'd need to do some changes to SDK logs so that… A change to the logger configurator read.
Updates the logger config for each of the… Yeah. Existing loggers, yeah.
**David Luna Bistuer** 45:22 And then the enabled is it that is looking on the configuration, which is, stored in the shared state.
**Trent Mick** 45:27 Yeah, if you care about the dot enabled, yeah. Because, I mean, I think the only… potential benefit of doing it via log or configurator over doing it via log processor is that you can get that dot enabled. If… if the application is using that dot enabled to do that pre-check before doing some expensive work before doing a dot emit.
But I think that's… Pretty rare that that's the case, unless… unless… do you have a use case where that's being used?
Yeah.
But then either paths could probably work.
I'm not opposed to us getting the configurator pass to be Don't own it.
Or updatable. But it's… it'll be some work to do.
**Marc Pichler (Dynatrace)** 46:13 One of the benefits of having them static was also that the check is really cheap. You don't have to go in and check again if, like… The config has changed, but… if we… Build it in a smart way where, we… Keep the config somewhere, and it… underlying mechanism kind of knows whether it changed or not, then you can just re-evaluate when it actually changed.
**Trent Mick** 46:52 It's currently the… the… Yeah, so the way I would see this being implemented is logger provider.
So whoever's creating this SDK logger provider has to have some way to say, here's a new logger configurator.
So update logger configurator, whatever the method might be.
And then that thing… the logger provider already has a shared state thing of all the loggers, and then it would regenerate logger config when that's called for each of the existing loggers, and set those on the loggers, and then the next time an emit or a .enable is called, then the logger would do the thing. So I don't… I don't… I think that the… way I would see implementing this.
Doesn't have this problem of… There being an expense.
an added expense on the existing logger, so it'll be done… it'll be some work done at the time when updating the logger configurator, so I think the performance side is fine.
But yeah.
I don't know how we'd feel about adding a method to the logger provider.
**Marc Pichler (Dynatrace)** 48:01 I've gone on the record not being a fan of adding methods to the providers, because people do interesting things with them, trying to cast whatever they get from the API and trying to access them in their application code.
and, other fun things that kind of makes the API SDK split pointless, in a sense.
So, I'd like to avoid that if possible.
**Trent Mick** 48:33 How would you propose satisfying the… Spec… allowance for… Updating Logger Configurator.
Same thing for… The configurators for metrics and traces.
Traces, at least, I'm not sure about metrics.
**Marc Pichler (Dynatrace)** 48:54 Yeah, I don't have a good answer for it right now.
**Trent Mick** 49:00 Damn.
**Marc Pichler (Dynatrace)** 49:05 maybe… the config, like, when the config is read, it would have to uncheck.
Some sort of thing that, the SDK listens to that, Logger configurator would… like, notify… That the config has updated.
Yeah.
But that's, like, bending over backwards for me to get what I want.
**Trent Mick** 49:48 To avoid adding a method on that thing that the users can't get a handle on?
Yeah.
I mean, another thing could be if, and this gets into the API, but this is also getting maybe crazy, is that the thing that the API returns to the user is not the same SDK object, it's a stub thing that… only provides those API methods, and forwards those ones. So, the API… the logger provider that I get from API.logs.getloggerProvider is not the same thing as I get That was created in the SDK steps to start the SDK.
**Marc Pichler (Dynatrace)** 50:25 out.
That's already the case, actually, with the proxy logger provider.
**Trent Mick** 50:31 Okay.
**Marc Pichler (Dynatrace)** 50:32 But… People are still getting the delegate from the proxy target provider and trying to do stuff with that.
So… I mean…
**Trent Mick** 50:43 Come on, we don't need to… yeah, I understand, but it is JavaScript, so what are you gonna do? People are gonna get in Get a handle on those things.
**Marc Pichler (Dynatrace)** 50:51 I guess it's not a… not… So, it's not a problem as long as it doesn't happen more too often.
It's just that in the past, I've seen it happen a lot.
**Jamie Danielson** 51:08 It's like the evergreen issue of, like, I want to help avoid you with foot guns, but also… there's… people gonna do what they wanna do.
**Marc Pichler (Dynatrace)** 51:25 I guess it's fine to add that there.
**Jamie Danielson** 51:29 I mean, maybe put some.
**Marc Pichler (Dynatrace)** 51:30 You'd be…
**Jamie Danielson** 51:30 Like, warnings around it.
**Marc Pichler (Dynatrace)** 51:31 Yeah, maybe paired.
Maybe paired with documentation that says, like, how to properly use it.
**Jamie Danielson** 51:44 Well, we put…
**Marc Pichler (Dynatrace)** 51:44 It goes, like, an hour.
**Jamie Danielson** 51:45 example in the JS stocks or whatever, above it.
**Marc Pichler (Dynatrace)** 51:48 Yeah.
That's a main problem with… Like, previous things that we had there was, Like, we just had added it and then, like, not told anybody how to, like, deal with that functionality.
And why also not to do the other things that they were doing.
So maybe, if we add an example, that's already good enough.
That's probably also what we should strive for when we add new things, because in the past we've not been Not been too diligent to add docs to things.
Nowadays, it's a bit easier if you can actually just generate Generate the thing.
So yeah, that's a long way of saying I'm probably fine with adding the… Method there, and seeing where it goes.
**Jamie Danielson** 52:46 Like, if we use the example of, we, at Honeycomb, we had, like.
donated, or whatever, the baggage ban processor that included a lot of our own language that has, like, the warning symbol in the code comment itself.
Like, having something.
Like that, just try to draw attention to it.
**Marc Pichler (Dynatrace)** 53:12 I guess this is something that we could possibly… like, that's documentation that we could add to the logger provider, the meter provider, or whatever, from the SDK.
Because… you might be holding on to that instance for some reason, and using that, error. And it doesn't really apply to just this one method that we add, but it applies to everything, really.
Like, people should interact with the meter provider once they have set it up, only to shut it down.
Or to force flush.
They shouldn't.
Like… use any of the other functionality while… Like, outside of whatever their setup script is.
So whatever logger configurator there is also has to be kind of contained in that setup, script.
**Trent Mick** 54:17 Yep.
**Marc Pichler (Dynatrace)** 54:36 Right, it looks like we have successfully avoided doing the triage session.
**David Luna Bistuer** 54:42 Best presentation.
**Trent Mick** 54:55 Have to get the release going, then, offline?
**Marc Pichler (Dynatrace)** 54:59 I guess we can end the meeting here, then.
Thank you, everybody, for joining. Thanks for the discussion, have a nice week, and see you next week.
**Trent Mick** 55:10 Thanks. See you.
**Jackson Weber** 55:11 Have a good one, y'all. Bye.
