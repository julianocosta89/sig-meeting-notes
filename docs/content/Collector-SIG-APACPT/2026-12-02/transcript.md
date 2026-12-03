SIG: Collector SIG (APAC/PT)
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Antoine Toulme (Splunk Inc.)** 01:22 Paulo.
**Paulo Janotti (Splunk Inc.)** 01:31 Hello?
**Antoine Toulme (Splunk Inc.)** 01:33 Hey, Ying.
This is gonna be a short meeting. Gonna see something cool?
**Paulo Janotti (Splunk Inc.)** 01:51 Yeah, sure.
**Antoine Toulme (Splunk Inc.)** 01:54 Been working on this new, experimental request framework that they have built into the… the… the cues, And, so it's interesting because… I'll share my screen.
So, I have this thing.
Look at the numbers.
So there's a feature gate in the PR.
This is… for logs, I increased the number of logs to kind of get a bigger picture, see what we can get, but the numbers continue to be representative across the fold.
The big number from the top is the reduction in how much time it takes to export logs.
It's about 4… 4x faster with the feature gate.
The downside is that it seems like it's transiting more memory Haven't been able to find exactly where this is happening.
Let me make it bigger.
Then we have the same thing for traces.
And metrics, about 3X.
profiles but 2X.
And you can see, like, the allocation for bytes for profiles are about, like, the same, it's okay.
So, not exactly sure, but… So, the way it works is that we are going to introduce a new way to deal with, exporting In, in the Collector in the future.
So for now, what we've done is, you know, we have a… this is the way we would be setting exporters before, is that you have an exporter helper, you pass a configuration, you push the method that is going to push the data out, and then you can pass all sorts of additional… configurations.
So what I've done is now you have an if-else, where if there is a feature gate enabled, we're going to use a new method called XExport to helper, new trace request.
Instead of passing just a thing to send the data.
you pass two additional things. One is, it's going to convert the data into a request-type object.
And the other one is to push the request out.
To be done.
So what's interesting about this is that the request is a thing that is part of the queue, so the sending queue no longer deals with P-log or p-trace data, it deals with bytes, with the request object that you build.
Of your choosing.
What that means is that the request object becomes the interesting portion of this. So you build a HIC request.
And here you can see that we are having the hack request where the events are already marshalled down to byte arrays.
Pass around, we keep the headers, some additional things that we need, because we're doing some pretty funky stuff.
And you can see here the logic that converts the log data into the request, which is nothing new. We were doing that before, but we were doing that much later in the exporting process.
Now we do that before it batches, and we do that before it queues, which is even more compelling.
Because we do that before it batches, there is a very critical method on the heck request, which is the byte size.
Because then you can match according to the max content length that you want to have when you send the data out.
And this is going to follow that instead of having to do this by hand like we did before.
With that, we can stop having a complex client, we can, you know, do sorts of things here where, where is it?
We used to have a pretty complex buffer, now we have just a direct buffer that's just, like, using it directly.
And we can send that directly as is, and we don't have to do compression by hand like we used to.
That would simplify the code of the exporter quite a bit, and it seems like it's actually making it much faster, which is super interesting.
Which tells me we're not using the sending queue very well in our exporters today, but at the same time, there are only so many exporters that we need to really support, and even the headquarters just generally already fast enough, so… Just, A fun discussion, I guess.
**Paulo Janotti (Splunk Inc.)** 06:31 Yeah, so, just curious about the… Because I saw the… The, kind of, the telemetry of the thing itself is also there.
Right? It's very preeminent on the code. So… that telemet goes to other channel, pipeline, or goes straight to hack?
**Antoine Toulme (Splunk Inc.)** 07:07 The way it's done is you're talking telemetry to Splunk. You would set additional headers on the client when you'd make the request that would pass information about the build version and the client information.
And that's reflected then in the Sprum telemetry. We can actually find out, like, who's sending data using this approach, what version they're using.
It's pretty good about it.
And that's somewhat dead on me. Like, the other thing that is kind of weird that we do, and we will pay for that, dearly, is that back in 23, we decided that we would be using the HEC protocol to send profiles data to our backend, because we didn't have anything.
And so we do all sorts of acrobacies there, which I just… Don't think are a good idea, but… Unless we spend the time to overhaul that and actually support profiles which are still alpha, we will continue to have this clutch in the middle, which is definitely creating all sorts of tensions about the way we deal with the data, we transform, like, these complex profiles of objects into something else, and… You pay for it.
So… That's not fun.
So that's the situation at this point.
Yeah. Yeah.
**Paulo Janotti (Splunk Inc.)** 08:28 Good… the good stuff, I… I… I think I… basically, I have a bunch of reviews to do here for hotel,
**Antoine Toulme (Splunk Inc.)** 08:39 But,
**Paulo Janotti (Splunk Inc.)** 08:39 I just got back yesterday, and I'm gonna start to catch up on those, so… Which is good, I'm… I feel that a bunch of them are kind of really… From real users for some kind of… I'll not say corner case, but special case for Windows stuff, you know, so it's a good sign of adoption, so…
**Antoine Toulme (Splunk Inc.)** 09:07 Yeah, we do… we do get a lot of, sort of, like, generic, like, generated AI stuff, where they can, like, find gotchas about the way we ingest data, so…
**Paulo Janotti (Splunk Inc.)** 09:18 Yeah, but I think they are real, at least the ones that I glanced over, you know, kind of.
it's very likely that some of them are found by AI, in that sense that there's kind of people scanning the code for… and AI has this kind of way to find these things without finding the real case, but I… at least the ones that I glanced at, they are kind of real things that, if anybody really uses, we should do it, you know.
**Antoine Toulme (Splunk Inc.)** 09:55 Yeah, yeah, yeah. No, there's… There's definitely good contributions from there. It's… I'm trying to not be too rash about, like, pushing back on stuff, it's just, like, we've had a lot of contributions where people would just blindly point their AI at stuff, like, find me something to contribute that looks like a bug.
And then they open up a PR with it, they don't really follow up, they don't really match, it's just what it is. It's the strain of times, I guess.
And they're trying to kind of get the name in the project, which is, you know, if you're going to contribute, we should, but… Are you really contributing?
So, yeah, that's not, Yeah, there's also, like, for, there's some efforts on 1.0, so it's… if you look at the doc that comes to this meeting, usually there's, you want to spend some time on 1.0, and one other thing that will come up is, file log receiver. They want it to be in 1.0.
So… FYI.
And that's not making as much inroads, I think, as some of the other things that they are working on. By ZA, I mean the other maintainers, and thinking about the hard work that David Ash Paul and others are building on the Prometheus receiver, for example.
So I just want to bring that to your attention, is that we… We have these things, it's kind of… sitting on us a little bit.
So… There is a… where is it? Is it an issue? Let's see… Okay, so they have a project board.
I'm just gonna do that because… for you more than anybody else, but just also to make sure it's in the recording.
So in terms of component stability, This is where we are.
We have all this work that we would like to achieve to help us get over the hump of 1.0. Yes, there is some work that's done, there's some work that's in progress, and stuff that is workable.
And, like you mentioned, like, there's some of it might be interestingly related to Windows. One of the things that, I discussed with Andres Tensel on the side, like, at the conference.
Because what we want to do is, stenza.
Stenza came to be a bit by accident into Penteometry. It's a donation, and it became a first-class citizen with its own API being available as a package, right? So there's the whole, like, the package, the API surface is pretty large.
Stenza is not dealing with P data, it's dealing with entries instead, which is a different way of dealing with the object before it's fully formed as an event.
But that comes with a cost. There's an overarching cost about dealing with this, instead of just having less of a memory footprint.
That's just one point. The others… in general, like, what is the future of everything that Stanza can do in here? I would… in Globe, also, like, everything related to Windows.
So, from Android's standpoint, it's like… it might make sense for us to try to see if we can move that over to GTL, and reduce the differences in some of the uniqueness that is still showing in Standard.
So, here, file log receiver, definitely going to have some level of Windows support that will go into that.
The idea is also just to… close, close, close as many of these issues as possible. We're not trying to open more work, we're trying to close down, get it over with, make sure it's, in a situation where we can It can be done.
So… That's where we are.
**Paulo Janotti (Splunk Inc.)** 13:38 These, offer the component stability. I'm planning to start to join from next year the…
**Antoine Toulme (Splunk Inc.)** 13:46 Sure.
**Paulo Janotti (Splunk Inc.)** 13:47 the stability, work group, I kind of, not following that close, but I'm planning to go back, that these are the items that we are targeting for The 1.0 release.
**Antoine Toulme (Splunk Inc.)** 14:05 Yeah, it's a subset, so if you were to look here… There's an overarching issue.
44130 in the contraib.
There's some discussion here, some over, like, bigger deal, and you can see, like, here are the things that we care about, common fuse, transform, host metrics, community attributes, resource detection.
file, log, and filter. By no means is it, like, a complete view of everything that the Collector does, but you gotta start somewhere.
And so this is… this is a com… like, you know, the top ones, right?
And then, do you already have, like, community attributes is now stable?
We need to promote the premise receiver to stable, the OTTL-related components, there's a lot of work that's been done to stabilize You can see the transform processor is now marked as stable, which is great.
Filter process is stable, that's probably just, like, very close.
And then, this, this is interestingly depending on all sorts of semantic convention discussions about, like, how host metrics should be looking like.
And And then you have the phylog receiver. So the file log receiver is just nowhere near terms of work.
**Paulo Janotti (Splunk Inc.)** 15:24 I see.
**Antoine Toulme (Splunk Inc.)** 15:27 So that might impact some of it, because once you go $1, you don't really come back. If you want the standard operators to be included in the stability guarantee, that means the YAML, the configuration of that, is also going to be considered Stable. And, maybe we should just bite the bullet and say so, because, anyway, it's been the same thing for 5 years.
Like, we haven't changed stanza meaningfully this long.
So, we could do all sorts of things inside. Like, there's two problems at the same time. One is the API level, is it good? Are we happy with that API? Why would JR is not that great. It's just, like, old Go at this point. There's some new paradigms you could adapt.
It's not really being integrated into OpenTeometry as much as it should.
the YAML config file?
I said.
It's past time to… to kind of… Stamp all this stuff as done and ready to go, and stop trying so hard.
So, everyone. That's just the situation we're in.
**Paulo Janotti (Splunk Inc.)** 16:30 Yeah, no… Makes… makes sense that… Yeah, so I'm… I'm… I'm gonna try next year to kind of really separate, time window instead of tasks, per se, to… to put in that effort, you know, so…
**Antoine Toulme (Splunk Inc.)** 16:55 There might be more work, coming for Windows, specifically… Hyper-V support is catching on fire, and Hyper-V support is just a number of very basic monitoring of prof-mount counters, and a few other service logs, and things like this.
So some folks have done the work in Community Editions to kind of build their own view into this. There was a very complex configuration file, and people were sharing about how to do that. We've had folks from the field also be interested in having Hyper-V. I think it would make sense to start to be… Supporting that as a first-class solution.
And, it would be immensely popular.
Special windows.
So I just put that in your ear. I don't know what that looks like, if it should be its own receiver. It could be its own receiver, you could use stanza operators to do a bunch of Windows perf counters.
Yeah, I would… But, yeah.
**Paulo Janotti (Splunk Inc.)** 17:56 there is… there is this idea, general idea for Windows that, For a lot of these things, what you want to have is some way to define a… a set of performance counters, a set of event logs, and at most, a set of files. But then, it's simply Windows, just the event log and performance counters. If you have those.
Typically, you are all covered for a receiver of an application, so there is this background idea of trying to create a way to define those easily and have the receiver, you know, so… That's an interesting thing to bring, adventure, but I think the priority for the 1.1 release, 1.1, 1.0 release.
is the higher thing, but this… this general… generic Windows application receiver also is a good thing, you know.
**Antoine Toulme (Splunk Inc.)** 19:04 Yeah.
P.
Cool.
It was great catching up with you.
Guess that's gonna be it for today. I don't have anything else I'm gonna drop.
**Paulo Janotti (Splunk Inc.)** 19:22 Alright.
**Antoine Toulme (Splunk Inc.)** 19:23 That's easier.
Bye.
**Paulo Janotti (Splunk Inc.)** 19:25 Bye.
