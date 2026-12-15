SIG: GenAI Semantic Conventions and Instrumentation Stability
Date: 2026-12-11
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 00:29 Ayyyy!
**Liudmila Molkova** 00:40 Hey, hey, good to see you.
**Trask Stalnaker (Microsoft Corporation)** 00:43 Yeah… Where, where geographically were you?
**Liudmila Molkova** 00:49 In Toronto.
**Trask Stalnaker (Microsoft Corporation)** 00:51 Nice.
**Liudmila Molkova** 00:52 Not too far, not too close.
I don't know if anybody else is joining.
If not, I have a hairy topic to discuss.
**Trask Stalnaker (Microsoft Corporation)** 01:09 Well, we should discuss that regardless.
**Liudmila Molkova** 01:13 Yeah.
I… even though I sent a bunch of peers, and I… more of them ready for review, I'm not 100% confident.
This was the right.
**Trask Stalnaker (Microsoft Corporation)** 01:28 Yeah, I started to look at the operation status stuff, so I was hoping that we would… that would be the topic for today.
**Liudmila Molkova** 01:38 Awesome. Cool. So let's talk about that.
Thetasys.
**Trask Stalnaker (Microsoft Corporation)** 01:48 Would you like me to share?
**Liudmila Molkova** 01:50 I can share.
I might not see you, but, hmm.
Okay, shock.
Okay.
Okay, so we have 3 different issues, related to Operation datasets. I think there are mostly, like, two important ones.
This, 5, serious, 3.
So… If we just think about inference, so this is more about inference, and we're… Do not normalize.
Finnish resins.
**Trask Stalnaker (Microsoft Corporation)** 02:45 And that's just for my knowledge, that is directly, captured from… I mean, the inference calls, that's a standard thing they send back, is a finish reason, and we just grab that.
**Liudmila Molkova** 03:02 Yeah.
And we… not that we just grab them, we… have probably some vague language, and in instrumentations, we do actually normalize, at least in Python.
Also, we used to have Finnish Reason as enum.
In models, in complex… Attributes.
But we deprecated it there to avoid duplication, and there it was an idom, and probably that's how the normalization started.
But, there is some information on what providers send.
For example, this is the… Just a regular completion.
The list goes on, and all of them are… Somewhat consistent, but… Not quite.
**Trask Stalnaker (Microsoft Corporation)** 04:05 Okay.
**Liudmila Molkova** 04:07 And these are, like, the different outcomes which are common.
So… what Felix raises… raised in 533 is that we should probably normalize, and then we should define mapping.
And then… Following the regular enums, we would say, okay, for something relatively exotic, for example… this. We would use just the custom value.
It… It is a viable approach.
But I was thinking, so look here, for example.
The one value, which is the safety content filter, or something.
For some provider, it means a lot of different things.
And… it's probably useful to… Capture this information as well.
**Trask Stalnaker (Microsoft Corporation)** 05:08 Yeah.
**Liudmila Molkova** 05:10 So I kind of want one normalized, version, because… It's good to know that things ended well, or things were refused, or things ended with stool calls, or things ended because the token limit was reached.
In somewhat predictable way.
And also, we need some… something to capture this.
**Trask Stalnaker (Microsoft Corporation)** 05:38 I'm trying to think of the analogy to, well, I guess with, like, database and HTTP, We don't have… We just capture what the status code that it comes back.
There's not, like, a grouping.
**Liudmila Molkova** 06:06 Well, yes. So, like, with… so this un… Non-normalized thing is… Let's say database status quo. There's no standard.
Well, there is, but it's not followed. It can be anything.
Things get more complicated, because In general case, 1… Output can… Return multiple messages with multiple finish reasons.
If I'm saying I want N choices.
Then each of them could have Different finish raisin.
**Trask Stalnaker (Microsoft Corporation)** 06:58 Okay, but we don't model that today. We do.
Oh, it's in the output messages, then?
It's in the part.
**Liudmila Molkova** 07:07 The finished reasons is an array.
**Trask Stalnaker (Microsoft Corporation)** 07:09 Oh, okay, thanks.
**Liudmila Molkova** 07:13 But it's… If we look into native instrumentations, I see, I think some of them still send it as a string.
And it makes total sense. It's actually… If I look into which frameworks actually return multiple choices, then… There is… legacy OpenAI chat completions. It's not what OpenAI even recommends, but it's just prevalent in self-hosting and just the compatibility layer.
And also, Ms. Rao.
all the modern APIs.
Do not… Support multiple choices.
And I think it's a good reason for us to… Designed for the single choice.
So, one of the, almost, obvious things Is that we need an attribute, which is, replacement for Finnish Reasons Array, that would be… a single Finnish reason, and it's not… Normalized.
**Trask Stalnaker (Microsoft Corporation)** 08:32 Right.
**Liudmila Molkova** 08:36 There is another… Aspect that we're… that complicates things.
The Razor Fetch Response, API, and… We do today have, attribute.
That is a response… So when you are… Getting the response, you can get.
Different statuses, right?
And it's now… it's not just the completion, the finish reason, it's also the life cycle.
**Trask Stalnaker (Microsoft Corporation)** 09:33 Right.
**Liudmila Molkova** 09:35 And… I don't remember where I landed with it.
Let's say a few…
**Trask Stalnaker (Microsoft Corporation)** 09:48 I mean, that seems very specific to… The finish… the… the fetch response span.
**Liudmila Molkova** 09:59 Yes, it is… It is specific to FetchResponse Span.
I think what I'm trying to model is that Need an attribute to… for the lifecycle, because it's useful for the sizing stuff, for agents.
as well.
is for agents, it's mostly lifecycle. It's less of a completion reason and more like, okay, I'm still working on it, or it failed as some form of limit.
And… I believe where… where I'm currently at, that there is the GenAI operations status.
that is… More of a result of the… Operation.
Let me see…
**Trask Stalnaker (Microsoft Corporation)** 11:24 Yeah, that's what I took away from… I think I looked at the first two a little bit, that you were, removing, fetch… reasons from… the invoke agent call, which made sense.
Adding operation status… Basically, replacing that… on the invoke agent with operations status.
I don't think I got farther than that, though.
So then you're saying for fetch response, for some of them, there's a lifecycle, like a enum, a lifecycle enum, which is different from operation status.
**Liudmila Molkova** 12:19 So, the TLDR for RM, so maybe I'll just… To open the notes.
the Finnish reasons, turn into GenAI.
Operation status, and… sorry, GenAI.
Response status.
It is, whatever provider returned.
**Trask Stalnaker (Microsoft Corporation)** 12:53 I see.
So that would be… Okay.
That makes sense. And so that would cover both finish reasons and the fetch response status.
**Liudmila Molkova** 13:09 Right, it can accommodate life cycle 2, and it's just whatever we got for this response.
**Trask Stalnaker (Microsoft Corporation)** 13:17 And that's already what the name is for the one on fetch response span.
**Liudmila Molkova** 13:22 Yeah.
But… this… Means, we can leave it at that.
But… I think normalization for Finnish reasons is useful.
Beyond just error.
And… We will still miss something for the agents.
**Trask Stalnaker (Microsoft Corporation)** 13:56 And, oh, Emil, yeah, go ahead, please.
**Emil (LangChain)** 14:01 Yeah, and on this topic, I was thinking.
as you showed, Liudmila, there were so many, different reasons that different providers want to have.
And this problem kind of reminds me of HTTP status codes and text behind them, right?
So, could this be split into two pieces? One that is, like a status code, and the other one being a string that is, you know, helpful, but not really That deterministic…
**Liudmila Molkova** 14:35 Yeah, so that's what I was, I'm trying for. So this is what, I'm proposing in the operations Davis.
**Trask Stalnaker (Microsoft Corporation)** 14:48 Operation status being the normalized version.
**Liudmila Molkova** 14:52 Yes, and I… there are some tricky things I want to discuss. I'm not 100% happy with this design.
But, so the values it would contain is something like completed. This is a debate, do we need it?
There's error.
There is… Some form of max tokens.
There is… The require section.
This is, for example, when Agent asks you as a human to approve something.
various…
**Trask Stalnaker (Microsoft Corporation)** 15:39 Run tools.
**Liudmila Molkova** 15:41 Yes, this is the trickiest part, actually. This is… I didn't figure it out yet.
The problem is, these two friends are somewhat the same.
And sometimes tools is used to get approval from human, and sometimes requires action is used by some providers as an indication of the tool call.
So, you can think about them as the same thing, you can think about them as two different Thanks.
And we'll need to figure it out.
What else do we have?
Right, incomplete.
I'm looking in the wrong line, but anyway, so it's there.
This is where the generation didn't finish.
Oh, wait, so this is where my mugs tokens are.
We can.
Talks about this, but… We can edit later. Doesn't matter.
Maybe there are a couple more.
But essentially, there is… this is the normalized version.
And it… supports also the Agentic cases where… You start operation, and you pull it, for example, where it's asynchronous in some way.
**Emil (LangChain)** 17:39 Oh, I see that we have in the, in the HTTP… In HTTP spans, we have response status underscore code.
And I think there might be response.status only.
So could the… could we make the codes being the norm? Like, okay, completed would be 200 completed, or 200 okay. Other codes could… could have different, similar meanings.
And leave the status text to, you know, free, to be chosen by the provider.
**Liudmila Molkova** 18:20 I think you're saying, having the… status.
cod… Normalized.
**Emil (LangChain)** 18:28 Yeah.
Yeah.
**Liudmila Molkova** 18:34 Nope.
Reason.
Original.
Or something.
**Emil (LangChain)** 18:41 Something along those lines, yes.
**Liudmila Molkova** 18:44 this could work for inference, like, the naming we can discuss. I feel like this wouldn't work for agents, so the question is… Probably the first big question.
Do we need ZRA attributes?
2 for inference, 1 for agents.
Or can we, like, leverage the same set of attributes? My hope was that we would reuse this one for agents as well.
**Emil (LangChain)** 19:14 Yeah, I… Why would one be for agents and another one for humans?
**Liudmila Molkova** 19:23 No, I mean, like… So, agents, like, if, like, blank chain doesn't return a response… well, it returns a response, but it's more like the… the in-process agent.
It does not necessarily return a response. Also, there might be no response.
Right? It can just fail.
Can be in progress.
**Emil (LangChain)** 19:50 Yeah, potentially.
**Liudmila Molkova** 19:51 it.
**Emil (LangChain)** 19:59 But I still don't get… why would, why would agents look at just one of the values, you know, at the reason or the code, and the human would look at the other one?
**Liudmila Molkova** 20:12 I'm not saying about humans, I'm saying that for Agent Execution, Agent invocation, we need to return some form of a response. One of these attributes would appear on Agent Spence.
**Emil (LangChain)** 20:23 Right.
**Liudmila Molkova** 20:24 Maybe both, but probably the normalized one, just because we might not have the recent report.
**Emil (LangChain)** 20:33 I mean, we can… you still can have a reason, like, in the HTTP world, if you're a proxy, and you get a request, you might not get a response from, you know, from the backend. You still return an HTTP code, like 502 and Bad Gateway.
Or something along those lines.
**Liudmila Molkova** 20:54 In general, Case Agent does not approximate, right? It does something on top of inference, so… In instrumentations, what we see, that agents were an exception.
For example, if there is a limit reached with… of some sorts, Or it ends with… It waits for the action or something, but essentially.
We would normally see is some status.
We don't have to use the second attribute, so I don't… Saying that, the… This… this code normalized.
I hope we can reuse it.
Between inference.
and edges. And the attribute should work for both cases.
**Emil (LangChain)** 21:49 Okay… Yeah, I don't know, I think that the separation between the numerical code and a free text that can be expanded Is, you know, on one side, we'll… as I understand it, you want to have more standardization, right? So all the different providers and different systems can, Can have, kind of, transferable… Results.
**Liudmila Molkova** 22:23 I want to have both, right? I want two attributes.
**Emil (LangChain)** 22:26 So…
**Liudmila Molkova** 22:27 Since we are pretty much agree that one of the attributes is the row value.
**Emil (LangChain)** 22:33 And…
**Liudmila Molkova** 22:34 trying to see what the other one is. What is the name, and what are the possible values?
**Emil (LangChain)** 22:42 Okay, so we already… you're saying we already have a kind of a normalized attribute, which is the, which would be the standard value?
And we were discussing just the free text, or the,
**Liudmila Molkova** 22:55 Yeah.
**Emil (LangChain)** 22:56 non-normalized, okay.
**Liudmila Molkova** 22:57 And the free text is trivial, right? So, we would… we can talk about naming, status.
**Emil (LangChain)** 23:05 That's cool.
**Liudmila Molkova** 23:05 what status.
But, like, let's say something in GenAI response namespace would be what the model is returned about.
the… What the service returned for this response?
What's the status of.
**Emil (LangChain)** 23:25 Yeah.
**Liudmila Molkova** 23:26 It's the… the current Finnish reasons, the successor of current Finnish reasons, actually.
It's not normalized.
and then… I'm… what I'm trying to design is the normalized version of it.
In addition to the raw one.
**Emil (LangChain)** 23:49 Okay.
**Trask Stalnaker (Microsoft Corporation)** 23:49 What kind of things would go into operation status on the… at the agent level?
I was trying to think of the… because the advantage, the reason to name it operation status versus some kind of keeping it under Response is…
**Liudmila Molkova** 24:15 Okay, so…
**Trask Stalnaker (Microsoft Corporation)** 24:18 Agents… also… Report… Do agent frameworks report these?
**Liudmila Molkova** 24:30 Yes, so if you, especially if you talk about the remote agents, but, like, A2A, for example, supports All of this French.
The e… local agents.
Primarily report, let's say, error, or requires action, right?
But it's mostly either OK, or it's an error.
**Trask Stalnaker (Microsoft Corporation)** 25:08 Yeah, I feel like this is… We're wanting… because Aerotype is kind of exactly… this, right? It's a low cardinality, like, normalized… status… within errors.
**Liudmila Molkova** 25:26 Yeah, this is where things get tricky.
**Trask Stalnaker (Microsoft Corporation)** 25:29 We're… we're looking now for something that is… A low cardinality, normalized version of Broader than just errors.
**Liudmila Molkova** 25:43 Yes, it's almost… so one version, of the design that they have.
Is… okay, so however this attribute is called.
What goes into it?
So… it's… to keep it minimalistic. So, option one.
Let's say, status… So, it should have something, like, in progress, because this is the remote agent's return, or incomplete.
It's… none of them is… An error. Let's put cancellation here as well, just because it's kind of in the same group.
Not errors.
Or refusal.
So you call a… you call a model, or you call an agent, and it tells you, okay, yeah, you're asking something bad, or… I'm not going to perform an operation for you. And it's a valid response, there was no exception.
The operation ended gracefully, but the response indicates that it's not what you expected, right?
**Trask Stalnaker (Microsoft Corporation)** 27:00 Is that… I'm just, is that graceful? I mean, it's expected, but I'm trying to think of, in other, domains, we might consider that still, like, an error.
Like, it didn't succeed.
Not in progress.
But the other ones, potentially.
**Liudmila Molkova** 27:26 Okay, you asked the model to return your, So, 100 tokens. It returned you 100 tokens.
content.
Or… You asked… a storage… API to download the first 100 bytes of a file. It's a stupid analogy, but… It's ambiguous whether it's interrupt… being interrupted.
by the limit.
There's a.
**Trask Stalnaker (Microsoft Corporation)** 28:03 I see. Does that… that's what incomplete means, is that it completed your request, Up to the limit.
**Liudmila Molkova** 28:12 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 28:13 Okay.
it's just letting you know that, okay, I see, it's… a completed is just so that you know whether that… okay, okay, I understand.
**Liudmila Molkova** 28:32 Yeah.
Well, it's an interesting idea to categorize refusal as An error.
**Emil (LangChain)** 28:42 So, if… if you are, you know, if you're downloading a file from a storage API or something, and you… Are kind of limited, maybe by settings or whatever, this could be interpreted as a partial content.
So you asked for something, but got only a piece of it, which is incomplete. So HTTP has the… That was a 206 partial content response.
**Liudmila Molkova** 29:11 Yeah.
**Emil (LangChain)** 29:11 Kind of much nicer.
**Liudmila Molkova** 29:13 Yeah, and it's, it's nothing there.
**Emil (LangChain)** 29:16 It's not, it starts with a 2, so… not an error.
**Liudmila Molkova** 29:22 So, in some version of the design, this operation status is essentially the… the… the different… Versions of success, or different versions of not a failure.
So it's like we… the different 200… yes, different 200 responses.
**Trask Stalnaker (Microsoft Corporation)** 29:50 And response status… I mean, it… it fits… Response status fits.
**Liudmila Molkova** 30:03 Response data spits, yeah.
**Trask Stalnaker (Microsoft Corporation)** 30:10 And so, the two… the open question… oh…
**Liudmila Molkova** 30:17 This is normal, right?
**Trask Stalnaker (Microsoft Corporation)** 30:18 Are we?
Yeah, whether we want operation status to be the normalized and response status to be the raw.
Or just have response status be the normalized?
**Liudmila Molkova** 30:28 I think the question is what the operation status is. Let me get to the tricky point, so we're… So, this is one version, one way to look at it. What it means… That the status is required whenever it's available, the operation status.
Because… If it's not an error, we drop this one.
Rambeauished.
Then… Yeah… You kind of want to set it to complete it.
Like, how do you query the operations?
That succeeded.
You can say… Suspends… We're… You can say equals now, And… This is the… give me all my successful operations. That, that…
**Trask Stalnaker (Microsoft Corporation)** 31:54 Successful, like, yeah, it's confusing, because I would say incomplete there is successful.
Requires action is successful.
**Liudmila Molkova** 32:04 Okay, give me all complete operations.
**Trask Stalnaker (Microsoft Corporation)** 32:08 for… for this specific definite… GenAI definition of completed.
**Liudmila Molkova** 32:14 Right, yes.
Or maybe you would even want to do this, because if we define completed.
Then, you need to think about possible.
Options.
So… I'm… I'm thinking…
**Emil (LangChain)** 32:46 How would you do it in the HTTP world?
**Liudmila Molkova** 32:53 The HTTP status code starts with 2, we're bigger than 200 and smaller than whatever is 300.
**Emil (LangChain)** 33:02 Okay.
**Liudmila Molkova** 33:14 This is… So what I'm trying to, answer is, do we define completed and or error?
on this attribute. If we define completed.
Then, inevitably, we end up with two of his friends.
Complicates the query.
If I don't define completed, then this… Enum looks incomplete.
**Emil (LangChain)** 33:52 Yeah, I don't… there isn't, like, just a binary choice that maps cleanly onto, you know, all the possible cases.
You can… you can call it a non-error, or non… let's say a non-critical failure, maybe?
And then it's kind of still up in the air, whether, for example, refuse, because you asked a bad question, is it an error, or is it not an error? From the perspective of the server, things are working great. It does exactly what it's designed to do. From the perspective of the client.
The client did not get what it asked for. So, how do you classify this?
On the, you know, if we just have one dimension of, is it an error or is it not an error?
**Trask Stalnaker (Microsoft Corporation)** 34:47 I think on the question of having the completed in there, if we're gonna model it If we're gonna have those other things in there.
I… Bill, I'm inclined to have completed in there, because… It's such a unique definition of the word completed.
That I feel like it needs to be… Like, defined clearly.
**Liudmila Molkova** 35:18 Okay. So then… If we are different.
Let's say we are defining completed.
We probably cannot make it required. Well, we could make this attribute required.
There, we can invent a fallback value for when it's unknown. But then, essentially.
Unless it's required. We just complicated the query.
**Trask Stalnaker (Microsoft Corporation)** 35:55 Yeah, I'm having second thoughts here.
Because if we don't name it, Mmm… It's just the default everything else, and we only have to define these other things, which are… Easier to define.
Like, right? Completed means not any of the other things.
**Liudmila Molkova** 36:23 Yeah… So…
**Trask Stalnaker (Microsoft Corporation)** 36:26 Because I could say, like, all of those other, like, incomplete… I mean, it completed it, that it gave… completed what you asked for, it's… Only incomplete from the perspective of it… you could have gotten more if you asked for more tokens.
Requires action.
from a response status, I guess maybe that's a… And this is operation status.
From a response status, nuts.
Hmm…
**Liudmila Molkova** 37:06 response to whom? So this inference call, and gracefully, it's completed, it's just that the next step for you is calling it to. But for the user who you are serving, for you.
You're not done.
But more, like, It's an interesting query to write, to say, give me all the…
**Trask Stalnaker (Microsoft Corporation)** 37:33 Yeah.
**Liudmila Molkova** 37:34 Operations attempted with a tool call were required human approval.
**Trask Stalnaker (Microsoft Corporation)** 37:39 Yeah, yeah, I like that way of looking at it. It's just… it's an interesting bucket to record.
**Liudmila Molkova** 37:48 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 37:49 I think we could… yeah, I don't have a feeling on… Including… we can… we could leave it completed out, I think.
**Liudmila Molkova** 38:01 Okay, so let's say that we are leaving completed out.
Do we need error there?
The error is fully captured by this friend.
So, like, from the completeness perspective, we don't need error.
Let's see, we don't have this, and we don't have that.
It's not the operation status anymore. It's almost like… I didn't know.
**Trask Stalnaker (Microsoft Corporation)** 38:37 Yeah, with, like, database… we do an HTTP event, I mean, we tend to… we do duplicate across the status code and the error type.
**Liudmila Molkova** 38:50 Yes, and this is meaningful for something like canceled or refusal, right? Because the refusal, you can look at it as error, you can look at it as not an error.
**Emil (LangChain)** 39:04 I think in the HTTP refusal would be, like, land there, you ask the wrong question. It's not that the server was… Had a problem. I just sent a bad request.
**Liudmila Molkova** 39:17 Yes, and then for this, we say that you can, if you know that for this 404, or 409, or other 4400 status, you can treat them as errors, or if you, like, on client side, by default. But if you know better.
you can trade them something else. So, if all your application does is checks that The service refuses to answer bad questions. For your refusal is a success.
So, our instrumentations could classify it as an error by default.
But applications should be able to override it and preserve a CATA's refusal, but it was not an error.
See, that's why we need to… Capture the error type separately from the status.
**Trask Stalnaker (Microsoft Corporation)** 40:16 And, why… Not how… okay, but we want… On the inference cause.
We want these. I'm trying to… I'm, there's so many statuses.
Do we… Just double checking, why do we want… to both Why do we want a normalized status?
on the… respond… It's on the inference cause… I mean, do we… Is this kind of like a growing list versus if… I mean, we could have Boolean flags… for… Like, this was an incomplete response…
**Liudmila Molkova** 41:26 Think of… We are inventing, using Emil's analogy, buckets for lock in HTTP status codes.
**Trask Stalnaker (Microsoft Corporation)** 41:44 Okay.
**Liudmila Molkova** 41:45 So…
**Trask Stalnaker (Microsoft Corporation)** 41:46 And so we… And I do like… I like GenAI response status.
For that bucket.
We could consider operation… naming it operation later, but for now, I like the, at least initially, thinking, because it matches The other domains well.
And so, the only question is… I mean, the question there is… You… we still want to record the original, the full.
**Liudmila Molkova** 42:18 Okay.
**Trask Stalnaker (Microsoft Corporation)** 42:22 Which kind of points to Emil's, like.
status.code and status.reason, or status.description, or…
**Liudmila Molkova** 42:43 Okay, so then, in… The sense we would map this?
Do they… It's like HTTP status code.
This is, whatever.
Brock.
**Trask Stalnaker (Microsoft Corporation)** 43:02 Yeah, not… We wouldn't put that on the metric.
**Liudmila Molkova** 43:07 Why, why wouldn't we?
**Trask Stalnaker (Microsoft Corporation)** 43:09 Cardinality…
**Liudmila Molkova** 43:12 The cardinality is low.
**Trask Stalnaker (Microsoft Corporation)** 43:15 Oh, okay.
**Liudmila Molkova** 43:16 We know up front that they are… there is a very limited set, maybe. Okay. Thank you.
Those parts.
**Trask Stalnaker (Microsoft Corporation)** 43:24 So it's… So it's not really, like, dis… I guess what I was thinking of description as meaning It's more like code and subcode.
**Liudmila Molkova** 43:38 Yeah, subcode, sub-status, maybe, yeah, okay.
Okay.
And then, in this version of the world, we put All here, success and non-success.
So, it is… Buckets… Oof.
Successful… warnings… Errors.
Why can't an HTTP?
**Trask Stalnaker (Microsoft Corporation)** 44:24 Yeah.
**Liudmila Molkova** 44:26 Okay.
**Trask Stalnaker (Microsoft Corporation)** 44:29 I just… I feel like going this route with the response will at least initially be easier to… Understand… Maybe once we… get that mental model for this, then if we find… I mean, we could still pursue the generalized operation.
But at least initially, it's easier for me to… Think about, and… The response… Status code… I think operation. Okay. Yeah.
No, no, go ahead.
**Liudmila Molkova** 45:17 So, I was thinking we're over time, and maybe the next step would be, I will draft these PRs, and then I will send another one that does just this, and just for inference.
And we'll see if I like it.
**Trask Stalnaker (Microsoft Corporation)** 45:35 Yeah.
That seems easier for… I think I could… I think I can digest that.
**Liudmila Molkova** 45:44 Yeah.
Cool.
So, let me… Cool.
Thanks a lot for… Talking this through with me. It's…
**Trask Stalnaker (Microsoft Corporation)** 46:14 Yeah.
Thanks for… Going at it.
Cool.
Alright.
**Liudmila Molkova** 46:24 Nope.
Good to see y'all.
Yep. See you next time.
**Trask Stalnaker (Microsoft Corporation)** 46:29 Commenting.
**Emil (LangChain)** 46:29 Thank you, Ann. Bye-bye.
