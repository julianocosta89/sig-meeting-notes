SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-04
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

Liudmila Molkova 00:01:04 Hi, folks!
Mikolaj Knap (Google LLC) 00:01:06 Blue.
Max Ind (Google LLC) 00:01:08 Hello!
Liudmila Molkova 00:01:11 How are you?
Max Ind (Google LLC) 00:01:14 Doing fine, doing fine. How are you?
Liudmila Molkova 00:01:19 Ain't good.
Doing my office duty.
Max Ind (Google LLC) 00:01:28 Is there a lot of people in the office today?
N… Seattle? No.
Liudmila Molkova 00:01:36 Not really, so, Friday is a good day.
To come to the office.
Max Ind (Google LLC) 00:01:44 Yes.
Liudmila Molkova 00:01:48 Do you have a problem with the rooms? To find a room for a meeting?
Max Ind (Google LLC) 00:01:54 Oh, no, it's, I hope there never comes a day where I join this meeting from… from the office, because it's at 9pm.
Liudmila Molkova 00:02:08 Right, yes. Not for this, but in general.
Trask Stalnaker (Microsoft Corporation) 00:02:14 Hey, folks. Sorry I'm late.
Liudmila Molkova 00:02:20 Okay.
Trask would you mind to present?
Trask Stalnaker (Microsoft Corporation) 00:02:26 Yeah.
Let's… Start… with PRs… I think there were… I just wanted to make… double check with Ludmila on, Max, your… PR… let's see… So, I was… I kind of went back and forth on whether to… Document? Like, should we be documenting what the propagation mechanism is?
In Semantic Conventions, or should we only Describe the semantics, And there was actually another PR… And… I linked to this, but of course GitHub now Like, it's not showing… The history of the Ling.
There's gotta be a way to see this now.
Mikolaj Knap (Google LLC) 00:04:07 Is it the agent.name adding to inference?
Trask Stalnaker (Microsoft Corporation) 00:04:11 Yeah…
Mikolaj Knap (Google LLC) 00:04:11 Okay, yeah, then, yeah, yeah.
Max Ind (Google LLC) 00:04:14 That's 764, I think.
Mikolaj Knap (Google LLC) 00:04:17 Yeah.
I think just before this meeting, I basically took the same suggestion you had in 689 and applied.
Trask Stalnaker (Microsoft Corporation) 00:04:41 So, yeah, so Lilmila, kinda… at first, I was thinking against describing, like, not describing the provocation masculinism.
But it does seem very useful, like, we kind of need to just, I guess, without describing it, then people are just like, what to do?
I mean, we could say it's just language guidance, but, I thought something like this could… Could be good.
Just saying that, you know, the language ecosystems should provide an API, So, there's the… I was remembering when I, with the context key, there's some guidance in the spec about not exposing context key, even though context key is opaque, not actually exposing the context key itself.
And wrapping it behind methods.
So that's kind of what I… Proposed here.
But yeah, we would say that the language ecosystem should provide this shared API.
Liudmila Molkova 00:05:54 I don't mind at all, I'm just thinking… the GenAI repo is the place where we experiment with things, and… It… Seems… I'm… I'm happy to start doing it here.
But eventually, I'm trying to find how to move it up.
stream.
To either Semantic Conventions, or even better, to this pack.
And… I think you made a good… Proposal… In the past… To have a method, like, in the spec.
Get spanned by type or something from the current context.
But this is different.
So, like, there… there is no pass… For this map, it's to land in the spec, because they are very domain-specific, it's not up on telemetry API.
So it's like Instrumentation API.
Trask Stalnaker (Microsoft Corporation) 00:07:15 Yeah, and when it comes to propagating things, Oh, I see. For… maybe for invocation route, that would work. Just the presence of it is kind of what you were thinking.
Liudmila Molkova 00:07:32 Yeah.
Trask Stalnaker (Microsoft Corporation) 00:07:33 Because you can't read from a span.
in the API, so that wouldn't help us with propagating Down, like, agent name.
Liudmila Molkova 00:07:47 Yeah.
It's like, let's say we put it here.
No concerns from Python's side to make this API into GenAI.
In JavaScript, oh, they also have OTO, and then it won't be concerning. In Java, like, there is no single artifact. You would expose the public API like this, would you?
Trask Stalnaker (Microsoft Corporation) 00:08:20 No, but I mean, I feel like this would tell us that we should.
Liudmila Molkova 00:08:26 Hmm.
Trask Stalnaker (Microsoft Corporation) 00:08:27 Even if it's a small… something, like, it doesn't necessarily… I guess… I mean, what else can we do, though, to support, like, if… For us to support Instrumentation's doing this.
across native…
Liudmila Molkova 00:08:54 Context-coped attributes would work for agent name, with the caveat that, first, you… It would be stamped everywhere, but then instrumentations that are aware of agent name.
They would get this from the… context sculpt attributes, but they don't necessarily apply it, because they might have their own.
Trask Stalnaker (Microsoft Corporation) 00:09:27 Which could work, because the… I mean, they would… Override the… like, they would, at that point, they would override it with their own agent name.
Or… Null it out.
Liudmila Molkova 00:09:41 Right.
Trask Stalnaker (Microsoft Corporation) 00:09:42 They don't have an agent name.
Liudmila Molkova 00:09:44 Yeah, but then context scoped attributes, I think in the article, at least.
They are for applications, and not for instrumentations, and then… but we need instrumentations to set them.
And then also, they need an explicit user… Optin for metrics, to be stamped on metrics, and as the… Essentially, it means nobody would have it on.
Okay, so we need a separate API, yeah.
Trask Stalnaker (Microsoft Corporation) 00:10:16 Yeah, I was thinking about the context scope. Originally, I was thinking context scoped attributes for this, but I got nervous because of… yeah, there's kind of a lot of… conflicting… purposes for that. Plus, we want something… if we want it to be stable.
And I have a lot of… Confidence that we've really worked out context scoped attributes.
Liudmila Molkova 00:10:43 Yeah, so it's probably a good feedback to the context sculpt attributes that they don't serve us for the instrumentation purposes.
Really?
Okay, so then we put it in the… in here. In Java, you figure out that you have a separate artifact, or you have some generic API.
And… Yeah. Should we do it in this peer?
I mean, I don't mind.
Trask Stalnaker (Microsoft Corporation) 00:11:20 Yeah, let's see, so it looks like this… Applied, applied, I haven't looked, but… Yeah, I think it's okay, as long as we… are good with… that, Same thing here for Invacation Route.
I mean, this is the case where possibly something more like that More generic, like the get span for type.
could work.
Liudmila Molkova 00:12:15 But that's, again, distant future, right?
Trask Stalnaker (Microsoft Corporation) 00:12:20 Yeah, one concern I had with adding the guidance, here versus, like, if… is from a stability perspective, like, we're kind of locking that in then, Versus giving us… Flexibility.
But… I think the good thing about this… maybe this style of API is that it still could let us swap out some… a different mechanism under the hood.
Possibly.
Liudmila Molkova 00:12:52 I mean, we can keep the mechanism.
under development.
Can't wait.
Trask Stalnaker (Microsoft Corporation) 00:13:07 That's a good point, yeah.
Liudmila Molkova 00:13:13 Probably would be a blocker for Instrumentation libraries.
To really stabilize.
Trask Stalnaker (Microsoft Corporation) 00:13:24 I mean, instrumentation libraries can stabilize Can choose to stabilize things that aren't stable in the spec.
Liudmila Molkova 00:13:32 Alright.
Right.
Trask Stalnaker (Microsoft Corporation) 00:13:38 But if it turns out to work, I mean, yeah, for… for V1, it… Feels like a practical… it feels practical.
Liudmila Molkova 00:13:50 Okay.
Mikolaj Knap (Google LLC) 00:13:52 So, keeping the wording the same, basically.
Since there's no solution, right?
Trask Stalnaker (Microsoft Corporation) 00:14:02 Keeping the wording the same as this?
Mikolaj Knap (Google LLC) 00:14:08 Yes.
Trask Stalnaker (Microsoft Corporation) 00:14:11 Yeah, but what do you mean by the… because there's no…
Mikolaj Knap (Google LLC) 00:14:16 Because there's no…
Trask Stalnaker (Microsoft Corporation) 00:14:17 No generic solution.
Mikolaj Knap (Google LLC) 00:14:18 Yes, yeah.
Trask Stalnaker (Microsoft Corporation) 00:14:20 Yeah.
Mikolaj Knap (Google LLC) 00:14:23 Okay, sounds good.
Trask Stalnaker (Microsoft Corporation) 00:14:27 Okay.
Cool, I will, I will approve this.
And that was my only… That was my only feedback.
And… okay, this one we've got, I can probably… Clean that up later.
And, Mikolaj, you said you had done something similar in… Another PR?
Mikolaj Knap (Google LLC) 00:15:15 No, wait, you approved 689, and then I think I was talking about, 5? The one you were just looking at with agent.name.
Trask Stalnaker (Microsoft Corporation) 00:15:26 Oh, okay, yes.
Mikolaj Knap (Google LLC) 00:15:28 Yes.
Trask Stalnaker (Microsoft Corporation) 00:15:33 Cool.
Mikolaj Knap (Google LLC) 00:15:35 We're just looking, but yes.
Trask Stalnaker (Microsoft Corporation) 00:15:40 Let's, let's start here. Tool result, back to null representation.
Liudmila Molkova 00:15:51 We don't have Felix, we don't have… And so we can talk about this next time, and we can talk about max topics.
Max Ind (Google LLC) 00:16:05 Yes.
Trask Stalnaker (Microsoft Corporation) 00:16:05 I like you.
Max Ind (Google LLC) 00:16:07 Yes, this is relevant to the context propagation a little bit. So, the point of this PR is to not only know the agent spend of To not only know the token spend of the agent.
Which is making the inference, but also know the agent spend?
the token spend, I made the same mistake again. The token spend of… Agent, plus all of the agents it delegates to.
So, the… I know I discussed this previously, But the mechanism, basically, to do that is basically keep a chain of all of the agents Which are… which have been invoked up to a given… Point where an inference is made?
And then you just record the metric for all of these agents, which are in context.
And, the… well, one way in which is relevant to the context propagation thingy is that you can… Basically, achieve all free.
you can achieve the root marker, you can achieve the agent name and context, and you can achieve this PR with just one context key, which is… Ehh which I… I wanted to have a draft.
Of this working, but yeah. But you can have one context key, and you just… aggregate the agents.
And then you know the later… the latest agent, which have been… which has been added to this… To this set. And you also know if this set is not empty, that, That a given invocation is not the root invocation.
But yeah, this is basically, like…
Trask Stalnaker (Microsoft Corporation) 00:18:17 So, yeah, so let's talk about the, so the context propagation part, that seems clear, it's just a set that… or list. Do you want it ordered or not?
Max Ind (Google LLC) 00:18:29 Oh, I… I think under the hood it's gonna be ordered, but it's not gonna be ordered in the API.
So, the ordering will matter.
Only for, like, simplification of the number of context keys?
So you basically want the latest Agent which has been added to this lineage.
To stamp the agent's name on the regular metrics.
That's the only part, but
Trask Stalnaker (Microsoft Corporation) 00:19:07 Oh, okay, so, yeah, so that… that list… okay, so the span telemetry, we're gonna… it would be a list of parents.
What do you… what's your proposal for the metrics? Is it… An array on the metrics, or is it split out?
Max Ind (Google LLC) 00:19:30 It's split out, yeah, yeah.
Trask Stalnaker (Microsoft Corporation) 00:19:31 split out.
Liudmila Molkova 00:19:38 Probably a good idea to have it ordered, like a stack.
Because later on, we would… I can't imagine the world where somebody wants to record the array of the whole… the full lineage.
Max Ind (Google LLC) 00:19:52 Yeah, the… when it's ordered, though, you… The one issue is, what if… And Ctrl goes back to the… To the agent, which… It's already part of the lineage.
Then you would either need to, like, rearrange the list.
Or you would need to keep, like, two of the same agent name in the…
Liudmila Molkova 00:20:21 Oh, okay, so if one agent calls somebody, and that somebody calls that one agent.
Max Ind (Google LLC) 00:20:28 Yes.
Liudmila Molkova 00:20:28 The first pageant again.
And then there is the… Nested call, one agent calling itself, essentially.
Max Ind (Google LLC) 00:20:38 Yep.
Liudmila Molkova 00:20:38 And then… From the lineage perspective, it's fine. We can have duplicates, but if we record metrics.
Then… do we.
What does it even mean?
Max Ind (Google LLC) 00:20:53 Yeah, yeah, yeah. Yeah, I think it's, I think it's non-problematic. I think the… And… Well, basically, if the lineage is a set.
then you would just not add this agent, and then it wouldn't, like, double count token usage, basically. It would basically just mean that, like.
And… Well, this agent was at one point involved in the making of this inference, so we just recorded once.
And we attribute these tokens to this agent. We don't care how many… Times the control… Left, and then returned to this agent.
But yeah, but API is something work in progress, yeah.
Trask Stalnaker (Microsoft Corporation) 00:21:38 On the span attribute with the parent lineage, the… I mean, the ordering is nice. I mean, it tells you something there.
And even the duplication, potentially, Tells you something… So… Would we want to capture that full… not, for… Ancestry, lineage, as the span attribute.
Max Ind (Google LLC) 00:22:15 Aside from what we…
Trask Stalnaker (Microsoft Corporation) 00:22:17 choose to do on metrics.
Max Ind (Google LLC) 00:22:18 Yeah, I would be curious what would be the use case, because I think that we… it would kind of duplicate what, Traces already due?
Maybe?
Liudmila Molkova 00:22:32 Yeah, like, do we… do we ever need to do this? And, like, we talked about, on Tuesday, about trajectories. For trajectories.
It's… You… we would… Like, what the trajectory formats want is the hierarchy of trajectories, rather than hierarchy of agents.
And maybe if we recorded the hierarchy of the trajectories and they never, like, return to the same one?
So then, maybe it's the distinct piece of information.
that… Is more useful than the… Placed of parent agents.
Trask Stalnaker (Microsoft Corporation) 00:23:13 Yeah, it's a good point about the duplicating the trace. Do, in your proposal, are you proposing to Put anything on the span attribute?
Max Ind (Google LLC) 00:23:25 Nope. No.
Trask Stalnaker (Microsoft Corporation) 00:23:26 Oh, okay, okay. Because it's… yeah, yeah, okay, that makes sense to me.
So then, it's just… How we model the metric.
And is it an opera… I mean, we could put the array, I mean, we… it could be just another attribute on the existing, agent operation duration.
That is a list attribute.
But, I don't know, back ends.
support that well.
Max Ind (Google LLC) 00:24:09 Yeah, I… I don't know, I don't, want… to actually, I think, expose the internal… data structure?
how we store the lineage, I only want, like, the API to… basically, I think the API would be… would give you… The unordered set of, All of the agents, which are part of the call, the latest agent, which was added.
And then it's the… and then with… and then the operation to add the agent. And then with these three operations, I think you can do… You know, this, roll-up metrics.
The agent's name on the rest of the metrics, and then the root marker on the… on the duration metrics.
Trask Stalnaker (Microsoft Corporation) 00:25:07 Yeah, what I meant is, independently of, like, how we… store, record it. There's… I feel like there's two… Choices for a metric, modeling the metric.
One is… At each agent.
Invocation, you stamp it… you stamp it once with the list of them?
as an attribute.
The other is you stamp it One time for each.
Of the items in the list.
Max Ind (Google LLC) 00:25:43 Oh, this is stamped on the inference, not on invoke agent, this is stamped on the client inference spam. And also, I think, yeah, the array would… I imagine run into cardinality issues.
Because you would then basically record the… Like, the configuration of all of the possible agent chains.
In the metric.
Liudmila Molkova 00:26:14 If it's a set, if order doesn't matter.
and duplicates are eliminated, the cardinality should be the same as of all the combined metrics, right? Because…
Trask Stalnaker (Microsoft Corporation) 00:26:27 within a… I mean… Within what we generally consider cardinality constraint problems.
I mean, you still have multiple permutations.
Max Ind (Google LLC) 00:26:39 But.
Liudmila Molkova 00:26:39 No, because if it's a set, then you don't, right?
We would order.
In some ways.
Trask Stalnaker (Microsoft Corporation) 00:26:45 You could have 2 of them, or 3 of them, or different pairs of 2 of them.
Liudmila Molkova 00:26:53 I think what I'm seeing, that the metrics, the roll-up metrics, if I understand the design, they are per agent, and there is the number of permutations is essentially the number… oh, it's just the number of agents.
But then, if we record a set, then it's all the permutations. Yeah, it's different cardinality, but still probably in a reasonable system.
Trask Stalnaker (Microsoft Corporation) 00:27:18 Yeah.
Liudmila Molkova 00:27:19 Reasonable.
Trask Stalnaker (Microsoft Corporation) 00:27:26 And I don't know if… I mean, we've… generally, I think, hesitated to… There's concern about, how well, metrics Back-end support list attributes.
And so I can see the… Favoring the… what you've… proposed. I just want to make sure that, you know, we're kind of lay out those two options and are making a clear choice.
Mikolaj Knap (Google LLC) 00:28:04 Also, like, just thinking, wouldn't it be kind of confusing to, like, let's say you have… A tree that's, like, 3 layers deep, and then you want to find the… usage, the roll-up metric of the middle agent. You would have to know… defined… To find the usage of the middle agent, you would have to know the middle agent and the parent.
Max Ind (Google LLC) 00:28:29 Do you think you would.
Mikolaj Knap (Google LLC) 00:28:29 of the… Right?
Trask Stalnaker (Microsoft Corporation) 00:28:31 You could do contains. You would do contains.
Yeah.
Mikolaj Knap (Google LLC) 00:28:37 checkpoint.
Trask Stalnaker (Microsoft Corporation) 00:28:41 But that's what I don't know if, like, you know, metrics, whether… I think we've been hesitant in OpenTelemetry of using lists Values in metrics because of… Whether they support that well or not.
Liudmila Molkova 00:29:00 We didn't? I think we kind of had this discussion in some court at some point, and we decided that it's okay, and maybe even we added some… I somehow remember this discussion around databases, but I don't remember any database array attributes. But, like, I think what we ended up with is that backends Serialize it to string.
Probably, because that's the guidance.
And let's say in Primedius, you would still easily find contains.
I'll usually write contains query.
So I could probably… achievable, the… The mechanics, though… Like, the ergonomics of the query.
is different.
Trask Stalnaker (Microsoft Corporation) 00:29:58 The one nice… the one nice thing about it is that… It makes this, like, a kind of a… Easy… opt-in… easy opt-in, implementable, If, I don't know, I'm curious… how… What the demand for the feature is.
Like, I definitely… I've definitely heard rolling up to the… the main agent.
Rolling up to the middle agent.
I mean, it makes sense to me why you would want… why you would ask that question, Are we proposing this all as an opt-in?
Or, as recommended.
Max Ind (Google LLC) 00:30:53 And… I was thinking recommended, I… I don't know the… I don't know if there… I don't know any reason why it would be opt-in.
There may be some, but I just… Nothing pops into my mind.
Liudmila Molkova 00:31:15 Is… to expand Trask's question, you… You… Heard customers asking for this?
Or, like, what, what drives the, the, the change?
Max Ind (Google LLC) 00:31:31 The… Mikola, you would know this. This was, like, the kind of efficiency metric effort. I've… I saw on occasion, people Need this, but this was needed for, like, analytic databases, so… Something like BigQuery or, like, Snowflake.
people… I just, as an example, I know that, like, People with, like.
Relatively complex agent configurations that, like, Spans many teams.
they want… Token usage for, for the middle… Agent, because,
Trask Stalnaker (Microsoft Corporation) 00:32:18 And not just for debugging purposes, where trace data would suffice?
Max Ind (Google LLC) 00:32:24 Yeah, they want this definitely aggregated. I mean, it's mainly live in, like, a weird middle ground, where if you have, like, a very small agent and, like, a very small team, you don't need this, because your agents aren't that big.
But if you have, like, a very big team, you can invest in something like a sparse… Table.
And then you don't need the, like, the optimization of, like, the… Of, like, low cardinality metrics.
And then you can just eat the cost of, like, querying, like, a big… Snowflake or BigQuery table each time.
So, so it may live in that weird middle ground.
And… But yeah, but other than my one use case, I would defer to Mika for, like, what was the origin for efficiency metrics.
Mikolaj Knap (Google LLC) 00:33:20 I think that was the main use case. I think the other idea was that We wanted to have an alternative to rolling up token usage metrics, but we didn't have the possibility of stamping main agent name on the tokens.
So that was the other…
Max Ind (Google LLC) 00:33:39 I think the alternative was token usage on the invoke agent, right?
That was an alternative.
Mikolaj Knap (Google LLC) 00:33:46 That was another… another alternative, but yeah.
Liudmila Molkova 00:33:56 Oh, and for the token user chunmate on the invoker Agent, we decided… I think that we… the histogram The direct usage makes sense, but then all this… Breakdowns… Don't, but then this would be for the breakdowns.
For the complex setup, though.
It's like, if this is in-process hierarchy of three agents, main, something in the middle, and the nested… Layers, whatever, however the many.
Probably, inside the process, you don't care that much about this… Turn on some agents with you.
But for cross-protests.
This opens the interesting question of main agent propagation across processes, and then this would be the hierarchy of main agents you might… be more interested in.
Trask Stalnaker (Microsoft Corporation) 00:35:03 So, yeah, so, I mean, that was kind of what I was… when, Max, you were describing these, like, large, Systems and different agents run by different teams.
I guess, in my mind, I would, assume that the, like, big agents that are owned by teams would Be their own process boundaries.
Max Ind (Google LLC) 00:35:25 That's right.
Trask Stalnaker (Microsoft Corporation) 00:35:26 N.
And so… That would… Still… work with the… I mean, the main agent is defined not as the root of the whole tree.
But the local route, within a process.
Max Ind (Google LLC) 00:35:44 It is?
Yeah, yeah, yeah, okay, so, I did not… No, that, that's, that's… That's, very informative. I guess that makes sense, because it's a resource attribute, yeah.
Trask Stalnaker (Microsoft Corporation) 00:36:03 And it aligns well with, I think, your… Route… invocation route.
attribute.
Max Ind (Google LLC) 00:36:15 Yeah, yeah, That's true. Is there a story for this, like, cross-process end-to-end token usage that… you had in mind. So, for example, if you have a cross-process large agent, how do you know how many tokens this entire Agent would.
Consume.
Liudmila Molkova 00:36:44 In my mind, I thought that… that, like, the invocation Road and Main Agent eventually would evolve into the cross-process concepts.
It's just we don't… I feel… I don't feel ready to tackle it yet, but… yeah, that's what was… was my big idea, Sarah Trask.
Trask Stalnaker (Microsoft Corporation) 00:37:06 That's interesting, yeah… I was… From main agent.
I mean, I guess I see a use in that main agent, the… or at least the local route.
agent.
For… stamping that on all the things in process for the use case, Max, that you're describing of, like, a team owns a sub-agent, and you want your… you want all the… all that stuff Stamped with that.
Now… if that… There's some overlay there with the resource attributes, the… Main Agent Resource Attribute.
But yeah, I don't know what… what the… what would be the Uber main, how we would differentiate between main agent and uber main.
As far as how to get that data, you know, I assume we would lean into baggage.
We would define a standard baggage key.
And would probably have to make that opt-in, user… For users to opt in to that.
Since it goes over the wire, and so could be considered leaking information.
Mikolaj Knap (Google LLC) 00:38:46 Can I think of one other use case. I know we're over time.
I think we had the one use case… I think this is for one P… for, like, first-party usage, where we had teams running.
Multiple, like, main agents on the same process.
And they wanted to be able to basically roll up token usage.
For the main agents.
that run on this one process. And currently, they wouldn't be able to do that with the resource attribute.
Trask Stalnaker (Microsoft Corporation) 00:39:21 Right.
Mikolaj Knap (Google LLC) 00:39:22 Yeah.
Trask Stalnaker (Microsoft Corporation) 00:39:23 I'm in favor of, generally, of the main… of us adding main agent as a span attribute, a metric attribute, like, making it something that could be Also done at that level to support multi-tenancy, like.
Mikolaj Knap (Google LLC) 00:39:39 Okay.
Trask Stalnaker (Microsoft Corporation) 00:39:40 That kind of example.
Mikolaj Knap (Google LLC) 00:39:42 Okay, okay. I think the internal workaround was to do… add a new type of agent called a root agent, and then stamp it on the bottom, and then, yeah, basically do that.
Trask Stalnaker (Microsoft Corporation) 00:39:52 Yeah, root agent is another term for main agent. Yeah, yeah. Yeah.
Mikolaj Knap (Google LLC) 00:39:58 So many names.
Anyway, yeah.
Liudmila Molkova 00:40:02 What if, back to roll-up. So what if we added the main agent on all inference metrics?
2.
and inference pants.
And then it would resolve the… Give me the my… my main, whatever it means for… for my application, and… the… The most nested one.
And then nothing is captured in the middle, but maybe that's not that critical, given the main is captured.
Max Ind (Google LLC) 00:40:39 Then I'm curious… Because I think that main agent in that case would, needs to be… Kind of better defined, because… Right now, I am not sure… like, basically the… there's this, like, 703 issue.
Which I opened, which is, like, main agent currently, I think. It is meant to… I think one example mentions, 7, mentions, like, A2A card, what you put into A2A card as the main agent?
But then… A2A is not actually an Agentic framework, it's just, like, a protocol.
So… there is a Agentic framework running under the hood there, presumably.
And then this Agentic framework may itself have a notion of what the main agent should be.
And then there's a conflict where there is one main agent slot, but at least two possible viewpoints which may want to fill this slot with what they call the main agent name.
Liudmila Molkova 00:42:06 I need to define the priority, and I would imagine, let's say there is a resource attribute. Well, there is no way for instrumentation to get it. That's unfortunate.
But let's put it aside. So then… Would it be fair to say that whoever runs first puts the context main agent in the context, and then we just repeat what we just discussed for the agent name. And then, if you know better.
Then, if there is nothing, and you know what the main agent is, then you put yours. So, like, who… whatever the first agent in the context is becomes the main agent.
Max Ind (Google LLC) 00:42:51 But you can still override it, yeah?
Trask Stalnaker (Microsoft Corporation) 00:42:56 Because I didn't quite follow the scenario of… the scenario you were saying of where you have two, sort of, a main agent under a main agent.
Max Ind (Google LLC) 00:43:07 Yeah, so… I… am kinda… I kind of don't know what a main agent is, because… So… So there, they're, like, I…
Trask Stalnaker (Microsoft Corporation) 00:43:22 Okay, so just my definition of main agent, in my thinking is, it is the agent name of the invocation route.
Like, it's the topmost… Invoke agent. It's the agent name for the topmost invoke agent within a process.
Max Ind (Google LLC) 00:43:45 Okay, is it only for… internal, like, invoke Agent internal.
Spun?
Trask Stalnaker (Microsoft Corporation) 00:43:55 That relates to a topic I put on the agenda, which we should defer, probably, but, yeah, I was thinking, in the context of your PR, it got me thinking about, well.
We kind of want this invoke agent server span, we've talked about it It keeps coming up from time to time.
And… I consider it… Like, in the context of your… PR, I would consider it grouped with the internal spans.
As far as who's the local… Who's the invocation route?
So if there was a invoke agent server span, that to me would be the… invocation route.
And none of the internal spans under it would be a root.
And that server span would also be the main agent name.
So I… to me, I group server invocations, server spans, and internal spans kind of in this one ball.
Liudmila Molkova 00:45:05 This would answer the A2A concern, right? So A2A would create the server agent span?
And ADK would create the internal, or don't create it at all, because it knows it's the entry point, and it already exists.
Max Ind (Google LLC) 00:45:21 That… that would work, yeah.
Yeah, the only worry, then, is, like, like, some exotic setups, which is, like, one A2A agent, which actually, under the hood, like, has many ADK agents.
Which… You know, someone might want to group The token usage by this, like… ADK agent underneath,
Liudmila Molkova 00:46:00 I mean, ADK can still create this, and… Eternals pants… oh, you're saying you want to know the…
Max Ind (Google LLC) 00:46:09 Yeah, then the main agent is always the A2A one.
Because it was the first one.
Liudmila Molkova 00:46:17 And I mean, they created this application, they consider it the main agent, they wrapped all this internal ADK agents under the AD, and this is what they get.
Max Ind (Google LLC) 00:46:31 Yeah, that's true. We should probably just, survey how many… Use cases of these, like.
multi, root agent.
Systems we have within one process, and then that should give us a good enough gauge to see how How, useful this metric would be.
Liudmila Molkova 00:46:56 It seems non-controversial, though, to add the main agent to the inference.
Max Ind (Google LLC) 00:47:04 Hey, yay.
Liudmila Molkova 00:47:05 would you be interested, or if you're not, I'll probably send a PR, but I would love if you did, because it's then much easier to review.
Max Ind (Google LLC) 00:47:16 Yeah, yeah, I don't mind, I don't mind.
It sounds like an easy, easy PR to write, yeah.
Liudmila Molkova 00:47:23 Oh, all of them sound easy.
Max Ind (Google LLC) 00:47:25 Okay.
Trask Stalnaker (Microsoft Corporation) 00:47:27 But we have a little bit more, prior art now that should… with the agent name propagation.
It's always, yeah, so hopefully it's less hard than the… the first… Peace. Until, yes, as Ludmila said, until we uncover… uncover the rocks and find the worms.
Max Ind (Google LLC) 00:47:52 I'm curious, this would need to settle as the main agent a resource attribute, or is it the… Spanning metric attribute.
Liudmila Molkova 00:48:05 It's parametric, right?
Max Ind (Google LLC) 00:48:06 Okay, okay.
Isn't that…
Liudmila Molkova 00:48:10 I think that.
Max Ind (Google LLC) 00:48:10 Isn't it a bit confusing that the main agent ID is the resource attribute, but the main agent name is not the resource attribute?
Liudmila Molkova 00:48:23 Oh, both of them are, or… Well, everything.
Trask Stalnaker (Microsoft Corporation) 00:48:39 Oh, it's not the identifying attribute.
Liudmila Molkova 00:48:46 Yeah, I meant, like, in practice… Today doesn't matter.
Trask Stalnaker (Microsoft Corporation) 00:48:53 I mean, I think it's sort of because the main agent is Resource… the resource attribute, the entity is… Much more restrictive in terms of what it applies to.
Also, where, like, it doesn't… it applies to, like.
My understanding is the host more that it's just hosted services versus… like, somebody who's using Langchain or something, and just… they have… they have… they still have a main agent in their code, it's just not a hosted agent that's defining that for them.
Liudmila Molkova 00:49:32 Yeah, so, like, I think what's confusing is that there could be an application, there will be applications that have main agent as the entity, And my main agent as… span and metric attributes. And sometimes they will be different, because what application declares is not what instrumentation Can know where… And we would need to explain it somehow, but I… I think, in practice, it's… we would have main agents coming from Instrumentation much more.
Max Ind (Google LLC) 00:50:18 What does it mean for… That it's an entity? Like, the main agent is an entity.
Trask Stalnaker (Microsoft Corporation) 00:50:27 Just means it's a resource attribute.
defined… not… instrumentations don't define resource attributes, they're defined when you set up the SDK, or sort of externally.
Via environment variables.
Yeah.
Max Ind (Google LLC) 00:50:47 So the… So the way I read this here is that, like, the main agent entity Is… Like, a persistent resource, but then the main agent name is not the resource attribute, it's the… it's not… And, set up during the SDK initialization.
But it's actually… yeah, yeah, it's actually, like…
Trask Stalnaker (Microsoft Corporation) 00:51:13 No, it is.
Max Ind (Google LLC) 00:51:13 Okay.
Trask Stalnaker (Microsoft Corporation) 00:51:14 All of these are set up at, when the SDK is set up, and they're all immutable.
Max Ind (Google LLC) 00:51:25 Okay, okay. Today.
Trask Stalnaker (Microsoft Corporation) 00:51:27 There's, like, long-term plan… there's plans for entities becoming more than.
Max Ind (Google LLC) 00:51:31 And just…
Trask Stalnaker (Microsoft Corporation) 00:51:32 this, but practically, for now, they're just, yeah, static for the whole SDK.
Max Ind (Google LLC) 00:51:37 Yeah, that clears up a lot. So, basically, we in ADK, because we are… everything in ADK is, like, processed local.
But, like, it's not, Yeah, so we don't deal with the resource that much. We would basically never set the main agent name.
And, like… the real…
Liudmila Molkova 00:52:02 resource.
Max Ind (Google LLC) 00:52:03 Yeah, yeah.
Yeah, that's true.
Liudmila Molkova 00:52:07 And our metric attribute.
Max Ind (Google LLC) 00:52:14 So it can be both. It can be both a research attribute and a spending metric attribute.
This is where the Instrumentation. We would read it, and then we would set it on the spend and metrics.
Liudmila Molkova 00:52:27 You cannot read it, because there is no access to the resource attributes from the instrumentation, but you would Do the same trick as with the agent name, that whatever is first, whatever is the root.
is the main…
Max Ind (Google LLC) 00:52:42 Okay, and last question, So this, main agent name would never be the same as the internal invoke agent… agent name.
Or, like, maybe by accident.
Trask Stalnaker (Microsoft Corporation) 00:52:59 It would be on the… on the route.
If we're ignoring the ignoring the entity stuff I have on screen, and just talking about the proposal of stamping it from the instrumentation side.
We would stamp Presumably, we would stamp main agent and agent name.
On the route.
And they would be equal.
Max Ind (Google LLC) 00:53:33 Cool, but what if the root invoke agent is, like, a… Like I… Like, a transient in memory or process local identifier.
Bend it.
Trask Stalnaker (Microsoft Corporation) 00:53:51 I mean, if it has no agent.name?
Max Ind (Google LLC) 00:54:00 No, no, no, like, this… I'm going off of this, like, definition here that, like.
Trask Stalnaker (Microsoft Corporation) 00:54:04 Oh, the wording here.
Max Ind (Google LLC) 00:54:05 Oh.
Trask Stalnaker (Microsoft Corporation) 00:54:06 Ignore… yeah, I think ignore this, this… We have to… we'll have to align… We'll have to figure out how the overlap works.
But this was a… my understanding and, is… it'll be good to chat with Aaron, maybe on Monday. This… I feel like, I think it was a very specific proposal for hosted agents.
Had kind of a more narrow use case.
And what I would suggest for… You is ignore that initially, And model main agent name.
As span and metric attributes, and propagating via context.
And in kind of the natural way that, we would… At least in my mind, that… that's more natural, honestly, to me, than the… The resource attribute piece, and then we'll figure out… we'll have… in… in that PR, once you have that up, then the second stage will be kind of… Talking about how that How we reconcile that with main agent.
resource attributes.
Liudmila Molkova 00:55:32 Yeah, also what you pointed to, it was the entity description, and it can be specific to entities, it doesn't imply anything.
About the attribute itself.
Trask Stalnaker (Microsoft Corporation) 00:55:47 Right, let's look at the… oops.
Registry… I cannot navigate.
Liudmila Molkova 00:56:10 Genai?
Trask Stalnaker (Microsoft Corporation) 00:56:11 Yeah.
One of my… I completely lost it.
what are we looking for? GenAI agent…
Liudmila Molkova 00:56:32 For your repo.
Trask Stalnaker (Microsoft Corporation) 00:56:34 Agent… Thank you.
Told you I lost it. I lost the plot. Somehow. Somewhere.
not reference, I want.
Not the attribute definition.
Liudmila Molkova 00:57:04 Here it is.
Trask Stalnaker (Microsoft Corporation) 00:57:06 Mmm… main idiot, so… Yeah, so the attribute's already there.
We just haven't added it to… Spans or metrics yet.
And, yeah, as Ludmila was saying in… the entity page where we were looking, that was… that language only applied to entities, so… Nope.
Liudmila Molkova 00:57:39 No, the Agent ID…
Max Ind (Google LLC) 00:57:41 is the idea. Yeah, the name here, like, I think, like, the top level… It's doing a lot of the… like, it's kind of… feels hand-wavy, it's kind of imprecise.
What does it mean to be top level?
Trask Stalnaker (Microsoft Corporation) 00:57:58 Yeah, so that'll be something good in your PR, too.
flesh out.
Max Ind (Google LLC) 00:58:09 Because the entity is very well scoped. It's like the agent… for agent platforms, I think, right? So, This feels, like, well-defined, and this one, it's, you know.
It feels like, you know, we… the… picture.
Trask Stalnaker (Microsoft Corporation) 00:58:32 I mean, to keep… to keep it kind of just in my… in my head, what it is, the agent name.
of the… root… Invoke agent.
So it is the same as agent.name.
Max Ind (Google LLC) 00:58:57 Okay, bye.
Trask Stalnaker (Microsoft Corporation) 00:58:58 for the… Whatever that… the local route.
Invoke Agent is.
Max Ind (Google LLC) 00:59:05 Okay.
Trask Stalnaker (Microsoft Corporation) 00:59:06 In the spam tree.
Max Ind (Google LLC) 00:59:08 And the ID?
Because I know that there's this, like, GenAI agent ID.
And so there's, like, gonna be a little bit of an inconsistency, because the ID… In my understanding, it's gonna be this… Basically a platform.
Id?
Which is ba- which is a resource attribute.
And then the main agent name is gonna be… And now it feels like the main agent name is not the resource attribute.
Liudmila Molkova 00:59:50 It is both, right?
So the ID can… it seems it can only be a resource attribute, because it is the… something… That identifies the hostage agent.
Like, for… Agent platform case, it's the urine. It's something externally visible, and you wouldn't even know this in the… Instrumentation.
Trask Stalnaker (Microsoft Corporation) 01:00:20 Yeah, I, I don't think it's, I would start with main, Just the .name, agent.name and mainagent.name.
And I don't think we need to… do agent ID.
Or a main agent ID in your PR.
Already we had restricted… we had only added agent.name We're propagating down to inference.
Metrics, anyways.
Because agent.id… it's there in some cases, but it's not… broadly.
Useful. Maybe we'll add it later.
Liudmila Molkova 01:01:06 It's also something on the client's pen, we set it on the client's pen, so we wouldn't… Even have nested inference to stamp it on.
It would be the main agent on the other side where the inference happens.
Max Ind (Google LLC) 01:01:40 Okay, I think for the next step for the main agent is, I think, getting in touch with Aaron.
At least from my end, to, like, understand the motivation.
Initially, for… for main agent.
Liudmila Molkova 01:01:58 This is the year end, essential.
Max Ind (Google LLC) 01:02:00 Yeah, yeah.
Liudmila Molkova 01:02:02 I think this was the motivation. I think, like, if you want to send a PR, send an error, and we'll take a look.
Max Ind (Google LLC) 01:02:09 But they…
Trask Stalnaker (Microsoft Corporation) 01:02:10 Yeah, what I'm trying to… I think what we're trying to say is set… set the entity stuff aside.
And, like, you have a use case this… Hierarchy… the ancestors, tracking the ancestors, rolling up to metrics for the main agent, the local route.
Just… Focus on solving that.
Via the main agent name.
And propagating that down to the, metric… the inference metrics there.
And then once that PR is… once your PR is up.
then we can engage with Aaron and, you know, try to figure out, like, how do we… do we need to do… do we even need to do anything with aligning that with the entity stuff?
In my mind, what you want to do is much more natural and useful.
Then the agent name on the… than the entity.
Peace.
Like, more broadly applicable.
Liudmila Molkova 01:03:32 We are not going to stabilize NTT yet, but we would stabilize the main agent.
If we put it on matrix.
Where's pets?
Max Ind (Google LLC) 01:03:49 Okay, I think about it, and I…
Trask Stalnaker (Microsoft Corporation) 01:03:52 Yeah, yeah, yeah, we can chat more on Monday.
Max Ind (Google LLC) 01:03:54 Yeah.
Trask Stalnaker (Microsoft Corporation) 01:03:55 Cool.
Alright.
Good to see you all. Have a good weekend. Have a good weekend.
Mikolaj Knap (Google LLC) 01:04:01 You too. See you.
Max Ind (Google LLC) 01:04:03 Yeah, bye-bye.
