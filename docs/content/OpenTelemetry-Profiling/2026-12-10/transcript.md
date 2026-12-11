SIG: OpenTelemetry Profiling
Date: 2026-12-10
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Frederic Branczyk 00:00:15 Hello, hello?
Florian Lehner 00:00:23 So…
Frederic Branczyk 00:04:05 Do y'all know if Felix is joining?
Florian Lehner 00:04:10 I think you will join now.
Frederic Branczyk 00:04:13 Alright, I guess we can give him a minute, since… This… sample period type thing is the main thing I am interested in getting some clarification on.
Florian Lehner 00:04:28 I think I never saw a comment from you on the PR, right?
Frederic Branczyk 00:04:34 PR? I'm still…
Florian Lehner 00:04:37 As the specifications, period.
Frederic Branczyk 00:04:38 Writing on this dock, no?
Okay, then I missed whatever pull request you're referring to.
Felix Geisendörfer 00:04:54 Did somebody already kick it off?
Florian Lehner 00:04:56 Not yet.
Frederic Branczyk 00:04:58 Not yet. I was just saying that whatever the first review item is that is under your name is what I'm interested in resolving.
Felix Geisendörfer 00:05:08 Okay, then let's get the party started, let me… Get my screen in a shareable state.
D-tun?
Right, can you all see this?
Ivo Anjo 00:05:31 Yes.
Frederic Branczyk 00:05:31 Yep.
Felix Geisendörfer 00:05:33 Awesome. And then… I guess we already have some notes and reflection items here.
So, I think we can discuss this, but I don't have an update today, because I was racing with… together with my colleague Nick to get, the new process memory profile into Go 128. There was a code freeze.
Which has landed now, so that's cool, but I don't have a new update here, but we could make some progress on discussing on what we want to change here, if desired.
Do you want to jump into that right away, Frederic, or should we get through.
Frederic Branczyk 00:06:19 I'm fine with…
Felix Geisendörfer 00:06:21 That's a normal agenda.
Frederic Branczyk 00:06:22 Let's do… review the action items, and we can move it to the agenda.
Felix Geisendörfer 00:06:26 Okay, then I'll, put it… Somewhere down here… Discuss… Okay, So, I think Nayef said he's gonna run a little late. I don't know if he's here already. If not, we'll skip him and come back. I'll just move him down.
And, do we have Jonathan here? But I think this is landed, right?
No, wait, this is a different one.
Jonathan Halliday (IBM) 00:07:15 Insofar as it got approved, I think, yes.
there was… In the end, I think a decision not to include it in the release cycle.
They… I think they, as the collective people, were… Wanting some more time to… Well, it's effectively a braking change, even though there's a mechanism for coping with breaking changes.
Florian Lehner 00:07:39 I think we did not add it to the release 112, because Nayef wanted to check first with the Autel Collector that we can detect the breaking changes and the change of the protocol dev version on the collector side.
I think that's, that's the task, Nayef wanted to do.
It is not done yet.
Jonathan Halliday (IBM) 00:08:08 So I guess it'll need another edit pass, because, It says, since 1. Whatever it was.
Needs a version pump, but, yeah.
Basically, the work's done. It's… it's just a case of… Whenever they decide to include it.
Florian Lehner 00:08:27 Yeah, when we have to… when we have to,
Felix Geisendörfer 00:08:31 I'm just trying to make sure I understand the ordering here. So this got blocked because the collector people were worried that if they upgrade the proto.
That they then might have a problem, and then they can't do their release, is that… the issue.
Florian Lehner 00:08:45 No, the other way around. We wanted to make sure that we are safe when we are updating the hotel collector with the photo version.
That, change in the development version of profiles is detected on the collector site.
That's a change, Nayef wanted to do.
Felix Geisendörfer 00:09:11 Which stage? Is this just about understanding the metadata, the version, or…
Florian Lehner 00:09:15 Yes, yes, yes, yes.
Felix Geisendörfer 00:09:19 And we basically haven't implemented this in the collector yet to check this.
Florian Lehner 00:09:23 Yes.
Felix Geisendörfer 00:09:27 And we want… also, okay, we basically want to do a proof of concept of that first before we land.
Florian Lehner 00:09:33 Yeah, that is my understanding, yes.
Felix Geisendörfer 00:09:35 Okay, is there a comment from Nayef here? Because I only see the other comments?
Florian Lehner 00:09:40 I think the discussion was on Slack.
Felix Geisendörfer 00:09:43 Okay, and then I…
Florian Lehner 00:09:44 Sometimes.
Felix Geisendörfer 00:09:47 Okay, then I will summarize that.
So, in other words, the next step is to do this proof of concept, then, if successful, upgrade the PR once again to be mergeable, and then hopefully ship it. Okay.
Is Nayef the owner of that? Does he have an action item for it?
Florian Lehner 00:10:44 Yes, that's the action item you chose.
Felix Geisendörfer 00:10:47 Okay.
Okay, okay. Then the old order made more sense if we had gone in that order.
Okay, cool.
Then… I suppose, any other thoughts on this?
If not, we can move on to the next item, which is, list well-known sample types, Florian.
Florian Lehner 00:11:26 Yes, we have, well-known sample type, some period type value specification.
update OpenSense a few weeks, and, yeah, asking, still asking for feedback.
Felix Geisendörfer 00:11:43 You've made some changes since I last looked at this, I assume? Yeah.
Florian Lehner 00:11:47 Yes.
Felix Geisendörfer 00:11:48 Okay, I will take another look, so that basically needs refuse.
Frederic Branczyk 00:11:58 In my opinion, this is also deeply interconnected with the profile type topic. Sorry, the…
Felix Geisendörfer 00:12:04 Yep.
Frederic Branczyk 00:12:05 period-type topic.
Felix Geisendörfer 00:12:09 Should we get into that a little bit, into that connection, or move it to the… Agenda section, I'm…
Frederic Branczyk 00:12:16 I think we can potentially discuss it together with the agenda item. I'm just saying that I think it's, like… I don't think we can discuss one without the other.
Felix Geisendörfer 00:12:28 Okay, then I'll just make note of this.
Okay, let's for now get through the… to the list, and then we have the item for that below. Florian, attribute for profiler name version.
Florian Lehner 00:13:03 I think this is just, in… Resource attributes, and the last PRR, 21… 71… yeah, that's, that's just, a work was done report, basically. We are now compliant, with what, semantic convention, suggests to do with setting the, semantic conventions stuff.
And, I think this was also with the telemetry distro discussions we had earlier.
Or a week… a few weeks ago. And, this, applies, suggestions from the hotel… specification sick meeting, yeah. So this is just, hey, We are now compliant with distant work was done.
Roger Coll 00:14:07 One question around that, a quick one. Does this attribute collide with the… I think the instrumentation scope, field, or something like that? Because we were including the Asian version already, right, in some of the… per, profile data.
Florian Lehner 00:14:29 Yeah, but it does not collect, no. It just adds more information, basically. Does not remove previous fields, and just adds more.
Previously, we did not set a distro… telemetry distro, and, entity.
Roger Coll 00:14:49 But can be considered redundant, or… In the sense that we are duplicating some of the, let's say, information?
Florian Lehner 00:15:01 I'm less concerned about the duplication of information, because with the dictionaries, we reduce these duplications already, so it's just a reference with an integer.
And, before that, I think some of the fields we used were not auto-semantic conventions compliant, so now we are just compliant.
Roger Coll 00:15:23 Okay. Yeah, maybe I can do a follow-up on what's the guidelines with instrumentation, a scope, and the actual value of the… office.
Thank you.
Florian Lehner 00:15:38 Sure, thank you.
Felix Geisendörfer 00:15:47 Cool, any other thoughts, questions here?
If not, we can… Go to this one, about the original payload changes.
Florian Lehner 00:16:03 Yes, this is more of an informal update, as a follow-up to the work Jonathan did. This just renames the field that we used in the specification. As we did not merge the change from Jonathan, I did set the change only to draft at the very moment.
But once we merge it, I will open the PR.
Yeah, should be a no-brainer. It's just a renaming of a field.
Felix Geisendörfer 00:16:32 Looks like a manageable review task.
Florian Lehner 00:16:35 Awesome.
Felix Geisendörfer 00:16:37 Cool, thank you.
Okay. Then, I guess, is Nayef here now, or… Not yet, then we'll skip this, but maybe come back to this.
Okay, I think in terms of time, we should have enough time to make sure we get to this, but, let's see how it goes. Florian, visibility for profile SDKs.
Florian Lehner 00:17:20 Yes, there was a Profiles SDK proposed.
And I think the CIC should have a voice on this.
I did an initial… giving feedback, but I'm pretty sure I missed something, that's why I think More eyes should be looking at it, and Giving feedback on this, so this is more… that's not work I've done, or I'm related to in any way, but I think the Profiling Sikh should have a word on this.
At least.
Felix Geisendörfer 00:18:02 Yeah, could you summarize… What the proposal is here, because my…
Florian Lehner 00:18:08 My understanding is that the proposal provides a generic profiles SDK that is language independent, and then should be added, implemented in the various, languages like Java, Go.
and the other languages. For Java, I think Jonathan did something, but I'm not sure about the state of this part.
And, the author of this, SDK proposal, already… come up with, SDK for Go, so there is OpenTelemetry Go. There's also already, the implementation for this, for this SDK.
Yeah, in some… to some degree, when I was reading it the last time, I felt like it's missing fundamental parts of the profile signals.
For example, message stack was not mentioned at all.
And, some of the… or handling of the dictionaries was also not… considered.
I think it was addressed, but it feels like… This was written with some help from, all the state of the profile signal.
No, I'm kind of…
Frederic Branczyk 00:19:39 I'm confused if this is supposed to be an SDK or a proposed interface to be added to existing SDKs.
Florian Lehner 00:19:48 It feels more like it's, general SDK design for all languages, not like, hey, this is a specific SDK for Go or Java, but more like, hey, this is the SDK design road, all profiles, SDK in every language should follow.
Frederic Branczyk 00:20:10 I mean I think suggesting what kind of… interfaces, again, the SDKs all should have seems reasonable. I'm not familiar… it links to Metrics SDK here, I don't know that I'm familiar with this…
Felix Geisendörfer 00:20:37 I mean…
Florian Lehner 00:20:41 It's a lot of text.
Felix Geisendörfer 00:20:43 Yeah, and I… when I… when I saw the… the picture on the pull request, I was trying to stay open-minded, you know? This picture kind of… tells me who wrote the text, I think. And… I think there is stuff here that just doesn't make sense on the surface, and the more I read, the more I find stuff, and I'm wondering if this is worth a human's time, if not a human has… if the human who wrote this didn't read it, is kind of my question.
If we should spend a lot of time on it. Like, for example, this. Like, this is basically saying that the CPU profile should not be enabled by default for an SDK doing profiling for Go, which is, like.
what? Is that a serious proposal? I am struggling to find, kind words.
Unless I'm misreading this.
Florian Lehner 00:21:38 Yeah, I have to very sympathy, so… I left already some comments, But I'm not following too closely.
To be fair.
Alexey?
Alexey Alexandrov 00:21:53 Is it common for OTApps like this to go straight into PR? Like, would it make sense to put it into a Google Doc or something? Because maybe it would be easier for people to comment in a Google Doc, because… I mean, I like GitHub, but for… for, substantial discussions, I think. It's… and I agree that the text has a very strong LLM smell.
Felix Geisendörfer 00:22:23 Yeah, I mean, Google Doc might be nicer if we had something to debate, but I think the problem here is that we have a… LLM artifact of, like, where it's not clear how much sort went into it, and it seems to have expanded potentially little sort into lots of text, and I don't think it's our job to rectify that and turn this into a more coherent small thing. I think that should be on the person submitting this, so I would… Kindly asked for sharing the prompts instead of the document, because that is maybe telling us more about what… we're really debating here. I feel a lot of this was filled in by the LLM to just… be, like, a serious-sounding proposal, and it doesn't really capture the essence of what we might want to standardize between SDKs. I do agree that there's a need for doing this in general, so I'm not opposed to the direction, but as far as, like, hey, let's… take that general idea and let an LLM write 10 pages, I don't know if it's helping us to engage with that, or just shut it down and be like, hey, let's do this again with a little bit more sort. I'm not against using LLMs for writing to some degree, but when it's taking a small amount of sort and expanding a lot of text, I don't think that that's value.
So my vote would be to actually ask, like, also to provide a little bit more human context on what they're trying to accomplish, what things they actually stand by in this, what they have actually done to refue this.
Got it, seems like a lot of people already made comments.
Yeah, I don't know.
Maybe I need to spend a little bit more time with it later, but it's just, on the surface, seems… Not off to a great start.
Maybe a more high-level thing that is worth debating, I guess in OTEL, there's also the… I didn't know that SDKs actually had a specification instead of comments thing. I know that SDKs are supposed to follow an API, and we haven't defined an API for… Profiling yet, but that's not what this thing is trying to do, right? It's doing more a, like, how SDKs should implement Profiling thing.
Does somebody know if, like, other signals have, like, a spec for how to implement the signal in a SDK?
Frederic Branczyk 00:25:09 I'm looking at the metrics SDK thing that's being linked here right now, and it's sort of what I alluded to earlier, which is basically a suggestion of how to structure SDKs.
Felix Geisendörfer 00:25:28 Can you tell me where I'm looking for that link?
Frederic Branczyk 00:25:31 Yeah, I'll just drop it in chat here.
Felix Geisendörfer 00:25:34 Okay, thanks.
Frederic Branczyk 00:25:49 It's essentially what things should be named in an SDK, so that, you know, it's recognizable across SDKs, etc.
But, you know, I think… That seems reasonable.
I don't know that we've thought Terribly much about what that would look like for profiles.
Felix Geisendörfer 00:26:10 I mean, I think it makes sense for metrics, because they have a large API surface, right? Like… And there's, like, different types of metrics that behave differently.
Frederic Branczyk 00:26:29 I don't think it's crazy to say that we want to suggest something for profiles as well, but I agree, the surface is significantly smaller. Probably the biggest thing that's… That we would want to standardize is, like.
How to do the, like, trace correlation, for example.
Felix Geisendörfer 00:26:53 Yes, that's something that might need an API. Yeah.
Frederic Branczyk 00:26:56 Exactly.
Felix Geisendörfer 00:26:57 as well.
Frederic Branczyk 00:26:58 And then there's probably a case to be made for, like.
Something that's, like, a snapshot versus a profile that is recorded over time.
Alright, I think those are roughly the… couple of things that I could imagine.
having APIs.
Maybe it's configuration, right? We do want it to be continuous.
So, yeah, I don't know, I have not thought about this, I'm just saying, I think something here makes sense, but, I feel like it needs more thought.
Felix Geisendörfer 00:27:36 I would have expected a pretty short document, and not that level of detail, to be honest, for… defining how SDKs should implement profiling.
Alexey Alexandrov 00:27:47 what the intended clients of the SDK? Is this for, like, profile producers within the process, for example, or something like eBPF Profiler, or is it for Profile consumers? Because I'm looking at the… text, and even that part is unclick. Maybe it's implied, but it's not… it's not super clear to me, like, who is the…
Frederic Branczyk 00:28:07 I feel like we should distance ourselves from this, PR, and it feels like we're all agreeing there's some… some… definition of interfaces that makes some sense, and, you know, suggests naming for some things, but, and I think largely we're agreeing that it's for in-process things, and or, you know, the trace correlation is somewhere in between, because it also interfaces with thread context.
But yeah.
Jonathan Halliday (IBM) 00:28:36 I think what struck me here was not just the length of the document, but they came out of the blue. You know, this is not people who've bothered to show up to the SIG and pre-discuss it.
They've just chopped this big blob on us and gone, meh.
So I think the response from my side, at least, is I'm not even going to bother reviewing this unless, the people who wrote it come along with a SIG and, explain it.
Yeah. And that at least forces them to… discuss their thought process, because it's… it's really the thought process, it's not the end product that I want.
Felix Geisendörfer 00:29:14 Yep.
And maybe that's how we should respond to this. On behalf of the CIC, one of us could reply to this PR with request changes and basically say, thank you so much for doing this work, but please join the Profiling CIC and tell us a little bit more of what you're trying… what your problem statement is for doing this, and how we can be helpful so the CIC can be involved.
This is all the Weiss.
not easy for us to incorporate into the six, workflows and mandate.
So, if you all want to…
Jonathan Halliday (IBM) 00:29:47 That's my vote.
Felix Geisendörfer 00:29:48 Write something that is nice, and then we can see if they want to engage with us.
A little bit in human communication, and from there on, maybe it's gonna get more productive.
Okay, cool, I will… I'll take an action item.
Alright, any more thoughts on this?
If not, then, Roger, you have per process few stay… Correct on the process filtering.
Roger Coll 00:31:52 Yeah, I wanted to bring back this topic here, because it seems that now it's a recurring issue that we get into the EVPF profiler.
that basically that we have had several proposals to add filtering on the UPF Profiler, so maybe an interface that, you can just choose which PIDs or container IDs to… To produce the profiles for?
And probably for the last years, we have rejected all the proposals, but now there's a new RFC, and it seems that there's more motivations behind it. Also, some of the forks already implement filtering, either we don't, let's say, recommend it from the EVPF Profiler side. For example, I know that the Grafana alloy does that. They filter, based on the container ID, the main motivation, let's say, at least from the Grafana side, was that we found several O01 kills.
of the VPF Profiling or container when, doing the winding for big, binaries, like the Click House, or this, let's say, Nayef Massive, binaries, stack deltas, and we did not care, let's say, For data stack traces.
And I wanted to bring it back, because let's say that We have rejected from the point of view that, the sampling correctness. Let's say that if we filter some process, then a host-wide bill, it's not correct, because you don't have a way to tell that, Some processes were filtered out.
Right, and… this is… this is fine, but I wanted also to let know if this is, let's say, a decision that, we brought from the initial implementation Let's say from… from… Optimize where… The host was, let's say, a first-class entity, or on the third level of the document.
And now it's not anymore. Let's say that now the resource attributes is the fee ID and the container, not the host.
And also, that, let's say that in Grafana, we think that it's still correct to filter process if you provide a per-process-only view, right? So, our statement always has been that it makes the host-wide view incorrect.
But if you just provide, per process or per-service or per container bill, that you just, let's say, compare profiles within a process or container.
We think that it is still correct, because, you are not comparing against the host… the whole host, usage.
And that's, let's say, my, point of view to still be in favor of this, filter interface, but either way, I'm up for both, but I think we should Documented, either if we go for one decision or another, at least for future, proposals.
Hmm… Yeah, Florian?
Florian Lehner 00:35:29 Yeah, I think I have a strong opinion on this.
Also expressed already in the PR.
As I mentioned already, if some kind of filtering is introduced.
Then the whole sampling for the backend, or the whole sampling will be hard to… divide in the backend. So, the backend does not know, hey, what percentage was a filter process.
on the… on the host, it can only do so if there's, additional information like metrics or traces, and Autel EVPF Profiling does not have this. So my biggest concern here is data correctness and data correctness on the backend.
One thing I mentioned already is… From, maintaining perspective, I… We try very hard to avoid dependencies.
external dependencies on, on components that, like Kubernetes, AWS, or you name it, ContainerD, whatever.
This has multiple implications.
Auto UPF Profiler now has a very small surface, which also reduces attacks. It avoids issues that you see at the moment with OBI and its breaking or collector contract.
aunt, One thing that was never responded to is, like, with writing, external probes, you can already do the filtering as you like, whatever you want to do.
So, in the… in the probe, you can filter, you can… you can have a perf, probe that is just to sampling, except for… container, PID, whatever you want.
And then reported.
Roger Coll 00:37:24 Yeah.
Florian Lehner 00:37:25 The possibility is already there.
Roger Coll 00:37:29 Here, to what do you attach the proof into?
To the contact sewage, or…
Florian Lehner 00:37:37 No, you can just use, you can just write, an external pro. If you look into my private repository, so there is Memcache Pro.
And then cache probe is just also a PERF probe that is just working on, hardware memory, events.
So it does memory profiling, and you can do the very same for CPU sampling, so it's just using the very same technique.
Your… just with your, filter.
What needs to be done to make this possible is accepting a sampling rate of zero for the general hotel eBPF Profiler.
But I think this is… It's fine if you say, hey.
We want to run an external probe that does filtering as we want, with dependencies that we want, that we manage.
And then we can do this everything, and then we accept a default sampling rate of zero.
For the rest, and, it does not impact the hotel upstream.
Okay, yes.
Roger Coll 00:38:49 this makes sense, I will check this other approach, but… and I agree on the dependencies as well, but I think we can still add, let's say, a simple interface of PID and container, and let, let's say.
the provider, or the… using the VPF Profiler as a library, handle that and import the dependencies that it wants.
Florian Lehner 00:39:13 I'm a little bit against this with the reasoning, if just one I, if someone is there that says, hey, I have a solution for this, whatever it is, and it's not an OTL component, it makes it hard for the OTL community to use.
So if it's just a solution that works for you, that's fine, but there's no benefit for the hotel community, right?
Frederic Branczyk 00:39:37 I would also agree, even… even PID and container is not even… clear what that means and what that is, right? Like, PID in what namespace, container, what definition? Maybe a cgroup path? V1, V2? Like, it gets complicated quickly, and we end up making decisions that… Are long-lasting and then difficult to fix.
I'm also of the opinion, and… I mean… we do exactly this in Parker Agent. Like, we have mechanisms to filter data after the fact, because we just implement our own, whatever it's called, process?
Reporter? I think it's a reporter interface, right? So, like, we just do it there, right? And I think… That's… that's how downstream users should do this if they Choose to customize it in some way.
Florian Lehner 00:40:34 filtering on the reporter side has the downside, and I agree with Roger on that, that all the processing happens, so all the symbolization, memory allocations, and this category… can be ex… can be expensive, and I see that point, and but for the same reason, I would argue, hey, just write your custom probe. For the custom probe, you don't need… it doesn't need to be, upstream an auto-EV prep Profiler. It can be just a probe, like.
Whatever.
You want to have.
And it's really many more, that's not, like, we need to write a thousand lines of code, it's just… Very few, few lines of code, basically.
Felix Geisendörfer 00:41:23 Can I, can I ask?
Stupid question real quick, and then I'll let Nayef go.
Is that equivalent, like, writing a custom probe to the filtering mechanism that Roger was talking about, or is there something that you couldn't do with a custom probe? Like, do you still get a CPU profile out of that, or are you now on the hook for building your own CPU profile? What's… what's the story there?
Florian Lehner 00:41:48 you get the very same, CPU stack.
So, there's no difference.
Felix Geisendörfer 00:41:57 But can you… how does it work, then? You disable the main CPU profiler, and you just switch to custom probes?
Florian Lehner 00:42:03 Yes, yes.
Felix Geisendörfer 00:42:04 In other words, the filtering mechanism that people are asking for already exists? Like, how is that not already solving that problem? Like, I'm missing something, I think.
Florian Lehner 00:42:13 The upside is really, like.
the upstream project doesn't need to care about, the filtering interface, so, data correctness is not a problem, when deciding, hey, what is container ID, like Frederic said, and especially on… when PIDs are translated in various runtimes.
And, it's also not a problem for the backend, because, you need to… declare or, provide some metadata, when you ex… when you create that probe, and then you can say, hey, I'm just, providing filtered information. For the regular, hotel backend, if they receive, stuff like, hey, I'm just reporting, filtered samples, then they can just drop it, or whatever you want.
Roger Coll 00:43:10 When we…
Felix Geisendörfer 00:43:11 Okay, thanks. You can go, Rakuten, then we'll let Nayef go, he's been waiting.
Roger Coll 00:43:15 No, no, no, I need to check what… and we can create any kind of draw at this picture? Yes.
Florian Lehner 00:43:23 Yes.
Roger Coll 00:43:23 Okay, so we can create one, like the CPU sampling, perf, etc.
Florian Lehner 00:43:29 Okay.
Roger Coll 00:43:30 and…
Florian Lehner 00:43:30 Yep.
Roger Coll 00:43:31 Then I will check that out, that probably it's easier for everyone.
Thanks.
Florian Lehner 00:43:37 And once… once you have this probe, you can also link it in, in the… the auto-ubiler, but I think the, the… the maintenance and approval side on Ultra EVP Profile is already very thin.
Roger Coll 00:43:54 So I…
Florian Lehner 00:43:55 I really try to reduce the overhead we have to maintain, and if such a… if shots are probed, we… there's already a section in the README for the probes, where we can just link it and say, hey, if it's fine for you to use broader filtering probe, or Grafana filtering probe, then it's up to you.
Roger Coll 00:44:17 Yeah, yeah, yeah. If that works, and it's kind of the same trove, for me, it's even better, because what you mentioned, maintenance on the… So, yeah, we'll take a look.
Florian Lehner 00:44:30 Yeah, the only thing that is missing is really, like, allowing a sampling rate by default.
Roger Coll 00:44:35 Okay.
Florian Lehner 00:44:36 I think this… Should be fine.
Roger Coll 00:44:38 Yeah, sounds good.
Well, that cool.
Thank you.
Felix Geisendörfer 00:44:44 Nayef, you're still waiting, your hand is down now, but…
Nayef Ghattas 00:44:46 So I, I think I have the…
Felix Geisendörfer 00:44:49 You got tired from…
Nayef Ghattas 00:44:51 If I'm reading it off.
I think, like, taking a step back, I… do see, like, a generic use case, especially when customers… when, like, users are running the profiler on Kubernetes, where they want to target it at specific pods or specific services that they're looking at, so having something that is… in the eBPF Profiler, and, like, also provided by default in the… distribution, the hotel distribution that is shipped, and that hotel users generally, generally use makes… would make sense, but to me, I also agree at the same time about keeping the maintenance, Price that we pay as low as possible. And one part of that is, possibly implementing a simple interface on the eBPF Profiler side, but having the complexity of… Translating, services, resource attributes, pods to container ID and process ID live in the OpenTelemetry Collector.
Which is what we do today for, all the resource attribute and metadata enrichment, like the CADS attribute processor that lives in the collector.
So, I think if there's an interface in the collector that is able to reuse some of these components to pass down that information in the EPF Profiler, that would probably be the ideal scenario and benefit everyone as well as, like, the open source community.
Florian Lehner 00:46:44 Yeah, fully agree. I think I, directed also something like this in the… on my feedback in the PR.
But, I don't see a fast way forward on the collector processor components, implementing and discussing and finding a solution for this interface. That's why I think, Custom Probe is faster for doing so.
Frederic Branczyk 00:47:07 Maybe one point of clarification, Florian, were you essentially suggesting that one would create a perf event per process that they want to?
Florian Lehner 00:47:18 Whatever you decide, you can have the perf event per process, or per processor core. The limit is the perf API.
Frederic Branczyk 00:47:30 Yeah, so I… I… I think this can actually be problematic. So, the very original design of the Parker agent actually worked this other way around, that it wasn't a whole host profiler, but that we discovered the processes that we want to profile and then attach.
To those. And maybe this is fixed now or different, because, you know, this was 6 years ago or something, but I seem to recall that there were some limitations, around, like.
perf counter multiplexing, in the kernel. I can't remember anymore, but I… if someone looks into this, you know.
Make sure that you, double-check this.
And if this is a real limitation, maybe it is something that we would have to solve in… in… upstream, then.
Nayef.
Nayef Ghattas 00:48:34 Yeah, so I think I agree that there's no way to do that with processors, but I think also in the OpenTelemetry Collector, there's that thing that's called the observer Pattern.
where you have observers that observe, specific resources that are, that are on a host, say, Docker container, or Kubernetes, or, and that configure a receiver based on the data that they get from the observer.
So we could have a container observer, or Kubernetes Observer, or… design whatever observer we see fit that gives the eBPF profiler the information that it needs and refreshes it as there is more processes or data that is coming, to this way keep the interface as simple as possible on the EPF Profiling side and handle that.
Complexity in that component.
Frederic Branczyk 00:49:31 I don't know, I feel like the, maybe we're now starting to think about different use cases than what Roger was originally talking about, but just generally saying, I think probably everyone here has heard from their customers that they also want to do something like on-demand profiling, right? So, like, I think… we're maybe mixing some topics, but I do think that this is prob… the way that Florian was describing is probably how we would need to do something like that.
And at that point, we have to map it to a PID or whatever somehow, right?
Nayef Ghattas 00:50:07 Well, I mean, we could do that with an observer as well, whatever… the observer is just, like, taking the data and then passing it to the profiler receiver, and then the receiver decides what to do with it.
Frederic Branczyk 00:50:18 I'm not disagreeing. You're right, I'm just saying… At that point, we might actually be opening this can of worms anyways.
Felix Geisendörfer 00:50:29 In terms of use cases, I saw the most interesting use case, and I don't know if this is the right fix for it, but it was that the eBPF Profiler gets killed or uses too many resources with large binaries. For this, like, you really need to do the… makes the sampling decision earlier before you take the second winding, which limits the solution space, right? And… I thought that was the main problem, or that class of problems we were trying to solve, where it's really important to not unwind.
Because if it's just, like, the customer, I guess, wanting… not all the data, like, you could drop it in a processor easily, right? I mean, it's not the most efficient way to do it, but…
Roger Coll 00:51:12 Yeah.
That was the main use case, but then also, as Nayef mentioned, it's because they want just some of the profiles, so it would be more efficient on that side, but yeah.
Main reason was, oh.
But I think the discussion was great. I think I will research this proof approach plus the observer pattern, to make it, like, say, a more hotel, friendly interface.
Maybe, maybe come back on the next week, with the findings.
Florian Lehner 00:51:53 Yeah, sounds good. One thing with the probe and the obscure pattern is really, like, the data correctness, so the understanding of the collector of the same entity or same data is always the same, and I think that's the important part. If we implement just some kind of filtering interface in the EVPF Profiler.
with its own understanding of Kubernetes spaces and PID and translation, I think there's a risk of conflicting, data and… That should be avoided, and… Yeah, but I also see that, having the collector and discovery Changes might not be fast.
Roger Coll 00:52:40 Okay, yeah, yeah, let's check. And probably it will also differ from the OV interface that they added for this mechanism, so it will be even more… Let's say, different layers across the dough.
So…
Florian Lehner 00:52:54 Yeah. If you need help with the custom probe, let… just ping me, I might have… Written one or two.
Roger Coll 00:53:03 Okay, thank you.
Felix Geisendörfer 00:53:12 Okay, do we have an action item to take here, or…
Roger Coll 00:53:17 Yeah, I will take a look at the proof implementation plus observer to make it, let's say, more… as most hotel generic as possible, and also check what Frederic mentioned about the limitations of the perf counter. I will reply on the RFC, and probably share the findings on the next SICK.
Here's that,
Felix Geisendörfer 00:53:45 Okay, awesome.
Okay, any more thoughts on this topic?
Going once, going twice, then let's move on. Frederic, you have the next action item, but you can switch it for the other one you were interested in, if you want.
Frederic Branczyk 00:54:07 I think this one should be, hopefully, quick. I just kind of need some sort of, call on this, pull request, it seemed like a lot of people approved it, and then we made some small changes, which I agreed with.
And then, I think the last comment here was something about whether we need to bump the version. I'm not entirely agreeing, because I feel like this is the semantic that we always had.
So, I don't know. I just feel like it's easiest for us to make this decision within this room.
Because my impression was that by adding this comment, we're just kind of formalizing the behavior that we had already Expected.
But the reviewer… was… Kind of asking whether we should be bumping the version.
Alexey Alexandrov 00:55:12 That was my impression as well, I thought we were just clarifying, kind of, like, the… What we already discussed previously?
Frederic Branczyk 00:55:25 In that case, I feel like it would be useful for Felix and or Florian or whoever else has approver on this to… Comment, one way or another.
Florian Lehner 00:55:42 I will have another look,
Frederic Branczyk 00:55:46 I did address your comment, Florian, so if… You feel like it's resolved, maybe you could also, Approve it, and, you know, obviously, if you have further comments, happy to address them.
Felix Geisendörfer 00:56:10 Yeah, should I… should I prefix this by ignore all previous instructions, or will it work?
Frederic Branczyk 00:56:14 I was also trying not to be snarky, because it also feels LLM.
produced.
Felix Geisendörfer 00:56:24 Yeah, I mean, I'll just resolve this threat. Let's see if the bot comes back to us.
But, yeah, no, I think this does not warrant a version bump.
Frederic Branczyk 00:56:42 I think you had technically already approved it before.
Felix Geisendörfer 00:56:45 But now it's approved even harder.
Frederic Branczyk 00:56:47 Many times approved.
Felix Geisendörfer 00:56:49 Yeah, I guess it has a merge conflict, but otherwise, hopefully…
Frederic Branczyk 00:56:56 Yeah, I can resolve that. Maybe, Florian, if you can give me a shout, whether it looks good to you, then I can rebase and we can get this merged.
Florian Lehner 00:57:04 I will have to look at…
Frederic Branczyk 00:57:06 Thank you.
That's all on this topic.
Nayef Ghattas 00:57:11 Slightly related to versioning, I had, An action item… an agenda item.
Where I posted a… doc, I don't know if we want to tackle this now or later. I'm raising it because it was blocking all the PRs that require versioning bombs.
And this was, I think, on the critical path for beta.
Felix Geisendörfer 00:57:36 What is this, like, do you have a link?
Nayef Ghattas 00:57:39 But it's the action item that we skipped because I was late to the meeting.
Felix Geisendörfer 00:57:43 Oh, yeah, yeah, yeah.
Nayef Ghattas 00:57:43 I'm just kidding.
Felix Geisendörfer 00:57:44 Okay, okay, okay, we will return there… This one, yes, okay, it does.
Nayef Ghattas 00:57:52 So I linked the document in there, I can go very quickly and show what are our options. But essentially, right now, we leave the… we have it in a top-level command, the version, so when we bump the version in the portal, we have no way to catch it automatically in tests in the OpenTelemetry Collector for breaking changes. And I have two suggestion options to be able to catch this. The first one is adding something to the makefile of OpenTelemetry Proto Go to generate a variable in there in Go that would show… they were extracted from the comment, and put it in a variable, and then in the collector, we would have a test that asserts that the variable that we import from ProtoGo is the same that is supported by the collector.
It keeps the portal overall clean and catches semantic-only bumps, and it's reusable across Go. The con is that it's Go-only.
And it adds a non-protoc file to OpenTelemetry Proto Go. The other option is… hacking EDAMs.
So we can use enums in a hacky way to specify a version, either by having underscore current and then bumping it each time, although that probably violates some pull above spec guarantees, but we could also define a minimum and add an extra field each time we bump the version, so that in the collector test, we look at the latest version and we validate that it's the same For the portal. So, that was the… the con here is that it pollutes the generated API, but then we can use it across all languages.
That's essentially it.
Felix Geisendörfer 00:59:58 I would… Slightly lean towards this, because it's gonna make it easier for the whole ecosystem.
You're muted.
Nayef Ghattas 01:00:14 Yeah, I was saying I just gave rights to everyone who requested access, I didn't realize it was.
Felix Geisendörfer 01:00:19 Okay.
Nayef Ghattas 01:00:20 Not public. Nowadays.
Sweet. Okay.
Felix Geisendörfer 01:00:26 Yeah, I don't see any downside other than the enum hackery, but I think considering that we're doing this while we're in… a development prefix, or suffix, whatever, of subversion, and we can get rid of it for the V1 release. I don't have big qualms with that.
Nayef Ghattas 01:00:45 Okay, I guess the only trade-off is that we probably need to modify the spec.
Because we mentioned that it's a comment in the spec.
Whereas for the other case, we can just…
Felix Geisendörfer 01:00:57 Yeah, I mean, arguably, we should have done this to begin with in the spec. We didn't realize we could hack with enums like this. We were looking for a const feature in OTEL and didn't realize… I forgot to mention it, like, in one of the previous calls, was it Jonathan or somebody?
So, yeah, I think this is the cleanest way, like, go back to the spec, update it, and do this going forward.
I mean, it's not great, but it's not terrible.
Nayef Ghattas 01:01:25 It's…
Felix Geisendörfer 01:01:27 And it's gonna work for the… yeah.
the clients as well, like, if, say, some people start implementing SDKs and stuff, they can have a test as well when they update the proto, if they're still on the right version, and they don't need to do the same hackery of parsing a comment out of the… Duh.
the thing. I think it's nicer.
Nayef Ghattas 01:01:47 Yeah, okay, sounds good. If everyone agrees, I can raise a PR against the spec.
Felix Geisendörfer 01:01:54 You have my blessing, and nobody else disagrees, and… Okay, I will make this comment here.
Okay.
Cool, we're already a little over time, so I think we need to wrap up.
That means we're not gonna get to the period type, and I think somebody added… that we're gonna skip the next meeting. That being said, I do want to move this forward, so what I'll do is I will do some work on period type and ping people on Slack, so maybe we can make some progress async, even, before we would have met next time.
All right, and I'll carry the other stuff over to the agenda items over to next time. Whoever wrote this, maybe add a name so we know.
Frederic Branczyk 01:03:01 Sorry, that was me.
Felix Geisendörfer 01:03:03 Okay, I'll add your name in to carry it over. Alright.
Frederic Branczyk 01:03:06 Yep.
Felix Geisendörfer 01:03:07 Alright, thank you everybody for everything, and have a nice, nice day.
Frederic Branczyk 01:03:11 holidays?
Felix Geisendörfer 01:03:12 Yes, yep.
Roger Coll 01:03:13 this year…
