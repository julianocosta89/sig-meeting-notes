SIG: Injector SIG
Date: 2026-12-10
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Diego Hurtado (Dash0)** 00:57 Hello, everybody.
**Bastian Krol (Dash0)** 00:59 Hello?
**Diego Hurtado (Dash0)** 01:01 Hey, let's do…
**Bastian Krol (Dash0)** 01:03 How are you?
**Diego Hurtado (Dash0)** 01:04 Possibly.
They were saying?
**Bastian Krol (Dash0)** 01:10 I just said, how are you? I didn't expect it.
**Diego Hurtado (Dash0)** 01:12 Oh, I am, how I am.
**Bastian Krol (Dash0)** 01:15 Yeah.
**Diego Hurtado (Dash0)** 01:15 Well, that's a… I don't know how thorough you want me to be with this answer.
**Bastian Krol (Dash0)** 01:21 Yeah, VBF half an hour, so…
**Diego Hurtado (Dash0)** 01:24 Yeah, fine is enough.
**Bastian Krol (Dash0)** 01:26 Yeah, fine is good. I'll take 5.
**Diego Hurtado (Dash0)** 01:28 All right. What about you?
**Bastian Krol (Dash0)** 01:32 Bye!
**Diego Hurtado (Dash0)** 01:33 Great, I love fun.
**Bastian Krol (Dash0)** 01:34 What did you expect?
**Diego Hurtado (Dash0)** 01:36 I was expecting extraordinary, but… I'm fine.
**Bastian Krol (Dash0)** 01:39 No, I think it's more medium… medium fine.
**Diego Hurtado (Dash0)** 01:43 Hmm.
Bye-bye.
Hey, Jacob, you want to show us your sweater? I've never seen that one.
Wow, look at you.
**Bastian Krol (Dash0)** 02:01 Jesus!
**Jacob** 02:02 I know. This is… this is from, KubeCon, North America. They might have a few left, if you ask Reece.
Should I be able to send you one.
**Diego Hurtado (Dash0)** 02:11 Wow.
**Jacob** 02:11 It's very comfortable for this Boston weather.
**Diego Hurtado (Dash0)** 02:15 Do you… do you… there, wear that outside, don't you worry that you'll find someone who'll jump on you, review my PR, or merge something.
**Jacob** 02:25 You know… In York, I would say no. In Boston, the odds feel a lot more likely that I will run into somebody that will say that, because David lives in Boston as well, so…
**Diego Hurtado (Dash0)** 02:38 No.
**Jacob** 02:39 I feel like it's.
**Diego Hurtado (Dash0)** 02:40 Careful.
**Jacob** 02:40 possible.
Who cares?
**Diego Hurtado (Dash0)** 02:42 Beautiful.
**Jacob** 02:43 Yeah.
**Bastian Krol (Dash0)** 02:52 Okay, I see we are entirely out of agenda for today.
At least there's nothing there.
No, that's not… that's not entirely true. We have one thing, or that's really a minor thing that I… added recently, yeah, we can start with that one.
And if you have other ad hoc topics, we can… We get to them, so… This was one thing that a colleague of mine got it. I just want to get your quick yay-nay feedback on that, so if you've seen that, so, We currently have this mechanism of auto Injector or auto intervention disabled, where you can either give in a comma-separate list of runtimes, or you can just say, asterisk, and then it disables all runtimes, basically… disables injection, but it still keeps, I think, the auto-resource attributes modification and stuff like that.
If I remember correctly.
What does… currently is not supported if you do, like, something like this, star JVM, because… under normal circumstances, that doesn't make a lot of sense. If you want to disable all of them, you just put right star and not add a comma, separate list, but… if you are in the context of a Kubernetes operator, and users can set their lists already on the pod spec, but your own… logic maybe also adds something to that list, then these two could be combined into one list. So there are situations where maybe the user has set for specific workloads that start to disable everything, and you maybe also have combination configuration mechanisms to disable Node.js instrumentation for the entire cluster, something like that, then you would maybe end up with something like that.
And I would like to enable that case, so… if the injector reads something like that, it would then still disable everything. That is… would be the goal here.
Do any… anyone has concerns about that?
**Jacob** 05:35 Seems reasonable. I think this just seems to me like the implementation bug, where… We're probably just looking for the string star.
**Bastian Krol (Dash0)** 05:42 Yeah, exactly.
**Jacob** 05:43 Like, yeah, I think this is totally fine. I don't… I thought that what this was going to be was a way to do… disable all but JVM.
**Bastian Krol (Dash0)** 05:53 Oh, no, no, no, no, no, no, that.
**Jacob** 05:54 It would be.
**Bastian Krol (Dash0)** 05:55 counterintuitive, I think. I mean, that's already a little bit weird, but nothing…
**Jacob** 06:00 Nothing like that. Yeah. No, but I can see how, like, this case would reasonably happen, you know?
**Bastian Krol (Dash0)** 06:06 Okay.
**Jacob** 06:07 So, I think this is fine. I can do this implementation if you're too busy. This is, like, I feel like this is, like, a two-line PR, honestly.
**Bastian Krol (Dash0)** 06:14 It's… it will not be difficult. No, I just… before I started on that, I wanted to just get a quick, yes, no. I can also do that, but if you want to, feel free. I guess…
**Jacob** 06:26 Sorry, I can remember.
**Bastian Krol (Dash0)** 06:27 Signs it first to themselves, does it?
**Jacob** 06:30 You can go for it. If you already have some stuff, like, there, don't worry about it.
**Bastian Krol (Dash0)** 06:36 Okay, cool. Sounds good.
What else do we have?
Yeah, there's nothing, nothing here otherwise. Does anyone of you have something you want to talk about?
Not on the agenda.
**Jacob** 07:12 I'm trying to revive the effort for the operator PR that Michele I was working on for the Injector.
I think we should be good there. He had a conversation with Michele at HoopCon North America, to work through some of those details, and we should be all good there. I had him open up a draft that I'll be reviewing. Jack, if you could take a look at that.
As well, once it's, like, ready for review. I'd really appreciate your perspective on it as well. Obviously, you know, the, Bastian and Michele are gonna review it.
Regardless, but… I think it'd be good that we're all on the same page about it.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 07:48 Would this be in the, in the operator repo?
**Jacob** 07:52 Yup.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 07:53 Yeah, I can take a look.
**Jacob** 07:55 Well, it's… it's an…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 07:57 I'm drowning in GitHub notifications, so send me over a link.
**Jacob** 08:02 I did make a tool for… because I was in the same boat, so if you want to use, like, a desktop app.
version, I made this thing that I've been using For this problem.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 08:16 Oh, I rebuilt, like, a GitHub TUI that exactly fits, like, how I want to receive notifications locally.
**Jacob** 08:24 Cool.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 08:25 The problem is, is that, like, the configuration for it, like, I need to sort of specify some sort of predicate for things that I need to pay attention to, and it's, like, a list of repos or people that, like, explicitly tag me, and, and I don't explicitly watch the operator repo, because…
**Jacob** 08:42 Yup.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 08:42 That would be…
**Jacob** 08:43 Understandable.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 08:43 But yeah, so…
**Jacob** 08:45 I…
**Michele Mancioppi (Dash0)** 08:46 Since we have Jacob here… I would like to share the screen and passively aggressively point out that we still don't have the.
**Jacob** 08:54 I know, I'm sorry. I have the… it's a PR that was up, like, I had it locally, and then I just keep forget… forgetting to push it, and then the company…
**Michele Mancioppi (Dash0)** 09:02 Don't worry, I will keep reminding you.
**Jacob** 09:04 No, I appreciate it. I'll… I'll actually… I actually have time to do things now, because we're just in, like, pre-holiday stuff, and nobody's around, so… I actually have time to do stuff. So, I can do that.
I appreciate the passive-aggressive reminder. I call that an aggressively passive-aggressive reminder, but… I do appreciate it.
**Diego Hurtado (Dash0)** 09:26 So…
**Michele Mancioppi (Dash0)** 09:26 Rakuten.
**Jacob** 09:28 But that's.
**Michele Mancioppi (Dash0)** 09:29 He can testify.
**Bastian Krol (Dash0)** 09:31 What? What can I testify?
**Michele Mancioppi (Dash0)** 09:33 But, my passive-aggressive remarks are not always so passive.
**Diego Hurtado (Dash0)** 09:37 Yeah, don't be passive-aggressive, be active-aggressive.
**Jacob** 09:42 That's…
**Michele Mancioppi (Dash0)** 09:43 We're being recorded.
**Bastian Krol (Dash0)** 09:47 Okay.
**Jacob** 09:48 Anyway, I appreciate it. I'll… I'll actually… I'm gonna add this to my board for things to do.
**Michele Mancioppi (Dash0)** 09:53 So, let's go through DPRs and the issues.
Unfortunately, Antoine is not here, so we cannot do the skate about, what about S390X?
Renovate this… I don't know, it's… Let me actually pink.
Lump sum?
**Bastian Krol (Dash0)** 10:19 Last time we looked at this, you said you wanted to do an upstream, renovate something…
**Michele Mancioppi (Dash0)** 10:26 Yeah, I know, but I failed at prompting hard enough.
**Bastian Krol (Dash0)** 10:30 Okay.
**Michele Mancioppi (Dash0)** 10:32 And, yeah.
**Bastian Krol (Dash0)** 10:36 No, I didn't mean that you need to… you don't need to put that on your plate.
**Michele Mancioppi (Dash0)** 10:41 No, I mean, the idea was that somebody would do it upstream, and they would just.
**Bastian Krol (Dash0)** 10:44 Yeah, yeah, yeah, but you assign it to yourself, so that…
**Michele Mancioppi (Dash0)** 10:48 Hey there.
**Bastian Krol (Dash0)** 10:48 Yes?
very,
**Michele Mancioppi (Dash0)** 10:52 Dear God.
**Bastian Krol (Dash0)** 10:54 Maybe unassign you.
**Michele Mancioppi (Dash0)** 10:57 Yes, let's, let's, quick, quick, let's understand myself.
Let's keep a certain amount of realism.
**Bastian Krol (Dash0)** 11:04 Yeah, exactly.
**Michele Mancioppi (Dash0)** 11:05 PHP is going good. I'm actually… so I had earlier this week a chat with, I'm so bad at names. I think it's Piotr from Elastic, let me check.
No, Pavelt, Pavelt.
pilot from Elastic, the, effectively the only technical blocker that we have is, the lack of support in PHP for… in the PHP distro for ZTS, so the multi-threaded version.
of PHP, because if you support only the NTS, the single-threaded one, then it's going to be very confusing for a lot of people very often.
I have the injection working well, both in the injector PRs and in-system packages on my machine, so that looks promising.
I was also looking at, I was looking today into making the injection for Ruby, conditional.
to, to the version of Ruby, and those PRs, Bastian know they are in the testero fork.
And then we, we upstream them.
**Bastian Krol (Dash0)** 12:28 And the dual fork of the injector?
**Michele Mancioppi (Dash0)** 12:31 Yep.
**Bastian Krol (Dash0)** 12:31 Okay, interesting.
**Michele Mancioppi (Dash0)** 12:34 Yeah, for no better reason that I didn't want to set up AMP.
To be able to talk to the upstream of the parent angle.
**Bastian Krol (Dash0)** 12:40 Okay.
**Michele Mancioppi (Dash0)** 12:40 packages, because then it needs special permissions, and I.
**Bastian Krol (Dash0)** 12:44 Yeah, yeah, yeah, whatever. Okay. Yeah, I saw the message, I didn't have time today, I'll look at them.
At some point.
**Michele Mancioppi (Dash0)** 12:56 Let's… That actually would make… Almost?
All languages conditional to the version.
in PHP is going to look like in Python, where actually the version check is not in the injector, it's in the stage 1 of the loading.
Both PHP and Python are two-stage interactions, where the Injector activates something that then actually imports something. The thing in Python is the site customize.py. In the MPHP is going to be a loader extension.
And it's much easier within the loader extension, the site customized, to figure out the version of the runtime, so it's gonna be inconsistent.
Yeah.
**Bastian Krol (Dash0)** 13:40 And I think that's fine. I mean, that ties into the discussion that we had, like, two weeks back, and also in the last meeting, you weren't there with, how do we figure out runtime detection, version detection, and all of that. One remark on Python, I think that version detection is, so far as I know, only in the WGO distribution of the Python stuff, so do we want to…
**Michele Mancioppi (Dash0)** 14:06 It seems pretty bad.
**Bastian Krol (Dash0)** 14:07 It's a.
**Michele Mancioppi (Dash0)** 14:07 Essentially, the site customize inside the system packages.
**Bastian Krol (Dash0)** 14:12 in the system packages. Okay,
**Michele Mancioppi (Dash0)** 14:15 Give me straight on this one.
**Diego Hurtado (Dash0)** 14:17 In the system packages.
Yeah. It is a meme.
We do the… version.
**Bastian Krol (Dash0)** 14:28 So one… Don't go there.
**Diego Hurtado (Dash0)** 14:33 Wait, are we talking about the gate, or the detection of the version of the… I think that's thrown in the…
**Michele Mancioppi (Dash0)** 14:41 We're talking about the detection of the version of the runtime.
**Bastian Krol (Dash0)** 14:47 So, is it Python 2.7, or Python 3.10, or…
**Diego Hurtado (Dash0)** 14:52 Okay.
**Bastian Krol (Dash0)** 14:54 But then.
**Diego Hurtado (Dash0)** 14:55 And,
**Bastian Krol (Dash0)** 14:55 should probably also be in here, right?
**Diego Hurtado (Dash0)** 14:58 We do that inside Cosmos, because that's the first thing that.
**Michele Mancioppi (Dash0)** 15:01 Yeah, but the question…
**Diego Hurtado (Dash0)** 15:02 It's good.
**Michele Mancioppi (Dash0)** 15:02 Take it.
**Bastian Krol (Dash0)** 15:02 But my question would be, is it…
**Michele Mancioppi (Dash0)** 15:04 of the, of the serial.
In the day.
**Bastian Krol (Dash0)** 15:07 No, there we also do that. My question is more like, other OpenTelemetry consumers not as zero, that do not use packages, but still want to use the Injector, what do they do?
**Michele Mancioppi (Dash0)** 15:26 They, they… mostly, they, they cross fingers and pray.
I have seen very little, very, very little, in terms of runtime validation of what, of Python that you ought to inject with the operator, it's up to you to use the right image.
And good luck with that.
In, with the, Open Telemetry instrument wrapper script.
I think there is a little bit more going on, but… when I tried it back when, it did not have anything in terms of the dependency conflicts and stuff, so…
**Bastian Krol (Dash0)** 16:04 Yep.
**Michele Mancioppi (Dash0)** 16:05 I would say the answer is no.
Ideally, ideally, the, this… First of all, Diego, please take note that you need probably to upstream a million details from the test zero site customized.py.
To the system packages, one, to bring it to parity in terms of safety.
And then, ideally, that would move out of the system packages.
and move into the PHP disk drive.
**Bastian Krol (Dash0)** 16:34 by the pilot.
**Diego Hurtado (Dash0)** 16:34 PHP.
**Bastian Krol (Dash0)** 16:35 The Python screen.
**Michele Mancioppi (Dash0)** 16:36 I think.
**Bastian Krol (Dash0)** 16:37 Yeah, that was basically what I tried to get at. I think that should happen at some point, probably.
**Michele Mancioppi (Dash0)** 16:44 Yeah, but I don't think we're yet at the level of consciousness in many language SIGs for them to own the safety of the injection, right?
**Bastian Krol (Dash0)** 16:52 Yeah, that's… that's probably right.
Good.
**Diego Hurtado (Dash0)** 16:59 But… Isn't that part of the… contract you wanted? Or shouldn't it be that part of the contract?
**Michele Mancioppi (Dash0)** 17:06 They're not talking with anybody from the Python SIG with the Injection contract. So, I have the discussion going on with Pavel.
for the… so after Pavel has done the ZTR support, we sit together and draft the injection contract. I lost track.
of what happened to the Injector controls with Node.js.
Which was on the desk of Matt.
And then life happened, so it's something we need to pick up again.
**Bastian Krol (Dash0)** 17:35 I think it's totally fine if that doesn't happen, like.
soon, as long as we are on the same page, where it should eventually, land, and… I mean, we are all aware that there's a lot of talking to be done to get the language SIG to be aware of these, things, and that's fine.
**Michele Mancioppi (Dash0)** 17:56 Yep, okay.
**Diego Hurtado (Dash0)** 17:57 but… How about… Woo.
We can… we don't need to make it… I mean, we can make the Python thing happen soon, but we can make it happen in less than… 11 minutes?
This is our chance to bring you to the Python seed that's happening right now. I mean… After it is made.
**Michele Mancioppi (Dash0)** 18:21 Yeah, I kind of doubt that anybody will want to take that on with Christmas happening effectively tomorrow.
**Bastian Krol (Dash0)** 18:30 I did… I didn't want to rush that, I just wanted to… to understand what…
**Michele Mancioppi (Dash0)** 18:35 It needs to be done, whether it's going to be done in 2026, or…
**Bastian Krol (Dash0)** 18:39 Yeah.
**Michele Mancioppi (Dash0)** 18:40 My, my money says no.
**Diego Hurtado (Dash0)** 18:43 All right, let's give it a try. 2026.
**Bastian Krol (Dash0)** 18:47 Okay.
I think, what I, what I would rather discuss is the, the, what we had in that one Slack thread is, should… how should runtime detection and version detection work together, and how should the configuration surface for that look like? I think, we… Started to talk about that last time. Let me share my screen again.
I cannot… Share my screen, whoever is sharing right now, or can you share the… can you share the agenda?
**Michele Mancioppi (Dash0)** 19:27 Yes.
**Bastian Krol (Dash0)** 19:28 Excellent.
Cool. Scroll down a little bit to the… this… this whole block here. We started to discuss the first one.
and basically had the agreement that we should add runtime detection to all runtimes. That's uncontroversial, I think.
**Michele Mancioppi (Dash0)** 19:54 I mean, across the various PRs, We effectively have it already.
**Bastian Krol (Dash0)** 19:59 Yeah, yeah, that's cool. The next question is, should runtime detection be opt-in or opt-out? I think that is maybe the next point, that we need an agreement.
**Michele Mancioppi (Dash0)** 20:09 It's clearly opt-in, because if we make it opt-out, it's a breaking change.
**Bastian Krol (Dash0)** 20:17 Huh.
**Michele Mancioppi (Dash0)** 20:19 I mean, today, that is by configuration, right? So you opt in… Buyer configurations, and the system packages, too.
They do. But the system packages Probably, my guess is that in the operator, so in Europe.
**Bastian Krol (Dash0)** 20:39 I think it should, should be… we should… migrate to a only inject when the runtime has been detected mode. Yes, this is a breaking change… But I think it's a breaking change worth making, maybe.
**Michele Mancioppi (Dash0)** 20:58 And technically, purely technically, both in the system packages and in the current plan for the open entry operator, where the injector is going to be paired with a specific version within the same image or package.
in both those things, you have a minimum, a minimum version, right? So… In neither of the current clients.
There would be an actual breaking change.
**Bastian Krol (Dash0)** 21:23 at least the clients we know about, and I'm not aware of… I mean, maybe someone is using the Injector somewhere without our knowledge, but yeah, well then…
**Michele Mancioppi (Dash0)** 21:32 Then how would it look like, the configuration, to opt out of it?
**Bastian Krol (Dash0)** 21:38 That is then the next question, but first we need to be on the same page on what the default mode is. Yeah, exactly. We are pre-1-0, and I think that is exactly the right time to design the user experience that we want.
And… The always Inject has worked relatively okay, but it also has broken things in rare cases.
Aww.
**Michele Mancioppi (Dash0)** 22:09 I wouldn't be in favor of doing it opt-out.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:14 But why? Like…
**Michele Mancioppi (Dash0)** 22:16 No, that's what Basti says, that by default, it will interact only if it recognizes the runtime. So the current behavior of prey and spray to be opt out.
Sorry. Yeah. We have Tim.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:30 Oh, the current behavior of spray and pray is opt-in. That's what you're in favor of?
**Michele Mancioppi (Dash0)** 22:35 Yep.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:35 So by default, we only instrument if we can properly detect the runtime and, if applicable, the version.
**Bastian Krol (Dash0)** 22:43 I strongly support that notion.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 22:45 We're all in agreement, then.
**Bastian Krol (Dash0)** 22:47 Then it's, I will, document that agreement later on.
And then the last time, and that's… or the last question, is basically, should we couple the opt-in or opt configuration for… for this?
to this minimum version that's currently the state for Java, it's not the state for Node.js, and we don't want to detect the version for Node.js, and also not for Python, because the that's delegated to the site customized, or to the Node.js agent, or whatever.
**Michele Mancioppi (Dash0)** 23:24 It cannot be… it cannot be coupled to… To the… so version cannot… so runtime cannot be coupled to version in Node, PHP, Python.
Which means that we, we end up with, depends on the language.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 23:59 Is that, is that, a technical limitation, Michele?
**Michele Mancioppi (Dash0)** 24:06 It is. It is.
the, in Python, I mean, there… There may be… there may be ways of detecting… The runtime version.
in Node.js, Python, and PHP.
In PHP, I looked long and hard, and I did not find anything actually conclusive.
in, python, I never looked, because we needed anyhow, the site customize.py.
And, in Node.js, I defer to Bastian on the matter.
**Bastian Krol (Dash0)** 24:56 Yeah, I think it's mostly… I also didn't look if it can detect the version. The reason for that is that it's easy to detect the version then within Node.js, and self-deactivate there, so that's why… and I think for these cases, it's… Good to delegate that decision to… see our transplantation agent and not do it in the injector, because it will be much more complicated, and maybe only heuristically.
So I think it's fine that that depends on the runtime, whether we even try to detect the version or not. Question that I'm thinking about is then how should the configuration surface look like? I think we should have either one global Switch for opt-in or opt out of runtime detection.
And the version detection is then… Something that needs to be configured per runtime, like the JVM minimum version.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 26:08 Yeah, so he…
**Michele Mancioppi (Dash0)** 26:08 Also, could also be… No, you're right.
Yeah, I think you're right. By the way, I would like to point out.
That, if in the future we turn around and say, you know what?
We actually want to build a version detection for Python, PHP, and Node.js in the injector itself.
We can, without breaking downstream clients. So this, the fact of not implementing version detection right now in the Injector across all languages is a reversible decision.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 26:40 Wait, why? Why?
Because…
**Michele Mancioppi (Dash0)** 26:42 today, so we would be able to say, okay, it's Python, but not which version, yeah?
If it's Python, that version, we inject. If later we make the version detection.
No, but would it be irreversible if the Russian detection would be opt-in and not opt-out? Yes.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 27:12 Yeah, it seems like it's a breaking change, but it might be something we want to allow ourselves to do anyways.
Like, we could… we could call out that this is, like, an allowable change we make in a minor version, is, like, narrowing the… the runtimes that we will install on automatically, or by default, in the name of safety.
**Michele Mancioppi (Dash0)** 27:37 Yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 27:38 Like, like, you know, if we think that there's a technical… like, if we aspire to have version detection.
For safety. And we say that, like, PHP, we're not doing it right now, because there's a technical hurdle. And we learn later that there's a trick where we can get by the technical hurdle.
Then, you know, we can… we add that version detection because it's, you know, it's the thing we aspire to do, and we just didn't know that we could do it before.
**Bastian Krol (Dash0)** 28:08 Hmm.
Or, if we come to that point, we make the decision that it's worth,
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:30 Major version.
**Bastian Krol (Dash0)** 28:30 Major version, and then that's also fine.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:36 Yeah, like, I heard someone say something with, the… this new Rust-based collector. They're like, I don't want to, like, you know, I'd rather be on version 50, major version 50 in a couple years from now than not have reached major version 1 a couple years from now.
Like, so, like, OpenTelemetry as a project has had… has been, like, allergic to major versions and major.
**Bastian Krol (Dash0)** 28:58 Well, yes.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:58 Like, you know, maybe we can get more comfortable and sort of set a precedent that, like, we're gonna do major versions and not be scared of it.
**Michele Mancioppi (Dash0)** 29:05 I don't know, let's be clear about that statement.
If you have 50 major releases within one year, what you're having are minor releases.
**Diego Hurtado (Dash0)** 29:17 But that's better, because it tells the…
**Michele Mancioppi (Dash0)** 29:21 No, I do go…
**Diego Hurtado (Dash0)** 29:21 Here's more…
**Michele Mancioppi (Dash0)** 29:22 I'm not taking from you, the person, the man who wants to redefine semantic conventions, this argument.
**Diego Hurtado (Dash0)** 29:29 No, what I'm trying to say is that if you have, 50 releases, 50 major releases, at least people knew 50 times that there was something breaking there, right?
**Michele Mancioppi (Dash0)** 29:41 I mean…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 29:42 50 major versions, isn't it.
**Michele Mancioppi (Dash0)** 29:43 If it counts in two years, I don't know if it counts as major releases, okay?
**Bastian Krol (Dash0)** 29:48 Let's not get into that philosophical discussion. Yo, it's on time!
What a coincidence.
**Michele Mancioppi (Dash0)** 29:55 I was just getting started. Thank you, Tom.
**Bastian Krol (Dash0)** 29:59 Okay, have a good, see you next time.
**Michele Mancioppi (Dash0)** 30:02 Bye.
**Diego Hurtado (Dash0)** 30:03 Take care. Bye.
