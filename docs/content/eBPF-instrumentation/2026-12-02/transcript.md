SIG: eBPF Instrumentation
Date: 2026-12-02
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Giuseppe Ognibene (Coralogix)** 01:03 Hi, everyone.
**Nikola Grcevski @ Grafana / OpenTelemetry** 01:06 Hey, how's it going?
**Tyler Yahn (Splunk)** 01:09 Hey.
**Mike Dame (Odigos)** 01:12 Hello?
**Roy Reshef (Kubex)** 01:18 Hi, everybody.
**Gregor Zeitlinger** 01:27 Hello!
**Tyler Yahn (Splunk)** 01:29 Hey.
How's it going?
**Gregor Zeitlinger** 01:33 Good.
**Tyler Yahn (Splunk)** 01:36 Nice.
Nikola, do y'all have, like, a Thanksgiving?
Up in… up in the… up north? The true north?
**Nikola Grcevski @ Grafana / OpenTelemetry** 01:43 We, we, we… We do, but it's a little bit earlier, October 13th?
**Tyler Yahn (Splunk)** 01:49 Oh, okay.
**Roy Reshef (Kubex)** 01:51 second Monday of October or something.
**Nikola Grcevski @ Grafana / OpenTelemetry** 01:53 Yeah, something like that, yeah, usually ends up being around that, yes.
**Tyler Yahn (Splunk)** 01:57 Oh, okay.
Yeah, I was like, I thought there was, but I didn't… I didn't remember it being that early, so… yeah, that makes sense.
**Roy Reshef (Kubex)** 02:05 So we're not stuffed anymore.
**Tyler Yahn (Splunk)** 02:07 Yeah, I'm, I'm still rolling around.
Well, cool. I don't see too much on the agenda, but… We could probably jump in here in just a second. If you haven't yet, go ahead and add your name to the attendees list. If you do have agenda items you want to talk about, go ahead and add them there as well.
And I will… Start sharing my screen.
Okay… cool. Alright, cool. So, first up, looks like, Nikola's already on this. I just want to talk about the end of the year schedule. So, the… if I'm not mistaken, the TC put out a feeler for this.
and… or the GC. But effectively, I think all of the… the meetings for the last two weeks of the year are… are gonna be, removed or turned, or, Descheduled, and if they aren't already.
So, that leaves, this meeting, plus two other meetings, left for us for the rest of the year. I do know that I'm also out on the, The rest of the year, I'm gonna just… Put this here.
Yeah.
I don't know if other folks have, like, timelines for when they'll be off, but I'm guessing most people are gonna be off, Yeah, the, the, at least around Christmas and last, the end of the year.
So, yeah, just a heads up on that one. I guess that does mean that, like, our roadmap and status planning, I don't know if… we want to have that done. Nikola, so you're… you're… you're out next week until… till January, right?
**Nikola Grcevski @ Grafana / OpenTelemetry** 04:10 Yeah, I'm gonna give it a round.
Another 2 weeks, but,
**Tyler Yahn (Splunk)** 04:15 Okay.
**Nikola Grcevski @ Grafana / OpenTelemetry** 04:15 But I'm… I may actually do some PR reviews or push some of the Rust changes that I've been working on forward, but Yeah, I'm not sure how much I can actually do.
I was thinking maybe we start roadmap planning in the beginning, as we come back from January.
**Tyler Yahn (Splunk)** 04:35 Yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 04:35 Maybe that's better.
**Tyler Yahn (Splunk)** 04:37 That's kind of what I'm thinking as well.
I do think, though, that, like, it'd be ideal if folks… I already have topics for the goals for the 2027, please have them tagged before that. I think the first, I think the first meeting of the year, let's try to have a, essentially, you know, a finalization of our 2027 roadmap, because ideally, let's try to get that out, I think, in the next, like, the first few weeks of the year, as in, like, a blog post and finalized, and that kind of thing, so… Adding a bunch of issues to this would be helpful, but also just, you know.
make sure that it's gonna have an owner. I've definitely been adding some things, I don't know if they have owners right now.
This isn't a really helpful way to see this. I'll have to work on that as well. But it looks like… All of the 2021… oh… I don't know why this doesn't save, Okay.
That's… yeah. Also, if other maintainers want to fix this so that it's useful, Please go ahead. But yeah, so we have 5, going on here right now. I don't know why… Board, maybe?
Table.
Yeah, there we go.
Yeah, only one of them has the actual assignee. By the end of the, roadmap planning, I'd like to have as many of the things that we're actually going to commit to here, but also, each one of the things that is going to be on here needs to have an assignee. I definitely have… goals to take on a lot of these things, but I haven't assigned myself.
The signing doesn't necessarily mean that you're going to do the work, but you're either going to be the one who's going to, track the work, essentially, and help progress it if there is issues. Essentially, you're the sponsor for that.
You're also the one responsible, I guess, ultimately, by the end of the year, to ask, you know, did we… did we get that done? So, I guess, I guess in some ways it is… it is saying, that you will do the work, but it doesn't mean that you necessarily have to.
Okay, cool. Yeah, I think that that's… Just a heads up on that one. So let's, let's do that. Let's plan on, first week of, 2027 actually finalizing that? Yeah.
**Gregor Zeitlinger** 07:08 Do you want to put names in right now, or just a call that you want to have someone pick it?
**Tyler Yahn (Splunk)** 07:15 No, sorry. What I'm asking for right now is for you to find the issues that matter to you and your company, and make sure they're labeled with Goal 2027.
If you… if you want, in the same process, assign yourself to that issue, that sounds great, but it's more about getting that list together. The first week of 2027, I'm asking that at that point, we'll have assignees assigned by the end of the week, and the goals pruned.
Because that's the other thing, like, even if you're not 100% sure that you're gonna do it, just add it to the list, and then we can go through the list and say, like, is somebody actually gonna do this?
you know, it may be something that you want to do, but it may not be something you can commit to. So that's… I think my goal… my ask is… Go through all the issues that exist.
If they aren't tagged, tag them. If they don't exist, that's, I think, more the question, like, oh, I really want to do… you know, this really cool feature, but it actually isn't tracked by an issue at all. So, yeah, that's, I think, more.
Okay, yeah, good question. Thanks, Rare. Any other questions on the roadmap?
**Giuseppe Ognibene (Coralogix)** 08:21 Yeah, I have a question. I have this discussion open. I didn't open on issues.
I thought it was better to discuss first.
So, after, like, I don't know, sometimes I can maybe wrap up everything and open an issue and put it in the roadmap.
**Tyler Yahn (Splunk)** 08:41 Yeah, absolutely. If it does turn out to be, like, something, that you wanted to, like, include, like, this.
**Giuseppe Ognibene (Coralogix)** 08:47 The first one. The first one?
**Tyler Yahn (Splunk)** 08:52 Yeah, another thing is, is that, like, you can create an issue from this discussion, just from here.
**Giuseppe Ognibene (Coralogix)** 08:59 She just…
**Tyler Yahn (Splunk)** 08:59 copy the whole thing. If this doesn't show up for you, just let me know. It should show up for you.
I don't know why I wouldn't. But yeah.
**Giuseppe Ognibene (Coralogix)** 09:08 Damn.
**Tyler Yahn (Splunk)** 09:10 Yeah, this looks like quite a lot, so it looks like there's a lot of good discussion.
But yeah, again, like, yeah, if the answer is, like, we want to go forward on this, let's do that, and, like, you can go ahead and change this to an issue. I don't know if all the comments or the responses get moved over, but at least it will link to the original discussion, so you should be able to see it, I think, but yeah.
**Giuseppe Ognibene (Coralogix)** 09:31 Okay.
Yeah. Thank you.
**Tyler Yahn (Splunk)** 09:34 Yeah, another great question.
Any other?
Questions on the 2027?
On a scale of 1 to Wu, how excited are folks for next year?
**Nikola Grcevski @ Grafana / OpenTelemetry** 09:51 I'm very excited. I think we have some tremendous things planned.
Yeah. It's… it's gonna be epic.
**Tyler Yahn (Splunk)** 09:59 yeah. This 1.0, I think, is a good starting point, but the excitement actually comes afterwards, right?
**Nikola Grcevski @ Grafana / OpenTelemetry** 10:04 Yeah.
**Rafael Roquetto** 10:06 It's gonna be many epics, yeah.
**Tyler Yahn (Splunk)** 10:09 I love it.
Okay, cool.
I just want to check back in now on the status of the next release, the 1.1. So, I think we're pretty close.
We've got a few things in here.
one of the, things I wanted to… call out is I wanted to talk about the cloud detector controls there was a PRI that merged these cloud detector controls, essentially this, cloud detector detectors, and then it has, like, this, enabled field.
But if the detectors are also gonna have, like, this detectors field as well, which is also being added in 44.04, I wanted to point out that, like, maybe we don't need the enabled field, they could be, like, unified. This hasn't been released yet, so I wanted to get this, under review before, we actually do the release, so that's… One of the only blockers that I've found, I do a draft PR that I'm still working on to try to address this.
This is definitely one where I was thinking, if folks have thoughts as well, please, please chime in.
**Rafael Roquetto** 11:16 I liked it.
I like it, I like… yeah.
**Tyler Yahn (Splunk)** 11:19 Okay.
Yeah, I think it just simplifies things, and it, you know, Yeah, cleans it up.
So there's the PR, still working on that. I should have that ready for review later today.
I did want to also point out this enforced OB compatibility, issue that I opened.
I wanted to ask the question on this one. So, I've been using these tools a little bit to just find things, in, like, the compatibility thing. I know Gregor has also opened a PR, that we decided to pivot away from, to try to accomplish the same thing. This first stage, I've got this PR here.
That is,
**Nikola Grcevski @ Grafana / OpenTelemetry** 11:57 It's…
**Tyler Yahn (Splunk)** 11:58 big, and every time I come back to it, it's even bigger.
Yeah, I don't know how to split it up just yet, but it's essentially, like, it's… I don't know why I thought it'd be, like, somewhat easy. There's this tool called, like, Go Release, where you can actually do, like, these, like.
checks for what a version is, and it uses this thing called API diff.
This uses API diff because it finds way more things than GoRelease would actually do, things that are really important to us, honestly, I think this is a tool that I could even use outside of OB, especially, like, in the Go Instrumentation stuff, or the Go, SDK stuff, and so, like, there's definitely, like, some value here. I don't know how to get this to be a reviewable state, I'm still working on it.
I don't know if this should block the release, I guess is my only thing that I wanted to ask the group, like, what are folks' thoughts on this?
**Nikola Grcevski @ Grafana / OpenTelemetry** 12:49 I mean, he probably's not a blocker, I mean, I mean… I think, I guess, we can comment one, too.
Yeah.
**Tyler Yahn (Splunk)** 12:57 The only… the only thing that I would say is that this is a really good sanity check on whether or not, like, what we're releasing,
**Nikola Grcevski @ Grafana / OpenTelemetry** 13:07 Yeah.
**Tyler Yahn (Splunk)** 13:08 Oh, that's interesting. What we're releasing is, is actually… Gonna be invalid changes or not.
I've been doing my best to try to, like, run this, and, like, I haven't found any, so I'm pretty sure that, like, we're good. Obviously, like, people have been paying way more attention to it, for…
**Nikola Grcevski @ Grafana / OpenTelemetry** 13:24 Yeah.
**Tyler Yahn (Splunk)** 13:24 past few weeks. So, like, I'm confident as well, but I just want to call that out, that, like, this is, like, we're kind of running without any checks right now, so if people are comfortable with that, like, I'm fine just moving this out of the milestone, Nikola's suggestion.
**Gregor Zeitlinger** 13:38 Tyler, you think it would make sense to discuss, where the API diffs are stored, I mean, not, like, going into details exactly about the PR, but just about what is compared, because I found that this has been a central design decision in other projects. Like, if you want to have a comment on the PR, if you want to have it checked in, or so on.
I think this is a good starting point for, designing that.
**Tyler Yahn (Splunk)** 14:11 Well… Are you talking about your comment that you left?
**Gregor Zeitlinger** 14:18 Exactly.
**Tyler Yahn (Splunk)** 14:20 Yeah, so I did try to incorporate that into this PR, hence why it's now 5,000 instead of 3,000 lines.
**Gregor Zeitlinger** 14:29 Oh, so you can't… You adopted it? I have not looked at the PR since.
**Tyler Yahn (Splunk)** 14:34 Yeah, I did. I thought it was a good idea. Yeah, so I tried adding it. I thought it was gonna be nowhere near as much, turns out to be a lot more, lines of code, but, I think it's more lines of code mostly just because of the, the actual, like, PRs, or, I'm sorry, the, the, like you're saying, like, the actual report. But, Yeah, I'm still working on this, but yeah, please take a look, Gregor, I know that you did mention that, like.
Yeah, we can iterate on that as well.
Yeah, happy to talk more about that, but I think, to Nikola's point, we can just pull this out of this milestone, which I've already done. Steven, yeah, go ahead.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 15:15 Just because you asked about the, API compatibility.
I've been working on an issue that I haven't… I haven't drafted up yet, but it's to do with, some cardinality that we've noticed on… Server address and server port.
So these were introduced, like, fairly recently, and… I actually wanted to ask what the SIG thinks about, Backwards compatibility changes with regards to implementing the semantic conversion spec.
Because right now, like, server address and server port are actually opt-in, but we kind of turn them on by default, which… Kind of means that it's sort of required.
And I think that if we were to move Server address and server port over to be, like, off by default.
Then that is making it kind of… go along with the opt-in that the semantic convention says. But then it's like, well, is that a bug fix?
So, it's… it's like a… what is that, like a… a patch release, in which case it's not really, like, a breaking change? Or, like, is it… More, that it is a braking change, and it needs, like, a major bump.
And so, like, I'm not sure exactly how to approach this.
**Nikola Grcevski @ Grafana / OpenTelemetry** 16:35 Please be, citizen?
**Tyler Yahn (Splunk)** 16:37 Yeah, I mean, I definitely have some opinions. I think we talked about this a few times. I would say, I would classify that as a bug fix, just because, like.
Yeah, as we have, like, semantic conventions that are defining that, and, like, we've said that we wanted to implement the semantic conventions, if we're not implementing the semantic conventions, like, that's the North Star.
necessarily, like, our existing behavior. Existing behavior's important, not saying it isn't. But, like, yeah, I do think, especially for that, like, what you're talking about, cardinality, like, reasoning was the reason why semantic conventions did not go that direction.
it's an opt-in, like, I would say that that is a bug fix that we should try to include in fixing our output telemetry, yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 17:17 Yeah, we should fix it.
**Tyler Yahn (Splunk)** 17:18 Yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 17:19 I mean, it's a bug fix, too.
Comply with the credentials.
**Tyler Yahn (Splunk)** 17:23 Yeah, I agree, yeah.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 17:25 So, in relation to the discussion then, Tyler, would this API tooling that you're looking at, the diff.
How would it interact with that?
**Nikola Grcevski @ Grafana / OpenTelemetry** 17:33 Yes.
**Tyler Yahn (Splunk)** 17:34 This is… this is only for code, so this is…
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 17:36 Okay.
**Tyler Yahn (Splunk)** 17:36 Yeah, sorry, this is just, like, the Go… Go-specific code right now, so it's looking at the API surface of a package and determining if that package has changed in a backwards incompatible way. What you're describing is something we also want, like, we do want some tooling there to show that, like.
oh, hey, like, we actually are taking away service port or something like that, like, that's a backwards, incompatible change for telemetry.
**Nikola Grcevski @ Grafana / OpenTelemetry** 17:58 Can you hold?
**Tyler Yahn (Splunk)** 17:59 Obviously, like, we want overrides in some way to say, like, that's cool, but, like, this telemetry actually was broken, and, like, we need to fix it.
**Nikola Grcevski @ Grafana / OpenTelemetry** 18:04 About 100…
**Tyler Yahn (Splunk)** 18:05 That's… in the Oprah, the issue I have, it should be tracking that,
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 18:10 Okay.
**Tyler Yahn (Splunk)** 18:10 So, yeah, like, we do want to actually work on that as well, but no, this is just for code, so…
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 18:16 Okay, no, that's fine. So, I actually thought that we had this in terms of, like, the Weaver tests, and that we had the, you know, the exceptions and the rules in there.
**Tyler Yahn (Splunk)** 18:26 We do.
**Nikola Grcevski @ Grafana / OpenTelemetry** 18:27 Yeah, you probably have to adjust the exception, yeah.
**Tyler Yahn (Splunk)** 18:30 Yeah, and I think, like, I don't know how, like… strict that is in, like, the parsing into our CI, and failing our CI for things like that. So, you know, especially, like, service port, like, I'm not exactly sure if we… I'm not how… I'm not sure how we capture that.
**Nikola Grcevski @ Grafana / OpenTelemetry** 18:50 I think… I think we had a bunch of violations to begin with, and it was impossible for Nimrod to just… Fix everything ahead of time. So he created a list of, sort of, accepted violations, and he's slowly been chipping away at Making them… go away. So this will be one of them. It will be on by default, but it shouldn't be. It's an opt-in. And it's likely there is a rule there saying ignore this violation.
And then… Once we fix it, it would… we can remove that rule, and from then on, it will be enforced.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 19:25 Okay, my pleasure.
**Nikola Grcevski @ Grafana / OpenTelemetry** 19:26 If you look at the Weaver output, if you ever looked in CI, it would say, okay, this field, violation, but accepted, ignore, accepted, ignore, and then it will… the ones that are off, it will report them as.
Maybe if you introduce new problems, it will report those, but it will have some grandfathered in ones.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 19:45 Okay, I think, yeah, I'd initially misinterpreted what Tyler was saying, that we would effectively be using that sort of Weaver-style check as, like, an enforcement to say that, you know, the V1, and whether something should be a braking change or not. I thought that's what you meant, Tyler, but you kind of said that that's not the case. It's actually code.
**Nikola Grcevski @ Grafana / OpenTelemetry** 20:03 Code, the code, the public interface of the code.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 20:06 Got it.
**Nikola Grcevski @ Grafana / OpenTelemetry** 20:08 I'd like to say about that particular issue, actually, it's two fixes, one by my tea and one by, another one in the community actually caused us to correctly identify the server address and the port in many, many more cases now, so which is why this became a problem, it's how we noticed it. Because previously, we weren't able to determine in many cases, so it wasn't actually adding anything, therefore no cardinality increased, but now we It does find it, and this is how we triggered this, sort of.
It's funny, fix one bug, you uncover one more, yeah.
**Tyler Yahn (Splunk)** 20:44 I mean, the real solution is we need to add that bug to not find these things back.
**Nikola Grcevski @ Grafana / OpenTelemetry** 20:47 Yeah. Yeah.
**Tyler Yahn (Splunk)** 20:51 No, okay, wow, yeah, that's… that's a… that's an interesting one.
**Nikola Grcevski @ Grafana / OpenTelemetry** 20:55 No.
**Tyler Yahn (Splunk)** 20:58 Okay.
let me start sharing, and there's two more issues in the 1.1 milestone. One of them, Nikola… Try to determine the hostname from the MongoDB…
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:11 I think somebody actually fixed that.
I remember seeing a PR, I don't know what happened to the PR, though.
**Tyler Yahn (Splunk)** 21:18 Yeah…
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:19 Okay, we need to find it.
**Tyler Yahn (Splunk)** 21:21 Here we go, except Mongo Service Hosting from configuration.
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:24 Yeah, it's merged, so it's closed, yeah. It should be merged.
**Tyler Yahn (Splunk)** 21:28 to…
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:29 Yeah, he didn't put closes, I guess.
Yeah.
**Tyler Yahn (Splunk)** 21:33 Does it… does it… mmm… try to determine the house name. Yeah, I don't know why it wouldn't.
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:38 Right, I should have closed it.
**Tyler Yahn (Splunk)** 21:43 Alright.
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:45 Yeah, which is closed, so that's fixed. Yeah.
**Tyler Yahn (Splunk)** 21:50 Okay.
And then, the last one, skip the startup OpenPort scan when no selector uses open ports.
**Nikola Grcevski @ Grafana / OpenTelemetry** 21:58 I'm working on that one. Actually, I noticed it, myself, and so I was running some experiments, takes about half a… CPU core in idle mode, To just scan these things non-stop.
**Tyler Yahn (Splunk)** 22:12 Hmm.
**Nikola Grcevski @ Grafana / OpenTelemetry** 22:13 working on a patch. Essentially, the fix, sort of goes around, if you don't have any criteria that wants you to match by open port, stop scanning the ports.
And in most cases in Kubernetes, nobody ever… because we have this open port selection criteria, which… And because of it, we kind of populate this database of open ports.
For processes, just in case somebody wants to select it. So the trick is to say, well, nobody's chosen any criteria. Nobody's defined a criteria that watches on OpenPort, so stop collecting this information for no reason.
And then… So, in Kubernetes, this will be, like, nobody ever. Nobody… everybody selects based on pod names, or service names, or, I don't know, deployment, or… And on non-Kubernetes, people might do it, but then, in that case, we'll just scan and pay the cost.
The only, the only kind of tricky thing is now with, Config refresh and server… and the criteria being allowed to be changed.
Without restart of OB, I need to make sure that somebody maybe defines our criteria, so this process will start collecting the ports, or if somebody removes it, then they should stop, and things like that, and you just gotta make sure that all works. I have a draft somewhere, branch.
probably submit a PR today.
**Tyler Yahn (Splunk)** 23:40 Okay. Yeah, that sounds good.
It sounds complex, but…
**Nikola Grcevski @ Grafana / OpenTelemetry** 23:45 It's not that much Linux code. We already have most of it there, it's just a dynamic bit selector and the criteria reload. I think those need to be kind of taken in consideration, and I think that's it. Yeah, but I do have a profile I can show you.
I believe.
**Rafael Roquetto** 24:04 I wonder if, after this, like, as a follow-up, with no deadline, if there is a way to get the open ports using a BPF iterator instead, so we don't pay the cost of iterating the profile system.
**Nikola Grcevski @ Grafana / OpenTelemetry** 24:25 Amazing.
**Tyler Yahn (Splunk)** 24:26 Well, you think that that's possible, or… or… I… you know it's.
**Rafael Roquetto** 24:29 I think that's possible, but I need to double-check.
**Tyler Yahn (Splunk)** 24:33 Yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 24:33 I don't know if you're seeing my… this is idle mode.
And you can see the majority of time spent is in this fetch versus ports, and this ball counter. There's other stuff, and I think this has also caused, like, the… actually, I mean, the metric exporter, that's fine, but I think it's also pushing pressure on the garbage collector, so… They will effectively cut this out for anything that doesn't require and reduce this, so… Yeah.
Yeah, it's periodically scams.
**Tyler Yahn (Splunk)** 25:11 Yeah, it's a pretty big one, so… Yeah. Sounds good.
**Rafael Roquetto** 25:15 I think, yeah, after that, it's something I might look into, because I remember having… when I tried to rewrite the SOC tracer, it failed, but one thing that I've done, I remember there was, like, a HRTCP, E3 UDP, EterUnix socket.
that you can run, and then it gathers all the… it can basically gather all the listening ports. I had done something like this, maybe something I can look into, like, after you got this merged Nikola, and… And…
**Nikola Grcevski @ Grafana / OpenTelemetry** 25:42 Yeah, the only thing he should worry about, I'm not sure, but… Was it the iterator?
I'm… have, like… Vague recollection that some of this stuff… Does not work with our system, then.
And I think there's something with iterating the… all the ports in all namespaces that requires to submit, so if that's not given, you might not be able to do the job. So we have to be cognizant of that.
It might be, yeah, because to dig in through every namespace, I think you need sissy Lynn.
That's one of the things that doesn't work with our system.
I think so, but I… It's been, like, a month or so that I looked into that.
There are a few things, like, if you turn on… if you run without sysadmin.
and try Instrumenting a bunch of processes, you'll see it. It will complain about iterator, and I think another one cannot list the namespace, or something like that. There's a… there's a particular error that gets printed.
**Rafael Roquetto** 26:39 Yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 26:40 But print… it's not critical For us, because it's… for now, we use the iterator only to determine, like, existing ports, and if people don't want to give us this admin, well.
You may not catch some of the early connections or persistent connections, but that's sort of like a downside.
Then most other things will work.
**Rafael Roquetto** 27:01 Yeah, I found the code. I mean, it's not, obviously, ready for these, but it's a starting point. I… I will check on the capabilities. I don't… I don't remember if they mean anything.
I posted on the chat, yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 27:17 Yeah, and there might be another permission that we need to ask for that's not in the… that's not in our default list that we kind of advertise that are needed for OB to run.
And maybe it's, like, under a more specific one that we should just add to the list, rather than require a system in.
**Rafael Roquetto** 27:35 Yeah.
**Nikola Grcevski @ Grafana / OpenTelemetry** 27:36 I know there was this recent fix for the JVM, agent injector.
Which… we need a 6th kill, but we don't need it anymore, so… Yep.
Cap kill, whatever.
**Tyler Yahn (Splunk)** 27:51 Rafael, did you want to create an issue, just to track the exploratory work on this?
**Rafael Roquetto** 27:56 Yeah, yeah, I'll do that. I'll do that.
**Tyler Yahn (Splunk)** 27:58 Trip.
Cool. That sounds great.
Okay, going back to the mouse sound, I don't see any other issues. Are there other issues folks have that need to get, or PRs that Folks have that need to get merged prior to the next release?
Okay.
Well, if not, then let's try to get those few tasks done, and then we can try to get this next release out. Hopefully, I'm guessing, probably early next week is my… Thought on that?
**Nikola Grcevski @ Grafana / OpenTelemetry** 28:29 Yep, that should be great.
Yay.
**Tyler Yahn (Splunk)** 28:34 Okay, next, Mike, you want to talk about the auto… Go Auto SDK status?
**Mike Dame (Odigos)** 28:38 Yeah, I'll make it quick, because I don't know if this is totally the right venue, but I do know that everyone that can help me is here, so I have you captive. I just… I'm kind of looking to understand, like, what is really the overall status of it, like, I feel like since the Go Auto time, I've lost track of where it lives, and how it's built and used, especially in Obi. And now with… you know, for anyone that isn't aware, we officially archived the Go Auto repo, so that's now a public archive, and we were wondering, like.
someone else brought it up to me, is… are people gonna… that are using the Auto SDK gonna start to see, like, deprecated in their Go mod? Does it… is it still pulling from that repo? So… Even just kind of pointing me to, like, is… does this all… my assumption is that it all lives now in the, like, OpenTelemetry Go repo, right? Is it still from there?
**Tyler Yahn (Splunk)** 29:36 No, unfortunately, no. That's the goal, is to get it there. It's just, there hasn't, it's slipped through the cracks. Yeah, it needs to get moved over, like.
There's also talk of whether we wanted to move it to a new repo as well, and just have it be its own independent repo. I know the TC was a little, like, hesitant to create repos at one point, but it doesn't sound like they are these days. I would be in favor of that, if it's in its own repo, just to, like… it doesn't really belong in the Go project, but it also doesn't really belong, like, I don't know, anywhere. So, like, I think in its own repo is probably the, the best place. But yeah, no, that just slipped through the cracks, it just needs to get moved out. I don't think if you install it right now and, like, import it.
**Mike Dame (Odigos)** 30:19 Yeah.
**Tyler Yahn (Splunk)** 30:20 get a deprecation warning, because it was its own module, and we didn't deprecate it, but…
**Mike Dame (Odigos)** 30:23 Inc.
Okay, so it does still live in… but that repo is now, like, a read-only archive, so I think… yeah, that… that makes sense. Okay, so that gives me a good spot to start. That's something that I'm interested in… in helping with and shaping up.
**Tyler Yahn (Splunk)** 30:40 That'd be great.
**Mike Dame (Odigos)** 30:40 when I brought it up, I was like, yeah, you know what, it's… like, I felt like I had a good understanding of it when it was all in, or it was in Go Auto, and there was, like, the copy that was in OpenTelemetry Go, and I kind of got how it worked, but, like, just haven't paid attention, and I feel like we maybe have a little bit of a bus factor around it, too, so… Happy to join in on that, and maybe I'll send some questions offline, but now I at least have, you know, I know where to send my Claude to to help me understand it a bit more, so if he can't help me, I'll reach back out to you guys.
But cool. Thanks. So, yeah, I'll open up.
**Tyler Yahn (Splunk)** 31:14 Yeah, that's awesome, thanks for picking that up. I, like I said, fell through the cracks, so, yeah.
Okay, cool. Last up, Roy, you want to talk about Mattia's GPU device metrics PR?
**Roy Reshef (Kubex)** 31:26 Yeah, he issued that PR. It was discussed, last week, when you were away, Tyler.
History.pr, the link is in the, in the notes, of last, It is quite a massive PR.
And… Yeah, Nikola discussed it with him, too. Well… I looked at it, I did not review all of the details, but I first wanted to know how this fits in the roadmap. Of course, not a short-term roadmap.
The longer term.
We also need to be careful here. You can see I added a comment at the very bottom, a general comment.
As someone that authored an exporter that does Some of what we're trying to do here.
We need to distinguish mainly between device metrics and workload metrics, or container metrics.
And the distinction is not clear-cut, and I think it has not been… especially if you're dealing with GPU sharing, you… you have an issue here, because not all metrics that you can collect per device, you can attribute to a specific workload.
So, I mean, Mateo's not here, that's why I'm raising it. I don't know exactly what the status of this one.
I see that there are a lot of, Copilot comments and the like,
**Tyler Yahn (Splunk)** 33:03 Yeah, I don't know the status of the… I haven't been looking at it, but…
**Nikola Grcevski @ Grafana / OpenTelemetry** 33:09 Oh, wow.
**Tyler Yahn (Splunk)** 33:10 A little stale, but it's not…
**Nikola Grcevski @ Grafana / OpenTelemetry** 33:12 No, I think he's pushing PR. I mean, I saw Kaminsk fly in, in the last 2 days, for sure. I… I think it's… I think it's slowly working towards making it, solid.
My opinion is that we can land this generic support, even though it's imperfect, and then… I mean, we can add the stuff that makes it better, I don't see… I mean, it doesn't have to be perfect from the get-go.
how I can mark the feature as experimental, if you… people think that it's… it's not ready to be. Whatever, from… even the basic one still works.
Reasonably well for a number of… Scenarios, and there's no work everywhere, but, good enough to start somewhere.
**Tyler Yahn (Splunk)** 34:01 Yeah, I'm generally in favor of that approach, as long as, obviously, like.
like you're saying, Nicole, like, it supports a broad, you know, the 80% use case.
That sounds good. If the 20% use case is, like, it, bricks their machine, obviously, like, we…
**Nikola Grcevski @ Grafana / OpenTelemetry** 34:18 I don't think anybody's.
**Tyler Yahn (Splunk)** 34:19 I'm aware of that, but…
**Nikola Grcevski @ Grafana / OpenTelemetry** 34:20 Yeah.
I'd probably be wrong in some cases, that's fine, yeah.
**Tyler Yahn (Splunk)** 34:24 Yeah, like, if it's just wrong, like, that's, I think, that's just something we can iterate on, for sure, yeah.
Roy, what is your impression of… of that?
**Roy Reshef (Kubex)** 34:33 Again, I need to look more in the details, because it's a pretty massive PR, and I did not have that much time last week, since it was discussed to look at the details.
I mean, my comments was about the approach, the general approach.
and how often… I mean, there are some things that… And again, I'm just referring to the… sorry… to the NVIDIA case, because that's the one that I have experience with. Nikola also brought us… reaching it with AMD or Intel metrics, if these are available.
It's also a bit about the NVIDIA approach to observability, because they, you know, they themselves do not Make a good distinction between device metrics and workload metrics.
And especially if you're dealing with use cases of GPU sharing, which we see more and more, because GPUs are expensive.
It starts to break, and it starts to break very quick… pretty quickly, in that sense.
Hey.
**Nikola Grcevski @ Grafana / OpenTelemetry** 35:40 some of the ideas you have from that project and bring them on. This is what we'd like to do, if it's possible, from the Opusource project you have, and…
**Roy Reshef (Kubex)** 35:49 Yeah, you can, it's open source, I mean, you can do whatever you want with it.
And and I'm keeping working on it, because our… all kind of new technologies, new sharing technologies that they introduced lately, like NVFraction and stuff like this.
Not sure if you're familiar with those.
**Nikola Grcevski @ Grafana / OpenTelemetry** 36:06 -
**Tyler Yahn (Splunk)** 36:08 Well, Roy, I think it would be really helpful if you could review that PR from, like, a high level, and just look at, essentially, like, the public interface and the public… essentially the things that we can't change, since this is going to be released in a stable environment.
And then ask yourself, like, are these things that, like, if we wanted to change the underlying approach, would block us from doing that? I think that's, like, the feedback we need at this point. I think once we get something in, like Nikola was saying, like, we can get something in.
If, like, there's… like you're saying, like, if there's, like, foundationally different approaches that we need to be taking to solve this problem, then, like.
We just want to make sure we're not painting ourselves into the corner, from the start, I guess is kind of the key thing.
**Roy Reshef (Kubex)** 36:46 I understand. Yeah, I'll try to make some more time. I mean, last week was very busy, but now… As December comes, maybe things will slow down a bit.
**Tyler Yahn (Splunk)** 36:54 Yeah, absolutely.
**Roy Reshef (Kubex)** 36:56 So hopefully I'll have more time to… to dive into the details, because I didn't have time to read it. It's… it's a pretty big PR.
**Tyler Yahn (Splunk)** 37:04 Yeah, it does look big.
That's definitely an AI-assisted review for me at that point, yeah.
But yeah, I mean, I definitely… I'd love to jump into this as well, this looks cool. I'm excited about this, this looks like a great feature. Again, 2027's gonna be awesome, so, you know.
**Nikola Grcevski @ Grafana / OpenTelemetry** 37:22 Yep.
**Tyler Yahn (Splunk)** 37:25 Okay, cool. Alright, that is the last, item on the agenda. Any other topics folks had that they didn't write down and still want to discuss?
Projects they're working on, ideas they have.
Announcements.
**Rafael Roquetto** 37:40 I've been doing some reviews, on the routes harvesting.
And… I… I think if… none of this is urgent, none of this, what I'm saying, you know, requires action now, and… but it's something that got me wondering. I think… it's kind of blowing out of proportion. All different… all these different protocols are kind of… Opening files, applying… all kinds of regular expressions and whatnot.
So I'm thinking if we've come to the time Where maybe we should, for instance, for Python, we could rethink it and redo, like, some sort of lecture, where we can actually properly parse the files In a performant way and extracted routes, things like these, you know, so I have an issue already open for that.
I just wanted to kind of raise that point, because these are issues that are really easy for, like, first-time contributors to To approach, because they are somewhat self-contained.
But they got, like, perform… locations of all kinds of things. So, yeah. Alright, something that I might end up looking into.
Someone.
**Tyler Yahn (Splunk)** 38:55 That's a great suggestion. Like you're saying, like, easy to add, but if we don't have the foundation with, like, proper lexing and that kind of thing, like you're talking about, like, I think that's… it's setting us up for… for a unscalable solution there. So yeah, that sounds good.
Rafael, do you want to add that to the 1.2 milestone? Just so we try to not lose that? Yeah.
**Rafael Roquetto** 39:14 Yeah, yeah.
**Tyler Yahn (Splunk)** 39:18 Cool, yeah, good point.
Okay, well, if there's nothing else from folks, we can end the meeting early here. It's great seeing you all. Nikola, have a good rest of the year. To other folks, maybe if they don't see you as well, have a good rest of the year. But, yeah.
Otherwise, I will see you all in a week's time.
**Nikola Grcevski @ Grafana / OpenTelemetry** 39:42 Yeah, thank you.
See you in January.
**Stephen Lang (Raintank, Inc. – Grafana Labs)** 39:44 I…
**Giuseppe Ognibene (Coralogix)** 39:45 Market.
