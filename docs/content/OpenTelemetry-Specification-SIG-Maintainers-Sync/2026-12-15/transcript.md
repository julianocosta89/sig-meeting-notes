SIG: OpenTelemetry Specification SIG + Maintainers Sync
Date: 2026-12-15
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Jason Plumb (Splunk Inc.)** 03:39 Do we know who's running today?
I mean, someone does, I don't.
**Trask Stalnaker (Microsoft Corporation)** 03:45 I think the person with the Santa hat should drive the meeting.
**Jason Plumb (Splunk Inc.)** 03:50 Whoa, whoa, whoa, whoa there. That's,
**Jack Berg (Raintank, Inc. – Grafana Labs)** 03:55 David, I think you're on, on the TC on call rotation.
**David Ashpole (Google LLC)** 04:00 Oh.
Okay.
Well, welcome, everyone.
If you have any topics, please add them to the agenda. I think I need to follow up with whoever was on call last week.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 04:21 It's me.
**David Ashpole (Google LLC)** 04:23 Okay, did… did you pass off everything?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 04:26 Just now.
**David Ashpole (Google LLC)** 04:27 Okay, great.
Thank you.
**Jason Plumb (Splunk Inc.)** 04:50 Well, this first topic might take longer than seven and a half minutes, given what Robert has typed, but we can give a good attempt. Basically.
Kotlin is reviewing some of the API surface, and deciding if we like the shape of things, and while we move forward, and we came across span events, and I was like, whoa, I don't think we should build those, because those are deprecated, but it turns out they're not actually deprecated, and I'm like, what do we want to do?
So I said, I will take that to the spec call tomorrow, and here I am.
And it looks like Robert did some research.
And… goes back to an issue that was opened in March, I guess? I haven't read this yet.
But it sounds like we're kind of at this, like, stalled or conflicted state right now.
**Robert Pająk (Splunk Inc.)** 05:35 The issue… the issue is just gathering feedback after the blog post.
When we were saying that we are announcing.
Some people are very much in favor, that it's good that we have some, you know, recommendation, but there are also some, some feedback which said that they are using, you know, that people are using this, they have some models, some people find that also they like that the span events are coming together, and not as a separate thing, you know, that you can still, you know, because if you have these separate pipelines, you can get the events later than the span event.
And so, there are different use cases, some opinion also, for some people, the span events are tightly coupled to the span, and they do not see reasons. So, there are a lot of edge cases, and I think, if I'm not mistaken, the somatic conventions prefer using events, especially for things where we create only events. You know, something was detected, some kind of, you know, some things are natural, will be just events.
And, after those feedback, especially that we agreed that we will skip the model So if we have the model, I think it's fair to still keep this API, but we may consider just adding some spec documentation to recommend to using normal events. That's my current point of view, after, I don't know, this kind of time of gathering feedback. And I… I just think that removing or deprecating We'll just… make some people very angry, mad, and it will… people may be mad at us, and it may cause more harm than positives. That's my personal opinion.
**Jason Plumb (Splunk Inc.)** 07:13 Okay, and before we go to the hands, I just… I remember there's also, like, there were some ideas about having bridges to support the two, and I think there's even, like, some prototypes or some code that does that in some of the languages, so…
**Robert Pająk (Splunk Inc.)** 07:26 Correct.
**Jason Plumb (Splunk Inc.)** 07:27 Okay, I think Trask is first.
**Trask Stalnaker (Microsoft Corporation)** 07:30 Yeah, so I saw that feedback, Robert, but I… I think that was confusing the… that we are deprecating span events at the data model level.
Because… and we had that exact same feedback originally, which is specifically why we did not deprecate it at the SDK level and at the proto level.
And we have no intention of deprecating that. It's only at the API level.
So I… I don't know, I… I'm… personally still in favor of deprecating it at the API level. I haven't seen any new arguments.
About that.
**Jason Plumb (Splunk Inc.)** 08:17 It isn't yet, just to be clear. Like, the OTEP says that's the direction we're going, but if you just read the spec, it's not yet deprecated.
Okay.
**Robert Pająk (Splunk Inc.)** 08:35 Arlof?
**David Ashpole (Google LLC)** 08:37 Provost?
**Carlos Alberto Cortez (Dash0)** 08:39 Yeah, sorry, yeah, so my, my, my suggestion is that we to remove them in the content API for now. If we were to ever, ever put this, impact into the API, that could mean… like, a big step, which I don't honestly see happening, and we can… if that happens, we can add them at the code NAP level. I suggest we just keep them out for now.
**Jason Plumb (Splunk Inc.)** 09:06 Okay.
Cool.
**Trask Stalnaker (Microsoft Corporation)** 09:10 I think it's fine.
**Jason Plumb (Splunk Inc.)** 09:12 To leave it out until it's needed, or…
**Trask Stalnaker (Microsoft Corporation)** 09:14 Yeah, I mean, if… if there's push… you can always add it later.
**Jason Plumb (Splunk Inc.)** 09:19 Okay.
That answer? Liudmila?
**Robert Pająk (Splunk Inc.)** 09:23 That's how I also proposed in the comment, under spec Meetings, that maybe we should make just a little step that… just make it optional. So it would be spec compliant, but it's not that aggressive as duplicating. And then, depending.
**Jason Plumb (Splunk Inc.)** 09:37 What do you mean by that, Robert? Make it optional. I mean, it's either in the API or it isn't.
**Robert Pająk (Splunk Inc.)** 09:42 I mean, that sometimes in the API we say that a language may or should support some… some API.
it does, you know, there's not a must. Usually, if there's nothing, we assume that it's a must, but in some… for example, I think for enabled, for instance, there's a language which says that languages may support enabled, but don't have to. I was thinking just, you know, bureaucracy, but just to make it clear.
**Jason Plumb (Splunk Inc.)** 10:09 Okay, okay, I think I see what you're saying. So, I mean, if there's an interface… Or whatever. Okay, I see what you're saying. Yes.
Believe me, I…
**Liudmila Molkova** 10:23 Yeah, I was going to say that we wanted, just to remind that we wanted to deprecate them so we don't have two things to do the same job.
And it's been very confusing.
And if a few people get angry, I'm sorry, we still have pus for them.
But I shouldn't be the reason for us to… Keep two different… Signals that are also look similarly on backend, and sometimes they are the same.
So I think we should continue down this road, I also wanted to use this chance to maybe I forgot where we are. I think we wanted to stabilize the logs fully, and this was the reason we didn't deprecate the span events.
And I think the blockers were somewhere around the prototyping for a semantic convention.
events, and I think we probably have prototypes by now.
We can pull it up and see if we… if we can start the deprecation pass.
**Jason Plumb (Splunk Inc.)** 11:39 Sounds familiar.
**Liudmila Molkova** 11:47 So maybe, well, it's our last meeting for the year.
By the next meeting, if I'm still alive, I'll try to prepare what we have left before we can start deprecation.
**Jason Plumb (Splunk Inc.)** 12:02 Cool.
That also works for me, thank you.
Well, not too much longer than seven and a half minutes, I'm cool to call that one done.
**David Ashpole (Google LLC)** 12:25 Great.
Robert, you have the next topic.
**Robert Pająk (Splunk Inc.)** 12:31 just looking for reviews of this, PR about removing the deprecated exporter Specification.
we called… we… I don't know how, it was, like, a year ago or something, I do not remember who said that it would be removed in December, I just thought it would be nice to merge it and ship it in… in the release, which Carlos is preparing.
That's all from my side.
Liudmila, do you have a question for this?
**Jason Plumb (Splunk Inc.)** 13:04 There's a bunch of approvals.
**Liudmila Molkova** 13:07 Oh, sorry, so… Hand. Still hand, sorry.
**Robert Pająk (Splunk Inc.)** 13:10 Okay, stay where it's okay.
**David Ashpole (Google LLC)** 13:13 Yeah, looks like it has 4 approvals, but always good to have a lot of approvals for removal PRs.
**David Ashpole (Google LLC)** 13:34 Sorry about that.
I think there was one more… One more item.
Someone asking for review on… proxy configuration options for the OTLP exporter.
**cleverchuk** 13:54 Yeah, that's me.
**David Ashpole (Google LLC)** 13:56 Is there anything you'd like to… to share about it, or…
**cleverchuk** 14:00 No, just soliciting reviews.
**David Ashpole (Google LLC)** 14:03 Okay.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 14:05 I would, I want to add something to this. So this is, I think this is a nice and simple proposal. It covers the… the Specification side of things, as well as declarative config, and so it seeks to standardize what I consider, based on, like, my anecdotal you know, observations about issues and conversation in OpenTelemetry Java to be a pretty common requirement, which is to route OTLP export through a proxy. And so, you know, you can do this programmatically in OpenTelemetry Java right now, and I imagine in other languages as well, but it would be very useful to be able to do this declaratively through, declarative config. So, if this is something you've seen, requested or has come up as a maintainer for your language SIG, please take a look at this. I think this is good for the ecosystem.
Thanks.
**David Ashpole (Google LLC)** 15:09 Very cool.
Alright, that was the last topic on the agenda for this year.
I think that's it, then. Thank you, everyone, for joining, and I'll see you next year.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 15:35 See ya, bye.
**Trask Stalnaker (Microsoft Corporation)** 15:36 Bye!
**David Ashpole (Google LLC)** 15:37 folks.
**Liudmila Molkova** 15:38 Happy New Year!
