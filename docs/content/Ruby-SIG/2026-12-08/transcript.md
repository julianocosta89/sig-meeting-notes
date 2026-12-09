SIG: Ruby SIG
Date: 2026-12-08
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Kayla Reopelle (New Relic, Inc.)** 02:25 Hello.
I'll give it, I guess, one more minute to see if… Matt's gonna join us, too.
**Xuan Cao** 02:40 Oh, sorry, can you say again?
**Kayla Reopelle (New Relic, Inc.)** 02:43 Oh, I'm just gonna see, or I'll get started. Let me share my screen.
I think this is the right one… Okay… So I know Rob can't join us today.
Oh, there's Matt. Hey, Matt.
**Matt Wear** 03:04 Boom.
**Kayla Reopelle (New Relic, Inc.)** 03:08 And Hannah's out too, so I think this is everyone, unless we have any special guests.
Yeah, Spec SIG meeting today.
Matt, were you able to go today?
**Matt Wear** 03:24 Yes, I was there, So, yeah, I think… the… The biggest things were the trace continuation strategy. I feel like that's the first that I've seen of that. It's an OTEP.
But basically, er, is it an OTEP? It's not an OTEP, it's just a request.
I guess that is an OTAP. Boom.
So this is basically, like, trying to solve the problem of when you're making an external HTTP request, should you actually propagate your contacts or not?
**Kayla Reopelle (New Relic, Inc.)** 04:11 Mmm.
**Matt Wear** 04:12 And… Yeah, it's a complete can of worms, if you ask me.
But yeah, and I think there was… Some question as to, like, how much of that could actually be solved by by, like, sampling, perhaps, or the sampling API, or do you need this new API?
Because they're They're suggesting, like, a new API. Whatever that is, I feel like it's going to, It's gonna be a lot of work.
if this actually, ends up getting accepted, I think it'll be a lot of work to actually kind of, like.
I don't know, establish this as something that we actually want to do.
**Kayla Reopelle (New Relic, Inc.)** 05:02 Interesting.
**Matt Wear** 05:06 And then… yeah.
There's this other can of worms that, David Ashpole was talking about, about the… advisory parameters versus dynamic attributes, I don't know if we need to worry too much about this at this point in time, but I think Oaths.
Yeah, it's like there's this context scoped attributes, which… I guess, has that… I think that has actually merged. I don't know if anybody's actually implemented it yet.
Oh.
But I think that's, basically, you should be able to define, like, you know, within this block, all these attributes are, you know, in scope, and they should be added to all telemetry, and I think that creates some… Boom.
Some issues with the advisory attributes, and kind of… So, allow listing that… happens with, With metric attributes currently, and… Yeah, this is just trying to, reconcile all of those, I guess.
**Kayla Reopelle (New Relic, Inc.)** 06:23 Okay.
Interesting. Well, yeah, I think… With it being metrics.
Yeah, I agree, we don't probably need to worry about it right now, but good to be aware of the worms.
As the cans are opening.
**Matt Wear** 06:39 Yeah.
**Kayla Reopelle (New Relic, Inc.)** 06:42 Okay, great. Well, thank you. Yeah, good to know about those things. Was there any… did either of these two did you want to touch on, or you think we're good?
**Matt Wear** 06:52 I mean, there is that issue about SDK maintenance, It's basically… I think people did not like the wording None.
On this, but… Oof.
Yeah, having it… LTS period, I guess, on… it must be the SDK, like, if we make an API bump.
whatever SDK is, like, the… of… is on the previous API and needs some long-term support.
**Kayla Reopelle (New Relic, Inc.)** 07:32 Bruton.
**Matt Wear** 07:34 I think People were having issues with the fact that it says bug and security fixes.
I think… I think people were open to it just being security fixes, but… Bones.
**Kayla Reopelle (New Relic, Inc.)** 07:51 Interesting. Okay, well, yeah, I don't know if toys… would support something… Like that. I mean, maybe, if we just… Forcibly change the version, but, I don't know if we're going towards an API major version pump anytime soon, though, so…
**Matt Wear** 08:09 Yeah, it seems like this is probably all future.
Hopefully far, far in the future, but…
**Kayla Reopelle (New Relic, Inc.)** 08:19 Okay, cool.
Yeah, don't have anything on our agenda today.
So, there was a core pull request open for the release. I'm leaning towards closing this one and waiting a little bit, because I think there are… some PRs I'm ready to approve on the Metrics SDK, but just hadn't done the box and the merge yet. So, I'm leaning towards yeah, just waiting, and then running this release later in the day. How does that sound to you guys?
**Matt Wear** 08:58 Sounds good to me.
Vogue.
**Kayla Reopelle (New Relic, Inc.)** 09:02 cooking.
And I think…
**Matt Wear** 09:04 I didn't add anything to the agenda, but if anybody wants to hear a little bit about component providers and and config properties.
**Kayla Reopelle (New Relic, Inc.)** 09:13 Yeah.
**Matt Wear** 09:14 Hmm.
**Kayla Reopelle (New Relic, Inc.)** 09:14 Let's go. Do you want to share your screen, or do you want me to keep sharing?
**Matt Wear** 09:18 I think you'd share, that's fine. There's… but yeah, basically, we have declarative APIs, or declarative config support, but it doesn't support, like, custom components, like custom resource detectors, or… Or anything like that. So this is an attempt to make that possible.
So, basically, the way to do that is there are, kind of, providers for… for the different kind of extensions, like a span processor provider, like a resource detection provider, and if you want to, have a custom one.
You just, need to subclass the right kind of provider type, give it a name, and then give it a create.
bugs.
Method.
And the create method takes properties, which is kind of like the config for, like.
Your processor, and then it takes, like, a components argument, which allows you to construct kind of, like, nested components for something, if it has, like, a nesting. A lot of them, you can ignore the ignore components, so you'll see components ignored quite a bit.
But for, like, a processor, for example, that, It has an exporter… it has a nested exporter, so you need to use components to kind of build that nested exporter.
So… That is the idea, and then, this just wires it in to declare our config, that there's actually a registry of the… components that, There's a registry of the custom components, so when we go to wire those in through declarative config, we can look them up there.
**Kayla Reopelle (New Relic, Inc.)** 11:24 Okay, great.
Nice, I wasn't aware of this concept yet in declarative config, but this is… This seems really helpful for expanding it.
**Matt Wear** 11:35 And… And yeah, so the other thing, I guess, that I should mention is that, There's a config properties, and this will be useful for, not… not just declarative config, but if you want to click that, that will take you to… there's actual spec for this.
And, it… Should provide access to, the, kind of, the config block for something by name.
And you should be able to look up scalars, like… kind of, yeah, scalars, or, like, arrays of… of objects, or, basically there's… there's these type getters,
**Kayla Reopelle (New Relic, Inc.)** 12:23 that.
**Matt Wear** 12:23 Allow you to kind of look up things from… Obs.
from the YAML config, and it will do some validation on them.
And, this will also be useful and necessary. It's like a prerequisite for us being able to support instrumentation configuration from declarative config.
And, so this is part of the configuration API, if you notice here on the, spec.
So… that's part of that PR, is that there's the beginnings of config API, -oh.
**Kayla Reopelle (New Relic, Inc.)** 13:01 Nice.
**Matt Wear** 13:03 So it kind of follows the same… the same conventions as every other kind of unstable API that we've added, it's like, it's its own gem.
Oh.
And… there's no… I don't think there's… there's no globals on it right now. The config provider wants to be a global when that is there.
But Config Provider will come with, That would come with the instrumentation config. It's not needed for, for the, component provider.
APIs.
So basically, Someday, when we do an instrument, or when we do add declarative config for instrumentation.
Instrumentation should be able to get a handle on, like, a global config provider.
**Kayla Reopelle (New Relic, Inc.)** 14:04 Mmm.
**Matt Wear** 14:05 Look up its, configuration through the config provider.
**Kayla Reopelle (New Relic, Inc.)** 14:11 Meetings.
**Matt Wear** 14:12 return, I believe, config properties.
**Kayla Reopelle (New Relic, Inc.)** 14:16 Okay.
**Matt Wear** 14:18 So… So yeah, there's not a full configuration API in that pull request, there's just the config properties part of it, because that's what's needed for, The plugin component provider.
**Kayla Reopelle (New Relic, Inc.)** 14:36 Okay.
That's just the SDK side of it. So is this… New… they're both in the config gem, the API and the SDK.
**Matt Wear** 14:49 Config API is its own, kind of, Tableau.
**Kayla Reopelle (New Relic, Inc.)** 14:53 Yeah, okay, cool.
Great.
**Matt Wear** 14:58 And then, the other thing is… While I was working on this, I realized that we're pretty inconsistent about, like, where exceptions can be raised, and where we just log errors.
So I, opened up a follow-up PR to this, that, Yeah, that, that kind of standardizes this, and we… we fail fast, so we raise an invalid configuration, and the idea is not to crash the customer's app, but the idea is that this is actually what we already do in our configurator. The configurator, will… so, yeah, so with declarative config, we kind of have… We have parse, and then we have configure, so… parse can raise, but then configure is a place where we can, rescue, I guess, exceptions, and then log at that higher level.
If that makes sense? So, yeah, it cleans up the code a lot to be able to raise an invalid configuration lower down, and then be able to rescue this higher up, and then do your logging there.
So that's kind of the… the idea here.
**Kayla Reopelle (New Relic, Inc.)** 16:21 Nice.
That sounds good.
**Matt Wear** 16:25 And… and yeah, the… the reason I think that we can do this, and that it's a good idea, is that's how the configurator already works, is that it will rescue, and then it will… It will send any of the errors through, like, the, I forget what we call it. The error callback? The error handler, the global error handler, I think, maybe?
**Kayla Reopelle (New Relic, Inc.)** 16:50 Let me call it.
**Matt Wear** 16:51 what?
**Kayla Reopelle (New Relic, Inc.)** 16:57 Nice. Yeah, I think bringing the config… Gem into alignment with our existing configurator, especially with how it handles errors, makes a lot of sense.
And if the spec for config doesn't say anything different, then… Then, yeah, the line.
**Matt Wear** 17:15 Yeah, the spec for config actually says fail fast, so it also brings us in line with the spec.
**Kayla Reopelle (New Relic, Inc.)** 17:21 Wonderful.
**Matt Wear** 17:23 So yeah, I feel like this is always kind of like a battle, and one that we kind of, don't always… know how to handle, I think, when we're working in Hotel Ruby, because we don't want to crash apps.
But… I think… so sometimes we end up… Never raising an exception and always logging, and you kind of do that… And if you do that kind of, I guess there's situations where you can… You can raise and rescue, like, at a higher level, and if you can do that, we probably should.
Kind of having all of the… The logging spread around, you know.
**Kayla Reopelle (New Relic, Inc.)** 18:05 Yeah, yeah.
That makes sense. And yeah, config is so connected, I think, to startup that… If we're, you know, failing then, if there are things that stop an application, too, like that, it's probably more helpful for the user.
**Matt Wear** 18:24 Yeah, and, most users will kind of… I guess, if you look under changes, there's parse and create. So parse and create can raise, but configure is kind of the convenience method that you kind of wrap all those in, and configure will rescue. So you won't… Boom.
So you won't crash the app, but you will kind of spew out all of your logging, to the… or you will send all of your errors to the global error handler and spew out your logging there.
And then, users can get whatever feedback they want to from Paris and Create.
**Kayla Reopelle (New Relic, Inc.)** 19:09 Awesome. Alright, thanks for opening those.
**Matt Wear** 19:14 No problem.
**Kayla Reopelle (New Relic, Inc.)** 19:17 And I also see this percent decoded headers. Are these two… These two more a priority, or what do you think about…
**Matt Wear** 19:26 So… that is actually a bug fix.
**Kayla Reopelle (New Relic, Inc.)** 19:30 Okay.
**Matt Wear** 19:30 It's pretty simple, so,
**Kayla Reopelle (New Relic, Inc.)** 19:34 Oh, and I've already proved it, Xuan. Cool.
**Matt Wear** 19:37 comed.
I feel like that would be a pretty easy review if anybody wants to look at it. Xuan already did, thank you, and…
**Kayla Reopelle (New Relic, Inc.)** 19:44 Nice.
**Matt Wear** 19:48 And yeah, I did… Yeah, sorry, Xuan, for taking so long, but I did finally make a pass through your metrics PRs, and I merged a couple of them, and I think I had just some, like.
maybe some light comments on some of the existing ones.
**Xuan Cao** 20:10 Yeah, no worries, I'm, also updating the… the… the rest of the PR.
I'll also address your comments as well. Thanks.
**Matt Wear** 20:20 Cool.
**Kayla Reopelle (New Relic, Inc.)** 20:22 Great.
Yeah, I'm… started making a pass this morning, and we'll keep looking at the… I'll privilege the ones that have already been approved, And then… yeah, we'll do a release this afternoon with what comes in.
**Matt Wear** 20:46 Cool.
Yeah, I guess the other thing, while we're on all this, is we did talk about this add declarative config for meter provider a while ago.
**Kayla Reopelle (New Relic, Inc.)** 20:57 Yeah.
**Matt Wear** 20:58 We said if it didn't merge for a while, that maybe we should, consider.
**Kayla Reopelle (New Relic, Inc.)** 21:06 Yep.
I think… Yeah, and it's gone through the stale. It does look like there's some merge conflicts.
They're probably pretty small.
Matt, I think if you… if you fix those, then I can… Add this one. Maybe we'll take care of this one before the new ones that were opened.
**Matt Wear** 21:29 Cool. Yeah, that sounds good. I'll take care of the merge conflicts.
**Kayla Reopelle (New Relic, Inc.)** 21:32 Okay, great.
Alright, anything else on the core repo before we move to Contrib?
**Xuan Cao** 21:49 just a question about the, spec alignment for the metrics and the law. Are we going to do a next round of, discrepancy check for… Yeah.
**Kayla Reopelle (New Relic, Inc.)** 22:04 Yeah, we should do that.
I have the prompt, so I can… Run that, and open that up today.
And then, we can go through it.
Next week, too, if there's any questions on that.
**Xuan Cao** 22:35 Is there, like, a threshold to make… It's stable, or, we have to be 100% aligned.
**Kayla Reopelle (New Relic, Inc.)** 22:44 So, we… The recommendation is that we meet all of the must requirements in the specification. The mays, the shoulds, those are lower priority. It also should only be the musts for the stable specification, so if something is a must in development, then we don't need to Prioritize that.
So I think all of the issues were created related to the stable musts with some other labels for the things that were less, priority. But, I'll rerun it with just that, Kind of, like, technical committee requirement in mind, and avoid maybe making any new issues for… Things that might come up related to developments, or… Mays or shoulds, unless it seems like it's something… Everyone else has implemented.
But once we get all of the stables done, and I think through the same update, I will update the compliance matrix as well. Like, once all of those boxes are checked, I think we can open the issue to get the technical committee to start to review it.
And then they might have other things that they notice, and so we'll make more issues as follow-ups for that as that comes up.
**Xuan Cao** 24:04 Okay, thank you.
**Kayla Reopelle (New Relic, Inc.)** 24:06 Yeah, thanks for asking.
Alright, okay. So, contrib… we've had a lot of new contributors lately.
Opened up a lot of new PRs, it's a big release.
That's coming out, later today.
We've had more new, like, HTTP client request duration metric stuff come up. I almost have a pull request ready to add the server, request duration server metric for rack. There's just a few other things I want to clean up before I open it.
But I'll post a link to that in the Hotel Ruby channel when that's ready.
Because I think that would… solve a big gap, for metrics users, and it's nice since RAC is really the only place where we need to add that metric.
It should have a decent impact for people who want to use it.
I wanted to have it ready today, but that just did not happen.
Let's see… Don't know if there's anything else in here in particular… I wanted to call out… Is there anything… Anyone else is interested in for Contrib that we could look at together?
**Xuan Cao** 25:32 I have one, but not… not that important. I just, but it's very, interesting. If you look at the PR, if you… you can scroll down a little bit.
If you see other dogs, if you open one of them, you see it's just all created by the agents.
Yeah,
**Kayla Reopelle (New Relic, Inc.)** 25:53 All of these.
**Xuan Cao** 25:53 I'm not against using that, but it's… Clearly, it doesn't really… Doesn't, pass this, I'm human still, so…
**Kayla Reopelle (New Relic, Inc.)** 26:03 Yeah, yeah Yeah.
I guess… I… yeah, I could go either way on this, like, we could… just close it. If we don't like how it reads. It has been sitting in draft for a while.
But it is… It is kind of funny to see the two together. What do you guys think about pull requests like this?
**Xuan Cao** 26:37 I'm okay with this, since it's, like, a very small change, and then it only changes the documentation. I use AI to do the documentation all the time.
I just… I just find it's very, interesting, to see, this kind of, because, it even… it even shows some of the session ID, You know, I mean, I even tried to open this search engine to see what I can find, but yeah, it doesn't show me anything, but it's just very interesting, yeah.
**Kayla Reopelle (New Relic, Inc.)** 27:10 Yeah.
That is interesting.
Hmm.
Yeah, yeah, and I don't, I don't know what draws someone to submit a bunch, like, I wonder if they're a user, or if they just saw this, or… How they came to find it.
I guess, yeah, I think… I'm not sure about these refactors, necessarily.
It's something I think I need to… think about it a little more. There were just too many other PRs last week.
But, I don't know if we need them?
And… Yeah, I think they're both related to kind of moving things from Some sort of common library to just the instrumentation that's using them.
But also a first-time contributor, so… Things… things to think about.
**Matt Wear** 28:34 I also don't know what to do on a lot of those, to be honest. It seems like… I don't know.
It's like, we're not really asking for any of this work.
**Kayla Reopelle (New Relic, Inc.)** 28:44 Yeah.
**Matt Wear** 28:45 And, like, I feel like if it… I feel like, you know, anything that… is, like, our focus, we should pay attention to. I feel like anything that is… adjacent, or possibly not part of our focus, or not moving us really forward, I feel like we're fine to kind of… Ignore these, or even close these, just because…
**Kayla Reopelle (New Relic, Inc.)** 29:07 Yeah.
**Matt Wear** 29:07 Saying, like, thank you for trying to fix this, but we don't… we don't care.
**Kayla Reopelle (New Relic, Inc.)** 29:11 Which, I guess, is maybe complicated. I didn't realize that, that someone… On the approver's team opened the issue.
**Matt Wear** 29:23 So yeah, if that's the case, then… Then maybe we need to… at least talk this out on the issue, I guess.
**Kayla Reopelle (New Relic, Inc.)** 29:36 Yeah.
**Matt Wear** 29:36 worry about the PRs.
**Kayla Reopelle (New Relic, Inc.)** 29:39 Yeah.
does seem like the next step. And, like, all of these docs things, like, they were all connected to easy ones that we opened for ContribFest, so I think… You know, that was… Something requested, and they are pretty easy to review.
But, yeah, yeah, well… get a conversation going. Is this one also connected to an issue? Yes.
Interesting.
Okay.
Alright, any other thoughts on Contra before we move into auto instrumentation?
Okay, and then anything here to share?
**Matt Wear** 30:40 I did…
**Xuan Cao** 30:41 Yeah, sorry, just one update before we jump to the, so the new, the new release is out, the… yeah, and then the new image is aligned to the SDK here, but that's it.
**Kayla Reopelle (New Relic, Inc.)** 30:51 Grape.
**Xuan Cao** 30:51 Sorry, go ahead.
**Kayla Reopelle (New Relic, Inc.)** 30:53 Okay, cool. So that release is ready.
So then… I guess, what are… what are you thinking about this PR now, that… that… Stuff is out.
**Matt Wear** 31:06 I know Xuan had a comment on it, about doc, which was actually valid, and I, and I just fixed it.
**Kayla Reopelle (New Relic, Inc.)** 31:20 I don't know how this is working. My UI got changed today. But cool, that sounds good.
So is it ready for another review? Oh, there it is.
**Matt Wear** 31:37 Yeah, I mean, probably just that, concurrency issue.
take a look at that, but, I was able to… reproduce it.
with some tests.
Actually, so they failed before the change, and they are now passing.
**Kayla Reopelle (New Relic, Inc.)** 31:58 Nice.
Cool.
Okay, anything else we want to talk about today?
Sounds good. Okay, well, yeah, thanks everyone for your work on config and metrics. It's great to see those projects moving forward. And… yeah, hopefully we'll… Get some clarity on… AI and other… Contributions to contribute soon.
**Matt Wear** 32:51 Oh, yeah, and I keep meaning to help out Morick and Trim.
**Kayla Reopelle (New Relic, Inc.)** 32:55 Oh, it's all good. It's all good. There's already… I think we have so many balls in the air compared to how many people we have on the project, so… I'm grateful for the growth wherever it's happening, you know?
**Matt Wear** 33:11 Damn.
**Kayla Reopelle (New Relic, Inc.)** 33:19 Cool. Okay, well, yeah, lots, lots of stuff to do, so… We'll get going on that, and talk to you all next week, if not before.
**Matt Wear** 33:30 Thank you.
**Kayla Reopelle (New Relic, Inc.)** 33:31 Bye.
**Matt Wear** 33:33 Right?
