SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-14
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Liudmila Molkova** 00:26 So they came for the throw on.
the solution.
Jesus hurt.
It will be super quick.
I feel like shit.
Sure, she told me super quick, just go.
I'm so sorry.
Hi, folks!
**Dylan Russell** 00:58 Boom.
**Liudmila Molkova** 01:06 Okay, I can share… Okay, so we have a little bit of agenda here.
Do you want to meet next week?
Earlier adoption for the year.
**Trask Stalnaker (Microsoft Corporation)** 01:28 Done.
**Liudmila Molkova** 01:30 Hmm.
**Trask Stalnaker (Microsoft Corporation)** 01:30 All of… all open telemetry meetings will be canceled.
**Liudmila Molkova** 01:34 Yay!
Time to work.
**Dylan Russell** 01:40 Shoot.
**Liudmila Molkova** 01:44 No, time to sleep. I… I'm… I'm waiting for it. I'm so tired of waking up early.
**Trask Stalnaker (Microsoft Corporation)** 01:52 Do you have any, meetings earlier than 8?
**Liudmila Molkova** 01:56 Yeah, quite a few.
**Trask Stalnaker (Microsoft Corporation)** 02:00 I'm sorry.
Yeah, that would be rough for me.
**Liudmila Molkova** 02:08 You have a few as well, at least you used to have.
**Trask Stalnaker (Microsoft Corporation)** 02:12 No, I don't.
**Liudmila Molkova** 02:13 Nice.
Nice.
**Trask Stalnaker (Microsoft Corporation)** 02:15 Yeah, we had the one… I don't… I don't go to the SumComp tooling SIG, Right. And, we don't have the… that GenAI meeting on Tuesday morning anymore.
**Liudmila Molkova** 02:31 Okay.
**Trask Stalnaker (Microsoft Corporation)** 02:34 or the RPC meeting, we were… we were meeting Yeah, I think it's 7.30 for that, also.
**Liudmila Molkova** 02:55 A lot of stabilization PRs… I'm just checking if I need to bring anything to the agenda that's, That's not there, so this one is good. We have this on the agenda… And we'll talk about this, probably… This one needs a quick review.
But we should talk about the cash thing.
We talked about this one, but it's a quick preview.
I think I should talk about main agent first, and return back to the roll-up.
**Trask Stalnaker (Microsoft Corporation)** 03:36 Yeah.
**Liudmila Molkova** 03:38 This one needs a second approver for you, Trask. I think tanked, but he… maybe he's on vacation.
This is… Let's see if anything changed here… And this, I have a PR that replaces.
That… So let's see… anything has changed… no, we're still waiting for Felix.
Yeah, I'll, I'll thank him.
Oh, I… So, this is Trivial… Trask, can you ping… Time kit.
**Trask Stalnaker (Microsoft Corporation)** 04:41 Yeah…
**Liudmila Molkova** 04:42 to stamp it.
Thanks.
Talk about this later, let's put it on the agenda.
Here… This is an easy one to review.
R… And this one is also a good one. So this is… turns out we allow additional properties everywhere, but on the block part, and it just adds the… the… I'm just… here.
Yeah, it allows additional properties on the blob part.
Okay, so… Whaaat?
C… So we are merged this one… This is the… dox refactoring.
We can… talk about this, but there is little to discuss, so maybe I'll just drop it here, and we'll see if we have time.
To get to it.
And… So I'd like to try to cover this three, if we can.
Okay, so… This is the continuation from what we started.
Lost time… And… Give me one sec… there should be… my AI bot forgot to update… put some important details. Let me see if I can… Worth it.
Okay.
So, it will update it… But anyway, so last time we talked about… having… Response… Status code… And… Okay, here, Era.
Status code and status reason.
And this is the… the… PR that does it.
So the status quoad is something that, raw, that you get from the provider, it's… Sorry, the status reason is something you get from the provider, like the raw finish reason, for example. There are, like, other sources, sometimes OpenAI reports.
error code, depending on the… if it… if there was an error. So there is, like, the mapping for each provider on how to set this one.
This is the normalized version.
And… Similarly to how we do, let's say, for HTCP status codes.
We, we document how to set and when to set error type.
So… This is the least of possible normalized status codes.
And… I… Included other?
So, it is… essentially what I want for instrumentations, don't… put attorneys in random.
But, for example, for real time, we would have, another value.
For this enum.
So, for some operations, we can expand it in semantic conventions.
Nothing breaks if somebody puts the whatever else, but I… I don't think they should. So, examples of things that would go to others, something like compaction.
Normally, providers don't report it, but Anthropic reports it as the finished reason.
And, like, there… it doesn't fit anywhere else. But, like, it fits into other, and it would still be available in the… in the status reason.
some decisions I made that are worth talking about So… The… there is a value limit reached.
So this is when, for the inference, it's when You either reach the max tokens limit, or you could reach the… Context window limit.
And it's the same… Code, but different reasons.
If we reuse the same status code for agents, this would also cover the number of iterations and things like this.
The other choice I made… is around Tuco.
So there is a to call, and there is a require section.
We talked last time that they are… Little bit, there is some intersection, and… I think it's useful in the long run to separate, like, the tool call, like, shell command or API call, MCP tool call, versus, like, requires approval, or requires human interaction.
So I think we would… How we can evolve this, enum is to add, like, requires approval, or requires input, so add more specific things.
Here.
Okay, so this is the story around status quo, and there are, like, interesting, tricky caveats on how to set them.
I prototyped it in actual Python Instrumentation repo.
And it found some interesting cases. I documented them for individual providers.
So it's actually quite useful to have let's see… Let's up an Entropic here.
Quite useful to have these refinements.
So there should be a table… Yeah.
Where, where?
So, this is an example of… What is treated as error?
There should also be a table.
Yeah.
So, Anthropic has, like, stopped prison.
And these two friends result in completed.
And this friend's result in limit, so post-turn is actually the rate-limiting thing.
**Trask Stalnaker (Microsoft Corporation)** 14:23 Is some reason, error or reason.
I mean, status reason?
In this PR?
**Liudmila Molkova** 14:35 Yeah, so this is the API.
And it maps exactly to the status reason, so whatever you see here is the status reason, and this is… How to map it to status code.
**Trask Stalnaker (Microsoft Corporation)** 14:54 And, this is… do other… Do other providers call it Stop Reason?
Or we're looking for something kind of more generic as a status.
inference.
We're kind of populating the enum for… status code… It's a very inference… Hmm… is it?
Okay, oh, nice table, yes, applicable for agent, yes. Okay, so it's not imprint-specific.
**Liudmila Molkova** 15:45 Yeah, also, like, this agent… client agents.
Right? It's, like, there is essentially the line between inference API and client Agent API is non-existent. It's the same API.
Pretty much.
**Trask Stalnaker (Microsoft Corporation)** 16:05 Can you say that again for me?
**Liudmila Molkova** 16:08 So, like, was… OpenAI assistants, which are deprecated, or Entropic Managed Agents, or Google Interactions API. The API between the Agent tossed it somewhere.
And the inference is blurry.
So, like, we can't… I… yeah, I was thinking, like, do we need, like, this attribute for agents, too?
And… we do for client agents, for sure.
But then, it kind of means that we probably want it on the… in process agents, but we'll see.
And other providers do call this completed thing very differently.
Those are variations of… Oh, they're cold.
**Dylan Russell** 17:29 So the reason for making it an enum is so it can go on, like, a metric?
**Liudmila Molkova** 17:36 They both go in a metric, so the reason is… that… Among everything providers, A return.
We… We don't have a clear guidance on, like, finish reasons. Do we normalize? Which values go there?
It's an array, currently.
And it actually doesn't need to be for modern APIs.
**Dylan Russell** 18:03 Hmm.
**Liudmila Molkova** 18:03 It's like there are a bunch of problems around the current Finnish reasons.
And the final problem that we will need to solve is, what do we record on agents?
Because currently, we record finished reasons for the last inference call.
But… like… it could be wrong. Maybe you didn't do any inference calls, maybe you called another agent, or there could be… well, it's not enough, and not specific.
**Dylan Russell** 18:41 So this new attribute is gonna be on agents and inference stuff?
**Liudmila Molkova** 18:47 We talked about this last time, and we… it seems we realized that it's too complicated a task to solve in one go.
So, I think what we are trying is to solve it for inference.
We're keeping agents in mind, but not, like, optimizing for them, and as a next step, we'll do agents. Maybe we will revisit something small as we do this.
**Dylan Russell** 19:12 Okay.
So, basically, just replace this finish reason.
reasons.
**Liudmila Molkova** 19:20 Yeah, with two attributes. One is, like, the… whatever the provider has returned, no normalization.
And then one dormbolized.
And you can, for example, see why, like, both are helpful, because all of these friends Or some formal refusal or content filter, and it's still useful to capture them.
Okay. Okay.
**Trask Stalnaker (Microsoft Corporation)** 19:54 Yeah, makes sense to me, the split makes sense to me only thoughts I have are naming But I'll think more about that and, comment on the PR.
**Liudmila Molkova** 20:10 Yeah, totally open to naming suggestions.
I also… I… I think the underscore here is just for the consistency with every other status quo that we have.
But, whatever, doesn't matter.
Okay, so then I presented the idea, the rest is the details, and there are a lot of them.
So if you want to dig into anything specific, I don't know, ping me, or let's talk on Wednesday.
**Trask Stalnaker (Microsoft Corporation)** 20:45 Sounds good.
**Liudmila Molkova** 20:47 Awesome.
Let's see, we don't have Max, so I don't think we have a discussion.
But he has a PR out, I gave it a review.
It looks good, there are some minor things, I… Asked for… I think there's one discussion, is… Whether in case of handoff.
Like, we don't have an outer encompassing agent.
Whether in case of handoff.
we want to try to pass context over from Agent 1 to Agent 2. Like, do they share the same main agent?
I don't think so, but the current language is that the Agent 1 becomes the main agent.
Which… Also makes sense.
**Trask Stalnaker (Microsoft Corporation)** 21:46 in handoff, if we… I thought the only reason we weren't nesting it was due to… Limitations… framework limitations… In some cases.
the reason I bring that… the reason I'm asking that is… The main agent, to me.
Feels very tied to context propagation.
Like, that's kind of the… like, logically, like, I feel like it should be tied to context propagation.
And… if handoff… I mean… It… If Agent 1 is doing the handoff to Agent 2, I mean, it… I feel like I'm either the child or the sibling is reasonable.
And I thought the sibling was just because of the way that some of the frameworks do loop… looping.
We don't.
Necessarily… we can't necessarily… propagate.
dot.
**Liudmila Molkova** 23:16 I think in this case… so, the litmus test for this pest control, and I think this is an enum for our transfer type, and this litmus test for it, whether Agent 1 Awaits Agent 2 to complete, and returns Who returns the output back to user?
So if it's Agent 1, then Agent 1 should be the main agent. If it's, like.
Even if it just proxies the Agent 2, responds back to user.
Usually in these cases, like, there is an outer… Thing in the framework.
That nests both, and that outer thing is the main agent.
but I'm thinking about just the pure handoff when there is no outer loop. I talk to my… Harness, and I tell it, oh, prepare a handoff.
I'm going to work on this.
In a different workspace, for example, or separately. And it gives me just the text handoff, the prompt, and I just go and post it to another agent. It can be automated, but then the second session will talk to me. I will not talk to the second session from my first session.
**Trask Stalnaker (Microsoft Corporation)** 24:45 Yeah, I mean, there's… But if it's… Autom… like, I think of, like, async work in general, like, I mean, just because you… dispatch something… Async, and don't listen for a response.
Doesn't generally mean we don't model that as a… We don't propagate context.
**Dylan Russell** 25:17 We're calling one of them, like, a main agent, right?
When it's kind of just, like, one agent's handing off to another.
**Trask Stalnaker (Microsoft Corporation)** 25:27 But you did start somewhere, like, I mean, in the whole… in the… trace here.
There was… An agent that started everything, and that drove that.
handoff, and started up Agent 2.
**Liudmila Molkova** 25:51 I see, so, like, essentially, this is nothing specific to the main agent.
Whenever we can, we should… Carry the context over between those two friends.
And… Maybe in case of pass-through, this Agent 2 should be linked to Agent 1, or maybe it should be Parented to… it's a separate question.
But, like, just the whole context, whatever we can.
**Trask Stalnaker (Microsoft Corporation)** 26:32 That's my thinking, at least from… a non- GenAI… world, like, async…
**Dylan Russell** 26:45 So is this just covering async? Are we covering, like, A-to-A calls?
As part of this.
**Liudmila Molkova** 26:55 That doesn't matter, so… however Agent 2 starts. If Agent 1 triggers Agent 2 in some way.
It should pass the context, right?
that I think this… this is what… You're saying, Trask.
**Trask Stalnaker (Microsoft Corporation)** 27:11 Yeah.
Because, I just think, like, why not pass the context, like, that there is… It seems like that can only be a good thing to pass the context.
**Dylan Russell** 27:28 It might be hard… might be harder in the A to A calls.
Because those are…
**Trask Stalnaker (Microsoft Corporation)** 27:33 I mean, if you can't pass the context, that's fine, and that's… that's what I thought these siblings were representing, and… And that's totally fine.
But if we… Can pass it.
than… I guess I would just limit that. My thought was we would just limit this sibling handoff to those cases where we can't pass the context for whatever reason.
**Liudmila Molkova** 28:08 How do we know they should be siblings, or they… the Agent 1 should be a parent of Agent 2?
Like, who decides?
this.
If I just passed the context.
Then, by default, unless we do something else, the agent one will become a parent.
And…
**Trask Stalnaker (Microsoft Corporation)** 28:33 Oh, and… sorry, I'm just trying to think in the… the GenAI world, this handoff.
Because the idea in a lot of these handoffs is Agent 1 returns back to its… parent, sort of, and says, now go hand off to Agent 2.
**Liudmila Molkova** 28:55 Yes. Stop.
**Trask Stalnaker (Microsoft Corporation)** 28:57 Which, that feels… I guess that's different.
than Agent 1 directly handing off to Agent 2.
In my mind, for some reason.
**Liudmila Molkova** 29:12 It is, because then the outer thing would have the context already.
And they would become… like, siblings, naturally.
**Trask Stalnaker (Microsoft Corporation)** 29:24 And pos… possibly linked… linked, if we wanted to.
**Liudmila Molkova** 29:29 Right.
**Trask Stalnaker (Microsoft Corporation)** 29:31 That's less important.
**Liudmila Molkova** 29:34 Yeah, so we can, I guess… this messaging, we kind of say.
Either is an option. Parenting, where… or linking.
And it means that probably down the line, we can consider options to link, if you know that They should be siblings.
Or they should not be cho- Like, parent and child.
Why would you care? Probably you wouldn't.
Okay.
**Trask Stalnaker (Microsoft Corporation)** 30:16 Yeah, and I think I was getting confused here with the, I was thinking handoff was Agent 1 handing off directly to Agent 2.
Versus… Agent 1 returning back to a harness.
And then saying, now go do Agent 2 next.
And the harness.
than calling Agent 2.
**Liudmila Molkova** 30:43 This is, like, the implementation detail, right? It's just a matter of time, and before somebody does it directly, in some ways, through a tool call, or in some other way.
**Trask Stalnaker (Microsoft Corporation)** 31:06 Yeah, I guess I'm probably too stuck in the… idea of, like, Context propagation and parenting.
Being modeled at the… programming, like, Level.
Versus… Semantically… If that makes sense.
**Liudmila Molkova** 31:35 So, like, the…
**Trask Stalnaker (Microsoft Corporation)** 31:36 thread propagation, you know, or collar. Even if you're doing direct context propagation, you're still… would… Agent 1 would return… would do its work, return back to its parent.
with a result that says, okay, next thing is to go and invoke agent 2, and that parent thing would then… pass its context, like, Agent 1 isn't passing back its context.
to the parent.
So there's kinda no… There's not even a real way to get that cycle down into Agent 2.
Without, you know, at least in the way that we normally do context propagation.
**Liudmila Molkova** 32:25 Yeah, so this… All of this option mean that Agent.
the APIs for the frameworks need to change.
And they… they actually support it, so, like, the handoff context is some bag of things, right? So… the agent… one tells, okay, this is the next steps, maybe in the form of a tool call, or just some text, or some structured output.
And then… this is… this handoff context is given over to Agent 2, so… I think the… the ADK folks would… be able to expand this back to a total context here and make Agent 1 return the context.
**Trask Stalnaker (Microsoft Corporation)** 33:22 In that case.
My thinking would be to… then it would be a link… it would be a link, as opposed to parent.
Only because… again, like, I'm thinking, like, in terms of the… all the context, propagation we do… think in OpenTelemetry.
is… like, function bait, like, we don't… get a con… we don't get a… we don't call something and be like, okay, now we get that back, and now we're gonna replace our current context with I don't know. It might be too… Dependent on implementation, though, which is also not great.
That's just kind of how my brain is, how I'm… Thinking of it.
**Liudmila Molkova** 34:20 It matches my understanding that if they are If Agent 1 does not depend on Agent 2 execution, it should be a link, rather than… Parent-child relationship.
**Trask Stalnaker (Microsoft Corporation)** 34:34 If it's not directly invoking.
**Liudmila Molkova** 34:38 Right, yes.
**Trask Stalnaker (Microsoft Corporation)** 34:39 Yeah. Yeah.
But I don't see the difference in not waiting for Agent 2 to complete.
That doesn't feel like… It matters to me.
At least.
It's more about if Agent 1 directly invokes Agent 2.
Or not.
**Liudmila Molkova** 35:26 Okay, it makes sense.
**Trask Stalnaker (Microsoft Corporation)** 35:55 Right, right.
**Liudmila Molkova** 36:08 Do we want… to block the SPR in this, because I think that where, Max is going is, this case, we do instrument outer loop.
We do not need Agent 1 to propagate context to Agent 2.
The main agent would be the… whatever outer loop thinks the main agent is.
**Trask Stalnaker (Microsoft Corporation)** 36:41 To me, as long as the… main agent… I mean, we're defining it in terms of context propagation, Okay, so main agent, the first… so what's our… our problematic cases still to where we don't have an outer…
**Liudmila Molkova** 37:03 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 37:04 harness… span.
**Liudmila Molkova** 37:06 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 37:07 And so… Worry is that they both end up as main agents, because they're both top-level context.
**Liudmila Molkova** 37:17 The worry is that… Oh, I see. So, here, I was thinking that… Should the Agent 1 be the main agent for Agent 2 call?
And what you're saying is that because Agent 1 triggers, Agent 2.
It should…
**Trask Stalnaker (Microsoft Corporation)** 37:44 directly… if it directly triggers Agent 2.
**Liudmila Molkova** 37:48 directly triggers Agent 2. If it does not directly trigger Agent 2, then it should not be a main agent.
**Trask Stalnaker (Microsoft Corporation)** 37:58 Then we're stuck, and we have two main agents, kind of, if we have no outer.
**Liudmila Molkova** 38:06 That makes sense, because if you…
**Trask Stalnaker (Microsoft Corporation)** 38:10 And I'm okay with that.
**Liudmila Molkova** 38:13 Okay.
**Trask Stalnaker (Microsoft Corporation)** 38:14 That's… if that's what you're… proposing.
**Liudmila Molkova** 38:18 I'm thinking, what do we want to implement in this PR? It's… it sounds like the… Context propagation for handoffs is… maybe bigger than what Max is trying to achieve here.
So, like, linking versus not linking, all those weird cases.
We can… Either ask him to clean it up and explain it here, or we can… try to limit this to the case that we have today. I don't think we have this case today. We have… Only in this case today. And also, today, we have no means to propagate this in generic world.
**Dylan Russell** 39:17 Yeah.
I feel like we should try to address that issue.
**Liudmila Molkova** 39:29 Of course, yeah.
just the question of this PR, or a separate PR.
**Dylan Russell** 39:35 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 39:40 My vote is for this PR to stay simple and just be pure context propagation-based. Just define it in terms of whatever context propagation is already in place.
**Liudmila Molkova** 39:58 Dude, what is this?
So, this can just be dropped, because… this edge case.
**Trask Stalnaker (Microsoft Corporation)** 40:16 Yeah.
You just check the context, and set the thing in the context, and… Everything else is just… Whatever happens with our existing context propagation.
Because it will be… I think it will be easier to talk about the special casing afterwards.
Separate.
Once we get, kind of, the main… the basic.
path in.
**Liudmila Molkova** 41:23 Sounds good.
**Trask Stalnaker (Microsoft Corporation)** 41:25 Yeah.
Yeah, and if we decide that, you know, like, with this linking case, if there's some special behavior we want from an agent when it is linked and not parented.
we could… I mean… We can certainly do that.
**Liudmila Molkova** 41:46 Yeah.
Okay, we are way over time. Do you folks have time to talk about caching?
**Trask Stalnaker (Microsoft Corporation)** 41:55 Yes.
**Liudmila Molkova** 41:56 Sure.
Okay, Dylan, do you want to talk through this?
**Dylan Russell** 42:08 Thr… So… Sort of like an edge case scenario, but there are, like… In Python, a few libraries which, like, cache the response completely.
There's Langchain, where it's sort of like a very niche… feature the user has to enable, like, not documented, really.
There's DSPY, where they use it. It's, like, on by default.
And… they… It's like… Their framework will, like, run the same… Like, they'll tweak their, like, their graph.
And, like, rerun the graph over and over against the same set of, like, model… responses.
So, caching is, like, some, like, inbuilt feature where… Like, it happens, like, all the time, basically.
And I think LightLLM also has, like, a caching feature you can enable.
**Trask Stalnaker (Microsoft Corporation)** 43:29 These are on inference spans, inference calls.
**Dylan Russell** 43:33 Yes, correct, yeah.
So the proposal is… you… Set a… an attribute, like, whatever, something something.cached, to true, on the span.
When the response is cached.
And you zero out… zero out the token metrics.
Or sorry, zero out the token attributes.
Don't write any metrics.
But you still omit the span with this… True value.
And you only set the attribute when… When it's true, not when it's false.
Like, we have a few like that, like the… invocation roots attribute in the… Like, is streaming attribute?
But this way, it's… you still see the span in the tree.
Yeah, I think it's kinda nice.
I think it's a bit better than just not writing it at all.
And, yeah, maybe there's, like, a more generic solution that we come to in, like, SemComf at some point for how to deal with, like, caching.
Like, in-memory caching.
But, yeah, that's… That's… yeah, that's sort of the proposal.
But yeah, it's kind of… kind of like an edge case. So, only those 3 libraries in Python, those are the only ones that I could find, and I think there's a few in JavaScript that… Prana have found, but I haven't looked into those.
**Liudmila Molkova** 45:46 Yeah, I'm thinking… So we need to emit something.
Because… We want to… record, like, for example, if content is enabled, mostly when content is enabled, right? We want to record the content that was returned, so evaluations and… Visualizations can see… That this… this was the… the response.
It… On one side, it makes sense for it to be a… pen, because… From the color perspective, you don't really… Even cure?
If it was cached or not.
When you're debugging the flow, for example.
And you, you, you wanna… you would benefit from it having the same shape as the normal cold, just some medication.
On the other side, it's not a span, because it doesn't have any duration.
**Dylan Russell** 46:56 Right.
**Liudmila Molkova** 46:58 I think the… In… in… in a different paradigm, like the… the trajectories, it doesn't matter, because… what they record is the content. It's like the content focused.
thing.
But in our case, We are more… Performance and duration oriented.
**Trask Stalnaker (Microsoft Corporation)** 47:30 much, kind of, the GenAI world, I feel, for us, even, is… is very blend… much of a blended version of that. I mean, we're doing a ton of things here that are… Outside of our normal… paradigm.
Specifically to support these… new use cases.
in the GenAI world.
And so… I mean, you sold me on your first sentence of that supporting evaluations you know… Like, that… Feels like such… and the trajectories and all of that, like, to support them… That feels like… a priority.
Over, maybe, like, purer modeling… perspective.
With those output messages, because of the importance of the output messages, and that they link to your next calls, and to… without that, you're… Yeah, and it doesn't seem worth making everybody's special case that.
For some other kind of, like, event type, or some other kind of spam type.
**Liudmila Molkova** 48:54 Yeah, like, the special case, and we could have solved it with an event, but that would mean that we are special casing.
Okay, so then let's… let's play it out. So we do… this pen.
It has an attribute that is, like, zero-ish duration. We don't report the usage.
attributes, we do not report metrics, right?
But we report the… wait.
**Trask Stalnaker (Microsoft Corporation)** 49:28 I… I mean, we still potentially record it as a… an operation.
**Liudmila Molkova** 49:34 Right.
**Trask Stalnaker (Microsoft Corporation)** 49:35 Just, it has zero… it consumed zero tokens.
**Liudmila Molkova** 49:42 Okay, so duration, definitely.
But it should include this attribute, so that you can… filter out all the cached, because they do not meaningfully… well, you should be able to filter out cached responses.
**Trask Stalnaker (Microsoft Corporation)** 49:59 Yeah.
**Liudmila Molkova** 50:01 And… the duration. And we do not report the… None of the talking metrics, or do we?
**Trask Stalnaker (Microsoft Corporation)** 50:19 I forgot what our rules are for recording zero or not.
But if we're recording zeros… then I would say.
I would say just follow the normal… guidance.
That's already there.
**Dylan Russell** 50:39 Should be about…
**Trask Stalnaker (Microsoft Corporation)** 50:51 I don't remember where we ended up leaving off with, Whether we care… wanted the histogram count.
to match the… Operation account.
**Liudmila Molkova** 51:12 So we record for failed, so we should record for… 0… 2…
**Trask Stalnaker (Microsoft Corporation)** 51:20 Yeah.
**Dylan Russell** 51:20 It also says, each measurement must be a known, strictly positive modality contribution.
Does that mean that?
**Liudmila Molkova** 51:28 Depositis directly.
Oh, this is for output.
Oh, because input tokens are probably never zero.
And your response at all?
Yeah.
Okay, so…
**Trask Stalnaker (Microsoft Corporation)** 51:46 Because we're saying don't… this one is split by modality.
And so you don't set it, yeah, if it's zero.
**Liudmila Molkova** 51:57 Oh, okay, so this is the counter, okay.
And we only have the strictly positive encounters.
But for the histogram… There's the histogram… Operation.
Don't get shit.
**Trask Stalnaker (Microsoft Corporation)** 52:25 Or zero. Last sentence.
**Liudmila Molkova** 52:30 Yeah.
**Dylan Russell** 52:31 Oh, okay.
So, it should maybe stay on that.
**Liudmila Molkova** 52:41 And it seems it's… it's not even necessary to change anything here, except adding the… The attribute to this metric.
**Dylan Russell** 52:55 Do we explicitly say what attributes go on?
a metric…
**Liudmila Molkova** 53:00 Yeah.
You just referenced it.
**Dylan Russell** 53:04 Okay.
Alright.
Yeah, I'll probably have to update the PR.
**Liudmila Molkova** 53:17 Yeah.
Thank you.
Cool, so we'll keep meeting on Wednesday and Friday?
And… We will skip after, I don't think we will reach RCE this year.
But we are… getting reasonably close, I feel.
**Dylan Russell** 53:42 Yeah.
**Liudmila Molkova** 53:42 Quote.
And if you have a moment, there are a couple of PRs that… I approved…
**Trask Stalnaker (Microsoft Corporation)** 53:50 a blob.
Or no, one of those.
Okay. Has now enough approvals to… Oh, also, I'm gonna send an approval. Ankit is, I pinged him last week on this same PR. I pinged him again. He said he will try to look at it tonight. Things are a little crazy in his world.
I'm going to send a PR, though, what we had discussed about… The… PR author account, accounting for the company, two-company requirement.
**Liudmila Molkova** 54:28 So, like, between the order and reviewers, there should be at least two companies, but it doesn't mean that only reviewers should be from different companies.
**Trask Stalnaker (Microsoft Corporation)** 54:37 Yeah.
**Liudmila Molkova** 54:38 Yeah, awesome.
Thank you.
Okay. See you around.
**Trask Stalnaker (Microsoft Corporation)** 54:45 Yeah.
**Dylan Russell** 54:45 Yeah.
