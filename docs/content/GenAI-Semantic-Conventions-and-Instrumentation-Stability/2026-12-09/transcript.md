SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-09
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Max Ind (Google LLC)** 00:29 Hello. Hello. That way you can be only some…
**Mikolaj Knap (Google LLC)** 00:33 I hope not, but I guess we'll see.
Yes.
**Max Ind (Google LLC)** 00:40 Hey, Dylan.
**Mikolaj Knap (Google LLC)** 00:42 Probably.
**Trask Stalnaker (Microsoft Corporation)** 01:09 Hey, everyone.
**Dylan Russell** 01:11 Hello.
**Mikolaj Knap (Google LLC)** 01:12 Nope.
**Trask Stalnaker (Microsoft Corporation)** 01:26 Alright, Ludmila is traveling.
Tuesday… Wednesday, and… Yes.
Alright, yeah, let's get into it, Max.
**Max Ind (Google LLC)** 02:09 Okay, before we get into it, me and Mika had a question about the targeted stability date.
I think we, like, stocked from this… these notes that you're targeting March.
Now, for the initial.
**Trask Stalnaker (Microsoft Corporation)** 02:26 Yes. Could, GA to be stable, for KubeCon, EU, which is mid-March.
**Max Ind (Google LLC)** 02:38 Okay.
Hmm.
Yeah, because previous stability date was, KubeConf, which was the… this,
**Trask Stalnaker (Microsoft Corporation)** 02:51 North America.
**Max Ind (Google LLC)** 02:52 Yeah, not October, but, like, the month.
**Trask Stalnaker (Microsoft Corporation)** 02:55 November.
**Max Ind (Google LLC)** 02:56 Yeah, November was… was the, was the target date. What… what led to the, to the date slipping? By… or is it more, more, more just, like, you, you wanna… Target stability with the, like, big event.
**Trask Stalnaker (Microsoft Corporation)** 03:17 We generally… we very much, are conference-driven development. Traditionally… OpenTelemetry has traditionally set our deadlines for KubeCon, one of the two KubeCons. It definitely doesn't have to be that.
I think we just… when we were, Lynil and I were talking at this last KubeCon.
And… It felt like we had a… A good bit to do still to… get the RC out.
like, To finish all the work, and then we still need some time for that to, like.
Traditionally, we've done at least a month between RC and stable.
So, I think we were… we were hoping earlier to RC by end of the year, but, I don't know, there's still a good number of PRs and issues with this stabilization wave, And it doesn't mean all of them are… have to be done, but we have to at least evaluate them and decide if they're in scope.
They kind of match. I've been labeling them just… Kind of broadly, whether they… Are in the scope That… We defined here… Not… we're not considering any of these things in scope.
**Max Ind (Google LLC)** 05:09 And, just, one last question. There's, the scope is… At least the scope is locked, so there's, like, what are the risks that, like, at the… stabilization will move from March, later? Like, what… What are the… are there, like, any worries that… It may be pushed even further back.
**Trask Stalnaker (Microsoft Corporation)** 05:42 I mean, I want to say no, but, like, it's, We're not, we're not renowned for hitting our dates.
in OpenTelemetry.
That said, like, we've had kind of mixed success, With the Semantic Conventions stabilizations, some have gone, like, They've always taken longer, but,
**Max Ind (Google LLC)** 06:18 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 06:20 I feel good about it.
**Max Ind (Google LLC)** 06:21 Okay, good.
**Trask Stalnaker (Microsoft Corporation)** 06:22 I feel like… and I feel like we're making some… we're making good progress, and when you look over these, it… none of them feel… Well, there's a couple.
But… It feels like it's kind of… mellowing down.
**Max Ind (Google LLC)** 06:41 Okay, I, I thought of one…
**Trask Stalnaker (Microsoft Corporation)** 06:44 I can't make any prom… I can't make any promise.
**Max Ind (Google LLC)** 06:46 hit.
**Trask Stalnaker (Microsoft Corporation)** 06:46 That's all.
**Max Ind (Google LLC)** 06:48 No worries. I've had, like, one more question, because, like, you plan to have the first release.
Like, first tagged the… Release of GenAI Semconfeeder stabilization wave, right?
**Trask Stalnaker (Microsoft Corporation)** 07:06 We did make, 0.1.
**Max Ind (Google LLC)** 07:10 Oh.
Whoa.
**Trask Stalnaker (Microsoft Corporation)** 07:12 Yeah.
**Max Ind (Google LLC)** 07:13 I missed that. Nice.
Yeah. That's really nice. Now we have, like, a… more than just, like, a commission. Yeah, yeah, to reference. Yeah, that's… that's… okay, that's… that's huge. That's… that's gonna be right.
**Trask Stalnaker (Microsoft Corporation)** 07:26 Yeah, this was kind of around the time. We had been trying to hold off to have the RC be the first release out of this, but this was around the time we realized that the RC might not be by the end of the year.
**Max Ind (Google LLC)** 07:41 Okay, that's great news, yeah, awesome, thanks.
Okay, that's… that's it for… on this topic from me, yeah.
Get the… we could… gets to the… to the meat and potatoes, if… if no one has… Cool. Yeah, yeah.
So yeah, so on main agent name, I opened a draft PR, And there are a couple of implications, but none of them are, like, too… too… big? Like, first of all, the… after the 571, the… main agent in ADK doesn't have a name, so we would need to give it a name, but that's… That's not an issue, it seems.
Second, it seems like if we added the main agent name, we wouldn't need the… the root attribute on metrics anymore, because you could… Very easily just know which one is the root or, like, main invocation by just, By just checking which, which one is the… where the names match? Like, where the main agent and the agent name?
Our…
**Trask Stalnaker (Microsoft Corporation)** 09:05 Yeah… We kind of… brought that up. We kind of discussed that a bit during the root discussion.
I think at that time, though, I think Lin Emil and I sort of had this vision, so… but… Let's do this first in the.
**Max Ind (Google LLC)** 09:28 Yeah, yeah.
**Trask Stalnaker (Microsoft Corporation)** 09:29 And then come… We can have that discussion, because maybe it's still… maybe there's use cases or not. It wasn't super clear from the earlier discussion we had to me.
**Max Ind (Google LLC)** 09:41 Okay, okay, okay. And the last…
**Trask Stalnaker (Microsoft Corporation)** 09:43 I totally agree that there's… there's a lot of over… there's a lot of overlap there.
**Max Ind (Google LLC)** 09:48 Yeah, and last topic is, I was wondering if I, oh yeah, Aaron,
**Aaron Abbott (Google LLC)** 09:57 Yeah, sorry, I might be slightly out of the loop on the PR you mentioned, but what do you mean that ADK doesn't have a name?
**Max Ind (Google LLC)** 10:06 Yeah, so after 571, where, like, the PR, where we kind of decided that everything is an agent, like, workflows are agents, and framework entry points are agents, right now, ADK, ADK… Runner is… Emmits and invoke agent internal span.
And this invoke agent internal span… would mean that the runner is the main agent in ADK, and we… and the runner doesn't have a name in ADK, but we can… we could remedy this… remedy this by… Just giving it a name, that's, like… A template string of, like.
Agent name, which is, like, invoke underneath, and then… Suffix this with, like, underscore runner, and that would… You know, it would not be the most beautiful solution, but it would, it would work here.
**Aaron Abbott (Google LLC)** 11:07 I see. But the… the main, like, the entity agent name is… is a resource attribute, right?
**Max Ind (Google LLC)** 11:14 That's, true, and that's, I think we… and the last, like, Friday meeting, I think we, like, discussed that this… Like, I would, Like, right now, the entity and the attributes… Would be inconsistent if we go with this one.
But… like, my impression from… I… sorry if I'm mischaracterizing it, the impression, but my impression was, like, I shouldn't worry about this. I, like, Trask you would… you would be able to better represent this, this,
**Trask Stalnaker (Microsoft Corporation)** 11:57 Yeah.
So, it's something to worry about, I mean, but not, like, it's something to discuss, but we wanted to get this proposal up.
Which, Aaron, this is adding it as a span and metric attribute, not only an entity attribute.
**Aaron Abbott (Google LLC)** 12:19 Okay.
**Trask Stalnaker (Microsoft Corporation)** 12:19 so that… It broadens it, right, to not only hosted agents.
**Aaron Abbott (Google LLC)** 12:29 Is this kind of like a stopgap until the entity's support is in, like, basically all the SDKs?
**Trask Stalnaker (Microsoft Corporation)** 12:40 I don't know how it's still… How does it… entities support, like, multi-tenant is, like, because you can have… this is gonna be the root, like, say, you know, a LinkedIn or, you know, any other, Harness is gonna be the top Agent there.
**Aaron Abbott (Google LLC)** 13:11 do you mean… so, sorry, like, the… My understanding was Java has the support for setting the entity.
outside of the resource, like, kind of closer to the data model, I think there's, like, an OTEP for it.
We don't support it in Python, but I thought the idea was generally that, like.
you could set it… I think it's, like, 4 entities, or with entities, or something like that, and you get a, like, bound meter, you get bound, tracer that has that extra… those extra entity attributes set, and… When you do that, it would… it would be in the resource attributes, but it would be multi-tenant. It's not… it's not scoped to, like, the root SDK resource, right?
**Trask Stalnaker (Microsoft Corporation)** 13:54 I see.
Even then, it doesn't solve the problem, and I'm not sure, I'll have to look at what, is available there.
Even then, it doesn't solve the problem that Max was trying to solve, which is to stamp that onto the inference calls underneath it.
**Aaron Abbott (Google LLC)** 14:22 It would… it would though, right? Because it would be in the… the entity… Like, you'd get… An inference call with the resource attributes and the entity Describing which resource attributes are part of the entity, and it would be specific to that inference call, or, like, everything that's using the scope to that entity.
**Trask Stalnaker (Microsoft Corporation)** 14:46 So, in your inference instrumentation.
We would still propagate it from the agent down to the inference call, and then the inference call would make a call, like, with entity…
**Aaron Abbott (Google LLC)** 15:03 Yeah, like, I think… I think the instrumentation is not really possible today. I hear you on that, but that was kind of my… conception of the, like, the data model or, like, the end state for entities. It was, like, it would support… I think the OTEP was even called, like, multi-tenancy Or something like that, right? Let me… I can dig it up, I don't… I don't wanna, distract in this call too much. Let me dig it up and…
**Trask Stalnaker (Microsoft Corporation)** 15:29 No, no, I mean… Yeah, yeah, that would be great, and even if we don't get to it in the call, if you could post on the PR, Sort of what… yeah.
An alternative option using entities.
could be.
Okay. Yeah.
**Aaron Abbott (Google LLC)** 15:49 I…
**Trask Stalnaker (Microsoft Corporation)** 15:50 None of the… none of the entity stuff is clear to me.
Sometime.
doesn't… I'm treating it as it basically doesn't exist in my mind, other than the static, entity, the SDK static in, construction.
Since we haven't defined any of those outside of that yet.
**Aaron Abbott (Google LLC)** 16:16 Okay, yeah, I hear you. Maybe I have enough context to try to take a stab at it. I'll… Let me look now, and I'll either bring it up again, I'll raise my hand again, or I'll post on this PR.
**Trask Stalnaker (Microsoft Corporation)** 16:27 Cool. Thanks.
**Max Ind (Google LLC)** 16:32 Yeah, and the last point is… also, I'm, like, not aware of what entities are, so this OTEP will be very useful for me as well.
And the last question is, like.
what do we see? Because last time I brought up this, like, roll-up metrics and the… Kind of the agent lineage.
And I was curious, like, what do we see as the benefit of the main agent approach over this, This alternative, which is the… Which is the lineage.
**Trask Stalnaker (Microsoft Corporation)** 17:10 Yeah, so the lineage… Seems, feels more complex from the OpenTelemetry data model perspective.
Because… You were passing down, because it's an array, we don't do great with array attributes, or backends don't do great with array attributes.
**Max Ind (Google LLC)** 17:34 Oh, yeah, yeah, it's not an array attribute. The array is just a certain context, right?
**Trask Stalnaker (Microsoft Corporation)** 17:40 Yeah, but because of that, you have to flatten that out.
And so you end up with now… this one metric, whose aggregations… right, we have some language in, the specification that Aggregations over a metric should be meaningful.
And once you have overlaps, Among the time series, the durations now… The aggregation is not meaningful.
Or it has some… Kind of nonsense meaning.
So, that's… I would say the main reason, bless the… And then the other is just that We've heard a lot this… Request for the main agent being stamped on everything?
This local root main agent.
But we haven't heard… Much, this is the first time we've heard, the ask for requests for the full lineage of any of those intermediary agents.
And so, it feels more conservative, I think, to us to just… and simple to stamp the main agent.
if that gets, you know, and from the discussion on Friday, it sounded like with the understanding that this is not the… Traceroute, but the local Process root that is the main agent, which gets stamped.
That possibly that would… Address enough of, sort of, your use case to be useful.
**Max Ind (Google LLC)** 19:44 Yeah, yeah, definitely, yeah, yeah. That all makes sense, yeah. I was most worried with the main agent that, like, eventually, if it were to be cross-processed, then you would need to… pick between the, you know, you… you would either need to do the cross-process, stamping, or the process local stamping. And, so, like, the graduation stories wouldn't be clear, but if it stays… bound to… like, only be in process, then… then I don't see any issues, yeah.
**Trask Stalnaker (Microsoft Corporation)** 20:21 Yeah, I mean, we've already got that main agent term and the entity side as it's essentially that local route anyways. It's not a main agent across the distributed trace.
I don't know what we would name that, I mean, certainly, like, it's in our mind… it's in people's mind to potentially Have an opt-in to be able to propagate stuff over baggage, and be able to stamp you know, the super main agent, all the way down, for example. I don't know what we would call that, or, like, if we would prefer then to have… we would… Prefer to name the main… main agent something else.
So that we.
**Max Ind (Google LLC)** 21:08 You could…
**Trask Stalnaker (Microsoft Corporation)** 21:08 Reserve that for the super main agent.
**Max Ind (Google LLC)** 21:13 Okay, that sounds good. Okay, I'm… I'm on board with the… with the main agent. Okay, thanks.
**Aaron Abbott (Google LLC)** 21:22 Cool. I added a couple links to the doc, but I can follow up in the PR. It's a… This is the OTEP, and then… yeah.
So, I think Java has implemented this, it's, like, in the incubating, I assume.
But you'll see that there's this bound… the concept that you can bind a provider to a given entity, Within the same… SDK? Yeah.
**Trask Stalnaker (Microsoft Corporation)** 21:51 Is this… so, is this at the SDK, or at the API?
**Aaron Abbott (Google LLC)** 21:58 Good question.
You've got shit.
**Trask Stalnaker (Microsoft Corporation)** 22:02 zoo.
at the SDK, if it's at the SDK level, that doesn't help us.
**Aaron Abbott (Google LLC)** 22:08 Yeah, so if you scroll all the way to the bottom, there's a Future Possibilities section, and I think this is the… the thing that doesn't… Exist in any implementation a little bit lower.
So the idea would be to set The current entity in the context.
**Trask Stalnaker (Microsoft Corporation)** 22:27 Yes. Yes. This is exactly what we want.
**Aaron Abbott (Google LLC)** 22:32 Yeah.
So, I guess the ball is in somebody's court to, to work on this, but I definitely see the need. So, yeah, I think… I think we should do what we have now in these PRs, like, it makes sense. I think we're basically doing the same thing, just kind of manually, and We'll.
**Trask Stalnaker (Microsoft Corporation)** 22:49 Yeah.
**Aaron Abbott (Google LLC)** 22:50 one for… yep.
**Trask Stalnaker (Microsoft Corporation)** 22:52 Yeah, we're even not… Kind of not holding out for context attributes, context scoped attributes,
**Aaron Abbott (Google LLC)** 23:00 Exactly, yeah.
**Trask Stalnaker (Microsoft Corporation)** 23:01 for… couple… two reasons. One, in a couple places, it's… we're not quite sure it's a fit, but the other is just the… yeah, the timeline.
**Aaron Abbott (Google LLC)** 23:13 Gotcha.
Okay, yeah, I think I'll maybe just drop this as context on the PRs, but yeah, I agree, this would be nice in the long run. We'll maybe come back to it later, when somebody can drive this.
**Trask Stalnaker (Microsoft Corporation)** 23:34 Cool, Dylan…
**Dylan Russell** 23:37 Yeah.
Yeah, so I've been working on improving, like, the completion hook.
And I wanted to go… come back to this.
Idea that we offload pieces, like… Some of the parts to the completion hook.
I think the best way to do that is… To put an underscore ref equivalent.
Inside the part.
in… This matches, like, exactly what we do with, like, attributes.
**Trask Stalnaker (Microsoft Corporation)** 24:24 And that's a PR that we haven't merged yet, right? The underscore ref…
**Dylan Russell** 24:30 I… This guy.
That's different, that is… This is adding a validation that… Any unbounded size attribute.
Should have a underscore ref equivalent.
**Trask Stalnaker (Microsoft Corporation)** 24:49 Oh, okay, that's just via Regal policy, but already we do have these underscore ref attributes.
**Dylan Russell** 24:55 Yeah. Yeah.
**Trask Stalnaker (Microsoft Corporation)** 24:57 And are those, are those… Attributes, or those, Inside of the…
**Dylan Russell** 25:06 They…
**Trask Stalnaker (Microsoft Corporation)** 25:07 any values.
**Dylan Russell** 25:09 Right, they are themselves top-level attributes.
And it has the exact same name as the attribute, but with the underscore ref.
And…
**Trask Stalnaker (Microsoft Corporation)** 25:21 Cool, and so this… your proposal here is just to do the same thing within a complex attribute.
**Dylan Russell** 25:30 Yes, yeah, within…
**Trask Stalnaker (Microsoft Corporation)** 25:33 Or within the part. Within the parts.
**Dylan Russell** 25:36 Yeah, within the part types, which I think only show up in, like, input and output messages.
**Aaron Abbott (Google LLC)** 25:45 So, Dylan, one… I think it's kind of probably explained here, but one question is, why not use the URI part that already exists?
**Dylan Russell** 25:53 Yeah, so the URI parts… That breaks down… when… like… Say, for, like, the tool call request part?
That part has, like, an ID field and, like, a bunch of other fields that have no equivalent in the URI part.
And you really only want to offload, like, the arguments field.
Inside, because that's the only thing that can be big inside the tool call request.
If you were to… Yeah, does that make sense?
**Aaron Abbott (Google LLC)** 26:34 Yeah, yeah, it makes sense, I wonder if we should replace So I think some of the, like, confusion of it comes from the URI part is actually something that exists in most of the inference APIs.
So, like, for example, I think… OpenAI, like, most of them, Anthropic, they have a files API where you can do, kind of, an out-of-band upload, and then reference that part, like, actually in the data plane when you call the inference APIs.
**Dylan Russell** 27:04 Right.
**Aaron Abbott (Google LLC)** 27:05 And then, so the thing we've been suggesting is to just overload that for the… With the telemetry as well, but… Yeah, I see what you're saying, it doesn't work for some of these other ones.
**Dylan Russell** 27:17 Yeah.
And I think it's also, like, a little bit confusing, because you'd be like.
Like, it was a text part.
And you've replaced it with a URI part, but that's not, like, what the model saw. The model got a text part.
So, it's like…
**Aaron Abbott (Google LLC)** 27:33 Yeah.
I think, in some cases, you can upload a text and reference a text.
with the URI part with some of the models too, though, right?
**Dylan Russell** 27:44 Right.
But in that case, you're just sending a URI part to the model, right?
**Aaron Abbott (Google LLC)** 27:51 Yeah, exactly, exactly.
**Dylan Russell** 27:53 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 27:54 Is the difference still in the, like, knowing whether… It… the URI was… Sent by the model, part of the original input-output versus something that we hooked it away.
Right. Does that matter?
**Dylan Russell** 28:15 like, the telemetry, I think, should accurately reflect Like, the real, like, request and response.
And so, if… we shouldn't, like, replace a text part with a URI part.
We should keep it as a text part.
And… Yeah, put the reference to the… So, like, wherever we uploaded it, like, inside that text part.
Meetings.
**Trask Stalnaker (Microsoft Corporation)** 28:45 Makes sense… to me.
In my… Basic understanding of the parts so far. My slowly growing understanding of parts.
That's teach me.
**Aaron Abbott (Google LLC)** 29:01 Think… one, one kind of pattern that might be lost here a little bit is the mime type.
I mean, it's kind of captured by the part, so obviously text part is going to be a text document.
I guess… You would assume, like, arguments would be, like.
a JSON document, yeah, you have serials that you need to call them on the far right.
That's something we have in the URI part. I don't know, do you have any thoughts on that?
**Dylan Russell** 29:40 I think that… like… I think we always serialize it as either text or JSON.
And… You're saying, like, the structure of what… The thing is that we're uploading, like… Is that… Can that be, like, represented somewhere, or…
**Aaron Abbott (Google LLC)** 30:13 Yeah, potentially.
I think… I'll take a look at this one, this is pretty interesting, but I think just for context, one of the reasons we just did the rough thing at the top-level attribute was to avoid all these problems and just, like, upload the whole… the whole thing.
Awesome.
**Dylan Russell** 30:31 So I guess… Right, but… Yeah. Yeah.
I think the problem with that is we lose, like… if you do it at the part level, you get a lot of deduplication.
**Aaron Abbott (Google LLC)** 30:42 Yeah, I got you.
**Dylan Russell** 30:44 Yeah.
**Aaron Abbott (Google LLC)** 30:49 Yeah, I would love to chat more about this, like, do you.
**Trask Stalnaker (Microsoft Corporation)** 30:51 Oh, because you have to… Sorry, just to jump on that clip, just to understand that.
You're getting the duplication because you're, you're, like, hashing the content or storing that, I mean.
**Dylan Russell** 31:06 Yes.
**Trask Stalnaker (Microsoft Corporation)** 31:06 Whatever you're storing it, I have a little local cache. Okay, yes.
**Dylan Russell** 31:10 Yeah, we hashed the contents and put that in the file name.
And also put it, like, locally in, like, a cache, and then you can check if the file already exists, or if it's in the cache, or… Yeah.
**Trask Stalnaker (Microsoft Corporation)** 31:23 Fancy, fancy.
**Dylan Russell** 31:25 Yeah.
**Aaron Abbott (Google LLC)** 31:27 Yeah.
I was gonna… Can't remember what I was gonna add.
Oh, I was gonna ask, do you feel like this should be in scope for stabilization, or something we could tackle, Like, in the regular call.
**Dylan Russell** 31:50 Nope.
Well, I think we can tackle it in the regular call, and yeah, it doesn't need to be part of stabilization.
So… Seems like the hook in general is, like, very vague, like… In the spec, like, the language for, like, what it is, so… Yeah.
**Trask Stalnaker (Microsoft Corporation)** 32:12 Yeah, I don't think we've considered any of the hook stuff.
At least at the Semantic Convention side, I'm not sure on the… the Python side.
**Dylan Russell** 32:28 Alright, I'll bring it up.
Yeah, I'll bring it up in the Wednesday meeting.
**Trask Stalnaker (Microsoft Corporation)** 32:36 Alright.
Well, thank y'all.
**Aaron Abbott (Google LLC)** 32:40 Thank you, everyone.
**Trask Stalnaker (Microsoft Corporation)** 32:42 See you Friday.
**Mikolaj Knap (Google LLC)** 32:43 Thank you. Bye.
**Max Ind (Google LLC)** 32:44 Later. Thank you.
