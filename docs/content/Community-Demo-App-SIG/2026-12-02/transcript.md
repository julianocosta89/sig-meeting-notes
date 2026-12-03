SIG: Community Demo App SIG
Date: 2026-12-02
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Juliano Costa (Dash0)** 02:31 Hello, hello!
**Som Banerjee** 02:33 Hey, Juliano.
**Juliano Costa (Dash0)** 02:35 How are you?
**Som Banerjee** 02:37 Very well. How are you today?
**Juliano Costa (Dash0)** 02:39 I'm good, I'm good. Yeah, nice to finally meet you. I've been… I've been seeing you on the recording.
And I'm making notes for the last couple of weeks, but I… I haven't joined, the last two weeks, so…
**Som Banerjee** 02:56 Awesome. I, I, I… Kind of, took interest recently, and, that was because, Of an interesting debate with an observability company.
So, so they're, they're into agent observability, and what I understand is a lot of the effort of coding agents, has moved to observability, because, you know, we're using, Coding agents to… to… to create agents.
and, a lot of times, not really… Reviewing the code all that much.
So kind of the… the push has moved to agent observability, and I'm trying to kind of get a hang of how That can be any better.
Yeah.
**Juliano Costa (Dash0)** 03:58 Cool. Well, welcome to the… to the demo.
Hope you'll find out. Yeah.
Hope you'll find it useful.
**Som Banerjee** 04:08 Oh, yeah.
**Juliano Costa (Dash0)** 04:09 I feel that we… we still need to evolve a bit on that, on the demo itself, but yeah, I mean, it's there. We have something, right?
**Som Banerjee** 04:21 Yep, yep, absolutely, yeah.
**Juliano Costa (Dash0)** 04:27 Cool.
**Som Banerjee** 04:29 Srinjoy.
Ain'.
**Srinjoy Mukherjee** 04:36 Hey guys, hello.
**Juliano Costa (Dash0)** 04:41 I personally do not have much on the… On the agenda?
I have a couple of PRs… Ongoing with, some… some changes on the demo, and also, I'd like to cut a release soon.
To kind of ship this, those… Into a new… a new release, just because… everything that we have on main, we can build and run, but, the Helm charts, they usually are just updated on the demo releases. So, ideally, we have a release every now and then, so… some of the users are pinging me and saying, hey, when we are having a new release, so yeah, we should… we should do it. I have a couple of changes that I want to lend before that, but other than that.
I don't have anything to… to discuss. Do you guys have any… any topics that you would like to… To chat about?
**Som Banerjee** 05:55 I could chime in with, just a couple of things real quick. Oh, we have, Pratik. Yeah.
**Juliano Costa (Dash0)** 06:07 Hello there.
**Shenoy Pratik** 06:08 I learned that.
**Som Banerjee** 06:15 What I was, about to say, on the, on the topic of releases, Juliano was just mentioning, he's gearing up for a new release. So, one thing I noticed is, I was on one of the forks, off the branch, and I was mentioning this last week.
On that… that fork was on an older release, and when I… when I spun up that fork, what I realized is it pulled all the latest images. I… I also have an issue on this.
So… so it kind of has the demo version, tagged to latest, and it pulls the latest images.
And you kind of have to manually roll back to the older images, because that old fork only plays with the older images.
So, so yeah, That, you know, might be something, I mean, you know, one possible solution is to tagged the… Demo version with the release version, in the release CI process. So, you know, that's just a thought, and, you know.
We can kind of, probably.
Go over all the other solutions possible.
Yeah.
Let me quickly try to find that, PRN just post it here so that, you know, it's, You guys know what I'm talking about.
Bam.
It's 4387.
**Juliano Costa (Dash0)** 08:25 Or 387.
**Som Banerjee** 08:27 I just posted it on chat.
Along with that, I just had a two-week dashboard idea that I picked up from the… Gen AI, repo, so we can talk about that. I mean, I… I think Michael might have been the best person to comment on that, because he's been working on the issue dashboard.
But yeah, yeah, we can discuss that.
At some point.
**Juliano Costa (Dash0)** 09:09 I don't… I don't… remember?
if this was something that I made a mistake when I got the release 3.1.0, or… if we have never seen that before. So maybe it was a mistake, on my release process?
Because we have to do the things in the proper order, and maybe I did it in the wrong order, so then when I had the new… so, like.
I did the release, and then I published the… and then I pushed the update on the .env file. I think I need to do the update on the .env file, and then publish a release. So the order is important here. I'll take a closer look when doing the 3.2.0.
And, if, And, and see. I, I think we actually kept the… The latest on… On the demo version, because otherwise… everyone that is building, everyone that wants to run me.
Well, yeah, I don't know. I'll take a look into the history here, maybe I'm a bit lost. I honestly don't remember why we have demo version and imagie version.
So I need to… I need to… to take a look on when the decision was made.
**Som Banerjee** 10:51 Yeah, yeah. It's possible that, you know, they serve the same purpose, but kind of have different names in different places. Yeah, I… I haven't delved into that.
**Shenoy Pratik** 11:07 Rather, it's from the different branches, Even in 3.1.0, image version is still 3.0.0.
**Som Banerjee** 11:17 Yeah, yep, that's there.
**Juliano Costa (Dash0)** 11:20 Yeah, I think that one was my mistake when doing the release, because you need to… to have the . So, I need to update the .env, get it merged, and then cut a release, because then the release… the new version is part of the release.
So, it was just a… Order… Issuer.
Other than that, yeah, go ahead.
**Shenoy Pratik** 11:50 Just one question. Do we have the release step somewhere? Like a template or something?
**Juliano Costa (Dash0)** 11:55 Yeah, we do. It's on contributing.md.
So, it's just me being bad at following instructions.
Where is it? Yeah, making a new release is the last step of the contributing.md.
**Shenoy Pratik** 12:15 Amazing.
**Juliano Costa (Dash0)** 12:16 Yeah, like, first step, create a pull request that updates the image version.
That's funny.
**Som Banerjee** 12:24 Is it possible to bake this?
Yep, yeah, go ahead.
**Juliano Costa (Dash0)** 12:29 No, go ahead, I was just a mocking me.
**Som Banerjee** 12:34 We all have our chance to do that.
Is it possible to bake this into the, release process? Like, I mean, bake it into the release… Automation?
**Juliano Costa (Dash0)** 12:50 As of today, we do not have, release automation at all. I think that the most automated process now is the changelog thing that, Was it… was it you, Shenoy, that added to the…
**Shenoy Pratik** 13:05 Yeah.
**Juliano Costa (Dash0)** 13:06 Yep.
So this really helps, but, other than that, everything else is, like, manual.
And I mean, manual is not a thing nowadays anymore, so, like, you know, you just ask Claude to do it, and… But yeah, having some automation that doesn't… consume tokens. Maybe it's a better idea.
Because this is just a repetitive work.
So maybe we can just, like, pass the… The version and have it merged.
Anyways, yeah, we need to… to improve.
**Som Banerjee** 13:58 Also, posting the… the… PR tracker that I saw on, GenAI Semantic Conventions, repo, and… This is something that's offered by OpenTelemetry.
So… so it's kind of just a question of, Signing up for it.
and, and…
**Juliano Costa (Dash0)** 14:35 I mean, for… for… no, go ahead, go ahead, I don't want… No, no.
**Som Banerjee** 14:38 That, that's… that's… that was it, yeah.
**Juliano Costa (Dash0)** 14:42 I think on, on pull requests, activity, I don't think we have too, too much of, of an issue of keeping track on the demo. What we do have issues is keeping the issues up to date.
But Matt, created a nice dashboard for that, like, it is a project now under OpenTelemetry.
So, yeah, we have hotel Demo Triage.
Share here on the chart as well.
**Som Banerjee** 15:23 Yeah, yeah, so I saw that, and that's what, kind of sparked this.
**Juliano Costa (Dash0)** 15:30 Yeah, but, like, PRs, we are… I think we are good. I think the PRs that we have opened.
are… like… I think the only… we have two that are in draft, and the SIG one, we are waiting on SIG itself having a better versioning.
And, there is one for the Optin Storefront Assistant Panel here.
This other one is, like, structural change, so I'm curious about that. I actually pinged the author today.
But the authors are just, like, either waiting on… on the author, or, yep.
Waiting.
Well, I mean, I don't think we have anything, like, waiting to be revealed.
As of today, I… I think I pinged, Shenoy on… on the M Secrets PR?
And we do have another PR from me, improving the… the CI. Waiting on review.
Other than that, all the others are actually addressed, so, yeah.
Yeah, I'll have that to say that, I don't know if we need, a PR tracker.
At least.
Today.
If we see increase on number of PRs by… AI folks.
We may need, because then it's too much.
**Shenoy Pratik** 17:18 I agree, like, those dashboards are there today in collector contrep as well, and GenAI, as someone mentioned, but those are, like, very high frequency PRs that are coming in frequently. Contrib has a different issue where there are hundreds of components. GenAI has a different issue where it is still in development, and a lot of changes are coming in outside contributors. That's why these two repositories need them. For us, it is still… under 30 PRs that we get every week, out of which 20 are dependable, and 10 are human-driven. So, I think we should be good for now.
**Som Banerjee** 18:03 Cool. Yep.
**Shenoy Pratik** 18:09 part, some of that reminds me, last week we discussed, I had an action item for the AI part.
I started compiling the list, so Juliano, just to give you some pointer, I was going through our implementation of LLM service, and so there were Some gaps, on… what we could add from the latest GenAI semantic conventions.
So, that's what I was tracking. I got a list, with… my AI agent crawling through all the latest things merged in AI semantic conventions, but I'm yet to review on it before I post it in an actual issue that people can take it up, or, like, I myself can start working on.
So that's something that is pending, yeah.
**Juliano Costa (Dash0)** 19:03 Awesome.
Yeah, I… I… I did kind of the same with the C++ service.
We were using a cup of deprecated stuff, it was still working, I think, for… because of backward compatibility, but when building, we were getting all the warnings, but as… I think most of us do not build the images, we just run it. Nobody was actually seeing.
But then I updated this stuff, and then Claude even suggested an approach to… to clean the image even more, so I took it.
**Shenoy Pratik** 19:48 Hmm.
**Juliano Costa (Dash0)** 19:49 So, yeah, what else?
**Shenoy Pratik** 19:53 Thanks for adding that, bulky memory pressure stuff. I just need to check, Were the docs merged as well or not?
On that one.
**Juliano Costa (Dash0)** 20:04 I, yep, I think that they were merged yesterday.
**Shenoy Pratik** 20:08 Okay, cool. I'm not sure who… Oh, nice.
**Juliano Costa (Dash0)** 20:13 Talking about docs, I have two PRs on the docs that are ready to… to be merged. If you… if you have any… Anytime to take a look.
**Shenoy Pratik** 20:25 Good morning.
**Juliano Costa (Dash0)** 20:26 is the… Front-end browser update?
And another one is… For the changes on the product catalog. And I already have the ad one, as draft, so whenever ad, PR gets merged, then, well.
I was telling someone and, Srinjoy that working on some PRs to try to get the Hotel C PR from Cereal in.
But we had a couple of, kind of.
pre-steps that we wanted to ensure before merging CDOSPR.
Because we wanted to ensure that we had, like, a service using hotel config, so declarative config.
We had another service using Go.
manual configuration of the SDK, so that's the changes that I did on the product catalog.
And now, this other service from… from Serial, which is… what is it? Check out?
**Shenoy Pratik** 21:38 Okay.
**Juliano Costa (Dash0)** 21:38 So, checkout will now use the Hotel C.
So then we… we have, kind of, everything… Demoed on the… on the demo.
**Shenoy Pratik** 21:53 Quarter.
**Juliano Costa (Dash0)** 21:57 I think I, one thing that I… it was on my desk, and I haven't updated, was… The thing on the beat, that the guy from Suga raised.
I didn't understand the thing, so I was like, huh, maybe I'll just ask on a SIG meeting.
So, what is this action thing? Like, auction thing? Like, what the hell is that? I mean, the concept of having an uninstrumented service that does, like, calls to a public network or something that is not monitored. I got that.
But all the logic for that to happen, I was like, huh, what is this?
**Shenoy Pratik** 22:46 Yeah, from what I understood, they were trying to add some uninstrumented services, but also at the same time have something that is, like an external dependency.
Your auction service calls and external dependencies, and they want to use client spans to actually update the service map and see, errors from the client spans itself.
We will not get the external dependencies, server logs, service, server-kind, spans.
So that's what they want to actually showcase, and I told them the same thing. I told Andrewdin the same thing, that we have external dependencies today, so can we make use of them and then showcase the same thing in the demo, rather than adding new external service or uninstrumented service in?
So, yeah, that was my take, but yeah.
I didn't get to look at the latest on the issue itself.
I remember Kilik replied there and said that he's fine with existing Instrumentation's being updated with the current status right now.
Let me tick.
Yeah, I think that's it. Like, he was the one who mentioned it.
Imagine about it.
Yeah, in my opinion, we shouldn't add more services, unless they're adding, like, core true value.
But apart from that, the idea is good if we see anything in future.
Where we see some new kind of instrumentation that we want to do. This is a good service to add.
Yeah.
**Juliano Costa (Dash0)** 24:36 Yeah, the thing is that, like, we do have a couple of new SIGs, like, SIG, And… I think there is another one. Whatever. Anyways, if we add a new service, or even rewrite services.
with this new… with this new, SDK.
With them, we have a new service instrumented, and then that's not what they actually want to demo. They want to demo, like, a public external… Dependency. Something that we do not have visibility.
**Shenoy Pratik** 25:21 But for that, like, even today's, OpenAI calls that we do with the LLM service, that is the same thing, right?
Let me know if I'm not getting it.
Currently.
**Juliano Costa (Dash0)** 25:31 Yes, but then for those ones, you need to set your API And token, right?
Like, because as of today, if you run with the VCR, you just get, like, the cached response.
**Shenoy Pratik** 25:52 Hmm. Oh, that we can… that we can easily update with having a mock OpenAI service, and then go… go there rather than going to the actual one. Then… when you actually add a token, or API token, you'll see the same service map.
It wouldn't change.
**Juliano Costa (Dash0)** 26:12 Okay.
That's right. I see.
**Shenoy Pratik** 26:14 Yeah. We had… we had that with our older LLM recommendation service.
It used to actually make a mock call to OpenAI.
**Juliano Costa (Dash0)** 26:27 Yeah, true, we did have an instrumented service there.
**Shenoy Pratik** 26:31 Yes, yes, yes. We can replicate the same thing with VCR and, Yeah.
current LLM implementation by Felix. It shouldn't… it shouldn't affect a lot. It might need some changes, for sure.
Yeah.
**Juliano Costa (Dash0)** 26:49 So today, we have Agent, MCP, and chatbot, so we would need to remove instrumentation from one of those.
But if I'm not mistaken, what… like, each one of them have a different purpose in their Agentic workflow, so I'm not sure.
**Shenoy Pratik** 27:07 No, no, so we don't have to remove, any instrumentation from either of the servers. Whenever you make a GenAI call, your Python service, which actually is the harness, calls an external LLM call.
makes an external LLM call that goes to OpenAI.
So, instead of that external call, we just mock… we put a mock call there. So, it's an addition to existing flow. It becomes part of the current instrumentation.
We don't need to remove anything, as far as I know. We just need to change one of them, or a couple of them.
Yeah.
**Juliano Costa (Dash0)** 27:44 Okay.
Yeah. I can take…
**Shenoy Pratik** 27:48 a stab, if, if you want.
It should be.
**Juliano Costa (Dash0)** 27:53 Yeah.
**Shenoy Pratik** 27:53 Only thing is that I don't have, I need to get some… API token for the VCR. I don't have OpenAI access, I just use Claude from Amazon and other pieces. So, let me check if I can get something internally from Bedrock. I know they launched recently.
**Juliano Costa (Dash0)** 28:12 Yeah, I can continue the thing that they announced yesterday, like the…
**Shenoy Pratik** 28:16 Ergo? Yeah, I'm more than happy. I haven't tried it, but I just got the news during re-invent.
Yeah.
**Juliano Costa (Dash0)** 28:24 Has, like, a trillion tokens or whatever, it's like, yeah.
**Shenoy Pratik** 28:27 Yeah, yeah.
**Juliano Costa (Dash0)** 28:30 Cool.
**Som Banerjee** 28:31 Correct me if, I'm not thinking this straight, but I think, if you use an external LLM service, that's kind of already, you know, in the process of being standardized, right? So… So, there's kind of a format in which external LLM calls are made, you know.
what are the tokens, you know, what's your token budget, what's your cash limit, you know, what kind of call it is. So there's kind of a language around it already. I got the feeling, and I haven't looked into this service, but I got the feeling the… The intention here was to be able to understand… Requests and responses from a service that's not so well structured.
Could that be the… could that be a point?
**Shenoy Pratik** 29:32 So the current issue is… let's start with the actual issue that Andomin raised. He wants to showcase something that is an external dependency in the demo.
What we think is, rather than adding a new thing which is uninstrumented and has an external deficiency, let's use the LLM demo that we have. The current LLM demo, when you don't add an API token.
It doesn't call the XRL dependency, so what you're saying is just add a mock thing there.
And it will follow the exact way how the actual prod environment would look like when you add an API token. It'll actually make that external call.
Juliano's point was, if you don't add that token, you'll not see that. So I was just mentioning, we can just add that mock call, and that should be good enough.
But only thing is, when you change anything in the LLM service today, there is a VCR cache that you have.
For anyone who doesn't have a token. So we need to update that cache.
Yeah, that's… That's the only… thing that I need to do, yeah, in that case.
Yeah, but yeah, we will follow the existing mechanisms, as you mentioned. We'll follow whatever GenAI semantic conventions request for.
So they have an invoke agent operation name, there is an invoke chat operation name, so we'll use all those pieces itself, yeah.
**Juliano Costa (Dash0)** 30:58 If you want, Shenoy, I can try to run the demo tomorrow with my API token and call Of something, and just record, this, Ben.
So then I put in an issue like this pen, how it looks like when it calls an external dependency, and a screenshot or whatever, just a JSON from Jaeger.
And I think we can work from there.
**Shenoy Pratik** 31:30 Yeah, yeah, that would be helpful. I'll also try to find Niall, I surely think there is, internal OpenAI access, I just don't know about it. Or I haven't bothered to look into it till now.
**Juliano Costa (Dash0)** 31:42 If you… if you have clot… you do have clot or not?
Yeah, yeah, with Claude, you can… you can also set the… the Cloud, endpoint.
**Shenoy Pratik** 31:52 Oh, is it? I don't.
**Juliano Costa (Dash0)** 31:54 Yeah, yeah.
**Shenoy Pratik** 31:55 added, hopefully.
**Juliano Costa (Dash0)** 31:57 I think we even have a Cloud VCR, for Opus 4.7, or something like that.
**Shenoy Pratik** 32:04 Okay, then that…
**Som Banerjee** 32:05 Yeah, that's right.
**Shenoy Pratik** 32:06 I'm gonna turn it over.
**Som Banerjee** 32:09 I've tried, running this with, Open Router, And it went through. I saw a problem with Recording… the, recording a VCR from, that new model.
I couldn't really understand the problem, so I didn't post an issue, but I… I… I could, probably send the logs over and… Have a chat about it.
**Juliano Costa (Dash0)** 32:41 That would be cool.
**Som Banerjee** 32:42 I use Nemotron.
**Juliano Costa (Dash0)** 32:44 I think it's super cool to kind of explore those scenarios, because… like, this is the new stuff, right? Like, this is where people are actually… Playing around with observability, so… Yes.
**Shenoy Pratik** 33:02 I don't know what you, Juliano, if you agree or not, but I like the idea of adding open router in the first place.
To the demo.
Yeah.
Think about it. This is another open standard which can run non-commercial LLMs.
And users can swap the… AI, models.
**Som Banerjee** 33:31 Well, at some level, you're still playing into somebody's hands, I mean,
**Shenoy Pratik** 33:36 Yeah, yeah, yeah, yeah, but it's actually giving more options.
Actually, you give me more options, yeah.
**Juliano Costa (Dash0)** 33:44 Yeah, my only concern here is, like, It is, A company, right?
**Shenoy Pratik** 33:52 react.
It is a commercial offering at the end of the day, so yeah.
**Juliano Costa (Dash0)** 33:56 Yeah, so it…
**Shenoy Pratik** 33:57 Let's ignore all of it.
**Juliano Costa (Dash0)** 34:00 For me, it's cool, because you can swap all the… all the models.
But, like…
**Som Banerjee** 34:10 Plus, you've got a whole bunch of free models in there, but yeah, it's still, like, even the free models are mostly from NVIDIA.
So… So you're kind of playing into somebody's hands all the time.
**Juliano Costa (Dash0)** 34:30 Oof.
Yeah.
Guys, I got a drop of… thanks for… thanks for joining.
And Yeah, hope to see you all next week.
**Som Banerjee** 34:45 Awesome.
**Srinjoy Mukherjee** 34:46 Thank you.
**Shenoy Pratik** 34:47 Too late.
**Som Banerjee** 34:48 Bye-bye.
**Juliano Costa (Dash0)** 34:48 Right.
