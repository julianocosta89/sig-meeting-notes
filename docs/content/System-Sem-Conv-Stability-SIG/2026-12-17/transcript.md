SIG: System Sem Conv Stability SIG
Date: 2026-12-17
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Pablo Baeyens (Datadog)** 00:49 Hey, how's it going?
**Braydon Kains (Google LLC)** 00:51 Good, how are you?
**Pablo Baeyens (Datadog)** 00:54 Doing fine.
I'm… going on vacation starting Wednesday next week, so…
**Braydon Kains (Google LLC)** 01:02 Awesome.
**Pablo Baeyens (Datadog)** 01:03 Try to wrap things up.
**Braydon Kains (Google LLC)** 01:04 Starting tomorrow.
So…
**Pablo Baeyens (Datadog)** 01:07 Nope.
**Braydon Kains (Google LLC)** 02:44 Not sure if we're expecting… Anyone else today? I haven't been keeping track of who's on vacation and who's not yet.
**Pablo Baeyens (Datadog)** 02:52 I was assuming Donal would be here, but we can start with the ones that are not from Donal.
Igor asked me to… Bring up one, because he won't be able to… Join… This is mostly for… Or mostly you, and I have one experience.
But it's about the… Container runtime detection for… Post ID detection.
**Braydon Kains (Google LLC)** 03:25 Oh, right, oh, shoot. Right after the meeting last week, I said I was going to comment on this issue, and I didn't get to it.
But looks like…
**Pablo Baeyens (Datadog)** 03:36 So…
**Braydon Kains (Google LLC)** 03:37 what… what… Igor put in number 2, is… basically what I was hoping to suggest.
Which is that.
**Pablo Baeyens (Datadog)** 03:45 Okay.
**Braydon Kains (Google LLC)** 03:46 we should support a way, kind of like Host Metrics Receiver, to, like, read from a, Read from a standard spot when someone mounts something… mounts their host proc onto a container so that it containerized Hotel instrumented application can read information about the host.
Right now, it's not standardized, because we just follow whatever GoPSUtil did, which is… you know We should come up with a cross-language way to do that, probably.
**Pablo Baeyens (Datadog)** 04:19 Yeah, so option two is, like, you read from slash GTC slash machine ID, or, like, Well, you read from that file, if that file is mounted.
**Braydon Kains (Google LLC)** 04:34 Yes, basically.
**Pablo Baeyens (Datadog)** 04:36 That's the idea. Okay, yeah.
Yeah, I also feel like that's the most reasonable one.
cause… The environment variable… that seems… unexplored territory for somatic conventions?
**Braydon Kains (Google LLC)** 04:54 Yeah, it's not unexplored territory for the host mix receiver, but for semantic conventions, there's never been anything. I couldn't find anything like this before, so…
**Pablo Baeyens (Datadog)** 05:06 Okay, could you leave a comment saying that you…
**Braydon Kains (Google LLC)** 05:13 Yes, I will.
**Pablo Baeyens (Datadog)** 05:14 Yep.
Okay, thanks.
Alright, so I guess we can go to Donal's topics now.
Bye.
He's here.
**Donal O'Sullivan** 05:29 Hey guys, sorry I was late. Yeah, so just quickly, the… There's a pull request up for, promoting system metrics to release candidate, and… semantic conventions, it's been approved by Roger and Chris, so I think, Lyudmila has some questions that I'm going to address, but, if you guys could have a look, that would be great.
Thanks. And then the other one was… I was talking to Pablo about it as well, so just trying to work through the stability stuff, you know, the stability guidelines for the collector and, like, regarding host metrics receiver.
So I had to look, like, just to look at the configuration, it seems fine, bar… I did find two issues, so, like, I have a pull request up that Roger's reviewed, and basically the top-level configuration for host metrics is silently ignored if there's errors in it, so it will just take the default.
And that's just the way that we were checking the, the config and the code, so there's a PR to fix that.
So I think, like, that's probably important for stability, that the… all the configuration settings are somewhat correctly parsed, and any errors are… rejected quickly, so there's a PR there for that, would be great if you could have a look. And then the other thing was… I was talk… Pablo was talking to you about this as well, the… In the process scraper, it's the… the metro… is it the, the filter for including and excluding, processes is generated from mDataGen using that filter package that we renamed to SterMatch.
But it's just a small thing, but the code that it's generating is… It's writing experimental above all… anywhere it's used, so it's for filtering on resource attributes.
So, just thinking about it, and Pablo, I think you agreed, was we should probably have that behind a feature gate in mdata gen.
Because it's labeled as experimental, even though it's been around for such a long time, so I'm… fairly close to getting the PR up for that as well.
Yeah.
**Pablo Baeyens (Datadog)** 07:37 I think that's the simplest, yeah.
**Donal O'Sullivan** 07:40 Yeah.
Yeah, makes sense.
So I'm just gonna finish that, get the PR up, and I think then the configuration's probably good to be made stable.
It's like everything else has been there for so long, it just works, there's no point in changing anything, I guess.
That's all I had, anyway.
**Braydon Kains (Google LLC)** 08:07 I only had one thing to bring up related to the system RC PR.
We've been talking in the network, group.
About some of our system.network metrics.
It's been… kind of… we're in kind of a weird, like, transitionary period where entities don't fully support what we want for network interfaces super well, but at the same time, we want to, like, try and move on, so I think What we're going to try and do is any metric that's currently in system.network with an attribute of, like, network interface name.
It's going to end up becoming a network namespaced metric, and the system.network ones will be deprecated.
So I think… in your PR, if we could take any system.network metrics and… move them… move them out of our seat, basically, because they're… they are probably gonna go. I'll comment the same on the issue.
**Donal O'Sullivan** 09:07 Yeah, no, that's cool, that makes total sense. Yeah, I agree with that.
**Braydon Kains (Google LLC)** 09:20 That… that is now going to be probably the most difficult semantic conventions transition, is the network metrics now, because when we want to move the networks… the host metrics network scraper to produce these metrics, it's going to have to totally change how it produces them. Basically, these, like, take Network I.O, for example.
It's going to be a metric reported against a network interface entity.
So, like.
there's going to be a resource per network interface. Like, the dimensions are changing from, like, system.network data points with network interface name as an attribute to the attributes being reported against the resource. So, hopefully.
the… the way we actually multi-write schemas won't be too awkward in code to do them super differently like that. We'll have to find out.
**Donal O'Sullivan** 10:09 Might… might be tricky.
How does that affect, then, so, if there's a big… working change of how the network scraper works. Like, is that fine for… Stability? Are we… Just thinking about it out loud.
**Braydon Kains (Google LLC)** 10:26 I'm thinking that that change won't be ready until after we stabilize anyway, so it'll be all behind a feature gate.
**Donal O'Sullivan** 10:35 Yeah, yeah.
**Braydon Kains (Google LLC)** 10:35 mentions feature gate, so I'm not too worried about it affecting stability, and I… I actually don't think it will affect, necessarily affect config?
Other than, I can't remember if you can filter… if you can include or exclude network devices on the network scraper. I think you can.
**Donal O'Sullivan** 10:54 I actually don't know.
**Braydon Kains (Google LLC)** 10:55 Yeah, if… I know you can on file system and disk, so I just couldn't remember if you could on network as well. It would make sense if you could, If we can't, then that's probably something we're gonna have to add as well.
But, again, for stability, doesn't actually… Affectability, if we're gonna add… add config later.
**Donal O'Sullivan** 11:15 Yeah, makes sense, makes sense.
**Pablo Baeyens (Datadog)** 11:32 Okay, I'll… Maybe use a top-level config one, and hopefully we can get that merged.
**Braydon Kains (Google LLC)** 11:40 Yeah, I actually reviewed it and forgot to… Click approve.
I do think it's kind of weird the way that we have to handle the top-level config and scrapers, and it feels like… there might be a better… a better way of doing this, but based on what we have right now, this is the only way to solve it, so I'm fine with merging the PR.
**Donal O'Sullivan** 12:01 Yeah, it's a bit of a smell that you have to, like, we have to literally delete the sub-config, it's kind of weird, like.
**Braydon Kains (Google LLC)** 12:08 Yeah, like, make a clone and delete the subconfig. It's super weird.
**Donal O'Sullivan** 12:10 Yeah, I don't know.
**Braydon Kains (Google LLC)** 12:11 why it works like that, I don't… but, like, that… all those trucks and stuff were made before I was around, so I don't remember.
Why anything was done that way.
**Donal O'Sullivan** 12:22 It's a good shout, though, like, it's probably something that should change. I guess it could change after Stable, do you know what I mean? And then, whatever, but, you know.
**Pablo Baeyens (Datadog)** 12:39 Alright, so… We discussed, how to… express, like, subcomponent stability, in case we want to have some Scrapers be stable or not, or in some other components, like some detectors?
Stable and some that are not.
Maybe in the future we'll do, like… Actual stability markers for sub-components, but for now.
I think the path forward is going to be doing a feature gate for the components, saying, like, enable Beta scrapers, or something like that?
So, yeah, I wanted to ask if, for the host matrix receiver.
We won't put any meat under… Beta, basically, for… marking it as stable. I mean, I think the answer is yes, there's some that… we want.
God.
Ideal Weed.
Make a list.
**Braydon Kains (Google LLC)** 13:52 Yeah, there are a couple, a couple news scrapers, like the, the NFS one, and the RAID one, and… the temperature one, the hardware scraper. So those three… Are relatively new, and contributed by external contributors, and… I have a hard time having much direct opinion about them, since I don't really know about About them all that deeply, but… if they're forced to be included in stability, then we're gonna have to start caring. But if we could… if we could just, like.
Have them not… if there was a way to have them not marked stable, but marked, like, the obvious ones, like the process and network and… And file system scrapers and stuff like that as… as stable.
it would be nice, but it sounds like we're probably not getting that before KubeCon, if I'm understanding correctly.
**Pablo Baeyens (Datadog)** 14:47 If we find a problem with using a feature gate, then, like.
I think we could get it for Kipkon. I just, like, thought, Doing the feature gate could be a way out,
**Braydon Kains (Google LLC)** 15:02 Yeah, well…
**Pablo Baeyens (Datadog)** 15:02 The thing that would worry me would be, like, the configuration structure.
**Braydon Kains (Google LLC)** 15:10 with… feature gates, it's kind of weird, because they exist without feature gates right now, so to… Add them, make them… now be behind feature gates sounds weird. I mean, I guess they would be default on, right? But…
**Pablo Baeyens (Datadog)** 15:24 Right, if it's on a beta feature gate.
I mean, yeah, it's a bit weird, but, nobody's going to notice, from the contributors right now.
**Braydon Kains (Google LLC)** 15:36 And is… is the way that stability mechanism working, that, like, when you're on the stable channel, anything behind a feature gate is, like.
Anything that's beta is actually turned off.
**Pablo Baeyens (Datadog)** 15:50 Let me find the table for you.
**Donal O'Sullivan** 15:58 Yeah, like, you would think intuitively that would make sense, right? That, like, if you're… In stable mode, you don't get the… experimental stuff, I guess.
**Braydon Kains (Google LLC)** 16:07 Yeah.
**Pablo Baeyens (Datadog)** 16:09 So… On that link, I said. So, stable channel.
Yeah, minimum component Stability is stable, minimum feature gate, stage stable, anything below that won't be available.
**Braydon Kains (Google LLC)** 16:22 So, I think that'll work.
functionality-wise, I think it… it might be, kind of want… like, I want… I would like a nicer way to communicate it.
Like, to say that, like, for our… Like, we have to mark the whole host metrics receiver as 1.0, I think.
But then there are going to be things under it that aren't 1.0, and is a feature gate enough of a way for us to communicate that, like, oh, this scraper is not considered the same level of stability as the others?
I guess we could just solve that by, like.
Writing something, documentation that just says it.
**Pablo Baeyens (Datadog)** 17:09 I feel Jad was… probably the only one that cared about the feature gate versus components ability. If there's concrete problems, and I think config… I hadn't thought about that, but I think config could be one of them. Maybe that is something that… where we can… push for it, I can… I can speak with her, but… Yeah, for now, let's just, like, come up with the list of things that we want stable and we want better, and then we'll figure out the mechanism independently.
You mentioned Howard NFS, and which one was the other?
**Braydon Kains (Google LLC)** 17:52 Hardware, NFS, and… I don't know if… now that I think about it, did it actually finish get… getting pushed? But someone really wanted the, the… RAID scraper.
**Pablo Baeyens (Datadog)** 18:07 Oh, yo.
**Braydon Kains (Google LLC)** 18:09 I can't… I can't remember if that actually… Was finished or not, because we wanted them to go through, We wanted them to go through semantic conventions.
And I thought that they did… With, like, the… I don't know, let me, let me…
**Pablo Baeyens (Datadog)** 18:27 It said this one… there's one that is closed.
**Donal O'Sullivan** 18:32 I don't think it's there, just looking at the.
**Braydon Kains (Google LLC)** 18:33 Okay.
**Donal O'Sullivan** 18:34 There's no RAID scraper in the…
**Braydon Kains (Google LLC)** 18:36 Okay, it didn't get merged. Okay, that's what it was. I… I felt kind of weird about this one, because it was going through… I think there's some raid stuff in… semantic conventions, but I just didn't like that this had to execute MD stats.
I felt.
**Pablo Baeyens (Datadog)** 18:54 really up.
**Braydon Kains (Google LLC)** 18:54 obnoxious to me. It's kind of like how we have to execute Journal Cuddle to get journal vlogs. I think that's… that's bad.
But either way, I guess that means it's not as much of a concern.
The hardware… the hardware one is the… is the one that… that… Makes me feel a bit off, because it's new, and it's relying on the hardware semantic conventions, and like… You don't really like them.
the hardware for semantic conventions? Well, I don't know if we specifically don't like them, we've just barely looked at them.
**Pablo Baeyens (Datadog)** 19:29 Yeah, nobody has touched them in a lot of time, yeah. I think we should put them as better, if in doubt.
**Braydon Kains (Google LLC)** 19:36 Yep.
**Donal O'Sullivan** 19:38 It's… its configurations is different as well, so, like, all the other scrapers, they all have, like, include, exclude, or something along the lines of that, but when you look at the hardware one, it has temperature.
So it's like, it's just that it doesn't match what the other scraper configs are doing, if that makes sense. You know, it's just a bit different.
**Braydon Kains (Google LLC)** 19:57 And NFS is one that was contributed by an internal Google team, and I know for a fact that they're using it heavily with success, but they are running into lots of bugs, and to their credit, they have an engineer actively making postmetrix PRs to fix them, but… You know, because it's not very heavily used. I don't know if it's used outside of us, actually, I have no idea.
So because of that, I'm not so sure about wanting to mark it stable compared to everything else.
**Pablo Baeyens (Datadog)** 20:35 What does the configuration look like for those?
scrapers…
**Braydon Kains (Google LLC)** 20:41 I knew…
**Donal O'Sullivan** 20:42 listed.
**Braydon Kains (Google LLC)** 20:43 Can't even recall what NFS scrapers… Configures.
**Pablo Baeyens (Datadog)** 20:50 You did some analysis, Donal on that, but I don't know where it is.
**Donal O'Sullivan** 20:54 Yeah, I'll try and find the issue there. It was just, like, a… Simple… ASCII diagram that kind of tried to simplify looking at the config.
Vertical.
**Pablo Baeyens (Datadog)** 21:09 Gotta find it now.
**Donal O'Sullivan** 21:12 Oh, I think I have it here.
Yeah, did I include that one?
I did, yeah. One sec, let me… Put it in the chat.
I think that's the one there, is it?
Yeah, according to this, it's… so, like, I got AI to generate this. Its config should be simple enough.
**Pablo Baeyens (Datadog)** 21:48 Okay.
**Donal O'Sullivan** 21:51 Yeah.
**Pablo Baeyens (Datadog)** 21:52 I don't feel too bad about stabilizing that.
ghost trucks, like, it's just a couple of things. Yeah.
**Donal O'Sullivan** 21:59 Yes.
**Pablo Baeyens (Datadog)** 22:03 Okay.
**Donal O'Sullivan** 22:07 So does it sound like… so this falls under the configuration, I guess, for the components that we want to mark stable and not?
For, like, the… as in wood scrapers, so that's probably something that has to be decided before we… you know… Configuration is stable, is that right, or…
**Pablo Baeyens (Datadog)** 22:24 Yeah, we need to decide on the configuration, yeah.
**Donal O'Sullivan** 22:27 Yeah.
**Braydon Kains (Google LLC)** 22:29 It might be that I'm… Just paranoid, and we can mark… we'd be fine to mark them stable.
**Pablo Baeyens (Datadog)** 22:37 So, like, the point I was trying to make is, We're going to mark the Go API as V1, so we cannot make further changes. I'm assuming that these scrapers have… the Go API, like, the configuration express as a Go structure?
**Braydon Kains (Google LLC)** 22:54 Oh, they're internal. They're internal.
**Pablo Baeyens (Datadog)** 22:57 But aren't those included on… Like, a parent level… scrapers, Config struct, or is it…
**Braydon Kains (Google LLC)** 23:07 I can't remember.
They might be.
I think at least the factories are.
**Pablo Baeyens (Datadog)** 23:17 Here we go…
**Donal O'Sullivan** 23:19 Like, they're exposed…
**Pablo Baeyens (Datadog)** 23:20 No, they are not. Okay.
Yeah.
**Braydon Kains (Google LLC)** 23:24 Yeah, I think it's just that the comp map gets passed to the factory, and the factory's the only thing.
**Pablo Baeyens (Datadog)** 23:29 Yo.
**Braydon Kains (Google LLC)** 23:29 the config.
**Pablo Baeyens (Datadog)** 23:30 Okay, cool, then we don't need to worry about that configuration.
**Braydon Kains (Google LLC)** 23:34 Yeah, from a Go API, like, from an API diff perspective, I don't think it would notice.
**Pablo Baeyens (Datadog)** 23:40 You know, cool.
Cool, that's great.
**Braydon Kains (Google LLC)** 23:45 Oh, paging! I remembered that one. So, paging was the other one that I wasn't sure about, but maybe it's fine.
hardware, load… Yeah, I haven't been keeping up with the news scrapers as well as I should be.
Anyways…
**Pablo Baeyens (Datadog)** 24:10 Okay, so I'll try and file a PR for the feature gate, like… Beta components, or something like that.
**Donal O'Sullivan** 24:19 Yep.
**Braydon Kains (Google LLC)** 24:20 Sounds good.
**Donal O'Sullivan** 24:31 So what's left, then? So if the configuration is made stable, then we have, what, testing and documentation?
I think, does it… we need… do we need to make a testbed for… I don't think Hostmetrics has that… a testbed, test suite in… Is that the next stage, then, or…
**Braydon Kains (Google LLC)** 24:47 No, I don't think so. It's actually… Difficult to make one, too, because the, like.
then you can't, like, reliably get exact numbers for, like, process squared, or, like, you can't expect, like, oh, you get metrics for this many processes, and they have the right… whatever.
**Donal O'Sullivan** 25:05 Yeah.
**Braydon Kains (Google LLC)** 25:06 numbers. What I actually… I have some… I have something in there where, like, I actually mocked out PROCFS data and had it And had it read those files so that, like, the number.
**Donal O'Sullivan** 25:18 preserving.
**Braydon Kains (Google LLC)** 25:19 Literally exactly what are in those.
I'm… We might be able to make a testbed where we mount a slash proc with synthetic data that we know has a very specific.
**Donal O'Sullivan** 25:31 Yeah.
**Braydon Kains (Google LLC)** 25:32 Set of values.
That might work.
Or we just don't test anything based on actual values, and just… see if the shape of the data is roughly right, I don't know.
**Donal O'Sullivan** 25:44 Yeah.
**Christos Markou** 25:45 I think for the testbed, you mostly, want to test the… Research utilization stuff, I'm not sure if we test correctness, at least on Kubernetes side of things, we don't test correctness there. We only test performance. Yep.
**Braydon Kains (Google LLC)** 26:05 That would be relatively find-it test for most For most scrapers, because they scrape, like, a deterministic set of files that are a relatively specific size.
process… the process scraper's a bit weird, because The resource usage and performance of the scraper is dependent on the exactly how big the proc directory they're scraping is, so… exactly how we handle the performance of that. Like, I'm very wary of making performance tests that will flake based on environmental… Stuff.
**Donal O'Sullivan** 26:40 Hmm.
**Braydon Kains (Google LLC)** 26:40 That's the only reason I'm… I'm… I'm concerned for, like… for network scraper, or disk scraper, for example, it depends on The number of devices on… on disk, which, like, you know, we can… We will generally know that for… A testing environment machine.
For, like, number of processes, I don't know.
I'll think about it.
**Donal O'Sullivan** 27:07 Yeah, mocking might be the best way there.
**Braydon Kains (Google LLC)** 27:10 At least for the process scraper.
**Donal O'Sullivan** 27:11 Yeah.
Yeah.
**Braydon Kains (Google LLC)** 27:14 But yeah, if we don't need to test for correctness necessarily, then… Then we'll probably have an easier time.
**Donal O'Sullivan** 27:29 Very convenient.
**Pablo Baeyens (Datadog)** 27:29 Yeah.
**Donal O'Sullivan** 27:30 I'll probably start looking at that in the new year. Anyway, sorry if Pablo interrupted you.
**Pablo Baeyens (Datadog)** 27:35 Oh, sorry, I… I interrupted you. I think… The… so configuration is mostly done, testing is something we need to take a look at.
Documentation… think you're fine?
**Braydon Kains (Google LLC)** 27:58 there's always improvements we could make, but I don't think there's anything strictly, like, Missing, or not properly documented.
**Pablo Baeyens (Datadog)** 28:09 on… Then there's community support, I think we should be fine in that sense.
Adoption evidence, we have to… Which… Things should be enough.
And then… observability… I don't know, actually.
Probably fine, but… Something to check as well.
**Braydon Kains (Google LLC)** 28:41 I don't… yeah, I don't know that we have any, like, additional self-telemetry?
than what Receiver Helper gives you? I can't recall.
**Donal O'Sullivan** 28:55 It'd be fairly straightforward to add stuff, I think, if we don't have it, right?
**Pablo Baeyens (Datadog)** 29:03 You.
**Braydon Kains (Google LLC)** 29:06 What we definitely do have is lots of error logs.
Enough that people are constantly getting pissed off about the error logs that we make.
**Pablo Baeyens (Datadog)** 29:20 Okay, yeah, we can… I guess, reviewed on one… After the new year.
I canceled the meetings for next week on the week after, because it's the end-of-year break.
Yeah, I guess, happy holiday days, hope you… Rest, if you're taking any implication.
**Braydon Kains (Google LLC)** 29:44 Thank you.
Alright.
**Donal O'Sullivan** 29:50 Have a good Christmas, right?
**Pablo Baeyens (Datadog)** 29:52 Nope.
Bye.
