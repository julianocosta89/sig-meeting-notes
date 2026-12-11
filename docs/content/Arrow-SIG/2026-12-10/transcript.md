SIG: Arrow SIG
Date: 2026-12-10
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Pierre Mariani 00:01:21 Good morning.
Bartlomiej Plotka (Google) 00:01:22 Whoa…
Joshua MacDonald (Microsoft) 00:01:23 Folks, hi.
Good to see some new faces here. I'm gonna ask us to do introductions in a minute.
So, get ready.
So this could be, a pretty quiet week, and I'm not expecting everybody that we usually do because of the holidays.
And so while a few more people trickle in, this is the usual thing, you can write your name in the notes if you have it.
And… I'm… interested in doing a round of hellos. I see, Bartek. I know that you joined another meeting once, but I wasn't there, so it's good to see you here. I know we've interacted a bunch over the years, but it's really, really happy that you've joined our effort. So that's exciting, and I know that you had some topics.
That we were going to discuss a couple weeks ago that I missed.
So, And then on the agenda, I also see, hello, Jan. I, I believe I know who you are. I saw your talk at KubeCon, or at the Observability Day. Welcome.
As well, I think I know, what you've been doing in the collector, so it's good to see you here.
And, couple of familiar faces, that maybe I won't make everybody say hello since we've been doing this for a while. Pierre and Brian are joining me from Microsoft, and, hello, Matt. So we have a lot of variety today, and it's a small group.
I wanted to add one item to the agenda while we, while we… While we are here.
And, you know, usually the agenda has this big triage section that, that, without a large group, I'm not sure we should try to jump in and do triage. But, That is… Sort of an option.
Given that it's the end of… almost the end of the year, and we have 6 of us, I don't want to do triage. Doesn't make sense.
It's a nice small group, though, and, so… taking the agenda, I think, right off the top. Pierre, I see you here, and Pierre and I have talked about this a little bit before the meeting. The topic is in front of you, you see the agenda. We want to talk a little bit about… how we manage this codebase in the age of AI, and how we keep our mental models, which I've been struggling with. This code has been moving really fast, and really getting large, and the ways we work have changed. So, this is an open topic, and Pierre, I'd like you to lead us into it.
Pierre Mariani 00:04:34 Thank you, Josh. Yeah. So this stems from, personal observation, and, it's been confirmed in, pointed discussions with Josh and other people at Microsoft.
I am, you know, facing a challenge with the amount of code that's changing, and… And not only the amount of code, but also sometimes, a variety of designs, right? If I could learn the design once, and then apply it over and over and over, that'd be fine, but sometimes there is a lot of new things to learn.
And so I think the… you know, my primary interest is to… Discuss with the community that yes or no, this is a problem, and let's focus on the problem.
And the pain point to solve. And if it is, I added a few… Suggestions which amount to… Hey, let's document the design, very clearly so that it's easily consumable by people, and, you know, we don't ask them.
Another… to, you know, to read a lot of documentation, which might be overwhelming.
And then, let's also encourage people to… Think through their contribution and break them down into digestible, chunks, to… to help with the… With the assimilation on our side.
So, yeah, so that's basically it, you know, I'd love to hear from other people whether they face the same issue, if they have experience dealing with it.
And go from there.
Joshua MacDonald (Microsoft) 00:06:21 Yeah, I mean, I'll just respond that I've felt a lot of this, you know… the staggering quantity of code leaves me constantly feeling like I don't quite understand everything in the code, and… I had this sense that if I were to slow down and work the way I used to work years ago, that it would be a very different outcome, because I have a different way of programming than the AI agents do. And… The… the piece that I'm picking up with our conversation, Pierre is, like, I… my mental model doesn't… I can't maintain my mental model with these large PRs flying back and forth.
And… maybe it's just a problem of pace. I think one of the nuggets of wisdom I'm seeing in your comment here is that, large PRs, we should… perhaps step back, slow down a little bit, and think about posting your design and getting it approved. And I know that that means more review before you write a bunch of… before you send a giant PR, and it feels like we're… everyone's trying to move faster, and so, well, hey, the agent could write the code, so I'm just gonna send it. And then I see it as a reviewer, and I'm… You know, if the size is… I, you know, like, my standards have changed, but, like, above a thousand lines, like, it's gonna take a while to actually read it. And if I go through it and start seeing things that feel like Wow, I've… I've seen some code like this before.
Maybe, in a slower-paced world, where people were coding by hand, we would slow down and refactor, or we would, put some common libraries together so that we could share some code. But in the pace that… where it's so easy for the agents to write this code, and we're all losing mental models where we don't have touch with the code as much as we do, like, it's very easy to slip in another thousand lines of code that's like doing something we've already done.
And so we started to see multiple JSON encoders.
As an example that Pierre and I were looking at. And it's not a very big deal, honestly. Like, what's another JSON encoder, besides a bunch of code that we all have to remember and keep track of, and test, and so on?
So, in some level, we've already kind of documented this approach. We have an RFCs folder, is one example that I'm thinking of, and so for some of the more complicated designs that I've worked on, I've been putting out an RFC first. However, that process is also facing its own problems. Like, I can't get reviewers on my RFCs, and honestly, when I go read them, I'm thinking.
About how much time it takes to write documents, and how… I'm not even sure… I'm not even sure anymore that my time handwriting documents is all that… all that useful.
And so there's a mixture of me and the documents, too.
having trouble. So… I mean, I think what… I think what this is called… I think this is also calling for a more comprehensive set of overall architectural documentation.
And the problem is, I see lots of text, and I can't read it all. I want short, concise overview documentation with images and diagrams and stuff to help me understand. And that's what I think has fallen behind. That's all I… that's what I'm… that's what I'm seeing here.
That's my monologue. What do you think?
Pierre Mariani 00:09:44 I can only agree with everything you're saying. I think also there's the point of view of the author of the PR, right? Which… I can't talk for everybody, but in my mind, when I… when I send the PR, I think it's ready to go.
And then sometimes the feedback can be about the specific implementation of the code, or it can be a very deep feedback that questions You know, the issue itself, or the fundamental design, right?
And, it's difficult to… Let me go back to the drawing board, you know, mentally, once we think that the PR is ready to merge.
I'd love to hear from other folks on the call as well, to see if they're… see the same issue facing a little bit differently.
I think, bartTake has put some comments in the chat.
Joshua MacDonald (Microsoft) 00:10:47 Where's my chat window?
Bartlomiej Plotka (Google) 00:10:50 Anyway, I… I agree, and we have the same kind of problem in permit to use, and honestly, majority of Community and maintainers, they have the same… thinking about, yeah, we want to have higher velocity with AI, but we still want to understand the code, right? So that's why we are… kind of getting in the direction of, like, okay, let's make it sane. Yeah, we can do a little bit better in terms of review with AI, so let's, you know, thousandth line of code was a lot in the past, but now let's have that as a limit, right? As a production thousand lines code.
and then maybe tests and generated, you know, stuff can have more lines, and let's pick that as to some kind of maximum arbitrary number of lines per PR, and then ask AI and everybody to split things further. There will be exceptions, of course, but, you know, just try to make things understandable.
But I want to raise, there are a few cowboys, but also, I'm talking about positive sense, because that might be a future, where they absolutely don't want to look at the code anymore. So those things, those people will come up, and maybe that's a future, but just now, as a community, we are at this point of a balanced… balanced point here.
Joshua MacDonald (Microsoft) 00:12:06 Yeah, Boa has his…
Bhala Ranganathan (Microsoft) 00:12:08 Yeah, hey Joshua. Hey, Adasia. So, my, takeaway of this is that there is this new thing called AISDNC, right? What it means is that, along the lines of people sending long PR. Right now, what they do is, initially, they only send a plan, actually, which is also AI generated, by the way, but it's not actually code. Instead, it's more of, like, a plan to say how they are approaching the problem, what phases they will actually send the PR, whether it's going to be multi-part.
single part, and what the reviewers can expect, and so on. So maybe if we follow the AI STLC, the… which means the AI Software Development Lifecycle, looks like the plan phase, and then there is another thing called verify.md. So these do markdown files.
maybe they should send it first, and then it's just English text, and, like, with diagrams and so on, and then it's just much easier to approve the plan in general. So, meaning, like, instead of directly going from an issue to a PR, it can be, like, issue to a plan, and then, like, a PR, a set of PRs. So yeah, that's… that's something I was learning as well, and thought I would share. Yeah, that's it, yeah. Thank you, guys.
Joshua MacDonald (Microsoft) 00:13:30 Very good. I think we're glad to hear all that sort of information, like, from outsiders who have found better approaches. Bhala, could you put in the notes some of those acronyms you spelled out? I would love to see those Markdown documents, and I do feel like, at some level, the answer might be more agent assistance with this problem for us.
Bhala Ranganathan (Microsoft) 00:13:47 Yeah, definitely.
Joshua MacDonald (Microsoft) 00:13:48 Brian.
Brian Sapozhnikov 00:13:52 Hello. I was just thinking… I think, yes, AI makes it easier to do certain things, like write a lot of code, and it might change our process. It doesn't necessarily need to change our, like, bar and our goals.
Like, we can still say that a PR is too long, whether… regardless of how easy or hard it is to make a long PR.
And we can still say that we want a design or some clarity on what the change is before we start looking at the code level. In general, my goal is if I'm opening up a PR, by that point… by the time I've started that… by the time I've created that branch, I should already have a pretty clear idea of what the code is going to look like, even if I'm never… whether or not I actually look at the code at any point.
And I think that… I think it's on us to, like.
Set the requirements, set the bar, and stick to it.
And then let… people figure out how to use AI to make… to meet that bar more quickly, or less quickly, or easily, or more difficult.
Does it… did that make sense? Like, separating the bar from the process?
Pierre Mariani 00:15:04 I think it's a very wise way to look at it.
Joshua MacDonald (Microsoft) 00:15:06 Yeah.
Nikhil.
Nikhil Manchanda (Microsoft Corporation) 00:15:10 Yeah, I agree with what a lot of folks have said, just in terms of, like, it would be good to have a crisp design before we, sort of, dive into the code, and especially, like, the idea of making sure we're clear about, sort of, like, what bar we're setting for the code. One thing I did want to say is, like, specifically with respect to some of the comments around, like, maybe in the future we're moving towards more of this cowboy coding kind of stuff.
with big PRs or so on. I think let's ensure that we know that, like, we have the agency here, right? We want to figure out what our community should become and what we want to put in place here, just in terms of rules and the bar, just talking about what Brian was saying, so that we can Give folks guidance as to, as reviewers, what do we think will… help with review, because I think so much about the project is not about just putting code up and code that works, but also building the community and making sure that like, as reviewers, we can review it and keep the bar. So, I think it's important to note that, like, we have the agency here to define this, and it would be good to make sure that we have those kind of definitions in place before just ensuring that, like, we're trying to tackle, like, really big PRs that are, put in more than 100K lines, or whatever, wherever the line is that we want to draw in the sand, so…
Joshua MacDonald (Microsoft) 00:16:45 So I'm hearing a lot of support for, kind of, publishing plans and architectural documents, on the step towards large PRs in the intermediate position.
Brian and Nikhil both have their hands up still, but I think we've covered, feedback on this topic. I don't know, like, I… I think we… so the takeaways I'm hearing are we control the bar, we still care to understand code, that's actually not changed. We've always said that, and we're trying to move faster and figure out how it works.
So I'm gonna follow up and look at a little bit more at this AI SDLC myself.
Pierre, do you think we've… we've covered this topic? Do we have any action items or takeaways?
Pierre Mariani 00:17:30 I can… okay, I'm sure we will need more discussions. However, I can organize what we've talked about right now.
In a short doc, we'll probably want to… You know, There's other members of the community who couldn't be here today, I'm sure they will have a lot of opinions on this as well, so I can capture what we've said and socialize it, and we can define next steps for the next discussion. Thank you.
Joshua MacDonald (Microsoft) 00:18:00 Cool.
Thank you. I will count on you to hold that up and pursue it. Thank you.
Pierre Mariani 00:18:07 Thank you.
Joshua MacDonald (Microsoft) 00:18:07 As far as our notes, I'm excited for this next one, Bartek, that you put on the agenda. And actually, I was gonna write an agenda item below, but it basically falls into this same category. So, I want to inter… Let you speak on the topic, since I want to hear what you have to say, and then I'll give you my thoughts.
Bartlomiej Plotka (Google) 00:18:27 Yeah, I think you… we… it's kind of like… I don't know, it's the first thing that came to my mind where… where I saw that Autel Arrow, You know, is going to be popular because, you know, it's fast and efficient and whatever, modern.
But, you know, now everybody trying to migrate to it, there is a huge list of features that it's missing compared to, like, all those various usage of, you know, GoCollector, for example, right? And immediately.
We try to adopt it at Google, and, like, we immediately need not so many, at least for my case, I need only a few things, already proposing PRs, and thank you for reviewing this, this is super fast. But I'm worried, even those things that I have, maybe side functionalities, they are not core, like, and… You know, if more people like… like me are coming with, like.
thousands of nodes and components, like, it's not manageable, and we end up with the problem as Contrip has right now, where you have stale components no one wants anymore, and no one knows how to remove them. You have problems with versioning, you have a problem that to pull.
to run CI, you're scared. To pull GitHub, GitHub, you're scared. It's ridiculous. So, and I think at some point, Autel… design this builder framework for Go, that allows you to configure something in build time. Yeah, and I'm sure you have thought about this, so what's your plan? What's your design? Yeah, any previous discussions?
Joshua MacDonald (Microsoft) 00:20:06 Yeah, okay, very good. You just laid it all out there.
So, yeah, we're in the middle of, a fire over in the Collector Contrib. I've been working on that this week. We reached the point where, first of all, the OSS scanner sent us 250 advisories.
In 3 days.
And that's… and at the same time, we already had, like, 15 open from the week before, and, reached a point where there's no… everyone's dissatisfied with the private fork mechanism, and the GitHub security policy… whole GitHub apparatus is not working.
In particular, the collector-contrib repo is so big that we couldn't apply private forks. It's timing out in GitHub.
So, we've reached, the kind of collapse, from repository size.
And, we're already having a problem with this one, like, monorepo of the Hotel Arrow repository. So, this is a very, timely topic. I'll say that following the talk and the kind of conversation that happened with me and Laurent at KubeCon.
We are feeling very ready to push forward towards, like, what I'll call formal acceptance of the hotel Arrow project within OpenTelemetry.
it was always a side project and a kind of proposal. It started as an OTEP four years ago. The idea is that we always intended for OTAP to be, like, a sibling or a peer to OTLP, like, just a more efficient way to represent your data. And, and so the… there's now, I believe, growing acceptance or a will to do this, within… across OpenTelemetry, and it's very helpful to have more more companies coming into this group right here, so thank you, especially Bartak, it's made a big difference for us to have Google on board.
And, So, we've talked about this as, like, a Phase 3 in the past, and there is an issue. We can go look at it, but it's so out of date at this point, because it was just, like, a brainstorming, like, location for us to brainstorm about what do we do when we're in the next phase. And so… but it started to kind of crystallize, and… and you touched a lot of the points already. So.
The… the… the politics here were that we were… we're trying not to call ourselves a collector for a long time, to… out of respect, and to avoid interference, and, like, a lot of… a lot of stuff.
And, it's too long now. Like, people are now wanting us to call ourselves a collector, actually. Pretty widespread. But we have to work with the collector, and we have to make sure that… the biggest fear that people quote to me here is, the fluent bit versus fluent D problem of, like, hey, you've got two collectors, and I can't figure it out. Like, why do you do that? Like, and that's real.
So… In some conversations at KubeCon in person, we were talking about… the phrase I used the most was the side-by-side kind of paradigm, and you named the OCB is the Go Collector's tool for building collectors.
I actually wrote a proposal a year and a half ago saying we would do this, and now it's time to make it again, basically to say that the OCB tool has a, like.
it would extend it to a Rust component very easily. It has a GoMod section in its VIG. You could just add a Rust section or a cargo section, if you will, to name Rust modules and Rust versions and so on. And then.
there's a lot of questions that have to be answered here, but at this point, I don't really think they're big questions. How… what are all the ways that you could imagine running these things, either side by side, in a kind of cooperative way? Like, why would you do that? And I think many people are like, no, we don't want that. That's just ridiculous. We want to get rid of Go.
I don't mean any offense to Go. I actually think Go is such an appealing language because it's super simple, and that's why we got 250 components. It's very easy to write them, and I don't want to rewrite them all in Rust.
And so there are pieces of the collector that we have to respect because they're important. Configuration model is what I'm thinking of. Like, I don't want to rewrite their configuration parser, their configuration interpolator, their, like, the assembler of configuration is all very complex, and I don't want to rewrite. So, talking about how these projects get along together.
Now is the time. I was gonna start writing a roadmap. Actually, I should have started yesterday, or last week.
But we had a talk in the Hotel GCTC meeting about this topic yesterday, so it's hot on my mind. And, you know, I'll give… I'll stop talking in a minute. The idea is, to extend the OCB tool so that it can build Rust and Go.
to… explore ways that we can run one or the other together with… and that can be a few different ways. Two processes side by side, using OTLP or OTAP to communicate is one option, where you have some of the components running in Go, and then most of the other components running in Rust. And we have WebAssembly.
support. And so there's lots of different variations that one could imagine.
But anyway, the point is, it's time to bring these things together. Now, the other part was about contribib. I think it's time to create a contribib. That actually connects with the earlier conversation that Pierre and I were having offline. It's like, I wish that I didn't have to see some of these PRs with their thousand lines, mainly because I… I'm not concerned. Like, if you have a component that only you care about.
I don't mind if you make a mess in it, but if it's something that we all share, I do mind if you make a mess in it. So, having contrib makes it easier to make messes, and that's part of what we want, I think.
But… I… what I don't want… okay, I said I'd stop in a minute, is to have, like, be forever pre-version 1.0, like, being 0.x for 5 years sucks. Nobody wants to see that ever again.
And in Rust, there's a tendency to do major version revs frequently. Also in Arrow. So, like, Arrow's on version 50-something.
in Go… in Rust, and in Go, it's on version 18 or whatever, like, it's like, we should just rev major versions more often. That's all I wanted to say.
As we move forward, Aaron has his hand up.
Aaron Marten 00:26:33 I just wanted to make sure that WASM was mentioned, but you touched on it. Yeah, I think that's… I think we'll need to, consider that as part of the solution here, especially when we're talking about the contrib aspect, and then, you know, keeping… keeping core separate from Other functionality that not everybody needs.
Joshua MacDonald (Microsoft) 00:26:51 Yeah.
And we keep looking at this, and, like, there's just no good way to put Rust and Go together in the same process.
Sorry, can't be done. So, So… and I think WebAssembly is a really good option for us, especially for certain components, and I don't think, unfortunately, we can cover them all. Like, I've said this a million times, Prometheus out of total respect, it's like a very large codebase. I can't see it being rewritten, although I think that might be on the table at this point. It's like a large… and I make this joke, and I'm gonna… I'm gonna kind of make it here for the audience now, but, like, if you look at each of these codebases, and you kind of, as a community owning that codebase, where is all your complexity going?
Like… Prometheus is all about service discovery to me, and I don't see why you'd rewrite that. Let's just leave it and go. That's my position. Collector is just like a tangle of configuration madness, and I don't want to rewrite that either. Let's leave that and go.
For the record, OTel Arrow is tangled up in live configuration. That is the hardest part of the code for me, and I keep tripping over it. So, like, our… our burden is live reconfiguration at this point. And I don't think people want to rewrite those things.
So for the WebAssembly, it's just, like, I think we should be able to run a few of the components if we can.
using WebAssembly, and if not, then we have to do side-by-side. So, if you were going to keep running Prometheus.
in Go, and mix it up with Rust code, I would propose that they run side by side. Prometheus receiver does its work, and it's got all those discoveries going on, and legacy code, and then, you know, that's just gonna have to cross into a Rust process at some point. Whereas if you have the OTTL processor, it's pure go. Like, there's no network dependency, there's no system calls, really. Like, so let's just compile that to WebAssembly and make it work.
And that way, we can move away from the fluent bit, fluent D problem.
I don't want to stake a position on whether, you know, like… and I think others… others do, to say that, like, we should try and aim for, in the future, there's only one Bing.
maybe we're gonna keep the Go components, but stop running Go… I don't want to be that person to say that, but there's probably an outcome in the future where many of the Go components have been replaced in Rust. Some of them have not.
And I think at that future date, I might ask, do we need two pipelines, two service constructions?
like, does the main function in Go still be… do we still need to have a main function in Go and in Rust? But I think there's going to be pressures to keep it all and have two. In my model, it's the simple, simple, easy Go codebase, and the Performant, not so easy, Rust codebase, working together.
Another nice thing is that Go compiles to WebAssembly natively, so all that configuration logic, which to me is the core of the collector, we should be able to borrow that in WebAssembly as well.
And, speaking… since we have Jan here, Jan has been working on, if I have this right, the schematization of all the Go Collector components. So they all publish JSON schema at this point, and that's, like, a huge benefit for any of us thinking about how to mix and match Rust and Go components. So, we're all very thankful for that.
I don't know. That was… that was my monologue on that topic. Did anybody else want to talk about… Right.
this topic, Contrib, how we scale the repository, how we build collectors.
You know, the model of the Go Collector Contrib and the OCB was eventually that the vendors would start hosting their own components, and so you could imagine Bartek… I like to joke about the start time processor, only because of my history with it, and knowing the players. I like to think that that is a Google component, purely, but it's fine. It's fine. You can call it what you want.
Bartlomiej Plotka (Google) 00:30:47 I'm trying my best to kill it. I'm trying my best so we don't need that.
Joshua MacDonald (Microsoft) 00:30:52 Thank you. I actually… this is a little off-topic, but my last company was with a bunch of ex-Googlers who knew the Google metric system really well, and I… and I convinced them to start accepting start times that were not zero. It took a long time, though.
Bartlomiej Plotka (Google) 00:31:05 Yeah, yeah, and I'm still fighting, you know.
Anyway, this is a separate discussion, but, like, you know, it increases accuracy of your metrics, like, a little bit, but, like.
it just adds so much data that most of the people don't need. So, yeah, let's keep it… somewhere, as some experimental forever thing that we can kill at some point, maybe, but right now, I personally need that, so…
Joshua MacDonald (Microsoft) 00:31:29 Yeah, and I don't think we should try and…
Bartlomiej Plotka (Google) 00:31:31 That could be then maybe packed into receiver then, right? Maybe that's a solution? Yeah, I don't know.
Joshua MacDonald (Microsoft) 00:31:38 I like the idea that we explore, I guess, extensions for functionality so we can mix and match. That sounds really nice to me. And we do keep talking about like, receivers that want to apply transforms. Like, do you really need to receive it and then transform it again, or can you somehow combine the receiver and the transform? And that's maybe an example. Bhala.
Bhala Ranganathan (Microsoft) 00:32:04 Yeah, I had one question, Joshua and Bart. So, with all these, different dependencies in different languages, right, have you guys noticed any perf impact because of the interop?
And has that been, like, a motivation for moving certain things to Rust?
Joshua MacDonald (Microsoft) 00:32:28 There's more than one motivation there, I would say. That is… Some will say yes.
Excellent.
I think it's… Fair to say that for any component that has a tremendously large volume of data moving through it.
if there's a small performance advantage in Rust, it'll eventually be rewritten in Rust. But if it's not a high-volume component, the cost of rewriting in Rust maybe outweighs the advantages.
Bhala Ranganathan (Microsoft) 00:33:04 Got it.
Joshua MacDonald (Microsoft) 00:33:06 I was gonna say one more thing, and I lost it. The… there are some who think that, like, Rust is the only, you know, like, it's gonna end up being all Rust, and I don't really think I agree with that.
Bart.
Protect.
Bartlomiej Plotka (Google) 00:33:25 Yeah, so, I didn't get the question, like, is it, Are you writing to Rust because of performance? Is that the only reason, or something like that, right?
I've… yeah, so I didn't have a… single example of things we moved to Rust and Arrow that wasn't better, that wasn't faster and more efficient, and, like, ridiculously faster. Like, this telemetry policy, that David kind of experimented.
2,000 times, like, faster. It's crazy, so… and it's not only Rust, it just… it's the fact that you are actually rewriting from scratch, so now you have a chance to think about foundational decisions again. You don't have a tech depth. So there are other kind of benefits of rewriting, generally.
And now it's easier with AI. So, I just… I have a very… I don't know, maybe prediction that everything will be in Rust eventually, maybe in assembly Collector in a few years, but, like, no, this is, this will be… this will be kind of super popular, and I think, eventually everything.
But in the next, let's say, 3 years, we'll have still, like, a much more functional GoCollector that we'll probably maintain, and, and, you know, maybe not everything will be ported, but, you know, eventually.
Yeah.
Joshua MacDonald (Microsoft) 00:34:44 And another thing I want to… this is sort of not the topic for this room, but the Go Collector, we can clearly see now, is suffering from its sort of architectural design decisions, like having these protocol message objects is really killing performance. It's like why Laurent and I have been able to stand up on a stage and talk about how great Ovetail Arrow is. Basically, it's like the choices that were made are really hurting it.
The… The cost of that protocol message object is… negotiable in the sense that you could imagine a future Go collector that gets better at a lot of this stuff by using Arrow. And that, like, if you had a chance to redesign Go.
I'm sure there are Go performance nerds out there who would love to do their best, and Go could get a lot better by following the dual… the dual data path that we've built here in OTel Arrow Dataflow Engine, with bytes object… with bytes payloads and Arrow payloads instead of message object payloads.
Unconditionally, like.
and I still, I've said it already, like, the Go code is so simple to write that there will be components that just make sense to keep and go, because they're so easy, and those will pay the cost of those message object translations. That's why they're easy.
So that the problem with this proposal I'm making, essentially, is that, yes, we could imagine improving Go to pass through bytes and not decode them.
And we could imagine Go to begin using Arrow, but there's a limited appeal of both of those things, and it has partly, as we've discussed, to do with the Arrow ecosystem and Rust being so strong.
And Go being almost non-existent.
Last one? Anyways, on that one?
Bartlomiej Plotka (Google) 00:36:39 I like the direction, let's build the builder as fast as possible, honestly, because I have so many people already trying to…
Joshua MacDonald (Microsoft) 00:36:48 Okay.
Bartlomiej Plotka (Google) 00:36:48 Tailored, tailored Arrow, so I don't want them to spam us on the core if they can do it on their own, right?
Joshua MacDonald (Microsoft) 00:36:56 Alright, I… this is, in the next… four to five months. I feel like that's absolutely what has to happen. So, but thank you for the encouragement and the, for helping me prioritize.
Alright, well, I'm looking at the agenda now, and I… this is another good one. so I will just take the lead here, Bartek. You asked some questions about soft tenancy and QoS. Let me click the link to see where we are, because this has been my main arch… marching order for the last Some number of, months, and this is… so I want to call attention now to some work that… this is maybe the problem I'm having, is I have these PRs open that I'm not getting any reviewers on, so I'm going to start asking for a code review.
Bartlomiej Plotka (Google) 00:37:47 You can… you can ping me or something, I can help.
Joshua MacDonald (Microsoft) 00:37:50 Yeah, so… so this was, like, getting… getting, multi-tenancy story for us to work was my primary objective, and I… it's not been moving very fast.
But I do have this open PR, and I'm… I'm kind of fishing around for approvals.
If you're in this room, I'm asking you to review my PR. I will put it in the, It's the oldest non-draft PR in our repository, and it is the second RFC draft… RFC on this topic.
the first RFC, is linked here, and so… This was me kind of laying out Plan Zero for multi-tenancy. I want you to take a look at that. And then RFC 6, is a refinement of that RFC, laying out a little bit more detail, and really emphasizing how… So, the first draft, the RFC 4, was about, like.
context entries, and what does a context contain, and how do you declare it, and so on. RFC6 is about when you have, either a durable buffer processor.
or a topic that can cross CPUs.
Then context is moving from a place that might see a reconfiguration. So, like, the challenge with this stuff, largely, was that we might reconfigure the pipelines at runtime, and so when you… when data leaves a pipeline, it might cross into a new domain.
So this is an RFC about Having a way to talk about and configure persistent context that is not the data itself into a durable buffer, and then back out again, or into a topic, and then back out again, in the face of reconfiguration. So, it talks about flattening the keyspace into a… into a… whereas the first RFC talks about composites, which is a mechanism that I borrowed from Envoy. So.
This is a big design, take your time. I looked at Envoy for a lot of inspiration, and I did a lot of prototyping in the Go Collector, honestly, for this stuff first, to learn, like, how do you do multi-tenant rate limits, or multi-tenant memory limits.
But this is our proposal, and I and some of our team have been working on it, and that's what we have. It is… partly implemented. So, one of the reasons I want this RFC merged is that it is… blocking some implementation.
Max, MacDatt has been doing it, he's not in the call right now, but, He's leading the effort now.
So, absolutely, I hope that answers your question. There's an RFC7 that I merged about CPU limits and using cgroups and so on, so we… this is a really… this is, like.
if you go… if I go back in time to, like, what my manager was telling me, and that is Riley, if you all know him, it basically, like, this… this new thing, we don't care if it's Rust or Go, we need multi-tenancy to really work, and that's a big deal for us, so… Yeah, a requirement, I would say. Please, Bartek.
Bartlomiej Plotka (Google) 00:41:10 Yeah, I'm curious from the high-level point, why our tenancy is so important, right? Because for Go.
it is kind of important, because you don't want to run two garbage collections. There's, like, a kind of, like… for the process, there's lots of overhead. If you run multiple of those, you kind of pay the price. In Rust, it's less of the price, right? So, it's less important, and process already gives you amazing isolation, so… do we care? That's the first question, because in some way, we already at Google have, like, again, like, 10, 12 different collectors on a single cluster, doing the same for different users, because, you know, quality control. So ideally, we reduce, but That's another… so that one dimension is to reduce different users, and so hard tenancy is important.
you know, but maybe… maybe we should keep it split. Like, what's your… what's your… what's your theory? What we… what do you think the architecture should look like in a… in a very high scale?
Joshua MacDonald (Microsoft) 00:42:11 Well,
Bartlomiej Plotka (Google) 00:42:12 essentially should be one collector for logs, metrics, and traces, should be… and for system and user metrics, or… you know what I mean? Or three of those per signal only.
Joshua MacDonald (Microsoft) 00:42:25 Yeah, I think, Well, when I think of multi-tenantity, I've come to think of it as a sort of a feature set, not like a… exactly a particular, you know, feature, but like a… set of features that you can use in different ways. And we've illustrated maybe the first kind of motivating example of Often we're not trying to protect, like.
say, customers within a… like, from each other within some sort of space. We're thinking about, like, on a VM, I've got these different producers of logs. Maybe they're SystemD units, or they're, you know, different internal services that have… that are unrelated to each other, and so… we… and the isolation mechanisms are very firm, at least at the Rust level, where we control how, you know, you can control which CPU you run on. You can separate threads, and you can see groups down to give them limits and so on. So we're looking at… Architectural, like, architectural features that would let you, say, configure There's a shared port, but once you pass through, like, a little bit of shared code, you're putting data into, like.
Per subject, or per destination, or per something.
pipelines, and then they have a dedicated amount of memory, a dedicated amount of CPU. And that way, if one noisy lug unit shows up, they're not at least… we're able to contain the one unit.
As for whether that same type of functionality could be used for, say, customers at an observability vendor, probably, but we're going to see different scales and different, like.
like, paradigm, like, you might have many more users, so the first use cases are, like, for a small static group of, like, a configuration with some fixed number.
You know, maybe I have 3 different categories, and I just want to have 3 different pipelines with 3 different memory quantities, and… Maybe because… maybe because they're going to different destinations. So, to have the ability to… You know, for diff… based on use, or a customer use case, or need, to be able to configure different these features and compose them into the solution that they need, I think is what I'm trying to say.
And… but… but, you know, you wrote in your, in your, in your agenda item, like, this is about soft… like, it's like, there, ultimately, there are going to be… Isolation won't be perfect, and process isolation is good.
What we are… I would say… Is… this is less about… for me, this effort is less about having Perfect multi-tenant support, and more about having a story about how we limit memory and prevent crashing.
So… Each user of memory is going to have a limit, and we want to be able to track where those users of memory are coming in, and, like, give them a sort of label or some sort of So I… the… the ultimate goal that we have is to start being able to say, for each piece of data, I need to be able to map this to a tenant.
some of the work in the RFC that I've shared is, once you know what your context keys are, then you can start hashing them to produce, like, join keys and so on.
we should be able to very cheaply, from a piece of data context, say, who owns this, and put it in their memory account, because we're counting. And then we should be able to get to a point where, like, I can't accept any new data for you, because I have a table that says you're full.
But I can let other memory… I can let other requests in. That's… that's where we're… that's where we're heading. It won't be perfect.
Bartlomiej Plotka (Google) 00:46:22 Yeah, thank you. That makes sense. And here… I'm excited, because in Go, nothing like that was possible. So I'm curious how this is done. In Rust, I expect this to be also not super easy, because you can put, like, a memory boundary for sure, but then you have to build some bookkeeping and accounting and kind of have some stopped, right? It is not simple. And also, like.
Can you bounce CPU as well?
Joshua MacDonald (Microsoft) 00:46:51 Well, yeah, so this is hard. That's why I said there was also an RFC on CPU limits, and, the idea of just using the Linux cgroups mechanism has been discussed, but also hard.
You're right, the Go doesn't have this at all, and that's one of the things that I think is another reason why we're seeing a lot of attention.
At this moment.
Bhala.
Bhala Ranganathan (Microsoft) 00:47:29 Yeah, I had one question, Joss. So, what Al Arrow is… I was learning through it, and by design, it's one thread per core, right? And if that is the case, then, like, is this going to… How do I put it? Like, I was thinking how that relates to these, memory isolation and CPU isolation. Okay.
So, yeah.
Joshua MacDonald (Microsoft) 00:47:56 Good question. I wish I had Laurent here today, because he has some ideas, and sometimes… I mean, I've worked with him for a while now, sometimes he blows my mind with crazy thoughts.
And, You know, we recently, filed an issue saying we want to start writing a blog for OpenTelemetry Arrow, because we make some crazy decisions or whatever, and some wild, wild technical stuff happening.
And the topic… the both of you just kind of alluded to a question about how do you really do this memory accounting, right? Because in the context of a single thread, maybe there's something you can think about doing. But what about when memory transfers from one thread to another, like, across a topic?
If Laurent were here, he could answer this and speak to this excitedly, but he has actually proposed, extensions to a malloc library, like, to write our own memory allocator for this reason, because we have no way to track memory once it leaves the pipeline.
So there's literally a proposal that is brewing on the table to write an Arrow… OTel Arrow-specific memory allocator that would give us the ability to do this memory tracking, and we actually met once with the author of Meemalek, that's Microsoft Malloc, but JE Malik, you know, like, he… Laurent is at the point where he's ready to write his own Malik library to solve that problem, and I'm… I'm… I'm willing to take a look at it.
Bhala Ranganathan (Microsoft) 00:49:20 I see.
And how do we… just curious along those topics, like, from a fairness principle point of view, how will we ensure that, let's say, as a customer, I configure, like, 4 different configurations, each with assuming that, like, they will consume this much memory. But in the end, let's say only, like, only two of them are actually being used, and the other ones are, like, just being idle.
So, which means, like, we are wasting course, right? So, are we considering those aspects, or it's more of, like, just, like, they will statically configure, and then… We just provide a system.
But don't overcomplicate it.
Joshua MacDonald (Microsoft) 00:50:04 Right, so I think you're asking, like.
The next question, like, there's so many…
Bhala Ranganathan (Microsoft) 00:50:12 Yeah, yeah, exactly, because…
Joshua MacDonald (Microsoft) 00:50:13 This is a load balancing question, I think.
Bhala Ranganathan (Microsoft) 00:50:15 Yeah, because the moment you go down the path of having a custom memory allocator, immediately it becomes a case that it's a scheduler, right? Like, somebody has to orchestrate that allocation.
meaning, like.
Whatever each thread is doing, that allocator should know what it is actually going to do, because somebody has to request the memory, and then it is going to give the offsets, or something like that.
So… which means there is some coordination, which again goes against the design principle. So that's where I was, like, curious to know how we are achieving that. But I will read through the doc, though, yeah.
Joshua MacDonald (Microsoft) 00:50:55 Yeah, again, I wish that Laurent was here to talk about memory allocation.
one of the areas I don't feel fully confident about.
Bhala Ranganathan (Microsoft) 00:51:02 Got it.
Joshua MacDonald (Microsoft) 00:51:05 But I, I will say, adding to that, I have… And this, I, sharing, especially because we have Bartek in the room, and I… and so, if everyone doesn't know, Bartek's, like, I think the primary author of Thanos, is that correct? Would you call yourself, like.
Original author.
Bartlomiej Plotka (Google) 00:51:25 Co-founder, I mean, that was fun.
Joshua MacDonald (Microsoft) 00:51:26 Okay, so…
Bartlomiej Plotka (Google) 00:51:27 with me.
Joshua MacDonald (Microsoft) 00:51:27 We have… we have, metrics, people in the room right now, and, you know, I… I was involved in OpenTelemetry early.
from my background in traces and distributed tracing, but I… but I took an interest in metrics, in… in those early days, and because I came from a StatsD shop, like, we were using StatsD and pushing metrics, and I started getting to know Prometheus, and it felt like the worlds were colliding in a way that didn't fit. And then, so I got involved in OTEL metrics, and have wanted to see a kind of metrics engine that would do OpenTelemetry's data model for metrics by itself, and could handle late-arriving data, and so on. So I've been looking at that, and of course, the first thing you run into is a needing to do load balance. Like, you want to do aggregation by metric name or something like that? You need to make sure that all the points for one metric land on one CPU.
Now, we do have static partitioning kind of already built, like, there's a partition processor, and you can imagine partitioning by metric name.
And then it would do a static hash function or something like that.
as a… as a… as someone who's been working in observability and metrics for a while now, I've definitely seen that… that… that you have to do some kind of load balancing for your aggregations if you're going to do them on the right path, or collection path, somehow.
And I think there will be a project of that nature in Hotel Arrow one day. I don't know exactly what it looks like, but I have a feeling for what it looks like, and I've seen this done, so I can say a few things about how I think it's done.
Especially with Google here. I mean, Google's representatives here. Like, so I was… my old company had a bunch of ex-Googlers, and I got to learn how they built metric systems. And from them, I learned about a Google paper called Slicer.
So Slicer is an auto-sharding solution that Google uses, and that was the core of, like, if you were going to do load balancing on an ingest pipeline.
probably you need auto-sharding, and that means you want to have not a static mapping, but a dynamic mapping from metric name, or whatever you're partitioning by, onto cores, or whatever you're partitioning onto. And the… so the state-of-the-art For me, a few years ago, I would have said, just go look at what Google's did, and tell your AI to see if we can do that. Now, that is a tricky system to implement, I'll say.
But what I learned recently, is that another… so the person behind Slicer, has been moving around from company to company, and keeps doing the same thing, and that means there's an opportunity to follow him to his new company, where he's done it again.
So Databricks, has open-sourced an auto-sharding library, and I just found out about it, and I'm kind of excited about it. Let's see if I can find it.
If I was to try and solve the load balancing problem of getting all my data onto cores where they can all do work, Bhala, this is what I would do, and I'm starting to look at this. I would… I think this is the solution for us.
So, and this guy, Atul Adjia, is the author of the Google Slicer paper, and before that, he was at Microsoft, did a paper called Centrifuge, which was the same thing again. So, there's, a lot of history on that.
And, and, this is what I would consider, as a sort of, like.
dynamic sharding approach. But that's a huge amount of work, and maybe we'll get there.
I may as well share for my own… since I… since I just told you all about it, and we're almost at the end, I opened a draft PR to sort of share what I was doing.
Oh yeah, okay. I opened two drafts. One of them is about a metrics engine.
Because if you're pushing metrics data, it would be great if you could aggregate it on the right path. And so… but the problem has always been, OpenTelemetry doesn't have a model for it. You need to have spatial and temporal Disaggregation, essentially.
So I opened this. This is… this is actually me following that new design strategy, as I've already written a, like, 30-piece work plan for this.
And I've started prototyping it with my AI, but this is just the RFC saying what the prototype and the 30-part work plan looked like.
And I guess… since I mentioned it already, this second draft is also using Dicer. This is my first take on using Dicer.
So, there we are. That's what's interesting to me today. Bhala.
Bhala Ranganathan (Microsoft) 00:56:01 Yeah, one basic question, like, whenever we say, like, like, we have an RFC for metrics, but then there is also these logs and traces, so… Do we usually pursue design such a way that it is common to all three, or… We have, like, per, like, like, design, like, per, like, type of, like, you know, telemetry.
Joshua MacDonald (Microsoft) 00:56:29 That's a fair question. So I think… I think of metrics as being kind of special, and it's just, like, the standard way of reporting logs and traces is you just send the data, and you don't aggregate it on the right path. So this… these problems don't come up quite as much, although they do come up. So in tracing, there's both… tail sampling is, like, a type of aggregation that happens on the right path.
And, in chasing, you can also, like.
if you are doing a load balancing type of sharding approach with traces, you don't shard by metric name anymore, you shard by trace ID, usually, so you'd take a hash of the trace ID and try and get all your traces into a slice range so that they can load balance.
So, the thing I just shared for you for metrics is very dedicated to metrics, because we're trying to follow a data model that's, like, point values have meaning, and we need to correctly compute totals.
That problem doesn't really show up in metrics and traces the same way, so that's why I showed you a metric-specific design. But… But I could take that design and use it usefully for… the real goal there is to say that data is arriving with an event time after the fact. Data arrives falling into last minute.
a last-minute boundary this minute when it arrives, so I have to figure out, for all the data that arrives, how late can I be? Because that's… like, if I'm going to do an aggregation, I need to wait for the late arriving data. How late can it be?
And then, if I need to publish that data before all the late arriving data, what happens? And then, if I'm going to aggregate that data, I need to get it all into one volume somehow, like one Parquet file, or one arrow segment, or one quiver segment. And that is, I guess the hard part. And the metrics… engine, or I called it integrator, because its main job is to add up metrics, but the metrics engine I just showed you that RFC draft for, that would do logs and traces, it's just that you don't really need to solve that problem quite as much.
Bhala Ranganathan (Microsoft) 00:58:31 Yeah.
Joshua MacDonald (Microsoft) 00:58:32 You know, maybe you want to aggregate your logs.
Bhala Ranganathan (Microsoft) 00:58:34 Got it. So, in general, just like a question from a con… like, general contributor point of view, let's say we have an issue and we are trying to come up with a design. So, do we approach from the point of view of it's common across all these three? Or, like, we start with, like, the example that you gave, where It's okay to have, like, a specific design, and then, like, we can figure out how to generalize it. What is usually the approach taken?
Joshua MacDonald (Microsoft) 00:59:06 I think, probably specific is the better place to start. I, I, like, it was in the back of my mind when I was writing the first draft of that RSC that, like, this could be applied to logs and traces, but very few people will understand why that matters or care, honestly.
But if you're doing sharded trace collection and tail sampling, you will want that feature. I just don't… it's not in my… not in my hot topics list right now.
Bhala Ranganathan (Microsoft) 00:59:34 Got it, okay.
Joshua MacDonald (Microsoft) 00:59:35 Yeah.
And I think you'll see again and again that I guess the philosophy here is that building open source projects means having a higher bar for quality, face it, like.
we want good factoring, we want nice conceptual boundaries. And that's why, as an example, just to… we're almost out of time, we are out of time. Bartek put out a PR with a Kubernetes attributes enrichment processor, which is like, yes, we want that.
But that was proposed once, and we came up with a bunch of feedback, basically asking to kind of pull it apart and make extensions for resource information providers, because Kubernetes is one form of enrichment. Like, that's the type of… like, let's not build just a specific Kubernetes enrichment processor. Let's build something more general, because it's got to be nice and shared and useful to everybody. That's the type of philosophy, I guess. I just… we just want nice software here.
Okay, we've reached the end. This was good. I appreciate you all being here, and thanks for contributing to the project.
I propose that there will be a meeting next Tuesday, for those of you who can make it.
Might be quiet, but we'll be there, and then it's… I didn't look at the calendar. The next meeting will be in the new year.
Yeah.
Bartlomiej Plotka (Google) 01:00:52 Thanks so much.
Joshua MacDonald (Microsoft) 01:00:54 Thank you all. Cheers, and see you later.
Pierre Mariani 01:00:56 Thank you.
Bhala Ranganathan (Microsoft) 01:00:57 Thank you.
