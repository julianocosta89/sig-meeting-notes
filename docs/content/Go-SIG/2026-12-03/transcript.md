SIG: GO SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Tyler Yahn (Splunk)** 00:29 Hey.
**Puneet Singh** 00:33 Whoa.
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 00:35 How you doing?
**Tyler Yahn (Splunk)** 00:37 Good, how are y'all?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 00:40 Yeah, a little… It's getting towards the end of my day, so…
**Tyler Yahn (Splunk)** 00:46 Yep. End of the day, almost end of the week.
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 00:51 Yeah, don't remind me.
Yeah.
**Tyler Yahn (Splunk)** 00:57 What's, what's your end-of-the-year schedule look like? Are you around, through the Christmas holidays, too?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 01:03 I'm… mostly off.
Between Christmas and New Year.
**Tyler Yahn (Splunk)** 01:10 Yeah, I'm off the last 2 weeks. Just… not even… Year feels like it's almost over.
Pete, how about you?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 01:22 Oh, sorry.
**Puneet Singh** 01:24 I mean… I expect… I don't know, I mean, there's still some things, some paperwork I have to do, personal stuff, so yeah, it depends how it goes for last 3 weeks, but I'm expecting it to be somewhat lightweight, so, yeah.
**Tyler Yahn (Splunk)** 01:41 Yeah, yeah, nice.
Sorry, what were you saying, Bryan?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 01:49 about… we're rewriting everything in Rust, I hear. So, that'll be exciting.
**David Ashpole (Google LLC)** 01:57 Rewrite the GO SDK in Rust?
**Bryan Boreham (Raintank, Inc. – Grafana Labs)** 02:00 Why not?
**Tyler Yahn (Splunk)** 02:02 dude, we gotta rewrite it in assembly.
**Robert Pająk (Splunk Inc.)** 02:06 Hello?
**David Ashpole (Google LLC)** 02:07 I've seen some of those. Those are insane.
**Tyler Yahn (Splunk)** 02:10 Yeah There's actually, I think I found it, like, a year or two ago, there's, like, a GO project that does that, essentially. Like, it auto-translates your code into, like, compatible assembly in, like, multiple architectures, and you're just like, that's cool.
Completely inscrutable, but, like, yeah.
I mean, it's only a matter of time, right, before… Yeah, we're not even reading the code, it's just going like, yeah, alright, at least that seems right.
Well, cool. It looks like, We probably have quorum at this point. I could probably start sharing my screen. If you haven't yet, please go ahead and add your name to the attendees list. If you have agenda items you wanted to talk about, please go ahead and add them there as well.
Pretty short agenda.
So far.
Cool, first up, I wanted to just mention this is, we kind of were just talking about it, the last of three meetings for the end of the year. I think the GC or TC has automatically already, like, canceled the last two meetings of the year, so… We're coming up on the last, last little bit, That being said, I think maybe just start thinking about, like, what your goals are for the project, I think, in the upcoming 2027. Just as we come back, I would like to maybe talk about setting those goals, and then, yeah, some sort of year-end reviewed also is probably pretty weird.
I think that that sounds like something David's also mentioning here.
Yeah, I don't know if we wanted to do that at this meeting. Well, I don't think we should do it at this meeting. I'm not prepared, or… I don't know if anybody else is prepared to do that at this meeting, but maybe we could do that in, like.
Next meeting, or the meeting after.
David, what are your thoughts on that?
**David Ashpole (Google LLC)** 04:04 Mostly just looking to see if anyone wants to… to drive that.
Or we can try and do it collaboratively, but…
**Tyler Yahn (Splunk)** 04:16 I mean, I'm happy to take a look at it. I mean, like, yeah, Definitely, I think a blog post would be good.
I'd love if we can, like, the blog team… are, I think, a little swamped with posts, especially around the new year. Maybe if we can combine this year in review blog post with, like, the what we plan for next year blog post, I think it'd be a great, combination, just as saying, like, you know, here's the results of what we got accomplished.
here's, you know, what we plan to do in the upcoming year, I think would be appropriate. But I think the… getting, like, some sort of, like, check-in on that is probably also worth, doing before the beginning of the year? Maybe, maybe we can try to, like, plan to do this review, in, like, 2 weeks?
Or maybe next week, actually, given… the EU folks might be more likely to attend?
**David Ashpole (Google LLC)** 05:15 Next week, I will be out.
I will be in the following.
**Tyler Yahn (Splunk)** 05:25 Yeah, I mean, I guess we can…
**David Ashpole (Google LLC)** 05:26 I don't have to… I don't have to be here.
That's fair.
**Tyler Yahn (Splunk)** 05:30 I mean, I guess we could just take a look really quick anyways.
**David Ashpole (Google LLC)** 05:38 We can save it for the end of the agenda. I think there was one real topic.
**Tyler Yahn (Splunk)** 05:44 Yeah… Robert, are you okay if we just take a look at this real quick?
**Robert Pająk (Splunk Inc.)** 05:49 Yes, I'm okay.
Okay. I wanted to say that I think we can also time this and even brainstorm what do we want to do next year, so even if we do asynchronously, we might have got some already ideas in our heads. Even 5 minutes, what do we think?
Let's check what's done so far.
**Tyler Yahn (Splunk)** 06:11 Yeah… So, this is only the open issues.
**David Ashpole (Google LLC)** 06:18 Makes me look really bad.
**Tyler Yahn (Splunk)** 06:25 Yeah, I mean, I guess that's kind of, like, the worry. I don't want to, like, assign, like, valence to our… Accomplishments here, it's more just… I think… I think I'd rather, like, look at this as, like, a reality check of, like, what we've been able to accomplish over the past year, and say, like, here's our developer capacity at its current rate, obviously highlighting the things that, like, we did get out, like the logs API and SDK got out, right?
Definitely some things, like, to… to… yes, to get observability finished up. Definitely some things to highlight in the blog post, but also just saying, like, you know, like.
scoping here, we did, you know, X number of extra large, X number of medium, extra number of large, so in this upcoming year, like, we, you know, maybe have more realistic goals in saying, like, we're gonna accomplish these, you know, 5 things instead of these 20 things, I think is also, I think, a better way to look at this.
So, yeah, I mean, like, this sounds good. I think that we could take a look at this whole scope, this next, meeting, and then… get some numbers on that. I think, like, it also just ties in really well with this next year, And understanding, like, what we want to move forward.
So maybe…
**David Ashpole (Google LLC)** 07:33 On most of those.
**Tyler Yahn (Splunk)** 07:36 Well, are you out for the rest of the year, or you think you're gonna get it done?
**David Ashpole (Google LLC)** 07:41 No, no, I'm just out one week, yeah. Oh, okay.
2 or 3 weeks.
**Tyler Yahn (Splunk)** 07:49 Yeah, I'm out the last 2 weeks of the year.
Cool.
**Robert Pająk (Splunk Inc.)** 07:59 similar.
**Tyler Yahn (Splunk)** 08:02 Similar to… me?
**Robert Pająk (Splunk Inc.)** 08:03 Studio. Yeah, that's my guess.
**David Ashpole (Google LLC)** 08:10 I'm out next week and the last two weeks.
**Tyler Yahn (Splunk)** 08:40 Yeah, I think also, like, getting… a number on developer capacity is good, but it also, like, this is, I think, more also looking at, like, total number of PRs that we… Merged, or addressed, or issues accomplished? Because, like.
The other side is, like, how focused was our work in getting us, like, a good measure of, like.
you know, if we're gonna do 5 issues, that also probably means that there's gonna be 20 other PRs in that time frame that are gonna come in, just on average. So, like… Yeah, like, getting, I think, some numbers for that is probably a good way to do that.
let's, I think, maybe… maybe, like, by, By the, like, end of the year, have good metrics that we want to get from this data, and agree upon metrics we want to get, and then, like, at the beginning of the year, we can do the planning and get those numbers settled, I think is a good way to do that.
Yeah.
**Robert Pająk (Splunk Inc.)** 10:06 I thought about… I thought also about, kind of, the ratio between, like, total PRs and PRs which were related to goals.
I'm not sure if you think that, you know, it's reasonable or not.
**Tyler Yahn (Splunk)** 10:22 what I just said.
**Robert Pająk (Splunk Inc.)** 10:23 Okay.
**Tyler Yahn (Splunk)** 10:25 I think that that's important, because it also is a measure of… it's a… Measure of productivity, but the ratio is a measure of, like, targeted, work in our ability to focus on things that we set out, and I think that, like.
it becomes really unrealistic if you have 100 different goals, and you know that you're gonna just go find 500 more, by the end of the year, and then you've only ever accomplished, like, 50 things in a year. So, like… You know, just to scope what we're actually doing, I think is kind of the goal.
It also means, you know, if… we find that, like, it's a one-to-one correspondence, then we should probably have more goals, right? So, like, I think there's definitely some things we can learn from there.
But yeah, let's, let's try to do that. And then, end of the year, metrics, yeah, then… Maybe the first 2 weeks or so.
That's, Yeah, okay. I think that sounds reasonable.
Is that timeline,
**Robert Pająk (Splunk Inc.)** 11:58 Yeah.
**Tyler Yahn (Splunk)** 12:00 Makes sense to folks.
If it does, we can move on. Robert, you wanted to talk about release prep?
**Robert Pająk (Splunk Inc.)** 12:09 very quick, I just want to create a release, start working on a release, like, I already started working, but… My goal is to do it tonight.
And then create also tonight, like, for you, it will be still today, a release, FPR for the release for the GO country.
**Tyler Yahn (Splunk)** 12:35 Yeah. What's going on here? We have some issues still?
**Robert Pająk (Splunk Inc.)** 12:39 Yeah, these ones are… this can be moved to the next one. I also discussed with Damien, he said that, yeah, we can move to the following one. I still decided to keep… them here, because I was not sure if some of them maybe they'll be… maybe I'll be able to merge them?
you can look at the last one. Damien said that he's… the last one, yeah.
They may have said that he's okay merging it, but I'm not sure if he actually approved it here or not.
**Tyler Yahn (Splunk)** 13:10 Mmm, no, I won't it.
**Robert Pająk (Splunk Inc.)** 13:11 No, he just said it, yeah, he just told me on Slack, but it's okay. Yeah, we have… yeah.
**Tyler Yahn (Splunk)** 13:24 Yeah, it doesn't look like there's… these are ready to go, so I would not include them.
**Robert Pająk (Splunk Inc.)** 13:30 Yes, so I'll just remove this from the master.
**Tyler Yahn (Splunk)** 13:33 Okay.
Sounds good.
So, yep.
**Puneet Singh** 13:37 We are dropping all of the… Pending 4 items that we just saw.
**Robert Pająk (Splunk Inc.)** 13:42 Yep.
**Puneet Singh** 13:43 Okay.
**Tyler Yahn (Splunk)** 13:47 Dropping by me, just postponing.
**Puneet Singh** 13:49 Yeah, yeah, I mean, removed from the, from the…
**Tyler Yahn (Splunk)** 13:53 Yes.
Cool. Alright, any other… Thoughts on this release?
**Robert Pająk (Splunk Inc.)** 14:04 It takes longer than usual.
I think that's my only thought.
**Tyler Yahn (Splunk)** 14:09 Yep.
**David Ashpole (Google LLC)** 14:10 The changelog is massive.
**Tyler Yahn (Splunk)** 14:14 Yeah.
Yeah, a lot of good fixes.
Big scroll. Okay, cool. Any other, topics folks wanted to discuss? Things that they're working on? Projects? External?
Ideas…
**Puneet Singh** 14:29 I wanted to ask a question regarding the end-of-the-year activity, actually. So… How's the… PR… number of race PRs at the end of the year, like, is it, like, usual, like… Like any other month, and you will have a lot of backlog to catch up once… Like, you guys get back on New Year, or… It will be somewhat lower than usual.
**Tyler Yahn (Splunk)** 15:01 You just mean, like, what's the response rate for people, or expected response rate?
**Puneet Singh** 15:05 No, I'm just thinking of that what is the projected PR backlog one can expect to see, if, let's say, we don't do any reviews for last week.
**Tyler Yahn (Splunk)** 15:22 Well… To be blunt, it is what it is.
That's not really, you can take time off from the project, you're allowed to, but historically.
what I've found is you get a lot less in-depth or complicated PRs, or PRs from established members in the community, and you get a lot of people who are on holiday, and they're trying to get their first contribution to the project, so… yeah, you'll see, I think, maybe a shift in the target, in, like, the… the complexity of these PRs? I don't know… Number-wise, I mean, I think it's a little less, but it's not…
**Robert Pająk (Splunk Inc.)** 16:06 I think last year, I think the GC or someone also added, like, an announcement for the whole org.
That, like, that there will be no meetings, and people may not be responsive.
In the past, like, end of the year.
**Puneet Singh** 16:22 Alright, okay.
Yeah, yeah, I think I shouldn't think too much on this, and because the whole process is asynchronous, just get back and, get a start once the whole thing resumes.
**Tyler Yahn (Splunk)** 16:37 Yeah, that's… that's a good way to do it. Or just call bankruptcy on the thousand notifications you can have. Some people do it that way as well.
But, yeah, I mean, I… it's not… we're not expecting you to stay on your computer. You don't get paid to do this, by us, so, yeah.
**Puneet Singh** 16:58 Alright, yep.
**Tyler Yahn (Splunk)** 17:00 I need you both.
**Robert Pająk (Splunk Inc.)** 17:02 Any thoughts on what we want to accomplish next year? Any high-level things? David, I don't… Tyler, or Puneet, or Bryan?
**Tyler Yahn (Splunk)** 17:12 I would need to think about it, and I'm planning on having it for January.
**Puneet Singh** 17:18 I wanted to just, you know.
I was thinking of, like, picking something and sit on it, like, think about it, and then work on it offline, but yeah, not a rush. Like, I'll also go through… some of the pending calls and see what I can pick up. Haven't decided anything yet.
There would…
**David Ashpole (Google LLC)** 17:45 I think it's, I think it's good just to pick maybe the top few instrumentations that we could stabilize. I feel like that's still a place where we're lagging a bit, but we're really close on HTTP, and… I feel like if our project had stable HTTP and gRPC, we'd be in a pretty good place.
So, and that doesn't feel too far off.
Yeah, I mean, Jeffrey.
**Tyler Yahn (Splunk)** 18:11 ZC just stabilized this year, right?
**David Ashpole (Google LLC)** 18:13 Yeah, the conventions, right, so that all the conventions are stable, so it's like… It's all just on us to go… do the… Do the work, do the audits and stuff.
Yup.
**Tyler Yahn (Splunk)** 18:27 Yeah, agreed.
**Robert Pająk (Splunk Inc.)** 18:31 What about profiling? Are you excited about it, Tyler and David? This thing which Bart started?
**David Ashpole (Google LLC)** 18:41 I'm open to supporting it, you know?
It's not something I'm, like.
I feel like GO has good profiling support.
So, it's like… Like, if I wanted to profile a GO application, I feel like I can do that today.
But maybe, like, I'm not… Like, I want the machinery and stuff to exist, so I think it's a good thing to, like, move forward over time. And I think the correlated profiles are kind of neat.
**Robert Pająk (Splunk Inc.)** 19:09 Yeah, that's also… that's what I told Bart. If we have correlated, then it's awesome.
**David Ashpole (Google LLC)** 19:14 A school bus.
**Robert Pająk (Splunk Inc.)** 19:15 Jesus.
It's not a deal breaker.
**Puneet Singh** 19:25 Can you… Yeah. Sorry.
Can you add a bit more on the correlated profiles?
**Tyler Yahn (Splunk)** 19:33 It was just that you can see, like, active traces that are going on when a profile was taken.
So, you know, that you can easily jump between… the idea is that, like, on a backend, look at, like, a trace and say, like, oh, I actually have an active profile for this.
Or the other way around. Like, if you look at profile data, you can say there was, you know, these… requests that were going on. You can look at all of the… The date… data that comes in, like a span, or that kind of thing.
Yeah, it's pretty… pretty nice. Yeah. I'm also, like… the… like, the actual eBPF Profiler project, I think, has… is kind of, like, the way to go here, so I'm also a little bit, like.
Hmm.
you know having something, kind of in the Davis thing. Like, it's nice to have something here, but it's like… you have, like, the GO actual standard library profiling, you have eBPF profiling, and then you have this profiling. It's like, yeah, it's cool, but… I don't know.
It's more a completeness thing than it is a…
**David Ashpole (Google LLC)** 20:39 Yeah.
**Tyler Yahn (Splunk)** 20:39 We have to… we have to have it, kind of thing.
**Robert Pająk (Splunk Inc.)** 20:43 I correctly remember, it's about also augmenting the results of the eBPF Profiler.
But maybe I misunderstood.
Some of the design.
**David Ashpole (Google LLC)** 20:52 That could… That could be neat, I guess.
**Tyler Yahn (Splunk)** 20:55 That's more about, like, resource identification, though, currently.
So, because the profiler has a hard time, like, understanding, like, what's, like, yeah, the resource setup, so, like, that's more where we could provide, like, value there.
The other stuff with, like, trace correlation, that is a… that is, like, an OB profiler sort of thing.
Yeah.
**Robert Pająk (Splunk Inc.)** 21:17 Oh.
Nice.
**Tyler Yahn (Splunk)** 21:23 Yeah, the trace correlation stuff already works for OB and the profiler, which is… a cool talk proposal for KubeCon EU, that somebody submitted. Anyways… But yeah, it's cool stuff.
**David Ashpole (Google LLC)** 21:41 I did actually have one real issue I wanted to raise.
So I put it in the agenda.
But,
**Tyler Yahn (Splunk)** 21:50 Oh, sorry, I wasn't paying attention.
**David Ashpole (Google LLC)** 21:52 I, I was… I don't remember what PR I was working on, but I was working on, trying to add a… an opt-in attribute? Or actually, I think there's an attribute that someone added That's opt-in in the conventions.
But we didn't… we enable it by default, so it's not currently gated, and it needs to be.
But I realized that actually the with default attributes Config doesn't work well with dynamic.
Attributes that don't come from the instrumentation.
Because if you say, here are my default attributes.
And then someone provides some extra ones via a labeler.
or with… You know, with metric attributes function, then we just drop their attributes.
And… I don't… so I don't… I don't know… For us, we could work around this by having people pre-declare their keys.
But that would be kind of breaking, right? So if when you created your… hotel HTTP thing, you said, I'm… Here are the keys I'm gonna provide. We could add a keys function to labeler.
You know, with that sort of pattern.
But otherwise, the only other thought I had was, like, whether we should go back to the spec.
for this, which I was actually about to stabilize.
I think I have a PR open with 3 approvals.
And switch it from, here's the default set of attributes, to here are the ones that are opt-in.
Or that are default off.
**Tyler Yahn (Splunk)** 23:47 Yeah, that's a good question.
I've always been kind of, like, skeptical of these, like.
User-supplied attribute, like, plugin points, essentially?
For many reasons. This is an interesting one, though.
Cause I also, like, I don't think that, like… going to the user that's using this and saying, like, give me the keys that they're… you're gonna supply here is gonna, like… because, like, I don't know if they'll always know these up front, is kind of the problem.
**David Ashpole (Google LLC)** 24:17 Yeah, right? If they come from baggage, which I feel like is, like, a somewhat normal.
**Tyler Yahn (Splunk)** 24:22 Exactly.
**David Ashpole (Google LLC)** 24:23 Exactly, right? It's like…
**Tyler Yahn (Splunk)** 24:26 Yeah, yeah, so I, I, like… Yeah, I don't know. I think maybe your idea that, like, it has to be the other, like, you have to switch with this default attribute, like.
Functionality does.
Might make sense?
But I'm like, I don't know. Yeah.
**David Ashpole (Google LLC)** 24:47 or I'll let you finish. The one saving grace, I think, would be that if we eventually had context Scoped attributes.
And replaced all of these with those?
**Tyler Yahn (Splunk)** 24:57 Hmm.
**David Ashpole (Google LLC)** 24:58 that we could, internal to the SDK, define context-scoped attributes as not being It's not interacting with the default attributes.
list that's provided.
Yeah.
So it's like, there is a path forward here.
Right now, what we do is we put all the opt-in stuff behind environment variables.
But that just means you don't get those attributes on your exemplars.
Because they never get passed.
**Tyler Yahn (Splunk)** 25:30 to exist.
**David Ashpole (Google LLC)** 25:30 Got it.
We make them opt-in just via environment variables instead of opt-in via the API that's supposed to be for opting in things.
**Tyler Yahn (Splunk)** 25:41 I see.
Yeah, that's a… That's a tough one. I definitely think… it's a good point that you raised it. It definitely needs a solution, I think, before Before we stabilize that, I don't see it completely blocking it.
Because I think there's, like you said, like, paths forward for not doing it, but, like, I think that then, if that gets stabilized, then we probably need to hold off on stabilizing, like, all these other interpretation libraries until we have a solution on that, yeah.
Like, the context scope attributes actually kind of, like.
I think that's a good reason for it at that point. Yep. It also unifies everything to stop being these, like.
Crazy one-off things per interpretation library, but… Obviously, like you said, it needs plumbing, and spec work.
I kinda like that solution, but, yeah.
It's interesting. I don't know the answer.
**David Ashpole (Google LLC)** 26:42 Okay, cool.
I think I'll probably… I think for now, we should gate all of our opt-in attributes Behind environment variables.
And so we don't break all of our labeler stuff.
And I think I'll raise this at the spec.
I think that the main question is, should we… Should we try and avoid stabilizing the with default attributes?
function.
**Tyler Yahn (Splunk)** 27:18 I mean, I think so, at least until the spec weighs in.
like, I definitely think that… yeah, like, if the spec comes back and it's just, like.
No, go a different direction, like, we want this. I'm actually interested, like, what the Java folks think on this one, because I imagine they have very similar functionality?
And how they've tried to solve it. And they're, like, super far ahead on the advisory parameter, so that's… that's definitely, I think, something I'd want to get some feedback from them on.
**David Ashpole (Google LLC)** 27:45 Yep.
**Tyler Yahn (Splunk)** 27:46 Obviously, like, Trask approved it, but, like.
Yeah, I mean, maybe actually that's the answer, just ask Trask, like, well, what are you doing here? And, like, people could try to pivot to that.
**David Ashpole (Google LLC)** 27:58 Yep, okay.
**Tyler Yahn (Splunk)** 28:01 But yeah, I definitely want to get, like, feedback before we stabilize, that… that spec.
Work for the advisory param- or attributes, yeah.
Yeah, good… thanks for finding that.
Any other thoughts?
**David Ashpole (Google LLC)** 28:29 No, no, no, I'll follow up. It might not get resolved this year, but I think that's fine.
**Tyler Yahn (Splunk)** 28:35 Yeah, I'd rather I'd rather be cautious than, get some validity metrics on that one.
Well, any other extremely important, issues that we need to resolve, that David just exemplified?
If not, we can probably end the meeting early here.
I know David's out next week, so then we'll see you all, I guess, in 2 weeks, or next week as well. But yeah, start thinking about, goals for next year.
Personal, as well as, like, if you have company goals that you wanted to get these things accomplished, try to surface those as well.
Awesome. Alright, well, I will see you all then.
Bye.
**Puneet Singh** 29:18 Cool.
