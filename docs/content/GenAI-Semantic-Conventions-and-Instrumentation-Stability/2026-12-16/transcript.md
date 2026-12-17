SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-16
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Max Ind (Google LLC)** 01:20 Low.
**Trask Stalnaker (Microsoft Corporation)** 01:23 A…
**Liudmila Molkova** 01:26 Hello, sorry I'm late. I have an excuse, my cat sits on my mouse.
**Trask Stalnaker (Microsoft Corporation)** 01:35 It's a terrible excuse.
**Liudmila Molkova** 01:37 Terrible. But it's true. Well, not my mouse, but my hand.
Okay, I can drive… Okay, I didn't prepare any agenda for today… But, Kat, you have to move.
What do we… Let's see… what do we have in terms of… or requests.
This is the existing… Stability WavePRs… I… Just approved this one.
And Felix made all the changes.
**Trask Stalnaker (Microsoft Corporation)** 03:12 Oh, nice.
**Liudmila Molkova** 03:13 There was an interesting continuation of the null discussion. I'm sorry.
The may versus should were, like, to corresponds.
So, people were advocating for… Like, recording null… Like, for example, the value of the response is null.
The toll return now.
I kinda agree, it's good to record it.
And, like, the options are we just leave it to Instrumentation's data side.
Where we carve out… so we are currently saying that Instrumentation may record when it's meaningful. We can carve out something for total attributes and total results that should would be there.
But, like… if we… Think about it.
there are a lot of different reasons that the attribute value can be null.
And… That it's missing.
And all of this are ambiguous. So, like, we are not gaining much, but being specific.
And we can also probably switch, like, add the exception for responses, the two calls, of their stability, like, if we see a good reason to.
**Trask Stalnaker (Microsoft Corporation)** 04:52 So, the… Proposal for now is to… Leave it ambiguous and let… Instrumentation's decide.
**Liudmila Molkova** 05:04 Yeah, so we now let Instrumentation decide.
**Trask Stalnaker (Microsoft Corporation)** 05:09 Sounds reasonable.
**Liudmila Molkova** 05:12 like, even… if… like, I don't think we could ever… have a break-in-change policy that would prevent null to appear in place where something was missing before. Like, we could never guarantee Something like this.
**Trask Stalnaker (Microsoft Corporation)** 05:32 Yeah.
Trying to think… yeah, even on a metric, that's not gonna split.
the… well, I guess it only could split the time series if it was sometimes Replaced by null, and sometimes left empty, or something weird.
Probably depends.
**Liudmila Molkova** 05:57 In the back entry.
**Trask Stalnaker (Microsoft Corporation)** 05:58 But this is not a top-level attribute, anyways, this is… comp… this is… complex attributes.
**Liudmila Molkova** 06:07 Right.
**Trask Stalnaker (Microsoft Corporation)** 06:08 Inside of complex attributes.
**Liudmila Molkova** 06:10 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 06:12 Yes, okay. I'm… yeah, that… Scoping makes a lot of sense to me, the properties inside of complex attributes.
is… It's gonna be hard to say something.
Yeah.
**Liudmila Molkova** 06:31 Okay, so then there are some conflicts, I'll ping Felix if he wants to resolve them, he can resolve them.
I will merge it if he's not available.
I'll just… Resolve the conflicts and merge it myself.
So… what else is interesting here? So, those two friends are related, so we will probably talk about them separately.
I approved the PR from Dylan, he implemented what we discussed last time. It's in a good state.
It has some conflicts.
Oh, he fixed the conflict. Oh, you're… you're here, Dylan.
**Dylan Russell** 07:22 Just joined.
Nice.
**Trask Stalnaker (Microsoft Corporation)** 07:28 Yeah, my… Ludmila, my feeling is all the PRs always have conflicts, so yeah, I don't really… Look at that as any kind of, whether to… Merge or not.
**Liudmila Molkova** 07:45 You have to look at it if you want to merge.
**Trask Stalnaker (Microsoft Corporation)** 07:48 I just de… no, yeah, I mean, I just… Have my agent resolve the merge conflicts and push.
**Liudmila Molkova** 07:56 Okay, then I'll just do it without pinking infix.
Okay, we want to talk about Main Agent?
Is there something we want to talk? Max, you didn't do the changes, right?
**Max Ind (Google LLC)** 08:13 I… I didn't do… sorry, what changes?
I applied some changes, I'm in the middle of addressing the common feedback. I didn't make it in time for this meeting, so…
**Trask Stalnaker (Microsoft Corporation)** 08:27 Oh yes, 15 minutes ago.
**Liudmila Molkova** 08:32 Repeat me to this, I checked before that.
**Max Ind (Google LLC)** 08:37 Yeah, yeah.
**Liudmila Molkova** 08:39 We discussed it without you.
**Max Ind (Google LLC)** 08:42 Yeah, yeah, that's, that's, that's fine. I, I, I… Yeah, I agree with the… Special casing for… for, like, passing control between agents, I… I think it doesn't make sense for… for there to be this, like, special case, especially because I think, like, the only frameworks which have the… which have the main agent not be, like, the root.
Span in the… in a trace.
would be ADK and OpenAI.
Agent SDK.
And I think in ADK, we plan to solve this by just giving the name to the runner.
And then the runner is the main agent, so that's how we plan to handle that, and… And then we would never run into this issue.
**Liudmila Molkova** 09:41 Yeah. Do you… would you, would the runner get the name of the first agent, or, like, where would it get the name from?
**Max Ind (Google LLC)** 09:50 Yes, it would… it would get the name of the first agent, but then it would be suffixed by… suffixed by, like, underscore runner to differentiate it between the… Like, the actual agent and the renderer, yeah.
**Liudmila Molkova** 10:05 Hmm.
But if people want, they can provide, like, the… the name for the outdoor thing, for example, if it's an A2A agent.
At least in some cases.
**Max Ind (Google LLC)** 10:17 Yes. Yes.
**Liudmila Molkova** 10:22 Yeah, and the same for OpenAI, you can provide the workflow name to the runner.
**Max Ind (Google LLC)** 10:27 Yes, that's right.
**Liudmila Molkova** 10:29 Yeah.
Cool. So then, it seems you're in practice of making changes, and… Nothing controversial that we need to discuss?
**Max Ind (Google LLC)** 10:41 Nothing controversial, I didn't get one comment, which was the… Kind of, like, the need to do two setters instead of one.
**Liudmila Molkova** 10:52 Two subjects to the one.
**Max Ind (Google LLC)** 10:55 Yeah, I think there's something about, like, leaking, side effects to the color. If you… if you control it for side effect, I think that… yeah, this one.
So I didn't get this comment.
**Liudmila Molkova** 11:07 Okay.
Damage and things.
Oh, so what my AI was suggesting, I'm sorry for my AI being unhelpful.
So I think what it was saying that… We don't need anything special, any setter for the context for the main agent, because when you said Agent name.
You… By setting agent name.
The same operation can check if main agent is already set.
And it would just set the main agent itself without, like.
Caller explicitly saying, oh, this is the main agent.
**Max Ind (Google LLC)** 12:02 Yeah, yeah, yes.
**Liudmila Molkova** 12:06 But I think we're going to drop it anyway, right? So it's… the comment will disappear.
**Max Ind (Google LLC)** 12:11 I mean, the pass control thingy would disappear, but the… whether to go with one setter or two setters, that's… like, I was leaning for one setter previously.
And then I saw this comment, and I thought this comment was, like.
Calling issues with the one-setter approach.
Unless I… unless I misread it.
**Liudmila Molkova** 12:37 ignore what it's saying. I'm in favor of the ones that are…
**Max Ind (Google LLC)** 12:41 Okay, okay, that's, that's good, okay, that's then, that's, then, a relief, okay, awesome.
Yeah, okay, so that's… that's it. I will continue to… to publish this.
PR, then, yeah.
**Liudmila Molkova** 13:06 Awesome.
Thank you.
Okay… So, we have… this pure, as well.
So… I left some comments. I think it's not Brady. It does a bit more than It should… But it's a nice cleanup, it… Adds the notes, appropriate notes to operation name, it drops the table, So… Like, for example, this is the generic node for client inference.
And… This is the… Operations limited to this… to the client inference operation.
But there are, like, dropping the attribute table is a good change.
But there are some unrelated changes, and we'll probably follow up on this.
Okay, and the last one in this list… I didn't… I get… I got a couple of reviews, It's a big one, oh, and Copilot came up with more interesting things.
But it is ready. We can… talks through it, but I guess… I'm waiting for somebody else to… Get through, and give me their feedback.
**Trask Stalnaker (Microsoft Corporation)** 14:56 Yeah, I think you gave us a good overview of this on… Friday and Monday.
**Liudmila Molkova** 15:04 Okay.
So, then, I'll wait for the reviews, maybe we should… Everybody, comment. Comments, please. Serge, if you have any comments right now, let's talk, or you can leave comments, reviews, it's very, very appreciated.
**Serge Panarin** 15:27 Okay, no, not at the moment, but yeah, so the question was, like, whether I can also check it, and maybe if I would have something to add here. Okay.
**Liudmila Molkova** 15:35 Absolutely.
**Serge Panarin** 15:37 Thanks.
**Liudmila Molkova** 15:38 Thank you.
**Aaron Abbott (Google LLC)** 15:40 Liudmila, I was… I was out on… Friday and Monday, I can obviously read through it, but just, what is status reason?
Out of curiosity.
**Liudmila Molkova** 15:51 Okay, you know how we have the finished raisins.
And it's an array of folded choices.
And… There are a lot of Finnish Reasons Providers report.
Hmm. Like… Quite a few.
So, like… Just for the completion, there are at least Multiple.
And this is also completion.
And it's both use… so we don't provide guidance, really, on what to do with them.
Do we normalize?
We don't have an enum defined. Well, we have… we had enum defined for the… Property on the output message, but we deprecated it and we dropped it.
So, we don't actually provide any normalized set of values.
So… it's kind of… the motivation overall is that, do we normalize, do we record the raw value? And the answer is both.
Because, it's not one-to-one mapping. So, for example, for content, filtering for refusals.
Google has this list, and, like, it's useful to know Each of this, and it's similar in other cases that we want to record, like, the row value and the normalized So then… What the PR does, it says, okay, let's record the raw values as they are.
in the attribute Status reason.
It's not an array.
It's a single string, because pretty much everybody switched in the modern inference APIs to one candidate, one choice.
It's like, array… only exists to serve edge cases and legacy APIs.
So let's switch to one.
And we, like, comma separate, if there is more than one and they are different.
So we have an escape hatch for the legacy.
But then, there is the normalized version of this.
which is status code, and you can think about it as, I don't know, missing HTTP status code in GenAI world.
We don't try to, like, make providers return it, but we model it for ourselves.
We are saying that… It represents both the successful, results, some borderline results, the life cycle.
And, failures.
This list could grow?
But we really don't want it to be… to contain some super custom values. They can be customized, but it's like… Well, from the guidance, if you don't find the right one, you should put it to other.
Here, unless you document it separately.
**Aaron Abbott (Google LLC)** 19:15 Okay.
So, I guess my only question is, why not use finish for reason? Is it just kind of most of the APIs have moved towards calling it status kind of thing, where they return it as the RPC status?
**Liudmila Molkova** 19:32 So, it's because it's more than a finished reason. So, remember, like, for the fetch response.
or, like, this get, whatever the getters for existing response. We get back a status.
More than a finish reason, so it's like, if it's in progress, it's not the finish reason, it didn't finish yet.
And we could, in theory, separate those, but then we would have a very… A lot of different attributes, right?
For life cycle and for the finished reason.
**Aaron Abbott (Google LLC)** 20:06 Yeah.
Okay, I guess… the only, like, obvious thing, just because I'm looking at this for the first time, is it's hard to tell… it's not obvious to me which one of status code or status reason is the normalized one, but we can argue about naming on the PR, that's fine.
And, the other thing?
**Liudmila Molkova** 20:27 I would love naming suggestions. Please name them.
**Aaron Abbott (Google LLC)** 20:31 Of course, of course. I don't have any off the top of my head.
The other thing I was gonna ask was, I think maybe we chatted about this at one point, but you mentioned maybe doing this for agents as well, so the Invoke Agent would have similar codes, and it wouldn't just be for inference. Does that… does this PR have that as well?
**Liudmila Molkova** 20:50 No, so, it's intentionally scoped down to inference.
But, like, I'm keeping agents, in my head, because I think whatever we come up with here should probably go under agents too, unless there is a good reason for it not to.
**Aaron Abbott (Google LLC)** 21:10 Yeah.
**Liudmila Molkova** 21:11 And if we look into, like, does… this… Which of the codes are applicable to agents, especially the client agent calls?
Most of them are.
**Aaron Abbott (Google LLC)** 21:23 Hmm.
**Liudmila Molkova** 21:24 So there are a few… that… Don't… Necessarily.
So, like, handoff, okay, so the handoff, if we introduce it, is the agent only, or, like, input required, it's probably agent-only, and tool call is probably model-only.
**Aaron Abbott (Google LLC)** 21:47 Okay.
Cool, yeah, that all makes sense.
And then maybe just since… one other question is, I think.
we just stabilized RPC conventions. I feel like there's probably a really… there's a lot of overlap in terms of having, like, the raw code from the RPC system versus some kind of, like, canonicalized code. Do we have the same kind of split there?
**Liudmila Molkova** 22:12 Well, the… this is the canonicalized status quoad, right?
**Aaron Abbott (Google LLC)** 22:20 Hmm.
**Liudmila Molkova** 22:21 Because… for our PC, they… are canonicalized.
To an extent.
Duh… The main problem was… like… AI things that differentiates them is that All of these things.
At least 3.
are maybe canceled, or in progress, are borderline. They were a success.
So, this is effectively… The combination of like, think about HTTP 200s, This is, like, 400s, we used this analogy last time.
And this is, like, 500th.
And this is, whatever, unreserved.
And… Where… like, we don't have this in the AI world.
There is nothing that says that, oh, you returned 200.
Let's say you return completed stop.
Done.
Nasi.
**Aaron Abbott (Google LLC)** 23:48 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 23:50 I'm the point of, like, the… the… what an alla, analog in RPC on… And this is sort of what I was… I was feeling a little on Monday. That status code may be, Could be the… the… the raw one, kind of fits… the RPC status code.
Where each of the… Providers has, you know, their own status codes.
But yeah, that was… I mean, I… I like the breakout. Everything makes sense to me except the naming so far, and that's just something I need to… Think about before, cause I'm sure there's… Pros and cons in all directions.
**Aaron Abbott (Google LLC)** 24:49 Yeah.
**Liudmila Molkova** 24:49 If it's row, then how do we call the…
**Trask Stalnaker (Microsoft Corporation)** 24:52 Right, I know.
**Liudmila Molkova** 24:53 Canonical?
**Trask Stalnaker (Microsoft Corporation)** 24:54 That's why I didn't even want to bring it up on Monday, because I, like, it's just a wormhole that I need to think about before, if I actually can come up with anything better, otherwise I should keep my mouth shut.
**Aaron Abbott (Google LLC)** 25:09 No, I mean, No, I… so I looked at the RPC ones right now, and yeah, it does, like.
it just… the subsystems override, and there's no enum, as far as I can tell, so they all just use RPC.status for the raw one.
But I think, I want to say in Google, we use canonical code.
As this kind of normalized thing.
I don't know if that's, like, a public… public thing in gRPC, but… It's… it's kind of a mouthful, but at least it's explicit.
**Liudmila Molkova** 25:41 Yeah, so the… well… For RPC systems, it's much easier, because the least is well known, and pretty much everybody follows gRPC1, the ones that we actually stabilized.
And, okay, there is also JSON RPC.
**Trask Stalnaker (Microsoft Corporation)** 26:00 Yeah, and if you look at… also, if you, extend that to databases.
The database status code is very… is very different across providers.
**Liudmila Molkova** 26:15 Okay, yes, that's true.
**Trask Stalnaker (Microsoft Corporation)** 26:21 And even RPC, like, I mean, I was just going through in Java, Thrift, and… I guess… Thrift had its own, I guess the double, I don't remember now, with double, if that was just the gRPC.
**Liudmila Molkova** 26:45 Yeah, so what you're saying, that, the state is called name.
There is a precedent for it being raw and not normalized.
**Trask Stalnaker (Microsoft Corporation)** 26:54 Right.
**Liudmila Molkova** 26:55 I see.
what… So, we could also… Have normalized one for databases, but we didn't bother.
Mostly because there is, like, success.
And all different forms of failures, or maybe partial success every once in a while.
**Trask Stalnaker (Microsoft Corporation)** 27:22 Honestly, oh, it's just too much work.
**Liudmila Molkova** 27:26 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 27:26 I mean, I… in theory, I agree that it could be nice also in database land, like, as I've been going through the Java database status codes.
And… I mean, they're so random, and all over the place.
that… I'm kind of like, well, like, not sure how useful this will be for people with, like, the value 6.
Like, what… what does that mean for, you know, Couchbase? Status code is 6? Like, okay, and, like, all these backends are going to have to… Map those to something meaningful for their users, potentially.
So… If we wanted to tackle that.
there's value there, and so I think there's a lot of value for the GenAI normalized version.
Okay.
**Liudmila Molkova** 28:28 Right, so that's… this is what I've been curious about. Do we, like, want to pursue it, or do we want to… or we don't? We'd rather not?
**Trask Stalnaker (Microsoft Corporation)** 28:41 I'm supportive of pursuing it for GenAI, given the, The analysis, the amount of, sort of.
The standard analysis that it helps the analyzers.
I guess… for… Trajectories… do… we know if they have anything, obviously, that would… Kind of similar normalization.
**Liudmila Molkova** 29:15 The… there is… it's different, because, for example, if it's a tool call, it's the tool action event kind of type, or tool-action Object, and for us, it's the… How the inference call ended.
But they should have some version of it. They definitely record some information about errors.
Just the facts of you producing a certain event means that happened.
**Trask Stalnaker (Microsoft Corporation)** 29:48 I guess the other thought is, I mean, and maybe this was one of the reasons why we… I mean, our reason we Hunted it previously.
Is that… Essentially, it doesn't… We could do it.
We could add it at any time.
Because it doesn't split the metric time series.
**Liudmila Molkova** 30:09 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 30:10 grouping.
So, if you don't have a particular motivation.
for it. Like, if you aren't particularly motivated to Pursue it, then… About it.
Isn't something that has to block Stability…
**Liudmila Molkova** 30:32 I want to pursue it, just because it's super useful.
If, for some reason, we wouldn't find a good shape for it, I'm okay.
Putting it back to the design phase and proceeding without it.
But let's try.
**Trask Stalnaker (Microsoft Corporation)** 30:53 I agree. It has extra value in the GenAI domain over the other domains.
**Aaron Abbott (Google LLC)** 31:01 So it would be okay for metrics, because it's… it doesn't increase the cardinality, it's just a subset of the raw status codes, right?
**Liudmila Molkova** 31:11 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 31:12 Yeah, it's that complicated argument where it's not just about cardinality, it's about splitting the time series.
And…
**Aaron Abbott (Google LLC)** 31:19 Yeah, yeah.
**Trask Stalnaker (Microsoft Corporation)** 31:20 Yeah, yeah, but since it's actually just a… grouping of…
**Aaron Abbott (Google LLC)** 31:26 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 31:26 Yeah.
**Aaron Abbott (Google LLC)** 31:27 each… each stream is, like, one-to-one still, it's just kind of, like, a descriptive attribute.
**Trask Stalnaker (Microsoft Corporation)** 31:31 You've just added another… yeah.
**Aaron Abbott (Google LLC)** 31:34 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 31:36 Can never explain it.
**Aaron Abbott (Google LLC)** 31:40 Yeah, I think that sounds good to me.
**Liudmila Molkova** 31:43 So let's Dan think about the naming.
And… how we want to approach it, take a look at the PR.
And… yeah, go ahead and do it.
**Dylan Russell** 31:59 Yeah, so… I… just had my AI… do this.
I think we need some sort of, like… Genai context package.
Because we now have either submitted or are going to submit a few SemConf PRs where we're saying, like, use the OTEL context to… Like, store, like, the main agent name… And… like… I think some other ones, like maybe the conversation ID and… Yeah, so I think we need… A way for different libraries to coordinate on how to use the hotel context to do that.
And you die?
**Liudmila Molkova** 32:58 I don't want them to depend on UTIO.
Because it could go in U2, right?
**Dylan Russell** 33:06 Yes.
I… I mean, that… we could do that.
But I think if people just want the keys, they just want to do this Coordination with the context.
then… Like, do we want them to have to install the whole Utiligent AI package to do that?
**Liudmila Molkova** 33:33 But, like, it's a tiny package, it doesn't have any dependencies except hotel API rate.
**Dylan Russell** 33:39 Yep.
**Aaron Abbott (Google LLC)** 33:42 Is there a chance this would be stabled more… sorry, versioned?
like, more as a stable thing, and be less likely to be revved, because I could see value for this. Like, for example, MCP SDK has native instrumentation, and they don't want to pull in Utiligent AI because So yeah, we do a major version bump every, like, I don't know, 3 to 6 months or something, but this one stays the same, so they can reference the tool call key, for example.
**Liudmila Molkova** 34:07 Which is Daunt?
Like, what if we don't? Don't major version bump, UDL. We can evolve it in… Non-breaking way.
**Dylan Russell** 34:27 Don't evolve Utiligent AI.
**Liudmila Molkova** 34:30 Like, evolve it, but in a non-breaking way.
So we make a… like, if we stabilize UTL GenAI, If we could.
Then it would be subject to the auto… Sdk, I think, policy?
Which would be… Placed one year.
support.
And our incentive to make breaking changes would be low. We can deprecate APIs, we can… if we, like, revisit completely how we design APIs, okay, worst case, we would have some… Other namespace in this library, and… but we will support the previous one for a while.
**Dylan Russell** 35:22 Are you saying that's an argument to not stabilize?
**Liudmila Molkova** 35:29 I'm saying that what you're proposing is super useful, we should have it.
For me, the question is, why do we need another artifact for it?
And… why don't we bake it into util? And normally, people don't want to take dependency on something if it's, like, if it has other… Transitive dependencies that they don't like, or it's big.
Neither is true for UTO GenAI.
**Dylan Russell** 36:01 Right.
But what's, like, the downside of a new package?
like…
**Liudmila Molkova** 36:10 The releases, version conflicts, all this stuff.
Just more machinery.
**Trask Stalnaker (Microsoft Corporation)** 36:19 I will say, from the, Java experience with the… we have a kind of instrumentation API.
That's on top of the OpenTelemetry API, kind of in a similar way to the GenAI Utils.
And… It has not been… very successful, or widely adopted. And… I… one reason, I mean, certainly for some… for native instrumentations, I think there's… less interest in taking that dependency on that, versus the OpenTelemetry API.
now… that… Doesn't necessarily… I mean, partly it's opinionated, And you wouldn't necessarily have to use that to use the… You know, just the context portion.
I don't know, I was kind of thinking in Java that this… for this package that we've been kind of discussing with the recent SEMCOM updates.
That maybe we would make it as a separate artifact, cheers.
Promote… Make it easiest as possible for native instrumentations.
to take it.
**Aaron Abbott (Google LLC)** 38:09 The context API, you mean? This kind of context wrapper thing?
**Trask Stalnaker (Microsoft Corporation)** 38:14 Yeah, whatever we call it, this kind of small thing for… allowing, communication between Instrumentations.
**Liudmila Molkova** 38:30 So I'm thinking, this is effectively the design… of… give me the… Span… by type.
In this case, it's not a Then it's an operation rate, client operation.
So give me the… Operation by… Type. This is the proxy to the spend type.
It does not… need to be GenAI specific.
It… Could as well be part of hotel Instrumentation.
Here.
And all Autel Instrumentation already need to take dependency on it to be compatible with the Python distro, right?
So it can be a part of just this package, not spec… well, this could be part of that package.
But, but, like… It could be designed in the way that you get… the operation by… Providing a spend type.
If there is the span on the context.
**Aaron Abbott (Google LLC)** 39:53 You mean, like, dynamically?
**Liudmila Molkova** 39:57 Yeah, like, in the same way as is done here, right? Just from the context.
**Aaron Abbott (Google LLC)** 40:03 So, it sounds like we might just have a… provide a… Dictionary that lets you get the opaque key by a non-opaque string.
**Liudmila Molkova** 40:17 It's not a pack, right? Because there are some things…
**Aaron Abbott (Google LLC)** 40:20 Yeah.
**Dylan Russell** 40:26 I had meant to get rid of the suppression stuff from this, because that's not, like… Officially in respect.
**Trask Stalnaker (Microsoft Corporation)** 40:33 This is doing more than I was thinking it would.
**Dylan Russell** 40:36 Yeah…
**Trask Stalnaker (Microsoft Corporation)** 40:37 Oh, I was thinking of just, like, a tiny little artifact that just… conforms to Semantic Convention.
Like, the part that we've actually… said now in Semantic Conventions that languages should provide this artifact.
**Dylan Russell** 40:56 Yes.
**Trask Stalnaker (Microsoft Corporation)** 40:56 At the same time, the GenAI Util is… at least it's nice and narrow and targeted, like, I think, versus the Java Instrumentation API.
is… broader, and so I think the messaging has been confusing on that as well, about, like, why do I use that versus just the OpenTelemetry API?
**Aaron Abbott (Google LLC)** 41:20 Yep.
**Liudmila Molkova** 41:23 But a teacher!
**Trask Stalnaker (Microsoft Corporation)** 41:27 It's…
**Dylan Russell** 41:28 Yeah.
**Aaron Abbott (Google LLC)** 41:30 Should we…
**Trask Stalnaker (Microsoft Corporation)** 41:31 Excuse me.
**Aaron Abbott (Google LLC)** 41:32 Should we consider adding a non… explicitly non-opaque version of context keys, like, back to the spec? I don't know, it seems… Seems like we're doing a lot of work to solve that problem.
**Liudmila Molkova** 41:52 I mean, probably it's a good thing.
Am I excited about driving this change?
But not…
**Aaron Abbott (Google LLC)** 42:02 Yeah.
**Liudmila Molkova** 42:03 But, like, Erin, if you feel strong about this, Let's try.
I'll create an issue in the spec, let's bring it up, let's share how painful is it that we're building Dictionary.
**Aaron Abbott (Google LLC)** 42:17 Probably.
**Liudmila Molkova** 42:17 this.
**Aaron Abbott (Google LLC)** 42:18 Yeah, I mean, I don't feel super strongly about it, but I feel like the way things with AI are going is… it's just… things break more often, and dependencies are kind of hard, and it's… it's much easier to not have dependencies when you can… you know.
have an AI review all your constants, you know what I mean? So… But yeah, yeah, we can think about it.
**Liudmila Molkova** 42:41 I mean, it could get us to the good discussion that Trask has landed us.
We need to bring to the spec was the… Get spanned by type.
Where we can, like, we can talk about the context sculpt attributes and how they don't fully work for instrumentation needs.
I'm like, we can.
We probably should have the discussion in this pack, but we probably should prepare some some… Like, the list of problems and…
**Aaron Abbott (Google LLC)** 43:12 Hmm.
**Liudmila Molkova** 43:13 Some proposal, even if it's not perfect.
**Aaron Abbott (Google LLC)** 43:16 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 43:18 I'm just thinking, like, if you implement this today in the GenAI utils, It's easier to, like, if you wanted to split it out as a separate artifact in the future, that direction is easier.
Then, once you publish an artifact, you're kind of stuck with it for life.
I was thinking, if we end up with some of this… more upstream…
**Liudmila Molkova** 44:00 I… Evan liked to, like, see… And no, they… not all of them come, but maybe some of them are already here.
I would like to talk to the native to, to library owner, Who is okay taking dependency?
On just the context, but not, okay.
**Dylan Russell** 44:21 Dude.
**Liudmila Molkova** 44:21 dependency on UTIL, and I would be super happy to solve all of their problems with UTil. So we could have this smaller version of UTL, right? We can, add extra features to it with, like, this Python additional features thing.
language-specific, but, like, at least in Python, so that we keep it small, we provide all the… like, we need to get at the stability, and then we wouldn't break it without very good reason.
So, like, if we can eliminate their concerns with UTL, I would rather have it in UTL.
And fix any problems that people see.
**Dylan Russell** 45:07 Yeah, it would be good to get feedback from other people on… how they're deciding, like, when to pick up a new dependency, like… what… Do they, like… Is it… yeah, is it just, like, they're looking at the version, or, like, do they… I don't know, would they prefer… like, the util package, it seems to me like you're trying to instrument your GenAI framework. Just, like, an opinion… opinionated way for, like, how to do that.
And it's gonna follow the semantic conventions.
Whereas this context stuff is, like, very narrowly scoped, like… You need this to… Like, set stuff and get stuff from the context, which is… to follow the spec, like, you need to use this, basically.
**Liudmila Molkova** 46:09 You can… So you still don't have to provide just the opinionated way?
For example, once, finally, the generate all the code, like, all the SAMConf wrappers.
You can use disruptors, you can use just the constants.
Or you can use Convenience API that… Rubs your operation, so you can… Pick and choose, but, like, mostly, it's just, it's… it's… Regardless, it's tiny. It should also have configuration. Do you not want to follow the configuration?
Or do you not want to follow the same completion hooks? Probably you want it all.
**Dylan Russell** 47:07 That's.
**Trask Stalnaker (Microsoft Corporation)** 47:07 point about the configuration, I mean… Just, although, I mean, there's just a long, kind of a… It's a blurry line there of where do you… separate off what's required, I guess. The only difference here is that the con… because of the opacity of the context key, like, you literally Half, like, that's the one thing you can't… Implement, reimplement yourself.
**Liudmila Molkova** 47:36 Max, you're worried about the size.
**Max Ind (Google LLC)** 47:40 I am not worried about the size, because I am not in charge of worrying about the size, and the person who is in charge of worrying about the size has signed off on having the extra size, which is, like, for ADK, it's not much, because we already depended on the OpenTelemetry GenAI semconf, so the actual utilis package is not… It's like, I think, like, in two… like, 200 or 300 kilo… kilo… bytes?
And, yeah, the bulk of the… Yeah, the bulk of the… additional… code, we already incurred that, so… so that's… that's okay. So… so we… we don't… I imagine someone would, because, like, in comparison between, like, just… Depending on hotel API, versus depending on hotel API plus the GenAI Utils package, this is like a 5X… increase in code, so I imagine someone may have an issue with that, but, like, I… I like the point that, like, once you have an artifact, you can't go back to not having the artifact, so I would probably wait until Someone, like, voices this concern.
**Liudmila Molkova** 49:05 And I was on Azure.
SDK side, we're… It was not a question of size, but the question of… there wasn't… no matter what the question is, the answer is no. Like, if you… if there is anything in the world that lets you avoid taking a dependency, you… you avoid it.
So… But if it's a plugin, like, it's not the part of the… basic distribution of a library, if it's a plugin, then size would not be a concern. Breaking changes in the library would be a huge one.
**Aaron Abbott (Google LLC)** 49:41 Yeah, I was just gonna agree, like, the vast majority of things that I hear in the main, like, hotel Python say about people having an issue is not with the size, it's mostly concerns about dependency conflicts, like, concerns about complexity.
Concerns about… Complicated toolchains with native code and stuff like that.
I think dependency conflicts is by far the biggest thing that people come in and complain about, OTLP exporters and stuff like that, or the Semicom versions being pinned and stuff like that, so… I'm kind of also in favor of… Keeping it simple, and then we can… Revisit later if we need to.
**Dylan Russell** 50:30 Cool. Okay.
So, yeah, it sounds like we're in agreement on the utiligen AI, but we still maybe need to agree on, like, the… We can just use, like, a raw string.
**Liudmila Molkova** 50:47 So, yeah.
Yo… of the usage.
**Dylan Russell** 50:59 I think I have them as raw strings.
And I think… For some reason.
**Liudmila Molkova** 51:13 Oh…
**Dylan Russell** 51:14 Yeah.
**Liudmila Molkova** 51:17 But do… do we… Do we want, like, people to… So then, this way, people manage context two times, right, through their auto context.
And for this.
**Dylan Russell** 51:38 That is put… all that with statement is just putting stuff into the content… the hotel context.
**Liudmila Molkova** 51:47 Where, like, you would write, okay, where's tracer, start span, and then you would write where's agent, invocation, root agent.
**Dylan Russell** 51:56 Right.
**Liudmila Molkova** 51:56 And those are the two times you are attaching things to the context, which is kind of inevitable.
Yeah.
**Aaron Abbott (Google LLC)** 52:04 I mean, you could collapse them if this thing returns a context, and then start span with the context, but…
**Liudmila Molkova** 52:12 Yeah.
**Aaron Abbott (Google LLC)** 52:12 Yeah.
**Liudmila Molkova** 52:13 Oh, right. Bright.
**Aaron Abbott (Google LLC)** 52:17 Or, like, the handler, especially if it's in Utiligent AI, like, the handlers can… will manage this for you, I assume, right?
**Liudmila Molkova** 52:27 Yeah.
But,
**Aaron Abbott (Google LLC)** 52:33 Sorry, Dylan, the keys… the context keys are not raw strings, it's a function, so there's agent invocation.
Like, there's gonna be a function per spend type, right?
For operation type.
**Dylan Russell** 52:52 I think it's just… It is raw strings, and it's… So I think what's been merged today is nothing to do with the operation type. It's, like, domain agent… And… There's a few others that I forget, but… And I think I just have them as, like, raw strings. That's what the key is in the context.
But I'll, all, I'll, yeah, I'll sum, I'll… Summarize what this is doing better.
But… I mean, we need to agree what the key value is, right?
And…
**Aaron Abbott (Google LLC)** 53:45 That's kind of what I'm saying, like, I like… like, this thing where it says agent… with agent invocation, there would be one for, like, an inference invocation and one for a tool call, for example, like, it's… it seems… it's kind of hidden from the user, they just use this function and they don't have to worry about context keys, right?
**Dylan Russell** 54:03 Yeah, this function will just put stuff into the context.
**Liudmila Molkova** 54:09 To be fair, I think it's… it looks like different view on the context scoped attributes, because what's it saying? That put this as the main agent name… And agent name on the context.
And… was different.
gross.
And, put the conversation ID on the context.
**Dylan Russell** 54:41 Yep.
**Liudmila Molkova** 54:42 This is different, though.
**Dylan Russell** 54:45 Yeah, yeah.
I think… That's not merged into the SemComf yet.
But we could… I think that we should do a similar thing, where it's, yeah, per… per span type.
And it's just like a… it's just a string.
That's what the context key is.
And that was.
**Liudmila Molkova** 55:14 Then…
**Dylan Russell** 55:14 Yeah.
**Liudmila Molkova** 55:17 Then, if it's a pack, A pack object behind the string.
Sorry, if… if what is stored in the context is whatever, then we cannot do enrichment. It's suppression only. So what we do in Util GenAI is suppression and enrichment.
And was… like, without… With unexpected objects.
We would not do enrichment.
**Dylan Russell** 55:51 Yeah, I think start off without enrichment.
Because I feel like it's gonna be hard, harder for people.
Unless, like, they really take a dependency on the Utiligent AI package and, like.
Update all their code to use it.
Yeah.
Old… Try to put together a better proposal than this, and we can… Discuss it again.
**Liudmila Molkova** 56:29 Thanks for looking into this.
**Neil Yashinsky** 56:31 Yeah, first drafts are underappreciated, so I think it's a great, great first start. You're being too hard on yourself, dude.
**Dylan Russell** 56:38 Okay.
**Neil Yashinsky** 56:40 In my opinion.
Thanks, everyone, gotta run myself.
**Liudmila Molkova** 56:48 Cool, so we are way over.
Let's see, what we have in terms of PRs.
We probably have a bunch of issues, the smaller ones left.
I'll… try to organize them in some way. I probably will have to skip Friday, though.
So I might prepare some agenda items, but you won't be able to join.
**Trask Stalnaker (Microsoft Corporation)** 57:19 Sounds good. I'll… Probably join, but we can definitely keep it short.
I'm sure everybody's looking forward to getting On to vacation.
**Liudmila Molkova** 57:36 Cool. Ben, thank you.
Alright, dude.
**Max Ind (Google LLC)** 57:42 And just…
