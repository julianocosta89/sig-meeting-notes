SIG: Collector SIG (EU/ET)
Date: 2026-12-16
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Jade Guiton** 05:26 Alright, we're… I've missed past time, so… Suggest we get started.
Do we have any updates regarding Stability Phase 1, any of the issues on the board?
I'll take that as a no.
You're right.
**Mikołaj Świątek (Elasticsearch B.V.)** 05:57 Yeah, this is just an FYI.
If anyone's interested, because, we had, PR that wanted to fix a, status… well, it's not exactly a status. There's a slight resource leak involving, State machines used for event status tracking, when you have… Cotton… Partial configuration reload on, in the sense that we never clean up the state machines for components which disappeared. If you're reloading everything, this just gets recreated from scratch, so it doesn't exist in that case. But if you're only reloading partially, you keep the state machines for components which no longer exist.
Which is a simple… pretty simple problem, I would say, but the request that's trying to fix it has kind of become a… a place where me and Matthew are discussing how this should kind of work end-to-end throughout the system, because status aggregators in Contrib also have this problem, where they need to decide where they can drop… completely drop information about a given component, and something that we're, I think.
coalescing on in there is to have a special status signal, a special new status, which is, as of right now, it's called removed, but I don't think we're really married to any specific terminology here. The idea is basically that Only the component graph really knows what's running and what isn't running, so what we would like to… and components can lie or be wrong about this… this particular bit, so… so what we're trying to do is, Is have something that only the graph can emit, and that is, like, a definitive statement that this component no longer exists, no matter what else happens, you know, until it has actually grown away.
And that's it. I don't really need any decisions from anyone, I just wanted to bring it up in case anyone has an interest.
In this topic, and wants to make their opinion, known.
**Jade Guiton** 08:19 Okay, thank you.
Could you, so I'm confused why… There's a contrib package that would care about which components are alive at any given time.
**Mikołaj Świątek (Elasticsearch B.V.)** 08:32 It's the status aggregation. It's a thing that's used by, the HealthCheck extension, and also by the… by OpAMP.
Yeah, because in car, we only emit per component statuses, but those, like, upstream consumers actually build, like, a full status graph, including pipelines and so on, and they also would like to know.
whether something actually exists or not. This is, like, technically possible right now to be able to tell based on, like, you might be… you might say, if you get a stopped status, that means this component doesn't exist anymore, so you can… you can just remove it.
But this is true right now, and that might not be true in the future. As in, there's also, like, a proposal to do configuration reloading on… on, like, individual components via an optional interface, and in that case, it might be possible that a component's going to stop, have its config reloaded, and then start again as the same thing, under the same ID, and then with the same… Values. So we don't want to tie this, like, notion of whether a component exists at all to… to whether it's, like, stopped or not.
Essentially.
Is the…
**Jade Guiton** 09:50 Yeah, that makes sense.
Yeah, it would definitely be nice to be able to observe the reloads with op-amp.
**Mikołaj Świątek (Elasticsearch B.V.)** 09:58 Yeah, that's kind of… that's kind of the idea, and we want to… so, like, it's not really strictly related, like, the… Partial reload work is not really related to that exactly, but they're kind of, The design decision makes a difference for both of them, so we're trying to make it so that they are both served well without making the whole thing excessively annoying. I think the new status might be a little bit disruptive, but I don't think it's going to be very disruptive.
**Jade Guiton** 10:35 Okay, that makes sense.
**Mikołaj Świątek (Elasticsearch B.V.)** 10:41 Yeah, that's all I had. If you want to see and, you know, get into the conversation, which we might eventually have to actually move to an issue, because you kind of randomly started it under the pull request, you know, it's in there, it's not really very long or complicated, I think.
That's all I had.
**Jade Guiton** 11:05 Right?
And that's the only thing on the agenda. Does anyone have any impromptu… of… Points or questions to bring up.
I'll take that as a note, so… Alright, thank you, everyone, for coming.
Okay.
**krajo (Grafana Labs)** 11:35 Happy New Year.
**Jan Korona** 11:38 Goodbye.
