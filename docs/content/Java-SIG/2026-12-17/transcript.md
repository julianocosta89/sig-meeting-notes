SIG: Java SIG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Trask Stalnaker (Microsoft Corporation)** 03:11 Hey, everyone.
Happy… Late December.
**John Watson** 03:18 I think it's mid-December, really.
**Pranav Sharma** 03:21 Hello.
**Trask Stalnaker (Microsoft Corporation)** 03:23 The last week of, I consider it, well, I don't know, the last week of December for these meetings, at least.
I have… an agent trying to figure out how to go and cancel all the OpenTelemetry meetings, so I don't have to go through and click one by one.
**Jason Plumb (Splunk Inc.)** 03:44 It's not even winter yet.
**Trask Stalnaker (Microsoft Corporation)** 03:49 Could be colder.
It could not be darker, though.
**Jason Plumb (Splunk Inc.)** 03:54 Yesterday was dark.
**Trask Stalnaker (Microsoft Corporation)** 04:15 Hmm… Alright… It was this… let's see.
Renovate Rate Limiting.
I think Jack said he couldn't be here. Yeah, I've seen this… on the… in the instrumentation repo also, but I haven't noticed it actually Not giddiness.
dependency updates?
**Lauri Tulmin** 05:03 I think it will succeed eventually.
**Trask Stalnaker (Microsoft Corporation)** 05:11 It is concerning.
I don't know.
**Lauri Tulmin** 05:16 I get the feeling that nowadays, depending on… Maven Central on a publicly hosted machine.
Isn't going to be stable.
**Trask Stalnaker (Microsoft Corporation)** 05:32 Have we… Are we?
Continuing to have those problems in the instrumentation repo?
I know we have that auto-retry, auto-rerun now, so I don't even notice usually when We have… if we did have the Maven failures.
**Lauri Tulmin** 05:57 I think it's working.
Oh.
Actually, I also haven't paid attention to, like, Why the pull requests are failing.
Or, like, Why the… Why the merges domain are failing.
**Trask Stalnaker (Microsoft Corporation)** 06:16 I, I just added something… I… moved… I added that rerun, auto-rerun workflow to… The shared workflows… And… I… Included something where it will actually track the failures… And you can go weekly, like, see a weekly report.
But I haven't actually looked at that, and I don't know where to find it. It's somewhere.
Yeah.
Oh.
Jack's not here to… Tell us if you had any… Thoughts.
So let's go, Jay.
Second topic.
Second to last topic, possibly.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 07:35 Yeah, so someone had, opened an issue to update the function as a service attributes, and there was a different PR that I merged last week that updated them, but updated them to… 140, I think?
But 145 has, it changes, like, instance to instance ID.
So, Thompson here opened this PR to update it, but, as Lauri points out, we have to do a little coordination in order to be able to bump.
SEMCOM, so… and I noticed that we're probably gonna have to do a contrib release, like, tomorrow or before instrumentation, so I'm wondering if I should revert the PR that I merged until we can sort this one out.
**Trask Stalnaker (Microsoft Corporation)** 08:22 Yeah, this is really annoying.
So… yeah, and I guess, kind of… I wanted to ask Jack a question, if, like, the… So, Jay, maybe you know, in the core repo, are we bumping the schema version with every release from Core?
Or are we kind of pinning it?
Keeping it pinned.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 09:08 I don't know.
**Trask Stalnaker (Microsoft Corporation)** 09:14 Cause this is gonna be… An ongoing problem for any… Resource attributes…
**Lauri Tulmin** 09:31 But would this also affect entities? Like, Or do entities, like, support different versions?
**Trask Stalnaker (Microsoft Corporation)** 09:40 I think entities… Each entity has its own schema URL.
**Lauri Tulmin** 09:50 So, if this thing were… an entity?
Would that solve it?
**Trask Stalnaker (Microsoft Corporation)** 10:03 That's a good question.
I know we're… we're still flattening, I think, sort of for backwards compatibility, entity attributes still get flattened into the resource attributes.
But maybe there's different role… rules than about… schema version… Yeah, maybe try that, Jay, just so that we can kind of answer that.
Question… Because otherwise, we're kind of in a… Yeah, in a pickle here.
As far as updating any resource attributes.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 10:53 Oh, God.
**Lauri Tulmin** 10:54 Nope.
Wouldn't updating a resource attribute be a breaking change anyway?
**Trask Stalnaker (Microsoft Corporation)** 11:03 Yeah… Right.
Over here, I think… Right, we pull these into the instrumentation repo.
Is that… what you're getting at, Lauri?
**Lauri Tulmin** 11:20 Yes.
**Trask Stalnaker (Microsoft Corporation)** 11:26 Yeah.
Which… Could be, I mean, I wonder if we should reconsider the for the… Modules that we pull into the instrumentation repo.
Maybe we should just move them over to the instrumentation repo?
So that we have the… accurate. We have our, kind of, versioning control and stability.
requirements.
**Lauri Tulmin** 12:10 But, like, this particular… Detector should be opt-in.
So, even if you decide to break it… Even if you decide to do a braking change, It probably isn't that bad.
**Trask Stalnaker (Microsoft Corporation)** 12:28 So, our… our versioning rule in the instrumentation repo currently is… opt-in, If it's opt-in… if the opt-in flag has the word experimental in it, Then we can break it.
If it doesn't, then we shouldn't break.
**Lauri Tulmin** 12:49 It doesn't have the word experimental.
**Trask Stalnaker (Microsoft Corporation)** 12:51 Yeah.
**Lauri Tulmin** 13:01 I think it might be easier to just add it, Let's just leave it as it is now.
And deal with it in the future, because… it probably… We'll be able to fix it short-term anyway.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 13:21 to leave it at the 140 as the instance.id.
**Lauri Tulmin** 13:25 Yeah.
Or, like, whatever the 140 version of the attribute is.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 13:30 Oh yeah, maybe it's just that instance.
Yeah.
**Lauri Tulmin** 13:33 I think it was just that instance.
**Trask Stalnaker (Microsoft Corporation)** 13:43 Yeah, I mean, it's just… It's too bad, like, though, because we could take in breaking change… with.
3.0… But… Maybe it'll just have to wait, and hopefully we'll have the whole… By then, we'll have the whole… figure out the whole entity.
thing, which… I think it's supposed to solve this problem.
Yeah, maybe you can research that for us, Jay.
If… and… because it would be nice to know that we have a… Long term, that we know where we're going with this.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 14:32 Let's see if I can convert the detector to generate, an entity instead of the resource.
Is that what you're saying? Or did I misunderstand that? Yeah.
**Trask Stalnaker (Microsoft Corporation)** 14:44 Does it… Yeah, yeah.
I think that's in a nutshell.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 14:53 Okay, yeah, I can experiment.
And I'll leave… I won't revert the other one, as of now.
**Trask Stalnaker (Microsoft Corporation)** 15:07 Has there been a release?
Since that was merged?
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 15:12 No.
**Trask Stalnaker (Microsoft Corporation)** 15:13 Okay.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 15:15 I think Laurie was… Was hoping to do one soonish.
**Trask Stalnaker (Microsoft Corporation)** 15:24 I mean, I think Laurie's… Lauri, you're suggesting we revert everything back to basically 140… Here.
**Lauri Tulmin** 15:36 I think… the current state is compatible with 140, like, this pull request is trying to push it to a newer version. Like, the fast instance ID that… That appears in the newer version.
**Trask Stalnaker (Microsoft Corporation)** 15:51 Oh, so Jay, I was, what did you want to revert, or what were you considering reverting?
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 15:58 Oh, so… so change it… so the… the PR that adds the instance, at 140, Thompson was just concerned that there would be churn, because we would… we would release contribib with one attribute, and then as soon as we could release the 145 or 146, it would then change again. So, the concern was just churn. But yeah, as it is now, it has the instance Attribute, and it is compatible with 140, so it is fine as is, except for the fact that we'll We'll change it again soon, potentially.
**Lauri Tulmin** 16:34 I guess the problem is that we can't change it soon.
Like, there isn't… there isn't churn, because we just can't change it.
**Trask Stalnaker (Microsoft Corporation)** 16:47 Yeah.
**Jay DeLuca (Raintank, Inc. – Grafana Labs)** 16:47 So I guess that solves that problem.
**Trask Stalnaker (Microsoft Corporation)** 17:00 Let's see… What order should AWS detectors be run?
**Lauri Tulmin** 17:15 So, somebody discovered that, that since the AWS detectors use this, Conditional provider that checks whether, like, one of them has already run.
But, But they don't define an order, then they basically don't actually run in the correct order, like, in the intended order.
But it seems that it's actually, like, more problematic, because, like, the suggestion was to run this EC2 provider lost, But, So it would get skipped if some other provider is run, but there are some attributes that only the EC2 provider provides.
**Trask Stalnaker (Microsoft Corporation)** 18:15 Can we not use the conditional and reverse the order?
**Lauri Tulmin** 18:23 One issue is that the EC2 provider is the one that can be harmful, because it tries to… Mmm… contact is, identity Management Service, or IMS, or whatever it is.
And, that might not be available.
I think, for example, if you're running on Lambda, then it isn't available.
Then contacting it would be pointless.
But,
**Trask Stalnaker (Microsoft Corporation)** 18:55 opt-in, we make that opt-in on the Java agent.
**Lauri Tulmin** 18:59 Yeah, like, all the AWS things are opt-in.
I feel like a… What the EC2 detector sets is are, like, the host attributes.
Which, I think… A kind of, like, We kind of have to offset them, because, the agent, has, like, this default detector for host attributes. If you're running inside a container, it will get the host attributes for the container.
Those actually shoot before the machine.
So, only the EC2… Detector can't actually correctly set them.
So, like, completely skipping it, Might also be wrong.
So I guess it could require some sort of, like, complicated ordering, in the sense that, like, If you're running on Lambda, or something like that, the… Where the EC2 vector won't work.
then you would want to skip the EC2 detector.
But otherwise, you'd probably want to run it.
**Trask Stalnaker (Microsoft Corporation)** 20:21 Oh, I see, so… If, there are cases where you want to opt into it, the AWS detectors, but you still don't want that, metadata call, that two-second delay, I think we cap it at…
**Lauri Tulmin** 20:39 And if you're running on, I don't know, ECS, then you would want to get the values from the ECS detector, not the EC2 detector.
**Trask Stalnaker (Microsoft Corporation)** 20:52 Do we need to bundle it all up into one AWS resource detector?
**Lauri Tulmin** 20:58 No, I think it isn't, like, that bad. We just somehow need to figure out, like, some sort of… Correct ordering.
Which detector… wins.
**Trask Stalnaker (Microsoft Corporation)** 21:38 I can look at it, I don't know if I'll have any… Great Ideas.
Hmm.
Did you have a current?
proposal.
**Lauri Tulmin** 21:57 I think I wrote something there, but later realized that what I wrote probably isn't completely correct.
**Trask Stalnaker (Microsoft Corporation)** 22:26 If only it were so easy.
Alright, I'll try to take a look also.
Anything else?
For our agenda today?
**Lauri Tulmin** 22:59 I guess, next instrumentation release is also…
**Trask Stalnaker (Microsoft Corporation)** 23:04 Oh, the 2… yes, we owe a 2X release.
Anything else that we need to backport?
Or should I just cut it from whatever we've got in the maintenance branch?
**Lauri Tulmin** 23:24 I think it isn't, like, that easy currently, it's, like, I think we first need to do a contrary release.
**Trask Stalnaker (Microsoft Corporation)** 23:34 Oh, yes, I forgot the whole, we're stuck because of the… Okay.
**Lauri Tulmin** 23:41 First to the country release, then, Then we also need to merge the SDK update pull request.
I cherry-picked everything that went into the main Branch.
**Trask Stalnaker (Microsoft Corporation)** 23:59 Yes.
**Lauri Tulmin** 24:00 there was, like, one issue. I had to disable one test, I think.
After we get the contrib updated, then it should be possible to enable that test again.
I'm pretty sure there are still some things that we have to backboard.
it seems that, like, because of the cradle build scripts changed mostly, I think.
currently all, like.
**Trask Stalnaker (Microsoft Corporation)** 24:30 Yeah.
**Lauri Tulmin** 24:31 All the backboards fail.
**Trask Stalnaker (Microsoft Corporation)** 24:35 Yeah.
Maybe I should, change our backport, to be a, AI… backport.
It does pretty good, with, I don't know if you've seen with… the… you can have GitHub resolve your merge conflicts now?
Let's pick one, that has merge conflicts.
Let's see here… Resolve conflicts.
Can tell it to fix them.
You can even tell it to watch, and ongoing, fix them.
The limitation is it has to be a branch, an upstream branch.
But anybody, any approvers in this repo can send upstream branches just with your, prefixed with your… GitHub.
username.
**Jason Plumb (Splunk Inc.)** 25:43 I have a question about that. Do you have this setting to delete, Branches, after they merge, turned on?
**Trask Stalnaker (Microsoft Corporation)** 25:52 I think so… Yes, we definitely do, because otherwise we'd have Renovate branches piling up everywhere.
However.
**Jason Plumb (Splunk Inc.)** 26:04 Now, the renovate might delete its own.
**Trask Stalnaker (Microsoft Corporation)** 26:08 Let's see… what we've got… Just to automatically delete head branches.
**Jason Plumb (Splunk Inc.)** 26:14 Okay.
**Trask Stalnaker (Microsoft Corporation)** 26:16 But that said, there's definitely a lot of abandoned PRs that now, yeah. We've got a lot of branches here, probably, that are Trask dash…
**Jason Plumb (Splunk Inc.)** 26:28 Yup.
**Trask Stalnaker (Microsoft Corporation)** 26:29 But…
**Jason Plumb (Splunk Inc.)** 26:30 I'm starting to see this in Android, and we don't have that thing turned on yet, so it's even worse. Oh, okay. Yeah. I'm just being a little bit paranoid about release branches being impacted by that. If we do patches out of a release branch, what does that look like? And I think we're fine, but I just… I needed to think through it a little bit.
It's good to have this as existing prior art, though.
**Trask Stalnaker (Microsoft Corporation)** 26:55 Yeah, that's why I was, comfortable with this, it… So, in the admin repo.
**Jason Plumb (Splunk Inc.)** 27:04 There's.
**Trask Stalnaker (Microsoft Corporation)** 27:04 setting now the allow approver branches.
**Jason Plumb (Splunk Inc.)** 27:07 Okay.
**Trask Stalnaker (Microsoft Corporation)** 27:07 So, that only allows you to push with one of those aliases.
**Jason Plumb (Splunk Inc.)** 27:12 Right.
We have that turned on for Kotlin and for Android.
**Trask Stalnaker (Microsoft Corporation)** 27:18 Yeah, so that… that's been working well. I definitely need to clean up some of these abandoned…
**Lauri Tulmin** 27:27 I guess the only option is to ask your AI agent to delete those branches.
**Jason Plumb (Splunk Inc.)** 27:33 Yeah, be bold.
**Trask Stalnaker (Microsoft Corporation)** 27:35 Yeah. Mick, I think that's fine. What do we have updated?
That's interesting.
Oh, I probably pushed their commit. I'm like, how did they push, but I… They're the author, but I pushed it.
Yeah, just like I have, Agent right now going and, canceling all the… deleting all the meetings for next week.
Delete, delete, delete. What can go wrong?
**John Watson** 28:18 Hi everybody, I have to drop, but I want to say happy holidays, and I'll see you all in the new year.
**Jason Plumb (Splunk Inc.)** 28:24 Have a good one, Watson!
**Trask Stalnaker (Microsoft Corporation)** 28:25 Yeah, let's just call the meeting here.
Yeah. We're good.
**John Watson** 28:29 That also works.
**Pranav Sharma** 28:32 Happy Holidays!
