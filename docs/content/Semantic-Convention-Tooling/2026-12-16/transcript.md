SIG: Semantic Convention Tooling
Date: 2026-12-16
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Kalaivani Patel (Google LLC)** 00:12 Josh.
Oh, just finding a waiting room here.
**Josh Suereth (Google LLC)** 00:36 Can you talk? I don't know if I can hear you.
I think my audio was off.
**Kalaivani Patel (Google LLC)** 00:42 Oh… Okay.
**Josh Suereth (Google LLC)** 00:44 Now it's working. Now it's working.
**Kalaivani Patel (Google LLC)** 00:46 Okay.
**Josh Suereth (Google LLC)** 00:47 Sorry about that.
I was like, I think you're talking, and I can't hear anything. That's on me. That was, yeah.
**Kalaivani Patel (Google LLC)** 00:55 Yeah, I was just saying that I was finding a meeting room.
**Josh Suereth (Google LLC)** 00:59 Oh yeah, no worries, no worries. What's today? Date?
Okay Alright.
I feel like we reviewed these. I'm gonna ping the chat to see if anyone else is coming.
**Kalaivani Patel (Google LLC)** 01:52 This would be the last, like, for, this year for Weber as well, right?
**Josh Suereth (Google LLC)** 01:57 Yep, this week is the last, call for all SIGs in OTEL.
And then we're taking a little break.
Alright.
Reminds me…
**Liudmila Molkova** 02:21 Hi, folks.
**Josh Suereth (Google LLC)** 02:22 Yay!
**Liudmila Molkova** 02:25 Sorry for being late, and sorry, I'll be right back.
**Josh Suereth (Google LLC)** 02:29 No worries, no worries.
**Liudmila Molkova** 03:05 Sorry, I'm back.
So I decided to… Mmm, gee.
what we need to call V2RC, And this is what we need.
but most of them are… Simple.
So this is the… The… the most trivial one.
R…
**Josh Suereth (Google LLC)** 03:48 I think I already merged that one, by the way, the first one here.
**Liudmila Molkova** 03:51 Oh, awesome.
**Josh Suereth (Google LLC)** 03:53 This one I think I approved, but let me take a look.
Oh, it's approved and merged, second one.
**Liudmila Molkova** 04:01 Okay.
**Josh Suereth (Google LLC)** 04:03 The third one… because, again, you know, I wake up slightly before you.
Third one is approved, but not merged. So that's this one here.
**Liudmila Molkova** 04:14 Okay.
**Josh Suereth (Google LLC)** 04:16 This is Weaver.
**Liudmila Molkova** 04:17 I imagine you have some comments.
Yeah.
**Josh Suereth (Google LLC)** 04:21 I actually didn't have comments on this one, I think this is fine.
It was just, resolve… I didn't click the resolve conflicts button.
**Liudmila Molkova** 04:29 Cool, so then I'll merge it, I'll send, because it… it's needed to… Fixed downstream checks in… some conf… GenAI, I think? So I'll send the PR there, and it will go away. The problem will go away.
**Josh Suereth (Google LLC)** 04:48 Okay.
Some kind of PR that updates the new Weaver packages, yep.
So the blockers were validate nested refinements on base signal.
**Liudmila Molkova** 05:01 So we talked that… We were going to not allow to refine refinements.
But since we already allow, and since people do, and since it's inevitable.
We're discussed that maybe we should, but do it in the right way, because what happens today Is… in mixed registries is something crazy?
Yep. And… what I've tried here is to essentially validate that it refines the right thing.
but… it discovered an interesting problem that we should discuss separately, and I think it's a blocker to stability, but it's a behavioral change we can… I think we can call RC without it.
**Josh Suereth (Google LLC)** 05:54 Okay.
**Liudmila Molkova** 05:56 But the interesting problem is, imagine you have refi… RPC span and SEMConf.
and… Ingen AI… We refine it for MCP, And… in my company, in my… Leaf Registry, that is, two-level Up.
from Semconf.
I do not have… I do not know about RPC Span. It does not exist.
So the refinement is fine, But RPC Span does not exist. Neither do exist.
common attributes.
And… I don't… I'm not worried about people accidentally already finding them. I'm worried about people finding out that they're not available, and just defining them, because they think it's the right thing to do.
Or agents writing custom stuff, because they know that that attribute should exist.
So, I think with this, we will end up With a lot of collisions, and this is… we shouldn't allow this.
But the only way to not allow this… well, there are two ways, and one we don't like is to include everything in… Upstream, sorry.
Inc.
Bake in all the dependencies into the registry itself.
The other way is… It's only important when you, like, publish, or when you work with definition schemas, when you check.
When you generate stuff for a definition schema, and we would, there, require our dependencies to be accessible, and we would resolve the tree for them.
**Josh Suereth (Google LLC)** 07:55 So, like, this would be, like, in, Weaver Forge, you would have access to every dependency, and we'd resolve all of them. And then when you do, like, attribute conflicts or whatever, you could say, hey, did you define an attribute that's actually in your upstream dependency?
That wasn't re-exposed through the import path.
**Liudmila Molkova** 08:14 Right. And how it affects refinements is that I cannot introduce the RPC span.
In my registry that would be used as the base for my dependency, because it declares it to be.
**Josh Suereth (Google LLC)** 08:34 Did we allow that today? Yeah. Oh, okay.
No, that's… that's… this is a good one.
I think that proposal makes sense. I'm also wondering… Do we have to rethink our naming shadowing capabilities for dependencies?
**Liudmila Molkova** 08:54 Naming shadowing?
**Josh Suereth (Google LLC)** 08:56 Yeah, so shadowing is when I have, like, That's the term used when I say, like, you know, there's a var x equals 5, and then inside of a function, I say var x equals 5, and it's ambiguous which one's which.
It's… it's called a name shadow, yeah.
**Liudmila Molkova** 09:16 Oh, so… We would allow the conflict, but we would resolve to the… highest.
**Josh Suereth (Google LLC)** 09:25 Yeah, like, we could… we could say that it's actually legitimate for you to do this, and we will consider, and we will allow name shadowing.
But… but you can never, like, resolve this name from over here, kind of a thing, you know? Like, we always make sure the resolution's correct. That's, like… what advanced languages do to be less restrictive, but I… start with being restrictive, and then alleviate some restrictions later. We can't do the opposite.
**Liudmila Molkova** 09:56 Yeah.
I… We would need to figure out how to do this. Maybe they should be namespaced, like… One way we can think about it, that's everything is namespaced by the schema… Family.
**Josh Suereth (Google LLC)** 10:14 Did you see… proposal from Laurent from, like, 3 years ago. I guess it was 2 years ago now. That is what he was originally proposing. So, like, you have, every, every reference we have, there's, like, the short name and the long name.
Long name would be, like, schemaFamily.signaltype.signalName, right?
**Liudmila Molkova** 10:36 Yeah, but then it would need to go over OTLP.
Because how do you mix in one span your local attributes and your global ones?
**Josh Suereth (Google LLC)** 10:49 Does it… why would I just have to go over OTLP?
**Liudmila Molkova** 10:54 Because, like.
I would need to stamp.
A set of attributes on my SPM, right?
**Josh Suereth (Google LLC)** 11:09 No, no, your spin is… always part of some HTTPSMCOM URL, right?
So all the resolution happens on the… on the schema.
Before it hits over.
**Liudmila Molkova** 11:22 I see. So then, if the HTTP request method is already found in that registry.
Then it's read from that registry first.
**Josh Suereth (Google LLC)** 11:32 Yeah.
**Liudmila Molkova** 11:36 Yeah, we can allow this, right? But yeah, I agree, we can do this later.
And, like, it should not… it should probably not be a default, it should be expressed in some explicit way.
**Josh Suereth (Google LLC)** 11:48 We… yeah, I feel like the safe thing to do here is to disallow it. Like, don't allow conflicts.
And then, when users complain, because I think they will eventually, we can figure out at that point in time how to loosen the restriction safely.
But we can't go the opposite way. We can't go from having a very loose Rules, and then tighten it up, so… I think I'm… Oh, Jeremy's here. Jeremy, do you do anything crazy like this?
**Jeremy Blythe** 12:23 I'm trying to make sense of it. No, we don't… 2… Refine.
or change things.
The only thing we do is just we add things into the same namespaces that already exist.
So we kind of are, like.
Yeah, we do… we kind of go out of our way not to adjust things that are in the… that are in the libraries that we're dependent on.
Excuse me.
Just because they're… There'd be dragons.
**Liudmila Molkova** 13:08 I think there is a case where you would do this if you want.
Something to be stable for you, but upstream is not stable.
And you want to say, okay, I don't care what's upstream, this is my definition of that.
**Josh Suereth (Google LLC)** 13:24 And I think that's gonna be somewhat frequent, with, like, the collector.
**Jeremy Blythe** 13:29 Well, I'll say the other thing that we do is we pretty much ignore The stability altogether.
we just take what's there. Development, whatever, right? And then if it changes under us, we just will do… we'll… Deploy the software again.
We'll change what we need to change. We don't tend to have, like, dashboards either that are very fixed to anything, really.
But if… if they need to change, then… then they just change. So we're just always rolling forwards.
And so the stability stuff tends to be… Somewhat irrelevant.
This probably sounds wild.
**Liudmila Molkova** 14:21 No, it's just you control your dashboards, right? If you send telemetry for somebody else to consume.
**Jeremy Blythe** 14:26 Oh, exactly.
**Liudmila Molkova** 14:27 free.
**Jeremy Blythe** 14:28 Oh, exactly, yes. You're a very privileged position that you've… you control both the input and the use of the output. It's like, you can just keep… yeah, you don't have to have fewer worries like that.
I think, though, is there a side effect of this?
We would have full access to the Full dependency tree.
absolutely everything all the way down, because I think at the moment.
I know we did some stuff.
Sorry, I've been away from this for a little bit, but I think, like, we did some stuff where in the materialized output, you could see the dependents, but provided that they were available.
to you. So if they were not in the… So if you're just going to a packaged… So if your dependency is something that's packaged, that's been packaged.
It's already sort of been filtered out on the way to you, so you don't have that full library available, even in your materialized view.
And so there's a suggestion here that actually you would have that dependent in its entirety all the way down the tree.
Even when it's been packaged all the way down.
**Liudmila Molkova** 15:54 Yeah, and I don't know if we actually need the access and materialized schema.
But we needed to resolve, like, this multi-layered hierarchies where… groups, or to prevent collisions, so we need it for checking, for sure, and for resolution process. Do we need to show it all? Not sure, but yeah, we need access to everything.
**Jeremy Blythe** 16:23 It is one of the things that's annoying, and that has… led me to do things like the MCP thing I did recently, where you could load in another registry. The reason that I did that is because Once you're looking at it, if you load into your MCP a thing that's packaged.
then I can't go and find out something that's, like, in the dependent, but that I didn't load.
Right?
So then I want to be able… because… I might be… often what we're doing with MCP is, you know, Claude is writing a bunch of code, and it's referring to libraries so that it picks the right.
**Josh Suereth (Google LLC)** 17:03 Damn.
**Jeremy Blythe** 17:03 the right metric and the right attributes and so on. And so I really just want to give it, like, yeah, we're happy to pull from this whole library of… registries.
Right? Go at it, you know, go find the right one, and it's awesome at doing that.
But if you just load it up with the thing that you've, like.
prepackaged, you're missing out on all of that stuff. So then I added load registry, so it will then go, oh, I've exhausted looking through the company registry, now I'll go and look at the entirety of the hotel registry, and see if the right thing is in there.
So it has to go through this loading different registries, whereas we would be able to avoid that, because all of that information would be available just from, like.
At the point of, like, this is the company registry.
And all of those other libraries are available as sort of part of it.
**Liudmila Molkova** 17:55 Yeah, so all… for all the, like, development time activities, you probably want to be able to load it, maybe lazily, maybe not right away, but you should be able to load it.
**Jeremy Blythe** 18:07 Yeah, exactly, that… and I think that there's a lot of power in that dev time.
That you get from all of this stuff. And, One of the things I want to get back to, if I ever get time back.
I think I will, I think I will. Is the search, the MCP, the search.
And I think in the UI, it'd be really nice now, now that we're kind of getting this dependency stuff all resolved, it'd be really nice to have, like, a visualization of your dependencies in the UI, so you could load up a thing and see, oh, these things… as that tree is getting more complicated, you sort of want to be able to visualize that in some way as well in the UI.
But anyway, yeah, so I think… I think maybe the side effect of this is quite… Whether it's, like, sort of all embedded, or it's… You know, it's a side effect that these things are more easily available.
I think you said, like, they all, like, they're kind of… it means everything must be published for it to be allowed to be a dependent or something.
**Liudmila Molkova** 19:14 Published, or you can find the location and override it.
**Jeremy Blythe** 19:18 Yeah.
Yeah, I guess, like, when you're writing code, you know, you've got the full library available to you, but you're just pulling out a few functions.
So your code… if you're only able to look as far as your code, you're going to see you know, the functions that you've used from that library, but you know that whole library is there, available for you behind the scenes, and I can go and, like, pull in another function from it if I want.
Thank God.
**Liudmila Molkova** 19:46 sources.
**Jeremy Blythe** 19:48 Yeah.
**Liudmila Molkova** 19:53 Okay, so it sounds like… It is a viable approach. There probably is a lot of interesting questions of, do we fail if we cannot resolve?
and so on. We'll probably figure it out.
If you will, can we maybe… Do you folks think we can… I kind of want to call the schemas RC.
And I want to remove the stupid warning that the P2 format is unstable.
Do you folks think we can call it RC and then solve this? Because it has very… it's not… it's not the format, it's the behavior, and between RC and stable, we can work on this.
**Josh Suereth (Google LLC)** 20:41 I'm fine with that, personally. Yeah, because we're not changing the actual how you define things, or what you consume, it's just, like, what's allowed. Like, we're not going to be adding this doesn't add, necessarily, I think, features inside of it, so I think it can be resolved between RC and Stable.
**Liudmila Molkova** 21:00 Okay, so then, there are a couple other things that we can put in the same bucket. I… they are way less problematic than this one.
but, other than that, Yeah, we have the refinements.
They should work without this.
when I… want to have access to the RPCS pad.
under… something refined.
under me.
I would need to take a dependency on the base sumconf explicitly, otherwise it's not accessible.
But it also would be not breaking to stop requiring this dependency.
This would, Make the first one.
Work nice.
the… There are 3R… Easier.
R… So, the rev group… reference is a signal, it's just a simple change. We… used to… for V2 native Pass, what we used to do, we used to search for… Anything?
When I'm referencing a group, if anything matches, I'm using it as a group.
So now we're only searching for Groups?
And… We also, just for the sake of better error, we are saying, oh, it's actually not a group, but it's a span, for example, so don't reference it.
Give me a second.
on.
**Josh Suereth (Google LLC)** 23:04 So, this one here, by the way, do we have concerns about… What it means to refine a refinement.
You know, like… Good.
**Liudmila Molkova** 23:20 We talked with you, and I think I like your point that it means that you refine An original signal.
But you take into account The… your immediate parent.
So you cannot change what original signal required?
And you… So, essentially, what this PR does, it validates it against the base signal.
**Josh Suereth (Google LLC)** 23:54 Oh, oh, oh, you're doing both validations. Okay, okay, okay, okay. I read it as you're only doing base signal, but you're doing a validation against the signal and the base signal. Okay, got it.
**Liudmila Molkova** 24:05 I'm… I'm taking everything from the… Intermediate refinement.
Applying the result. Oh, do you want to validate against the base refinement?
**Josh Suereth (Google LLC)** 24:17 Yeah, well, no, that's what, that's what you said. So you have base, you have mid, you have leaf, but this is what I was kind of asking about. So, like, if leaf unrefs something.
And mid makes a required signal, right?
You're validating against the base, where you're saying, okay, this is allowed because base doesn't require it.
**Liudmila Molkova** 24:36 Right.
**Josh Suereth (Google LLC)** 24:37 Is… is this, That's… this is kind of the crux of the question.
Should this be allowed when you refine a refinement?
Or are you really refining the bass signal similar to mid?
but not the same, right? Because you're taking a different direction.
This gets into polymorphism and kind of almost set theory, but it's basically, like, if refining means anywhere where I saw A, I can replace it with B.
That's, like, what polymorphism subclassing is, right? So, where I see A, I can replace it with B.
This particular change here means that is actually not true.
So that refinement is no longer, like, a subclassing or subsetting relationship.
**Liudmila Molkova** 25:36 Yeah… I'm thinking from the telemetry perspective.
We… Let's say we have a means to discriminate refinements, so what we actually would need to do at some point through a schema to have a way to say, okay, that specific refinement, maybe there is attribute with certain value, or presence of certain attribute.
when we… say that… there is… RPC, MCP, and my version of MCP is Penn.
At this point, does it matter that there was MCP in the middle?
**Josh Suereth (Google LLC)** 26:24 Yeah, I actually would argue, so I think my original argument here still holds. This is just that I want to confirm my understanding here, right? So, just… just for context, we… and we need to make sure people understand this. Refinement is not subclassy. At all.
Because this is what breaks subclassing. What refinement is, you are only ever a subclass of base. So, we always validate against base, that's the only thing that you can actually do, conformance testing to effectively.
Right? Because you're… the base is what the database sees, and what you can validate, and the level of granularity you have. But you are never replacing, like, leaf with mid, you're always replacing leaf to base, right? Where you're treating all leaves as base.
**Liudmila Molkova** 27:17 Yeah, we are flattening now, Talmud.
As if they were… didn't exist.
**Josh Suereth (Google LLC)** 27:23 Right, right. So, like, in terms of programming language theory, you would not have… a class called base, and then a class called mid that extends base, a class called leaf that extends base. What really this is, is there might be a class called mid that extends base, but then the class leaf actually only extends base. It does not… like, it… that's the relationship we have here.
**Liudmila Molkova** 27:46 Yeah, so what does it mean, even mean to refine a refinement?
**Josh Suereth (Google LLC)** 27:51 That gets into… yeah, that's the problem we have here, is we said, oh, we need to refine refinements.
But the reason I didn't want to refine refinements is I didn't want to have to answer all these questions, because I don't think we have a good answer to all of them.
In this case, I think we're using it as a convenience feature, right? This is just a convenience feature to, define things somewhat, like, like define a group We're refining a base signal to make it easier to use, and then when we refine it again, we're just using the middle… As kind of a, syntax trick, right?
We're not actually… it's not actually a model.
That we're using.
**Liudmila Molkova** 28:35 Yeah, but what you're also saying, that It is a convenience feature, but also it uses the mechanism that makes it look like inheritance.
**Josh Suereth (Google LLC)** 28:48 Yes.
**Liudmila Molkova** 28:53 So, maybe we should be back to not allowing to refine refinements.
Because… we… I don't know if it's the right way to abuse graph, and put ID.
refinement ID into REF.
**Josh Suereth (Google LLC)** 29:16 Yeah, and I think it does come into, like, V1 just allowed us to do all this stuff.
Because V1 didn't have any notion of refinement, it just had extension. And it was… kind of inheritance extension everywhere, but we found out in practice that's not kind of what we want, because, in V1, we actually didn't enforce any rules around extension. You could just do whatever the hell you wanted. You could extend in breaking ways, and you had to use, The only way we'd catch that is with Rego.
Right?
**Liudmila Molkova** 29:49 Yeah.
**Josh Suereth (Google LLC)** 29:49 So when we started adding, like, actual semantics to what it meant.
We broke V1 effectively in practice.
But all this stuff is still allowed because, again, in our V1 Rego policies, we are… this is what we're doing. We're always checking refinements only against the base signal definition. We're never actually checking them otherwise.
So this is… this is manifesting what we do today with V1, but the question I would have is, like, is this actually… The behavior we want.
**Jeremy Blythe** 30:24 I was just wondering if… The, sort of, the perceived need to refine refinements is coming from the fact that you don't have access to those dependencies we just discussed.
So you're only seeing mid, and you're not seeing bass.
Right.
**Liudmila Molkova** 30:42 No, unfortunately no. So, one good example is… Let's say there is a database, right? And database span… Is a thing.
And then there is a SQL database.
pen refinement. It narrows down the original.
DB span definition.
But then there is a MySQL, span, and there is a Java implementation of MySQL client.
And this is effectively a hierarchy.
But then… to Josh's point, if it's a hierarchy, then… It should be expressible as a hierarchy. MySQL span cannot break MySQL refinement.
contracts.
And then, if we want to discriminate refinement, We're one discriminator.
on my SQL.
PAN, and by SQL Java implementation.
To be expressible independently, so you can.
**Josh Suereth (Google LLC)** 32:04 I know. Yeah, this is where… so, at one point in time, right, we said that the base signal is the OTLP layer.
And that shows up in OTLP layer, and refinements are code generation only.
**Liudmila Molkova** 32:23 Yes, but, right? So you want to render MySQL spend in special ways, so you want to know when it's MySQL spend.
**Josh Suereth (Google LLC)** 32:34 Yeah, I see… you're saying, like, refinements actually need to show up in OTLP in some fashion.
And that's why you had the discriminator idea back in the day.
**Liudmila Molkova** 32:43 Yeah.
So, like, a seal matcher saying, okay, this attribute a full step.
**Josh Suereth (Google LLC)** 32:51 Yeah.
Because then you have a discriminator, to treat it as a, like, one of possible things, yeah. Okay.
I think… I think this gets into, The refinement model probably needs a little bit of love.
Just generally.
**Liudmila Molkova** 33:09 There are… yeah.
Since it needs more love.
And since we can… Live without it.
Park… this.
I'll return back to not allowing refinements in the first release. We can add it as a feature later.
And this will make our life a little bit easier, but I still think that even if we do refinement of refinements after stability, we should still, do the conflict resolution.
with… deep transitive dependencies right now. I mean, after RC, before stability.
**Josh Suereth (Google LLC)** 34:00 Yep.
Yeah, we might want to do the deep, like, for what… for what Jeremy was saying, we might want to do that in the, like, now, too, but I… I do think, Jeremy, like, the, Loading schemas dynamically is something we should have in… MCP, and and live check and all that, where I get… I get a URL, and I have the ability to look it up, because I haven't seen it yet. Like, we shouldn't require everything to be pulled ahead of time.
**Jeremy Blythe** 34:35 No, no, I agree, I just…
**Josh Suereth (Google LLC)** 34:36 Yeah.
**Jeremy Blythe** 34:37 It's just a… I guess I was telling the story of how it came about.
**Josh Suereth (Google LLC)** 34:43 Yeah, yeah, yeah, yeah, gotcha.
Okay.
What's… this is our agenda.
So… Failman Ref Group references a signal. I thought I approved this, or is this a new one?
**Liudmila Molkova** 35:00 It did? Oh, if you did in the last, like, 10 hours, then I probably haven't seen it.
**Josh Suereth (Google LLC)** 35:06 I did not. Okay, this is a… This is a different PR than I remember reviewing for Ref Group. Okay.
Huh.
Oh, the previous one was warning, you're now rejecting.
**Liudmila Molkova** 35:20 Oh, yes, you did the warning, because…
**Josh Suereth (Google LLC)** 35:23 Yes, true.
**Liudmila Molkova** 35:23 GenAI had this, and we fixed it in GenAI, and there is no problem now to actually make it an error.
Ken.
**Josh Suereth (Google LLC)** 35:33 Got it, okay, yeah, it was… that was the… okay.
Cool. So we'll look at that one. What else do we have here? Support scheme URL that points to a manifest.
**Liudmila Molkova** 35:43 So, it's ridiculous. We released NewsomeconConf, and it actually publishes the V2 schema.
**Josh Suereth (Google LLC)** 35:51 Oh, nice, yeah.
**Liudmila Molkova** 35:52 Nobody can consume it, because we expect this URL to point to an archive.
We don't support Manifest.
**Josh Suereth (Google LLC)** 36:02 I… what?
**Liudmila Molkova** 36:04 Yes!
**Josh Suereth (Google LLC)** 36:07 Oh my god, okay.
I really thought we'd… okay. What was the fix? Where do we have the problem?
**Liudmila Molkova** 36:17 Because we expected it to be an archive.
And now we don't.
**Josh Suereth (Google LLC)** 36:24 Oh, this is where we didn't… I see, we were forcing it to be an archive, huh?
**Liudmila Molkova** 36:31 Yeah.
**Josh Suereth (Google LLC)** 36:33 Right here. Yeah.
Holy crap. Alright.
I… Oh, anything with HTTP was an archive, and I only tested with local files.
Oh, God, okay, yeah, cool. Awesome. I was like, how did we make this mistake? This is… this is good.
Alright, let me approve that one, because that's kind of mandatory.
**Liudmila Molkova** 37:04 I was like, oh, let me try to consume it in some kind of Gen AI.
And like… What can go wrong?
**Josh Suereth (Google LLC)** 37:14 Apparently everything, yeah, okay.
**Liudmila Molkova** 37:17 Yeah.
**Josh Suereth (Google LLC)** 37:18 Wow. Alright, cool. What else, unblocks V2RC?
**Liudmila Molkova** 37:23 Wait, there is the signal requirement level.
So…
**Josh Suereth (Google LLC)** 37:28 Oh, here, this one.
**Liudmila Molkova** 37:30 2014. We are in the years now.
We will reach 2026.
2027 faster than, yeah.
So… yeah.
**Josh Suereth (Google LLC)** 37:43 This… so this is a breaking change, right?
**Liudmila Molkova** 37:46 This is a breaking change, but what I'm doing is I'm just ignoring it. It allowed… allowed to exist.
But it does not… That's true.
do anything. It's not propagated, it's not in the results schema.
The templates we have are fortunately… Lenient, they allow… they have a fallback.
For a missing requirement level.
there is some… there are some downstream checks that would fail, and the Weaver Packages PR that you approved, that they will merge.
Wow.
fix most of it. So this, together, was the Weaver packages update. It should… Make downstream check happy.
**Josh Suereth (Google LLC)** 38:38 Okay, where'd you put ignore? Oh, it's in V2 mod, I guess.
What is ignored?
**Liudmila Molkova** 38:46 There is, it's from the JSON schema perspective, it's deprecated, and it's nullable, and it's optional.
**Josh Suereth (Google LLC)** 38:55 Okay.
I'm just kidding.
**Liudmila Molkova** 38:57 Tourist.
**Josh Suereth (Google LLC)** 38:57 Where it… where it got defined.
Huh.
Or did it already exist?
May have already existed.
**Liudmila Molkova** 39:09 Sorry, I forgot, I don't remember how I did it.
**Josh Suereth (Google LLC)** 39:12 Oh, that's cool, that's cool. Awesome.
Yeah, this, this seems fine to me. Everything becomes optional, all the tests pass, right?
**Liudmila Molkova** 39:24 And the town…
**Josh Suereth (Google LLC)** 39:26 Removed it from everything, yeah.
**Liudmila Molkova** 39:28 Oh, because we now… I didn't have to remove it, but remember, we… we… Issue the warning if you didn't provide requirements level. No issue a warning that you provided requirements level.
You can never be right, no matter what you do.
**Josh Suereth (Google LLC)** 39:51 Well, after this release, we'll have a… we have a way forward. Okay.
Cool.
**Liudmila Molkova** 39:58 Oh, yeah, see, skip serializing client 66, you found it.
**Josh Suereth (Google LLC)** 40:02 Yeah, yeah, yeah, I was looking at this. I was just figuring out… I was trying to figure out where this came from, I don't remember this one.
**Liudmila Molkova** 40:10 Oh, I see.
**Josh Suereth (Google LLC)** 40:11 right?
**Liudmila Molkova** 40:11 I see, yeah.
**Josh Suereth (Google LLC)** 40:14 But it looks like it actually existed already, so… Cool?
Alright, so that's the next one to get through. I think I will probably approve that shortly. And then, is this the last bit here?
**Liudmila Molkova** 40:30 Yeah, so once we get all this resolved.
This is the celebration PR. It marks the document as release candidate. It removes the unstable file format.
Warning.
And… yeah.
**Josh Suereth (Google LLC)** 40:50 Nice.
**Liudmila Molkova** 40:50 We can keep unstable file format warning till stability, though.
Because, like, It's still unstable.
**Josh Suereth (Google LLC)** 41:01 Yeah.
Am I sharing the right tab?
No.
I never clicked on it, sorry, this one here.
Nice! So it has the checklist and everything. So, we want to try to get this done and cut a release probably next week, right?
**Liudmila Molkova** 41:23 Yeah. For this weekend.
**Josh Suereth (Google LLC)** 41:24 We get it all in, yeah.
**Liudmila Molkova** 41:27 Yeah, so let's try. Let's see how far we can go. There is no meeting.
next week, because all OpenTelemetry Meetings next week's week are canceled.
But, like, if we need to coordinate, if we are still around.
Who's it going to still be around? Are there people alive next week?
**Josh Suereth (Google LLC)** 41:48 I will still be able to do open source activity next week. I am not going to be actually working, but, like, open telemetry things I'm fine to do, because those are not as, you know, tiring or burning out as work… regular work things.
But yeah, so I'll be available on, like, Slack and stuff, and I'll probably be doing, like, dorking around with my own hobby projects, and so I'm happy to cut Weaver releases and stuff.
Personally.
**Liudmila Molkova** 42:18 Okay.
Cool.
So, I'll… Work on the refinements.
And it seems to be the biggest blocker, and by disallowing them, it should be easy to review, and… Let's try to finish it this week. We still have time to cut the release next week.
**Josh Suereth (Google LLC)** 42:45 Yeah, that's awesome. I, for context, by the way, with the security things I was trying to get out quickly.
I did make a few updates.
to one of my PRs. This one is awkward as hell.
Cause I, I need to go rethink how we want to fix this, that will work.
But that's… there's an infinite loop of death within dents that, you know, we'll figure out.
This is the one that I think is actually somewhat important.
to kind of figure out. It turns out that we aren't confining generated output to a particular directory.
from templates.
So, if somebody… if you use Weaver packages, right, and pull in a template thing, and it… like, write data into Etsy password.
We will just write there.
So… This is an attempt to try to actually say, okay.
as part of our security boundary for Weaver, we would only allow you to write as long as the path is inside of your template output path in some fashion, like when you call Weaver.
But it… I… it looks like it's gonna be a breaking change.
So, I wanted to check, like, with, with Jeremy, Ludmila, KV, like, do you… are you aware of anyone using Weaver?
That is, like, using sim links to write to direct Outside of the bounds of where they specify the target output should go.
**Jeremy Blythe** 44:32 We certainly don't.
**Josh Suereth (Google LLC)** 44:35 Okay.
Can… is there any legitimate use case to that, outside of somebody doing something nefarious?
**Liudmila Molkova** 44:49 They can probably still do it, just with a little bit more configured.
**Josh Suereth (Google LLC)** 44:55 Probably, yeah. They'd have to spec… like, what we'd require them to do is they would have to specify, like, slash as their output directory, and then they can write to Etsy password D if they want.
Otherwise, what we'd say is whatever your target output directory is, everything has to be a child below this.
And that would be a breaking change that we'd have to, like, prevent, you know, prevent a level of security issue.
**Liudmila Molkova** 45:22 Yep.
**Josh Suereth (Google LLC)** 45:23 Okay.
If you all could take a look… again… This one was… is a little bit aggressive, but I updated it recently. It still has code coverage pass…
**Liudmila Molkova** 45:37 Do you want to undraft it?
**Josh Suereth (Google LLC)** 45:40 Oh, yeah, yeah, yeah, yeah. Let me make… let me go update it to main, and then I'll undra… well, I'll undraft it now. What it basically does, by the way, it's not, like, terribly intense. I think it's all in lib.
There's a confined output path directory that just says, give me the path you're about to write to, and give me the output directory, and I'll make sure that it's within bounds, or put an error.
And then the way it actually works is, well, using the components API of, like, Rust's file thing, and this is, like, annoying as hell, because it's a little bit awkward.
But I couldn't find a better way to implement that. I was hoping that this would just be a thing that exists.
in the API, and if I were to pick Windows or Linux directly, I think it might.
But not consistently between both, so you have to look through the components.
Anyway, I'll take it out of draft, please take a look. I think this… when this is done, I think we're actually in decent shape from a lot of the security things I have, because we call… exposing MCP and the API?
on anything but localhost as out of scope in our security policy, and not, like, a critical vulnerability. So all those other patches around, like, making sure that those are safer to expose publicly are just… best effort. Like, those are things I'd… I'd like to eventually have a Weaver preview, but we… it's not mandatory. So, this one, I think, is actually something we should try to get through for this release.
Crap, where's the button to make it on a draft? Is it at the bottom. It's at the bottom, isn't it?
And it's not even on this one, it's over here.
Okay.
Do-do-do, ready for review?
Cool.
**Liudmila Molkova** 47:33 For your other ones.
I think I left a comment that I don't know if all of them should be configurable through the CLI.
**Josh Suereth (Google LLC)** 47:41 Oh, did you see…
**Liudmila Molkova** 47:42 about this.
**Josh Suereth (Google LLC)** 47:43 No, did you see? I agree, and I removed them all as being configurable through the CLI.
**Liudmila Molkova** 47:49 Okay, cool.
**Josh Suereth (Google LLC)** 47:50 Like, now, like, because it's all you limit crap, right? So, all of that is now Weaver Toml, and I removed the CLI option.
That was just my agent was really aggressive, where I said it should be configurable, and it needed to be in Weaver TOML, and it's like, well, everything in Weaver Tamil is in Weaver CLI, so just added it all. It wasn't like I really intended it to be there. So, that is all fixed.
I don't know if I've pushed them all, because I, like, I update them one at a time.
**Liudmila Molkova** 48:17 Yeah.
**Josh Suereth (Google LLC)** 48:18 After doing some review, but yeah, the important ones that I want to get merged are updated, but all of those, I think, are, not as urgent as the… Factory escaping one.
**Liudmila Molkova** 48:33 Okay.
Cool, so now that it's undrafted, I just… I look at the PR dashboard, if it's in the waiting for review versus waiting for maintainers, I pay attention.
But if it's not, then I don't.
**Josh Suereth (Google LLC)** 48:46 Yeah. I have, across all the OpenTelemetry repos, I have a daily message I get at 8 AM with everything to review for the day.
And then if you're not on that list, I probably haven't reviewed you until tomorrow.
Just different.
**Liudmila Molkova** 49:01 Do you limit the number of things you put on the Swiss?
**Josh Suereth (Google LLC)** 49:04 No, it's… it's, it was, like, 40 today.
I didn't get through all 40. I did about 20 of them. I just manually limit based on time. Alright, anyway, I'm complaining.
You can tell it's the holiday, because I'm chatty.
**Liudmila Molkova** 49:19 And that you don't need to run to another meeting.
**Josh Suereth (Google LLC)** 49:23 I do have to go to the GC meeting in 8 minutes.
Oh, you mean I don't have to leave early? That's what you're saying?
**Liudmila Molkova** 49:28 Right, yes, yeah.
**Josh Suereth (Google LLC)** 49:29 Yes, yeah, yeah, that's true. That's true.
Do we have anything else we want to talk about?
I will mention one thing, and this is a… for you, Liudmila, and whether or not I talk to the GC about it, because I think it's just too little, too late, but we're… I don't even know if it's still open.
Do you know what I'm about to pull up?
**Liudmila Molkova** 50:01 The federated Semcon for that, of course.
**Josh Suereth (Google LLC)** 50:04 Yeah, is it closed? No, it's still open. Yeah, the fact that we have already launched this… We only have 2 approvals.
Including from, like, the Semcov people, right?
Should I move to try to get this resolved?
or…
**Liudmila Molkova** 50:30 It doesn't seem to be the spec concern, right? So, like… So what we talked about at some point in the TC.
**Josh Suereth (Google LLC)** 50:39 Yeah.
**Liudmila Molkova** 50:40 that… It seems to be the Semantic conventions?
Scope thing?
**Josh Suereth (Google LLC)** 50:48 Yeah.
**Liudmila Molkova** 50:49 And for this… as far as the spec goes.
we still need to do some stuff, like the schema URL, the new format of it.
The… probably some requirements for, like, the federated Things should leave here.
But, like, we can just send PRs, it doesn't need to be an OTAP here.
**Josh Suereth (Google LLC)** 51:15 Yeah.
**Liudmila Molkova** 51:18 If you wanted to, it can be, but then I think the next step is for you to resolve the comments.
Or, like, I mean, if you're super busy, I can try.
But…
**Josh Suereth (Google LLC)** 51:30 No, I can… I can try to resolve the comments. I was trying to look at what… what did I define that I felt like it had to be in the spec?
Define what dependency means for schema URLs and generated language artifacts first. Yeah, this kind of crap, I was feeling, like, where do we have this discussion? Because some of these folks don't pay attention to Semconv, right?
**Liudmila Molkova** 52:03 Yeah.
**Josh Suereth (Google LLC)** 52:04 Like, when we… like, with federated schema stuff, do you have Go support yet?
**Liudmila Molkova** 52:10 No.
**Josh Suereth (Google LLC)** 52:13 Yeah.
Right? And that… that's… that's where this is coming from. So that's why I wanted to have the discussion on the spec.
**Liudmila Molkova** 52:20 Oh, so like what QuadGen should do.
**Josh Suereth (Google LLC)** 52:23 Yeah.
But I think mostly this is just about how you do it with Weaver and documentation on it. So, I think we should get this, We should get this merged somewhere. I can move it into SEMCOM if you want, as, like, how SemConv handles this.
Oh, and this was the last bit, was the platform release bit. But this… that… that OTEP died. Like, 581… 4815 is dead, in my opinion. It, like… Has made no progress.
**Liudmila Molkova** 52:53 by default?
**Josh Suereth (Google LLC)** 52:54 Yeah.
Well.
**Liudmila Molkova** 52:58 No, no, no, this… 4815 is the… Oh, no, that's yours, that's yours.
**Josh Suereth (Google LLC)** 53:03 The bill of materials one, that was… that was unstable by default. I think that OTEP died.
**Liudmila Molkova** 53:10 So… but we are talking… actively talking about it in semantic conventions for the website purposes.
**Josh Suereth (Google LLC)** 53:16 The platform release, yeah, okay.
Oh, because we need it for the… to make the website, so I… I should still keep this or move this somewhere, right?
Yeah.
**Liudmila Molkova** 53:30 We are… okay, so we're not talking about the platform release per se and Semantic conventions, but it is the platform release without calling it such.
**Josh Suereth (Google LLC)** 53:40 Yeah, yeah.
Because the platform release, this was initially where, with stable by default, they wanted to say, you know, OpenTelemetry 2026.1 and crap like that across every component no-tel.
And I think that's dead, right now, unless someone revives it and wants to spin it up.
**Liudmila Molkova** 54:02 Yeah, so what we do is, effectively can do is that every distro can issue their BOM of Semantic Conventions, and And we just show the path with some conf.
**Josh Suereth (Google LLC)** 54:16 Yeah, and in the OpenTelemetry I.O, what we can do is just to have a big bomb of all the latest versions that each SemConv repo can push theirs.
**Liudmila Molkova** 54:26 Yeah.
Should it just leave on Autel.io? Why does it need to live in Semantic Convention?
**Josh Suereth (Google LLC)** 54:33 I think it should, yeah.
**Liudmila Molkova** 54:36 Okay, it simplifies things, because we don't want to generate… like, actually, it would be crazy to generate all the docs and Semantic Conventions repo just for the website.
**Josh Suereth (Google LLC)** 54:47 Yeah.
The other thing is, I think all the customization we do for the website, we can just generate the docs right on the website UI.
**Liudmila Molkova** 54:56 Yes, in the way that they like it, right?
**Josh Suereth (Google LLC)** 55:00 Because we have ginger there, so I think we can just move it all there, yeah.
**Liudmila Molkova** 55:05 Nice, if only we knew what's the best format, but, like, yeah, I can figure it out.
**Josh Suereth (Google LLC)** 55:10 Okay.
Exactly. Alright. Cool. I'm going to, I'm probably gonna close this then, and move the… move all of this into, like, a SemConv PR, I think. Because I don't see… just looking through it, I don't see anything that's spec-specific. It is all how we do Semantic conventions and business-specific. Like, this is more what we'd have in community.
Repo, not spec repo, at this point, right?
**Liudmila Molkova** 55:38 Yeah, yeah, and to, like, Tyler's comments on the Kojen.
We are still figuring it out. We don't know the answers. If we knew the answers, we would have already generated it all.
**Josh Suereth (Google LLC)** 55:52 Yeah.
This, this also is, is part of the problem here, too. Like, we, This is a problem from entity's sake, by the way.
the Go SCT treat… the way Go does resource detection, and the way we want resource detection to work going forward, we have problems with.
**Liudmila Molkova** 56:14 Oh, wait, would we need to implement your dependency conflict resolution inside resource detection in SDK?
**Josh Suereth (Google LLC)** 56:23 That's what entities… the… the initial thing does. It does resource… it does conflict resi… it updates the conflict resolution for these resource detectors.
Like, it legit… so, I don't know if you've read the spec for how resource detection does conflict resolution, but it's like, yeah, you can use schemas in line and crap like that, right? But, like, the entities one, we updated it so that we have a better story. So there's a conflict resolution algorithm.
In line, yeah. Because if you were to follow the spec right now, 90% of resources would be empty.
**Liudmila Molkova** 56:59 Yeah, and most of this problem for the entities and schema URLs don't matter if it's stable, so we'll just work on the stabilizing crap.
**Josh Suereth (Google LLC)** 57:10 No, it still matters if it's stable, because the problem is, if I'm using, like, AWS conventions, and I'm using, like, core conventions, right?
and I try to make a resource that has both of them at the same time. The schema URL had to be exactly the same.
In the previous resource model.
you would.
**Liudmila Molkova** 57:32 Yes, but it… in the new one, you would…
**Josh Suereth (Google LLC)** 57:36 No, in the new one, everything's great.
**Liudmila Molkova** 57:38 Yeah. Yeah. Yeah.
**Josh Suereth (Google LLC)** 57:40 Yeah, but it's not implemented for Go yet.
Which goes to Tyler's comments of, I should probably implement it for Go, and then maybe those comments disappear.
Yeah. Anyway, okay, I'm… I'm… I gotta jump to my next meeting now. Thanks, everybody, and thank you. If I don't see you online, see you in the new year. Have a great holiday.
**Jeremy Blythe** 58:01 Yep, Happy New Year. Cheers.
**Liudmila Molkova** 58:03 Happy New Year!
