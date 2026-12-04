SIG: Injector SIG
Date: 2026-12-03
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Bastian Krol (Dash0)** 02:27 Hey folks, how are you?
**Jacob Aronoff (Tero)** 02:32 Hey, how's it going?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 02:37 It's been a minute.
**Bastian Krol (Dash0)** 02:39 It's been a while, indeed.
I'm not sure how many other folks will be joining today. Nicholas just said in Slack he won't… Nikola, he just said he won't come, and I think Michael is on reInvent.
So, I doubt he will join today.
Might just be history of us.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 03:20 So, there's one topic on the agenda, the runtime detection.
**Bastian Krol (Dash0)** 03:25 Right… Yeah, we can talk about that. I'm not sure if we want to make a final decision on that. I think Michaela has kind of strong opinions on that as well, but maybe we can… Talk about it a little bit.
I had a… I had a very quick question, on your last specification, PR. Maybe we can, we can… do that…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 03:54 Yeah, let's start with that. That's easier, huh?
**Bastian Krol (Dash0)** 03:56 Yeah, that's probably an easy, quick one. Let me share my screen real quick. So we're talking about the same… Sing… So… It's this one here, I think.
And I was, I was just wondering, I saw it and was just wondering, I think it, it basically, says status… dash for… for every, is that… is the idea there that the SDK SIGs, fill in that for… on their own? Because, I mean, for some, we have some level of compliance already, or how was that supposed to… Be updated.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 04:44 Let's see, Let's see… yeah, so that's the question, is, like, what's, like, the unknown, symbol? Like, what's the symbol that says, like, you know, it's up to the maintainers to.
you know, fill this in. That's what I'm trying to express here. And I see… I've seen both, actually. I've seen, like, the dash being used, and I've also seen blank being used.
I don't think I see question mark anywhere in the spec compliance matrix.
**Jacob Aronoff (Tero)** 05:18 I'm like… But I think blank is probably the most canonical.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 05:23 cook up.
So I probably just got that wrong, and I should have just, like, you know, I should have had this be a blank for all these. That's what… that was my intent.
**Jacob Aronoff (Tero)** 05:31 Yeah, I didn't catch this during my review of it, but to me, minus feels like it was like a… Conscious choice, like, no.
**Bastian Krol (Dash0)** 05:41 But, yeah.
**Jacob Aronoff (Tero)** 05:42 Yeah.
**Bastian Krol (Dash0)** 05:45 My question was not so much about which character to use there, I mean, that's also valid, but more, I mean, juicy… SIG folks know that they have to update that at some point, or do we update that with our view of things at some point, or how do we go about this?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 06:16 Yeah, so that's a… that's a good question. where… what are the… the exact lines are… provide an injectable distribution, and document the activation mechanism, the prerequisites. So, like, in general, the spec compliance matrix, it's like, it's aspirational.
Like, we would love it, I think, as a community, if all the maintainers took this very seriously, and, like, every time they implemented something, they went and updated the spec compliance matrix.
**Bastian Krol (Dash0)** 06:45 And that probably doesn't happen.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 06:47 it doesn't happen, right? It's like, it's out of date. And so, like, some SIGs… you know, are quick to do it, and, like, I think takes it seriously, and some, like… like me, for example, for Java, like, I'll just periodically, like, scan through it and be like, what have we done? It's not like I'm thinking, like, whenever I implement a feature, my first thought is to, like, go and update the spec compliance matrix.
So, you know, I'll periodically update it a couple times a year.
So I think, like, my intent with adding this to the spec compliance matrix was to, like, catch the maintainer's eyes as, like, these are additional requirements that you should be thinking about.
And, like, you know, for anybody that's sort of, like, is checkbox-oriented, like, they're like, oh, if I don't check all the boxes, I'm no good. Then, like, you know, they'll maybe have, like, some small incentive to, like.
You know, go and do these things, but and… So, like, I think we could fill them out.
If we… if we looped in the respective maintainers for that language, because it is, like, sort of a collaborative contract, So…
**Bastian Krol (Dash0)** 07:59 Okay.
That sounds good, yeah. I think, I mean, the PR that discussed the constraints for the injectability, I think that was very good, and that got quite a bit of attention and discussion, so that was definitely very good to get.
that conversation started, or give it a bit more attention. My… Guess is, if we don't… drive that further, there will probably… no, no, SIG will go and check that box.
But let's see, I mean, it's… it's worthwhile.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 08:41 Well, we could… we could… it's sort of weird and hard to be, like, the first mover. Like, people, I think, are maybe reluctant to be the first people that, like, you know, do a thing that claim compliance or something like that.
And, you know, one thing that I could do is, you know, I could use the fact that I'm involved in the Java SIG as well to just start that conversation, like, hey, look, this is, like, a new requirement, you know, from the injector. Would the Java SIG, would, you know, would the Java agent be open to having, like, a formal document where they talk about the requirements for the Java agent, and then that can sort of maybe be an example for other languages to follow, in terms of, like.
what an example of this, the injectable distributions contract looks like. There's, like, two parts of it that we talked about, the activation mechanism, and then the, and then the prereqs.
So, you know, I could sort of… I could… I could start that conversation and see if the Java Agent folks are… are open to it.
**Bastian Krol (Dash0)** 09:50 That would probably be great. And I mean, correct me if I'm wrong, but Java should be… very close or compliant already. I mean, we have support for languages already in the Injector, not… Always the best contract that we would hope for, but,
**Jack Berg (Raintank, Inc. – Grafana Labs)** 10:11 Yeah, I think… I think there'll be, like, a little bit of soul-searching to, like, actually try to formalize what are the prereqs.
**Bastian Krol (Dash0)** 10:19 I think the.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 10:19 The activation mechanism is, like, simple enough. Like, that part's straightforward. The prereqs is, like, we know a couple of them off the top of our head. There's, like, you know, Java 8, you know, at least Java 8+, and then Nikola went further and, like, codified some additional requirements into the injector itself.
And, like, but, like, what else is there? Is there… is there anything else that the Java agent, that those instrumentation folks know of that, like, hey, when this condition is true.
It's gonna crash.
Yeah, right. That's what we're trying to capture in this contract.
Known situations that cause it to crash.
And, like, that are not detectable in the Java agent code itself. Like, that's… right? So, like, the Java agent, it starts up, like, is there any condition for an application where, like, it's going to crash before the Java agent has an opportunity to, like.
Detect that and, you know, either, like, gracefully degrade, or catch the exception and just, like, you know, otherwise proceed.
**Bastian Krol (Dash0)** 11:26 Yeah, right. Cool. Okay, yeah, that was, that was really… all about that point.
Yeah, and the other big, big, or bigger topic that I definitely wanted to discuss, is, is, as you said, the runtime detection and minimum version detection. I mean, there, there's already that threat, in Slack that we had on that, I'm not sure if all of you have seen that, and it's basically me asking, should… A, should we… should we have runtime detection for all the runtimes that we currently support. We now have kind of something for Java.NET, and Node.js.
they all behave a little bit differently, but we have some kind of detection for them, and then there's Ruby and Python, and that's still the classic injector mode, so to say, where we just always inject Python pass and… is it RubyOps, or RubyPass, or what's not?
So that, that's basically the, the first… Question. Maybe, maybe we just start with that one.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 12:46 So… I think this is, like, you know, my thoughts on this depend on what's… what's possible.
I think, like, idealistically.
or it would be… it would be nice to say that the injector only activates when it successfully detects a given runtime, and that that runtime meets certain requirements. Like, that's… that's like a really nice safety mechanism, because it puts… it gives us the control, the injector maintainers and contributors control of, like, what the blast radius is. We control the detection mechanism and the criteria, and we can, like, safely know that we're not going to mess with processes outside of that criteria.
So, you know, the key question for me is just, like, is, you know, you talked about Ruby and Python are sort of different than these other languages in that they don't have a runtime detection mechanism right now. Like, is it feasible to do that? Like, are there technical hurdles to, like, you know, making this a reality for all the languages?
**Bastian Krol (Dash0)** 13:54 Yeah, I think that that's a kind of a secondary question, and you already answered the first one, and I agree with that. We should at least attempt it.
And that would also answer that question if it's feasible. If we… if we try it and we find combinations that are just not feasible to detect, then, okay, then we've learned something from that experiment, but at least, that sounds like we are on the same page, that we should please try it. So for Node.js, it turned out to be quite possible, and probably much easier than to what lengths Nikolai had to go with the JVM detection for esoteric JVMs from the Stone Age, so that's fairly stable. There are really a couple edge cases in Node.js land where it's not Where we, with the current detection, failed to detect, but that's, like… variants of Node.js that play no role on the server, so, like, it's some… some weird desktop re-bundling for… for… standalone applications that bundle the Node.js runtime with a Node.js application. That's something that people do sometimes for desktop apps built on top of Node.js. I think that's fine, to have that trade-off, and to not be able to detect those.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 15:22 You know what's… you know what's interesting is, like, like, so Nicola, he jumped through a bunch of hoops for the JVM. Like, what if he didn't? What if we just adapted this policy of we try to detect runtimes and, like.
we… we don't try to be exhaustive. We try to, like, meet 95% of applications, and not, like, the weird, you know, exception cases off in the corner. Like, if we adopt that policy.
Then we can say that, like, for, you know, most applications, that we… that we have, like, this additional safety, that we properly detected a runtime, and that we only, like, mess with processes that, that we… that we were confident we weren't gonna, fuck up. And so… like, the reason why I think that that's okay is because, like, we can have an override.
Right? So, like, if you have one of these, like, corner case, you know, processes.
you can have an escape hatch in the injector config that says, like, the injector, it didn't instrument this, but I, you know, I know better, and so I want to, like, add, you know, Java instrumentation to this, even though the injector tried to think that it was unsafe. So that, like, the ability for us to have an escape hatch, I think.
means that we don't have to be perfect in our runtime detection. We just have to be, like, pretty darn good. And we can, you know, we can get better as we… as we, you know, find more applications, more runtimes that we didn't detect, but we ought to have detected.
Yeah.
**Bastian Krol (Dash0)** 16:55 I agree to, like, 80-90% with that sentiment. The downside of that is, or why I think it's… pretty valuable to go a bit further, and also try to at least cover some edge cases, is that I mean, not crashing applications with the Injector that you roll out maybe for a whole… plain metal box, or for a whole Kubernetes cluster is… is… good, good to have that safety. The other side of that coin is, if you fail to instrument some edge cases in a large-scale system, users won't notice, and that's also kind of a failure mode that's not great for the user experience. It's often not the case that the user goes in and says, oh, I would have expected this to be instrumental, there's just some telemetry missing in a… Otherwise large observability set up there, and you maybe only the very, very much later, or you never find out that you're missing telemetry from some services. So that's also… something that we need to keep in mind. But in generally, you're right. I think, that that's… That's… that's okay to… to… you need to… Draw the line somewhere.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 18:24 Yeah, and I think, like, so I agree with you, like, to the extent that we know about runtimes that we can detect, like, we should aspire to catch all those applications, to catch all those processes, and properly instrument them. I think, like, just to maybe, like, rephrase my thought a little bit, it's just, like.
we should recognize that we're not going to be perfect. Like, there's unknown unknowns, like, situations on how applications are packaged up, that, like, we're going to fail to detect, and there's going to be sort of a long tail for us getting reports of those, and then updating our detection mechanisms to incorporate them. And I think that's just part of life.
**Bastian Krol (Dash0)** 19:03 Yep.
on the feasibility on Ruby and Python, it's not my forte. Maybe Diego knows more about that, but I would think that maybe there are also some variants of those runtimes, like, I remember there were some… if that's still a thing, I don't know. There were some… how's it called? Ion Ruby or something, or Iron Python stuff that's built differently and just… it's the same runtime, but… but built differently. There were some… variants… for both of them, I think, back in the days. Do you… does it… does it ring any bells?
So maybe those are harder to detect from the Injector, that's my point.
**Diego Hurtado (Dash0)** 19:53 You want to detect the… There will be runtime from the injector, that's what… that's what you're saying?
**Bastian Krol (Dash0)** 19:58 Yeah, so, so the, the question is, should we… so we recently added runtime detection for Node.js. So, previously, we always injected node options into all processes, no matter what it is, a shell, a Java program, whatever. We always inject node options because we never, the Injector never cared about what kind of process this is. Now we start to iterate a little bit in a different direction, and actually take a look first. Is this even a JVM? Only then we… as a Java agent, is this even a Node.js process? Only then we inject node options.
And now the question is, should we also do that for Ruby and Python?
And I guess it's very feasible for the main… just main Python runtime and main Ruby.
Runtime, are there exotic variants of Ruby and Python that are not very popular, but maybe still used out there in the wild? Is that… is that a thing?
**Diego Hurtado (Dash0)** 21:07 Well, I wouldn't use the word exotic, I would use the word old.
Oh.
**Bastian Krol (Dash0)** 21:12 team. Yep.
**Diego Hurtado (Dash0)** 21:13 there is, I mean, in the… I was still discussing this in the packaging SIG with Denise, the… Red Hat Enterprise, has 309 as their default.
version, even when… 3.10 is already… Out of… completely out of support, because it's too old, so… 309 is buried.
dead, buried, and it has one body on top, even. So, even so, 3, Red Hat Enterprise Linux has support to add 3.12.
3011… So… I mean… I'm pretty sure there's a way to detect the runtime.
the, it wouldn't, help much if it's older than 3.11.
Soon.
Right, because the… the policy in OpenTelemetry Python is to drop support for Python versions, 6 months.
**Bastian Krol (Dash0)** 22:25 Dude.
**Diego Hurtado (Dash0)** 22:26 after D-Day.
And 3.10 is dead already, so it's just a matter of a few months.
For its support to be dropped.
**Bastian Krol (Dash0)** 22:36 Yeah. Yeah, I mean, that's a question of version detection, that's, in my… opinion a little bit separate from the runtime detection, though the question, is this Python or not?
But… That's okay then, that's something that we should try. For the version detection, I mean, we… I think we have that in the… in the injectability compliance stuff now, that the SDKs should try to stand down if they detect it's a… it's a too old version. For Java, we couldn't do it because of the bytecode.
Incorpatibility, so that's something that the Injector now does.
for Node and Python, I still think that's maybe better if the SDKs themselves do it. I mean, we do it with the zero Python distribution, right? With that site activation script.
So.
**Diego Hurtado (Dash0)** 23:31 Yeah So maybe you're more… more concerned about if the runtime is CPython, or YPython, or Anaconda, or…
**Bastian Krol (Dash0)** 23:40 That's what I was trying to…
**Diego Hurtado (Dash0)** 23:44 Mmm… I think there's also a weight.
I'll speak.
Good to go.
**Bastian Krol (Dash0)** 23:50 I guess as long as they export different symbols, and we can really, with some certainty, detect what kind of Python… Python is it from the exported symbols? It's probably fine. It's probably also not worth discussing that in detail here. It's probably more something that you just need to go and try to… Implement and point an agent in.
**Diego Hurtado (Dash0)** 24:17 Okay, do we have an issue for that?
**Bastian Krol (Dash0)** 24:19 No, not yet. So that's… yeah, I think we should, should create one issue for Ruby and one for Python, just… just with basically the task, try to detect if it's Ruby or not, if it's Python or not.
We can create issues for that, yeah.
**Diego Hurtado (Dash0)** 24:41 Totally.
**Bastian Krol (Dash0)** 24:44 Yeah, and the other discussion that we probably… Need to have is, should we couple there, that whole runtime detection mechanism to the version?
detection. So… I think that's where we came from, historically, because we started, basically, with that JVM detection for the sake.
Of protecting against incompatible… JVM versions.
But I think it's really two separate questions.
to some degree.
And currently, we… we use the JVM minimum version.
environment variable to… switch on or off, or to opt out of the JVM detection as a whole.
And I think that's maybe something we should reconsider.
just from the configuration surface. I think it should just be… You should maybe have a switch for detecting runtimes, and… Then the version detection is something that we probably won't do for our runtime, so it should be maybe something… some different configuration option, somehow.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 26:04 I think version… detection is on a case-by-case basis. Like, so, you know, for example, in Java, we tried to do it in the injector, because if you inject the Java agent into incompatible versions, like that is a failure mode that happens before the Java agent has a chance to, like.
**Bastian Krol (Dash0)** 26:28 Exactly.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 26:28 intervene and gracefully degrade. So, like, there's, you know, there's an… the only place where it can be detected and prevented is in the injector. And so, other languages will encounter, or maybe have, like, different criteria here, different, like, like, different, like, contexts here, and so it's just a case-by-case basis. I… I do imagine that many of them will probably end up in a Java situation where, like.
It would be, you know, it'd be… Injector is going to be forced to detect the version, like… but, like, maybe there's a language out there that has the equivalent of, like, the Java agent flag, where, like.
you know, how you attach a Java agent that was supported for all versions of the language. Like, if Java had had that attachment mechanism for all versions of Java, then, like, then, you know, the injector wouldn't need to do this.
**Bastian Krol (Dash0)** 27:28 I still would still need to do that, and I think that also one isn't, or maybe I'm wrong here, but, I think if you attach a Java agent With a 2-0… no, no, with a… with some… jar that has bytecode with the two new versions, and it still crashes, even though it's still the same… Comment last.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 27:53 Well, in this hypothetical, like, imagine that Java, the language, had had this attachment mechanism even from V1, like, the very first version it added.
**Bastian Krol (Dash0)** 28:04 Yeah, yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:04 Well, then maybe the OTel Java agent could, publish, you know, two jars side by side, and the first one is written in, like, a really, really old, the V1 version of the, of the, like, you know, the bytecode, such that it's loadable by all Java languages.
**Bastian Krol (Dash0)** 28:19 Okay.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:20 And then it detects, you know, what Java version it's running on, and only loads the rest of the shit once it determines that it's compatible. So something like that.
**Bastian Krol (Dash0)** 28:28 Okay.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 28:29 In this hypothetical.
**Bastian Krol (Dash0)** 28:30 Yeah, yeah, yeah, okay.
Gotcha. Okay, I mean, yeah, but I agree with that totally, that needs… so if we even detect a version, that is a case-by-case or runtime-by-runtime decision for us.
We do it for Java and .NET, and probably shift that responsibility to the… SDK for Node.js and Python, and so on. And that's why I think the configuration option shouldn't be coupled too tightly. So we shouldn't abuse the minimum version The minimum version… configuration flag from the Injector to switch off the runtime detection. That's what I'm now thinking, and currently we do that, but I think that's more like Because we, we, we came to the JVM detection From the… over the version problems.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 29:33 Yeah, yeah.
**Bastian Krol (Dash0)** 29:34 No case by case for that. So maybe that's something that we can pick up again next week.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 29:39 Yeah, sounds good. I do have to run to another meeting, but…
**Bastian Krol (Dash0)** 29:42 Okay, cool. Excellent.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 29:44 Thanks, Sia.
**Bastian Krol (Dash0)** 29:46 Till later.
