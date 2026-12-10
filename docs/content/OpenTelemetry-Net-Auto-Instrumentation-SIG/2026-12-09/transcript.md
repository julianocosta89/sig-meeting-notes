SIG: OpenTelemetry .Net Auto Instrumentation SIG
Date: 2026-12-09
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Miqueas Herrera** 08:25 Hey, what's going on, guys?
I… Don't believe they're gonna be showing up, but, you know, great to see you guys here.
Yeah, so this is only my second… my second meeting. Do they usually take a second?
Or…
**eftiquar@cisco-splunk** 08:46 Mmm… By now, everybody, at least the conductors of the meeting should have been here. It's, like, 4 minutes old.
Theodore did mention that he won't be joining in. I'm not sure about the rest.
**Miqueas Herrera** 09:00 Oh, gotcha.
Okay, no worries.
Well done.
**eftiquar@cisco-splunk** 09:05 Anything specifically you wanted to discuss?
**Miqueas Herrera** 09:08 No, I mean, I've been… I've been communicating with, with Matt outside of… like, on… just on the CNC Slack, so my PR, has been progressing pretty smoothly. I'm about to merge it today, once I finish… wrap up this, this ticket that I'm working on. But, I was just kinda, you know, popping in to keep up to date with everything, see what, you know, is going on in the community.
All that stuff.
**eftiquar@cisco-splunk** 09:36 Sure.
There's no specific agenda then, apart from…
**Miqueas Herrera** 09:43 Yeah, no, I'm just trying to work on, I'm just trying to get the, logging plugin provider.
So that way we can force flush everything so our Lambda customers aren't stalled, but… that's it for me, but I like to… I like to see what's going on in the community, though. I like to try and get involved. And this is gonna be my last, my last, meeting or session before I head out for, like, a month and some change, so… I was just trying to see what was going on.
**eftiquar@cisco-splunk** 10:11 So, in the Lambra ecosystem, you have problem.
In the logger component.
**Miqueas Herrera** 10:17 Partially, so yeah, it's, right now, the way it is, is, we can, we can force flush our traces, but if the lambda, like, freezes after it's done without, and, like, the batch processor and everything like that, like, it doesn't push out everything, like, it freezes before our logs and our metrics can actually be exported. Then, essentially, our customers either lose those logs, or they have to wait until the next startup of the Lambda Like, in their next invocation of it, so… Men, they'll either get Their log is late, or they won't get them at all.
And so, if we, if we get the login provider, then we don't have to do this weird workaround where we're trying to get the provider through the actual processor, because that's just… not a great way to do it. It's a little bit of a hacky way to get around things. We wanted to fix things correctly.
And so… so we can have, like, a reliable… reliable customer experience there, so… That's all I'm doing, is getting those, the login provider put in for the plugin API.
that OpenTelemetry has, and then I'll just call the login provider there, so they already give hooks for the trace provider and the metric provider, but they don't throw it for the login provider, so that's what…
**eftiquar@cisco-splunk** 11:33 Okay.
**Miqueas Herrera** 11:34 Yeah, so… that's all my PR's for.
And, I don't know, if you were interested in it, you could always take a look at it, it's just,
**eftiquar@cisco-splunk** 11:42 Take a look at it.
**Miqueas Herrera** 11:43 that, yeah.
**eftiquar@cisco-splunk** 11:44 It's, under… what would be the title?
**Miqueas Herrera** 11:48 Yeah, just plug in API and you should see it. It's just an open…
**eftiquar@cisco-splunk** 11:54 Yeah.
I'll take a look at it.
**Miqueas Herrera** 11:57 Yeah, you know, it's just, cool, maybe, maybe you guys will be able to use it, maybe you won't, you know, but I think it's a good ad for sure. Anybody who uses OpenTelemetry will probably want to be able to force flush if they need to with logs, you know, because the more information you have, obviously, the better, as long as it's not verbose, so… See ya.
I'll probably, you said I just got a…
**eftiquar@cisco-splunk** 12:20 Yeah, I see that. Okay, I see your PR.
**Miqueas Herrera** 12:23 update the branch, and then… geez Louise, all those tests are in, I gotta see what they are.
It's probably something… somewhat small.
**eftiquar@cisco-splunk** 12:33 I'll definitely take a look at your PR.
**Miqueas Herrera** 12:36 Yeah, sounds good. It'll be merged, probably, today, since… well, it depends on if Matt's up or not, whenever I'm able to get to it, but… Yeah, see if you can use it, see, Anything like that? So, yeah. Other than that, guys, I mean, is there anything exciting you guys are working on? Anything… You guys are dying to talk about? I'm here.
**eftiquar@cisco-splunk** 12:55 Dying to talk about.
No, so, I primarily work on the native side, so if you want to ask anything, you want to know about Profiler, right now, there's one thing that we are working on is, it's a… issue that I have created. I'll tell you the number.
So… Add a vendor-neutral proxy to chain.
You see that issue?
**Miqueas Herrera** 13:28 Yeah, so…
**eftiquar@cisco-splunk** 13:29 Oh, shit, of course.
**Miqueas Herrera** 13:30 Joe.
**eftiquar@cisco-splunk** 13:32 I can share it if you want.
**Miqueas Herrera** 13:35 Oh, I see right here. It was open 13 hours ago?
**eftiquar@cisco-splunk** 13:38 Yeah, the proxy to chain OpenTelemetry with issue number 509.
**Miqueas Herrera** 13:43 Yeah.
I'm gonna pull that.
**eftiquar@cisco-splunk** 13:47 Yeah.
So that is something interesting.
So, would AWS ecosystem benefit from this? Like, the idea is… To be able to load additional profiler in lieu of a portal profiler.
**Miqueas Herrera** 14:06 Hmm.
So just having two profilers side by side, essentially?
**eftiquar@cisco-splunk** 14:10 You can chant them, yeah.
**Miqueas Herrera** 14:13 Mmm.
**eftiquar@cisco-splunk** 14:14 We can evolve this, but did you guys ever have a need for having a custom profiler in adding… using the hotel ecosystem, you can load?
**Miqueas Herrera** 14:23 Actually, potentially, there actually is something that I might have been able to use this for. I actually had to make changes to the native profiler when I was working on a feature.
I don't know if it's… it's… it is already… part of it's already out. I'm working on line-level instrumentation, but for dynamic instrumentation in AWS.
Yeah, I had to make changes for the native profiler so that I could make changes during the regit process.
So, I feel like having a secondary, a chained… A chain profiler might have actually come in clutch there. It depends, though. It depends on if it… what the specifics of this secondary chained profiler can actually do, you know? Because… if it's able to… if it's able to change the, like, the, whatever the rejit process writes initially, like, if it can take that… if it can take that, that output, and then… change…
**eftiquar@cisco-splunk** 15:18 Yes, it basically cumulatively will modify your rigid Instrumentation.
So there's an order in which it will call the region for profiler 1, Profiler 2.
**Miqueas Herrera** 15:33 Hmm.
**eftiquar@cisco-splunk** 15:34 And they will cooperatively layer the changes from one to another. The changes will coexist between.
**Miqueas Herrera** 15:43 So is it modifying the initial… the initial, output of the… of the region, or is it just essentially adding another layer on top of it?
**eftiquar@cisco-splunk** 15:49 It'll… it will not mess with the existing region.
It will… read it on top of what the other profiler has done. They don't step on each other's toes.
**Miqueas Herrera** 16:00 I see.
**eftiquar@cisco-splunk** 16:01 But this is the proxy, it's a mechanism, it's a front-end profiler that will allow you to load different profilers, let's say, on top of Hotel's profiler, you want to load AbdiProfiler, for example.
**Miqueas Herrera** 16:14 I see. I see.
**eftiquar@cisco-splunk** 16:15 You can customize that. As you said, you want to have your own custom profiler whose widget is you want to customize what Hotels Ridget does, so you can have your own profiler that does what it wants to do. But you want to use the rest of the things, and you just want to have some slice for some specific methods that you want to change, so…
**Miqueas Herrera** 16:38 I see. Okay.
**eftiquar@cisco-splunk** 16:40 Override it, or something happened.
**Miqueas Herrera** 16:41 Yeah, yeah, definitely. I mean, what's the… I guess, obviously, I don't know if there's any POC or anything like that out, but I'd be interested to see, like, how this affects, like, the speed of… of a process, you know, and… and… If we were to do something like dynamic instrumentation, or some kind of, some kind of specific… change on top of that, on top of the native profiler from the second profile. I'd be interested to see what that… what the trade-offs are in terms of just altering the initial OTELS regit process, through the upstream PR process. It's definitely… it's definitely interesting. I do think that that's pretty… pretty cool.
**eftiquar@cisco-splunk** 17:19 Probably Lambda ecosystem might not benefit from it, because, as you said, spill is, key in Lambda ecosystems.
**Miqueas Herrera** 17:27 Yeah, absolutely.
**eftiquar@cisco-splunk** 17:28 Our chaining profilers, there will definitely be an overhead.
**Miqueas Herrera** 17:31 Well.
So, you know, I'd be interested to see just how high that overhead is, and, like, how it handles at scale, you know, to see if it's really.
**eftiquar@cisco-splunk** 17:38 Yeah.
**Miqueas Herrera** 17:40 to be implemented.
**eftiquar@cisco-splunk** 17:40 You'll have to do some experimentation around that, but… so Igor was the one who originally came up with this idea.
Having this open source proxy, So, I kind of like that idea. We're just running this through, like, you know.
So you are good, providing good data point. Just trying to probe if this concept.
**Miqueas Herrera** 18:03 Yeah, absolutely.
**eftiquar@cisco-splunk** 18:03 demand, whether it'll help.
**Miqueas Herrera** 18:06 Yeah, absolutely. I think, I think it could be… it could be something that's really cool.
I would def… I would like to see a POC of it, for sure, and just to kind of see what it… what it looks like, and the more intricacies of it, but I think that there's definitely a use case, for sure.
**eftiquar@cisco-splunk** 18:19 So if it has enough traction, and there are use cases out there, that'll help.
Then definitely.
**Miqueas Herrera** 18:27 Yeah, you know, I'll go ahead and I'll give this a little thumbs up. I like it.
**eftiquar@cisco-splunk** 18:31 Oh, yeah.
**Miqueas Herrera** 18:32 Give it a plus one.
**eftiquar@cisco-splunk** 18:34 Okay.
**Miqueas Herrera** 18:35 Sweet.
Yeah, alright.
**eftiquar@cisco-splunk** 18:39 Alright then, that's pretty much it. Alexey, Rhynier, who you guys want?
**Rhynier Myburgh** 18:46 Oh, no, I don't have anything to add.
**eftiquar@cisco-splunk** 18:49 Okay.
**Alexey Pukhov** 18:50 Wow! Yeah, no, just, you know, in case, I was mostly working on a hotel, for the assembly conflict resolution, it's, you know, when you when hotel as a product has its own dependencies, and then you instrument it with an application with its own dependencies, and then there are conflicts.
So, don't want to talk much about it, but if you have any issues in that domain, you can definitely reach out to me.
**Miqueas Herrera** 19:19 Hey, Alexey, would you happen to know how you guys are handling, or how Opel's handling, Like, the, the licensing information? Like, third-party licensing information that comes with, like, the dependencies that they use?
**Alexey Pukhov** 19:35 Good question.
Good question. I mean, most of them are… Either other instrumentation dependencies.
Like, you know, separate packages that provide hotel instrumentation.
**Miqueas Herrera** 19:52 Hmm.
**Alexey Pukhov** 19:53 I think they are also open source.
There's… there should be no problem with licenses. Other than that, there is not much of… like, proprietary dependencies. I actually don't know, to be honest.
**Miqueas Herrera** 20:11 Yeah, because, I mean, just as an open source, it's pretty important that we have, like, the proper licenses for our customers to be able to see, or anybody that wants to use it, to be able to find whatever, like, source compliance or anything like that that they're needing to have based on the licenses, just to make sure everything's good, you know, legally.
If they wanted to use that and apply that. So I definitely, you know.
**Alexey Pukhov** 20:33 I mean, as long as you do not ship Hotel as part of your product, you can use it.
**Miqueas Herrera** 20:41 That's fair.
**Alexey Pukhov** 20:42 So my understanding, like, if you happen to build your product on top of Hotel, and you reference those assemblies, and you somehow ship your product with those assemblies, there could be… questions.
I mean, if you… I mean, and again, if you sell your product, that would be a problem. If you build an open source product, I think you should not have any issues.
**Miqueas Herrera** 21:09 Yeah, yeah, I just, I'm working on a… on a way to keep ours up to date, and so I, you know, I, you know, I'd like to just take a look and see what other people are doing, see if there's, like, a process I'd like to implement, or if there's something that works there. So, yeah, yeah, no, absolutely.
**Rhynier Myburgh** 21:26 I mean, ultimately, you should go look at the license in the repo, and get legal advice. Yeah.
**Alexey Pukhov** 21:34 Oh yeah, that's the worst, yeah, definitely.
**Rhynier Myburgh** 21:36 Because I know that, like, in, we actually ship the… the assemblies from OpenTele with our product. Yeah. And, in multiple packages. And so… so we actually do ship it, but we don't… but we don't recompile it.
And we acknowledge with the source, so… but I do believe the moment you make changes to the source code from the public repository, recompile that and ship that as your own product.
Now… now things become… legally questionable.
**Miqueas Herrera** 22:11 Yeah, and of course, I mean, I'm not a lawyer by no means, you know, like, when things get really questionable, I go to the legal team, right? Like, I don't.
**Rhynier Myburgh** 22:17 Yes, yes.
**Miqueas Herrera** 22:18 But, yeah, I mean, like, I was just curious about how other… how other, you know, open sources are handling the licensing that comes with their third-party dependencies, so anything that they decide to use inside of their code, you know, whatever process they use to keep those up-to-date while they're… since everything's moving so fast, you know, with AI and everything like that, I'm just wondering what processes they use to keep it up to date, or if they were just kind of doing it by hand still.
**eftiquar@cisco-splunk** 22:44 So…
**Rhynier Myburgh** 22:44 I don't know. I don't know, I mean, there's… We probably should get Pyotr to answer that, or someone… someone that has… is more in charge of the repo.
But I'm pretty sure they will be… readme… there'll be documentation in the repository that talks about that, My guess would be probably manual at this stage, and the moment a new dependency is accepted, you first have to… so the moment someone tries to introduce a new dependency.
in a PR, then you obviously have to get vetted and everything before it can be accepted.
**Miqueas Herrera** 23:27 That's pretty much what my thinking was. You know, it's just, maybe someone was gonna be like, hey, this is the way, and I'll be like, whoa, you know?
**Rhynier Myburgh** 23:33 Yeah.
**Miqueas Herrera** 23:34 Wow.
Well, sweet. Heck yeah. Well, you know, great talking to you guys.
And, I'll be out, you know, for the next month and some change, but I'll be back in, late January, maybe February. So, Hopefully talk to you guys then.
Have a good one.
**Alexey Pukhov** 23:56 Sure, yeah. Enjoy your time off.
**Miqueas Herrera** 23:59 Thank you, thank you. Bye, guys.
**eftiquar@cisco-splunk** 24:00 the litter.
