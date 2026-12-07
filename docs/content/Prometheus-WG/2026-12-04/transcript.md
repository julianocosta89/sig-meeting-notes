SIG: Prometheus WG
Date: 2026-12-04
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Arthur Sens 00:02:22 Hello!
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:02:45 Hello.
Arthur Sens 00:02:51 We have, what, 3, 4, 5, 6… 7 topics from David.
And no, they…
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:03:37 David noticed my draft PR to the auto spec already, but I'm still working through it, like I'm… I basically opened the… a draft PR, corresponding to option C.1 from his, design doc.
But I was hoping to discuss it in this call, but I haven't got through it myself yet.
Arthur Sens 00:04:12 I'm gonna ping David and see… There's the joint.
Oh, there he is.
David Ashpole (Google LLC) 00:05:04 Hey, sorry about that.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:05:06 I see you added my old spec PR to the agenda, David.
As I mentioned to the others before you joined, it's… I'm not even finished reading and revising it myself.
David Ashpole (Google LLC) 00:05:19 Okay.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:05:20 I had the original… I mean, we can talk about it, sure, but I had the original idea of finishing… finishing it, so we could discuss it during this call, but… I haven't been able to do that on time.
And that's why it's still in draft mode.
David Ashpole (Google LLC) 00:05:41 I was thinking we would just leave them both in draft until we decide on one, and then.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:05:45 Yes, yeah, that's all…
David Ashpole (Google LLC) 00:05:46 Anyways, yeah.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:05:47 That's also true, that I did actually… I did actually intend the regionally to have it, draft, while we discussed it. Yeah.
So, I actually… we are actually aligned there.
But, I think I need another day, another day to kind of work through the details, because I feel like there are, like, a lot of… A lot of, like, edge cases, kind of, that, spring up when you, actually try to put this into the spec.
David Ashpole (Google LLC) 00:06:26 Michael, I moved ears to the start, so you don't have to wait for us to talk for 60 minutes, and then… I need to come back next week.
Why don't you kick us off?
Michael Burt (Splunk Inc.) 00:06:36 Sure, So, two weeks ago, I had joined, and I had submitted an issue about adding right relabel configs to Prometheus Remote Write Exporter.
And we had talked, and it was decided that I should prototype a processor instead, which is what I did. I opened up a draft PR, Alright.
have not had a chance to, like, read through every line in processor.go, but I have benchmarked it. I actually implemented a remote write, exporter version and a processor version, and benchmarked them against each other. And the, The exporter is about 50% more performant than the processor.
Which is expected, I think. But was able to test it, and things look good. There's a couple edge cases I documented in the PR in terms of comments around… clashing and, around dropping metric families. But it's pretty straightforward. It's not a super huge PR, actually.
I'd like to test it a little more and understand it a little better before we move forward with it, but I do have it running internally.
David Ashpole (Google LLC) 00:07:56 Very cool.
Michael Burt (Splunk Inc.) 00:07:57 So…
David Ashpole (Google LLC) 00:07:57 Does it convert the data?
to the…
Michael Burt (Splunk Inc.) 00:08:01 Yeah.
David Ashpole (Google LLC) 00:08:02 OpenTelemetry, or to the… to a Prometheus format, run the relabel configs, and then convert it back? Is that how it works?
Michael Burt (Splunk Inc.) 00:08:09 Yeah, exactly. So, first, it identifies each OTLP series by its attributes, metrics, scope, MTS name, resource attributes, and then converts all those into Prometheus, model, runs the relabels, and then converts them back.
And then it will… if you have two series in output that clash due to a relabel, like you drop, say, the identifying cardinality between two different series, it'll end up dropping both of the resultant series, and then increment the, drop data point counter with some… collision reason. And then there's another… Scenario where it will drop metrics if you try and, like, part of a histogram, for example, it'll drop the entire histogram family. So you can't keep, like, part of a histogram like that.
Better put those in comments.
David Ashpole (Google LLC) 00:09:08 the prototype, is that implement… does that implement both the Prometheus remote, right?
Embedded version and the processor, or just… just one?
Michael Burt (Splunk Inc.) 00:09:17 Just… just the processor. The, in the PR description, I link to a branch where I've implemented the exporter, and I put the benchmark results and stuff over there, but the PR itself is pretty minimal for adding a new component.
David Ashpole (Google LLC) 00:09:33 Cool.
I'll take a look. Arthur?
Arthur Sens 00:09:37 I remember… that when you came to the meeting to discuss this, the other approach is depend on the Prometheus codebase.
I don't remember exactly the details that we… we talked, but it's related to something Kyle that we discussed in PromCon.
that we would refactor the Prometheus codebase to be easier to reuse in the… collector side.
And we would start, maintaining, like, bring the collector maintainers closer to Prometus itself.
I… but I, like, I haven't been very active in remote-right things. Do you think this is still possible? Like, this is… you're focused on other things today?
What is that?
Michael Burt (Splunk Inc.) 00:10:29 Yeah.
Arthur Sens 00:10:30 situation.
Michael Burt (Splunk Inc.) 00:10:30 So if I recall correctly, I think the part you were referring to would be implemented in the exporter, write relabel configs, as opposed to the processor, is that accurate?
Arthur Sens 00:10:41 Yeah, yeah, yeah.
Michael Burt (Splunk Inc.) 00:10:43 Yeah, I didn't look closely into the exporter other than just build a version that I could benchmark against.
I, I have not looked at the exporter branch closely. I can, though. I'd be really interested in learning more about the right relabel implementation and link the server itself, and… You know, if there is a refactor plan there that would make it easier to add, right, relabel, and export it, that would be great.
I think for my personal use case internally at Splunk, like, a processor is kind of better, because it gives me a little more flexibility, but I think, you know, there's certainly use cases for right relabel in the exporter as well.
Kyle Eckhart (Raintank, Inc. – Grafana Labs) 00:11:22 Yeah, the idea was that we would actually take the embedded Prometheus one and bring it over into OTEL, which would bring… give, write, relabel rules for free. It's interesting as a processor, though, since, like, the… And I missed the last session, so, like, what would this give us that, like, the transform processor doesn't? Other than, like, you can write the rules in, like, Prometheus style?
David Ashpole (Google LLC) 00:11:51 Compatibility.
Michael Burt (Splunk Inc.) 00:11:51 I mean, really, really just that. I think, actually, like, hash mod is something that I haven't found in, like, the OTEL transform processor, which is, like, actually a really powerful functionality of relabel configs, which I've always struggled with in OTEL.
But we're, like many companies, kind of conducting a large-scale OTEL migration from Prometheus, and it just makes it a lot easier to wrangle, you know, the many thousands of relabel configs we have across our infrastructure.
But, yeah, you're right, like, they're mostly the same functionally.
Kyle Eckhart (Raintank, Inc. – Grafana Labs) 00:12:30 But yeah, Arthur, to your point, like, the… the refactoring, trying to embed, I'm not sure at this point, like, with… I haven't, like… forgot about it, but, like, with all of the Prometheus and Rust stuff, it's been… I've kind of, like, put it behind the scenes, at least in my mind, until that played out. Now that that's played out, now there's a… As far as, like, where that's going. I think it's still valuable, and I can send an agent to see, like, how complex it would be to embed it today, because that would give us the database side of things, and remote rights, like, all that stuff for free, and I don't think it would be… overly complicated to do, but it would obviously be breaking changes in the exporter from, like, a config perspective, like, massively breaking changes.
Arthur Sens 00:13:26 So if this is not happening anytime soon, it's probably better to just proceed with the processor.
Kyle Eckhart (Raintank, Inc. – Grafana Labs) 00:13:34 Yeah, let me do the research and see how complex it would be, and, like, how disruptive it would be. Because, like, the… the… everything that's in Prometheus is embeddable today, right? Like, we have plans to embed it, in Alloy. So, like, it shouldn't be hard to embed it, it's just a matter of, like.
Wow.
David Ashpole (Google LLC) 00:13:53 It looks like there's a package called… Model relabel that this uses, this prototype, and it just… It calls apply, and then uses the result to build the new series.
Michael Burt (Splunk Inc.) 00:14:07 Yeah, I actually used it, alloy as, like, a reference when I was building this. I looked pretty closely at the implementation.
Kyle Eckhart (Raintank, Inc. – Grafana Labs) 00:14:15 Yeah.
That was kind of int… that was the part I was also interested in, was… was that. Like, the… the interesting thing we find in alloy, especially with, like, metric, like, relabels, is caching. Like, and that was the part I was going to look at, is, like, you end… you end up with, another somewhat label cache, which can be… A bit expensive.
So, just something, like, where, like, write relabel configs… It's the same. It's not the same, but, like, it's at least, reused labels. Anyway, I can take a peek. By no means am I saying, like, we shouldn't do this, but it's more of a… I wasn't here the last time it was discussed.
Michael Burt (Splunk Inc.) 00:14:58 I appreciate the, review.
Arthur Sens 00:15:01 Brian?
krajo (Grafana Labs) 00:15:02 I just wanted to ask that.
if you're doing an OTLP migration, basically, in Splunk, is the remote right?
I guess, exporter we talked about, is that even viable, if you want to change to OTLP or, you know, other… Open telemetry protocols later?
Michael Burt (Splunk Inc.) 00:15:28 Yeah, I mean… We'll often… we're using OTLP exporter, as opposed to remote right exporter in most cases. We do use Prometheus Remote Ride Exporter a fair amount with a target allocator, but… Yeah, we haven't had any major problems with that.
Are you referring to anything specifically, like translation strategy for metric names, or…
krajo (Grafana Labs) 00:15:53 No, I'm just trying to understand, like, because in… Yeah, I wasn't paying enough attention probably last time, but there's a choice between doing this kind of processor that you're showing in the PR, right?
And then… There was another way, which was basically apply the readable rules in the remote right exporter, right? Or am I mistaken? Is that in remote write.
Michael Burt (Splunk Inc.) 00:16:19 Yay.
No, the remote right exporter, so that's what I was saying. I implemented a version in the remote right exporter to benchmark against to see.
krajo (Grafana Labs) 00:16:27 Yeah, yeah, mostly.
Michael Burt (Splunk Inc.) 00:16:28 That would be as a processor, it's about 50% slower.
But that's expected due to the round trip between hotel and prom, you know, models.
krajo (Grafana Labs) 00:16:37 Right, I'm just, like, wondering, like, on the grand scheme of things, people that I'm migrating, I assume, want to also migrate away from remote, right?
So, I think the processor makes a lot of sense. I'm wondering, has anyone looked into, converting the… Re… reliable rules into the… like, hotel processor, translation processor, or transformer, or whatever it's called.
Config.
David Ashpole (Google LLC) 00:17:11 had a similar.
Michael Burt (Splunk Inc.) 00:17:12 Yes.
David Ashpole (Google LLC) 00:17:13 Yeah, that would be cool.
Michael Burt (Splunk Inc.) 00:17:15 You mean, like, a deterministic, like, AST sort of generation? Yeah, I haven't looked into that, but… I mean, I don't think HashMob is really supported in the processors today, the transform processors.
krajo (Grafana Labs) 00:17:28 A hash model? What are you saying? Sorry?
Michael Burt (Splunk Inc.) 00:17:33 In order to do, like, a modulus operation to give, series, like, a… some hash mod values for, like.
krajo (Grafana Labs) 00:17:41 Oh, hash mode, okay, yeah, yeah.
Michael Burt (Splunk Inc.) 00:17:43 Yeah.
Which is a super powerful part of FreeLabel.
krajo (Grafana Labs) 00:17:48 I never used that, actually. But, I mean, yeah.
I would be very interested in that conversion, because…
Michael Burt (Splunk Inc.) 00:17:59 Yeah.
krajo (Grafana Labs) 00:18:00 It's,
Michael Burt (Splunk Inc.) 00:18:01 I think that's a good idea.
David Ashpole (Google LLC) 00:18:06 It'd be way more performant, for sure.
Michael Burt (Splunk Inc.) 00:18:08 Oh, oh yeah, for sure.
krajo (Grafana Labs) 00:18:10 Yeah, because my biggest fear is that, you know, we… Haven't even stabilized.
the conversion between hotel, OTLP, and Prometus, and there are… And the reason why we haven't done that is that there's a lot of edge cases and lots of different variables going into this, so basically the problem space is huge.
So, it's… you're kind of inviting that kind of issues.
And, 99% of problems come from configuration, so if you already have, you know, that kind of burden, then it's… Probably does.
It's asking for trouble, is what I'm saying, basically.
Michael Burt (Splunk Inc.) 00:18:53 Yeah.
Yeah, I mean, I've experienced a lot of that, just with the other Prometheus hotel components as well.
Arthur Sens 00:19:06 Okay, like, to move this forward, I… I feel reading the room, we feel like nobody has, like, very strong concerns about the processor. We… we understand the performance limitations.
But… about… Nothing besides that, right?
David Ashpole (Google LLC) 00:19:27 Yep, and… Michael, are you able to work on a prototype for… Like, an OTTL… mapped version, or at least, like, explore that. I feel like we should do that for completeness.
Michael Burt (Splunk Inc.) 00:19:43 Yeah, I think that would be great. You can definitely take a look at that.
I'll, noodle on this prototype a little more, and then maybe ping you, David, in GitHub.
David Ashpole (Google LLC) 00:19:57 Yep, yep, it's in my… I'll get to it, hopefully, today, or maybe Monday or Tuesday.
Arthur Sens 00:20:04 Oh, wait, wait, so… the idea is that instead of translating to Prometheus and then back to OTLP, we would transform the config into OTTL and run the OTTL as a library.
Michael Burt (Splunk Inc.) 00:20:19 Yeah, I mean, I think that's an idea worth exploring. I think we need to figure out if there's, like, any major blockers to doing something like that.
Arthur Sens 00:20:27 Copy.
Michael Burt (Splunk Inc.) 00:20:27 It may not be…
Arthur Sens 00:20:28 Yeah, yeah.
David Ashpole (Google LLC) 00:20:32 It may be worthwhile.
Michael Burt (Splunk Inc.) 00:20:33 confidence.
David Ashpole (Google LLC) 00:20:34 Like, we can get 80% coverage, or 90% coverage, or something.
Michael Burt (Splunk Inc.) 00:20:38 Yes.
David Ashpole (Google LLC) 00:20:42 It's definitely hard, because you might not be able to do anything on resource attributes, or, like, that's gonna be really funky.
Michael Burt (Splunk Inc.) 00:20:50 Yeah, I basically… those are just out of scope right now. I… like, identify the resource attributes in the beginning of the pipeline, and then I just sort of attach them on the end, so…
David Ashpole (Google LLC) 00:21:06 Cool.
Michael Burt (Splunk Inc.) 00:21:09 Well, thanks for the time. I actually need to jump, but, I'll be in touch on GitHub during the next significant.
Arthur Sens 00:21:15 Good.
David Ashpole (Google LLC) 00:21:16 Yep, thanks.
Right.
Okay, should I start going through the list, or is there anything… Else we wanna… Bring up.
So I tried to… I've tried to put the easiest ones first, so we… So we make progress.
So we had… we had been talking about Previously, like, what should we do about server.address, server.
port and url.scheme?
I think… I'm trying to remember if we discussed this previously.
But basically, we add those to every scraped metric today.
And… what was the issue?
There was an open issue… originally by… surreal?
Asking us to reconsider setting those my conclusion was that I actually think server address and server port are useful to have, and matches a lot of the other receivers that We'll add resource attributes based on, like.
the MySQL, or whatever that they're connecting to.
I did feel like url.scheme was a little bit weird to add.
One, because it's probably not that useful.
And Two, because it's, I think, more likely to conflict with some of the metrics that come from the endpoint.
Cryo?
krajo (Grafana Labs) 00:23:10 Yeah, I mean, even server address and server ports seems like super generic names that could easily conflict, which was my first reaction as well, but… I guess people don't rotate to this because they… If they conflicted before, they fixed it somehow?
alert.
It's… it's super weird.
David Ashpole (Google LLC) 00:23:32 So we still, if they send it on target info, we still respect the ones that come from Target Info.
krajo (Grafana Labs) 00:23:38 Oh, right, yeah, so there cannot be, conflict, you're right.
David Ashpole (Google LLC) 00:23:46 The PR I have open softens it to May, so it's allowed to be added instead of Should require.
Which matches what we do for, like, Kubernetes, pod name, and other things like that.
krajo (Grafana Labs) 00:24:04 I think it would make sense in the long run to… have these as descriptive attributes in the Prometus semantic conventions, so under Prometus dot You know, target address or something.
Or… and target port.
but, like, removing them.
I don't know if anybody's depending on them, that's the problem.
On the current ones.
David Ashpole (Google LLC) 00:24:37 It's like… one of the other… I initially was like, oh, we should just remove them, or replace them with something. I do find the case.pod that name and other Kubernetes-based ones from Service discovery to be quite useful.
And I feel like these fall into the same bucket for me.
Where… It's quite nice to have all the metadata that we know about, like, a target that's scraped.
And there's… I kind of feel like we need to probably decide, like, as a group.
Meaning, like, not this group, but as, like.
As a whole, whether we want to have That type of metadata attached as resource attributes, or whether we don't want to.
And I guess I feel like, right now, they're quite useful in many circumstances.
Yeah, and there's no, like, good convention for… oh, here's my server address for this weird thing over here. Or, like, here's my pod name, but it's the scraped pod name.
If that makes sense.
Arthur Sens 00:25:56 We've been talking about the Prometheus semantic conventions for a while.
I wonder if this makes more sense, like krao said.
I guess it's like… Like, because of relabeling rules, server address and server part not always actually represent an address in a part.
David Ashpole (Google LLC) 00:26:28 That's… that's true. We… I think we do have fixes for that, for the most part.
Like, if it doesn't look like an address in port, we don't… we don't populate it.
Alright, alright.
Arthur Sens 00:26:44 Yeah, I remembered him.
David Ashpole (Google LLC) 00:26:45 But…
Arthur Sens 00:26:48 So that's why I'm A, because if they don't look like… okay, yeah, that makes sense.
krajo (Grafana Labs) 00:27:07 By the way, when you talk about, you know, the MongoDB receiver, Potcast receiver.
Emitting server, address server, port.
Do they mean the same thing? Meaning… The receiver is connecting to that address and port?
David Ashpole (Google LLC) 00:27:24 Yeah, they do mean that. I think there's… like, the counterargument would, I think, be that none of the metrics that you get from MySQL receiver Would have a server address or server port on them themselves.
Like, they're not… the other receivers are not generic carriers of metric data, like Prometheus is.
And so there's no risk of any conflict there. Like, server address just means the address of the MongoDB server.
krajo (Grafana Labs) 00:28:00 And are these then… Enshrined in some kind of semantic convention.
That server address means… I mean, they cannot be, because they are not namespins, right?
David Ashpole (Google LLC) 00:28:13 That's a good question.
Well, there's no, like, MongoDB semantic convention that says it's gonna do this. It's just that… They want to emit a server address.
Like, server address is just defined as, like, the address of a server.
You know, like, it doesn't say when it should or shouldn't be used, necessarily.
krajo (Grafana Labs) 00:28:37 I mean, I… is there a server semantic commission? Because semantic conventions are namespaced.
David Ashpole (Google LLC) 00:28:44 So, server is,
krajo (Grafana Labs) 00:28:50 I'm trying to look up as well.
The commercials… I… Don't see it…
David Ashpole (Google LLC) 00:29:20 server.star attributes describe the server in a… here, I can share my screen so that…
krajo (Grafana Labs) 00:29:26 Yes, please.
David Ashpole (Google LLC) 00:29:36 Server.star attributes describe the server in a connection-based network interaction.
Side that accepts the connection.
The client is the side that initiates it.
They identify the logical server the client intended to reach, which, behind proxies or load balancers, can differ from the concrete socket endpoint.
Should be set to a host name.
Arthur Sens 00:30:32 I feel like this is also going to create some problems or confusions, like, if Prometheus Receiver is used to scrape directly the thing that is intended to be monitored, that's okay.
If Prometheus Receiver is scraping something that gathers information and re-exposes, for example, CubeSat metrics, Or a federated Prometheus.
The server doesn't really represent the thing that is being returned.
Then we have under-labels, right, in these kind of situations.
But then, on our labels… don't have this server.
Thanks.
David Ashpole (Google LLC) 00:31:23 Yeah, Honor Labels… Honor Labels is similar, but it… we essentially do honor labels true by default everywhere, right? Because we always accept whatever target info Sens us.
I think we could make this configurable.
If it turns out to be a problem.
I still kind of feel like it's useful by default, maybe?
Arthur Sens 00:31:52 Yeah, yeah, yeah, I agree. I… I think it could be useful, and this, like, gateways… can be worked around, I think.
David Ashpole (Google LLC) 00:32:36 Let's see, I didn't hear any objections to removing url.scheme. It sounds like we're okay with having these be May.
Like… Kate's pod name.
And still keeping them?
Arthur Sens 00:32:53 Yep.
David Ashpole (Google LLC) 00:32:59 And then… We're okay… if somebody asks for it, I think we can add a config option to disable this in the Prometheus receiver.
Arthur Sens 00:33:14 Yeah, sounds good.
krajo (Grafana Labs) 00:33:16 I… Maybe the config option… Could be too.
move it into Prometus semantic commercial when we have it, but… I guess that's the s- Like, I'm just trying to imagine what will happen if we… once we actually create Prometus 70 conversion. Will we put… Target address in there.
I guess we should, because then it will always… Be available, and you can more safely remove?
Server address?
So, I guess that's.
David Ashpole (Google LLC) 00:33:58 Prometheus.target.address.
krajo (Grafana Labs) 00:34:00 Yes. I guess that will not actually conflict with what you just said, which is that you can turn on-off server address.
You can have this… Two are the, like, independent questions, right?
So, this… Optionality to turn it off. And maybe, in the long run, Then people get used to.
Prometus.targetAddress, we can eventually, years from now, remove this option at all and deprecate it.
So not instead, but maybe for the foreseeable future, just, you know, in parallel.
Add Prometus target port, and done.
Yeah, that's a very good question.
I don't… I don't think you would want to have Prometus Kate's pod name.
Because that actually is more… I think Kate's pod name is more… explicit in what the heck it means. I think server address is really, like, so generic.
That's causing the confusion in my head, at least, for sure.
David Ashpole (Google LLC) 00:35:17 Like, for me, this is all about… Is it the thing being scraped that the resource identifies, or is it… the original… source of data, or… like, is it part of the data itself?
In some way, right? Because, like, that's always our conundrum.
krajo (Grafana Labs) 00:35:38 Yeah. I mean, to be honest, it sounds like this is not even resource, it's more… I don't know about scope? Like, it's… it's… It's not even a resource.
Not only to write, or attributes.
Arthur Sens 00:35:52 I can't imagine that.
I can imagine a target as a resource, yeah.
The Prometheus target is something that generates… Turn a tweet.
krajo (Grafana Labs) 00:36:07 Hmm.
But you… yeah, but when you have the aggregate or the federation, then it's… then it's not. I mean, anyway, it's going to be descriptive, so it can be whatever the hell we want, basically, right? In the long run.
Arthur Sens 00:36:22 Yep.
krajo (Grafana Labs) 00:36:23 Okay.
Arthur Sens 00:36:33 De-identifying would be then a job and instance, right?
As we close.
krajo (Grafana Labs) 00:36:38 Yeah, for sure, yes, yes, and yeah, exactly. And, I think those would be global.
Identifying… I… Zoom?
Or unknown, global unknown.
David Ashpole (Google LLC) 00:37:05 Is there anything else?
I should write down for this one.
Arthur Sens 00:37:15 It's good.
David Ashpole (Google LLC) 00:37:16 Okay.
Alright.
This is a hopefully quick one.
Maybe not quick.
that I found earlier today. Someone was trying to open a pull request to the Prometheus RemoteWrite exporter, complaining about our formatting of the LE labels.
So, in Prometheus, all of the Elian Quantile labels.
Their values are normalized so that they always show up as 1.0 instead of 1, and… you know, whatever. So there's, like, very specific LE label styles that… Open Metrics 1.0 requires, and I think 2.0 as well.
And… The Prometheus server enforces this at scrape time.
So there's two questions for this group, since Arve is also here. One is… Should we… which is what this PR does, should we require that when we're converting a Prometheus histogram, or when we're converting an OTLP histogram to Prometheus.
Should we always render the LE labels?
As the open metrics canonical format.
Meaning, 1.0 instead of 1.
And same for summary quantiles.
That, to me seemed, and I think this is put as a should, No.
Must. Okay, so it…
Arthur Sens 00:38:54 If Prometheus refuses to scrape, And I… I believe so, yeah.
Right?
David Ashpole (Google LLC) 00:39:01 No, Prometheus normalizes them.
So Prometheus takes the scrape and writes the labels.
So it'll take a 1.
I believe this is the case.
Let me double check.
Here.
So they're normalized on ingestion.
So, in previous major versions, you would get sometimes an LE1, and sometimes an LE0.
And now, in Prometheus 3, you always get LE1.0.
When you're scraping.
I did find that the Prometheus server's OTLP endpoint doesn't.
follow this. So, if you scrape in Prometheus, you always get a 1.0.
But if you push OTLP, you just get a 1 today.
krajo (Grafana Labs) 00:40:00 Oh my god.
David Ashpole (Google LLC) 00:40:01 question is… one question is, should we fix that? Can we fix that?
I have an issue in PR open. And the second question is, should we put it in the Prometheus compatibility spec?
that we should follow the open metrics float formatting, and I'll let Arve respond.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:40:21 Yeah, I… I think, kind of, encoding this in spec sounds like a good idea. And… I also think, the OTLP endpoint should, should be normalized, to kind of follow this great behavior. But I… I'm thinking that it would be a backwards incompatible change, right? Because it changes as equal notes. So… could… would we be able to sneak to kind of include this in Prometheus 4?
David Ashpole (Google LLC) 00:40:57 Yeah, that was… yeah.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:40:59 I think that's a good.
David Ashpole (Google LLC) 00:40:59 Good idea.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:41:00 Yeah, second Knuds, are you going to say something also?
krajo (Grafana Labs) 00:41:04 No, I was just going to say that we need an experimental flag to enable it, and then flip it in 4.0.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:41:11 So there's still time to… I'm a bit unsure about the 4 timeline, there's still time to get it in there.
krajo (Grafana Labs) 00:41:19 Oh yeah, that should be the time. I mean, we are not even at beta, we are going to go beta for the EU.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:41:26 Yeah, but then I think we are aligned in that we… We put the fix behind the flag first, and then we flip it for version 4.
I think that sounds good.
Like, it… to me, it just sounds like an inconsistency.
That is unfortunately there, but since it's there, yeah, we had to deal with it.
krajo (Grafana Labs) 00:41:50 I guess another question is, do we want to do the same for remote, right, receiver? Should it normalize as well?
David Ashpole (Google LLC) 00:41:58 The good… the receiving end?
krajo (Grafana Labs) 00:42:00 I mean, in Prometus, sorry. Not in… not perhaps in OpenTeametry Collector, but in Prometus.
David Ashpole (Google LLC) 00:42:09 I didn't look into that at all.
krajo (Grafana Labs) 00:42:19 Okay.
That's, I can create an issue for 4.0 and check it out.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:42:34 Yeah, that is great, Graham, if you take care of that. Thank you very much.
M… Did you have… Did you have a PR open to fix it in Prometheus already, David?
David Ashpole (Google LLC) 00:42:52 Let me try and… I either opened a pull request or an issue.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:42:59 It's like, if you already have an issue or a PR, we should just… Get it, get it done.
David Ashpole (Google LLC) 00:43:05 Yep.
There it is.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:43:13 Okay, there it is. Yeah, so you… okay, of course, like, someone, some AI user wants to take it.
That seems to be, like, not sort of, like, a strong pattern in the Prometheus repo at the moment, that they have people jumping on Jumping on the issues and PRs automatically.
Arthur Sens 00:43:40 the other day, I was having an umbrella issue with several sub-issues in the Postgres exporter, and by the time I create one issue.
And then I go to the second one. When I finish the second, there's a PR open for the first underneath.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:43:55 Hmm.
So my… my question is, should we… should we care about this person supposedly taking the issue?
Or should we just, like, open a PR to fix it and be done with it? Because I'm a bit too afraid that we're going to have to go through a lengthy… lengthy process with getting that PR in shape.
David Ashpole (Google LLC) 00:44:16 I would… I would ignore them, or say that someone else is already clicking on this.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:44:20 Yeah, so are you… will that someone be you, David?
David Ashpole (Google LLC) 00:44:24 Sure.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:44:25 If you do it, then just ping, ping, ping me for, I guess also krajo can review, it's like… Maybe just pingo around myself.
I'm sure I can review that quickly.
David Ashpole (Google LLC) 00:45:16 They're confused.
Cool.
So I think I raised this as a topic previously, but here's the issue I had ended up filing. So this is, Should we do include-exclude in Prometheus 4.0?
And… a variety of AI contributors have, Had a good discussion about it.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:45:50 So I guess, I guess the matter is settled.
Yeah.
David Ashpole (Google LLC) 00:45:55 So,
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:45:56 The influencias chimed in.
Arthur Sens 00:46:00 I… for this one specifically, Arve, I think I remember you… Talking about this somewhere.
I'm not sure if it was in Grafana Slack or TNCF's leg.
Like, about a concern with, gloves, where this could be, like, a food gun.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:46:18 Yes, yes, I remember the FitCan thing, but… Isn't this something we discussed in this call before? I see I can…
David Ashpole (Google LLC) 00:46:25 We discussed it. I don't remember if we came to a conclusion or not. The conclusion I remember was David will open an issue.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:46:32 Yeah.
David Ashpole (Google LLC) 00:46:33 Discuss.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:46:34 So I, you know, I remember, so, like, my take on it, which is that, yeah, I think it's a fit gun.
Or… Or a potential sitcom, whatever.
But if it… But if it's something… users want, so be it. But maybe it's also, in this case, just… is it, in this case, just driven by alignment?
David Ashpole (Google LLC) 00:47:00 It's just driven.
consistency. I think it's perfectly…
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:47:04 Give… Good.
David Ashpole (Google LLC) 00:47:05 large user base, I think it's also fine for us to say that everybody's already using the existing.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:47:11 Yeah.
David Ashpole (Google LLC) 00:47:11 And we'll stick with that.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:47:13 I think it's fine, you know, like, if they're… If there are, like.
Good, pressing reasons, so to speak, to, to, to align.
So, I'm fine, I'm fine with it, or I would be, yeah.
Arthur Sens 00:47:30 Yeah, all hotel SDKs use this pattern, and I think we've recently introduced this pattern as well to collective components.
So if Prometheus doesn't go this way, it will be the only… the one we want to go in a different direction.
Which… which could be better or good, like, I'm not saying… I'm not saying this is, trying to convince anybody, it's just… Just to share the…
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:47:54 Mmm.
Arthur Sens 00:47:55 integration?
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:47:58 To me, it sounds like you should do it. I mean, sort of just… Just for alignment reasons.
krajo (Grafana Labs) 00:48:12 I'm going to abstain.
David Ashpole (Google LLC) 00:48:18 Okay.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:48:19 I'm thinking, you know, just practically, like, just practically, I'm thinking ahead, based on experience, I'm thinking that We… we who operate Prometheus, or… you know, a Prometheus-like system.
But you should keep in mind that We shouldn't recommend this to users.
Yep. That's gonna come, I think.
I mean…
krajo (Grafana Labs) 00:48:47 To piggyback on what Arve is saying, I mean, we can always restrict in Grafana what we accept in support requests, or more likely on the UI that we provide. Like, we could just, you know, make it hard.
To do, and done.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:49:00 Yeah.
krajo (Grafana Labs) 00:49:01 discourage people, so, yeah.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:49:02 So, I'm not saying… yeah, so I'm not saying anything against… against this feature, I'm just saying that they should keep in mind that we don't want to recommend this in the future.
One way or the other, through documentation, I guess, typically.
David Ashpole (Google LLC) 00:49:28 Does that sound like reasonable language?
Arthur Sens 00:49:31 Yep.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:49:32 I think so.
Arthur Sens 00:49:37 You could be a little bit more… more assertive on alignment reasons. Could say alignment with hotel SDKs and hotel collector.
krajo (Grafana Labs) 00:49:50 Also, technically, the SIG is called Open Territory Prometus Interability SIG.
I bring this up because I realized, and I think Arve also noticed, that it's kind of weird that the name of this meeting is Prometus V, you know, working group.
But it's actually a SIG, so kind of incorrect.
David Ashpole (Google LLC) 00:50:10 We used to be a working group.
We got promoted.
They deleted working groups at one point.
krajo (Grafana Labs) 00:50:16 I see.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:50:17 Yeah, that's the part I missed, like, I thought it was still considered a working group.
And so, are you referring to it as a CAIC, so that made me ask.
David Ashpole (Google LLC) 00:50:27 I think… I think we are a working group, but they just… didn't find the category useful. Like, we don't own, officially anything. Like, there's no repo where we're the… final people on, right? Like, we own various pieces of things inside repos that other people own.
Which was the original, like… Anyways, this is all ancient history.
Do we want to do this, a similar thing here?
and assign one of us to do this. I can pick this up if that's helpful.
Or I can let one of the many…
Arthur Sens 00:51:11 This is a breaking change, so this also needs to be aligned with IOBI, who is, leading 4.0.
But it shouldn't be too much, just, like, let him know that this is happening, and… And we plan to work on it.
David Ashpole (Google LLC) 00:51:28 Who is this? I…
Arthur Sens 00:51:29 Machine 424, 404.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:51:32 Oh, Ayub? Ayub? Okay, I thought you were referring to, like, a guitar band.
Do you want to make a PR for this also, David, like with the other one?
David Ashpole (Google LLC) 00:51:48 Yep, I can do that.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:51:49 Yeah, cool.
David Ashpole (Google LLC) 00:52:17 Let's see, we probably have time for one more topic.
I did make… I'll just say, I made the updates that we had talked about to the entities mapping. I don't think it's the most important thing that the SIG has going on right now, but if people want to review, I don't think that that… Blocks or, interacts with our stabilizing other pieces.
Too much?
So I think it's something we could, merge and prototype and stuff like that if we wanted to. But I'm also okay if we want to focus on other things.
And for people who forgot, the main difference is… Now it has the identifying and descriptive keys.
in… as a JSON array, as labels.
And, I also… Looked at what it would… There's a new entity Oh, goodness, what is it called? This entity scoping.
thing that is out as a pull request in the spec, so I also looked at whether this would extend nicely to be compatible with that, and it's fine. It just is another label that we would add.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:53:28 I'm very interested in, experimenting with entities in Prometheus. I'm just, I'm just not clear on, personally, how do I say, what is, what is enabled in practice, if you see what I mean? Like, Again, not an argument against it, I'm just saying, like, it's not clear, like… I kind of have my ideas for things I want to experiment with, but I'm, I'm not… it's not clear to me, exactly, sort of, what this unlocks, if you see what I mean, in practical terms.
David Ashpole (Google LLC) 00:54:02 It's… it's basically, like… You have a bunch of ideas for what you want to do with entities.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:54:08 Leon.
David Ashpole (Google LLC) 00:54:08 through the OTLP endpoint, right?
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:54:10 Yeah, exactly, yeah.
David Ashpole (Google LLC) 00:54:11 Right? And so, this is just saying, Let's make that work.
If it's scraped via Prometheus endpoint as well.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:54:20 Thank you.
David Ashpole (Google LLC) 00:54:20 Yeah, so that's it.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:54:22 I think I understand that part, yeah.
Yeah, I mean… I mean… Doesn't sound like it would… do any harm, so to speak.
Maybe it would… maybe it would also sort of, like, Mais.
Maybe it would sort of back up or reinforce the ability to experiment with evidence it is.
David Ashpole (Google LLC) 00:54:52 I actually don't think it's urgent to merge.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:54:54 Thank you.
David Ashpole (Google LLC) 00:54:55 I think the important thing for me was… Answering the question of whether we can support entities without breaking our current resource model.
Because if… we've been saying for a long time, I think, like, oh, well, we can't stabilize resource because we haven't solved entities yet. Or at least… That's been one of the things on the list. And my hope with this was more to say.
We don't need to break target info or other pieces like that in order to support entities in the future.
So that, for things like the Prometheus receiver or SDK exporters, That those could stabilize.
Without necessarily Needing us to solve everything around entity round tripping or compatibility there.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:55:49 Maybe I can mention something that we discussed at the previous entity call, which is, Which is treating all resource attributes as identifying.
And Akaya was also there.
So we, we, we kind of came to the conclusion that we should, we should add, You should add a default of flag to Prometheus, where the mode becomes exactly that. That's when you don't have entities, and if that flag is enabled, then you treat all resource attributes as identifying.
I don't remember the exact motivation behind, but we had kind of a… I think it… it started with the… It's touching on the fact that The resource model does say, that all attributes are identifying, although Prometheus doesn't implement that.
we came to the conclusion that it would be useful to be able to turn that mode on. Could you remember more details from this, Kyle?
krajo (Grafana Labs) 00:57:05 Yeah, I think it was related to… the discussion around the scope in entities, you know, where you can say which resource is global, local, or unknown scope, and I said that, well, for Prometus, we don't really care.
Because we need to key, you know, pick something that is… that is global, Scope, basically, and identifying to… To distinguish series.
And it doesn't matter if we… try to pick the smallest one, or we pick all the identifying attributes.
For our purposes, it doesn't matter.
So, why not just… pick all of them and not try to figure out scope. And just… basically, what came out of it is that we can ignore scope.
In Prometus, largely, especially when, you know, trying to identify series, because we don't care, we just need something that's globally identifying, and if you take all the identifying attributes, that's going to be globally identifying, and that's it.
So, and then… then I think that spiraled out into, okay, but then if there's no entities, then what do you do? And then this came up.
David Ashpole (Google LLC) 00:58:17 Do we… Arve, are you just planning to play around with this right now, or is this something we should put as… like, May language in the specification?
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:58:29 Nope, nope.
David Ashpole (Google LLC) 00:58:30 We need to wait until after we talk about B versus C1.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:58:35 No, I thought adding this mod would be, independent.
So, I was thinking, I was thinking of just opening a PR with that mode.
Behind the flag.
David Ashpole (Google LLC) 00:58:50 just in Prometheus, or would… do you think we should play around with this elsewhere?
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:58:55 I, I thought… I just thought of Prometheus right now, like, Where else would it be? Like, do you mean… do you have… do you mean.
David Ashpole (Google LLC) 00:59:05 I mean, like.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:59:06 respect.
David Ashpole (Google LLC) 00:59:07 We have all sorts of, Prometheus to open. I guess we have the remote right, and… This wouldn't work in the… I guess it would work in the Prometheus exporter as well.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:59:19 Oh yeah, do you mean, like, within the auto collector? I mean, I'm not… I'm not so familiar with the collector, so… but I guess, you know, you could say, you know, if I open the PRT pro… or if it's merged in Prometheus, I mean, you could pick it up, in the collector, right?
David Ashpole (Google LLC) 00:59:36 Yeah, yeah.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:59:37 Do you think…
David Ashpole (Google LLC) 00:59:38 That's why I was asking about the spec. Like, do we want to write down some… Like, a development section in the spec describing what we want to do, or… Or we can just implement it and play around and treat it like a feature, and say we'll put it in the spec later.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 00:59:52 I thought of the latter, like, I didn't even think of the spec. But I mean, since it's behind the flag, I mean, it would be fine to just introduce it in Prometheus, right, and then… and then formalize it via spec.
David Ashpole (Google LLC) 01:00:10 Sure, sure.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:00:12 Maybe review it.
David Ashpole (Google LLC) 01:00:14 request me on it, so I can…
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:00:16 Yeah, sure, sure, sure. I'll keep that in… I'll remember… try to remember that, yeah.
And so I'll… yeah, I guess I'll… I guess I'll defer that to you, and what to do further, like, with spec language and… Oh, and collector stuff.
David Ashpole (Google LLC) 01:00:32 Okay.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:00:33 That's… that's my thinking.
krajo (Grafana Labs) 01:00:36 I think, just to give a bit more context as well, that I… I keep hearing people complain that you know, they send OTAL to Prometus or Grafana, and it doesn't… it happens to not have, you know, service As a thing in it.
So there's no service name, service in society. So there's nothing to, you know.
so… so you don't have, basically, job instance, job and instance, meaning that you cannot distinguish the series. So what happens is people… look into their metrics and say, okay, I'm going to figure out by hand what labels to… or attributes to promote, so that I can make my series, distinct.
And… If we had this mode of just… Taking all the resource attributes, making a hash out of it.
Or taking, you know, entities into account, then they wouldn't have to do this by hand.
And also, it would mean that people don't… Kind of leak resource attributes into metric attributes, which in turn means that they are stored depending on it in dashboards and everywhere.
So it's kind of a… Things… You know, leak into what… Things dig into each other because of this thing where we cannot distinguish series, easily.
David Ashpole (Google LLC) 01:02:06 Yeah.
we've had the same problem at Google, for what it's worth. Like, I think this… The questions in my mind are, should this be a thing that happens?
When you don't have an instance and job, automatically.
Or should this be a mode that you turn on, and it happens for everything?
Or… I think it's been proposed in the past that we would just always do this.
But, like, those are the questions in my mind.
krajo (Grafana Labs) 01:02:40 We talked about this with… Yeah, sorry about… sorry, go ahead.
David Ashpole (Google LLC) 01:02:43 Sorry, I agree it's useful. No, now you can go.
krajo (Grafana Labs) 01:02:46 Yeah, so we talked about this with Arva, and my reaction was, let's just make this the default, but Arve pointed out that people put weird shit into resource attributes, and then they churn. So, it's kind of hard to do.
So maybe your idea to provide it as a fallback if there's no… service defined that could be a way, although still maybe the churn comes up, so I'm not sure. I don't know.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:03:13 I'm also thinking that enabling it by default is at least breaking backwards compatibility.
So… so I'm… I was thinking, you know, to introduce it, as opt-in.
And then, you know, around a major versus no Prometheus, we could discuss whether it makes sense to enable it by default.
But I'm kind of, like, leaning towards it not being a good default, although, you know, I could be convinced otherwise because of the… these are, like, the potential churn, which can take… I'm sure it can take users by surprise.
David Ashpole (Google LLC) 01:03:55 I agree, I think just, like, ramifications for the SIG, and I know we're over time, so… If we want to enable it by default at any point in the future.
we need to delay stabilizing the resource sections of the compatibility spec. So I think that's the, like.
kind of what's at stake for the rest of this, right? Because once we stabilize the resource spec, we can't later go and say, oh yeah, now There's new fallback behavior, that… at least not… that's required.
Maybe we can put it in a should language.
I think that's just one thing to keep in mind, like, if… Or, the only other thought I had is, like.
Right now, we have a lot of musts.
In the resource spec, and so we might need to soften some of those before stabilizing So that we can have… like, a lot of our language right now is, like, you should do X, but may do Y, and then we'll have a configuration option defined.
For how that gets turned on, right?
So those are just things to keep in mind, but I think experimenting sounds good to me.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:05:08 Yeah, it will probably help our decision in the future also, if you have the experience with the opt-in behavior.
David Ashpole (Google LLC) 01:05:17 Yep.
I think our next meeting, so that OpenTelemetry cancels all three of the last meetings for the rest of the year, so our next meeting, I assume nobody's gonna wanna meet on January 1st. We're all gonna be… incapacitated, so I put the next meeting as January 8th. Let me know if.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:05:35 Okay.
David Ashpole (Google LLC) 01:05:37 I think I'm.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:05:37 I'm going to be on call on January 1st, so… Okay.
David Ashpole (Google LLC) 01:05:41 You will be sharp.
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:05:43 Yes, I'm afraid so.
krajo (Grafana Labs) 01:05:45 Yeah, I also stopped Drinking any alcohol since a month, just to prepare for the baby, so… I will be dry, for sure.
Arthur Sens 01:05:58 But, like, if we are all here next week, Even, like, I don't understand.
David Ashpole (Google LLC) 01:06:05 I'm sorry.
Arthur Sens 01:06:05 Oh, okay. Okay, so, yeah.
David Ashpole (Google LLC) 01:06:07 You guys are welcome to meet without me. It's just maybe less productive for all the Grafana folks to… You can meet with HotMe, too, you know.
Arthur Sens 01:06:19 Alright.
David Ashpole (Google LLC) 01:06:21 Alright, I'll see everyone.
Arthur Sens 01:06:22 I was like…
Arve Knudsen (Raintank, Inc. – Grafana Labs) 01:06:23 See you? Bye-bye.
krajo (Grafana Labs) 01:06:24 Bye-bye.
