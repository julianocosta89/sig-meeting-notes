SIG: Java SIG
Date: 2026-12-10
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 01:46 Hello, hello.
**Jason Plumb (Splunk Inc.)** 01:51 Hello, hello?
**Trask Stalnaker (Microsoft Corporation)** 01:57 Rick 10th, alright, let's…
**John Watson** 01:59 Looks like everybody's using the template to fill stuff in, rather than the actual agenda.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 02:06 Well, the problem with the actual agenda is that it doesn't exist until someone takes the template and copies it for a particular date.
I should do that.
**Trask Stalnaker (Microsoft Corporation)** 02:22 Yeah, well, let's… Get started, release day tomorrow.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 02:31 Yes, this is my, solicitation for… Any PRs that I should be watching, that should get in, that, I haven't been paying attention to.
because there's 43 open PRs, and… It's hard to keep a handle on everything, so some stuff slips through the cracks. If you know anything that needs to be merged, let me know.
Alright, I think this is, interestingly, I think this is, like, theoretically the latest in the month that we can have a release.
Because the way December worked out,
**Trask Stalnaker (Microsoft Corporation)** 03:19 Tuesday was the first.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 03:21 Tuesday was the first day of the month, so we had to wait a whole 6 days before the first Monday of the month, and then the following Friday.
**Trask Stalnaker (Microsoft Corporation)** 03:35 If nothing else about the release, let's, let's talk, hey!
Auto-configure V2.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 03:44 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 03:44 declarative configuration first?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 03:48 I don't know about declarative configuration first. I don't know specifically, like, all the sets of things I would want to change, but I was just… I was thinking about, like, why we've been averse to, to doing major versions, and I agree with them. Like, right now we have, like, a mono version, like, all their modules in the repo share the same version, and we really don't want to, do a major version for the API. And we… I would also say we really don't want to do a major version for the SDK either. Like, I don't want to do that.
But there's another way to do versioning, which doesn't involve, like, the, like, the… breaking that, that mono version assumption that we have, which is, like, you can start publishing a new package, a new module with, like, a V2 in the package name itself.
**Trask Stalnaker (Microsoft Corporation)** 04:41 Yes.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 04:42 So you publish to different package coordinates.
And, like, so, you know, in that case, we could maintain, like, auto-configure the V1 package, and this new package side by side with each other for some period of time, and then, you know, we have done this in the past, where we eventually stop publishing a package. So we're not making a breaking change to it, we're just like, you know, we mark it as deprecated, and then we stop publishing it.
And you can continue using it, you know, as long as you want, that old package version. And so.
It just occurred to me because I came across an issue where somebody was noting the, the difference in the OTLP protocol default, difference between the Java agent and, you know, the base auto-configure, and, you know, the reason for that, right? So, you know, there's a number of things in AutoConfigure that we don't like, and that difference with the Java Agent's default protocol is one of them, but, you know, I've listed a couple of other things here, and if I dug deeper, I'm sure I could find, like, another 5 to 10 things that I would adjust with AutoConfigure's API or implementation, if I could.
And so, yeah, I just wanted to, like, kind of throw out that idea and see what folks thought.
**John Watson** 05:57 I mean, this is the way OkHTP has done stuff, right?
like, they have a whole separate set of coordinates for version 2. I can't even remember anymore.
I will say I find it extremely confusing.
To have to figure out what the new coordinates look like when going to do an upgrade like this?
At least I have.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 06:27 too.
**John Watson** 06:28 I have in the past, like, when you have to go change coordinates rather than just change a version number.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 06:35 Yeah.
Yeah. Jackson does it too, and, like, one of the benefits of doing this, published to multiple coordinate locations is that, you can… you can have both on your class path at the same time.
That's why Jackson did it, I think. They, like, did it this major version bump, and they didn't want to, like, you know, cause dependency version hell, by forcing everybody to, like, choose between V2 of Jackson and V3 of Jackson, and so their V3 of Jackson is a separate artifact coordinate, so you can just have both on your class path at the same time.
**John Watson** 07:10 Yeah, one downside is automated tooling Won't pick up that you have a new, like, a major version to bump to.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 07:19 Yeah, yeah, it's like… Yeah, I'm wondering if, so… It's not something you do… it's not like an upgrade you make in an automated way, it's like a conscious choice you're making, like a… it's like a code change, like akin to adopting, like, a new dependency in the first place.
And I guess that matches, because we'd have, like, you know, behavioral and API breaking changes as well, so, like, you know, it's not a… you… I don't think most people… it would be sufficient to have Renovate or Dependabot do an automated update, because we'd be breaking their API.
**Trask Stalnaker (Microsoft Corporation)** 07:57 But at least you get notified.
That there is an update.
Is the… I… is the… benefit Only… is it only to keep the mono version on the repo?
Because, I mean, like, certainly for, like, an OKCP or a Jackson, the dependency hell is, you know, probably one of the big reasons there, since it's a transitive dependency of so many things.
But the auto-configure… do we… like, I… tend to think of the SDK as not being A dependence… transitive dependency that much.
And auto-configure probably even less, unless we're thinking of, like, components that implement those interfaces, maybe…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 08:56 the interface is being, like, the SPIs, and that's actually a consideration here, is that the SPIs are a separate package, and, like, there's kind of a question, which is, like, do you… Do you keep those SPIs the same? Can you get away with keeping those SPIs the same, and keeping one SPI module, and just having two auto-configure modules that, like, consume the SPIs in a slightly different way?
Or maybe consume different SPIs, but, like, all the interfaces are just published from the same package.
come… Yeah, it's a good question, like, so, like… Yeah, you know, I guess the… it's like… how irksome, how irritating is the… are these, like, things in auto-configure that we wish we could change? And if they're irritating enough, like, you know, should we consider a major version bump for auto-configure, and then, like, what shape does that auto… that major version bump look like? Is it, like, breaking the monoversioning policy or publishing to a new artifact coordinates? Those are just, like, sort of ways you accomplish that.
**John Watson** 10:10 Yeah, and if we… if we went to V2, we would also need to decide how long we're going to support V1.
as a whole separate… just because we're… it doubles the amount of… I mean, it's only two… only one of the zillion packages we publish, but… Does mean we're maintaining two going forward.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 10:28 And it's a pretty important one, so, I think the spec has guidance on this. Weren't we just talking about this, Trask?
**Trask Stalnaker (Microsoft Corporation)** 10:35 Yeah.
I mean, I'm… I'm a very strong proponent that, that maintenance only means, security fixes.
Not, like, anything that has been broken for eternity and happens to get just some edge case that's discovered, we wouldn't backport that.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 11:03 Yeah, so, okay. Yeah, that's the debate we were having in the spec, is like, you know, there is language in the spec, and I found it here, about… what it means to… what your obligations are to support, like, an older API version. And I think they're not just referring to, like, any API, but specifically the… the, like, you know, the API, the interfaces themselves of the instrumentation API.
But… Like, we were debating whether, you know, maintenance of any sort of previous major version includes just bug… just security fixes, or security fixes and bug fixes, and how relevant that is today with, like, LLMs finding just, like.
You know, huge numbers of bugs in every component imaginable, and just, like, how kind of burdensome that is to keep that guarantee that you're going to backport all bug fixes.
but in terms of API backwards, like, support, it talks about 3 years.
And again, that's for, like, API. I don't… I don't know if there's any… oh yeah, and then it says SDK support will be maintained for a minimum of one year after the release of the next major SDK version. So I think maybe we could, like, say the auto-configure is, like, an extension of the SDK, so we would have to double support for… for one year.
And then, you know, I agree with Trask about, like, you know, support means security fixes.
Rather than security and bugs.
**Trask Stalnaker (Microsoft Corporation)** 12:41 So I think main… I mean, I guess there's a couple options there for, what we've done in the instrumentation repo for major version, maintenance releases is, you know, we have a branch.
This would be a little bit different because it's… I mean, you could have a branch, but you'd want the publishing step to only publish the auto-configure Module on that, like, the old version.
Or you could just… you could double, Have both in your source tree at the same time, potentially for a year.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 13:23 I would probably… I'd probably lean on that.
Rather than a long-lived… branch.
And… but then I guess our tooling would have to… our release tool, I would have to sort of account for that.
And have special provisions.
**Trask Stalnaker (Microsoft Corporation)** 13:42 Yeah, and I mean, I've always, I mean, I like the mono version, but I always kind of figured that at some point, we're going to have to Break that, like, just from flexibility, like, doing things like this, or… The more stuff we have stable, the more, like, those… we're gonna want to… I don't know, I guess maybe thinking contribib more, I was thinking, or instrumentation repo even, like, we don't… I guess instrumentation repo, we're kind of on a cycle, so… Yeah, the core repo's a little tough, because you… want… Most of the stuff, you don't want to have a major version bump.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 14:35 Yeah, most of the stuff.
**Jason Plumb (Splunk Inc.)** 14:39 I wanted to just… maybe it's obvious, but, respond to Watson's comment, which I agree with, that it… that having a version number that doesn't match the V2 thing, like, oh, I need version 1.39 of V2, like, that is confusing and will remain…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 14:55 Oh, yeah.
**Jason Plumb (Splunk Inc.)** 14:55 An alternative to that is instead of calling it V2, because V2 is really just a symbolic label, it's just a name, that you could just… you could actually just use a different name.
So, if it wasn't V2, if it was something else, like, I don't wanna… I don't wanna say next, how many projects have I been on that had next?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 15:14 Yeah.
**Jason Plumb (Splunk Inc.)** 15:14 again, that kills me. So not next, but maybe, you know, something that suggests that it's the current one, or even just a code name. I know people hate code names too, but I think that works.
**John Watson** 15:27 Label it Omega, so you can never do one afterward.
**Jason Plumb (Splunk Inc.)** 15:30 There you go.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 15:32 What were your kind of like…
**Jason Plumb (Splunk Inc.)** 15:33 Coming backwards.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 15:35 It's like, you need, like, a synonym for auto-configure, like…
**Jason Plumb (Splunk Inc.)** 15:39 Yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 15:39 More accurately reflects what it's trying to do now.
**John Watson** 15:43 I mean, we should follow the current administration called SuperConfigure.
**Jason Plumb (Splunk Inc.)** 15:47 Worst idea I've heard all week, Watson.
I mean, I don't hate the name, to be honest.
**John Watson** 15:55 Oh my god.
**Jason Plumb (Splunk Inc.)** 15:58 Yeah, so, like, there's some prior art there, like, with HTTP client becoming HTTP components, I mean, that's maybe a structural change as well, not just purely naming, but… like, the Jakarta thing was also, I think, an example. I don't know. Anyway, we could reconcerve V2, and if that's a different name, then I think the versioning problem goes away.
**John Watson** 16:19 They changed pa- they changed the base package, right?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 16:24 So, now that you all are talking, you've got me thinking about just, like, other ways to accomplish this, and, like, like, so, we have this API within the auto-configure package, which is, like.
auto-configured OpenTelemetry SDK. That's like the public API surface area for this. You could introduce an alternative entry point for the module, deprecate that old one, and have the new API entry point Reflect the API structure you want, reflect the behavior you want, and maintain the old entry point as, like, deprecated indefinitely.
And then, I guess, like, what would happen is, like, the Java agent when it wants to adopt this new, you know, the new behavior of the new API entry point, which maybe includes, like, the default, the default OTLP protocol and other shit, then it can just, like, internally change the API that it's calling, and do that in a major version if it's going to have, like, impacts on its users.
That's actually… That might be, like, the best of both worlds, because then we get to punt this mono version.
Problem down the road further. Or breaking the monoversion problem.
**John Watson** 17:44 Yeah, and you could actually do the Jakarta thing in that case, so just putting it in a different… package…
**Jason Plumb (Splunk Inc.)** 17:52 And what's nice about the deprecation is it's obvious to anyone using it what the other… what they should be. Like, it's not confusing that you have two, and, well, which one should I use? It's like, well, you can't… if you try and use this one, it's gonna tell you to use the other one.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 18:05 Yeah. And the API surface area is kind of small, so it's not like… it's not crazy inconvenient to maintain that original API entry point indefinitely. Like, we still have freedom to adjust the internals to reflect however we want them to be.
Like, you know, maybe we reuse some between the old API entry point and the new API, or maybe… maybe we create, like, a copy of the internals based on whatever we deem is appropriate, but…
**John Watson** 18:31 Or maybe you, maybe you implement the old one, re-implement the old one as a bridge from the new one, or something like that.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 18:38 Right, yeah, it's… I guess it depends on how… Like, how the.
**John Watson** 18:41 How semantically different, yeah, how semantically different they are, yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 18:49 All right. Well, this has been a good conversation, some stuff to think through.
**Trask Stalnaker (Microsoft Corporation)** 18:58 Cool.
Moving to the next topic, Grafine, anybody want to claim this topic, or did I… was this indentation? This was indentation problem of mine, right?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 19:13 Yeah, that… that was me. That was just one of these other deficiencies with current auto-configure.
Is that, you know, right now it's sort of like a wrapper with a, like, decision fork on whether it's going to use system property, environment, variable-based config, or go down the declarative config path, and that's not, like, reflected in the API entry point, so… Yeah, anyways, we can move on.
**Trask Stalnaker (Microsoft Corporation)** 19:40 Cleverchuk. Hey!
**cleverchuk** 19:43 Hey, so yeah, that's the prototype PR for the proxy, spec.
So, basically, asking people to review it.
And, I think… It needs to… two people to say that they… they're gonna merge it for the… For the spec one to move forward.
So… Yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 20:18 Oh, we had a proxy options.
**cleverchuk** 20:21 No, we do.
**Trask Stalnaker (Microsoft Corporation)** 20:32 Sorry, what was that? We… So, there is.
**cleverchuk** 20:34 We have a proxy option, but we don't have a way to configure it.
**Trask Stalnaker (Microsoft Corporation)** 20:40 Oh, via declarative config?
**cleverchuk** 20:42 Yep.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 20:42 Oh, and also, it looks like it's not… available for GRPC either.
**cleverchuk** 20:48 Right.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 20:50 Okay, I understand now.
**Trask Stalnaker (Microsoft Corporation)** 20:54 Is there a technical issue with supporting gRPC, or it just wasn't implemented yet?
**cleverchuk** 21:01 The other thing that I found was, the OKHTTP.
Client?
That it sends the… hates… H2 prior knowledge to the proxy.
And the proxies know, HTTP2 compatible, so it can't mess it up.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 21:30 Okay, yeah, so GRPC assumes H2, and the proxy might not support H2.
HTTP2.
**Trask Stalnaker (Microsoft Corporation)** 21:43 Is that an issue with the… Authentication…
**Jack Berg (Raintank, Inc. – Grafana Labs)** 21:51 I don't think so. That sounds like an issue with, like, that's,
**Trask Stalnaker (Microsoft Corporation)** 21:55 Setup.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 21:56 Yeah, like, so there's this whole class of things where, like, the client makes assumptions about the OTLP server, and if those assumptions are wrong, there's no way to, like, gracefully fall back.
And it's things like, you know, the server requires authentication, but the client didn't provide it. The server has, like, a max request size, but the client exceeds it.
And… and other things of, like, that shape, and this seems to be, like, one more of those. It's like, you know, the… like, the client is trying to configure a gRPC proxy, but the proxy it's connecting to, like, doesn't support gRPC, which requires HTTP2, and so, like.
I guess too bad. It's not on us to try to gracefully degrade, it's on you to get your proxy and OTLP server better configured.
**Trask Stalnaker (Microsoft Corporation)** 22:47 And, so in your PR here, the… you have implemented this for both HTTP and gRPC?
**cleverchuk** 22:57 Yes.
**Trask Stalnaker (Microsoft Corporation)** 23:04 And so this… Back… Has there been… okay, no discussion on this.
Back…
**cleverchuk** 23:13 I just turned those two ready for review this morning.
**Trask Stalnaker (Microsoft Corporation)** 23:17 Oh, okay.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 23:19 the SPAC PR as well?
**cleverchuk** 23:21 Yeah.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 23:22 Okay.
This seems pretty reasonable to me.
Especially because I think the, like, the URL, username, and password properties that you're defining here are pretty… pretty general purpose, and not something that, like, sort of you've invented.
Like, that's gonna be the key to getting consensus, is just, like, sort of, codifying in schema form concepts that are already widely adopted and, you know, sort of exist across languages and HTTP clients and stuff.
So… Yeah, I would have to do, like, a little bit more research on proxy configuration to make sure that this is, like, the best way to encode these.
**cleverchuk** 24:06 assumption.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 24:07 But, like, you know, on first read, it seems reasonable.
I would encourage you to add this to the spec agenda.
Just, you know, for better or worse, the spec repo is like the Java repo and other repos in the sense of, like, there's a ton of PRs, and not everything gets attention just because there's so much noise, and so going and talking about it synchronously at the spec SIG is a good way to get people to look at your stuff.
**cleverchuk** 24:37 Okay, thank you.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 24:38 But I can look at it, you know, and like I said, I think I'll agree with most of it, but, you know, my review won't be enough to get it through. You'll need to get consensus from other people as well.
**cleverchuk** 24:52 Sounds good.
**Trask Stalnaker (Microsoft Corporation)** 24:58 Yeah, for what it's worth, I agree, it seems, on first glance, it looks… Very… looks straightforward and good.
We have hit the end of the agenda.
I did just notice Cijo's here. Hi, Cijo! Haven't seen you in a while.
**Cijo Thomas (Apple Inc.)** 25:18 Hey, hello.
**Trask Stalnaker (Microsoft Corporation)** 25:20 Anything we can help you with here? Are you,
**Cijo Thomas (Apple Inc.)** 25:23 No.
**Trask Stalnaker (Microsoft Corporation)** 25:24 at Java people on your new team?
**Cijo Thomas (Apple Inc.)** 25:26 Yeah, just, like, trying to learn or relearn Java after a while.
**Trask Stalnaker (Microsoft Corporation)** 25:32 Nice. Yeah.
**Cijo Thomas (Apple Inc.)** 25:33 You'll see me, quite often. I just got, like, some approvals and all to work on this, so… You'd see me here in the next few weeks.
**Trask Stalnaker (Microsoft Corporation)** 25:43 Fantastic.
**Cijo Thomas (Apple Inc.)** 25:44 Yeah, there won't be any PRs, because my ECCLA is a bit complicated. I had to revoke it and re-sign with new employer, so it takes some time.
But yeah, I will be around. You'll definitely see me in Java, for sure.
**Trask Stalnaker (Microsoft Corporation)** 26:06 Cool. Alright, last chance for… oh, Jay has a, Town Crier.
I think we kind of… hunted on that for now. I think I still, I still like it, I think possibly we could do… The idea would be to not require it, only require it for, Or to make it optional.
at least we could build up some things, and then we could build… I don't know.
**John Watson** 26:49 Can you remind us what the heck this even means?
**Trask Stalnaker (Microsoft Corporation)** 26:55 Yeah, let's go to… Repo that's using… it's a changelog management.
**John Watson** 27:05 Okay, that's… that's all I need to know. Cool.
**Trask Stalnaker (Microsoft Corporation)** 27:07 Yeah, so it's following this format, one file per… Change, and then you auto-build up the changelog at release.
**Jay DeLuca** 27:23 I think right before I went on leave, we were talking about putting it into the agent, and then I saw that the PR was closed, so I just wasn't sure if… If we had made a decision one way or the other.
**Trask Stalnaker (Microsoft Corporation)** 27:34 Is it… did I close it?
Apparently I did.
Closed.
I had… I have too many… draft PRs open, too many PRs open in this repo, so… Oh, and this timeline, I have not.
**Jason Plumb (Splunk Inc.)** 27:58 The timeline is not going away, right? They're gonna keep it inverted forever, probably, right? I'm trying to get used to it as well.
**Trask Stalnaker (Microsoft Corporation)** 28:04 Yeah, so…
**Jason Plumb (Splunk Inc.)** 28:06 I mean.
**Trask Stalnaker (Microsoft Corporation)** 28:06 I'm getting a little bit more used to it, this being first, but what I haven't gotten used to is that there's not… like, you don't see.
**Jason Plumb (Splunk Inc.)** 28:12 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 28:13 like, it was closed, right? You have to go to this other.
**Jason Plumb (Splunk Inc.)** 28:16 Yeah, it's frustrating.
**Trask Stalnaker (Microsoft Corporation)** 28:19 I don't… Frickin' know… At the bottom, there's a thing, looking… and the timeline.
**Jason Plumb (Splunk Inc.)** 28:27 time.
**Trask Stalnaker (Microsoft Corporation)** 28:27 this, and you get the timeline, but I don't know how to get that without…
**Jason Plumb (Splunk Inc.)** 28:32 Going to the bottom.
**John Watson** 28:34 Is it not the pan… is it not that panel, the panel button?
I thought that panel button had… Upper right corner.
**Trask Stalnaker (Microsoft Corporation)** 28:41 Right. Keep going.
**John Watson** 28:43 That one. Isn't that where…
**Trask Stalnaker (Microsoft Corporation)** 28:45 Hey, John Watson! There we go.
**John Watson** 28:48 No, it's super… it's super annoying and hidden, yes.
**Trask Stalnaker (Microsoft Corporation)** 28:52 Oh, maybe…
**Jason Plumb (Splunk Inc.)** 28:53 Maybe just worse?
**Trask Stalnaker (Microsoft Corporation)** 28:57 I mean, I get the idea of trying to not… Reduce the noise.
here, but I feel like there's certain events, like closing PRs.
Linking from other PRs, also, you don't see here anymore.
I don't know.
Meh.
**Jason Plumb (Splunk Inc.)** 29:18 Yeah, I'm… that's where I'm at.
It's like they took the thing that we all assumed was the timeline, and they made a different timeline.
**John Watson** 29:26 Speaking of which, Jason, you… I ran into April Leonard at the dentist the other day.
**Jason Plumb (Splunk Inc.)** 29:32 Nice!
**John Watson** 29:33 I was giving her a hard time about GitHub, downtime.
**Jason Plumb (Splunk Inc.)** 29:36 She's like, I don't work on that.
**John Watson** 29:38 She's like, well, she works on Copilot.
**Jason Plumb (Splunk Inc.)** 29:41 Profile it, yeah.
**John Watson** 29:41 He likes the director for co-pilot, or a director for co-pilot.
**Jason Plumb (Splunk Inc.)** 29:45 Yeah.
**John Watson** 29:46 Anyway…
**Jason Plumb (Splunk Inc.)** 29:47 That's awesome. I haven't seen her in forever.
**John Watson** 29:49 No, I hadn't either. It was very random. We were, I mean, we were at the dentist in Big Pink, because so that, you know, that's how we ended up chatting.
**Jason Plumb (Splunk Inc.)** 29:57 Nice.
**Trask Stalnaker (Microsoft Corporation)** 30:00 Oh, we're, we're gaining, The more we chat, the more the agenda grows.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:08 This is just a ping to you, Trask. I'm sure this has gotten lost in the noise, but back a long time ago, when you were adding support for complex attributes, or merging complex attributes into the base attributes definition, you… we did some stuff to make sure that, like, hey, if you're using a value type attribute that is representable as a simple type.
That we convert it to the equivalent simple type in the backing attributes, and we miss some.
We didn't do that all the way, and that's what this PR does.
**Trask Stalnaker (Microsoft Corporation)** 30:40 I will review it.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 30:42 That's all.
**Trask Stalnaker (Microsoft Corporation)** 30:49 Alright, now we're at the end. And we're right at the half hour mark.
So, enjoy… enjoy your half hour.
**John Watson** 30:57 Do we have any cancellations coming up for the holidays that we should just make sure we get off the calendar?
**Trask Stalnaker (Microsoft Corporation)** 31:04 Yeah, we're gonna shut down all OpenTelemetry meetings…
**John Watson** 31:10 Like, the last two weeks of December or something?
**Trask Stalnaker (Microsoft Corporation)** 31:12 Yeah…
**Jason Plumb (Splunk Inc.)** 31:13 Yeah, there's a PR…
**Trask Stalnaker (Microsoft Corporation)** 31:15 Is there PR?
**Jason Plumb (Splunk Inc.)** 31:16 Or an issue, maybe an issue.
**Trask Stalnaker (Microsoft Corporation)** 31:18 Yeah, I think it's Pablo… 21st through the 1st.
**Jason Plumb (Splunk Inc.)** 31:29 Only 15 thumbs up.
**John Watson** 31:30 So we have one more meeting, then, before that, right?
**Jason Plumb (Splunk Inc.)** 31:35 next week.
**John Watson** 31:38 Yep, okay.
**Jason Plumb (Splunk Inc.)** 31:39 And 3 isn't anticipated for January, right?
**Trask Stalnaker (Microsoft Corporation)** 31:44 I know.
**Jason Plumb (Splunk Inc.)** 31:45 Not holding you to that, obviously.
**Trask Stalnaker (Microsoft Corporation)** 31:48 I was hoping to get it out this year. Oh, okay.
**Jason Plumb (Splunk Inc.)** 31:52 Do you think it's gonna happen still?
**Trask Stalnaker (Microsoft Corporation)** 31:54 I don't know. Okay. I don't know.
**Jason Plumb (Splunk Inc.)** 31:55 Yeah, that's cool.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 31:57 Wait, one more thing before we go. The GC… ZC meeting was yesterday, and they were asking us to share OTEL Unplugged with our respective SIGs. Let me put a link for that in the calendar, or in the meeting notes, if I can find it.
Okay, okay, it looks like there is no note, the link that I can share, at least Ted didn't provide one.
But, OTEL Unplugged is happening at the end of January in Brussels.
Again, and so it's the type of thing where it's… It's attached to Fostom, so if you're in Brussels and Fostom are interested in going to Fostom, you can, like, stay an extra day and go to Hotel Unplugged. It was pretty fun last year. I'm not a big conference person, but I liked it better than others, so…
**John Watson** 32:48 What's… what are the dates?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 32:50 I will get, an actual, like.
**John Watson** 32:54 And can I get someone to pay for it? That's a better question.
Aside from me.
That sounds like a no.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 33:03 I don't have any.
**Trask Stalnaker (Microsoft Corporation)** 33:04 Something to take up with your employer, I would.
**John Watson** 33:07 My employer… my employer does not support me. You know, they… this is basically… this meeting is what I'm…
**Trask Stalnaker (Microsoft Corporation)** 33:13 Hour a week, yeah.
**John Watson** 33:14 what I guess.
**Jason Plumb (Splunk Inc.)** 33:14 There's… there's some vendor, I thought, that's doing, like, a huge offsite, like, that's, like, bumping up… is it Grafana that's maybe doing it, and they're bumping up against Fostim on purpose in Brussels?
**Jack Berg (Raintank, Inc. – Grafana Labs)** 33:26 Yeah, we have, like, a… it's not a huge off-site, it's, like, a department off-site, and, like, Grafana's globally distributed, and so, like, when some people are attending something nearby, they, I don't know, they try to reduce the overall travel expense to be able to double dip when possible.
So cute.
**Trask Stalnaker (Microsoft Corporation)** 33:47 Oh, I found the… I found, a link, finally.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 33:52 Wait, I shared the link. Is my link not correct? It says Fostom2027.
**Trask Stalnaker (Microsoft Corporation)** 33:57 Oh. Oh, you put it in the chat, gotcha.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 34:00 Oh, oh, yeah, yeah.
**Trask Stalnaker (Microsoft Corporation)** 34:01 Yes, yes.
I was looking for the Slack notice.
Alright. 3, 2, 1.
**Jack Berg (Raintank, Inc. – Grafana Labs)** 34:14 See ya.
**Jay DeLuca** 34:15 Yeah.
**Trask Stalnaker (Microsoft Corporation)** 34:15 I…
**Jason Plumb (Splunk Inc.)** 34:16 I…
