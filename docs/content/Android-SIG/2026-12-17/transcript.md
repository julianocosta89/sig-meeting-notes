SIG: Android SIG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Jason Plumb (Splunk Inc.)** 03:11 Good morning, everyone.
**Vishwan aranha** 03:14 Morning.
**Marius Constantin** 03:16 Morning, Jason.
**Jason Plumb (Splunk Inc.)** 03:24 I've put a link to the doc in the chat. If anybody has agenda items they would like to add, this would be a good time to do that.
We'll give it another minute or two, Cesar has the first item on here, and he's not joined yet, so…
**Cesar Munoz** 04:28 Hello!
**Jason Plumb (Splunk Inc.)** 04:31 Alright, Cesar.
So we will not be meeting the next two weeks, so this technically is the last one of 2026.
I just put a clarifying statement up there, just so that we're all on the same page.
Yeah, OpenTelemetry is basically just doing a two-week… Two-week pause at the end of the year.
So people can enjoy their holidays.
I don't imagine the pull request will stop, but… you know.
It's fine.
**Cesar Munoz** 05:22 Yeah, but probably reviews stop. I mean, in the meantime, that's definitely gonna happen.
**Jason Plumb (Splunk Inc.)** 05:27 It'll definitely slow down, at least, yeah.
**Cesar Munoz** 05:30 Which is fine. I was also gonna mention that I'm gonna be off… For the next… Two weeks.
and a half, I think.
So…
**Jason Plumb (Splunk Inc.)** 05:42 Yeah.
**Cesar Munoz** 05:42 Yeah, it's great that there won't be any meetings either.
**Jason Plumb (Splunk Inc.)** 05:46 Yeah, same after Friday, I'm not gonna pay much attention to this for a while, for a couple weeks.
But I'll be back in the new year.
**Cesar Munoz** 05:59 Nice.
**Jason Plumb (Splunk Inc.)** 06:02 Okay, so let's start with Cesar's stack here.
Which I think… have I provided any feedback on this? I don't think I have.
Maybe on the first one.
**Cesar Munoz** 06:17 Not that I'm aware of.
It's more of a… By the way, because it already has a couple of approvals.
**Jason Plumb (Splunk Inc.)** 06:23 Yeah.
**Cesar Munoz** 06:24 Thanks, too.
**Jason Plumb (Splunk Inc.)** 06:27 Oh, yeah, this… so I… Okay, now I'm remembering this. So, like, this is the way with which we can generate the docs.
For each instrumentation.
**Cesar Munoz** 06:39 Yeah, well… It's… yes, but…
**Jason Plumb (Splunk Inc.)** 06:44 Yeah.
**Cesar Munoz** 06:44 The thing is, Docs sounds like a… I don't know, Docs, to me, sounds like a Markdown file or something.
But what we will be generating with this is a YAML file, which is similar to the one that I think they generate in the upstream instrumentation repo.
**Jason Plumb (Splunk Inc.)** 07:02 That's right, yeah. But from that, from the YAML file, we should be able to generate the… telemetry portion… of the READMEMD Markdown That contains the instrumentation bits.
Yeah, that's older.
**Cesar Munoz** 07:16 So, that's not part of this.
stack. It's on the YAML.
**Jason Plumb (Splunk Inc.)** 07:20 Which is fine, yeah, I mean, one step at a time.
Yeah, this is cool. I was… I think when I… I don't know that I gave it a real review, but I did… I did look at this.
I was a little surprised at some of the size, but it is what it is. So, basically the way that it works, right, is you spin up some tests, and you run… The test through them, and then we can sense what telemetry was generated, is that right?
**Cesar Munoz** 07:45 Yeah, there are some tests. I mean, this… This is not the default, and it's supposed to only run during a release.
So, there is a flag.
That… Makes the tests essentially generate this, reports.
YAML file.
And… if I remember correctly, it's done by, by a, a, a, Exporter or something that collects the, the data, and then just tries to gather what are the… attributes.
and puts it in a XAML file.
And then it merges everything into a single YAML file per instrumentation.
With… without duplications, and… But it's… it's not always running.
I figured to put… I mean, we could enable it for every PR, Check, but then it would probably… it will essentially break, because it's… it's like, it generates these files, or changes them, then it will update PRs, and I don't think that makes much sense, so… Ideally, this will be something that only runs on a release.
**Jason Plumb (Splunk Inc.)** 09:04 Yeah, and I mean, 99% of the time, they won't change. Once they're generated, you know, most of the time that it runs, there won't be a difference.
Yeah. We could… we could consider doing it nightly, or weekly.
Just depending.
And manually, of course, so, like, if… If the… is the… If it's run during the release process, these metadata files, they still live in the source tree, right?
**Cesar Munoz** 09:32 Yes.
In the, in the, in the… they're tract. That's what I mean.
**Jason Plumb (Splunk Inc.)** 09:36 When there's… when there's changes, does it generate a PR?
**Cesar Munoz** 09:40 No, it's… well, the way I put it right now.
if I remember correctly, is that it's generated in the, release preparation PR, you know?
**Jason Plumb (Splunk Inc.)** 09:53 Cool. Yeah, yeah, that's great.
I think that's… I think that's lovely. And if you have… you have approvals, I think this is fine to go ahead. I appreciate you talking it through a little bit. No, this is really nice to have.
Do you think there's any… do you think there's any gaps in what's being captured?
**Cesar Munoz** 10:14 There was one gap.
I think Ben… notice in one of these PRs.
Because the tests didn't… didn't have… that's the thing, the tests have to be… Quite thorough.
Because we get the data from what the tests actually generate, so…
**Jason Plumb (Splunk Inc.)** 10:33 Totally, yeah.
**Cesar Munoz** 10:36 And… At the end of the stack, essentially, what will be there Is the overall system.
and then I think one or two modules.
migrated into the system. But then… I'll have to create follow-up PRs to onboard the rest of instrumentation modules.
**Jason Plumb (Splunk Inc.)** 11:02 Cool. Yeah, this sounds like a great… Step forward to me.
Love it.
Nice. Anyone else have an opinion, or want to ask questions, or be a dissenting voice? Now's a good time.
**Jamie Lynch** 11:19 I'll just say it looks good. I've not had a chance to review it, but yeah, I think it's really cool having a feature like this.
**Cesar Munoz** 11:29 Awesome.
Thank you.
Yeah, and I mean, it's… this is an internal tool, so we can always… Break it later, if needed.
**Jason Plumb (Splunk Inc.)** 11:39 Yeah, the question I was… it's always in the back of my mind, but the question I might have asked is, is the… is the maintenance burden of what's contained in here, and the addition of, like, Gradle code and stuff, and build jobs, is that more… Is that more to maintain long-term than just editing and maintaining the YAML metadata files themselves by hand?
But I think that's not a great question, because you can also just… it's prone to human error, and if we just do some refactoring, then the YAML doesn't necessarily reflect it, we get, you know, a disconnect there, so… I think this is good.
**Cesar Munoz** 12:18 My goal is that the overall system It's, like, the… the… Kind of, like, the core of the… it's, like, added to the core of the testing.
The test suite.
So that all we need to do in the future is just add tests.
That use this mechanism, and then we forget about the rest.
So really, the maintenance is the tests.
**Jason Plumb (Splunk Inc.)** 12:46 Yep.
Cool.
Okay, if there's nothing left on that topic, let's move on to the next one.
Which has a lot of names on it. Okay, Robert Ben Vishwan.
**Vishwan aranha** 13:12 It's basically from Grafana. So, Robert, one of the engineers on our team, couldn't make it, so he asked me and Ben to take charge of this topic. So, He just wanted your take on whether CPU and memory readings are still useful when the app isn't generating spans or logs. So, based on that, he created two PRs.
And he wanted to ask your opinion on that.
**Ben Joseph** 13:39 I think there is some history surrounding this, in… You know, this was raised in a ticket that was opened in 25, I guess.
That's the reference one, and I think some previous discussion, I think, like, we were not really open to this idea, so… I don't know what details changed, I think this… Limits it to, life cycle spans.
So it's… it's not… And it's opt-in, so it's not spamming, and it's not noise. If somebody is interested, they can opt-in.
And, we hope it's not too much, additional instrumentation code that… Like, you know, seeing whether it's valuable versus, like.
A lot of additional code to maintain.
**Jason Plumb (Splunk Inc.)** 14:38 Yeah, this initial PR is a little bit big. It would be nice if it were broken down maybe a little bit. You know, we have this kind of litmus test of 500 lines, and I know that's not always possible, but this is nearly 3 times that.
So that would help in getting reviews on this, if there's a way to trim this down, and maybe stage it as a few, a few commits? I think Hanson's not on the call, is that right?
I'm pretty sure that he…
**Jamie Lynch** 15:04 Yeah, he's not. He'd probably… I can probably speak for what I would say, but, yeah, I'm… I'm not convinced that this will actually get useful information for a user, as it could be super noisy, like, just reading, like, CPU usage, like.
That can be affected by, like.
Other processes, so, like, other apps on the device, but… Yeah, I think I'd be open to something like this, particularly if it's opt-in.
**Cesar Munoz** 15:44 I think if it's opting, it's… Yeah.
**Vishwan aranha** 15:47 So I wouldn't use, like, one CPU reading to explain, like, a slow frame either, like, would you see more value in showing, like, how the app's memory changes over time?
**Jamie Lynch** 15:58 I guess it could be useful to, like, see if memory's continuously going up and up and up.
Because that would indicate a leak.
**Marius Constantin** 16:10 Pike?
I can add one thing on top of that, if you don't mind.
Because it's a topic I was looking into a lot recently.
It helps to see the memory pattern.
But in the same time, what would be nice, I don't know if you have it here, I didn't check.
is to see the CPU pattern also, but also the garbage collector, sometimes it helps pattern.
Because this way, you figure out if the memory is going up, but maybe you are allocating too much, so that's not actually a memory leak.
So, if the garbage collector is always fluctuating, and it's working too much, that means it's more like allocation than memory leak. So, all these signals need to be correlated together, so I see it more like value to see a pattern, and having signals correlating than only just a value somewhere.
**Vishwan aranha** 16:59 So Robert's proposal… Robert's proposal, like, it does track the app CPU usage over time, it doesn't, like, track garbage collection, so I wanted to wonder, like, would you want to see, like, how often garbage collection runs, or, like, how long it pauses the app?
**Marius Constantin** 17:19 I mean, for me, it's valuable, I don't know what you think.
**Jason Plumb (Splunk Inc.)** 17:22 I mean, yeah, I think GC events may be combined with this, but probably a separate PR, a separate signal, I kind of see that as a different… you know, it helps to paint a fuller picture to have both CPU and GC together.
But certainly, I wouldn't want to, like, require it or include it in this PR. I think there's definitely room for, GC events, especially if you can threshold those, like, okay, give me every GC event above 250 milliseconds, you know?
Or… and then, like, somebody's gonna need that throttled as well, like, oh, I don't want every GC, if it's really frequent.
**Cesar Munoz** 18:02 And you want to have a question. Yeah.
Is the data… Is the ad… our Android… SDK APIs. Do they allow us to get This information per application.
**Marius Constantin** 18:19 Yeah, I think you can. I think you can use the histogram. Don't remember exactly where, but you have process somewhere in the debug or something. I don't know if you can use it in prod. You need to figure out, to research more. No, you can get the histogram, for sure, because I did it once for the GC.
So you can get exactly what Jason was saying, like, not every time, but every time, like, the histogram, whenever the GC was called, like, accumulation of the events for that period of time.
**Cesar Munoz** 18:49 Got it. Because… I'm asking, the last time I checked this.
I think there was a way to get the… CPU… information, but it was kind of hacky, like, you had to see some Linux file… And then Google blocked that.
And then… there was kind of, like, a way to get some information. I don't know if it was about CPU or memory, but then it was, like, the… Overall device information, so… In a way, I remember seeing, or hearing some, I guess that… the… the… Critics to that… to that approach would be, like.
Yeah, probably users can see how the device memory, it's going… it's… it's… or the CPU for the device.
It's… it's… it's been handled, I guess, but doesn't… that doesn't tell me anything about my app.
Maybe the device is just a very old device, and then it looks like it's… Throttling, but it's not because of my app, or… at some point, it kind of sounded like the information that we could gather legally from the SDK, if you will.
Was not that useful, but I haven't checked.
Recently, that was a long time ago.
**Marius Constantin** 20:15 I think you can do that. I think we have it in our SDadog, but I don't remember exactly how we do it, but you can read… you need to access the Linux file, I think, for sure, somehow.
But it's related with your process, so it's not… right now, you can have your own process information into that. And I think Google also provides something like Profiling Manager or something like that.
Where you can actually dump memory, well, you can dump memory records or everything like that. I think you have the ways to actually get the specific memory for your process, and not overall. I know what you're saying, it's like, I think there's ways, I don't… I'm not refreshed recently.
I don't know exactly what's, but I know there's possible to get those.
**Cesar Munoz** 21:05 Okay, sounds good.
then, yeah, I think I will… I will be up for a thing like… like this.
opting… As is proposed, then.
**Jason Plumb (Splunk Inc.)** 21:19 Yeah, who… who put the block on it?
**Ben Joseph** 21:24 to me.
**Jason Plumb (Splunk Inc.)** 21:25 Okay, that's cool.
Have we reviewed these to see if they align with the semantic conventions?
**Ben Joseph** 21:35 The… these are already existing ones, I think, at least some of them. I think I have also made a note of that in a previous review.
**Jason Plumb (Splunk Inc.)** 21:45 Okay, I would just want to make sure that we're not inventing new names for things that already exist.
**Vishwan aranha** 21:50 Yeah.
I know that Robert wanted feedback on that, too, like, should app.virals and the new attribute names go through, like, the semantic conventions group first, or not?
**Jason Plumb (Splunk Inc.)** 22:01 I don't think it needs to. These are important to maybe make sure that we're aligned across the client semantic conventions, but no, especially if they exist.
But as far as vitals go, that's something that is actively being worked on.
In the client semantic conventions.
**Marius Constantin** 22:19 Actually, I have a question for you guys here. Do you think Vital is a good way to send this data, or you should use a metric? Usually in OpenTelemetry, what do you use to send this?
recurrent information, like, every n seconds, you send an update on that.
You use Vitals for that, or you use metrics in OpenTelemetry?
**Cesar Munoz** 22:46 It sounds like a metric.
**Marius Constantin** 22:48 Yeah, for me.
**Cesar Munoz** 22:49 But… and… in, OpenTelemetry client side, usually metrics are not… A popular signal.
Mostly because we cannot correlate those two sessions, I think.
**Marius Constantin** 23:10 I see it.
**Jason Plumb (Splunk Inc.)** 23:11 It's also because they're… they tend to be really high cardinality.
**Marius Constantin** 23:16 Yep.
**Jason Plumb (Splunk Inc.)** 23:18 And we haven't yet kind of collectively come up with a good way of having, like, session-specific metrics that… are… exist outside of this cardinality space. You know, if every unique device ID is reporting metrics, then you got a million dimensions on CPU, right?
**Marius Constantin** 23:39 I thought about this topic, and I think if you want to solve the cardinality, maybe you should send it by application ID. I don't know if this term exists in OpenTelemetry, I didn't check, but you want to see the metric for this application in time, or version, application, proof version, then you lower the cardinality, because you want to see how it behaves on your app.
Long-term,
**Jason Plumb (Splunk Inc.)** 24:01 Sure, but I wanted to also… that's why I wrote this line here, is because I also think it's important for us to remember that there's kind of… there's two different… use… usage scenarios at play here, and one is for developers that are looking to track you know, frame-by-frame app performance, CPU memory usage, like, efficient, like, time, like, snappiness, you know. And the other part of it is, like, understanding a user journey through a complex application.
And how long is the user waiting on the login screen before they hit submit? Or are they doing frustration clicks? Or are they scrolling back and forth because the UI isn't clear? Like, those kind of, like.
Usability concerns.
Are kind of the original I want to say goal for a lot of this, but certainly there's room to improve the developer side of things as well.
But metrics have just really been a challenge, if you want to associate those with a specific session. And right now, everything's been kind of more session-focused and not, like, analytics… like, app analytics is not really what we're doing.
**Marius Constantin** 25:09 I guess you guys have the same problems as us, the way you see it.
**Jason Plumb (Splunk Inc.)** 25:12 I think so.
**Marius Constantin** 25:13 Because, that's the thing, is, like, you have to address two things here. It's like debugging, it's like, how is my application version performing in the world right now, in terms of memory and everything? And then, this is what you want to track with a metric, but what you want to track with a vital, maybe something, is, like, what… what's the problem with my user, with this session, with this thing?
And then I want to go through it. And with a metric, you cannot focus on that, because it's not, yeah, I see.
**Jason Plumb (Splunk Inc.)** 25:42 Yep.
So, currently, we don't have… we do support the metrics subsystem of OpenTelemetry. It is possible to create meters and emit metrics.
they're not turned on by default, and none of the instrumentation currently is generating metrics because of the cardinality problem. But a user could, an application developer could leverage OpenTelemetry… leverage this Android SDK to create metrics. You can do that.
**Marius Constantin** 26:08 Okay.
**Jason Plumb (Splunk Inc.)** 26:11 Cool, so I… yeah, I think this is worth continuing a review on, though. So the approach right now, as described in this README is to slap… Those attributes that we saw earlier onto… spans and logs, right? So when we emit an event, it's gonna have some additional fields on it, some additional attributes on it, that will indicate the CPU at the time the event was generated, will indicate whatever these other ones are.
utilization, use time, available time, and memory.
So memory could also be a good split point for this big PR. Like, I don't know how much code there is to do that, but maybe that's a good way to kind of shrink this down. Like, do just memory first, and then add CPU second, or flip that around.
And I can leave that feedback here as well, but it'd be cool to maybe not have to review something this size, but… I'm open to this, I think it's an interesting thing, especially opt-in. I think the concerns that everyone has voiced about the data potentially being misleading, you know, I think having it is probably better than not having it, and you might still see some patterns, like.
Every time we get this crash, the memory is at, like, 100%, or, you know, like, there might be some patterns to still derive from that.
**Cesar Munoz** 27:30 Yeah, sounds good.
**Jason Plumb (Splunk Inc.)** 27:35 Cool, so are you all okay on giving that some more review? I think… We can do that, but I think my review initially is, just at first glance is, it's a little big, can we, can we whittle it?
**Vishwan aranha** 27:45 That's one of the concerns we raise with them as well, so definitely splitting memory and CPU makes sense, so feel free to leave any comments on the PRs, and anything you guys come across, and that'll be helpful for the feedback.
**Jason Plumb (Splunk Inc.)** 28:01 Okay, that sounds good.
**Ben Joseph** 28:02 Would a stacked PR work?
**Jason Plumb (Splunk Inc.)** 28:06 So, Robert would not be able to do it.
**Ben Joseph** 28:08 Oh, yeah, okay, makes sense.
**Jason Plumb (Splunk Inc.)** 28:10 But, like, one of you could on his behalf, maybe, if you think that's better. I don't necessarily need it, but I think they're.
**Ben Joseph** 28:16 Okay.
**Jason Plumb (Splunk Inc.)** 28:17 They're kinda nice.
**Ben Joseph** 28:19 Understood, yeah.
**Jason Plumb (Splunk Inc.)** 28:21 I had a set of PRs, like, there were 4, I think, that I did around the build stuff that I ended up not doing as a stack, just because they weren't that intertwined. I think I only had one rebase, and it was small, so… The stack is nice, though, like, like, Cesar's stack was, like, that's pretty clean, like, I like.
**Ben Joseph** 28:39 Yeah.
**Jason Plumb (Splunk Inc.)** 28:39 blue. Yeah.
**Ben Joseph** 28:40 Yeah.
**Cesar Munoz** 28:41 It's probably a different conversation, but I'm wondering why we don't allow anybody to create stacks.
Maybe it's an OpenTelemetry…
**Ben Joseph** 28:51 To push the fork.
**Jason Plumb (Splunk Inc.)** 28:54 Yeah, I'll tell you why. It's because it requires them to create a branch in the repo, because it doesn't work across forks, and we don't want randoms creating branches, because that'll just fill up… this'll just fill up with branches.
**Cesar Munoz** 29:07 Oh, okay.
I thought, okay, I saw that it didn't work across forks, but I didn't know it was, like, a GitHub limitation. I thought it was, like, a policy, you know? Okay, so…
**Jason Plumb (Splunk Inc.)** 29:19 Yeah, and I mean, honestly, we will need to revisit this, because, like, we're just… we're starting to get… Stale branches now, and it becomes a maintenance nightmare over time.
**Ben Joseph** 29:30 Can we have auto-delete? Is that set up?
Bonsai moved.
**Jason Plumb (Splunk Inc.)** 29:35 I… I'm not sure. Let's…
**Ben Joseph** 29:38 At least that's something we can do.
**Cesar Munoz** 29:41 Yeah, I will… I would like that, too.
**Jason Plumb (Splunk Inc.)** 29:43 I think it's a… is it a PR setting?
I think it's worth looking at, but there should be, like, delete… delete branches on PR merge, right?
**Ben Joseph** 29:52 Yeah, yeah.
**Cesar Munoz** 29:53 Yeah.
**Jason Plumb (Splunk Inc.)** 29:54 I've set that up a hundred times in other projects, here.
**Ben Joseph** 30:01 The last option, yeah.
**Jason Plumb (Splunk Inc.)** 30:02 This one.
Okay, so I need to be careful about clicking this, because I do want to turn this on.
But we have to be careful with, our release branches when we do a patch.
So if we… if we merge a… if we merge a PR… from a… patch branch, we don't want it deleted when that PR merges, so I don't know if this… I have to think more about it, and also some of these settings can be overridden by Terraform.
Which is how many of these repos are set up these days, so we have to be careful that we don't set something that, on a reinstall with Terraform, would not be set up, if that makes sense.
**Cesar Munoz** 30:45 Yeah. Also, the… for the release branches, concern… I think there was a way that you could… Maybe if we mark these as protected branches, they won't get deleted. I don't know if that's the case already.
**Jason Plumb (Splunk Inc.)** 31:02 It should be. Yeah, they should be protected branches.
Yeah, these two.
But, okay.
**Ben Joseph** 31:12 But I think the protection rules also needs to be specific, I think. It's generally that there's no push to these protected branches directly, as in… not sure if they cover, deletion.
**Jason Plumb (Splunk Inc.)** 31:26 That's right, it's within the rule set, yeah, all those things are specified. But yeah, we'd have to be thorough and go and check all those, but… Yeah.
Okay, I think let's go back and give Marius a chance to talk about this one.
**Marius Constantin** 31:59 Yeah, oh, sorry, it's been a while. I know I promised something at some point, and yeah, you know how it is. Things are going backwards.
Awesome, I finally had a chance to look at what I wanted to do, and my plan is, actually, I wanted to align with you a bit.
My plan is actually to provide one experimental module, instrumentation experimental module, like we discussed, and I want to focus only on one vital, which will be TTID, time to initial display, with the cold and warm start attributes for each, for, I mean, for TTID.
I'm working on it, probably… after New Year's Eve, I will have something in an SIG.
And, wanted to align with you with the plan, and also with the fact that I'm going to send this as a vital. I just had a confirmation, before, because I wanted to ask you, like, do you want to send this as a vital? And I checked… I think browser SDK… browser… OpenTelemetry SDK is doing this for vitals.
sending these attributes as vitals, and I see that you have one vital event, and you use key attributes, key… the attributes as event names, as the way they approach. So I'm going to share something more, like, to actually… align on this, format.
**Jason Plumb (Splunk Inc.)** 33:24 Yeah.
**Marius Constantin** 33:25 Do you…
**Jason Plumb (Splunk Inc.)** 33:26 Do you have an issue open for this yet?
**Marius Constantin** 33:28 No, no, I don't have.
**Jason Plumb (Splunk Inc.)** 33:30 Okay, if you want to, I think an issue would be a good place to sort of outline if you want to, and we can then talk about it, like, in that issue, so that we have a record of that, if it's important to you, like, to do that.
**Marius Constantin** 33:41 I think…
**Jason Plumb (Splunk Inc.)** 33:42 frequency.
**Marius Constantin** 33:43 I would like to align with you on that, for example, on the format, like, we're using for these events, like, how do we send it. I think I know how you send it for browser, and we should be aligned.
And, my team was saying to me that, yeah, usually it's a vital event, like, mobile app launch, and then inside you say… you send all these TTID, TTFD, as key attributes for this vital event. This is what I've seen in browser. But I will open an issue for you, and actually we discuss on that.
Cool. I think I should open the issue with all the plan I have. That would be too much. We'll discuss this.
**Jason Plumb (Splunk Inc.)** 34:22 Sure. No, no, you can keep it brief, and then we can just expand on it and do, like, a, you know, iterative process, if you think that'll help. Yeah, I mean, using attributes for this stuff is a natural way of conveying it, unless there's, like, a lot of detailed structure.
But for now, in OpenTelemetry, the conventions have largely been to put the meaningful data into attributes and not in the event body.
With the event body mostly being reserved for bridging systems, so if you have something that's natively generating events, like Web Vitals, for example, I think they might be using the body, or they have the ability to use the body in a way that we're not probably gonna do elsewhere.
**Marius Constantin** 35:03 Okay, yeah, because for me, it was a bit weird. At first, I was saying, like, okay, should I use the vital event, because it's an event name, so for me it's a different event, but then I figure out, like, okay, you want to use the attributes. But yeah, it's, for me, it's just an alignment thing, it's like, I think… I think it's going to be ready very soon.
I really think it's going to bring value, because we studied a lot this TTID topic.
And I'm actually borrowing it from the SDK we built.
And I'm really interested in what you think.
Bodies, so… If it's a value or not.
**Vishwan aranha** 35:41 For the first version, are you aiming to match Android's TDID, or a measure when the splash screen clears?
**Marius Constantin** 35:47 I'm matching one-to-one TTID from Android, from Datadog Android TTID, the way we discovered it in Android.
**Vishwan aranha** 35:56 When you open that issue, could you also tag me? I've been testing Startup 2, and I'm curious how you're handling this flash screen, so that'd be great.
**Marius Constantin** 36:04 Yeah, but in the issue, I'm not going to discuss the way I measure it. I just want to discuss the payload. So, I think it's better when I open the stacked PRs.
We can discuss over… over those, if you don't mind.
**Vishwan aranha** 36:17 Sounds good.
**Jason Plumb (Splunk Inc.)** 36:18 And please, please link to these as well. There are two existing issues that are kind of around this topic, like one going back a year and a half.
To 2025, talking about first-draw instrumentation, which is… basically the same thing. Someone took a stab at it, but didn't finish it, it looks like, and then… The question was about an attribute as… in terms of, like, a flag, but this is more of a semantic… like, we could probably just close this one, this is more of a semantic convention thing.
**Marius Constantin** 36:46 Yeah, because the TDID that I'm going to send is going to have a specific… so there's going to be an event name in the attribute, and then there's going to be another attribute called type, which is going to be, like, warm, cold.
For now, and values for that. So, I think it's going to cover that too, yeah.
**Jason Plumb (Splunk Inc.)** 37:04 Cool, yeah, I think that'd be a great start. And then if we move those into the semantic conventions repo, eventually, you know, this is the way this is shaping up so far. I clicked on browser just to look at the events that they're generating to see if there's any sort of, like.
I don't see TID… I should just look in this repo to see if they have anything else with TTID.
**Marius Constantin** 37:23 when I mentioned about semantics on browser, I was mentioning, like, how do they send vitals? I don't think they sent any TTID. Right.
**Jason Plumb (Splunk Inc.)** 37:30 Right, but we'll see. I know that, Jared's been doing some work on vitals, yeah.
So, like, here's an event, right? They have… we don't see it in context here, but… you know, this is definitely mapping stuff over from Vitals. They have some prior art there.
**Marius Constantin** 37:47 So this is what I did in my research. I actually took browser the.
**Jason Plumb (Splunk Inc.)** 37:50 Cool.
**Marius Constantin** 37:50 And actually follow up on that.
**Jason Plumb (Splunk Inc.)** 37:53 Okay.
**Marius Constantin** 37:54 Yeah, so… I think… I think, I think it's going… it's not very intrusive, it's actually really… I really like it, the way they… the team did it, and I follow exactly what they did. It's not very intrusive, it's just, like, following the life cycle of your process, in a way.
**Jason Plumb (Splunk Inc.)** 38:12 Cool, yeah, I mean, this is something that comes up, like, every so often, so having… having one that we generate that people like and we agree on is… would be lovely, because I think we don't have it yet.
**Marius Constantin** 38:21 Yeah, yeah, and I think you have all the infrastructure already ready, a way to add an instrumentation module, everything is plugged in, you have all the things inside, so it's.
**Jason Plumb (Splunk Inc.)** 38:31 Yep.
**Marius Constantin** 38:32 It's easy to build.
**Jason Plumb (Splunk Inc.)** 38:34 I think so, yeah, I hope so, yeah. We've been working a lot on it, so… Yeah, I don't… I don't know if we have a how-to guide about, like.
I think we do have some notes about writing instrumentation, but I don't know if we have a full doc.
**Marius Constantin** 38:52 You know what? Right now, I just went over with ChatGBT, or something like that.
**Jason Plumb (Splunk Inc.)** 38:58 Yeah.
**Marius Constantin** 38:58 on top, and it literally found everything, so I don't think it needs more. I think… I think it's enough these days. It just looks at your sample app, and it's.
**Jason Plumb (Splunk Inc.)** 39:11 Oh, here, look, we have one! Oh my gosh.
**Marius Constantin** 39:14 Holy! Yeah.
**Jason Plumb (Splunk Inc.)** 39:15 There you go.
**Marius Constantin** 39:16 Is it up to date, maybe?
**Jason Plumb (Splunk Inc.)** 39:18 Mmm… probably…
**Cesar Munoz** 39:21 That's really…
**Jason Plumb (Splunk Inc.)** 39:23 Cool.
**Marius Constantin** 39:24 I think the way you should deliver documentation these days is just, like, maintaining your sample app.
I think that's…
**Jason Plumb (Splunk Inc.)** 39:31 Yeah, I mean…
**Marius Constantin** 39:32 Go to all the time.
**Jason Plumb (Splunk Inc.)** 39:34 Yeah.
Especially since this repo is kind of developer-centric, that also seems like a reasonable approach.
**Marius Constantin** 39:42 Yep.
Yeah, that's the thing I want to share.
**Jason Plumb (Splunk Inc.)** 39:46 Okay.
**Cesar Munoz** 39:48 Thank you.
**Marius Constantin** 39:50 No worries.
**Ben Joseph** 39:50 Yeah, I, I think, SwiftSIG also, like, did some iOS, type to first row instrumentation recently. I don't know if you want to compare.
any implementation there. Think some… like, semantic conventions. I… I don't know what they… I don't recall exactly what was used, but maybe worth taking a look.
**Jason Plumb (Splunk Inc.)** 40:15 Do you… you don't have a link to it or anything right now?
**Ben Joseph** 40:18 I just posted it in the, Zoom chat.
**Jason Plumb (Splunk Inc.)** 40:21 Okay.
Cool, I'm just gonna put it into the doc so it's easier to find after the fact.
**Marius Constantin** 40:32 Hmm.
First draw. Yeah, it's… Yeah.
Sounds?
**Cesar Munoz** 40:38 I will… I agree with Ben, I just would like to mention that I think the first time that this was attempted.
The idea was to create a shared Convention that will work across all types of platforms.
And I think that's where it failed, because it was very difficult to… Align all of the platforms in every single detail.
So, like, I think we should align as much as possible, but… Probably at the beginning.
Probably we should find what works best for Android, and then kind of work backwards from there to the semantic conventions, in a way.
If it makes sense.
**Marius Constantin** 41:24 I totally agree, and I'm telling this because we kind of went through that also, and you can't align. There are different systems. So if you want to go from the perspective that, let's invent a rule that works for all, it's not going to work.
So, you can agree on the semantics, like, how do you send it, what's the event name, what's the cold worm, what means cold and warm in iOS and Android, because it can mean different things.
And then… And then, just fix on your system, and try to solve it for your system.
That's… that's,
**Jason Plumb (Splunk Inc.)** 42:02 I think we're all aligned on that, and that's part of the reason why this exists, and why this was pulled out of the main semantic conventions, is because we want to be able to have different… different categories here, and so, like, we do have browser already. There will be Android sitting next to this.
And I don't know that we have Swift stuff in here yet, but that's… that's the intent. So, do it platform-specific first, and if you see this… if we start to see patterns there, and we're like.
We're doing the same thing across all three platforms, let's consolidate where it makes sense, but a lot of times it won't make sense.
**Marius Constantin** 42:34 Yeah, I mean, even the warm, cold, term?
Right now, it doesn't make the same sense in… I mean, it doesn't mean the same in Android and iOS. It has a different way of starting the process than Android.
Completely different.
**Jason Plumb (Splunk Inc.)** 42:52 Totally.
Yep.
Cool. Well, I was thinking about… we ran out of official topics, so we could continue talking about… some of the 2.0 stuff, or we could say… let's punt until next year, and then we'll talk about it when we come back, which is probably, I mean, realist… a little more realistic, I assume, to just do that.
Talk about it next year.
**Cesar Munoz** 43:23 Yeah, I just think that whatever we talk right now, we're probably gonna forget by the time we come back.
**Jason Plumb (Splunk Inc.)** 43:29 I know, it's totally true.
I didn't remember if I closed, yeah, so I think… you know, I had these… I outlined this kind of process, and we got these 4 PRs in.
But basically, I think… sometime next year, and so I think we need to release 2.0 next… in the first quarter. So, January, February, March.
would be great. Sometime in January, February, or March, we will need to, decide that we're actually starting to owe.
And we will cut this release1.x branch.
And then all of the new braking features can be committed to main, and we will not release from main until we're ready to release 2.0.
So that's kind of our deciding point, if that makes sense to other maintainers.
**Cesar Munoz** 44:22 Yeah, that sounds good to me. I think that was… that's what I think Hanson mentioned.
Of having this… Wandereau, branch.
Yeah. And then 2.0 will be main. I think that sounds cool.
**Jason Plumb (Splunk Inc.)** 44:34 Yeah.
**Jamie Lynch** 44:35 Sounds good.
**Jason Plumb (Splunk Inc.)** 44:36 Okay.
Okay, thanks, y'all.
Well, I think that's… probably it for today, then.
Forgot I had my Santa hat over here.
I'm ready.
**Marius Constantin** 44:54 I liked your, career cap.
**Jason Plumb (Splunk Inc.)** 44:57 Thanks.
But now it's holiday. Now it's festive. Well, have a great New Year, everyone!
**Cesar Munoz** 45:06 Dude.
**Jason Plumb (Splunk Inc.)** 45:06 Whoa.
**Cesar Munoz** 45:07 Merry Christmas, too. Happy New Year.
**Vishwan aranha** 45:09 Christmas and happy holidays, too.
**Marius Constantin** 45:11 Bye. Bye.
**Cesar Munoz** 45:12 I…
**Yash Raghubanshi** 45:14 Bye, bye.
