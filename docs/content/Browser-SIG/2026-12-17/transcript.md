SIG: Browser SIG
Date: 2026-12-17
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Maxime Quentin** 01:16 Hello!
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:17 Hey, Maxime.
How are you doing?
**Maxime Quentin** 01:21 Pretty good, pretty good. And you?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:24 Not too bad.
Ready for the holidays.
**Maxime Quentin** 01:28 Yeah, likewise.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:30 Damn.
**Maxime Quentin** 01:34 So, this is the last SIG before New Year, right?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:38 It is, yes.
Yeah, I think, I think the whole… the whole OpenTelemetry project has no meetings for the last… for the next two weeks.
**Maxime Quentin** 01:50 Nope. Yeah, perfect.
That makes sense to me, but I'm French, so… Some stuff are different in other countries.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 01:59 Yeah, yeah.
I wondered if it's gonna be… really slow today, too. It might be… I don't know if it's just the two of us, but…
**Maxime Quentin** 02:13 I mean, if it's just the two of us, we can consult if you want, or if you have topics, I'm also open to.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 02:20 Yeah.
Let's just wait to talk a few more minutes and see.
Did anyone… sounds like… I'm expecting a lot of people are already on… out.
Let's see… Fair.
Nobody said anything.
**Maxime Quentin** 02:48 So, big change in the client SIG, right?
If I understand correctly.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 02:55 What do you mean?
**Maxime Quentin** 02:57 Like, I've seen some kind of, like, the semantic convention have been migrated from, the regular, SamConf to client SAMConf.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:09 Yes, yes, a lot of them have, yeah.
**Maxime Quentin** 03:11 Cool.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:24 Hi, David.
**David Luna Bistuer** 03:27 Bye.
**Maxime Quentin** 03:28 Nope.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 03:31 Hi.
Michael, do you pronounce your name Michael, or is it differently?
**Michal Mocny** 03:57 It is, Michael. I was born in Poland, and it's the Polish spelling.
So if you are Polish, there's a different way to pronounce it, but I grew up in Canada, and so it's just Michael.
Gotcha.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:09 I was, I grew up in the Czech Republic.
And, it's, like, the pronunciation of that name is very different, so…
**Michal Mocny** 04:18 Is it actually? Okay. It's Michal in Polish. What is it in Czech?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:21 It's Michal. Michal. Yeah.
**Michal Mocny** 04:28 I have not spent enough time in the Czech Republic. I've been through Slovakia several times, and I keep meaning to… never been to Prague yet. Been to lots of Europe, but not Prague.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 04:38 Yeah, you should.
Anyway, it's, it's 6 minutes past, I don't know if anyone else is gonna join.
I do, I mean, there's… I do have, like, one quick thing on the agenda.
Let me share my screen… Hmm.
So there's, we have… So, a long time ago, I think, A few months ago, I opened this issue to… To add the registry for semantic conventions to this repo, but since then, we have actually spun out the, the client-side semantic conventions group, and, there's been… now, there have been two releases with, client… client-specific, semantic conventions, so, I want to continue on this issue now, and start… start, generating constants, in this… in this SDK.
from that registry. So I did update this issue with, kind of… The next steps here.
And… Opened a draft PR, That, that does… do that, so what it, it uses Weber to, To generate constants from that registry, from that federated registry.
And so it replaces all those hard-coded, constants that we had for attributes, and, There's a… the main thing, there's a script that does this, and it adds, like, it adds two generated files that are actually committed, so… But before I open… this, this PR4 review, I just wanted to… like, I did not get… there were no comments on this issue, I think we are in agreement, but I did want a people I want to give, like, especially the maintainers some… approvers a chance to, like, just kind of look at this and, just, you know, give thumbs up that, like, this is the direction we want to go.
I don't think there's anything controversial about this, but, yeah, once… So, take a look, if you have any concerns, just… Comment on the issue.
The PR shows kind of the approach that I'm proposing.
And then I can open the PR once we have… consensus, and… Get reviews on that.
Hmm.
Yeah, I mean, there are no… I think, David, you're the only other maintainer here, so… Yeah. Maybe, like, I'll bring it up again in January. I don't know, it's the last meeting of the year, but…
**David Luna Bistuer** 07:34 Okay.
A good question, then. I see that the attributes and events, and they are, added directly into the… instrumentation and SDK packages.
That's different from the other OpenTerremities AI, I think, that they use their own.
Package. OpenTelemetry.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:55 Yeah.
**David Luna Bistuer** 07:56 semantic conventions.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 07:59 Right.
**David Luna Bistuer** 08:00 Well, I guess right now it works for that, because it's only the SDK and instrumentations that are using the semantic dimensions. I don't know if there is any other case.
Maybe, Well, I guess if some woman shouldn't implement their own instrumentation, they would depend on instrumentation package, right?
See, they can import.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:23 That's a good question. I… I don't know, I didn't think it was worth it quite yet to… To, like, create another package at this point.
**David Luna Bistuer** 08:34 I agree.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:36 So…
**David Luna Bistuer** 08:36 negative.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 08:37 Yeah, and, like, all those… all those conventions are also… In development still, none of them are stable.
I think… I think Juan's probably… I would say… my proposal would be, once… once the registry has some stable conventions, that it would make sense to create a new package. I think for now, I would just keep them like that.
**David Luna Bistuer** 09:01 Yeah, makes sense, makes sense. Actually, we… also, we need to… I would say that if there is demand on that.
Yum.
Yes, okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:13 Okay.
**David Luna Bistuer** 09:14 Yeah, sure.
I'll review it. Thank you.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 09:17 Thanks, David.
Alright, abinet.
**Abinet** 09:27 Yeah.
I, yeah, so I, I just created this issue yesterday, and, did say Aditya has already… commented on it, but I wanted to discuss it, here, so they, the, issue I have is, like, the fetch spun currently, The phage instrumentation we have in open trees is ending the span at, at, at the time, at, at, at a time where, I mean, after cloning the… body and waiting for the downloads on… separately. It just decides when to end it by… by… the instrument machine decides the time at which the fetch spun should end, but the browser also reporters' timings, right? From page start to response end.
So When, when there is a gap between response end and the actual end of the span, it kind of raises some questions, like, what is… what's happening between this time and… Should this actually be the end time of the fetch span, or… does the fetch span, is it replanting the fetch itself, or is it… also representing the… the time it took to create in the span, like, a separate process for the spawn processing, so… So is that The idea is, is it possible, like, for example, if Response is available, sometimes it could be unavailable in some… Cases, maybe if the buffer is full, or some other cases, but As long as it's available, should we use response in as the end of the fetch sponge too, or… Is it… Is it okay to continue us?
Ask this and, provide some kind of documentation or some kind of explanation for… The, the gap between the response end, spun end.
So, for other spawns, for example, for a document load spawn, for example, we use the document load event int as the int span in time. We're not using the… the time at which the span actually is in the, like, the current time in the browser. We're not… using that, we are back-timing to the… Load event in time. Also, for resource features, we are using the response end time for… That one, so this seems a bit… in Quentin, so that's what I want to discuss, yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 12:10 Right, so like you said, like, for the document span, we use the navigation timing.
**Abinet** 12:18 Yeah.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 12:18 Value, so we actually wait for navigation timing in the document.
**Abinet** 12:23 We are… we are waiting for navigation timing, and we are using that load End.event, or… I think the escort term,
**Michal Mocny** 12:34 So…
**Abinet** 12:34 This is just a load event, I think, load event end. We use that time as a spying in time. We're not using the time in the browser, the current time in the browser, when ending it.
**Michal Mocny** 12:47 I don't have any context on the span side of the problem, but I have a lot of context on these values, if I could…
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 12:55 Go ahead.
**Michal Mocny** 12:56 So for navigation timing, load is, like.
documents load event, and that is sometimes very useful and sometimes completely misleading, and it is, anyway, has its upsides, has its downsides, so I won't compare that, but for resources specifically, the response end marks the time the network bytes were received in the network, like, layer, network process.
It doesn't mark the time when that response becomes available to the document.
So, if you have an image on the page, and it requires a resource to actually render the image, you'll get the time that the bytes were downloaded, but if the page was blocked, you are not seeing the image.
Or if you have a fetch, and you have an await, and you want to have a continuation that runs after the fetch is available, response send does not measure the time that the continuation runs.
So, in network panel, if you do, like, a local trace, you'll actually see, like.
A left-hand whisker, which is how long it takes for the response to start getting fetched, and then you'll see the time it takes for the response to be fetched.
And then you'll see a right-hand whisker, which is how long it takes for the response to become, like, loaded or available.
And Resource Timing does not currently report that right-hand whisker, if you're accustomed to looking in local lob traces. We've talked about this, we've talked about either exposing that extra timestamp.
to resource timing, so you know how much longer it was waiting in queue before the document accepts it. Or, the other way around, whatever happens on the document that needed that resource might get a sort of indication of how long it took to wait.
So for… if you have paint timings, there's a load time value on the paint timings, so it's not the response end, it's actually how long it took for the documents to actually, like, acknowledge this response. So it's kind of exposed for paint timing specifically, and there were proposals for, Like, long animation frames when you report scripts to basically say, this script is running because it's a continuation for a re… For a fetch.
And it was available to run much earlier, but it was spent, like, it spent time in input delay.
So there are several proposals to sort of expose more timings.
And so I don't know if you're trying to capture a more similar concept, like, how long did it take to fully load this resource, including acknowledging it on… in the document, which would be, I think, what you mentioned, the navigation timing. It sounds more similar to that.
So anyway, so there are.
**Abinet** 15:43 There's…
**Michal Mocny** 15:43 There's some active projects in performance timeline world to actually expose that, and it sounds like that's what you want.
**Abinet** 15:53 Yeah, if that is done, or, like, if that is coming from the browser, and we are using that time, for example, let's say we added that time that you said that took for the paint, or for some other process.
In the, fish, we added it in the fetch timing, resource timing, and then we can use that time also to end the phage span. But this time, we are using our own, like, the time it took to process the phage, like, it separately close the body and waits for that resource body to end, and then it reports its own time, like, the gap can be, like, a few milliseconds, or even nanoseconds, but… it's not actually, I don't think it's actually measuring the pain time or some other process taken in the… in the future. It's just…
**Michal Mocny** 16:43 Are you right? Your span and… is that the time you observe the resource timing, or is it the… or do you wrap, like, fetch calls, and it's the time that the fetch result becomes available to the page?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 16:59 It's the latter.
So, like, so we have… we have two instrumentations. One… one generates spans by… by wrapping the fetch and XHR.
APIs, and it's only used for the network calls that the app actually makes, and then we have a separate resource timing that just takes it from the resource timing API and generates events.
**Michal Mocny** 17:22 So to me, it sounds like what you have now is more like what we'd like to have eventually, and the resource timing, response start, response, end would be like a middle subspan where the resource was actually fetching.
there's a delay to start response.
and then there's a delay to sort of process the response. And it sounds like you're getting this now, and I would… I would probably venture out and say that's better.
Then, falling back to just response end.
Because, yes, it could be just a few milliseconds, but there are many situations where there's a long delay because there's some jank on the page.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 18:04 Yeah.
**Michal Mocny** 18:07 Eventually…
**Abinet** 18:08 Browser is busy with some other thing, yeah, it can also get higher, yeah, under some.
**Michal Mocny** 18:13 Yes. Yeah, and there were requests to expose Like, requests start a little bit more effectively on resource timing.
Anyway, there were a range of conversations at TPAC this year, so I think… I think that would match better what you're already measuring with the SPAN.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 18:38 Abinet I would also say, like, that, like, if people want the accurate measurements, they can always look at the resource timing events.
Sorry, is there.
**Abinet** 18:52 God.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 18:53 Yeah, so is there a.
**Abinet** 18:54 The issue is, like, when you have discrepancy between the response in that report by the phage and the spawn in time by the phage. If you are using duration as, like, for example, as a metric.
You would have a different… metric done using response minus fake start, for example.
**Michal Mocny** 19:13 Would it… would it be not possible to just have two spans, like one child span that represents the… response starts to response end, and then an outer span that is, like, from the initial request creation to the response acknowledgement. So this is, like, to me, that's, like, what I see in DevTools when I have the rightmost, or the leftmost whisker, the middle block, and then the rightmost whisker. And often those whiskers don't matter, but sometimes they're very long.
**Abinet** 19:41 Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 19:43 Yeah, I mean, so, That would require some rethinking, like, the way we have kind of designed this right now is that, like, hotel has, like, separate pipelines for spans and for events, or for logs. And, you know, like, the logs… logs can get, context about the… if they… if they happened in, like, the context of a span.
But, you know, some… Like, we, we did, like, we did a separation, like.
into two instrumentations on purpose.
So that's, like, first of all, like, the fetch… the fetch instrumentation doesn't… just wraps the fetch… fetch API, and it doesn't have to wait for the resource timing API to report. It can, you know, it can send the span immediately.
And also, like, some users might want to adjust the events, and not the tracing.
So, like, the, you know, like, the idea was that the events give you all the timing that you would, that you would want, and then the spans like, the primary use case for the spans is to connect to traces in the backend, essentially. But I mean, like, the, like, I'm not sure, like, that we would get a lot of value for having, like, a little tiny span in the trace, but… I mean, it's maybe… That's my take on it, but…
**Michal Mocny** 21:08 You see, so for alignment with the backend, the response itself is all that matters, is what you're saying?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:16 Yeah, I just… Yeah, the overall duration of the… of the… Right.
**Michal Mocny** 21:21 Because the back end was done sending when response end happens, and then… Okay.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:28 Fair.
**Michal Mocny** 21:33 Thank you.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 21:41 Okay, well, I'll let others, you know, look at this, and… Uncommon, but yeah.
**Abinet** 21:51 Yeah, so for now, we just, Saying that, that, that feature wrapping is… Why the timing is varying, and we should… Keep it as is for now, as, that's, Yeah, that's, that's a decision now for now, right? Maybe if there is someone who's interested, we can still discuss it later, maybe some other day.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 22:22 I think so, yeah. I'm not sure that it's worth, like, adding the resource timing back into the fetch instrumentation, but I would wanna hear from others.
That's all.
**Abinet** 22:34 So, currently, it's resource timing removed from the fish instrumentation in the current, of the telemetry Browser FH instrumentation?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 22:45 I think it is, yeah, because, like, the… so the original… fetch that was in the JSContrib had it included, but then we, like, separated it in this… SDKing into two instrumentations.
**Abinet** 22:58 So, in the current one, what is the end time for the fetch spawn?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:06 Oh, it's… it's… it's when it resolves, like, when the fetch… with the fetch API call Returns… the promise resolves, essentially.
**Abinet** 23:20 So, at the same, like, there's no change on that one.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:23 Yeah, right.
**Michal Mocny** 23:25 And can I ask, the decoupling from resource timing, you mentioned it so you don't have to wait for the timing to become available so that you could report more eagerly?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 23:33 Yep,
**Michal Mocny** 23:35 Okay, there was a… proposal at TPAC this year To, immediately provide resource timings, even before all of the timing values are marked, so that you could observe in real time, almost like a fetch observer, and there was some discussion whether we want a proper fetch observer or just a resource timing, live entry, whatever.
So if… if that part of the problem was addressed, would you be able to, and would you be interested in, sort of, attaching more of these timings? Like, is it… is it just that measurement gap that was the problem, or do you think it's, like, an unnecessary amount of extra detail?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 24:14 I think it would be useful for this use case, I guess.
I don't think it would change how we actually, approach the instrumentations, because I think there's still… There is still value in having… in reporting the resource timing logs on their own without the traces.
**Michal Mocny** 24:33 bet.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 24:34 Yeah.
Alright, we have just a few more minutes. Michael, since you're here… I just… I… last week, I brought up this… this topic of the self-navigation and navigation ID, I think you've been, you know.
you know a lot about this, I'm sure, so I would like to discuss this in more detail. We don't have time right now, but… Are you planning to join again in the new year?
**Michal Mocny** 25:10 I plan to continue joining. I have a lot to learn, but I'm happy to teach any of these things that you have. I was the tech lead for this project.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 25:18 Awesome, yeah. Yeah, I think what we, I actually opened this issue here, if you wanna take a look.
Is… is essentially… asking if we should and how we should, report self-navigations, now that they're being reported by Chromium.
And part of that is also deciding what you want to do with the navigation ID attribute, because that seems like… it seems to me… it feels to me like it should be something that's on… Kind of ties all, all, you know, signals together, not just, not just, you know, yeah, so…
**Michal Mocny** 25:57 Here, in 2 minutes, I'll tell you the way I describe it to folks. So, there is an interaction ID, And there is a navigation ID.
Interaction ID tells you why certain things happened.
there was a new interaction, it caused some event timings, it caused some resources to get fetch, it eventually caused some paints, and it caused a navigation. The interaction is why these things happened. So there's an interaction ID that starts as soon as someone interacts.
Eventually, the page updates its URL, it paints a sufficient update, and so you're now on a new view, and we move the navigation ID up.
This tells you when things happened. So, like, some paints happen still in the old URL, on the old view.
Some paints happen after the new URL, in the new view. So navigation ID is a little bit of a lagging indicator of something happening. So both are useful.
So in the context, no pun intended, of, like, tracing, I think interactions and interaction context is going to do more, like, map better to grouping spans.
However.
all of the subsequent logs that happen in the new navigation with the new navigation ID, like new resource timings, that's telling you all the new things that started once the user was on the new view. So, anyway, like, hopefully that distinction of, like, why something happened versus when it happened is a useful distinction.
Because I think a… an… Something folks expect is you could use navigation ID for grouping, and then you realize it doesn't really help you with the performance of the navigation, which is the most important part, because that's, like, a transitionary period, so it's really hard to know what was in the previous navigation, what was already for the next navigation.
Gotcha. So that's where we settled.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 27:56 That's you.
**Michal Mocny** 27:57 And I'll read this, and we can have a longer conversation, for sure.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 28:01 Sounds good, yeah, thanks for the… for the context, yeah.
**Michal Mocny** 28:04 Yeah. And we have talked about, like, could we do a mapping from interaction ID to trace context somehow, easily?
Like, do these concepts align sufficiently that it's a very simple one-to-one? It's just a matter of format?
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 28:22 Okay.
Great.
Yeah, I think, like, I do have a lot of questions about this, but I did notice also that in… in the spec, navigation ID is actually part of the, on the base, base resource Is it, yeah, the performance entry?
**Michal Mocny** 28:39 It's Observer. Yeah. Yeah. Book of Run Century, yes.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 28:42 Yeah, so it kind of implies that, like, it's reported by all of the performance entries, right? So…
**Michal Mocny** 28:47 In Chromium, it is now reported by all performance entries, but it only tells you, like, which slice of the timeline it, like, was created in.
what we're slowly doing is also exposing interaction ID to more entries as well.
So, at the moment, you only know new interactions and their event timings.
And you only know the eventual paint updates and soft navigations?
But there's a project to expose this to resource timing, so you'll know exactly which interactions caused which resources to get fetched. There's a project to expose it to long animation frames and scripts, and so you know things running on page, etc, etc. So, we're gonna keep plumbing that. And those values sometimes are the same, but often are a little different.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 29:32 Okay, okay, sounds good. Yeah, I think… I think we'll… yeah, let's have, like, a more detailed conversation about this in the new year, and I'd like to just see if you can come up with how to model this in hotel, so…
**Michal Mocny** 29:46 Yep, I've opened the issue, I'll see if I can get to it.
Alright.
**Martin Kuba (Raintank, Inc. – Grafana Labs)** 29:50 Alright, thanks everyone, Happy New Year.
**Michal Mocny** 29:53 Yeah, Merry Christmas, I've been in there for years.
**Abinet** 29:56 When you're in.
**David Luna Bistuer** 29:57 to you. I…
