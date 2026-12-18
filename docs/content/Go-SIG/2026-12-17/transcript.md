SIG: GO SIG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**David Ashpole (Google LLC)** 03:51 Hey, Florian. We'll see if there's… Many people who attend today.
So I think Tyler and Robert are both out, at least.
We'll see who else.
Process context.
**Florian Lehner** 04:35 Yeah, I've been here in August.
Already, you're about this topic, and We wanted to have some progress.
So this design doc was explicitly requested by Robert.
**David Ashpole (Google LLC)** 05:02 Great. I don't know if… I think most people are probably out between now and the end of the year.
I assume you've requested a review from folks? Yeah, okay, so this will be in my queue.
Get to it at some point.
Or maybe not till next year.
**Florian Lehner** 05:21 Yeah, no worries.
**David Ashpole (Google LLC)** 05:22 Was there anything… was there anything you wanted, like, open questions, or… Anything I can help with that's, like… Doesn't require me to understand the full… full proposal. I think I've read the OTEP as well, so…
**Florian Lehner** 05:36 There's the old tab, there's the, OTAP, SDK configuration PR from Scott already.
There is the limitation on the OBI side and the EVPF profiler for reading this, information.
And, this is… mostly the last step, bringing it into the GO dependencies.
Duh… the API is really… brought to a minimum, so that, there's not… not much attack surface, as you can think of, and, really as minimal. All the… Creating of, this, memory mapping and naming the memory mapping is happening in the code.
**David Ashpole (Google LLC)** 06:19 to do.
**Florian Lehner** 06:20 There's already also this, prototype, I would call it, and everything's happening. So, for the… for the end user that is using the SDK, the API is really minimal.
And that's…
**David Ashpole (Google LLC)** 06:36 That's…
**Florian Lehner** 06:36 idea behind it.
**David Ashpole (Google LLC)** 06:38 So it's a new module, and I assume I assume you have to actually use the module for you to get this feature, right?
**Florian Lehner** 06:47 Jesus.
**David Ashpole (Google LLC)** 06:48 that SDKs will just pick this up at some point in the future.
**Florian Lehner** 06:51 maybe at some point in the future, not now. The reasoning is also that, process context protocol, is not stable yet.
**David Ashpole (Google LLC)** 07:00 Yep.
**Florian Lehner** 07:00 So, I think as long as it's not stable, it doesn't make sense to have it by default in the SDKs.
So, users explicitly have to, use it and, put it in.
**David Ashpole (Google LLC)** 07:18 New publisher, copy options.
So it's pretty… pretty normal. Is there anything that you feel like was an interesting, like, design decision or trade-off?
**Florian Lehner** 07:30 Beyond just, like…
**David Ashpole (Google LLC)** 07:31 Obviously, the… okay.
**Florian Lehner** 07:33 You could, instead of then, I think in the document, I called it, New publisher.
One could also argue that, get or create a publisher, so different naming, and ask for a publisher if there already exists one.
This could be, a topic of discussion, but… for the… for the user-facing side, it's just really, like, naming. The functionality behind it will be the same. Yeah.
**David Ashpole (Google LLC)** 08:10 And there's not gonna be, like… there's no intention to have globals for this, right? Like, getters and setters and…
**Florian Lehner** 08:18 Not, not, not.
**David Ashpole (Google LLC)** 08:19 And, in, yeah, okay.
**Florian Lehner** 08:22 Not… not planned, as far as I know, no.
**David Ashpole (Google LLC)** 08:28 Okay.
Alright, well, I'll take a more detailed read-through, but otherwise, this seems… this seems reasonable.
**Florian Lehner** 08:35 Cool, cool, thank you.
Yeah, that's my only point. Just wanted to show up again.
**David Ashpole (Google LLC)** 08:45 Well, thank you for coming. I think it might just be us, and this might be the agenda, so…
**Florian Lehner** 08:50 No worries.
**David Ashpole (Google LLC)** 08:52 I guess we'll see everyone next year, then.
**Florian Lehner** 08:56 Right? It's…
**David Ashpole (Google LLC)** 08:56 7 after, and we're the only people, so… Is there anything else you wanted to talk about, or…
**Florian Lehner** 09:01 I think we can,
**David Ashpole (Google LLC)** 09:03 Let's adjourn.
**Florian Lehner** 09:04 You don't.
**David Ashpole (Google LLC)** 09:04 year.
**Florian Lehner** 09:05 Yeah, have a great end of your holiday, and see you next year.
**David Ashpole (Google LLC)** 09:10 Cheer.
Do you have a clip?
