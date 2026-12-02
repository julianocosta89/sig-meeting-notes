SIG: CI/CD SemConv SIG
Date: 2026-12-01
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Christophe Kamphaus** 00:10 Alone.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 00:12 Hey, how's it going?
**Christophe Kamphaus** 00:13 Quinn and you.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 00:15 Okay, thank you.
**Christophe Kamphaus** 00:59 I'm not at my usual laptop, so I cannot share.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 01:05 Okay. No problem.
Oh my goodness, Zoom, why do you do this to me?
Looks like we've got a couple things. One is the test case intent ID.
**Christophe Kamphaus** 01:44 Yeah.
I saw that one, and I added it.
on our board.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 01:52 Okay.
**Christophe Kamphaus** 01:53 Oh no, I just saw it as an issue.
I thought I added one to the board as well.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 02:01 Yo, this is the issue one.
**Christophe Kamphaus** 02:27 I also have a topic to discuss, it's the pull request I created.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 02:35 Okay.
So basically, like, the issue is that somebody needs to take this, and we need a prototype, is what it sounds like.
Did you read that any differently?
**Christophe Kamphaus** 02:47 Yeah, I think that's what it's about.
And if there's a prototype, we can, we can judge it.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 02:59 Now, are these Agentic tests the same as… Are they the same as, like, evals?
Or are these, like… Something else. No.
Maybe I just need to read the issue.
But, the fact that, like, it's specifically Agentic makes me feel like… I'm either… I'm either thinking that they're… they're… evals, or if they're, oh, I guess, just written.
Test.
Yeah, need to read that. Okay, so… That's an issue. I don't know if anyone's taking it, but…
**Christophe Kamphaus** 03:52 also one of my thoughts. What makes it special is that it's Agentic? Should it be a generic one?
or if it's really specific to Agentic, shouldn't it then be under Gen AI?
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 04:07 Hmm.
Yeah, that's a good question.
So we have some common sleeve on there.
Looks like, Robert, you're next.
**Robert Pająk (Splunk Inc.)** 04:27 Yeah, I saw… I'm trying to, yeah.
Thanks, Christophe, for, for all the comments. I'm processing them from, like.
Like, almost 2 hours now, so yeah, it has been progress.
I thought that I will make sure to address all the comments and delete everything and double-check everything before this meeting, but I was unable to.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 04:52 No worries.
**Robert Pająk (Splunk Inc.)** 04:53 Pause.
Yes.
maybe I'll be able to address all the comments before the spec meeting.
But no promises. Christophe, is there anything that you want to call out here, or not really?
Apart from the commands?
**Christophe Kamphaus** 05:17 I think I'm most curious about… why… What is different here for… The security boundary.
Because the environment, the parent process controls it.
So… it could enable tracing anyway, and it passes through the SDK config.
So, why would we use Mode off by default.
**Robert Pająk (Splunk Inc.)** 05:51 Yeah, I was also getting back and forth about it.
I'm just, and I'm not 100% sure if my reasoning here is good. I do not remember with who I was discussing it and talking.
Yeah, the issue is… was, like.
that, I was not sure if enabling this by default and putting… propagating it, you know, further, kind of like, you know, enabled unbounded the right security choice, but then later I thought, we are doing the same for bag… you know, for baggage, for other propagators.
Then, as you say, maybe my assessment is not correct, So I'll probably… I'll probably, you know, think about the second time, and maybe do it just by default.
For .NET, there were also performance reasons why I didn't want to do it by default.
Enabling it for automatic instrumentation is hard, but yeah, this is a different, you know, this is a different thing.
why I do not want to enable this for .NET.
Because it's, yeah, it's affecting all tracing.
Basically, to enable it for auto-instrumentation.
NET, but it's a separate, it's a separate reason.
But for the security reasons, I think you may be right.
**Christophe Kamphaus** 07:16 And also, if a parent knows that the child might not be fully trusted, it can always just not propagate it.
Yes.
**Robert Pająk (Splunk Inc.)** 07:30 You're right.
**Christophe Kamphaus** 07:34 Sorry. Yep.
**Robert Pająk (Splunk Inc.)** 07:36 So probably I will change it.
I was just going back and forth here a few times.
**Christophe Kamphaus** 07:42 Yes, there was a big discussion you had with Severin.
**Robert Pająk (Splunk Inc.)** 07:47 Yes.
**Christophe Kamphaus** 07:47 No longer than the issue is the div itself.
**Robert Pająk (Splunk Inc.)** 07:51 Yeah, it was… yeah, exactly. Some of them was, you know, AI-assisted, or even AI described, but there was also a lot of in my head, as well.
Nope.
**Christophe Kamphaus** 08:08 In any case, I would be happy to check any changes.
**Robert Pająk (Splunk Inc.)** 08:13 Okay, I will make it to the draft portion for now, because I will address your comments, and I'll also probably, change the defaults back to enable everything, but yeah.
I will need to think it, you know, first time.
**Christophe Kamphaus** 08:27 regards to…
**Robert Pająk (Splunk Inc.)** 08:29 Thank you.
**Christophe Kamphaus** 08:30 You're welcome.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 08:37 Alright.
And then here's your pull request, Christophe.
**Christophe Kamphaus** 08:43 Yeah, it's a big one as well.
I already showed it yesterday to SemConv, and they had some good feedback.
It's also heavily, aided by AI.
I did a few iteration rounds on it to already iron out some Issues.
I also created a collector prototype.
recombuilt.
to take all the events and emit a span based out of it.
So, yeah. If you could take a look, that would be great.
One thought I… a question I have is… Would it make sense to also add an option?
Keep emitting in-progress bands, so basically a span without, duration.
for those backends that support it, so not enabled by default. It would be an option in the Connector.
But then it could emit those for backends that support it.
Good morning.
Gordon.
**Robert Pająk (Splunk Inc.)** 09:59 Could you repeat? I'm not sure if I follow. If the backend… what do you… what options?
**Christophe Kamphaus** 10:03 Are we talking about? So, as far as I know, having spans without a duration It's not, not valid OTLP.
But some backends do support it.
and consider it as an in-progress ban. I think it's DEPA that does it.
**Robert Pająk (Splunk Inc.)** 10:24 Alright.
**Christophe Kamphaus** 10:26 So in those cases, the connector could emit spend like that. I haven't checked if the collector supports that.
What's that?
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 10:37 I don't think the collector supports it, but
**Christophe Kamphaus** 10:41 I could take a look.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 10:42 Yeah.
**Christophe Kamphaus** 10:45 Yeah, so for those backends that would support in-progress bands, Might be a nice option.
**Robert Pająk (Splunk Inc.)** 10:53 To be honest, I would probably suggest keeping out of scope of this PR, because it might be too controversial, maybe adding this opt-in as a separate PR, you know, after this one is merged, just to ensure that it's not… I don't think, you know, it's a must-have to add these life cycle events, and I think that it may, you know, it may just prolong these PR and discussion. What do you think, Christophe?
**Christophe Kamphaus** 11:19 It would… yeah, I agree, I would not put it here in CSAM Conf PR.
**Robert Pająk (Splunk Inc.)** 11:24 Yep.
**Christophe Kamphaus** 11:24 be collector only.
**Robert Pająk (Splunk Inc.)** 11:26 Yes, I see.
**Christophe Kamphaus** 11:27 And maybe I would… Yeah. Even in the collector, I would do two PRs, one.
to set up the skeleton of the CICD event connector.
A second one to… I think you did it at… That way, as well, Adriel for the GitHub receiver one to set up the skeleton.
One for the implementation.
So I would do a second implementation PR for… the CICD events connector I have now.
And maybe then a third one, if we would go for… In progress months.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 12:11 Yeah, they prefer small batch delivery, for sure, on the collector's side of the house, so… skeleton PR, and then small implementation PRs to validate correctness and stuff, if you're actually going to contribute it.
Which is awesome.
**Christophe Kamphaus** 12:27 Yeah, I think… If we do go for CICD events like this, it would make sense to have it in the collector.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 12:42 So are you doing it at the, like, connector level only? As in, like, you just use a webhook or receiver and send arbitrary events to it, and then the connector figures out From there?
**Christophe Kamphaus** 12:52 It's lock records, so… It's, it's not a webhook receiver, it's just a regular.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 13:00 No, just the OTL pill, OTLP one.
**Christophe Kamphaus** 13:03 Yeah, regular OTLP logs.
But events, so it's structured data, it has an… Event name.
And based on that, the connector figures out which events are for it.
And, pixels.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 13:23 Cool.
Anything else on this one?
**Christophe Kamphaus** 13:43 No, not on this one.
I had some other… topic to discuss. I didn't put it on the agenda.
But, I proposed a talk with, What's his name again?
Alberto's name, sorry.
So what?
We are… we proposed a talk, on updates about CICD SemConv.
for Foston.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 14:26 Cool. What's Dotan, I assume?
**Christophe Kamphaus** 14:27 Yeah, yeah, yeah, it's Doughton.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 14:30 Cool.
Cool, cool, cool, cool.
**Christophe Kamphaus** 14:32 And if all goes well, We would like to do a demo of the, Cicd info.
OpenTelemetry.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 14:48 Cool.
It's kind of like, you know, still where it's at right now, in terms of where the data ends up.
We do have, of course, the environment variable context propagation mechanism, coming through GitHub Actions now, so that is, that is there from the dashboarding stuff, so we can see those, those, Shared Workflow Traces.
But in terms of, when is Foston?
**Christophe Kamphaus** 15:18 Start of February.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 15:21 Okay. I have no idea, based off of current bandwidth of myself and the other folks who were talking about the tracing from the OpenTelemetry.io website.
Because it's been, like, difficult to get, schedule a time to actually meet with them to figure out, like, how we want to proceed forward.
So I don't know if, like… the more open version of that would be ready by February?
But, you know, in the past, we have, like, in the last CICD update, talk we did in KubeCon EU 2025.
We were… we showed both, you know, so… two different… tools that we had the information in, so it was, like, it's not a big deal, as long as you just kind of gloss over the fact of, like, where the data lives, and you just show the traces, and you're very careful about, like, not supporting the vendor.
Directly.
**Christophe Kamphaus** 16:18 Yeah.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 16:19 It's… it's, I mean, we did it no problem. No one… I never heard anything about it, so I'm sure it's… I'm sure it's fine, as long as you just, like.
And it's like, look at the amazing thing that this… this vendor is doing, right? Like, or, like, really championing them.
**Christophe Kamphaus** 16:34 So, I will, I will pay attention to that.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 16:39 Do you have the ability to log in, for now to experiment?
**Christophe Kamphaus** 16:43 No.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 16:44 I don't have that.
**Christophe Kamphaus** 16:44 exists yet.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 16:46 Alright.
Send me your email, and I'll give you access.
Have you seen the traces?
**Christophe Kamphaus** 16:53 Yeah, you showed some.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 16:55 Okay.
Okay, cool.
Nevermind.
**Christophe Kamphaus** 17:07 So, yeah.
I'm happy to help there as well.
But yeah, let's, let's see when we can have the meeting to discuss the infra.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 17:27 Yep, sounds good.
Alright, anything else?
**Christophe Kamphaus** 17:35 related question to that. I think you mentioned it before, but the GitHub actions are not reusable yet, if I remember right.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 17:50 Mmm… What do you mean?
**Christophe Kamphaus** 17:53 Can we reuse the… GitHub Action or GitHub Workflow to… To have the transparent sense.
See, deterministic trace IDs.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 18:15 So… Yeah, let me… let me explain how it works, and maybe that… maybe that'll answer the question.
Stay.
Sorry. So… Yo, we're getting, like, all… events, or, you know, yeah, all GitHub events.
Right.
And that's the top-level traces that go into the steps, but then nothing is beyond that.
So the workflow we instrumented, to get the… to use environment variable context propagation Is the pull request dashboard one?
And the way it's… it's interesting… so, the pull request dashboard is calling Python scripts, essentially, that does all the heavy lifting.
And the action, and so we're just making sure that we export the trace parent.
And pass in the environment variables.
Now, this portion right here could be, like, reused all over the place, right? Like, for anything that runs a script, so think, like.
In the OTelContrib repository, they use… they run a bunch of make commands. Like, we could, you know, wrap those make commands with hotel CLI and just make sure that.
These variables are exported, and we'll immediately get the sub-level tracing from MakeStuff, right? Or any custom script they write, any… there's, like, other Go stuff that they have that is just, like, Go utilities that are compiled.
as part of the action, and then run. Like, all that stuff can be instrumented in this way, but this is not, like… you'd have to actually codify this in, right?
GitHub 1 doesn't, like.
provide you these things by default, not even at all, actually. Like, you have to… Set up some of the base config, but once you do that, it's there.
But in terms of, like, a dedicated action that just, like, sets this for you, so that you can run anything in the run command, we don't… we don't have that in, in the OpenTelemetry community at this point in time.
**Christophe Kamphaus** 20:40 I think it would be nice to have said.
Agreed. And to instrument more workflows that way.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 20:48 Yep.
Erude…
**Christophe Kamphaus** 20:51 One question here. I see the step name.
Does it emit a dedicated spend for that?
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 21:03 So the step name is used as part of the deterministic ID.
Creation.
And so, This is actually just matches that, so that when you go and do the building of the trace parent.
I'll show up in the right place.
**Christophe Kamphaus** 21:23 Okay, I get it.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 21:25 Yeah.
**Christophe Kamphaus** 21:27 the GitHub receiver emits the span.
for it.
And then the transparent needs to match it.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 21:36 Yeah, so, yeah, exactly. Like… this stuff itself has its own span that comes through GitHub events.
And then, like, this is the sub-span to this. And so, like, to be able to have the right associated trace parent for this thing.
It has to know this information.
**Christophe Kamphaus** 21:57 Okay, yup.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 22:00 Yes, it,
**Christophe Kamphaus** 22:02 And that's not something… Makes me sad.
automate, because the step name is not otherwise exposed, I assume.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 22:11 Yeah, it is, it is… it hurts my soul, for sure.
This is just a byproduct of the architecture of GitHub, so… But when you do it, it ends up… Looking like this.
So… For example, here, right, like… This is how it associated with that.
This is the running of the on-queue dashboard. Bye. There's some other ones, too, that are,
**Christophe Kamphaus** 23:18 So that is from the Python script itself.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 23:22 Yep.
**Christophe Kamphaus** 23:22 Okay, and so if that one had internal spans, we would… oh yeah, it's here.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 23:28 Yep, just like this right here, right? So, like, all the blue are, like, from the GitHub receiver, and all the green are the actual… stuff.
**Christophe Kamphaus** 23:37 Nice.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 23:50 Alright, anything else?
**Christophe Kamphaus** 23:57 No, nothing comes to mind. Oh?
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 24:06 Alright, well, cool. Yeah, enjoyed talking to y'all today.
I'm sorry my bandwidth sucks, please continue to, not wait on me to do things. So, I definitely appreciate all y'all's hard work.
And pushing full steam ahead. So, if there's, like, something super pressing that you feel like, hey, like, Adriel might have a valuable comment.
Probably doesn't, but he might.
I really want him to weigh in on this, like, feel free to, like, ping me to death.
Send me Mean Emojis, and say, get over here.
I'm happy to do that, but you guys are way smarter anyway, so just keep doing what you're doing, because it's working, and just appreciate your hard work.
**Christophe Kamphaus** 24:53 Maybe, if you have some good feedback, what we learned during the CICD SemConv.
then Dotana and I would definitely appreciate it.
**Adriel Quinn Perkins (W.W. Grainger, Inc.)** 25:05 Cool, yeah.
I'll try to add that to a to-do list.
Alright, y'all have a good, good rest of your day. We'll talk to you later.
**Christophe Kamphaus** 25:16 Yeah, too.
See you.
**Robert Pająk (Splunk Inc.)** 25:18 Joe?
**Carlos Alberto Cortez (Dash0)** 25:18 Nope.
