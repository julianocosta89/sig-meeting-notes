SIG: Communications SIG
Date: 2026-12-08
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Severin Neumann (Bronto)** 00:55 Hello.
**Marylia Gutierrez** 00:59 I don't lie.
**Severin Neumann (Bronto)** 01:03 It's all Grafana in me, so now I feel a little bit… Cornell.
**Marylia Gutierrez** 01:10 We are just creating, like, a hijack, like.
**Severin Neumann (Bronto)** 01:13 Good.
**Marylia Gutierrez** 01:13 No, it's mutiny! It's ours now.
**Severin Neumann (Bronto)** 01:17 the documentation, oh no!
No!
**Marylia Gutierrez** 01:21 Please, don't fix all the problems and just create more docs, no, no.
**Severin Neumann (Bronto)** 01:30 How's everybody doing today?
**Marylia Gutierrez** 01:32 Good.
**Severin Neumann (Bronto)** 01:35 Living the dream, right?
**Marylia Gutierrez** 01:37 Just counting the days for… Vacation, and not doing anything.
Mmm.
**Severin Neumann (Bronto)** 01:45 I mean, now agents are doing all the work we need to do, so, I mean, I'm just like… Out of… out of… out of occupation right now, so…
**Marylia Gutierrez** 01:54 Yeah, like, last week, I was, like, telling an agent to do something, and one of the points, it replied with, like, because I wanted to check some things, and I was like, yeah, I only checked this with my eyes, I didn't see the data. I was like.
Can you check with your eyes?
what is happening here? It's like, you're supposed to check the data, that is what I ask you to do! Like, no, I only use my eyes. Now I'm covering my camera.
**Severin Neumann (Bronto)** 02:24 I had a weird experience last week as well, but it's… I'm not sure if I can tell it, because it involves dead animals, but… It was also about AI, I'm not sure if I can tell you that.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 02:37 Hmm.
**Severin Neumann (Bronto)** 02:37 Say no if you don't want to hear it, I can… I can keep it.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 02:40 dead animals?
Yeah. I don't know.
**Severin Neumann (Bronto)** 02:44 Okay, we had a dead animal in our garden.
Okay. And I was like, hey, why cannot AI take care of that?
like, a small animal, let's say, something big, like… I was like, why cannot AI take care of that? And I came home, and then, like, a bird of prey came and picked it up and flew away.
I was like, Yeah, birds are AI. Now, now, now I'm convinced.
**Marylia Gutierrez** 03:09 Didn't they say, like, pigeons are, like, robots and stuff like that?
**Severin Neumann (Bronto)** 03:12 Yeah, exactly, exactly, they're robots. I, I, I'm now, I'm now totally into that, how you say, like, conspiracy.
**Marylia Gutierrez** 03:20 Yeah.
**Severin Neumann (Bronto)** 03:20 Birds are AI, like, they read my thoughts, and like… That's how they take over the world, so, yeah.
Now, now if they can, if they can… yeah.
Do better documentation than us, then, like, we… we can just… Stop doing anything, so… Anyways, where's my… where's the meeting notes?
Does anybody have to open already?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 03:48 I do.
I can share it. We don't have anything on the agenda, but…
**Marylia Gutierrez** 03:52 fix there.
**Severin Neumann (Bronto)** 03:55 If you don't mind, I can share as well, I just found him, so… However you prefer.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 04:01 I got it.
I'm just trying to figure out how to… Why can I not see? Okay.
Okay.
Now you see all my wonderful tabs up there.
**Severin Neumann (Bronto)** 04:21 orders.
Nothing suspicious.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 04:28 I am so far behind on, like, Everything.
I'm, like, at… Three… Conference talk things got accepted yesterday.
**Severin Neumann (Bronto)** 04:47 Oh.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 04:47 And I'm like, How… Am I gonna do this? I'm supposed.
**Severin Neumann (Bronto)** 04:52 I mean, congrats on the talks being accepted, but…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 04:58 I was not expecting all of them to get accepted.
**Severin Neumann (Bronto)** 05:03 What conferences are you going to?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 05:06 It was one for FOSDEM, and one talk for KubeCon EU, and then the ContribFest.
**Severin Neumann (Bronto)** 05:14 Okay.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 05:16 coupon EU.
So…
**Severin Neumann (Bronto)** 05:19 Have you ever thought about becoming a Def Rail?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 05:23 I mean, that… it would then be my job, right?
**Severin Neumann (Bronto)** 05:26 Yeah, exactly.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 05:27 detox, but I still have a whole other job.
**Severin Neumann (Bronto)** 05:30 Yeah, your success rate on getting accepted at talks is, like, I think a lot of people would be jealous about it, so… Wow. Maybe think about it.
**Clayton Cornell** 05:41 I wish I could help out on the, KubeCon one, but I can't.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 05:48 Why not?
**Clayton Cornell** 05:50 I've got kids in school, I have to be here, my wife has to work full-time, so… it's already bad that I've got two trips, two business trips in Jan… in February.
**Severin Neumann (Bronto)** 05:59 Yeah, but nobody.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 06:00 It stops.
**Severin Neumann (Bronto)** 06:00 ghostwriting it for Tiffany, so…
**Clayton Cornell** 06:04 True.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 06:06 The problem… the problem is that it's actually not about writing the… the proposal for KubeCon EU is that we are experimenting with the OpenTelemetry docs, and I know that this is being recorded for, like, the entire world to see, but we have not even started the experiment.
**Severin Neumann (Bronto)** 06:23 But it's conference-driven development, right? So…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 06:27 Yes.
**Sophia Solomon** 06:28 Chairman.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 06:30 We're, Victor and I are going to… Going to experiment with information architecture to see if we can affect the context that AI pulls. So, like, if we make certain changes to a page, does it mean that the page gets cited more in context, than before?
**Sophia Solomon** 06:56 That's so cool!
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 06:57 We have…
**Sophia Solomon** 06:57 Fucks!
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 06:58 Yeah, in theory, it sounds great, which I think is why the conference people were like, yeah, this sounds great, but now we have to actually do it, so…
**Sophia Solomon** 07:07 If you guys need any auxiliary help, I can… provide what I can. I know… I'm in DevRel, so I get the talk cycle. It gets heavy.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 07:18 Yeah, well… I'm also supposed to be taking a vacation in January for the first time in over a year.
And I'm like… Oh, well.
I guess not.
Anyway.
**Sophia Solomon** 07:33 I'm so sorry, Tiffany.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 07:36 No, I… this actually started because I saw Severin typing blogs on the agenda, and I was like, yeah, I know, I have been, like, completely.
**Severin Neumann (Bronto)** 07:45 No worries, I mean, it's not like…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 07:46 blog schedule.
**Severin Neumann (Bronto)** 07:48 It's not your job alone to do them, so…
**Marylia Gutierrez** 07:51 Yeah, and even, like, one thing that I've been also doing for blog is also checking, like, because I know we had, like, the comments, like.
some of the blogs just look, like, AI-generated, so… some of them, I commented, like, even when there was one that got approved, I was like.
I don't think this is ready to approve, because even if you put it on tools, it shows, like, 90% AI-generated and stuff like that. But the person took the feedback nice and said, like, yeah, I'm gonna close and try to create another one from scratch. So I think we should also keep doing more of this, and really blocking Things that are not, like, their voices.
**Severin Neumann (Bronto)** 08:27 Yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 08:29 Yep.
In the blueprints, SIG meeting yesterday.
There was some discussion about the Atlassian blog post, and whether we still want to do that as a blog post, or just send it straight into the docs as a reference implementation. And I said that we should keep the blog post, one, because the PR was created before the policy changed, and two.
It's kind of the, the end of the series from developer experience. They were the ones who conducted these interviews with end users, and I think this is the last one, so… Just a note about Atlassian, yeah.
That we're gonna do that. But, I saw that, Severin, you updated the, the schedule. Yeah. It looks much shorter, which is nice. I feel like the last time I looked at it, there were, like.
**Severin Neumann (Bronto)** 09:27 Yeah, I removed a bunch of the outdated ones, so… and the ones, like, a few got published, a few got rejected, so… Yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 09:37 Okay.
**Severin Neumann (Bronto)** 09:37 It's much less crowded.
I think the reason why I put it here, like, I think the transform processor we want will not come out today.
So the question is, if we publish the packaging one today, I think they're, like.
Wanting to have it published.
Today, any concerns with that?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 10:01 I haven't even looked at it, so I'll trust you if you've…
**Severin Neumann (Bronto)** 10:05 It's not in the… it's not in the… it's not in the list yet, because Michaela just opened it No. Okay, he opened it… Yes.
Today. He opened it today.
So… But there's nothing wrong with it, like, it's just like, hey, we do this thing.
Here's how you use it.
Goodbye.
So, yeah, and since the other one was pushed, I was like, hey, let's have that one, except, like.
There's any other one that we… that we want to publish right now?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 10:43 I… I can take a look today and… and do the whole publishing thing later if they're fine waiting for, like, afternoon…
**Severin Neumann (Bronto)** 10:52 Yeah, I don't think it's a problem.
Actually, let me add one more comment to it, because what people are not yet doing, and we are technically able to do, is, like, do the… That they provide their own announcement text, so we don't have to write it every time?
**Marylia Gutierrez** 11:10 It could be, like, part of the template of the.
**Severin Neumann (Bronto)** 11:14 Yeah, yeah, yeah, Edward, maybe.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 11:17 Yep.
Should make notes about this, because my brain is going to forget it.
Okay, so we want to…
**Severin Neumann (Bronto)** 11:37 I mean, I'll just add a comment to the… to the PR.
Yep, done.
But the updating of the blog post template is a good idea, yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 12:05 Do you… who wants to do that? Do you want me to do it?
**Marylia Gutierrez** 12:10 I can do it, I'm already checking out here, since I have the things open.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 12:16 Great, thank you.
**Severin Neumann (Bronto)** 12:28 Anything else on blocks? I don't think so, right?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 12:34 No.
I know… I saw, Well, I commented in Slack. Reese and the, end user SIG Had talked about doing, Like, at the… the updates, like, a couple.
**Severin Neumann (Bronto)** 12:51 Yes.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 12:52 month from different… have we… has there been any progress there?
**Severin Neumann (Bronto)** 12:58 So, so, so, we had that thread, right, if you look at Slack, like, I made some recommendations to them, just… Trying to brain dump you on that.
Like, from my point of view, like, I mean, we had Hotel in Focus in the past, right? Austin did them.
And we just had them in the blog.
And I don't want to build infrastructure around something where we don't know, like, where it goes.
So I suggested that, like, as a first step, we just have it in the blog, like, usually.
And then, like, over time, if it's, like, really coming out every month.
Then, yes, we can think about different channels.
so… Who was it?
I think Giuliano especially also asked about, having some telemetry.
About contribu… about readers?
I think that's what you normally do about those newsletters and everything.
And about, like, a subscription path? So, because my suggestion was, like, hey, we have this OpenTelemetry announced mailing list.
There's, like, 1500 users, and it just started sending blog posts there, so we could also send it there.
I mean, if there's any appetite to have, like, a separate list for that, then technically we could, of course, do this as well. And for the tracking part, the question I was wondering about, if we should just add those… Google Analytics tags, like this, or those UTM whatever things.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 14:28 Right.
**Severin Neumann (Bronto)** 14:29 I have mixed… feelings about him, I normally hate them.
But especially when they're, like, super long, right? So people have the tendency to have, like.
UTM, Suris UTM Media, UTM… Whatever they come up with.
I would… I think if it would just be like, hey, there's this, like, lists.cncf.io is the source, or… blue sky or whatever, maybe people would… would be less worried about it.
But yeah, that's… I think that were, like, the two… The two main… Main topics were, like, the subscription, And the tracking.
Yeah.
**Sophia Solomon** 15:15 Tiffany, I want to ask.
if you're doing this talk with Victor, does that mean everything is on pause for, like, refactoring the docs for now, or…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 15:32 I mean… Things have never come off of pause.
They've been paused for the better part of the year.
For good reasons. But, yeah, they have not come off of pause. I expect, I have a lot of… there's a lot of turmoil going on. The Clayton, is also… he's, clayton, I'm gonna introduce you here. You're a… Clayton's a tech writer at Grafana, but he is also very familiar with the hotel collector, so, he is, interested in helping with that as well.
I don't have to be the point person for this, so if… if Clayton wants to take the lead, Sophia, if you want to take the lead and get started, and then I can jump in when I have the time to help. You don't have to wait for me to be ready. You can absolutely get started on that whenever.
**Sophia Solomon** 16:29 Huh, okay, yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 16:30 If you're waiting for me to take point, and delegate, that's fine as well, but it's gonna be a few months before I can have the headspace to do it.
**Sophia Solomon** 16:42 No, it's all good. You sound super busy. I can work with Clayton, and I… love to… To kind of push it forward a little bit.
More.
Cool.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 16:54 Clayton hasn't actually said that he's going to… he's… he's.
**Sophia Solomon** 16:58 Oh, I'm so sorry.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 16:59 I don't want to put words in Clayton's mouth.
**Sophia Solomon** 17:01 Yeah, let me.
**Clayton Cornell** 17:01 That's fine, Tiffany, that's fine. No, I'm… I'm… I'm… have had an action item to, get… deep dive into the hotel docs for… A long time, but it keeps getting derailed.
It's going to be… I have a similar problem to Tiffany over the next couple of months. The… with Christmas, and then January and February are pretty jam-packed with business travel. But we are going to be doing it. I… I do have… And, like, it's top of my list to get working on it as soon as possible, so… It's just a matter of having to dive in there, introducing myself to the team. I'm going to be in Brussels at the beginning of February for the meeting.
So, yeah, we'll… I'm… I'm available.
as much as I can be over the next weeks.
Whatever that may turn into.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 17:58 Good.
I'm glad to hear that. And that actually dovetails nicely into… just, I think everybody here probably knows, but OTEL Unplugged is happening again in Brussels on February 1st? Is that right?
The Monday after FOSDEM. So, if y'all want to come.
to Brussels.
**Clayton Cornell** 18:22 I'll be there.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 18:23 Yay!
**Clayton Cornell** 18:25 Oh my god.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 18:28 it was… it was actually really, really, really good last year. Like, it was a lot of very focused conversations, I think we actually got, decisions made, which is always nice. So, yeah, it was… it was a good time and a very productive time. So, highly recommend coming if you can.
So, Sophia, maybe… maybe we just put a pin in the collector refactoring until… March?
Given holidays and conferences and stuff like that,
**Sophia Solomon** 19:07 Yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 19:07 about it at Hotel Unplugged, with the collector SIG people who are there, but I don't think we're gonna make any serious progress, for a little while yet.
**Sophia Solomon** 19:19 Okay, I'll go through and see what, can be worked on, if anything, maybe, like, consolidating.
the plans… And comparing it.
I don't know.
hotel to, like, Kubernetes documentation, maybe, but… I don't know.
I'll go through it.
But March.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 19:41 That sounds.
**Sophia Solomon** 19:41 Okay.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 19:42 Yeah, I, I mean… I say that now, and then, you know.
But… I think realistically… it'll become March 2028.
**Sophia Solomon** 19:54 But,
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 19:57 realistically, I don't think that we're gonna make any, meaningful progress before March. So, absolutely take a look and, like, re-familiarize yourself with everything if you want, but I don't think… I don't think anybody here is going to have enough time to focus on it until then.
**Sophia Solomon** 20:14 Okay.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 20:15 And I think we kind of interrupted the newsletter topic.
So, going back to Severin, if you have anything else.
Like, did we… did you want to talk about the UTM thing more, Severin?
**Severin Neumann (Bronto)** 20:29 No, no, I just wanted to give everybody the… TLDR.
I don't think there's a lot of things moving Soon. So, yeah.
No worries. I think the topic was closed for me, I just wanted to give you a quick summary, except anybody wants to talk about the newsletter updates. I mean, the only thing is, like, the announcement thing is up and running, so whenever we do a blog post, we technically can use it to… Keep track of that as well.
So yeah, please use that.
Versus buffer.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 21:06 Yeah, it works really well. I've used it a couple times, so…
**Severin Neumann (Bronto)** 21:11 The only thing I wanted to turn off is, like, that you have to double approve, like.
the workflow. But yeah, that's maybe something we can… Keep an eye on for a little bit longer.
There was another topic in top of mind. Oh yeah, maybe also more like an FYI, We had a bunch of SIGs that were not, like, in our collector, in our components owners and code owners, list.
I just asked Claude to revisit that and, like, added a few of them. I think that's definitely something we should do from time to time.
And I still think that, like, one of the things, especially Patrice wanted to work on As a priority going forward, it's, like, giving those SIG also, like… The capabilities to… merge their PRs themselves, right, with the bot.
So keeping… keeping that up-to-date is really mandatory for that, so that they know, like, what they can do and what they cannot do.
So yeah.
So, I think it was Android, Kotlin, and a few other ones that had no… Had no… had no access to that.
Oh, which brings me, by the way, back to the block thingy.
One thing I started to recognize was the blog post, especially when SIGS announced something.
That they say, like, oh, this thing is we version 1, or version 2, or version 3, And here's, by the way, a migration guide, or here's, by the way, a documentation for it.
very often they're linked back to their repositories, which I personally think they shouldn't. In all the cases, I mean, I quickly had a chat with Pablo about, like, some of the collector, components. I mean.
there's definitely the question, should we have the documentation for all the components, or is maybe going forward the Explorer, the, How you say, source of truth?
But for anything else, I think it would be good always to point out, like, hey, you're announcing here something.
And I see, like, you're linking out to your repository, which is fine to link out to the repository, but why is this piece of documentation not on the website, right?
So yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 23:45 Yep, I agree. Completely.
Trying to find… Yeah, Does anyone else have anything else? I… I haven't even looked at my notifications for, like, the last… weak.
So I'm very behind, and I need to get caught up this week, because I'm out again next week.
Wait.
Hotel Unplugged.
Okay, I found the link, finally.
**Severin Neumann (Bronto)** 24:39 Do we have another meeting before the break? Because, like, we cancel meetings starting…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 24:46 21st.
No, I don't think we do. I think it's… the 22nd, I think, falls in the last two weeks of the year.
**Severin Neumann (Bronto)** 24:54 So this is, like, our… our SIG Christmas…
**Marylia Gutierrez** 24:59 Pardon?
Happy Holidays!
**Severin Neumann (Bronto)** 25:02 Happy, happy, happy holidays, yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 25:07 Yup.
Okay.
I guess… just one… I kind of touched on it already, but the talk that Vitor and I are doing will require us to make changes to certain pages in the docs, and we're… we're going to meet this week to figure out… we have, like, a… a draft list of pages, but we need to finalize which ones.
because those pages will be, experimented upon, we will probably freeze them to all other changes during the, experiment period. So… We will figure out a way to make that clear to everyone.
But just a heads up that, there might be, like.
20 pages in the docset that, will just hit pause on… on updates.
that… I would say not… not content updates necessarily, but, like.
refactoring. Like, if you're gonna change the URL, that would completely mess up the… the experiment, because the… the models only pull, like, only refresh themselves every whatever, so if you move a page, then it means that, you can't rely on it being picked up by the models.
**Severin Neumann (Bronto)** 26:30 Okay.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 26:31 that kind… those kind of changes, we'd have to freeze those. Obviously, if… There's a content update, that's fine.
We're not… we're not actually gonna be, like, updating pages, from a content perspective. It'll just be, like, information architecture kind of changes, so… I will, once we figure out how we're gonna communicate that, I'll let you know, but just a heads up.
**Severin Neumann (Bronto)** 27:00 Yeah, no, that's good to know.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 27:26 Okay.
Anybody else have anything else, or… Shall we take back a half hour?
**Severin Neumann (Bronto)** 27:32 No, I'm happy, if everybody else is happy.
**Marylia Gutierrez** 27:35 And I'm about to put the PR up for the changes of the pull request, so I already made the change, so you'll see a PR.
Sean.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 27:45 Excellent.
Okay, happy holidays, everybody.
**Marylia Gutierrez** 27:57 Happy holidays.
**Severin Neumann (Bronto)** 27:59 Happy holidays.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:01 You all have some… Peace and rest at the end of the year.
**Marylia Gutierrez** 28:07 Very non-stressful and very calm end of the year.
the rest of the next year as well, because Happy New Year.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:14 That would be…
**Marylia Gutierrez** 28:14 Not just…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:16 Brilliant, 2026.
**Marylia Gutierrez** 28:18 Yeah.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:19 2026 has been a dumpster fire from my perspective.
**Severin Neumann (Bronto)** 28:22 I hope so.
Some of us will not miss this year, I…
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:29 Definitely not.
**Severin Neumann (Bronto)** 28:30 I don't.
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:30 Anyway.
**Severin Neumann (Bronto)** 28:31 Always.
**Sophia Solomon** 28:33 Yep. Happy all the care.
**Severin Neumann (Bronto)** 28:34 Mark, and NCU 2027.
**Marylia Gutierrez** 28:37 Hmm?
**Tiffany Hrabusa (Raintank, Inc. – Grafana Labs)** 28:38 Right.
**Severin Neumann (Bronto)** 28:38 Bye-bye.
**Sophia Solomon** 28:39 Eddie?
