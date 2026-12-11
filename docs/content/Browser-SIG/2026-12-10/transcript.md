SIG: Browser SIG
Date: 2026-12-10
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Maxime Quentin** 00:25 Hello?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:27 Maxime, how are you?
**Maxime Quentin** 00:29 Doing good, and you?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 00:31 Not too bad.
Hi, Addy.
**Aditya Reddy** 00:38 Hey.
Good morning.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:31 Just waiting, I guess we're just waiting a couple more minutes.
But Jared's got a few topics.
I'm guessing he's joining.
Anyway, I guess we can get started. I think Jared's joining a little bit later, We have a lot of things on the agenda, jared's got a few, so I'm gonna wait for him.
to join, he said he would. And my topic is kind of a broader discussion, so I'll probably just leave it to the end. And… Adity, you have a few… topics… are there any ones that you wanted to talk about, or are you just asking for a review on all these things?
**Aditya Reddy** 03:02 Yeah, just asking for review and… Merge, but, no discussion.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:11 Are there any that have been stuck that you feel like you need… you should want to talk about?
**Aditya Reddy** 03:17 this… The one that's, retiring old packages?
Contrib 3832.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:25 I'll turn my screen now.
**Aditya Reddy** 03:27 I think that's waiting on you from October 15th, so I just want to get that out of the way.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:33 Created this one.
**Aditya Reddy** 03:36 Yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:42 Okay, Okay, and, okay, so you addressed this, yeah, sorry, sorry about that, I didn't miss this.
Let's do it now.
Right.
That was the only one that you wanted to…
**Aditya Reddy** 04:18 Yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:18 Bring up Okeechun.
**Aditya Reddy** 04:20 The… I forgot, the one other thing was… Jared might, oh, Jared joined, so it's fine. The 587. I saw your message from last night.
You were saying, get this merged in, if no other review, by noon?
**Jared Freeze (Palo Alto Networks)** 04:42 Yeah, I mean, it… look nice enough, you know? If nobody else is interested, we can… Just keep moving.
**Aditya Reddy** 04:54 Yeah, if anyone has the time, maybe another review, or… yeah.
**Jared Freeze (Palo Alto Networks)** 04:58 Yeah, it seems to match JS pretty well, so I thought that was good enough.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:05 Okay, awesome.
I can take a look at this afterwards,
**Aditya Reddy** 05:11 Yeah, that's it from me.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:14 Alright, Jared, you had some… Some topics…
**Jared Freeze (Palo Alto Networks)** 05:18 Yeah. I mean, it's just what it says, review needed.
Looks like you went over it a little bit.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 05:30 Yeah, I was just… I was just asking Eddie, like, if, if there are any of these that… Like, you've… you feel like you want to talk about, or if you're just asking for review at this point?
**Jared Freeze (Palo Alto Networks)** 05:41 Let me open 597 again, I think that's the core.
It looks like… Yeah, this was really just setting us up for… Excluding… The self-observability?
So I guess it does this first, and then kind of undoes it in 598?
But I think that was important to stop the infinite loop.
Yeah, they're stacked, because you can't actually stack in a fork, so…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:16 Okay.
**Jared Freeze (Palo Alto Networks)** 06:18 Yeah, if you guys would just check it out, I think 598 is, Yeah, it has the explicit URLs, which I think is a little easier to understand. So, for start Browser, you're gonna have… like, the exact URLs, and then for Quick Start, you just have the domain, which I thought was kind of sticks our plan of, you know, simple for the simple setup and, you know, specific, you know, for the advanced setup.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 06:53 Yeah, I like that.
**Jared Freeze (Palo Alto Networks)** 06:55 It is a breaking change, obviously, because, the name has changed to base URL, but, yeah, that was kind of… you know, it's a proposal.
So, if anybody has any… ideas, definitely post…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:12 Sounds good.
**Jared Freeze (Palo Alto Networks)** 07:14 Then the last one… Self, self… Yeah, I guess that was it.
I have another topic I want to make sure we get to. I'll just say it real quick.
So I talked with some of the JS maintainers and other maintainers. We're getting… And we're starting to get, especially in JS, around, Fetch and XHR, where we'll start talking about something, and someone will say, well, do you think we should do this?
And then we get a PR that does it.
And then somebody has to deal with the PR.
So… I would say… I would like to sort of make a rule for non-maintainers, that if we don't have an issue.
And I think we have this as a soft rule. If we don't have an issue, and it's not agreed to.
I'm going to close the PR.
like, not thanks for your contribution. I mean, I may say that, like, I don't want to alienate people, but, like, the overhead of, like, having to do a review, and figure out if it's relevant, and, like.
hold it on a list, just in case we make that decision. Like, at this point, I think we should just close it.
they'll still all be linked together, it'll, you know, go on the issue, or whatever, and it'll say closed, but I don't really have time to be reviewing, like, twice as many PRs, and it's not twice as many, it's, like, five times as many. So, I know that sounds harsh, it might seem that way, but, you know.
as I very casually said, you know, I don't work at OTEL. Like, we do this because we, you know, find it rewarding, and we really want to work on this stuff, and we may use it at work, and that's cool. But, you know, people that are not vendors, and not actually using this stuff, and just sort of having theoretical, you know, clawed… driven PRs, which, again, we all use Claude, I get it, but, like, not actually having justification, and then wasting our time, and, oh, is Martin gonna look at this? Oh, did he already look at it? Like, oh, I'll go look. Like, all that's gotta stop. I don't have time for it, so… That is my rant. I don't know if you guys agree, but I think, I've been very… cautious about just closing stuff, or kind of shutting people down, but I do think that some of these don't deserve… like, they're not in good faith, and I don't want to keep treating it as such.
So, that's… that's my very strong opinion on this.
**Jackson Weber** 09:42 Yeah, thank you, Jared, because even beyond the maintainers, even as someone just trying to approve PRs, and review them, it's difficult to figure out which PRs are actually worth any time if they are not just from a maintainer or an approver. And I don't really want to be in a space where I just ignore everyone's name who is not an approver or a maintainer. Like, that's not a good solution to this, so by you cleaning that up, I avoid… Just avoiding everyone's PR that, is not someone I know and trust. So, no, I appreciate that.
**Jared Freeze (Palo Alto Networks)** 10:15 Yeah, this is… this is especially true in JS. I think we don't have this problem yet, but it is probably coming, so…
**Maxime Quentin** 10:25 I agree, like, maybe we could also have, like, some… some redirection to some docs when we close the… when you close the PR.
With, like, what is… how we walk, and… Why is it typically a way to introduce a new, issue and to have it discussed?
like this, you don't just close the PI, maybe we link it to how we work in the report or something like that?
**Jared Freeze (Palo Alto Networks)** 10:53 Yeah, that's a great idea. Adding it to agents, I think, will help too, because then it'll… prompt people to say, like, hey, there's no issue for this, or, you know, link the issue, or whatever, and then that way it gets back on our radar as well. So, okay, I'll make a note to work on docs.
**Aditya Reddy** 11:09 Is it people asking for features?
Or mentioning they have a problem with something.
**Jared Freeze (Palo Alto Networks)** 11:17 No, no, not at all. It's like, someone with a legit issue will post Like, hey, I'm having this problem in production.
And we'll immediately get a solution that is whatever that person asked for, whatever their guess might have been, or hey, maybe we should do this, and then it's just a solution. And then somebody has to evaluate if the thing that person guessed at is any good.
**Aditya Reddy** 11:41 Okay.
**Jared Freeze (Palo Alto Networks)** 11:41 And that's not really how we want to work, right? Like, we want to look at what the problem is, and then figure out how it fits into our own roadmap. Not… Can we patch this thing extremely fast for one person in one way, in one place, you know?
It's just not, like, a holistic view of the project. Because if we just do that, if we're just closing out bugs, like, ad hoc, then there's no real sort of overview, you know? That's the issue I'm having, is that it's just gonna be more and more code, and a lot of people are fine with that.
my… our customers are not. They're not fine with that. They don't want bigger files, even if it's… an issue they're having, like, there may be a better way to do something, or a shared library, or whatever, you know? Like, Redact URL is a great example. We don't run a redact URL in every single… we don't want to duplicate that across every project. That makes sense, like, that should be shared. But if somebody finds a bug in redact URL in just one package.
then we'll get a PR that fixes it in just one package, because the original issue said this package has an issue. So, it's just these kind of drive-by, like.
Not… really thoughtful, kind of.
you know, JSPRs. That's what I'm trying to prevent. It's not that people can't solve bugs, it's that they don't understand the ecosystem, basically.
**Aditya Reddy** 13:01 Makes sense, yeah.
It's probably coming to Browser. I see the package getting bigger, more popular.
**Joaquin Diaz** 13:11 Do you feel like we should have more requirements to create a PR. Like, anyone can point cloud at something, and it will probably fix a value in 5 minutes and create a unit test, and that they're all passing and seems fine.
But I think, like, should we also be more… like, expect more tests in a way that are more thoughtful? I know, like, people actually testing in real browsers, testing in our demo app, seeing the output of the telemetry that is emitted, and stuff like that.
As a way of filtering, you know, just, someone creating, like, adding 100 lines with 100 lines of tests and saying, I'm done.
Or… How… do you feel like that will help?
I'll filter out this, maybe… not… I wouldn't say ill-intentioned, PRs, but, like, And someone who doesn't put as much time as we do on these PRs.
**Jared Freeze (Palo Alto Networks)** 14:10 Yeah, I like that, I'm not sure, rule-wise, how we would do that. I have to think about it a little bit, but I have responded a few times, like, where did you find this?
And they don't write back.
And then I feel like that might be enough to just say, hey, you know, they didn't actually run the test, or they didn't open the demo. You know, it's like, we spent a lot of time on the demo, it's like… you know, show me, like, screenshot, do something, you know?
So I think that's fine to ask. I'm not sure if there's, like.
PR roles, or, you know, if we can… Have a bot that, like, will look at tests or something? I don't know.
**Joaquin Diaz** 14:50 I mean, we can start as simple as… Changing the PR template.
With, like… Just, like, placeholders for reproductions… reproduction steps, or, like, Yeah, evidence that this is fixed on multiple browsers, or evidence that this is… it looks good on demo, or stuff like that, instead of just unit tests.
**Maxime Quentin** 15:20 Yeah, I mean, we could have, like, let's say you want to introduce a new instrumentation, you need to, like, in the PR… of, like… We just asked to, did you try… did you queue it on… on the sandbox? Did you add it to the sandbox? Did you, like, can you take a screenshot of the instrumentation working and stuff like that?
And having the template. Also, I don't know how we can enforce stuff in the template, but, like.
making sure we have an issue for each of the PR, and state in the template that if there is no issue, we might not have time to review it, or we might lack context about the I mean, I've seen some other, like, open source projects where you… the issue is a SIG, and without an issue, you… you cannot really contribute on the repo.
Usually…
**Joaquin Diaz** 16:23 this…
**Maxime Quentin** 16:23 experimentation, we have so much room for anything that, I guess, it's good to have a pattern to… to follow.
She wants to introduce something new?
**Joaquin Diaz** 16:34 Yeah, it's just, as you were saying, it's just adding a bit of friction to avoid, like, the most simple steps, which are, open a closed terminal, say, do this, create a PR, which takes, like.
30 seconds for someone, and then we have to spend a lot of time thinking about whether that is worth versioning or not.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 17:01 I do like the idea, I think, of having issues for PRs, yeah. I think we should have that rule.
**Jared Freeze (Palo Alto Networks)** 17:09 Okay.
Go ahead.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 17:10 I also wonder, like, if, if… part of this… weekly meeting. We should review any new issues and do, like, triage.
I think.
I think Alto.js does that, right?
**Jared Freeze (Palo Alto Networks)** 17:26 Yeah, but they also have an hour, so, I do feel like we… do a lot of good work here, but may not have time for that. So…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 17:36 Yeah, so maybe just, like, the ones that, like, stand out as not clear what to do with them, yeah.
**Jared Freeze (Palo Alto Networks)** 17:42 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 17:49 Yeah, and I also… We haven't used… we also haven't used, I think we have a board, but I'm not sure, yeah, I don't use it much, so I don't know if we… would it help, like, if we have… A better way, like, to show what our priorities, decided priorities are?
So that users know.
Like, if they… obviously, if it's a bug fix, it's a different thing, but if it's, Does it align, like, what we will probably spend time Like, thinking about.
**Jared Freeze (Palo Alto Networks)** 18:22 Yeah, I mean, we made this at the start of the project. This is probably the first time I've opened it.
months. So, yeah, I mean, we could, we could start, you know, looking at this,
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 18:35 It needs to be cleaned up, and…
**Jared Freeze (Palo Alto Networks)** 18:36 Yeah, looks like most things are done. So yeah, we need to just get stuff on here, I think, because this would be a place that we could point to and just say, you know, like, look at all this stuff.
Boom.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 18:49 Yeah, and I think, like, it probably needs to be updated too, because this, shows based on… I guess, types of issues.
Like, semantic conventions, I think at this point, you should just let… let's just move to the… Symantics Convention SIG.
**Jared Freeze (Palo Alto Networks)** 19:09 Yeah, that's a good point.
**Aditya Reddy** 19:13 Does Hotel have, like, a proper, like, Jira or linear… some… or something other SIGs use for… for their Kanban board.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 19:24 No, GitHub.
**Aditya Reddy** 19:26 Oh.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 19:27 Hmm.
**Jared Freeze (Palo Alto Networks)** 19:30 So, yeah, making sure things are, like, in Available or something like that, I think would be… because right now, you know, I mean, I probably do the same thing you guys do, which is, like, I… sometimes I click on the issues tab and go look, and I'm like, there's a lot.
Like, you know.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 19:48 Yeah, exactly so.
For the new year, do… maybe update our processes a little bit, improve them.
Yeah.
Yeah. There's also, like, we use, I don't know if you need to clarify… How we use our… tags on issues. Like, if you look at the issues, we do have a bunch of them that are labeled need discussion. Some of them are labeled that they need prototype.
Some of them are labeled, like, you know, good for… you know, looking for help, or, you know, good first… first good… good first issue.
So… Yeah, just… I think it may not be clear, like, which ones are good for people to pick up.
**Aditya Reddy** 20:57 Yeah, I can help with that, I'll… I'll go through the list and… Add tags.
To whichever makes sense.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:09 Yeah, I think any of those that have, like, need discussion or need prototype.
They probably need, like, someone who drives it, drives it,
**Aditya Reddy** 21:19 how does, does it… so if I tag Nate's discussion on… Some… on an issue, does it just ping all the… Approvers and meditators?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:33 No, I think it would…
**Jared Freeze (Palo Alto Networks)** 21:35 No, it's just an easy way to be able to do this.
**Aditya Reddy** 21:39 Oh, okay, you still have to probably put it in the hotel browser or something.
If you.
**Jared Freeze (Palo Alto Networks)** 21:45 Yeah.
**Aditya Reddy** 21:46 Okay.
**Jared Freeze (Palo Alto Networks)** 21:47 Yeah, I think, you know, we can have some shortcuts in Slack or something, but, yeah, I think it's really just being able to do this easily, just to see what's been triaged already.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 22:01 Alright, I think we have a few action items on that, so…
**Jared Freeze (Palo Alto Networks)** 22:05 Yeah, so I mean, there's this as well, which is super useful, but this is not for issues.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 22:11 Right.
Alright, we, we have a few minutes left, and I do have one more topic.
So, this… And I guess, like, my… this is more just, like, to bring awareness, and I guess my main question is, do we want to… In, in lieu of this, of this… conversation we just had, like, this might be a big, big, kind of, bigger topic, and the question is, like, do we want to tackle this and work on this?
why this, why this came up now, is because, like, we have recently merged the Web Vitals, navigation ID attribution.
and the navigation ID attributes, it's very useful because it maps to soft navigations, like, so Chromium now has the soft navigation performance entry.
So you can, you can, You know, if you work… if you work.
Collecting… if you were collecting signals about soft navigations, you could attribute web vitals to that. So, I guess first question is, like, do we want to add soft navigation support?
Then how would we do that? And the interesting… and then a separate, kind of… separate question for me is this navigation ID attribute, it seems like it doesn't apply just to Web Vitals, it would apply to other signals, and in fact, in the spec, in the W3C spec, it is on… on, like, the base performance entry class, so… all of the performance entries now, in Chromium at least, have navigation ID.
So that seems… that sounds to me, like, more like… An attribute that would belong Maybe, like in a, you know, like in a… processor, or something, like, similar to the document URL that we have.
So there are a few questions there, but I think the first one to start with would be.
Do we want to capture soft navigation?
**Joaquin Diaz** 24:56 I work on this, on Embrace both.
Excellent. And, yeah, we capture it as a… Bun, I think.
I think it's useful for users, I think it's very… But it's really tied to our page discussion that I said I would take on, but I didn't yet.
So I think it's all related to whether we… how we want to, cover pages, whether that's an entity… Or what do we do with that? Because now this is probably going to help us to find where a naked page Saturn ends.
Only in Chromium, of course, but… I still like most users are on Chromium, so I think it's fine.
Yeah, I think it's important to take a look, but I also think it's really tied to the page.
Thing that we've had to discuss.
And, about Navigation ID, I don't think a processor may work, because you… That you… when you're out of service stuff, you get stuff.
As… as it comes, it may come late, so there is no, like, navigation area you can read from anything, it's just you get… a new attribute on some of the performance events that is called Navigation ID, that is attached to when that event happened.
And you may not be… the current page, or the current URL.
So it's something that you… I think it's… if it is something that we care about admitting, it should be attached to everything that we emit.
By using the observer.
Tweak anything there.
**Maxime Quentin** 26:41 Yeah, I think, regarding soft navigation, it also brings, like, Joaquin was saying, like, it brings back the question of entities. If you have soft navigation, but you cannot, like, aggregate All the signals that happened on the soft navigation, maybe you lose a bit of value, so… like, having a way to have a navigation ID on all signals, to me, would be very ideal, so then you can… Really differentiate, like, Regular, like, Full load… full page loads and, and soft navigation, and then, like, you… you… you… you differentiate, like, route changes.
And, like, all the preferences, vitals you have on root change.
Rather than on regular page load.
Because then, like, if you have a vital that is super quick, on a soft navigation.
who cannot make the difference between the AV load and the root change?
I feel it's a bit tricky to…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 27:48 Yeah.
**Maxime Quentin** 27:49 tourism.
And for the entity, we are… I mean, I'm still, I'm still a bit lost on how we could have A resource that rotates, and what the semantic, Like, recommendation for that?
**Joaquin Diaz** 28:08 Yeah, so, There are two things, like, the navigation, this new navigation event, is also tied to, how much time it takes for the Browser to render the new page, so you get more… performance information?
different from… you have the navigation API, where you can just add a listener that tells you when the route changes.
So, I mean, you can use that for knowing that, but then on the self-navigation API, it's more like a resource Timing thing, like, what you get off, or, like.
I think it's called paint something… all the time, the time since you started soft navigation till the end, that ends means that it renders most of a page.
So Chrome is, like, waiting for the page to render, and it's a sort of LCP that it knows that most of a page renders, so you get how much time it took.
And then you also get, the element that triggered that navigation.
So, what we did on Embrace, we used a navigation API to Signal when some… when a page changes, and then separately, we have the self-navigation Performance entry as a span that tells us, like, how much time it took for the page to change the page.
And which, which interaction triggered that change.
So it's like, for me, these are different concepts. One tells you how well your page, your app navigates, or how efficient is to render a new page, and then the other thing is just listening to page changes.
But it's all tied together to patient entities and everything, so I think… we should… when working on this, we should take a step back and try to define as much as possible how we want to handle all this, like, pages, navigation, URL changes, and all that stuff.
**Maxime Quentin** 30:03 Agreed.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 30:05 Yeah, for me, it also kind of… Made me remember our, discussion we had at the very beginning of this project, when we were trying to, like, figure out what page view… Page view is… And, you know, like, we… before, and, like, the outcome of that was introducing the navigation instrumentation, which just uses the navigation API, but it doesn't, like, represent necessarily, like, the logical page views that users think about, right?
So… I guess, I guess, like… now that Chrome does have this, like, it's possible to to kind of, like, revisit this issue. Because I think the navigation event, like you're saying, Joaquin, like, it just gives you, like, the very basic signal that something changed in the URL, but it doesn't, like, tell you that it was significant for the user, or, like, it doesn't give you, like, some other metrics, so… Hmm.
**Aditya Reddy** 31:09 Just as a heads up, on the W3C side, like.
I couldn't attend their call, because they also, for some reason, do it 10.30 to 11.30 on Thursday.
The discussion is ongoing on, now, the interaction to first paint to differentiate between user interaction timing and agent interaction timing, because agents are driving browsers now.
And the timing for them is… how it shows up is very different in the metrics collected, because they move… they navigate very differently than how you would visually.
With the Chrome MCP. So, they're going to introduce agent interaction measurement.
And that will flow down soon.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 32:02 Interesting.
**Joaquin Diaz** 32:04 Yeah, I think we'll see, in the future, really hard changes on that front. I feel like I saw somewhere… An ad for, Browser for Asians.
like, an agent wouldn't care about the page looking nicely with CSS, all that stuff, so… it doesn't care, like, why I wait for that to load. So, I can see in the future how probably it may change destinations on how That also needs, performance of servers and stuff like that.
But yeah, that's… that's a whole new, different conversation.
**Jared Freeze (Palo Alto Networks)** 32:42 Well, we actually talked about this. There's… sometimes, yes, right? So there's a difference between web fetch and, like, computer use.
So, if a person is watching the agent do it, that's different than the agent, like, fetching HTML, which… basically, that was kind of, like, why the conversation stalled, is because there's, like, nobody really knows what to measure. It's like, okay, if a person's watching me fill out a plane ticket… sorry, if a person's watching an agent fill out a plane ticket, is it the person?
like, they said they want the agent to do it, and they're watching it happen, so, like, you know, what do we… what do we do? So, there's, like, this hybrid as well, where… I don't know if anyone has a good answer, but, you know, it's not really a semantic conventions problem. It's like, what is the… what is a person?
**Aditya Reddy** 33:30 They were discussing that. It's like, basically, they don't want to say agents are corrupting the measurement or anything like that.
They're putting the responsibility on the page owner?
That they can send a new property as to whether it was agent-driven or user-driven, and… Just so the metrics are correct.
And it'll be up to the owners responsible to… if they want to show agents and users differently, if they don't, it just comes… all comes in as one.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 34:12 I just wanna say, like, we were 5 minutes over time, We can… we can put this on the agenda for next week to continue this discussion.
Does that sound okay?
**Jared Freeze (Palo Alto Networks)** 34:23 Cool.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 34:23 And, I mean, if you have any thoughts ahead of time, like, the issue that I linked is, like, at least for the sub-navigation, you can, you can comment on that issue.
Huh.
**Jared Freeze (Palo Alto Networks)** 34:34 Thanks, everybody.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 34:35 Alright, thanks.
