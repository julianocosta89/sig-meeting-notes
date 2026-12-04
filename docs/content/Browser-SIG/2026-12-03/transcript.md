SIG: Browser SIG
Date: 2026-12-03
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:56 Hello.
**Michal Mocny** 00:59 Hello, Martin, how are you?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:01 Good, how are you? It's good to meet you.
**Michal Mocny** 01:04 Good to meet you, too.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:13 Is this your first time joining?
**Michal Mocny** 01:16 Yeah, it is. I wanted to learn what you folks are up to.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:20 Nice. Well, welcome.
**Michal Mocny** 01:23 Hey, Jared.
**Jared Freeze (Palo Alto Networks)** 01:24 Hey, what's up, man?
**Michal Mocny** 01:26 Jared and I got to hang out at a conference recently, but I work on the Chrome team on the performance timeline, and on Web Vitals, and so I saw that you folks are, consuming that stuff, and I figured I'd get more involved.
**Jared Freeze (Palo Alto Networks)** 01:42 Love it.
**Maxime Quentin** 01:45 They…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:48 Maxime Alright, so we have… we have quite a few people, so, we can get started.
Maxime, you have the first topic?
**Maxime Quentin** 02:04 Yep. So, just wanted to let everyone know that I've updated the official demo, that we're using some deprecated Node.js instrumentation for the front end.
To the Browser SDK itself, so, you can now, like, run the demo, locally and have everything working, fine. Pretty convincing. Only issue I found is, like.
the session ID is handled by the collector, and not using the one from the Browser SDK, and then it's, mutating all the time, so it's not stable. So I have to look at it and maybe update the demo so the collector does not override the Browser SDK session ID.
But other than that, it was looking pretty fine, and I think, the most folk are happy with the change.
So, yep, that's it.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:16 Thanks, Jared. So there's…
**Maxime Quentin** 03:22 Yep, so the, the issue, is just an issue for, from the, like, official demo repo, reporting the social ID bug.
And otherwise, the actual changes already merged, and so you can already, like, If you check out the demo and run the… The demo locally, you have everything, set up.
Yeah, so far it was pretty good, Experiment, like, having… another kind of sandbox, to, QA changes on top of the sandbox that does not have the collector, like, the Browser SDK repo sandbox does not have the collector side.
Of things.
So, yeah, when we introduce big changes, maybe it's a good pattern to… Update the demo, and run it locally, and see if everything is, working fine, and… And yeah, like, all the span, correlation and stuff like that, on the device, pretty easy to spot the regressions.
**Jared Freeze (Palo Alto Networks)** 04:34 Yeah, we should add that to the agent's file.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:45 Okay, that's great. Yeah, thanks for the update.
Alright, yeah, I don't know if… I don't know if Hector is here… But I think this PR for actors adding the resource detectors, I have approved it, it's got a bunch of approvals,
**Hector Hernandez** 05:12 Are you ready to go?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:15 So, here you are.
Yeah, I mean, I think it's gonna be merged, but I just wanted to just double-check, like, if anyone has… if everyone has a chance to look at this, it's a breaking change, and If you have any objections, if not, then we can merge it.
**David Luna Bistuer** 05:34 I do have a question for Hector.
Seeing the next topic on the agenda, both disturbers and attitudes, I've seen that, if I recall.
It's distro and SDK as a special treatment in this PR.
So… I want to check with Hector. So, how is this? So, is this going to have a… or… Well, I guess I'm asking if there could be any issue if we decide we'll go with one option or the other, or the distros and SDKs.
On the resource attributes.
**Hector Hernandez** 06:14 Awesome.
I haven't seen the other issue, but can you think of something?
**David Luna Bistuer** 06:22 I guess it's… Distro should be, if I'm gonna recall properly, Distro should be, provided with a detector, right? And if it's in a detector that needs… it wins over resource activity, it should win over anything else.
And, yeah, it means that… If we go for the option 1, The SDK should provide a detector already.
By itself, in that list.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:57 Yeah, I think, I think with the option, with option one.
it would be the SDK's responsibility to fill those in, and they would not.
**David Luna Bistuer** 07:06 me.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:06 overwritten, right? With… if you went with option 2, then yeah, you're right, then… It's… then… the distro is not really reserved anymore in that case, and, you know, it could be supplied. I don't know why you would want to supply it, but…
**David Luna Bistuer** 07:28 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:30 Yeah, I mean, let's talk about this one.
**David Luna Bistuer** 07:33 So… Yep.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:34 So yeah, I just wanted to bring up, Essentially, I wanted being able to identify, in the backend.
You know, which… which… Which, SDK is, is sending, sending, the telemetry.
So… so, like, the JavaScript SDK is supplying the SDK language and version right now, so, like, what you actually see is the version number of the JavaScript SDK, not our… not this browser distribution.
And… Yeah, so my question was, should we overwrite that with our own version? Or should we just record, like, the… You know, the distribution and version name in the distro, namespace.
And I think there's, like, it's not really consistent in other SDKs. I think the, Like, the Android and Swift actually do option 2.
But I think… other SDKs, like the Java agent.
For the option number one.
Yeah, I think it's just really a matter of, of, how we think about this… this package, like, is it a distribution, or is it… is it the SDK that might… might evolve separately from the JS SDK?
**Maxime Quentin** 09:09 Could we have a dependency, like, that would link to the WebGS, Sdk.
on top of the regular, like, telemetry SDK name that would be an OpenTelemetry Browser.
Like, have a namespace for dependencies, or some stuff like that, that would… Also, links the other, SDKs that are embedded in…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:38 I mean…
**Maxime Quentin** 09:39 Good morning.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:39 Do you mean, like, introducing new conventions for them?
**Maxime Quentin** 09:43 Yeah, maybe.
if there is no convention between the Java one and the Android one, it means it's not super clear for anyone, so… Maybe it needs some more, like, semantic.
**Joaquin Diaz** 09:59 I think that if the version defines behavior, I think it would be more accurate if we use our own version, given that most of the behavior is on the Browser side.
Rather than the JavaScript side.
So if you want to know… Why do I get this… telemetry is probably… but you can answer that probably with the Browser version of the JavaScript version.
**Wolfgang Therrien** 10:27 I… I agree with that as well. That's… that would be my expectation, that, like, if I'm using the Browser SDK, and I'm looking at the SDK version, that I would see the browser SDK version, not the underlying Node or JavaScript SDK version.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 10:49 even though technically, technically, like, the SDK implementation is… is coming from there.
**Wolfgang Therrien** 10:57 Yes, I mean, I think, like, that's… if that's something that I need to diagnose, like, further, I can go and look up, well, what version of the web SDK is this? What were the dependencies for that build? And then follow that train, but if I'm looking at my telemetry, and I need to be like, well, was this a node platform or a web platform?
I want to be able to see that it was WebJS and this version. That's, I think For… for what we see from our customers, that's… that's the most salient, sort of differentiating, information that they require at that level.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 11:31 Okay, so the one downside with this option is that, it becomes… Then you can't distinguish… Really, this, this SDK from the… you know, the JavaScript SDK, unless we also change the language.
But… I mean, they wouldn't do that, so… Though it doesn't make sense.
**David Luna Bistuer** 11:58 Well, we could make… maybe… It's the name OpenTelemistry for all the languages?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 12:06 Yeah, that's… that's in the spec, like, it's… it must be that exact name, yeah.
**David Luna Bistuer** 12:12 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 12:24 Yeah.
So, I mean, I'm… I think we could do that, we could use the SDK version, but then… Yeah, the question is remains, how do we… how do we separate those two?
**Wolfgang Therrien** 12:44 Wouldn't it be the… the SDK language and the SDK version if the language is Web.js and the version is whatever the web SDK version is? Like, maybe I'm… maybe I'm missing… missing a nuance here.
**David Luna Bistuer** 12:55 wealth.
**Wolfgang Therrien** 13:02 Because wouldn't… wouldn't the… the… wouldn't just the plain old JavaScript SPDK be… be emitting node?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 13:13 Hmm… I mean, so, yes, but that's, that's true, and I guess, I guess… There's still… it's… there's still, like, legacy, you know, code, or, like, it's still possible, like, for users. I mean, we have a lot of existing users who, I just use the JavaScript SDK, just to send browser telemetry.
**Wolfgang Therrien** 13:38 Yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 13:41 But yeah, going.
**Wolfgang Therrien** 13:42 For audio.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 13:50 Okay, well, we don't have to… necessarily decide that right now. But, yeah, maybe we can continue this in… And, issue.
If you have any other ideas.
Please propose.
Alright, I mean, so now, back to the resource detectors, PR.
So if you went with the… with the SDK version, option, then… then that leaves the distro namespace open. I guess the question is, like, do we want the users to be able to override that? I think… Probably not, but… maybe we could… we could, take that out for now, from this… from this PR, merge it, and then if you need to put it back in, we can put it back in.
**David Luna Bistuer** 14:54 Yeah, we can link that Pierre to that issue, so we can follow up later after the… The decision is made.
**Hector Hernandez** 15:03 Sure, I will update the PR.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 15:06 Okay, thanks, Hector.
Alright, that's the topics that I've had. Does anyone have any other things to talk about?
Alright, I think we have, we have two more, two more meetings before the end of the year. You know, the last, the last two weeks, I think all the hotel meetings are gonna be canceled, just, just FYI.
Right, if there's no other topics, then thanks, everyone, and… LLC.
**Maxime Quentin** 15:55 Next week.
**Hector Hernandez** 15:56 Thank you, Martin.
**Mike Kozicki** 15:58 Right? Oh, yeah.
**David Luna Bistuer** 15:58 But…
