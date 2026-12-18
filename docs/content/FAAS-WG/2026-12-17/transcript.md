SIG: FaaS WG
Date: 2026-12-17
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Tyler Benson (Mainwave)** 02:18 Are they James?
**James Thompson** 02:19 Hey.
**Tyler Benson (Mainwave)** 02:24 Having a good, holiday season?
**James Thompson** 02:27 Yeah, it's alright.
**Tyler Benson (Mainwave)** 02:54 Here, Raphael.
**Raphael RM Manke** 02:57 I don't know…
**Tyler Benson (Mainwave)** 03:02 How was re-invent?
**Raphael RM Manke** 03:04 It was very good.
I don't know, have you been there as well?
**Tyler Benson (Mainwave)** 03:10 I went there a couple times when I was a Datadog, but I haven't been in a long time.
**Raphael RM Manke** 03:16 Yeah.
It is, very… my favorite conference, but that might be also because I'm also an AWS hero, so we have very close connections with the service team, so this is a good opportunity to meet them in person.
**Tyler Benson (Mainwave)** 03:31 Huh, yes.
**Raphael RM Manke** 03:34 And this year, we had also a booth at Dash Hero, so it was a win-win.
**Tyler Benson (Mainwave)** 03:40 Nice, yeah.
Any favorite sessions?
or announcement?
**Raphael RM Manke** 03:46 I did not attend any sessions, I had my own session, talking about durable functions and open telemetry plugin, which I was building together with the Lambda team.
Yeah, and the other time, I was either meeting service teams or at a booth.
**Tyler Benson (Mainwave)** 04:03 Cool.
**Raphael RM Manke** 04:10 Do you know AJ Steubenberg from Datadoc?
**Tyler Benson (Mainwave)** 04:14 I know him, and I'm, I believe he just left Datadog.
**Raphael RM Manke** 04:20 Yeah, he's going to Anthropic now.
**Tyler Benson (Mainwave)** 04:23 Anthropic, nice. That doesn't surprise me.
**Raphael RM Manke** 04:33 Yeah, I also talked to the Lambda team about their web functions.
And they're gonna do open telemetry support for web functions, whatever they call open telemetry support.
And that will probably need some adjustments in resource detectors and some things, so… looking forward to their support in January, or at least what they plan to do.
**Tyler Benson (Mainwave)** 04:58 Cool.
That sounds exciting.
Do you know, is AJ gonna be doing, DevRel there, or, doing software development?
**Raphael RM Manke** 05:13 Software development is something core services…
**Tyler Benson (Mainwave)** 05:19 Cool. Yeah.
**Raphael RM Manke** 05:20 So something in the platform, I guess, so nothing necessarily customer-facing, and not necessarily observability.
**Tyler Benson (Mainwave)** 05:28 Okay.
Hmm.
So where's the rest of, your team?
We've got…
**Raphael RM Manke** 05:41 I mean, worry?
**Tyler Benson (Mainwave)** 05:42 Yeah.
**Raphael RM Manke** 05:46 Yeah, I feel bad now that he joined the company, I think his time… for this, sick is a little bit less now.
**Tyler Benson (Mainwave)** 05:57 Yeah.
Gotta help him make time for that.
**Raphael RM Manke** 06:03 Trying.
No, he said he's not gonna join… oh, he's on PTO, even.
**Tyler Benson (Mainwave)** 06:11 Oh, okay.
**Raphael RM Manke** 06:19 So, I would have only one small topic, I was… informed by some of our customers that there are some warning logs, because of the… in Node 24, that the instrumentation is adding this callback, wrapper handler.
And that is, that is producing warning logs for some of the customers, so I have in the JavaScript Contrib repo a PR open, that is, using the… Non-callback wrapping mechanism.
Instead, if there is no callback provided by the customer, so… That is the only topic that I would have here to share, maybe someone from the JavaScript Contrip could have a look at it.
**Tyler Benson (Mainwave)** 07:13 So, we're not, are you saying it's on the… in our repo, or… Okay, it's in the last…
**Raphael RM Manke** 07:23 It's not any Lambda repo, but it is for the Lambda runtime, because it's the Lambda instrumentation, so it is a PR.
**Tyler Benson (Mainwave)** 07:28 on the chain.
**Raphael RM Manke** 07:29 is contrab.
**Tyler Benson (Mainwave)** 07:32 Do you want to post a link to it in the meeting notes?
**Raphael RM Manke** 07:35 Yes.
**Tyler Benson (Mainwave)** 07:58 And then, so I'll try and take a look at that, and then if, James, you want to talk about your topics?
**James Thompson** 08:08 Yeah, so there's two topics, from my side. Resource detection.
with the telemetry API, because we've now merged the resource detector processor in.
Right? With the build tags and all that.
Do we need to be doing resource detection in the telemetry API?
Because the processor will just add… Do we have one definition of resource, or do we have two?
**Tyler Benson (Mainwave)** 08:42 When you say two definitions of the resource, does that mean, like, a duplicate, because it's being defined in two different places?
**James Thompson** 08:49 Yes. Right, so the telemetry API processor.
Creates a resource when it receives the telemetry in.
Okay?
But then we also run the resource detection processor after that, which adds the same attributes on that was detected.
**Tyler Benson (Mainwave)** 09:09 Okay So… I guess your question is, really, like, we probably don't need to have both, right? Right. So, which is the better place for it?
And why?
**James Thompson** 09:24 For me, it'd be the resource detection. That way, it's fully managed by the resource detector and all that.
**Raphael RM Manke** 09:35 So, you mean in the collector instead of the SDKs?
**James Thompson** 09:38 No, this is all in collector.
So, the rece… The telemetry API receiver in the collector has its own resource attributes that it adds to the telemetry.
And then it goes to the processor, which adds attributes again.
**Raphael RM Manke** 09:57 then I think the processor would be the better place, because then it's a central place for both Entry points, right?
**James Thompson** 10:05 So that's what I was thinking, as well.
**Tyler Benson (Mainwave)** 10:09 Yeah, I… I agree.
**James Thompson** 10:11 Yep.
Okay And the other one was a PR brought by another user.
Right? Currently, when we received telemetry via telemetry API, Right? We are always retaining 200 OK.
There was originally a request to always, if any exception occurs, return a 400 error.
Bad requests?
Because the AWS documents mentioned it will retry.
Okay.
My thought was we should return… A 400, if we can't… Read the body?
But if we're having a problem with deseralyzing it.
We should return a 200, because… we've… Successfully read the message, it's just our implementation can't deserialize it.
Or should we… what's the thoughts around that?
**Tyler Benson (Mainwave)** 11:11 So, who's reading this, 400 that we would return?
**James Thompson** 11:17 Alright, AWS.
Alright, so AWS sends a post to us.
Alright, to the Temetery API, saying, here is the new event.
Right? We then read the response. If we can't read the response, we return currently 200.
Right? I'm okay with returning 400 if we can't read the response, because obviously something's wrong with that request, and we can't process it.
**Tyler Benson (Mainwave)** 11:46 I think that makes sense. I'm just trying to understand how common is that, and what are the implications of returning non-200?
**James Thompson** 11:57 Alright, so the AWS documents mentioned it will retry with a progressive back-off.
**Raphael RM Manke** 12:04 But what is the reason that a retry would succeed?
**James Thompson** 12:08 Right? Yeah.
the… that's why I've limited it to just where I couldn't read the request.
Right? So…
**Tyler Benson (Mainwave)** 12:18 So hopefully…
**Raphael RM Manke** 12:19 that I see is… the risk that I see is you get a first request that is failing, then you retry, why should it succeed in a second attempt? Let's say it would succeed, Then it would be fine, but if we're continuously failing, then we are plucking the whole runtime, right?
**Tyler Benson (Mainwave)** 12:42 Yeah, like, that's my question, too. Are we expecting them to send something different that would succeed a second time as opposed to the first time? What do we expect the failures from the first time?
**James Thompson** 12:54 So, for the first time, I expect it's some transport, right, issue, right, where we can't… It's… we're not even talking about the deserialization of the payload, it's just, can we read a body?
Alright, can we read the request?
Alright, if we can't read a repressed, Right, then… Them sending another request.
Should produce a request we can read.
Okay?
**Tyler Benson (Mainwave)** 13:20 Okay, so maybe the right way to handle this is to rate limit the 400, such that if we expect this to be a very rare thing, that there's just a networking error somewhere, or something weird that happened, then it's okay to return that.
as a 400, but I don't think we want to perpetually be returning 400s so that we get, non-stop retries.
**James Thompson** 13:49 Yeah. Alright, that's the thing, I don't know whether it's a sequential queue on AWS side, what's the logic there?
Because it says progressive back-off.
To that, for me, that implies it's not a sequential. First in, first out.
Alright.
**Tyler Benson (Mainwave)** 14:10 So, when I said, rate limit, I mean, like, only allow, like, maybe a 1-400 in a 5-minute period, or something like that.
But, now that I think about that, this being lambda, there's not really anywhere you could have that state persisted, right?
**James Thompson** 14:32 Yeah, that's… that's the hard thing I look for as well.
**Raphael RM Manke** 14:34 But isn't there, like, an event identifier, so… No, I could… probably…
**James Thompson** 14:39 This is even before that, this is where it's reading.
reading the request, because we… because there's two scenarios. There's reading the request.
Right? The request message, and there's the deserialization.
Right? The deserialization, I'm happy with always returning 400 on that.
It's only on that scenario where we can't read the request.
**Raphael RM Manke** 15:07 And that happened before, or what is the trigger for this change?
**James Thompson** 15:13 Yeah. Alright.
I didn't… there wasn't a lot of detail, right? But they said, oh, we had telemetry loss because of an error processing.
Yeah.
**Tyler Benson (Mainwave)** 15:26 So, here's a suggestion. With this being the telemetry API, you would still expect a single Lambda instance to get that.
Potentially multiple times for the length that that Lambda instance is running, right?
So the… the telemetry API is persistent, so maybe the right way to do this is to allow… the rate limiting that I was suggesting in the scope of that single lambda.
So, there… there can still be some… Some persistence… Within a single lambda like that.
We just don't necessarily need to… Have that… be across multiple Lambda instances.
**James Thompson** 16:25 Yep.
**Raphael RM Manke** 16:26 I'm pretty sure, I mean, all the things must be local into the physical environment of this process.
**Tyler Benson (Mainwave)** 16:33 Beautiful.
Anyway, I'm not opposed to the idea, I think it's a reasonable proposal, so…
**James Thompson** 16:43 So, just, just… do we need the rate limiting, or… not? That's the… that's the question, do we…
**Tyler Benson (Mainwave)** 16:51 Well, what do you think, James? Are you opposed to having a rate limit in place to prevent, you know, perpetual retries there?
**James Thompson** 17:00 Alright.
Fuck.
The question becomes, If the… Let's use a scenario that… We have the retry. Won't the instance shut down anyway?
Alright, so that… say you… you have a request being retried, right, and it's now in the back-off queue on AWS side, waiting to send again.
the… the Lambda has finished processing, and now it's frozen, it will no longer have anything to send to, won't it? Isn't…
**Raphael RM Manke** 17:41 But, wait, wait, so, why did… so the… we're expecting an event that was failing, and the runtime will run until the collector or the telemetry API receiver tells us to call this next endpoint.
**James Thompson** 17:58 Yeah.
**Raphael RM Manke** 17:58 So we're gonna… so we're ignoring the 400 and just continue with the next call, then it will be re-delivered at the next invocation time.
**James Thompson** 18:12 So, hang on, so… Yeah.
**Raphael RM Manke** 18:16 But the event… the environment will be frozen, but the moment it will get unfrozen, either because the sandbox will be destroyed, or another invocation comes in, and this retry backoff has been exceeded, it will try to re-deliver the same event again.
**James Thompson** 18:34 Yep, but if the… Instance is disposed of.
**Raphael RM Manke** 18:41 Even then, the environment will be rehydrated.
And those events will be delivered again.
**James Thompson** 18:49 Alright, that'll attempt to be delivered again.
Yep.
Yep. Right, so, and if, for whatever reason, that retry has failed?
Right? That instance will be disposed of, and that message will no longer be retried.
**Raphael RM Manke** 19:04 Yes.
**James Thompson** 19:05 Yep, so… So, in that scenario, is… The retry will not stop the instance being disposed of.
Right? So… Like, I can see… in a normal process, I can see the benefit to having… The limiting of retries?
Right? But… In this scenario, Alright, I'm on the fence.
Because we… it's… the lander… it could likely be a short-lived function, so you already have that limit on how much it's retried.
That's the only thing I'm thinking of.
**Tyler Benson (Mainwave)** 19:54 I guess I'm just having a hard time visualizing.
**Raphael RM Manke** 19:56 What events are we talking about? Are we talking about, like, runtime done event? Are we talking about… What kind of event, or lock event, or what lock events do we think can fail?
**James Thompson** 20:08 Right? It knows even before it knows that event type, this failure we're talking about.
Alright, so if you have a look at the notes, I've put the issue in, in the notes, in the notes.
**Raphael RM Manke** 20:24 The second one?
**James Thompson** 20:25 Yep.
**Tyler Benson (Mainwave)** 20:27 Maybe, maybe something that would help here is, like, a flow diagram of, like.
I don't know if that would be difficult to ask AI to generate a flow diagram of some sort to help us visualize the actual sequence of events that's happening here.
But, I think that would be helpful for me to kind of just visualize and understand what's going on.
**Raphael RM Manke** 20:58 Because that sounds like the telemetry API delivering lock bodies, right?
Because if you… I'm not sure if those deliveries are ordered, so… If you return a 400 and it's gonna retry.
Will that block all lock records?
then I'm definitely in favor of rather accepting more and chopping them in the processing, and not locking the lock pipeline in general.
**James Thompson** 21:32 Yeah, alright.
That's what I don't know, don't know how to reproduce, because all the AWS document says, right, is on non-200, it's an exponential back-off.
Retry.
Alright.
Yeah, so it's the HTTP handler for the telemetry API.
**Tyler Benson (Mainwave)** 22:02 Okay.
Anyway, so… If you're not concerned about having this perpetual retry being problematic, even with the exponential back-off.
Then… I guess it's okay to proceed, but I do think that it might be worth exploring and digging a little deeper there, just to be safe.
I'm not trying to block you, I… if that's how you want to proceed, then,
**James Thompson** 22:40 Yeah, no, not even my PR, it's just a PR that's come in that I've reviewed, right? And I was just trying to get… Other people's thoughts.
Like, yeah.
**Tyler Benson (Mainwave)** 22:55 Yeah, well… again, like, I do appreciate you, taking the initiative on it, and you know.
being responsible there, but that's my feedback, and I… I'll leave it up to you on how to proceed there.
Anyway, I have to drop here for another meeting, but you two are welcome to continue chatting. Is there anything else you need from me right now?
**James Thompson** 23:33 Just, if you have time, look at the dashboard, the ones… Alright, need… needs more approval, just… there's a couple of small clean-ups there of… right, that just need additional feedback that I can't review myself, because they're from me, etc.
**Tyler Benson (Mainwave)** 23:48 Sure. Okay, I'll take a look.
**James Thompson** 23:50 Yep.
**Tyler Benson (Mainwave)** 23:51 Raphael, anything you need?
Thank you for coming. I hope to see you here more often.
**Raphael RM Manke** 23:59 Yeah.
I'm trying to.
**Tyler Benson (Mainwave)** 24:03 Pretty simple.
**Raphael RM Manke** 24:05 Especially in the AWS world. So, I also told…
**Tyler Benson (Mainwave)** 24:07 Jackson Support.
**Raphael RM Manke** 24:09 Yeah.
**Tyler Benson (Mainwave)** 24:13 Okay.
Bye, you two.
**James Thompson** 24:16 Bye. See ya.
