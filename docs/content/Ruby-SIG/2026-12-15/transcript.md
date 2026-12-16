SIG: Ruby SIG
Date: 2026-12-15
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Kayla Reopelle (New Relic, Inc.)** 00:35 Hello?
Yeah, we can do cameras on or off, either is good.
**Hannah** 00:43 Cool, hey guys.
**Kayla Reopelle (New Relic, Inc.)** 00:49 Alright, Share my screen… Alright, so I'm hoping today to spend a good chunk of time going through the metrics milestone, and just… Kind of seeing where we're at, but I didn't really have anything… else that feels like a big conversation for today. If anyone wants to add anything else to the agenda… Here is the notes in the chat.
But yeah… Matt, I see you've joined us. Did you attend the Spec SIG today? I know you're just getting here too, so if you need a minute, we can come back to this as well.
**Matt Wear** 01:55 Yeah, I did attend the specs. Like, scroll down, it was pretty short, actually.
So, yeah, they were asked… Jason, who's working on the Kotlin SDK, was asking if span events need to be implemented, because…
**Kayla Reopelle (New Relic, Inc.)** 02:11 Oh.
**Matt Wear** 02:13 They aren't… deprecated.
But it seems like… It seems like… seems like the deprecation is complicated, and They might be a little more permanent than At least I was thinking they were.
But it was controversial. I don't feel like anybody was willing to say for sure whether they're going away permanently, or whether there's still kind of actually a use case for them.
So, so I think… Really, the only thing that's relevant for us is, we've done nothing to defecreate them yet, so we don't have to worry, but if we do start to, look into that more. We should… Understand if they are really going away or not.
Or if they still kind of have some future. I think, like, the… I think the original thought was that they were going to be deprecated from, like, from, like, instrumentation and application code, but be, like, retained in the protocol so that you don't break OTLP.
But it seems like, I don't know, it does seem like there are some… Legitimate use cases for them that… Events as logs don't, fully… Replace.
So…
**Kayla Reopelle (New Relic, Inc.)** 03:41 Interesting. Okay.
**Matt Wear** 03:45 And then there was this… Last one… about… I think it's just… Proxy configuration for, OTLP exporters, is that what it was?
**Kayla Reopelle (New Relic, Inc.)** 04:03 Excellent.
**Matt Wear** 04:08 Yeah.
So… That will be relevant for us once that gets kind of settled, but…
**Kayla Reopelle (New Relic, Inc.)** 04:20 Okay.
Okay, great, thank you.
Alright, so then, next up, what we have is… metrics milestone. So… I spent some time analyzing what we've completed so far, also, like, the older metrics issues that we had, and our… Spec, compliance overall… There was a… new PR that I opened and, that got merged last week about The metrics compliance, so the… the big old spec compliance metrics document is updated as of last week.
We've made a lot of progress. There are a lot more green checkboxes than there were, and a lot more yellow triangles than red X's.
So, we're headed in a good direction.
Also related, there is a spec… PR open to update the Ruby compliance matrix for metrics with some of the associated PRs. We pulled this one out, but can probably bring it back in pretty soon, because, I think the pull request that would fix this is… has been approved, but maybe just not merged yet.
So, yeah, I'm not sure what exactly is holding it up. Oh, here we go.
Okay, it looks like there's some new conflicts, so I'll fix that, and then… It can get merged in.
So, what, kind of remains there, a lot of it is… like… Smaller edge case things are things that are already in progress, like this, you know, export collect after shutdown, we're really close to that.
The… default exponential bucket histogram, like, that one has an open PR, so I think one of the things that was surprising, that seems like a small lift, is that The methods of our instruments are safe to be called concurrently, but the thing that deviates it from the specification right now is that we don't have documentation saying that, and so we just have to add to every method that is safe to be called concurrently that it is before we can meet that requirement.
So if anyone wants to do, like, a docs sort of update, that would take care of this one. Hannah, I think I heard that you're working on this schema URL, so maybe I should assign this to you. Is that accurate, Hannah? Are you working on that one for metrics?
Or I guess in general, this is all of them.
**Hannah** 07:22 Sorry, I lost the window for this, for Zoom. It's okay.
**Kayla Reopelle (New Relic, Inc.)** 07:27 Okay, it's not letting me assign it to you, so maybe if you can comment on the PR, then I can formally… Get that one covered.
Let's see, what were some of the other ones? The other one that was kind of surprising with the advisory parameters… That's, from the spec analysis implemented for the API, but not the SDK. There might be some extra advisory parameter work that needs to be done there.
So that's, you know, just about there.
This one, I think, is just waiting on a re-review, maybe, from… You, Matt, if you haven't done that already.
Yeah, yeah, so Andrew responded to the comments that you made, so if you have a chance to look at that… Then we can close this one out.
**Matt Wear** 08:20 Well, yeah, I'll… I'll take a look this afternoon.
**Kayla Reopelle (New Relic, Inc.)** 08:23 Okay, great, thank you.
What else?
Yeah, so it ended up being a few more issues that got added, but I think overall, it's… it's not a lot of… New issues… there was one somewhere… Is it maybe this one?
Yeah, I think this one might have been accidentally closed by the stalebot, but I'm not sure.
What do you think?
Xuan, should this one stay open, or is there a better implementation? Is it better to start this from scratch? Like, what do you think about this issue?
**Xuan Cao** 09:08 Oh, I didn't notice it at the coast. Yeah, coastal, or it's coast by the bot?
**Kayla Reopelle (New Relic, Inc.)** 09:13 I think it was closed by the stalebot.
**Xuan Cao** 09:15 Oh, okay, yeah, okay, I can take another…
**Kayla Reopelle (New Relic, Inc.)** 09:19 Okay, do you think I should reopen it, or… or…
**Xuan Cao** 09:23 Yeah, yeah, maybe just, maybe if I think it's, this, it should be closed at all costs.
Sorry, you can reopen, if I think it's, it's… you need to be closed, I'll close it. Okay.
**Kayla Reopelle (New Relic, Inc.)** 09:38 Sounds good Alright, thank you.
Let's see, there were… Where else are we at with that?
Oh, I guess this now has two issues, so maybe I'll close the other one, since… We already have the document concurrency guarantees… I could do that after the meeting.
Yeah, yeah, so that's… this is, like, the overview. If you want to look at more details, you can check out the spec compliance doc.
Does anyone have any questions about metrics that we want to go over today?
Okay. Well, yeah, we're getting really close, I think. This… this list here should only be the stable must implementation, or, like, features, which I think will get us to… At least a place where, you know, we have a solid chance of not needing a ton of extra work.
After we open this up to the technical committee to review, So, yeah, I'd say, like, we'll just keep… Reviewing poll requests and, and opening them, and hopefully we can… get that… get this closed out, you know, I would say in January now, since we're headed towards the end of this month and holiday times, and then maybe open up the request in February.
Does that timeline sound good to folks? Does that seem doable?
Okay, cool.
Alright, that's my metrics soapbox. The next thing… I wanted to chat about was, this issue, this remove, deprecated, Jaeger, exporter, Gem… Pull request submitted by a first-time contributor.
Rob, I really appreciate your comment here, like, calling out that, you know, we need probably something more than just removing this, even though it's been deprecated for a year.
But it brought up some good questions about, like, what the next major version of the SDK is, what we want to consider a breaking change here, and not.
For folks that aren't familiar with this, the… idea here.
is that we've had this gem called out as deprecated now for a year, but we didn't make any updates to the SDK where you can select Jaeger as your automatic exporter, and so kind of removing this gem probably also involves removing its reference in the SDK, but… we at least want to have a comment now that, like, more formally announces the deprecation. And because this is part of a stable SDK, removing that option might be considered a breaking change.
So some of the questions, I guess, we have is, like, this would be the first gem that we're removing.
Do we want to formalize a process for that?
How long do we think we need the SDK warning to be around?
If we do think it's a major version, you know, what do we think about when the SDK needs a 2.0?
I guess let's start more with, like, the deprecation of the gem questions, because I also have some other thoughts on, like, a 2.0 SDK that are… Only tangentially related.
**Robb Kidd (he/him)** 13:15 I… I haven't caught up on the comments since mine, but my… My approach is that this is a change to the… what? It's in the SDK, Jem, that that,
**Kayla Reopelle (New Relic, Inc.)** 13:28 Yeah.
**Robb Kidd (he/him)** 13:29 that that exists. This is a change to the SDK.
Separate from the deprecation of the Jaeger exporter.
is the SDK's behavior changing?
**Kayla Reopelle (New Relic, Inc.)** 13:40 Yep.
**Robb Kidd (he/him)** 13:40 the Jaeger exporter gem continues to exist.
People could choose to depend on it, and… choose to configure their system to export with it, with this version of the SDK. So, my… Not hard proposal, but the initial proposal would be let's just add this log saying, hey, that… I am accepting your configuration of Jaeger, because in this major version of the SDK, that is an option.
I'm warning you that that gem disappears, and we're not going to support it as a configuration option in the next major version.
**Kayla Reopelle (New Relic, Inc.)** 14:16 And it…
**Robb Kidd (he/him)** 14:17 And it just sits in there and accepts the config option and warns people that they're using it in a deprecated exporter.
**Kayla Reopelle (New Relic, Inc.)** 14:23 Yeah.
**Robb Kidd (he/him)** 14:24 Until the next major version, whenever we decide to release a next major version in which this deprecated behavior will go away.
And, like, I like… I like this proposal because it's… we don't have to make any other decisions today.
When there are criteria for which we want to release a major version, this is on, like, the checklist of things to remove at that time.
**Kayla Reopelle (New Relic, Inc.)** 14:51 Yeah.
That sounds good. So it could even just have a follow-up issue.
With a breaking change label, and we make sure we look at all the braking change.
**Robb Kidd (he/him)** 15:01 Yeah…
**Kayla Reopelle (New Relic, Inc.)** 15:01 Where we do a new…
**Robb Kidd (he/him)** 15:02 Or, like, a to-do comment in here. Maybe we can come up with a to-do comment that is, like, a pattern that is the… these are deprecated things we're taking out in the next major version. So in addition to, like, the log that hopefully will be… that an end user would see.
Anybody reading the code, maintainers or users, would see a comment about how this is being deprecated and will be removed in the next major version.
**Kayla Reopelle (New Relic, Inc.)** 15:28 It's probably better for any agent that's analyzing the code to know not to touch it or care about it. Yeah.
**Robb Kidd (he/him)** 15:35 And as I think about… as we talk about this, I'm thinking that a little-to-do comment in the code is a lighter weight than an issue that we have to ignore in the issues list.
**Kayla Reopelle (New Relic, Inc.)** 15:45 Yes, yeah.
**Robb Kidd (he/him)** 15:46 Yeah. So we could generate, like, at a point where we want to do a major release and remove deprecated stuff, these to-dos would be, like, the thing that we would use to generate issues.
**Kayla Reopelle (New Relic, Inc.)** 15:56 Yeah, I like that. When the time comes, and then it's not…
**Robb Kidd (he/him)** 16:00 Yeah.
**Kayla Reopelle (New Relic, Inc.)** 16:00 No sort of expectation or asking too… too much from the community?
**Robb Kidd (he/him)** 16:05 Yep.
**Kayla Reopelle (New Relic, Inc.)** 16:07 Okay, that sounds reasonable to me. Does anyone else have any thoughts, or… Questions?
**Hannah** 16:15 I really like that, and we do that at New Relic, just have, like, a to-do major version comment, and know between major versions, just, like, search for that, see anything else, and it's pretty simple.
**Robb Kidd (he/him)** 16:25 Generate the checklist, and then we'll do the thing.
**Hannah** 16:28 Easy, I like it.
**Robb Kidd (he/him)** 16:32 Like, I don't think that… I don't think that removing this configuration option from the SDK is so pressing that we should make this be something that pressures us into a major release. It's just… it's a config option that's gonna go away in the next major release.
It only activates if you choose it, and you've brought in the gem, and enough warnings are logged that says, you probably shouldn't do this.
But you can?
**Kayla Reopelle (New Relic, Inc.)** 17:05 Okay, great. I can add a follow-up comment that summarizes… What we talked about.
Okay, so then my other question, which is maybe… A little just a, like, parallel to this conversation.
Is… would having a stable metrics or logs instrument implementation be something that would make sense to release a 2.0 on? Because the SDK right now is kind of analogous to tracing SDK, though it has Other things in it, like… configuration assistance and stuff like that. But, Would… it's not necessarily a breaking change, it's more of a new feature, but it is adding a whole new dependency.
I guess, do we ever envision a future where… Like, let's say, okay, metrics, we open up the stabilization request in… January, it's beautifully and excitingly approved in February. Do we want to release an SDK version along with its 1.0 version?
That includes it, so people don't need to, like, personally install both of the gems separately.
**Robb Kidd (he/him)** 18:27 But this one's just thinking out loud. Yeah, yeah. Not a firm… opinion, New behavior added to the… one SDK.
would be, according to Semver, a minor release.
**Kayla Reopelle (New Relic, Inc.)** 18:45 Yeah.
**Robb Kidd (he/him)** 18:45 An enhancement has been delivered.
**Kayla Reopelle (New Relic, Inc.)** 18:47 Yeah.
**Robb Kidd (he/him)** 18:48 We believe that it is stable.
**Kayla Reopelle (New Relic, Inc.)** 18:50 And so… Right.
**Robb Kidd (he/him)** 18:51 Bugs would be addressed.
But it's an enhancement to this one gem that it does metrics and logs now.
**Kayla Reopelle (New Relic, Inc.)** 18:58 Yeah.
**Robb Kidd (he/him)** 18:58 There's an argument… that's my argument for, like, we could keep it 1.0. Yeah. 1.x, and… I don't know what would happen for users who have brought in the metrics and logs SDKs.
Who bumped to that version.
**Kayla Reopelle (New Relic, Inc.)** 19:17 Yeah.
**Robb Kidd (he/him)** 19:18 Is there something we should do about, hey, don't mix and match these?
**Kayla Reopelle (New Relic, Inc.)** 19:22 I mean, it… yeah, it might just have to do with, like.
minor versions and gemspec problems, so kind of like migration guidance, because if they're logging a lower version than what the SDK is gonna introduce, that would just… Cause some bundler sadness. But once that was addressed… Which is… yeah, I guess, like, needing to deal with Bundler is not something that you often want to do. It's kind of annoying if it's in a minor release instead of in a major release.
**Robb Kidd (he/him)** 19:56 I don't remember if the gem spec Dependency resolution, like metadata, lets you articulate it conflicts with.
**Kayla Reopelle (New Relic, Inc.)** 20:05 Hmm… I don't know, that might be, like, a… Special feature that we could look into?
**Robb Kidd (he/him)** 20:11 Little… it's a thing we could look up, maybe. I can't…
**Kayla Reopelle (New Relic, Inc.)** 20:13 Yeah.
**Robb Kidd (he/him)** 20:15 I don't know if that's a behavior I'm wishing for, or whether it actually exists.
**Kayla Reopelle (New Relic, Inc.)** 20:18 Yeah.
Yeah.
Because… I think we would probably get, like, a failed-to-install problem, saying, like, your gem file has specified this version, and you want to install this version of the SDK, which has the minimum of the minimum stable version, and so…
**Robb Kidd (he/him)** 20:39 Which I think is a reason… that's a reasonable place to learn about version conflicts and your dependencies.
**Kayla Reopelle (New Relic, Inc.)** 20:44 True, yeah.
**Robb Kidd (he/him)** 20:45 I think folks who are doing dependency resolution in production or at deployment time are doing it wrong, and so that's not… Use case that we would support?
**Kayla Reopelle (New Relic, Inc.)** 20:57 Right, yeah. If they have done a Dependabot or renovated on, it would fail on their CI.
**Robb Kidd (he/him)** 21:04 Right, it's… yeah, you're supposed to CI dependency updates so that you catch this stuff before you deploy.
**Kayla Reopelle (New Relic, Inc.)** 21:14 Yeah, so hopefully people don't just have 1.0 installed on their SDK.
**Robb Kidd (he/him)** 21:20 So… so I guess that's the idea. Maybe we could think about it for a round or two, about what are the consequences of adding stable metrics and logs to the 1.X SDK.
But that's… I think, what we… in my, my general philosophy of… of what it… do… do the least amount of work.
**Kayla Reopelle (New Relic, Inc.)** 21:40 Yeah, yeah.
**Robb Kidd (he/him)** 21:40 What if it could just be in 1.x and find reasons not to?
**Kayla Reopelle (New Relic, Inc.)** 21:44 Yep.
Okay, nice, yeah, we'll keep thinking about that. Does anyone else have thoughts they want to add today?
Alright, so then this PR… It was open last week, by Thompson Tomo.
And he is recommending that the API and SDK gems are released at the same time with the same version.
Making sure that the SDK allows the uses of APIs of the same version.
The schema URL PR allowed… a much older API to be installed with the SDK, which lacked the required schema URL functionality. I think that's a mistake, maybe, just on our part, for missing that we needed to probably bump the minimum API when we did.
lease.
But I… I don't know, I had… it had never occurred to me to install the API and the SDK at the same version number, just… reading it makes me feel a little hesitant. I'm not sure if they need to be dependent on each other in that way, especially since they're not corresponding to some kind of, like.
Spec version, or anything else, but,
**Robb Kidd (he/him)** 23:13 That… I worry about line 29 there, and the SDK's gem spec of you must have a specific version of the API.
**Kayla Reopelle (New Relic, Inc.)** 23:20 Yeah.
**Robb Kidd (he/him)** 23:20 I think I agree with you that the mistake was that we released an SDK gem that didn't bump the minimum version of the API because it was using a new feature of the newer version of the API.
**Kayla Reopelle (New Relic, Inc.)** 23:33 Yeah, yeah, that's the… generally, I think, accepted… Yeah.
**Robb Kidd (he/him)** 23:40 I think that is a little too strict.
the… to use this version of the SDK, you must use a… Yeah. Specific version of the API.
So I would not do this.
**Matt Wear** 23:57 I'm in agreement with you, Rob and Kayla on this.
**Kayla Reopelle (New Relic, Inc.)** 24:01 Okay.
**Robb Kidd (he/him)** 24:03 There's a… oh, go ahead.
**Matt Wear** 24:05 I was just gonna say, in general, like, the API has gotten very few releases, right?
**Kayla Reopelle (New Relic, Inc.)** 24:10 probably.
**Matt Wear** 24:11 probably releases almost never, whereas the SDK… Bone.
gets quite a few changes, so I don't think it makes sense to, like.
release an API that hasn't changed?
**Kayla Reopelle (New Relic, Inc.)** 24:24 That's what we're talking about.
**Matt Wear** 24:25 doing.
**Robb Kidd (he/him)** 24:25 It introduces a lot… it introduces a lot of noise, yeah.
**Kayla Reopelle (New Relic, Inc.)** 24:29 Yeah.
**Matt Wear** 24:30 I think it's, like, a huge pain for anybody who's actually depending on the API, We're just causing unnecessary, like, API churn when there is no churn.
**Robb Kidd (he/him)** 24:40 Like, there's a… there's… sorry, I keep talking over you, Matt, go ahead.
**Matt Wear** 24:43 No, no, go ahead, I'm done.
**Robb Kidd (he/him)** 24:45 I could see, I could see something, hand-wave wishes, wishful thinking, something in CI that would, test the SDK gem against the minimum version declared of the dependency on the API would have caught this.
I don't know immediately how to implement that.
**Kayla Reopelle (New Relic, Inc.)** 25:05 Yeah, yeah, we've had attempts before to kind of do something like that, because one of the issues is that in our tests, the API and the SDK and all of the local gems run off of their local cousins, and so they're not running off the particular version. Yep.
Until you usually get to, like, installing something on the release PR. And I don't know why it wasn't caught then for that particular one, But that is a gap that's shown up before to bite us. Like, this isn't the first time we've had this kind of a problem, and it's not something that toys, I think, will catch for us unless we… make bundler, yeah, or a test break, and so maybe that is a better… A better way to… Do it…
**Robb Kidd (he/him)** 25:54 That would be the ideal, of getting the CI to confirm minimum declared dependencies.
that you aren't… certainly with the… these gems that all, like… yeah, you're right, they're all cousins, and so they're all, like, did you change? And I changed? Okay, let's test our changes together, and you're like, oh, not everybody's getting those at the same time.
Mmm.
**Kayla Reopelle (New Relic, Inc.)** 26:16 I guess another way that it maybe would have been caught is if we were updating the Dice Roller app with the new features.
**Robb Kidd (he/him)** 26:23 Yes.
**Kayla Reopelle (New Relic, Inc.)** 26:24 added schema URL there, then that probably would have failed.
That's something that we'd want to do. It kind of feels like a pain, so maybe it's not a good idea.
**Robb Kidd (he/him)** 26:37 Some sort of integration test, and in that test, it is very… conservative. Like, I don't know how to tell Bundler, don't… don't use the… the squiggly.
Use the minimum declared there.
That's the test, and I don't know how to… that's what I want, but I don't know if I can have it.
**Kayla Reopelle (New Relic, Inc.)** 26:58 and then…
**Robb Kidd (he/him)** 26:59 without…
**Kayla Reopelle (New Relic, Inc.)** 26:59 I guess… I guess it would have passed in this case regardless, because it's permitting the new one.
**Robb Kidd (he/him)** 27:05 It would have been a… it would have been, like, a new dependency resolution with no lock.
**Kayla Reopelle (New Relic, Inc.)** 27:09 Yeah.
**Robb Kidd (he/him)** 27:10 And… and so it would have gotten the latest that it could use, and it would have been happy.
So yeah, it's a… it's a… it's a tr… it's a thing, but I… I would not align… I would not… this particular proposal for the fix, I wouldn't do.
**Kayla Reopelle (New Relic, Inc.)** 27:25 Yeah, yeah, I agree. Okay, so I can… summarize that one, too, as a follow-up.
**Robb Kidd (he/him)** 27:36 I can also respond.
**Kayla Reopelle (New Relic, Inc.)** 27:38 Okay, sure.
**Robb Kidd (he/him)** 27:40 Where do they want?
**Kayla Reopelle (New Relic, Inc.)** 27:50 Great, thank you.
Cool. Okay, so that was all that I added for CORE. I know we have other pull requests.
open, we have a release, kind of ready to go out, but I think we have some other pull requests that are, like, approved, or really close to being ready to go that it might make sense to wait on.
So, oh yeah, this was another one I wanted to call out. I'm not sure if you had seen… Xuan that there are just, like, two small comments on here that are… Holding this one back from getting merged, so if you could take a look at that, Then maybe… maybe our plan can be to merge.
These three today, and then redo the release, if that seems reasonable, or just do the release tomorrow?
**Xuan Cao** 28:52 I guess.
My preference has to do the release drawer, and then, Wait, wait for this stream till the next week.
**Kayla Reopelle (New Relic, Inc.)** 29:01 Okay. Yeah, then we can just do the release. If I… I kind of cut out for a second, but, we can do the release now, and we can do follow-ups at another time, if that's what you were suggesting.
**Xuan Cao** 29:13 Yeah, yeah.
**Kayla Reopelle (New Relic, Inc.)** 29:14 Cool.
I'm rich.
Cool. Okay, so Contrib has… Other things going on, I have it as a to-do today to do these HTTP client metrics.
pull request reviews, I've, like, half looked at them a few times.
I haven't looked at this yet, but Hannah, you mentioned it to me.
Yesterday… I… oh, I have looked at this.
I'm not… my memory's not where it needs to be at the moment. So… Okay, anyways, Is anyone aware of anything on here that they want to call out as… Things to review… Or things that, yeah, they want to see done.
Rob, I don't know, just because you've been in, kind of, sidekick world…
**Robb Kidd (he/him)** 30:34 I could look at that, sure.
**Kayla Reopelle (New Relic, Inc.)** 30:36 But, I mean, just to be aware of it.
**Robb Kidd (he/him)** 30:39 grocery.
**Kayla Reopelle (New Relic, Inc.)** 30:39 It's still a draft, so I don't know if it will be opened.
**Robb Kidd (he/him)** 30:42 There's a testing API. Having read the title, I'm intrigued. So yeah, I could take a look at that.
**Kayla Reopelle (New Relic, Inc.)** 30:48 Nice, thanks.
**Robb Kidd (he/him)** 30:53 In fact, I'll go assign that to me so that it gets… Louder on my radar.
**Kayla Reopelle (New Relic, Inc.)** 30:59 Nice.
I guess, Hannah, as our schema URL shepherd, do you have any thoughts or concerns about this one?
**Hannah** 31:08 No concerns, it doesn't really do anything, necessarily, because we're not emitting, any schema rails with instrumentation.
**Kayla Reopelle (New Relic, Inc.)** 31:16 Excellent.
**Hannah** 31:16 It's like… very low risk, I don't… Like, I guess it's a little misleading, gives us support for Schema, I guess maybe it technically does, but…
**Kayla Reopelle (New Relic, Inc.)** 31:27 I mean, would it make more sense to wait until we actually… have the schema URL in base before we bump the package?
**Hannah** 31:35 You know, it might, I kinda don't see… harm or benefit either way. I don't know if anyone else does.
**Robb Kidd (he/him)** 31:45 I don't see the benefit of bumping to an API version that you don't use the new features in.
Is that… is that the question? Like, until that instrumentation emits a schema URL, it doesn't.
**Kayla Reopelle (New Relic, Inc.)** 31:57 Yeah.
**Robb Kidd (he/him)** 31:57 a new version of the API.
**Hannah** 31:58 You know what? Yeah.
**Kayla Reopelle (New Relic, Inc.)** 31:59 Yeah, okay.
Sounds good. Cool.
Alright, then I guess auto instrumentation… how are things going here? Any… I see we're passing again.
There are some conflicts.
Oh, but it has been… re-approved. So, any support needed on the instrumentation repo this week?
**Xuan Cao** 32:36 If, if you can just, fix the merge complex, and then, I can merge it, and then, I can prepare for, that's release, and after testing, everything's done, then I'll… Create a new image, and I'll update the operator as well.
**Matt Wear** 33:00 Cool. I'll… I'll update merge conflicts after this meeting.
**Kayla Reopelle (New Relic, Inc.)** 33:05 Good.
**Robb Kidd (he/him)** 33:06 I think I want to change my answer about this… the bump to the API.
**Kayla Reopelle (New Relic, Inc.)** 33:09 Okay, yeah.
**Robb Kidd (he/him)** 33:10 Looking at that PR about bumping… it's bumping the API package in instrumentation base.
Which… like… it's like, by bumping it in instrumentation base, it's now available to any… any instrumentation that depends on base. It's basically, it's like, this is a change that if any instrumentation wants to start emitting a schema URL, The appropriate place to… update the dependency on the API is then the base gem. So it's… it's like.
do we want to just put that in as a… as now schema available is… API is available with the latest version of the base jam, and now any instrumentation can update to that base… Version as its dependency.
**Kayla Reopelle (New Relic, Inc.)** 34:12 Hmm… I guess, is it… exposed enough, like, is the way that we create instrumentation scope.
In the base gem… such a way that you could add a schema URL?
**Robb Kidd (he/him)** 34:25 Mmm… Think schema URL is on the tracer that an instrumentation instantiates for itself.
**Kayla Reopelle (New Relic, Inc.)** 34:35 So then we have Tracer New… And yeah, and so here it just has name and version, it doesn't have attributes, so I think we have to update this before… They could use it unless there's a way for someone to override how the tracer is made.
**Robb Kidd (he/him)** 34:51 That's a good point.
**Kayla Reopelle (New Relic, Inc.)** 34:53 So… I mean, which, in Ruby, anything's possible, of course. You can overwrite that, as long as you have the dependency that you want.
**Robb Kidd (he/him)** 35:04 That's a good… That's a good question, since the base… Jim… is, like.
It's like this interstitial thing between the actual instrumentation and the usage of the API and SDK.
And so, bumping this… I would say bumping the dependency to the AP… the version of the API, Jim, that has schema URL.
like… We should talk about the surface area of this.
I hate to call it API, because that's already, like, a loaded term in here, but…
**Kayla Reopelle (New Relic, Inc.)** 35:38 this method.
**Robb Kidd (he/him)** 35:39 How the… yeah, how the base gem helps instrumentations do the business. So there's this common… there's this common pattern of, installing the instrumentation. How will a specific instrumentation tell the tracer, the meter, and the logger what the schema URL is for that instrumentation? And that's a… an interaction that I think is… Yet to be… designed.
Meanwhile, I don't see a point in bumping the API gem.
Before that stuff gets added.
why… why release a new version of the gem to just make everybody take a new version of the API when no behavior has changed?
**Kayla Reopelle (New Relic, Inc.)** 36:20 Yeah, there's no requirement for someone to be running on a newer version of the API, which then could also break things for people who are on older versions of Ruby that might still be compatible with this version of base. Yep.
**Robb Kidd (he/him)** 36:34 I guess that's my… I'm learning today that my attitude is to be conservative about dependency bumps, like, unless you're adding… unless you're using the new behavior, don't… Don't do it.
But yeah, that does raise… I don't know immediately how to get the schema URL into this… into here.
Unless it's… Unless it's something that the instrumentations add automatically to the config hash, which seems brittle.
**Hannah** 37:01 I can look into this. I do think the API bump, as you said, Rob, might be a bit premature, because it's… it's just not gonna do anything. So I think we probably need to, like, have a better plan on what to do and what needs to change, before we… before we do that. Yeah, yeah.
**Matt Wear** 37:19 doesn't, like, the instrumentation DSL probably need to take a schema URL,
**Kayla Reopelle (New Relic, Inc.)** 37:25 Hmm…
**Matt Wear** 37:26 Argument at this point, and then,
**Kayla Reopelle (New Relic, Inc.)** 37:29 end quote.
**Matt Wear** 37:30 Whoa.
get, assigned at this point in time, and if it doesn't have one, then… then that will get assigned. And at that point in time, when that change happens, then BASE is gonna have to depend on this newer version of the API.
**Kayla Reopelle (New Relic, Inc.)** 37:46 Yeah.
Yeah.
**Robb Kidd (he/him)** 37:48 Agreed.
**Matt Wear** 37:48 like… Yeah, so, you know, right now it kind of has, like, the… Come.
I figured all that.
All the different hooks, but, like, compatible, etc. It would just kind of sit alongside those.
**Robb Kidd (he/him)** 38:06 schema-able.
**Matt Wear** 38:07 version.
**Kayla Reopelle (New Relic, Inc.)** 38:10 Yeah.
Yeah, or however… I guess name is maybe detected, and version is detected.
And then do we add schema URL and attributes at the same time?
Here's another question. We probably don't have to.
But that is…
**Matt Wear** 38:34 be done… separately, but, or they could be done together. I guess I don't have a strong opinion.
**Robb Kidd (he/him)** 38:42 Maybe, whether they are done separately or together depends on how messy the, like, proposed implementations are. Like…
**Kayla Reopelle (New Relic, Inc.)** 38:49 Yeah, yeah.
**Robb Kidd (he/him)** 38:50 I think they ought to influence each other, though, so maybe, like, the first attempt ought to be, can we do them together, and… and let… Let their implementation sort of inform each other so that there's a… Encouragement to a common pattern.
**Matt Wear** 39:04 Well… attributes, like… Is that something that instrumentation would ever add, or is this something that we've added.
**Kayla Reopelle (New Relic, Inc.)** 39:11 morph.
**Matt Wear** 39:11 Or, like… Oh.
I don't know, users, tracers.
**Kayla Reopelle (New Relic, Inc.)** 39:19 Yeah, that's a good point. And, like, schema, you are…
**Robb Kidd (he/him)** 39:22 Russian?
What, what was the nuance there, Matt?
**Matt Wear** 39:26 would, would, would instrumentation itself be kind of blanket adding these attributes, or is… Is the attributes argument, was that added more for users' tracers?
**Robb Kidd (he/him)** 39:39 I think they're for anybody's tracers. Like, in the case of, say, Sidekick, you could… when the instrumentation fires up, you could put, like, this is the version of Sidekick, or… And you know that at tracer instantiation time, so it's something that could go on the scope.
Rather than on every spam.
Type of thing. So it's really anybody who's instantiating a tracer, that things that you know about The scope in which this tracer is working.
That are always true.
Is my understanding of it.
**Kayla Reopelle (New Relic, Inc.)** 40:14 So it's, like, almost like resource attributes, but at the instrumentation scope.
**Robb Kidd (he/him)** 40:18 Exactly.
**Kayla Reopelle (New Relic, Inc.)** 40:18 So you don't have to think about it as your service, just like your…
**Robb Kidd (he/him)** 40:22 Yep.
**Kayla Reopelle (New Relic, Inc.)** 40:23 Interesting.
Yeah.
**Matt Wear** 40:25 Yeah, so I guess that would be probably just an attributes hook.
That… Hopefully it can populate itself at startup, or at,
**Robb Kidd (he/him)** 40:38 Yeah.
**Matt Wear** 40:40 I feel like there's probably some timing issues there.
So, I think attributes are more complicated. Schema is something that we know, right? We've kind of instrumentation to it.
**Kayla Reopelle (New Relic, Inc.)** 40:51 Santa.
**Matt Wear** 40:51 So that one I think we can handle.
**Robb Kidd (he/him)** 40:53 The author of an instrumentation that is using a tracer certainly our instrumentation knows the schema URL that it's going to be using. So yes, at… At tracer instantiation time.
you should know what schema URL you're using.
**Kayla Reopelle (New Relic, Inc.)** 41:11 And schema URL is blocking us, removing the… some comp opt-in environment variable for our HTTP cloud.
**Robb Kidd (he/him)** 41:19 Yeah, let's do it separately. Do the easier one first.
**Matt Wear** 41:23 Yeah, attributes are a little more complicated. I think we would have to see, like.
An actual use case for them?
something we actually want to try to solve and see how that would work. I feel like… I feel like it might get ugly.
To be honest, and you might…
**Robb Kidd (he/him)** 41:38 to get out of it.
**Matt Wear** 41:39 attributes might need to be, like, a callable of some kind, but I don't know what he will pass into it in order for it to be able to…
**Robb Kidd (he/him)** 41:49 Maybe, I could also look at the spec, and what to… scope-level attributes, are required. Are they, like, resource attributes where they're expected to be known at the beginning?
And gosh, that whole… the saga around entities, and that resource attributes actually do need to get updated in the life of a process.
I guess refresh our memories on… The instrumentation scope level attributes, and… When the spec says that they're allowed to be set, and… That would inform.
Is it something that happens at install time when that tracer's instantiated, or is it something that you could make callable so that they're dynamic?
Yeah. If…
**Matt Wear** 42:37 If they're static, they're easy. If they're dynamic, they become a little more difficult.
**Robb Kidd (he/him)** 42:40 Meow.
**Matt Wear** 42:46 But yeah, all the more reason, I guess, to do these things separately. We answered that question.
**Kayla Reopelle (New Relic, Inc.)** 42:50 Yes. Yup.
**Robb Kidd (he/him)** 43:03 I think my first two places to research this would be, what's the spec say, and what did Java do?
**Kayla Reopelle (New Relic, Inc.)** 43:09 Yes.
Alright, nice, I'm glad we talked about that.
Let's see… Okay, and I mean, that's kind of the general agenda. Is there anything anyone else wants to talk about today?
Oh, I guess one other thought I had, too, was, Matt, I think I saw a comment that you added maybe somewhere for a pull request that had just the AI-generated description, Without the checkbox on it anymore.
I forget what you said, but I liked it, and was wondering if, like, a generic response Is maybe just the best course whenever we see… someone… sorry, let me take one more step back. Last week during SIG, we talked about how we're seeing some pull requests that are missing the, like, I a human wrote this description checkbox.
And we're not really sure how we want to handle that yet when we see those.
I saw one way that Matt took was to just, like, ask someone to… I forget what you asked exactly, but something like, add it back, or, assert it, or something, use the template, maybe.
Are there other ideas, or other things that people have tried in their own repos to kind of… Just, like, get a little more human engagement back into that process.
Thoughts on that?
**Robb Kidd (he/him)** 45:01 I have thoughts. None of them are kind.
**Matt Wear** 45:06 Yeah, I don't know what I said, but I probably accidentally reviewed the PR and then realized that it wasn't checked, because I probably would have not spent much time on it.
But… I would… I would hesitate to do anything, like, automated, because I think then the bots, like, learns.
**Kayla Reopelle (New Relic, Inc.)** 45:22 Right.
**Matt Wear** 45:22 God.
**Kayla Reopelle (New Relic, Inc.)** 45:23 Yeah, yeah.
**Matt Wear** 45:25 So… what I think… generally, we should do, actually.
I think I kind of almost started doing this after I was questioning whether this person was a bot or not, and I think he's sometimes human.
But… we can request, like, reviews from Copilot, and I think we should do that for, like, first, First pass on things, and then if people did not, use the template, just, like, maybe request a review from Copilot, and be like, could you please up… Could you please use the, template? And, you know… Check the box that you're human.
**Robb Kidd (he/him)** 46:08 Yeah, follow it.
**Matt Wear** 46:09 And then… And then see what happens, and if the… and if it just stays, Stays as it is, then… we're free to ignore it as long as we want. You know, if the change is something that we do want, then we can, Engage with the robot until it gets over the finish line, but… I feel like that's… Maybe… not a bad process.
**Robb Kidd (he/him)** 46:36 I do see that we have it in agents, that… Never post AI-generated comments. Oh, comments on issues. But then it says, do not write the pull request description yourself to the bot.
prompt the user for each… the content of each section of the template. Which means, I was looking at that because, yes, I like the idea of having Copilot do a pass at Did this PR or issue follow the instructions?
And the instructions are right there in… between agents and contributing.
there's a lot of guidance there. Did you follow it? And if they didn't.
Which I guess is automation.
But it's… it's just a review. It's a review comment, rather than, like, you didn't follow the rules, close.
**Kayla Reopelle (New Relic, Inc.)** 47:25 Yeah.
**Robb Kidd (he/him)** 47:27 Is that what you were suggesting, Matt?
**Matt Wear** 47:29 That's generally what I'm suggesting, but probably… have a human come along and actually just run… run Copilot on it, and then… make that comment, and it can be kind of like a canned comment. Just because I don't want it… I don't want it to be automatic, because agents are going to be, like, checking for prompt feedback, I feel.
And I think, I think they'll learn to just check the box for the person.
A lot faster.
**Kayla Reopelle (New Relic, Inc.)** 48:01 Yeah.
**Robb Kidd (he/him)** 48:01 I know in days of your, GitHub had a way to put, Canned responses.
Into… available for maintainers to, like.
**Kayla Reopelle (New Relic, Inc.)** 48:14 Yeah…
**Robb Kidd (he/him)** 48:15 select a response that was canned, and I don't… I go into settings on Hotel Ruby Contrib, and I don't… Oh. Oh, yeah.
**Kayla Reopelle (New Relic, Inc.)** 48:24 You can do that on your own.
**Robb Kidd (he/him)** 48:28 Oh, it's a personal profile thing, rather than a repo setting.
**Kayla Reopelle (New Relic, Inc.)** 48:33 thing, but, you know, it's not hard to make a new one if you want to decide what your own flavor is, and then that maybe helps the bot if we have five different flavors of what it means to Ask for a human to write the description.
**Matt Wear** 49:01 Are we semi-happy with that approach for now? Rather than, like, Formal automation, self-automation.
**Kayla Reopelle (New Relic, Inc.)** 49:11 Yeah, I'm happy with that. I'm… wanna see how that experiment goes, and then we can adjust it if it's not.
Working out.
I think, yeah, because when we go to Copilot, I haven't really done a whole lot of Copilot reviews, I've done some.
We can…
**Robb Kidd (he/him)** 49:34 Oh, I see, there's a… yeah, that's just a little…
**Matt Wear** 49:37 Yeah, you just request… yeah.
request a balance review, I think, is a good idea on a lot of these, kind of, first-time contributors who might be bots, and also… Oof.
And also, yeah, I think it will catch, like, a lot of the, obvious things?
**Kayla Reopelle (New Relic, Inc.)** 49:58 So…
**Matt Wear** 49:59 We don't necessarily have to go through and try to find them all, and…
**Kayla Reopelle (New Relic, Inc.)** 50:04 Yeah.
**Matt Wear** 50:05 Do that first pass.
We could do the second pass, which is a little bit easier, and you… Can see if the, Contributors actually, like, still engaged with things.
**Robb Kidd (he/him)** 50:18 Oh, I will say, in my bot-assisted reviews, My bots are not particularly good at figuring out what's important to talk about.
**Kayla Reopelle (New Relic, Inc.)** 50:28 Mmm…
**Robb Kidd (he/him)** 50:29 that's only in projects where… It's been given, like, you've given it review guidance and a lot of, like.
Here's how this project worked, and here's the architecture, and here's what matters, and here's what doesn't.
That's the stuff that makes reviews. We could try it. I think we should… I'm not saying no on this.
**Kayla Reopelle (New Relic, Inc.)** 50:49 experiment.
**Robb Kidd (he/him)** 50:49 It's just…
**Matt Wear** 50:52 I requested one on one of these PRs. I think it's the…
**Kayla Reopelle (New Relic, Inc.)** 50:56 Yeah.
**Matt Wear** 50:57 unsupported log…
**Kayla Reopelle (New Relic, Inc.)** 51:03 Where'd I go?
This one?
**Matt Wear** 51:06 part of the OTLP, yeah, I was getting…
**Kayla Reopelle (New Relic, Inc.)** 51:08 There we go.
**Matt Wear** 51:09 Tired of reviewing some of these things.
Boom.
**Kayla Reopelle (New Relic, Inc.)** 51:14 Okay, and they…
**Robb Kidd (he/him)** 51:18 We do, a human… one of us going in and saying, co-pilot, do a pass, I think does commit us to evaluating the review. We have to review the review to see if it's not… Bullshit.
**Matt Wear** 51:32 Yeah, that's fine. If anything… if Copilot is recommending anything we don't want, we should resolve it, but… But yeah, I haven't had any issues with Copilot reviews. What I… have had issues with is if you have Copilot re-review, it's like, it doesn't seem to keep state between reviews.
And agents always want to find something to nitpick, and they will. And it's like you just end up in a endless… Like, nitpick effect.
**Robb Kidd (he/him)** 52:08 That's like the review comment is, not finding anything is okay.
I will still consider you have done your job.
I'm game to try it, see if it helps.
And certainly, if it's, somebody who hasn't followed the instructions, obviously, like, remove the… Thingamajig.
**Matt Wear** 52:33 Yeah, so I should have also after requesting this co-pilot review, mentioned that, hey, you changed the template, can you please use our template, and… Petess that you're a human.
**Robb Kidd (he/him)** 52:47 I will say that Tomo often doesn't follow the template.
So do we waive that for ourselves?
Named… I think… people with named roles in the project.
**Matt Wear** 52:58 I think we should hold ourselves to the same standard.
**Robb Kidd (he/him)** 53:01 I agree with that, too.
It's not all the time, but I think sometimes he just, Clears it out and puts in what he wants.
**Kayla Reopelle (New Relic, Inc.)** 53:17 I think that's reasonable.
Yeah.
Okay, yeah, like, that gives some sort of action, and yeah, as we're starting to see, Users, I think we lost that. Yeah, who are just… I hadn't seen this, like, actual codex thing appear on somebody's profile picture until this user.
**Robb Kidd (he/him)** 53:42 I'm curious about that. I think that is with the app integration, that that would show up, but it's conceivable that Yep.
I'm curious, if we go to that PR, and select one of these commits. So if you click on the commit ID of that first one.
And… nope? Okay. I thought maybe there was a cosigned or author-committer on the commit messages, but nope, it's just that the PR itself was opened through the GitHub app.
**Kayla Reopelle (New Relic, Inc.)** 54:19 Which I guess would maybe then auto… like, overwrite our pull request template? I don't know.
**Robb Kidd (he/him)** 54:26 Which is an interesting sign that Codex is not reading the agents and following the instructions.
**Kayla Reopelle (New Relic, Inc.)** 54:31 Yeah, I wonder if there's something else we need to do.
For codex, if it's a codex.
consistent thing.
**Robb Kidd (he/him)** 54:44 there are some days that I think that agents need to be… the content of AgentsMD needs to be super tight, and often not written by agents, because.
**Kayla Reopelle (New Relic, Inc.)** 54:53 Those…
**Robb Kidd (he/him)** 54:53 They're not tight instructions.
But that's just… that's fives. I don't have evidence.
**Xuan Cao** 55:05 I have a question. Do you guys all get the behind-doors credit? For the… From the, students, yeah?
**Robb Kidd (he/him)** 55:14 Do I get what?
**Xuan Cao** 55:15 The $500 credit for using the co-pilot.
**Robb Kidd (he/him)** 55:19 Oh,
**Kayla Reopelle (New Relic, Inc.)** 55:21 I haven't.
**Robb Kidd (he/him)** 55:23 really been using Copilot, so I don't know. Yeah.
I have gotten the emails about how we have, like, access to Copilot.
via our membership in CNCF at some level over the next 6 months or something.
**Xuan Cao** 55:40 Oh, yeah, I saw… I thought they already have been in. Okay, nevermind.
**Robb Kidd (he/him)** 55:48 Hmm.
**Kayla Reopelle (New Relic, Inc.)** 55:49 Yeah, yeah, but I think, I mean, like, paying attention to limits is a good thing to watch out for, because I don't think Copilot applies in the same way as, like.
other GitHub tools that are free for use for open source projects, so… I don't know where…
**Robb Kidd (he/him)** 56:03 Where would we see that?
**Kayla Reopelle (New Relic, Inc.)** 56:07 I don't know.
**Robb Kidd (he/him)** 56:08 I imagine we'd need to be admins on the projects to…
**Kayla Reopelle (New Relic, Inc.)** 56:15 Yeah.
**Robb Kidd (he/him)** 56:18 Insights. AI spend? No.
Maybe that's a question for, in the CNCF Slack to the, hotel maintainers group, like, is there a way to see In the repos that we're maintainers for, what?
Copilot's been… Looks like. So we can rein in, or go wild.
**Kayla Reopelle (New Relic, Inc.)** 56:48 Yeah, good question.
**Robb Kidd (he/him)** 56:49 I can go ask him.
**Kayla Reopelle (New Relic, Inc.)** 56:51 Okay.
Thanks.
Alright, we're 2 minutes to the hour. Anything else?
Before we… Move online.
**Robb Kidd (he/him)** 57:08 Probably not gonna be here in the next two weeks.
**Kayla Reopelle (New Relic, Inc.)** 57:10 Oh, yeah, that's a good point, yeah.
**Robb Kidd (he/him)** 57:13 Holiday vacation?
**Kayla Reopelle (New Relic, Inc.)** 57:14 We'll be here next Tuesday, technically, but, we could also cancel the next two weeks. What's other people's availability like?
**Matt Wear** 57:25 I am technically around, but I feel like OpenTelemetry… like, if I go to OpenTelemetry I.O, it says all meetings are canceled from December 21st.
**Kayla Reopelle (New Relic, Inc.)** 57:35 Okay.
**Matt Wear** 57:38 So…
**Kayla Reopelle (New Relic, Inc.)** 57:42 Alright, then… yeah. I guess we'll cancel them. Good, good catch.
Cool.
Alright, well then, I guess we'll see everyone in the new year.
So, have a nice end of your year, and holidays and such.
**Robb Kidd (he/him)** 58:02 Indeed.
Claw!
**Matt Wear** 58:05 Thanks, yep.
**Hannah** 58:06 I got it.
