SIG: Packaging SIG
Date: 2026-12-10
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Denys Sedchenko** 01:17 Hi, Diego.
**Diego Hurtado (Dash0)** 01:27 Hey, then it's gonna be rain.
**Denys Sedchenko** 01:30 Yeah, yeah.
**Diego Hurtado (Dash0)** 01:32 Right.
How's it going?
**Denys Sedchenko** 01:35 Fine. I wish I sleep more.
**Diego Hurtado (Dash0)** 01:42 Hmm.
**Denys Sedchenko** 01:42 I don't see you, but I see a kitchen. Now I see you.
**Diego Hurtado (Dash0)** 01:45 Yeah, yeah, yeah, same here, man.
We are all sleep deprived.
Go.
Yeah.
**Michele Mancioppi (Dash0)** 01:53 We made it!
It's gone!
**Diego Hurtado (Dash0)** 01:59 It was, predictably happy, because we did it, yeah.
**Michele Mancioppi (Dash0)** 02:03 Jesus Christ.
**Diego Hurtado (Dash0)** 02:03 Congratulations to us.
**Michele Mancioppi (Dash0)** 02:04 a decade. We made it!
Literally, less than a year.
But bloody hell!
**Denys Sedchenko** 02:11 Yeah, we've worked on this since May.
**Michele Mancioppi (Dash0)** 02:15 For me, it started in February, where I was trying to chase people in Brussels at Unplugged to commit to this.
**Denys Sedchenko** 02:26 Do you have any, like, stats? How many, like, packages are downloaded, and how many traffic do we get?
**Michele Mancioppi (Dash0)** 02:32 That's a very, very interesting question. No, we don't. I don't think we do. But, I never had access to the telemetry from Cloudflare.
So, we should ask Austin.
I think that they are monitoring the website with Honeycomb.
We should ask.
**Denys Sedchenko** 03:00 I just wonder how reachful was your post on LinkedIn?
**Michele Mancioppi (Dash0)** 03:05 Oh, I can tell you.
It did, it did quite good, as, post-scope.
It was not the first one I had about packaging. The first one is, like, has accrued, like, 60,000 views or more.
So far, we are at 300… 3,666 impressions.
And, about 100 reactions, which is… pretty high.
**Denys Sedchenko** 03:35 Good.
**Michele Mancioppi (Dash0)** 03:37 Plus, OpenTelemetry also, published a, a LinkedIn post for that, and also other socials.
There was a field for that in the, in the form for the SIG.
Let me find it… 58, reactions and 5 comments, so… I would say probably, like, half of the impressions I had, so let's say 2,000 net.
**Denys Sedchenko** 04:19 You're one more popular than the whole OpenTelemetry.
You're a star.
**Michele Mancioppi (Dash0)** 04:30 No, I wish. I mean, I do, like, these deep dives every two weeks, and I did twice a week, and the algorithm hates me, so I get, like, a thousand views.
I run reviews, it's very depressing.
**Denys Sedchenko** 04:43 What is the earliest big conference where, like, we can present this project?
**Michele Mancioppi (Dash0)** 04:51 That is Foston.
The, Did the CFP for observability Day… yeah, it closed in October.
So, CubeCon is off. Let me check if I… if I actually had the foresight Of posting a, a talk Because I got all my talks at KubeCon, they were all rejected.
Very unceremoniously.
I must have, like, this happens all the time, so I must have some mortal, mortal enemy.
So… Boop, boop, boom!
sessions.
Turned it into 7… Huh.
Did I even submit talks to Observability today?
I'm not sure.
CNCF, cool.
**Denys Sedchenko** 06:19 It was everywhere, it wasn't… In KubeCon, maybe you also were on the OpsCon as well?
**Michele Mancioppi (Dash0)** 06:28 I'm not sure.
Can it be that I failed to submit anything to Observability today?
I failed to submit anything.
Or the collaborative events.
Let's go.
Let me check.
**Denys Sedchenko** 07:06 I have a follow-up question. What do we actually need to… Gitcollector.
In our repos.
**Michele Mancioppi (Dash0)** 07:16 That, requires… Wait a second, just a second, just a second, just a minute.
**Denys Sedchenko** 07:25 Because this will be, like, the biggest value.
**Michele Mancioppi (Dash0)** 07:28 Wait.
Wait a second, is it still open? Submission?
Let's say something like this… Oh, shit.
**Denys Sedchenko** 07:55 Do you remember that we had a problem with Stonecut?
**Michele Mancioppi (Dash0)** 08:00 Yes.
**Denys Sedchenko** 08:01 And they push the fix.
**Michele Mancioppi (Dash0)** 08:03 I agree.
**Denys Sedchenko** 08:04 So… No, it actually worked, but the problem, I moved to… From archive to another host.
And that host always serves, like, the latest stable. It doesn't serve the previous one.
And, like, when the new release, the old release is deleted. So they deleted the old release, and because of that, my CI is red. I need to push a new, a separate PR. I will push a small PR just for you, so, like, my CI for the PR else will be green.
Oh…
**Michele Mancioppi (Dash0)** 08:39 So, we are, the CFPs for the co-located hosts are closed, so… No luck for that.
One is definitely Auto Unplugged, where we can talk about this.
I will have, usually I use the… the sponsored, slot.
at, KubeCon.
To talk about open source, not about the store itself, so… We could talk there.
**Denys Sedchenko** 09:12 Mmm.
Yeah, it seems like the right place.
**Michele Mancioppi (Dash0)** 09:17 I don't know how much my marketing would like to have somebody working for another vendor to join me on stage, but let's see what I can do.
And, I… oh, you know what you could do?
We can ask Ted… If, we actually can give a, lightning talk in the maintainer track.
Does that would work. Let me… let me ping you.
Yeah, that would be an option.
In the maintainer truck, that there is usually time for that.
**Denys Sedchenko** 10:35 And what we need to get to get the collector, actually.
In our repos as well.
**Michele Mancioppi (Dash0)** 10:43 Give me… let me also ping, Austin for the monitoring.
To get the collector, we need to, first of all, talk to the… To the guy from Dynatrace that is currently maintaining, the collector releases.
But, the biggest question is actually a prioritization one.
Specifically, the fact that we can put a collector in place through APT install open parametry. I mean, that's all very good and fun.
But, which, release?
Do we want to have?
Is it the core? Is it the proxy? Is it the contrib?
Probably the latter.
What are the default configurations?
Is it the stock configuration with OTLP, receiver and exporter on all the three things, and How the batch exporter is no longer default, but exporter queue? Or do we want to do something better, with respect to, for example, getting system DLogs, main units?
And, resource attributes.
And so on.
So it's, it's really about the experience.
Not to want to have.
How does it work with, with, Open Entry Collector Builder?
How do we want to make it easier for people to plug their own distributions?
Probably not. It's something for vending, but there is all these questions to answer. So the mechanical part.
is relatively simple.
It's the product aspect that needs to be thought about.
**Denys Sedchenko** 12:38 RTM, is the Mac and Meta Packaging architecture… does it also cover the collector itself, where, like, you can… Pull that you can have a separate implementation and, like, a meta package.
**Michele Mancioppi (Dash0)** 12:53 We would not make a metapackage. What we would do is a package interface.
**Denys Sedchenko** 12:59 Yeah, like, I basically mean the package interface.
**Michele Mancioppi (Dash0)** 13:03 I mean, in our repository, we'd have one.
Package with that interface. So the package, yes, must have an OpenTirect letter 1.
Then, it gets, super interesting, because… Well, already, right now, with the declarative configuration, by default, stuff would push to a local endpoint, unless you change it. So in that case, the collector would just work.
And then, we need… Oh, this is so interesting. Do we want to deliver the endpoints where you send stuff through the injector configuration? The answer is probably no.
So we may want to… okay, there is an infinite amount of product questions to answer.
**Denys Sedchenko** 14:01 We also have a question of supervisor.
Like, people click.
use cloud offering might be interested, yeah, like, might be interested also to have an op-amp, and, like, OPAMP basically manages the collector.
**Michele Mancioppi (Dash0)** 14:13 I actually opened an issue to, to, talk to the open people, and absolutely nothing happened. Like, zero.
I, have some, spicy opinions.
In general, about a pump.
But I recognize the fact that some people like it.
Should it be a part of the default package?
I don't know. That's a decision we should have.
**Denys Sedchenko** 14:45 It was like… Does Dash Zero support the PAMP protocol as well?
**Michele Mancioppi (Dash0)** 14:53 Nope.
**Denys Sedchenko** 14:54 Just like Datadog.
**Michele Mancioppi (Dash0)** 14:56 Because I have… because I have spicy opinions on the matter.
**Denys Sedchenko** 14:59 Oh.
Just, like, Hirfana supports it, Maybe Datadog, but I'm not sure.
I don't… maybe someone else as well.
Just like…
**Michele Mancioppi (Dash0)** 15:13 Elastic is the one doing most of the work with OpAMP. They're also trying to put it in the SDKs.
Which opens an entirely different can of worms, because now you have SDKs that want to be… to restart in the middle of a process. I don't know where that is going.
**Denys Sedchenko** 15:31 So the supervisor is not managed by Quebecca Electric, it's, like, managed by a pump SIG.
**Michele Mancioppi (Dash0)** 15:36 No, the supervisor would be, part of the SystemD unit, right?
**Denys Sedchenko** 15:41 Yeah, I mean, like… If we also would like to have, like, to start the conversation, to include the supervisor as a package.
Because it's not the part of the collector, it's like a separate thing that manages.
**Michele Mancioppi (Dash0)** 15:52 No, I know, I would not. I would, if anything, OpenTentry-OPAMP, their supervisor would be a separate package.
And there we would need to figure out how to make that composable.
Around the collateral itself.
**Denys Sedchenko** 16:09 Just like… like, if you run, like, stuff in, in containers, like, in Kubernetes, like, people usually don't use, like.
supervisor there, and I understand it's more, like, focused on the bare metal, Lows, which we basically address.
**Michele Mancioppi (Dash0)** 16:24 I have met people that do that in Kubernetes, too.
**Denys Sedchenko** 16:27 Mmm.
**Michele Mancioppi (Dash0)** 16:29 I mean, you would think that in Kubernetes, you're treating data factory via GitOps.
Nope.
Nope.
**Denys Sedchenko** 16:37 But it also allows you to, like… if I recall correctly.
With a… with a supervisor, you can also, like, upgrade the collector, but, like, with… When you're dealing with containers, you don't want.
**Michele Mancioppi (Dash0)** 16:49 It depends on the handshake between the supervisor and the OPAMP server, because there is all the… What I do not love of OpEmp as a protocol is the The fact that it tries to have decoupling.
Between client and server, and it fails at that.
So the only, the only thing that actually works reliably, in my experience, is the, oh, this is the configuration reload.
All the rest.
I don't think… that what they wanted to achieve, they succeeded to achieve, and I don't think I've ever seen anybody actually succeeding in achieving that kind of decoupling at a protocol level, ever.
Not with soap, Not with a whole bunch of enterprise stuff, not with a pump.
**Denys Sedchenko** 17:36 Oh. Oh.
**Michele Mancioppi (Dash0)** 17:37 Like, that's why.
**Denys Sedchenko** 17:38 You're the sports.
**Michele Mancioppi (Dash0)** 17:39 Let's best opinions.
**Denys Sedchenko** 17:42 Hmm.
**Michele Mancioppi (Dash0)** 17:43 This doesn't mean, however, That we should not support it.
Now… Do I think we should go and do the packaging of the supervisor ourselves without the Open people being involved? No, I do not.
Nope.
So, what.
**Denys Sedchenko** 17:59 Yeah.
**Michele Mancioppi (Dash0)** 18:00 Is to start with, the packaging of the collector and provide a very good experience.
In having telemetry, well enriched.
Because, if you think that I'm going to be happy with, just having the collater that proxies things, then you have not met me.
The, resource attributes is one of the things that I am most focused on, because that's the things that people get wrong most of the time.
**Denys Sedchenko** 18:39 Can we, like…
**Diego Hurtado (Dash0)** 18:40 Oh, this is soap.
**Denys Sedchenko** 18:42 As far as I remember, like, the collector has feature gates, could we just, like, pick them all, like, out of the collector flavors?
Out of the box picked, like, the most… reach… version of Collector, which is basically a contrip.
**Michele Mancioppi (Dash0)** 18:57 Yeah, but it's not… the feature gates will not prevent a lot of crap from being loaded in memory.
**Denys Sedchenko** 19:05 Yes, ma'am.
**Michele Mancioppi (Dash0)** 19:05 Particularly concerned about that, quite frankly.
We could end up at some point when we understand what are the processors and things that people want.
To, cut down our own release.
I also think, at some point, we should support eBPF-based profiling.
and OBI.
And…
**Denys Sedchenko** 19:30 zoo.
**Michele Mancioppi (Dash0)** 19:31 Both of them could be just, be part of the, of a collector package for for Linux.
But it's… I also know… I also believe it is way too soon to have strong opinions on the matter.
There we go. I'm there.
Nevertheless, something that we should figure out now is, let's say, let's say that, we are going to, take Contrib.
And make a first package called Hotel collector contrib.
and, implement the OpenTermetry Collector 1 interface.
If tomorrow… we make our own release with OCB.
Can we put the resulting package in the same repository, and how does it feel to have to pick one of the two?
In APT, in YAM, in DNF.
Because if you go out.
and add on a package for Contrip. And tomorrow we come… we turn around and say, you know what? We know better now, and we remove a whole bunch of components that nobody cares about, and we put a few more.
And then we break the configurations of people out there.
**Denys Sedchenko** 20:59 Yeah, that's true.
How actually the stock hotel collector, like.
how is, like, how popular is it? Because, like.
**Michele Mancioppi (Dash0)** 21:10 There is no such thing as a stock hotel collector, my friend. There are three.
I mean, like…
**Denys Sedchenko** 21:17 I mean, like, instead of, like, trying to take something from OpenTelemetry.
like, for example, Google provides their own distro, like, like, every cloud provider provides their own distro, like, so… Are they… are people usually taking the distro from the, actually, vendor, or, like, they are taking something from OpraTelemetry?
**Michele Mancioppi (Dash0)** 21:38 It's never a yes or no. It's always a matter of how many.
Now, I don't have numbers, but I know from experience.
That, people generally get contribib, which is everything on the kitchen sink, and run that at scale.
**Denys Sedchenko** 21:55 Hmm.
With the tail arrow, it will be the same story, at least, like, when you have even…
**Michele Mancioppi (Dash0)** 22:03 something completely different, and I care absolutely nothing about it for now.
the, I like Otelara as a protocol. The fact that… they are reinventing a different collector, and they had the need of reinventing OTTL.
There's a split in the community that I don't feel I need.
**Denys Sedchenko** 22:26 Prometheus also, like, deprecating their agent mode, and they're planning to use the arrow for that.
**Michele Mancioppi (Dash0)** 22:33 From Prometheus, it's a completely different topic, right? I mean, they, The interface of Prometheus is very simple. Here is the data coming in, this is the data going out. The only difference is going to be, will it support rewrite rules, and will it support service discovery? The answer for both in the beginning is no.
The collector is, however, something much, much, much, much larger.
Then, the Rust collector for Arrow.
Like, we're talking… hundreds of plugins instead of single digits count. Loran from F5 actually came by the digital booth at KubeCon.
And, we were talking about, the kind of, Hero has an entire observability pipeline tool built in, it's called Signal Control.
And I was explaining hematically, which… components, or the equivalents of which components did we use to build it? Because that is a good reference point for What people create pipelines out of.
And, the laundry list of things to do in the Rust Collector is significant.
To get there.
We're talking about all the metric aggregations, and we're talking about filter, and Transformites, and they're building their own mini OTTL, but stream-based, it's, significant.
I honestly don't think I would be interested in packaging that anytime soon.
Person needs to have adoption.
**Denys Sedchenko** 24:11 Yeah, it's quite… quite rare, and to be honest, I don't know what's the, like, what… like, the quality of it will be. Like, for example, in Prometheus RS, like, there is an open PR to actually bring PSDB, And it has 300,000 lines.
**Michele Mancioppi (Dash0)** 24:29 No, I am pretty… I mean, I may have spicy opinions about having more than one collector in the community, but the technical work of Laurent and the others is impeccable, of that.
I have no questions.
I feel the reinvent a bit too much.
But when they do it, it tends to be good.
**Denys Sedchenko** 24:50 So, to summarize, what is our… Roadmap now.
Now we have the repo…
**Michele Mancioppi (Dash0)** 24:58 I actually had this in the blog post.
In the post on LinkedIn.
For me, it's, ruby and PHP.
I'm doing progress on both. Container images.
We need to take that over from the operator, and there, at observability Day.
No, at Maintainer Day. I was not there, but Antoine was, and he said that the CNCF wants to make a image registry.
which would be then the natural place where we publish these images, and I haven't heard anything about it since. So we need to go and dig out what the hell is going on. Because I don't want us to start by putting them on GCR, and then the day after comes the official Holy CNCF image registry, and then we need to break all the names and go somewhere else, right?
Same… I'm not gonna have different opinions about the amount of control we want in terms of signatures and URLs.
As we did with the Packages Automata and Federateo, right?
the, Oh, we could actually… Oh, that's interesting.
We need to look if, at the fact that you control packages.opintelligent.io means that we could also forward image pulls from images.opentry.io, to GCR, and then later swapped for whatever the CNCF does.
That's interesting. So, let's, let's crack out the GitHub issues, and let's start writing.
I'm going to share the screen.
Almost there.
remove some stuff… no, wrong? What am I sharing?
That's not what I wanted to share.
Alright, much better.
So, we have here a bunch of issues for Diego.
**Diego Hurtado (Dash0)** 27:41 Oh my god, what's that?
**Michele Mancioppi (Dash0)** 27:42 I open PRs for most of these.
**Diego Hurtado (Dash0)** 27:45 Yeah, I reviewed… a few, and I already… Oh, yeah, the… the timeout things, right? Yes, I… I requested changes in some of them.
**Michele Mancioppi (Dash0)** 27:58 Yeah, feel free also to push the commits.
And then he kept BG points.
**Diego Hurtado (Dash0)** 28:03 Do you want me to fix your PRs?
**Michele Mancioppi (Dash0)** 28:05 Yes, of course.
I do that all the time. And vice versa.
**Diego Hurtado (Dash0)** 28:10 Chiva, I don't know if I have the permissions to do that, you know, but I mean, you can give me your GitHub password, and I'll do it, you know.
**Michele Mancioppi (Dash0)** 28:17 Yes, you do.
I mean, Denys and I, like, he sends me PR, he sends me links on, on, on Slack. I put 10 commits back, and I started to look at it again, and they were first.
So, introduce, PHP, package for the distro. This is something where, I'm doing good work in the injector with PIOT from Elastic.
But it takes a little more work.
So, this one more, do we have already something about the container images?
What do you expect to do, huh?
Set up container build infrastructure, so this… It's kind of done.
Okay, we can continue then on this issue.
Css, let's edit it here.
**Denys Sedchenko** 30:34 I hope with PHP, we can avoid the same problems we had with Python.
**Michele Mancioppi (Dash0)** 30:42 There is, in, PHP, the… it's, it's another two-stage injection.
Where, what the injector will set is PHP scan dealer that will load a launcher, and the launcher makes a DL open on the OpenTentry.so.
It's gonna be similar.
Oh, we can seemingly… And it creates images to coming artifact repository.
Which, we heard?
Amen.
Mmm.
So, another pen.
**Diego Hurtado (Dash0)** 31:56 Hey guys, I gotta go to the injector… injector monitor.
Ciara, bye!
**Michele Mancioppi (Dash0)** 32:02 I'll be there in a couple of minutes.
**Diego Hurtado (Dash0)** 32:04 Right.
**Denys Sedchenko** 32:08 Regarding container-built infrastructure, Jack already did something about that already.
**Michele Mancioppi (Dash0)** 32:14 Yes.
But it's, it's more like, where do we put them, right?
**Denys Sedchenko** 32:20 Wow.
**Michele Mancioppi (Dash0)** 32:26 Hey, so where do we put them?
**Denys Sedchenko** 32:33 LFX CNCF says, hey, we have a BLAST container registry.
I think we still need to mirror them to DockerHub and GCR and all that.
**Michele Mancioppi (Dash0)** 32:43 No, we don't.
No, we truly do not.
That would change the name of things, I don't think so.
But, it's something that we can, we can check, right?
Yes. And then the third thing we were talking about is… I introduced the collector package.
I have an issue that is not going anywhere, unfortunately.
In collective releases…
**Denys Sedchenko** 34:01 Oh, can you send me this issue, please, as well?
**Michele Mancioppi (Dash0)** 34:03 I'll put it here.
**Denys Sedchenko** 34:05 Thanks.
And if we ship an OBI, is UBI, like, I never worked with UBI directly, but I worked with Bela.
Is it running as a separate process, or it's basically… you can also embed it as a… basically…
**Michele Mancioppi (Dash0)** 35:33 That, that, that should work. That should work.
**Denys Sedchenko** 36:17 Regarding your question, what happens if we do… we have two packages in the same repo implementing the same interface.
Like, if you're trying, like, Like, it would basically ask you what to choose.
Like, the package manager.
It's like, it's up to the user to decide what to do.
**Michele Mancioppi (Dash0)** 36:39 And then they get to, how does it look like when they have a choice? Like, I've never, never seen that.
**Denys Sedchenko** 36:44 Mmm… For example, at least in Arch Linux, he explicitly asked what to… what to actually… to choose.
In other package managers as well, that basically sell you. There are two packages to implement this, meta… meta-dependency, and you have to basically choice, like, option one or option two, and each option is basically the packages that are available.
If you will try to install the sec- like, if you install… chose the first package, and then you will try to install the second package, it will say, it's a conflict. Do you want to remove the previous one?
**Michele Mancioppi (Dash0)** 37:16 replaces, right?
**Denys Sedchenko** 37:18 Yeah.
**Michele Mancioppi (Dash0)** 37:19 Let's satisfy another place.
We need to… we need to prototype that.
**Denys Sedchenko** 37:28 Okay.
**Michele Mancioppi (Dash0)** 37:29 Otherwise, it's a one-way street.
Yeah, these are the questions that I have for this, pretty much.
I think, in general, starting with the collector contribute is correct.
Because most people use the tiny hall, but, these questions need an answer.
**Denys Sedchenko** 37:51 A pump can… supervisor can be tricky, because supervisor needs to know where collector is, what you need to restart, and all of that.
**Michele Mancioppi (Dash0)** 38:01 I, not find… we can have two packages that are supposed to work together, and then the supervisor would work only if the implementation of the collector one is the one with OpAMP.
We could even make an OpAMP additional interface called OpAMP Client, or some shit like that, that… only our collect… only our packages we collect or fulfill. That can be somehow designed around.
I need to jump to the, to the injector.
**Denys Sedchenko** 38:29 See you. See you in.
**Michele Mancioppi (Dash0)** 38:30 Can you, can you make a prototype of having two packages, with the same interface in the repo, and then you show me how it looks like?
**Denys Sedchenko** 38:39 Sure, yeah.
Sure.
I probably will… I will… probably will not be so fast as we rushed to actually make the packages here, but I will do it.
**Michele Mancioppi (Dash0)** 38:48 Oh, I'm pretty sure that if you ask Claude in half an hour, you get what you want.
**Denys Sedchenko** 38:52 That's true.
**Michele Mancioppi (Dash0)** 38:54 You can, you can make this super, super stupid packages based on.
**Denys Sedchenko** 38:57 game.
**Michele Mancioppi (Dash0)** 38:58 The core, and put them both And they're showing.
**Denys Sedchenko** 39:00 I will do it for both, for Apt and YAM, because they're separate, but yeah, okay.
**Michele Mancioppi (Dash0)** 39:07 If you want, I can ask my Claude to do that.
**Denys Sedchenko** 39:11 No, I will do it, I will do it.
**Michele Mancioppi (Dash0)** 39:12 Alright, talk to you later. Bye.
**Denys Sedchenko** 39:14 See ya.
