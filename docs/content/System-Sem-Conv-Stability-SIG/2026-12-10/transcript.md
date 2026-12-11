SIG: System Sem Conv Stability SIG
Date: 2026-12-10
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Roger Coll** 03:33 Hate, hate…
**Braydon Kains (Google LLC)** 03:41 Hey, not sure if we're gonna… Got anybody else today or not?
**Igor Peschinskii** 05:50 Right.
**Braydon Kains (Google LLC)** 05:51 Hey, can you hear us now?
Destiny again, and yours?
**Roger Coll** 06:41 Okay, guys, I don't know why, you know, I think you can hear me, but I cannot hear you, sorry.
this Zoom thing, it's, A bit annoying.
Yeah, sounds good.
I don't see… Any topic on the agenda, so…
**Igor Peschinskii** 07:35 Yeah, I…
**Roger Coll** 07:35 Yeah.
**Igor Peschinskii** 07:36 I have one issue to discuss.
We can do it, like, in Slack.
**Roger Coll** 07:43 Alright.
**Igor Peschinskii** 07:44 this one.
**Braydon Kains (Google LLC)** 07:45 Alright, works for me.
Old.
Look at this, and if you want to start a… If you want to start a thread, we can talk about it there.
**Igor Peschinskii** 07:54 Yep.
**Roger Coll** 07:55 I can hear you now, finally. Yeah, sorry.
And… Either way, it's fine for me. If you wanna discuss it a little bit now, or we can do it async, and it's all good.
**Igor Peschinskii** 08:14 Yeah, it's, like, nothing special.
In the system detector, we need to identify that we are in the container to skip the host ID attribute detection in this case, because… Right. In the container, we cannot, like, reliably detect it.
And I'm just trying to suggest the way we… Can identify from within the containers that we are in the container environment.
And the idea is to reuse the approach that is already used in… different SDKs, to determine the container data ID attribute.
So basically it's, like, looking into the… Mountain for fail.
And… From the mountain for trying to find out.
that… ATC hostname or some other files are mounted.
And most likely it means that… We are in the container environment. But, like.
what I'm trying to do is to, like, limit the scope of this.
feature.
And… specifying the semantic conventions for the host ID that we are identifying on the Docker, Portman, Creole, and ContainerD environments.
I'm not trying to… Like, identifies something more.
Rare, or… Like this, because… These methods that I'm proposing is not suitable for every possible containerized environment.
Existing.
**Roger Coll** 09:56 Okay.
So… so you mean that there's some container runtimes that, Let's say they don't provide this information from Mount Info, or… Yeah.
**Igor Peschinskii** 10:12 Like… Sometimes it's even hard to… to tell whether it's a container environment, or a virtual machine, or something in between.
We know for sure that Docker and Portman is continuing alignments, and it's… it's, like, the… Most use cases we can imagine.
So the approach is the same as we're doing with the host ID definition. When we're saying that the cloud environment that we are supporting is AWS, Google, and Azure.
So, we limit the scope, it simplifies the implementation, and we can probably add something, like, if we… if we will need.
will be the request, we can, like, expand, the implementation.
**Roger Coll** 10:58 Okay. That, to me, sounds good, and I guess the idea of this issue is just to explain this approach in the semantic conventions for host ID, and then just Implemented for these runtimes on the resource detector, right?
**Igor Peschinskii** 11:16 Yeah, I… like… I think that it is better to… write it down in the semantic conventions.
Because I can imagine that this change may be, like, disputable, and I don't want to explain it each time I'm trying to implement it in each SDK.
So, yeah, that's what I'm trying to do. And I have a draft PR, This one.
Hmm… like, if you're okay with the, like, the proposal, I will make, this PR, like, ready to review.
**Roger Coll** 11:55 Oh, sweet.
**Braydon Kains (Google LLC)** 11:55 I think I'm… I'm good with the proposed… method.
I think the only thing… I'm wondering is, Should we… so, when we're in a collector context, specifically.
The host matrix receiver has… it recognizes these environment variables for, like, you can redirect it to look at the mounted PROCFS, so that when you're reading from, like, the mounted… from, like, these mounted paths.
Then, in this case, you know you're reading the host, and you can report it as if you are the host.
I don't know if there's a semantic conventions-y way that we… that we could somehow say, like.
Here's where you look for… stuff mounted from the host. Like, maybe it is just reading from mount info or something, but… If there was a way… a standard way we could say something like that, even if it was, like.
you should recognize this environment variable in your instrumentation that says where to find the host's Etsy or something.
I don't know if that's… feasible, necessarily.
Maybe I'll… I'll comment down on the issue. I like… I like what's here.
**Igor Peschinskii** 13:15 So the point is, it's not… Always the same path where you can… Find the mount info, or…
**Braydon Kains (Google LLC)** 13:23 Yeah, the, the… so… The way it works with the host metrics receiver is we… we… We allow a container to monitor information about the host by telling them, like, take your slash proc and mount it onto the, like, onto just some path on your container.
**Igor Peschinskii** 13:46 And…
**Braydon Kains (Google LLC)** 13:47 You tell us where that is, and then we'll pretend that that's the root, and read slash proc from like, a slash host FS.
Directory that's mounted on the container.
**Igor Peschinskii** 13:59 Yeah, I see.
**Braydon Kains (Google LLC)** 14:01 Now, those mechanisms are… for, like, telling the collector are all specific to the collector and specific to GoPS Util. So, those exact instructions are probably not suitable for semantic conventions, but if we could say some kind of… Semantic conventions special, like, hotel underscore environment variable.
That can somehow let any instrumentation in any language know, like.
Like, in whatever environment you are.
And then, like, whether you're… whether you're a container or whatever you are.
pretend that your route is… it's kind of like a CH root, like, pretend your root is this instead, and look at slash proc and slash etc from here as a prefix.
It would then at least get us away from… Needing to cater to any possible, like, niche container runtime that might Handle mounts in different ways, or have different paths.
But I don't think we've ever done anything like that before, either, so… It would be… we'd be blazing a trail a little bit.
**Igor Peschinskii** 15:17 Yeah.
Do you think it's needed in the container detector? Because it uses the same, like, mounting for a file.
to look for container ID.
**Braydon Kains (Google LLC)** 15:28 Yeah, the only… the only reason I feel differently about the system detector is that, like, there are people who take an OTEL collector, and they monitor… they monitor their actual VM host.
But, like, from a containerized Like, collector by doing this sort of, like, Mounting the host.
whatever thing. So the system detector, saying that the system detector is looking at the host, but you're, like, CH routing to it first before looking for all the host information, and then treating that as if It's the machine. Like, it allows the system, like, the system detector to… To actually detect the system and not inadvertently detect the container it's on.
**Igor Peschinskii** 16:11 Yeah, makes sense.
**Braydon Kains (Google LLC)** 16:15 if we were only concerned about the collector, then, like, we could just… we could… I think add that as an option to the system detector config.
But presumably we want to have some sort of general way to tell people in semantic conventions how to do this in whatever language you're writing instrumentation in.
**Igor Peschinskii** 16:37 Got it.
Yeah, okay, thanks. Can you, like, follow up on the issue with this comment?
**Braydon Kains (Google LLC)** 16:44 I will… I will comment basically the same thing on the issue and see if we can… Agree on… agree on something, or whether it's worth it at all.
**Igor Peschinskii** 16:53 Yeah, okay, thanks.
**Braydon Kains (Google LLC)** 17:01 the topic I was gonna bring to this meeting, which I think I was… I was hoping Donald was gonna be here since he's mostly working on this, but I think we're not… we should pause on stabilizing system.network metrics. So these are the ones that, like, come from slash proc slash net about network interfaces. And the reason is that the network Semconf group that I'm also working with, they want to move network interface into being an entity.
Because they want to be able to collect more information about interfaces, and right now, the way we have it is system.network metrics all have the interface name as a dimension on the data point, and we want to change to, like, reporting network interface metrics onto a, like, interface entity, like, all in the resource.
So we're pro- we're probably going to… Once they're ready, we're probably gonna deprecate system.network.
Net metrics, and move over to network.
The network namespace version of essentially the same metrics, but reporting.
Per network interface as a resource.
So I'll… I'll post the same in the Slack, just so everyone… Is up to date on that.
**Roger Coll** 18:13 Maybe if you can comment that on the PR for RC. I think Donna already moved some network metrics.
from RC2 development back, because of that, but maybe we'll double-check everything, it's… It's… it's over.
**Braydon Kains (Google LLC)** 18:33 Okay, yeah, I'll check again.
**Roger Coll** 18:38 Cool, thank you.
Okay, so I just added the topics on the agenda, Anything else, or we can wrap up earlier today?
**Braydon Kains (Google LLC)** 18:54 that was… that was all I had.
**Igor Peschinskii** 18:57 Named it.
**Roger Coll** 18:59 Cool, and thanks for attending, guys. Well done.
**Braydon Kains (Google LLC)** 19:02 Thanks. Talk to you later.
