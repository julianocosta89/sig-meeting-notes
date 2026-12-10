SIG: Community Demo App SIG
Date: 2026-12-09
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Juliano Costa (Dash0)** 02:30 Hello, hello?
**Som Banerjee** 02:34 Hello! Hi, Juliano.
**Juliano Costa (Dash0)** 02:37 How are you, son?
**Som Banerjee** 02:39 I'm very well. How are you?
**Juliano Costa (Dash0)** 02:44 Pretty good, can't complain.
**Som Banerjee** 02:48 Nope.
Awesome.
**Felix Felix (IBM India Pvt Ltd)** 02:56 Right?
**Juliano Costa (Dash0)** 02:57 Hey, Phoenix.
**Som Banerjee** 02:59 Hello. Hi, Felix.
**Juliano Costa (Dash0)** 03:03 How are ya?
**Felix Felix (IBM India Pvt Ltd)** 03:05 I'm good, how are you?
**Juliano Costa (Dash0)** 03:08 Good, good.
Let's just give a minute or two to see if anyone else would join.
We can get going.
**Som Banerjee** 03:31 I think in the meanwhile, Let me pick your brains about how you decide when, to send out a release. Like, I think you've been planning a release, This week… Pushing it out to the next? How do you plan that?
**Juliano Costa (Dash0)** 03:52 We don't have a proper schedule.
The last major release that we had, like the 3.0, when we completed that, we said that we wanted to do, once a quarter.
**Som Banerjee** 04:08 Okay.
**Juliano Costa (Dash0)** 04:10 But that was never, like, properly… Schedule and configure it so, like, we are doing… On, how can I say, like, on a… willingness, case. So, like, we weren't actually planning a release, but then, Diogo from New Relic… he pinged me that there were some stuff that got merged on Main that it would be great to have pushed.
In a new release, so then we started working on it.
Yesterday, while Renovate, created all the PRs.
I found, an issue on… Openleometry.
actually the, trace… trace loop SDK, because the Python… SDK updated and changed the logging, address to a different one, and remove the deprecated one. So now, whenever we call traceloop.
TraceLoop requires from one… something less than two, so then it fetches the latest, and it crashes. So I report it to Traceloop, and so, like, and now I don't know if, If we should… Downgrade the… the… part… do not do the bump on this dependency, just merge, and then, like, do the dependency bump whenever TraceLoop supports it.
Or if we wait, because I already, sit… I reported the issue and sent a PR to fix it, but it's my first time contributing to TraceLoop, so I don't know if that will get accepted.
And how long it takes to get accepted.
**Som Banerjee** 06:26 Gotcha.
**Juliano Costa (Dash0)** 06:27 So, yeah.
**Som Banerjee** 06:29 Okay.
**Juliano Costa (Dash0)** 06:29 Hello, Srinjoy. Hello, Shenai. How are you guys doing?
**Srinjoy Mukherjee** 06:33 Hello. Yeah, I'm doing fine. Thanks, Faz.
How's it going?
**Juliano Costa (Dash0)** 06:43 Alive.
Oh, goodness.
**Srinjoy Mukherjee** 06:49 Richard.
**Juliano Costa (Dash0)** 06:51 Well, during the week, I added two things to discuss, on the SIG Meeting notes, and, yeah, I would love opinions.
So, I think I already got, Shenoy's opinion on one of the PRs.
But yeah, I wanna, share with everyone. Let me share my screen real quick here.
Da-da-da-da… Can I share… How is it called, like… Yeah, okay, so you should be able to see my screen.
So we… we got this contribution here.
I don't actually have it running.
But what it does is that, it changes a bit when we… we run Make Start Agentic.
Today, when we run Makestart Agentic, we have a new endpoint, the chatbot, and then we can go there and talk with this bot to buy, check currency, list items, and all that stuff. And this change here, it actually adds this Kind of chatbot.
2… To the front end.
So we would… we will have, like, it's not as the assistant anymore, it will… will be, like, a, chat, bubble here.
And then you click, and you would have the three suggestions. Something like… oh, sorry, something like this… Like, hey, can I… can you show all available products, blah, blah, blah.
So, because, those three questions are the… the… the questions that are… that are stored on the VCR, so people can run the Agentic without having to configure their API tokens.
And with that, so, my question here to the group is, with this now, It kind of… Removes the need of having an extra service, the chatbot.
Because this assistant would do the same, so it would work as a… as a front… like, a front end for the… for this Agentic flow.
I haven't tested with the MCP, but I suspect the endpoint that is being called is the same, so I suspect it works, but I need to… to properly test.
So my… my… I have two questions here. So the first one, if it, if it works… through the MCP and everything, and… Would everyone agree in removing and dropping the chatbot? Because that's one less service to us to maintain and have dependencies bumped every week.
**Felix Felix (IBM India Pvt Ltd)** 10:06 Yeah, I completely agree with it. I think it would be better to drop it.
**Juliano Costa (Dash0)** 10:13 Oh, any objections on it?
**Srinjoy Mukherjee** 10:17 Yeah, I also think it, feels more natural to just have it on the front end here.
Like, that service was probably on, gradle, or something, so…
**Felix Felix (IBM India Pvt Ltd)** 10:29 Yeah.
**Srinjoy Mukherjee** 10:30 It felt more like a… Yeah, yeah, great, you are right.
So, I think it's better to just have it here.
**Som Banerjee** 10:41 Not meaning to object, but, what's the reason it was conceived of as a separate service?
**Felix Felix (IBM India Pvt Ltd)** 10:49 So, initiate.
**Juliano Costa (Dash0)** 10:51 Yo.
**Felix Felix (IBM India Pvt Ltd)** 10:51 We are.
**Juliano Costa (Dash0)** 10:52 Have more insights.
**Felix Felix (IBM India Pvt Ltd)** 10:54 So, initially during the development, we just started with an agent, with a baked-in front end, but then the separation, concern of the microservices, the rule, right, kicked in, and… we created these separate services front-end, because, I think it was Shenoy who asked, because if he wanted to use a completely different front end with the existing agent.
And, an LLM, okay, so then, it would be better if, there was a separate service for front-end… sorry, chat front, not front-end, and for chatbot to interact with the agent.
So that was the reason.
But I think this kinda… This is a better fit, I feel like.
**Shenoy Pratik** 11:39 Yeah, at that time, I think agent service was also new, so we didn't know.
**Felix Felix (IBM India Pvt Ltd)** 11:43 Yeah.
**Shenoy Pratik** 11:44 Where will it come and blend in?
I think now it has matured, and people are using it a lot, including myself, so I would want it to be merged in, and decreased the number of services anyways, yeah.
**Juliano Costa (Dash0)** 12:04 Okay. Okay.
**Shenoy Pratik** 12:06 I have a question, I think I didn't probably ask there. What happens, like, if the agent service is not on? Do we still see that pop-up, or we don't see it?
**Juliano Costa (Dash0)** 12:16 No, we don't see it.
**Felix Felix (IBM India Pvt Ltd)** 12:17 Oh, God.
**Shenoy Pratik** 12:18 Baner equipment.
**Juliano Costa (Dash0)** 12:20 So, it works pretty well, so I actually pulled the branch, built it, started, like, make start, no pop-up, then, make start Agentic, and got the pop-up.
And, yeah, I… when I first ran, like, I tried to request like, hey, can you give me the currencies? And the request failed, because, yeah, it wasn't the… it's like text. So I actually, I had to open the chatbot, then copy the query and the paste here, and then it's worked. So that's, then I asked here to… to the user to add it, and also gave, like, UX or UI feedback that the blue in blue Doesn't appear.
But then… and then I asked, for, for the mastermind behind the Agentic, flow to give his opinion, so Felix came in and also gave a couple of opinions, so… Yeah, I'm… I'm actually… I… I got surprised that it works pretty well.
**Felix Felix (IBM India Pvt Ltd)** 13:45 Maybe the agent has to format it a little bit better to fit in the small area.
**Juliano Costa (Dash0)** 13:55 Yeah, what else? Okay, okay, so let me add here… And I have another PR here that I would like to… to discuss. It's not actually a PR, it's a… issue that, Matt opened.
In one of the… In one of the PRs that I opened.
changing the… how the Java service, how ad service was being configured.
So, Ed was using manual SDK configuration, and I swapped with the config file.
So we could have Hotel C, on one of the Go files, on one of the Go services.
And while doing that, Matt noticed that the process common line arcs was dropped.
From the resource attributes.
Then I did some digging and found out that the Java team decided to drop, so it wasn't a problem, but, like.
From his perspective, it was a regression, and we should test that.
So then he opened this, this issue to discuss and try to create some automation here, so… whenever a PR is opened.
it checks the current May, all the resources that are produced, and then the PR, all the resources that are produced, so all the attributes that are produced, and then compare and say, hey, there, like, in this PR, we are dropping, this attribute.
whatever. So I have two concerns on that. One is, like, cases like the ad service, where this… This attribute was intentionally dropped, Would that, test… block the PR from being merged? If yes, then I'm against it. If not, if it's just a check, then I'm good. I think we can't, it's not a problem. And my second point is actually more important than the first one. Can we do that with Weaver?
if we can do that with Weaver, I think it would be great to have, like, a Weaver live check.
And as all our… all… As all of our attributes are mapped into the… Into the… What is it called? Telemetry schema?
maybe we can use Weaver to validate everything that the PR is changing, and then the Weaver Live Check would give us this feedback.
I also wouldn't block the PR. I would just, like, fail, but, like.
Fail as optional, so, like, even if it fails, the maintainer can merge.
Just so it doesn't block stuff.
Opinions,
**Shenoy Pratik** 17:29 Why would we want to have the soft… like, I agree totally with the Weaver. I also commented this, same. We might need to bump Weaver to 0.29, it has some more features for the.
**Juliano Costa (Dash0)** 17:41 It… it was bumped, today.
**Shenoy Pratik** 17:44 Oh, nice, nice, nice. Thanks, thanks. I saw that renewed here and thought I'll need some time to update. I saw you updated many of them. Thanks for doing that. Yeah, I think then, with that, we'll have most of these things, That can be done in Weaver itself. From what I… thing about the soft check is it's better to have a hard check, because if… if something like… process command line, is not there anymore. You also remove it from the viewer check in your same PR.
So that way, it's still consistent, and then… It works.
**Juliano Costa (Dash0)** 18:25 Yeah, true.
True, true.
**Shenoy Pratik** 18:29 Congratulations.
I'm just trying to think of a reason where Weaver would fail, but we would still merge.
Like, if we know these attributes should be there, then it just should be there. There's no… Yeah, there's no scenario where I would merge a PR, where I know something is failing.
I'm just thinking in that way, yeah.
**Juliano Costa (Dash0)** 18:58 You… you… you never know. You never know, Shenoy.
**Shenoy Pratik** 19:02 Yeah, if that comes, then we can change it to soft checkers, actually.
**Juliano Costa (Dash0)** 19:06 No, no, but I agree. I think if it changes, and then it's not part of the attributes anymore, then we can clean up on Weaver. So, if you are more familiar with Weaver than me, of course I can ask Claude as well, but can we validate resource attributes as well?
**Shenoy Pratik** 19:26 It should be possible, from… I didn't try it out with the resource attributes before, it was all custom attributes that I have tried with.
And the regular add-ons that come in via SDK.
**Juliano Costa (Dash0)** 19:42 Yeah, attributes that are, like, symmetric convention attributes and custom attributes are fine, but I never tested, resource attributes, also. Anyways, Weaver is 029, so we can definitely… if it's not supported today, we can… open an issue and work on it.
**Shenoy Pratik** 20:06 Yep.
**Juliano Costa (Dash0)** 20:08 Cool. Okay.
Any objections? I said that the group agreed, but yeah, I just heard Shenai.
Sorry.
**Srinjoy Mukherjee** 20:30 No, it's fans.
**Juliano Costa (Dash0)** 20:32 Cool.
Pick with Weaver.
**Som Banerjee** 20:53 I think, just… one… note I could add is I'd probably… I mean, I'm… not an expert on Weaver at all.
But I'd probably side with, making the check, aggressive than lenient.
You know, unless there's a reason to make it lenient.
So, yeah, I mean, if we can actually, remove… remove an attribute, Which we are planning to remove anyway.
Then we should go ahead and do that, and make the Weaver test pass.
Instead of, you know, having it fail when we know.
**Juliano Costa (Dash0)** 22:11 Okay.
Awesome.
Any… Anything else?
**Felix Felix (IBM India Pvt Ltd)** 22:25 I just wondered to check if… Like you mentioned, if Traceloop is causing issues, and it sits outside OpenTelemetry, does it make sense to rewrite agent in something which is recently added to OpenTelemetry? For example, Google's Vertex AI And it also works with Linecraft.
if we use Vertex AI, it was recently added to added under OpenTelemetry Instrumentation.
Do we think we feet.
Move to… vertex, from trace loop.
It will be more helpful.
**Juliano Costa (Dash0)** 23:07 I honestly have no opinions on that. I… I was actually against using TraceLoop on the beginning.
So, but, like, this is, I think, you mentioned I have more experience on the Agentic part of, of things, so I'll… I'll stay… I'll stay away from this discussion. Like, if you… if… I think if you agree that it's a better decision, then, I'm… I'm with you all.
**Felix Felix (IBM India Pvt Ltd)** 23:40 But I'll try both, and I'll see if there is a.
**Shenoy Pratik** 23:44 Yeah, I was just thinking, Felix, do we… we also have this, Langchain's own instrumentation SDK, right? Can we use that? Because I see Langraph and LangChain being used in the setup currently today.
**Felix Felix (IBM India Pvt Ltd)** 23:58 Okay, I'll pick that as well.
**Juliano Costa (Dash0)** 24:01 Wasn't Open Inference donated to OTEL?
**Felix Felix (IBM India Pvt Ltd)** 24:11 Wow.
**Shenoy Pratik** 24:12 I remember there was a proposal, but I don't know if it was done-done, because at the same time, OpenL Elementary was also being pushed.
For donation in total.
**Felix Felix (IBM India Pvt Ltd)** 24:24 But then they were acquired by, I think Snow, not Salesforce.
**Juliano Costa (Dash0)** 24:32 Yeah, I think TraceLoop was acquired, and that, kind of, It was closed. Let's see if it was something, like, accepted, or… Yeah, so… So there is also the OpenLL Emmetry donation here.
Okay, so this was… This was not… Accepted, or didn't actually happen, but this one was. And in here, we have, those instrumentations?
I don't know if they already moved into Hotel?
So this would be something to kind of, evaluate a bit.
**Felix Felix (IBM India Pvt Ltd)** 25:47 But I'm…
**Juliano Costa (Dash0)** 25:48 Yup.
**Shenoy Pratik** 25:52 Yeah, I think, we can check the latest status of it. Was it moved into GenAI SDK or not?
Let me just post that link here. So I was doing the same, analysis on what's the gap today with our Gen AI implementation and the semantic conventions for agent and MCP telemetry.
And found the same issues, Juliano, as you mentioned. Like, various loop is having some issues with the SDK, and it's not completely adhering to open telemetry, semantic connections proposed by GenAI folks.
So I've created a holistic issue. If you are updating the SDK, let's make sure it is sticking all the, expected checks for agent spans, MCP tool spans, and everything. There's a… this is an, like, a meta issue that I created.
And it contains all the gaps that we need to fill in, soon.
**Juliano Costa (Dash0)** 26:53 Yeah, I think one thing that is, Jesus, I forgot what I was about to say.
One thing that I liked about using Traceloop is that, users are using it. So, like, the demo is, of course, we are, of course, the open telemetry Demo, but, in the… In production, people are using mixed-up, mixed-up deployments, such as, for instance, the ad service has this Prometheus matrix.
that's what people actually have in production. They have services with OLTEL and services with Prometheus, and yeah, it's a whole mess. So, it would be nice to demo different scenarios, different types of instrumentations, because then we can kind of cover even the… Cover what people would see in reality.
So then we are… like, demoing everything. But again, if there is an official TAL approach to do, then I'd rather use the DOTEL approach.
**Shenoy Pratik** 28:04 Yeah, I think when we were building it, Felix and I, we, this was not merged in. Like, I see the dates as June 16th or something.
So, probably this didn't make it in when we were building, it with TraceLoop.
And now it's… Probably time to update, since it is officially moved in.
But I agree, there is… we have two things, right? Agent and the MCP server.
Either one can be just Tristloop, other can be the official, and then we can use GenA and Normalizer. So we can do that path as well, Juliano, as you mentioned.
So…
**Juliano Costa (Dash0)** 28:46 Yeah, and I think another thing to consider is that the instrumentation for the chatbot will change, because then now it will be JS, right? Because we are moving to the front end.
So we need to also… I think I saw here on the… on the issue that… It actually has, NPM stuff, so I think… that should… cover, but yeah, I don't know, like… But, like, even this being completed on June 16, I think it… this was, like, hey, we accept the donation, but that to actually land into a hotel is… takes longer.
Like, if you take the profiling, for instance, like, when Elastic donated the eBPF profiler, that was, like.
More than a year ago, and yeah, that was accepted, and we still don't have, like, a stable… thing to… I mean, we do have, but, like.
It is still an ongoing process.
Yeah, okay.
**Shenoy Pratik** 30:12 I'll take a look and, like, put another issue on the next steps and guidelines, based on what is available, what are we discussing right now here. And then, Felix, I'll just check with you before I create that issue.
**Juliano Costa (Dash0)** 30:29 Oh, so, I think you… you only have this PR open, right? The… the known chat requests out of VCR.
For this.
**Som Banerjee** 30:44 to the 4500, right up top.
**Juliano Costa (Dash0)** 30:52 Okay.
Yes. Okay, okay.
**Som Banerjee** 30:55 So I'm gonna take a look at that. Matt's, commented on it, so, yeah, I, I have some form of, warning in… or rather, instruction in contribution.md. I think what he's asking is to make it a little more explicit. I will do that.
I'm probably gonna respond to, His comment out there, since he's not around.
**Juliano Costa (Dash0)** 31:32 Yeah, he is pretty responsive on Slack and on GitHub. He just can't make it to the meeting because he has a conflict.
**Som Banerjee** 31:42 Yeah, no problem.
**Juliano Costa (Dash0)** 31:43 Yeah, so…
**Som Banerjee** 31:44 Yeah, I think, you know, this is a fair, addition, Yeah, I think my, my, instruction goes about it slightly roundabout.
So…
**Juliano Costa (Dash0)** 31:57 Okay.
And I think this one is good to go, right?
**Som Banerjee** 32:02 I think so. He's approved it way.
**Juliano Costa (Dash0)** 32:05 Yep.
**Som Banerjee** 32:06 With a little caveat there, So it's like, you know, can I clean up the… Cassette.
So yeah, yeah, I'll get that done.
**Juliano Costa (Dash0)** 32:23 I think we can do that in a follow-up here, as this is, the… did the telemetry test run? No. Okay. I don't know why, like… I will just, I think if I update a branch… No, I will need to… to re-approve it.
I need… I need to change that, Shenoy, on the telemetry tests.
Sometimes we have, like, someone approves it, and then the telemetry tests start running, and then someone else approves it.
It cancels the telemetry tests, and then a third person needs to come and approve, so it re-triggers, you know, like, come on, just give me the… Just… Just let me,
**Shenoy Pratik** 33:14 Are we suffering.
**Juliano Costa (Dash0)** 33:15 Where's the thing?
**Shenoy Pratik** 33:16 How many approvers and maintainers now?
**Juliano Costa (Dash0)** 33:19 Yeah, I don't think… I don't think that's our case.
**Shenoy Pratik** 33:25 Yeah, I'll, I'll, take a look. It should be… It shouldn't be this flaky.
A repeated approval shouldn't cause an issue, but I'll check.
**Juliano Costa (Dash0)** 33:36 I… I do have, a session with Claude here.
But then, I didn't agree with the solution. So, like, Ideally, if we have an approval and someone else approves it without code changes.
Without any, like, merging to… merging to… to main, or anything, like… The tests shouldn't stop, and if someone changes the code or emerges main into the branch, then the telemetry test would run again.
But then, sometimes… People click on the update, branch a lot.
So the telemetry tests are running, and then merges main into the branch, and then it would stop, and then start again.
Because we already have an approval, and yeah, that would be, like… annoying.
So I don't know if we should just, like, if there is an approval, run the telemetry test without interruption?
And… Then whoever is merging pays attention to see if there were, like, code changes between the approval and Yeah, I don't know.
I don't know.
**Shenoy Pratik** 35:04 Yeah, there is one… concurrency check in the hook, in the CI run. It says, like, cancel in progress.
If, like, multiple things are building at the same time, I feel like it's cancelling all, rather than not restarting another one.
I'll probably need to update that.
**Juliano Costa (Dash0)** 35:27 Yeah,
**Shenoy Pratik** 35:30 I think that's the only part, because the gate keeps on checking for any approval that comes in.
It doesn't distinguish between a re-approval or a second approval?
So, we need to see if that other thing that cancels… The run, if we can update that or not.
**Juliano Costa (Dash0)** 35:48 Cool.
Okay.
So… I will reply to you here.
Great.
Then, that's how, folks.
I'm clocking out for today. Shenoy, would you be able to merge that whenever the telemetry tests run?
**Shenoy Pratik** 36:31 Yes, I'll do that, yep, yep, yep.
**Juliano Costa (Dash0)** 36:33 Pinging you on Slack.
the issue.
**Shenoy Pratik** 36:38 Are you planning to cut the release today?
**Juliano Costa (Dash0)** 36:41 No.
I wanted to, but, like, I spent the day fixing, renovate.
**Shenoy Pratik** 36:51 Yes, yes.
**Juliano Costa (Dash0)** 36:51 like, with 100 different sessions on Claude, my brain's like… Melted already.
And one thing, too, that I discussed… I started discussing before, you joining.
This one here won't work.
Because… Because of the… the thing that changed. So, like, the… the log… the log part of the hotel.
So… If we release the… If we release today, this bump wouldn't be included.
I don't know if we… if that's a problem or not.
But yeah, anyways, yeah, that's what I…
**Shenoy Pratik** 37:51 Perfect.
Let me take a look at this one as well. So is… did you, like, check what is the root cause, or did your agent, Claude agent, say which libraries?
**Juliano Costa (Dash0)** 38:04 Give me a second.
I have… So, I have that here.
So the thing is that TraceLoop 631, Fails to import the log exporter.
**Shenoy Pratik** 38:36 That is it?
**Juliano Costa (Dash0)** 38:37 It changed it to… to a different path.
Then I opened, like, I already opened the PRs to… to close. I just… don't know if I can sign the CLA, so I'm waiting on the… on the Dash Zero's team.
**Shenoy Pratik** 38:56 Yeah.
**Juliano Costa (Dash0)** 38:57 But this should be good to go. But again, what I said… what I shared with the guys at the beginning of the call, I don't know how long it takes to get something merged, because, like, 591 open PRs here on the repo, so… And they got acquired, so I don't know how much they are, like, actually investing in this.
**Shenoy Pratik** 39:24 Yeah, I'll just see if there is a CV that is being fixed in that PR. If not, we should not blog on it. It's just a chore update.
Yep.
**Juliano Costa (Dash0)** 39:32 Awesome. Yep.
Cool. And, if we decide to change to a different instrumentation, then we can… we can do that.
**Shenoy Pratik** 39:42 Yeah, yeah.
**Juliano Costa (Dash0)** 39:45 I mean, there is one thing, dammit. Like, if we are shipping the chatbot on the front end.
and removing the service. Maybe we should cut a release whenever we do that. I wouldn't mind doing a release, like, tomorrow, 3.20, And then, whenever the front end gets updated, we do a 2, 3, 2, or 330 or whatever, like, in a week or two.
**Shenoy Pratik** 40:13 I feel that the new UI plus the new SDK, all can be part of the next release, we should unblock on it.
So it's easy, like, clean AI updates all come in the next release.
**Juliano Costa (Dash0)** 40:24 Awesome.
Cool, okay.
Okay, okay, so I'll… tomorrow, I'll get an update from you on the CVE thing. Yeah. And, Then I'll cut a release as soon as I start.
**Shenoy Pratik** 40:40 Cool.
Awesome.
**Juliano Costa (Dash0)** 40:43 That's awesome.
Thanks, guys. Sorry for, going over here.
**Shenoy Pratik** 40:49 Yeah, bye.
**Som Banerjee** 40:50 Cheers, huh.
**Srinjoy Mukherjee** 40:51 Bye.
**Som Banerjee** 40:52 bike.
