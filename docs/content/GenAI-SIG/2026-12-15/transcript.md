SIG: GenAI SIG
Date: 2026-12-15
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 10:44 Hey folks, we'll get started in a minute.
These were from last night's meeting with the Alibaba folks, I'll all raise them.
Let's… Let's start with, omer… I see you. Hey!
**Omer Aplatony** 12:09 Hey, how are you? Can you hear me?
**Trask Stalnaker (Microsoft Corporation)** 12:11 Yeah… Welcome.
**Omer Aplatony** 12:14 Hi, Nick. Thank you, thank you.
And so, we… Niran and I, I think, like, it was 2 months ago, we discussed with you about our new project, one of these projects, called Model Serving Signals.
And we… I just wanted to catch up with you and show you what we've come so far, and… How… what work we actually did in the last two months.
So, this is the report, you can see, and… Do you like that?
Would you like to share? Yeah, yeah, yeah, yeah. Just give me a minute, Show.
I think you can see my screen, right?
**Trask Stalnaker (Microsoft Corporation)** 13:06 Yes.
**Omer Aplatony** 13:08 If it's too small, just let me know, because my screen is white.
So, this is the repo, it's another Kubernetes 6.
And we currently have a lot… I mean, relatively a lot of new contributors to this report. And we have… maybe I can just click on the… on the website, as you can see, this is the design we've come up with. So…
**Trask Stalnaker (Microsoft Corporation)** 13:35 Could you just, kind of, like, high level for everyone, the project.
**Omer Aplatony** 13:39 Busy.
Yeah, yeah, this is just what I'm trying to do, yeah. Okay. So, basically, you have… we have, like, many models servers, right? We have VLM, we have SGLAN, we have Tensorality, we have a lot of new models serving in the ecosystem right now, and each of them has a different metrics.
That they publish to clients.
So, for example, SG long as something called end-to-adquate latency seconds, for example.
Okay, this is for SGLANC.
VLLM, on the other hand, As a different kind of metrics.
So, different methods as different semantics.
And as different… I mean, you as a user, if you have many different Model 7 sign signals in your cluster, in your workload, whatever, you can't scale or do anything Based on general metrics.
So the idea is that we can come up with some kind of exporter that you can plug in in your model server, for example, VLM, SGAM, Azeloti, whatever.
And it translate those metrics into a GenAI semantics that… Are basically identical between each modal sample.
So, you could plug it into VLM, SGLang, the salty, it would be the same.
In terms of both semantics, and in terms of… No, of the name itself of the matrix.
So you know that GenAI request that duration will be identical for each model serving signals, I mean, for each workload.
And so, we… come up with… this is the architecture, so… Just explaining. We have the… I mean, you have kind of a router, and you have auto-scaling, and some dashboard, and this is your vanilla engine container, I mean, VLM, as you know, and you want a cycle container, which scrap the matrix, and publish a unified metric contact with your clients.
Which can be auto-scaling, router, dashboard, etc, etc, etc.
So, we've come up with… Until now, we work on 3 different engines.
SGLANG, token speed, sensuality, and VLM.
And we had a lot of new contributors from many different companies to explore a new Emm… New metrics they want to publish, and new metrics they want to… to consolidate into our repo.
So, as you can see, we have a lot of… a lot of content here, I'm not gonna read it, but… There are a lot of leaders in, yeah, and the cool stuff we've come up with… maybe I… Yeah, don't remember our with it. Let me just show you a little… Yeah, we've got… we made… one of our contributors made a final dashboard.
So you actually see that you can have different kind of engines in your cluster, and you can have one Garfana dashboard for all of them, so you don't need to tweak anything, you don't need to do anything else, you just deploy it in your cluster.
And you can actually see the entire… I mean, and what we have so far, right? But this is the current state of your model server in your cluster.
Which is very cool. Here you can see we have SG line in terms of the FALM, and you can see the different types of metrics in one graph.
Which is very neat.
And so, this is just what I wanted to present here, and… We have a lot of, as I said, a lot of new issues that have been discussed so far, so if anyone wants to join and share their opinion, and we love your support as well.
To add a new signal… add a new signal? To discuss about the stuff?
We'd be very happy to… to get you on board. So… This is my, my session's second.
**Trask Stalnaker (Microsoft Corporation)** 17:55 Very nice. Let's see, so, as far as, Have you looked at the… are you using the Weaver tool yet to model the metrics, sort of using the same YAML tooling, the same… Semantic dimension tooling that we use.
**Omer Aplatony** 18:20 So, we try to follow your semantics, yeah? I'm not sure if we have any tool, but we have a discussion with all the folks to… to, first of all, get on metrics that's already been discussed and agreed upon, and get those first, but we have a lot of metrics that Haven't been discussed.
So we need to come up with a new matrix.
So, the idea is to have you in the loop, right?
**Trask Stalnaker (Microsoft Corporation)** 18:48 Yeah, so there's kind of this option of, federating the semantic conventions where you can use the same tooling and the same, So the way with the YAML files and the generation of the markdown files and all of that that we do, you can do that kind of locally for the metrics that you're defining.
Which has the advantages of there's, various kind of policies and things that get enforced, then… And it makes it… it's… Follows, kind of, the way that we document it.
Which leads to potentially two different… I mean, there's kind of two different avenues here, long-term. One is bringing them into… this repo where having them in the same format would help there already. the other is potentially For, serving models, model serving, like you're doing, that that could be, you all could own the semantic conventions for that, and we're starting to kind of document, Other people's registries, that live out there.
Since you all have a good, kind of, you all already have a vendor-neutral area and a kind of a good community of people who are interested and engaged in that topic.
Either, either… options we would be happy, you know, discussing further. I just wanted to throw out, if you take a look at the tooling, that's something that is interesting, To try out.
You know.
**Omer Aplatony** 20:44 I mean, just behind the…
**Trask Stalnaker (Microsoft Corporation)** 20:45 Oh, yeah.
**Omer Aplatony** 20:46 Yeah, just drop a link to the…
**Trask Stalnaker (Microsoft Corporation)** 20:49 Honestly.
**Omer Aplatony** 20:49 doing so, because I have what I want to…
**Trask Stalnaker (Microsoft Corporation)** 20:52 Yeah, so… we… Basically, we owe, we owe documenting this, What you can look at is, sort of, how… We… some of the repos in OpenTelemetry have… done this.
Already… And so… Just dropping some links here.
The tool that it's using is… Weaver here.
Which defines… the YAML structure for semantic conventions, and then there's also… Weaver packages here, which… Yeah, and we do owe a documentation on how people can get up and going on this. It's on our… it's on somebody's to-do list.
**Omer Aplatony** 22:03 Yeah, I'll take a look, thank you.
Nice.
**Trask Stalnaker (Microsoft Corporation)** 22:10 Thanks for sharing. Anything else you wanted to… Call out for folks.
**Omer Aplatony** 22:15 I don't know, if it's interesting, then someone finds it interesting, please, you know, feel free to open an issue, SAP, or whatever, and reach out on Kubernetes Slack.
To me, O'Neill, we'd love to… Ethical support is.
**Trask Stalnaker (Microsoft Corporation)** 22:32 Alright.
Oh yeah, I will share… Back… Next topic, we've got, the Millen Dillon Python release this week.
**Dylan Russell** 22:56 I'm not sure if Ludmil is here, but yeah, we were thinking of doing a release this week, because it's been a while.
Trying to think of the important changes that are in it. There's so many changes that are in there.
**Trask Stalnaker (Microsoft Corporation)** 23:13 I've seen the activity on that repose.
A lot.
**Dylan Russell** 23:20 Yeah, I think we may include some breaking stuff, like the metric renames?
Like, the token usage… metric, I think, is changing somehow. Like, we're getting rid of that.
But yeah, I'll, I'm taking a look, and maybe I'll summarize that somewhere. Maybe in, like, the Slack.
**Trask Stalnaker (Microsoft Corporation)** 23:56 Sounds like a good plan.
**Aaron Abbott (Google LLC)** 24:05 Is there anything in particular that needs to go in first, or something we're waiting on there?
**Dylan Russell** 24:13 that… there is the PR out for this token metric stuff, so I think we have to decide on that, if we want that to go in, this release.
Bye.
**Aaron Abbott (Google LLC)** 24:30 Happy to, click the buttons to do the release, if you can… Just help me figure out what, what's waiting and stuff like that. But yeah, sounds good.
**Dylan Russell** 24:43 Cool.
**Trask Stalnaker (Microsoft Corporation)** 24:49 All right. And a quick reminder for everyone, if you haven't seen, all OpenTelemetry Meetings are going to be canceled for next week and the week after that.
Will include us.
Alright, Arjun, let's see, do we… do I see Arjun here?
**Rajesh Soma** 25:19 As Arjun… hey, Rajesh here, as Arjun is traveling, I'm here to represent him.
Cool.
Right, so, on this particular one… So, I'll be working, I'm working closely with Arjun on the draft PR, 844.
So… Basically, when a tool call needs an approval.
There's no dedicated record of that decision.
If the call is denied.
then there may be no execute tool span, right? So the denial, if… as we don't have that, the denial can vanish.
So here, the draft adds… a GenAI authorization session at an event.
and puts the station ID on the alert tool span.
At recommended level.
We need the direction and, a maintenance sponsor.
we are not asking for a match today, just, we wanna, discuss on this topic.
That's what, Arjun asked me to represent.
**Trask Stalnaker (Microsoft Corporation)** 26:41 Alright, so it would be an event… with a decision ID… And then you would link that from the tool span.
**Rajesh Soma** 26:56 That's right.
**Trask Stalnaker (Microsoft Corporation)** 26:57 Okay.
and… What kind of, A reference scenario? Like, what kind of…
**Rajesh Soma** 27:07 Even.
**Trask Stalnaker (Microsoft Corporation)** 27:09 libraries… Kind of support this… Today…
**Rajesh Soma** 27:26 So, you're talking about, Even we explored, why an event and, you know, why not, only attributes on the tool span?
Even that won't scale.
**Trask Stalnaker (Microsoft Corporation)** 27:44 I guess I, the… kind of the first thing I'd like to understand is, What?
So the reference scenarios, if we look… Here… Let's see what… So pedantic.
Okay, so this is the only library that has, sort of, the… Decision…
**Rajesh Soma** 28:32 Yep.
**Trask Stalnaker (Microsoft Corporation)** 28:42 Yeah, I mean, kind of the first step is, you know, to get the PR ready, for review. Right now, it's still in draft.
And… Then, you know, once you move it into ready for review, you know, you'll get some, co-pilot reviews on it based on, kind of, our standard repo guidance.
And, work through that.
Yeah, Aaron?
**Aaron Abbott (Google LLC)** 29:18 Yeah, I… I was gonna ask… I was gonna maybe look at the reference scenarios, I think that's a good point.
I'm curious about what other frameworks do, especially ones that have, like, native instrumentation already. So, like, Bodantic AI, Other ones… so I know a lot of times Human in the Loop is represented as, like, a separate tool call.
I mean, it kind of depends on how the agent works, but yeah, I think you mentioned, like.
it doesn't scale to just use a span attribute on the executeToolSpan. Could you say a little bit more about that?
**Rajesh Soma** 29:55 Right, when you say that on the attribute, right, attributes, especially on the tool span.
Will help the alert path.
But they do not solve that denial path.
A denied, call, whenever a call is denied, that may never create an, you know, the executor will span.
That's why the placement is our first question today.
What should carry the dash and record? And there is no tool span.
A log-based event.
With some trace context.
Or an event on a parent span.
or another home.
So here, the destination ID on the tool span gives the join, For the alert path.
If the SIG prefers, a different placement.
We'll follow in that direction, too.
**Aaron Abbott (Google LLC)** 30:48 Okay.
would it be… I mean, I know it depends, kind of, how the agent is structured, but would it be helpful to see how long an authorization took if the user's reading the information and then responding to it, or some other automated tool, for example?
**Rajesh Soma** 31:04 Right, right.
**Aaron Abbott (Google LLC)** 31:10 Sorry, it was a question. Would it be good to see the duration for, like, an authorization? Would authorization make sense as a span? For example, like.
A lot of times you see agents with, they invoke… an LLM to help make it, like, an automatic decision, or they prompt the user for human approval, and then it might take some time. Is it helpful to see that as a spam, potentially?
**Rajesh Soma** 31:34 That's right. That's the plan. Based on the… we want to take the feedback from the SIG, how we want to proceed with that. Here, based on the destination ID, in today's set, if… once the destination ID is approved, then you… if that dictionary is still valid, then the next approval will automatically take place.
**Aaron Abbott (Google LLC)** 31:58 Okay, maybe I'll… maybe I'll take a look at the, the PR to get some more details, but yeah, thank you.
**Rajesh Soma** 32:06 Yep.
**Trask Stalnaker (Microsoft Corporation)** 32:10 Yeah, Nikhil.
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 32:12 Hey, hey folks. So Rajesh, I… I think there was something similar, like, called a guardrail span?
That also… Represented, you know, like.
Why something did not run, essentially.
Right, so… maybe you can take a look at that as well, so… I don't know if it ever got merged, but… Let me see, there's, like, a few… looks like there's a few employees.
**Trask Stalnaker (Microsoft Corporation)** 32:43 So, yeah…
**Rajesh Soma** 32:45 You said that Gardel Span?
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 32:48 Yeah.
**Rajesh Soma** 32:49 Yeah, let me… yeah, let me go through this one. Let me have a note.
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 32:53 I can, put it in the chat.
So this is the original one, and looks like there is a… Updated one, or, like, the… The one pointed to this report.
**Trask Stalnaker (Microsoft Corporation)** 33:10 Yeah.
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 33:12 Yeah, successor of Nag… yeah, this is the one, yeah.
**Aaron Abbott (Google LLC)** 33:17 I think, for one thing, this was mostly intended to be, like, a guardrail service, where somebody pre-configures guardrails, and then, Not necessarily, like, a service, but kind of, not human… not human-based authorization, if that makes sense.
But yeah, we… I do see how there could be some overlap here.
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 33:39 Right, yeah, I think, how we, at Microsoft, also, we're kind of, doing this, where we are… Recording both, agent, what do you say, like, if there's a… like, if there's a block for agent execution, right? Like, harmful content or whatnot, right? So, we are kind of using a version of this, today as well.
I don't know, it might align with the execute tool as well, so, yeah, just sharing it.
**Rajesh Soma** 34:25 Yeah, I took the notes, I'll go through this one, and if you have any questions, just I'll draft out there.
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 34:36 Sounds good.
**Trask Stalnaker (Microsoft Corporation)** 34:38 Cool. Thanks, Arjun.
Next, we have… Endre…
**Endre Sara** 34:48 Hi, Trask. Thank you. So this is going to be really easy and quick, because, Ludmila answered my question on the Slack thread. So this was just a confirmation, because I was reading the GenAI spans some of the conventions for server address and actually server port, and it says that it has to be the, provider address, but when you go through a gateway, the client who generates the GenAI span would not know… it would only know the gateway address, so I just wanted to clarify that… that representing the gateway address in the server address field is actually fine. And I guess if you're going straight to the provider, that would be the actual provider address, but whatever the client is communicating.
With… I am making another contribution to, cage and substrate to populate this in the generated spans, and that is the only information I have, and turns out the information that I need, so I wanted to make sure that what I'm doing is consistent with some antico mentions, as long as we're all on the same page.
It's good.
**Trask Stalnaker (Microsoft Corporation)** 36:01 Yeah, so the only time when the server address server port isn't What you're, like, directly connecting to is… In the case of, like, a proxy, where you, like,
**Endre Sara** 36:18 parentheses.
**Trask Stalnaker (Microsoft Corporation)** 36:18 You configure a proxy, and then you connect to something else through that proxy.
The server address is supposed to be what you're connecting to through that proxy.
So, I mean, Gateway, like, I guess you could think of it like a proxy, but it also… Isn't in the sense of… it's not like you're giving it the You don't… as you said, you don't have that. You don't know, even know.
what the final destination's going to be.
**Endre Sara** 36:50 Yeah, so what I'm trying to suggest, and I think that we are on the same page, is that whatever the client thinks it's connecting to is what should be in the server address. If the client specifies a base URL, and that base URL is a address of a gateway, then it should put that address into the server address.
If it specifies some other address, but it goes through some transparent firewall, it has no clue what it is, it cannot possibly Do that. But whatever the client is trying to connect to.
is, I think, what it should be in the address.
**Trask Stalnaker (Microsoft Corporation)** 37:29 That makes sense to me.
**Endre Sara** 37:30 All right. I don't know if we need to clarify that in the SEMconf, but I'm fine with… Thank you for helping me confirm that.
Yeah.
**Aaron Abbott (Google LLC)** 37:43 I was gonna ask, what does the SEMCOM say today?
**Endre Sara** 37:46 Yeah, the SAMFCOM says that it should be the provider, or… which is not exactly… how I read this?
**Trask Stalnaker (Microsoft Corporation)** 37:57 Yeah, it could, I mean, it's worth if you… it's worth trying to send a small clarification PR and see. Sometimes clarification PRs… They're, like, make a lot of sense, and they're, you know, but sometimes they'd end up opening a can of worms.
There's also… generally, the server.address, is defined over in the core semantic conventions.
**Endre Sara** 38:25 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 38:25 And so that's sort of… what I'm… Leaning on as far as what.
**Endre Sara** 38:31 See?
**Trask Stalnaker (Microsoft Corporation)** 38:32 It means over there in terms of proxies and logical connections.
**Endre Sara** 38:36 I am guessing, I wasn't involved in the creation of the GenAI, but it looks like that the server address sentence in the GenAI span is a copy of the main server address specification from SAMConf, which sounds logical.
I don't want to open a can of worms, and I don't want to argue with the main GenAI convention, but technically, I think in any case, if the client doesn't know.
what it's… if the client knows exactly when it's collecting to, that's the only thing that he can put into a spend attribute.
**Trask Stalnaker (Microsoft Corporation)** 39:17 Yeah, I mean, technically, so we have network peer address, that's what we call it, which is the direct… Network peer, so there… that's what we would do in a proxy situation.
Where the network peer address would be the proxy, and the server address would be… but server address is really important, and so leaving that out isn't… Good.
**Endre Sara** 39:48 Okay, so let me just specifically focus on the gate-based scenario, not a proxy scenario, but gate-based scenario, and let me propose something as a clarification in that sentence, and it doesn't have to be a bigger cut of verbs than it should be.
**Trask Stalnaker (Microsoft Corporation)** 40:03 Sure, sounds good.
**Endre Sara** 40:05 Thank you.
**Trask Stalnaker (Microsoft Corporation)** 40:15 Just briefly, Steve from iVov brought up a couple items that he was hoping to get feedback on.
Genai task ID… As basically a generalization of the A to A task ID, they've got a couple of use cases here, Multica and GrooveAI.
I think I'd suggested just going ahead and, sending the PR to see what that would look like, generalized, and so we can see the reference scenarios, etc, that… It felt like if it's… If we've got 3… places that have a task ID and they're all semantically equivalent, then… It could make sense to promote that to a general attribute.
And then GenAI User ID, Which I think this PR is moving along.
We've hit the end of our agenda. Any, anything else anyone wants to raise today?
Oh, Rajesh, yes, I'm reading your… Chat.
Yes, yes, please go ahead and mark the PR ready for review. We tend to ignore PRs that are in draft.
**Rajesh Soma** 41:58 Sure, thanks a lot.
**Trask Stalnaker (Microsoft Corporation)** 42:00 Yeah.
Alright, well, enjoy, enjoy whatever the next couple of weeks… Rings for everybody, whether it's time off or just some quiet time from other people having time off.
and, yeah, no, no… Open telemetry Meetings, so… See you in the new year.
**Aaron Abbott (Google LLC)** 42:36 Awesome. You too, Trask. See you next year.
**Trask Stalnaker (Microsoft Corporation)** 42:39 Bye, y'all.
**Rajesh Soma** 42:41 There you go. Bye.
**Nikhil Chitlur Navakiran (Microsoft Corporation)** 42:42 Thanks, everyone. Bye.
