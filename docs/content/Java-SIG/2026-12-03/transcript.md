SIG: Java SIG
Date: 2026-12-03
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Trask Stalnaker (Microsoft Corporation) 00:01:03 Hey, folks.
Really, are you representing, contributor X?
Marylia Gutierrez 00:01:13 Excuse me.
Today my head is… yeah, today my head is the contributor experience.
Trask Stalnaker (Microsoft Corporation) 00:01:59 We have a… We have topics this week.
Fantastic.
Let's, going to make executive decision to bump really, We'll give one more minute for… Books to join Cool, yeah, why don't I just hand it to you, Marylia? Do you want to share, or just talk…
Marylia Gutierrez 00:03:00 Whatever you like.
Yeah, I can, well, provide the feedback for people that don't know this. So, if you notice, on the the PR is the first time somebody contributes, there's always, like, a link for, like, thank you for your contribution, here's a survey, and I gather the feedback for a while, and then I go back to the SIGs and share what the people are saying.
So yeah, it has been a couple months since the last time I came here to share, so I also have separated, like, the core repo and the instrumentation for, yeah, the the amount was almost the same for both of them, so yeah, 9 and 10 replies, average score of 4.7 for a core, and 4.8 for instrumentation. The core one was only compliments, but good experience.
was a lot of compliments also about, like, the docs, project setup, and how people are helpful with reviews and feedback. So yeah, congrats to all of you who made that possible. We appreciate it. For the instrumentation, again, a lot of, like, compliments about the good experience and have feedback.
The suggestion. I copy as they put it there, because I'm not sure what, like, was the adding better AI review tooling. I don't know what the person meant by that, so I just copy as is, if somebody knows what could be done here.
And the other was the… adding the documentation about the usage of the review routing, but I put it here, I know that was… this was the beginning of September, because I know, Trask that you change it, like.
a lot of that thing, so I was like, prob… not sure if it is still a valid one. I don't know when you added the… how that part works and everything like that. So I just put it here, the date.
Trask Stalnaker (Microsoft Corporation) 00:04:45 Yeah. I think it's a… Still, I, I do think it's a source of confusion, sometimes. I'd recently, changed the, there's a, like, a reminder if it's stuck waiting for the author, I changed that, to just… from 5 days to 2 days to give them a faster feedback, because I think sometimes they don't know… didn't know that it was waiting on them.
So that part isn't always as clear as it could be when something is waiting on you versus not.
I don't know, maybe, like.
like, labeling, we could potentially label things to make it Clearer and more visible.
Marylia Gutierrez 00:05:38 Hmm. I do see a, like.
since I interact with a lot of repos, a lot of people are using the routes to reviewers and stuff like that, so I think, like, maybe there was also, like, this improvement in general, because people have been using the commands all around.
Trask Stalnaker (Microsoft Corporation) 00:05:53 Oh, the commands to, like, manually override it?
Marylia Gutierrez 00:05:56 Yeah, things like, routes to reviewers and stuff like that, so… Yeah.
Trask Stalnaker (Microsoft Corporation) 00:06:01 Yeah. It's supposed to do that automatically, but, like, sometimes it doesn't understand.
Marylia Gutierrez 00:06:06 Yeah, incorrectly.
Trask Stalnaker (Microsoft Corporation) 00:06:08 So yeah, you have to override it. Yeah, that's good feedback.
Would love to get more…
Marylia Gutierrez 00:06:19 Yeah, I don't know what that…
Trask Stalnaker (Microsoft Corporation) 00:06:21 I'm curious if, like, there was… because we do… we give a lot of AI review feedback in this repo.
And I wonder if… maybe if… They had a bad experience with it being Poor feedback? Or…
Marylia Gutierrez 00:06:37 Hmm…
Trask Stalnaker (Microsoft Corporation) 00:06:39 We… we have that PR dashboard setting enabled, which… Will auto-request the co-pilot review before it gets routed to reviewers.
So, once… PR author replies, addresses all the existing Copilot review feedback, it will re-request another one.
And sometimes that will, you know, like, it can take a while to get through all the… we have, over 300, Copilot review rules.
Yeah.
Marylia Gutierrez 00:07:20 I'm trying to remember, yeah, because I'm trying to see, like, I was looking at the message again, just to see if I missed, because they would put, like, adding Barrier Review Tooling, and then they put, like, some other stuff, and an example, I think, within that world was connected, like, an example would be using Code Rabbit.
I don't know.
Trask Stalnaker (Microsoft Corporation) 00:07:40 Do you have the, the PR?
Marylia Gutierrez 00:07:45 No.
We just…
Trask Stalnaker (Microsoft Corporation) 00:07:47 Is that something that you don't intentionally don't want to collect?
Marylia Gutierrez 00:07:52 Yeah, so I only know, like, the time they submitted, so I could go back and try to find, but at the same time, it's something that we try to… we keep it, like.
Trask Stalnaker (Microsoft Corporation) 00:08:01 Anonymize, yeah.
Marylia Gutierrez 00:08:02 Yeah, on purpose.
Trask Stalnaker (Microsoft Corporation) 00:08:04 That makes sense, yeah.
Marylia Gutierrez 00:08:05 Yeah.
And this is why, also, like, I'll wait for a while for a few of them together, then I come here and share, because if I share each one, you will know where it came from.
Trask Stalnaker (Microsoft Corporation) 00:08:14 Yes.
Marylia Gutierrez 00:08:15 So that is why I group a little bit. For this repo, it's fine, a couple of months. For, like, collector, I just have to wait for, like, 2 days, and you have already, like, 20 replies.
But then, like, yeah, like.NET took, like, 6 months to get, like, 3 replies, so yeah. I try to, like, keep also the schedule a little different.
Trask Stalnaker (Microsoft Corporation) 00:08:38 Makes sense. Cool! Well, thank you for the… bringing the feedback to us.
Marylia Gutierrez 00:08:44 Yeah, and thank you for all of you who made… that was some high scores and a lot of compliments there. So, thank you for not being an AI.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:08:52 sorry if you already mentioned this, but, like, is there any sort of, like, baseline, like, sort of average across all the repos, just to get a feel for how we compare to our peers?
Marylia Gutierrez 00:09:07 Oh, I have the values per… Repo?
The majority is around, like, 4… is between, like, 4.5… N5, I would say.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:09:18 Okay.
Marylia Gutierrez 00:09:18 That is, like, usually the average that you get.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:09:22 you know, I'm just thinking about, like, those, like, internal company culture, like, surveys that every company does, or at least all the companies I've worked on, and, like, you know, they… they give you, like, a team score, and they say, like, hey, how did your team do relative to your, like, company?
Marylia Gutierrez 00:09:38 And then…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:09:38 How did your company and team do relative to, like, other companies in the same industry? So, like, the relative scores are, you know, I guess useful context.
Marylia Gutierrez 00:09:47 Okay, yeah, I can start… when I… whenever I share this, I can also start adding the… The values for others and things like that.
I can do for following, updates here.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:09:58 But either way, I appreciate you coming and joining us and, you know, capturing all this data, so thank you.
Marylia Gutierrez 00:10:05 Oh, welcome. Yeah, I'm just… I was just saying, like, to Jay just now. Actually, I just came here to see if you guys are really working.
And then, like, Trask was like, no, let's put Marylia first, then she can leave. No, no, I'm gonna stay and watch and see what actually is being discussed here.
Trask Stalnaker (Microsoft Corporation) 00:10:21 Please. Please.
Alright. Well then, moving on. Let's go to… Lauri.
Preview flag for GenAI.
But…
Lauri Tulmin 00:10:42 I mostly added it so that you wouldn't forget.
Trask Stalnaker (Microsoft Corporation) 00:10:44 Oh, yes.
Lauri Tulmin 00:10:45 to this.
Trask Stalnaker (Microsoft Corporation) 00:10:45 Thanks, no, this one, I lost it in my notifications.
I guess, with 3L being the next release from Maine, we can… Oh, I see, so this was… You're asking if we can remove this for now.
Lauri Tulmin 00:11:09 Like, he's renaming some Gen AI metrics.
For whatever the latest names are in the semantic conventions.
And my question was, like, do we need to gate this rename somehow, or can we just do it?
Trask Stalnaker (Microsoft Corporation) 00:11:25 I think with 3.0 being the next release, we can just do it.
After 3-0, though, we'll… we'll need to… gate.
Does that make sense?
Lauri Tulmin 00:11:39 Yeah, it does.
Trask Stalnaker (Microsoft Corporation) 00:12:06 Cool, sylvain. Oh, man.
Yes, the long-requested.
Capture… body capture.
Sylvain Juge (Elastic) 00:12:18 Yeah, so today I finally managed to… like, make Copilot more or less agree that it was a good idea, and I'm not 100% convinced, but yeah, given the size of PR. But yeah, I'm just ringing here, like, for… to bring attention to it. So, the current focus is mostly on, like, text capture.
So, there is a bit of heuristic to, detect, like, is the content text, and try to avoid binary, so using, content type, headers, mostly.
And it's only focusing on Servlet 5 for now. So, like, the Jakarta API. And, like, once this part is done, I assume, other Servlet versions would be, likely, easier.
And, as a side quest to this, I think we could probably, like, maybe simplify a bit the semantic conventions that are related to this, because We have a CMT convention that where we can use an attribute and send either as text or as binary.
And when trying to store it, I don't know if we ever had such kind of, like, ambiguous fields, We probably have… need to have, like, a different strategy, depending on the context. So, we need to decide, like, either make the current attribute text-only, and provide a separate attribute, maybe to provide it as binary.
and because, like, this PR focused on, like, capturing it as text within the agent, but we could decide to Simplify the agent part to capture it as binary, and then leave something else decoded, for example, in the collector or somewhere else.
Trask Stalnaker (Microsoft Corporation) 00:14:10 Before we come to that question, let's a… tricky one, just for, understanding, is there… how much overlap is there with this and the snippet injection? Like, are they… Do they let… are they able to… Share some of the same, like, output stream tracking… Or they're completely independent.
Sylvain Juge (Elastic) 00:14:35 I think for now, it's completely independent, because, like, I haven't looked at the, like, snippet injection.
Trask Stalnaker (Microsoft Corporation) 00:14:43 Okay. I asked because…
Sylvain Juge (Elastic) 00:14:46 But I assume it should be more or less similar, because I assume there is some kind of, like, instead of buffering the inputs, we buffer the output with a snippet injection.
Or maybe it's working a bit differently as well.
Trask Stalnaker (Microsoft Corporation) 00:15:01 Oh, this is request body. Got it, okay, so totally independent, yes, that makes sense.
So, to your… the encoding question, whether to capture it I mean, I would… think… Consumers will benefit.
Right away, if we… Emit it as… if it is text, if we emit it as text, if we deal with the content encoding.
I worry that, like, sending it as… binary data.
Most backends aren't gonna… Deal with that very well.
At the same time, I would love to not deal with content encoding.
Sylvain Juge (Elastic) 00:15:59 Me too.
And, for example, like, if we decide later, I don't know, to have, like, binary data capture.
In the, semantic conventions for, Gen AI, I think it was introduced a way to, like, provide a way to upload, binary data, which means we could capture the trace without, capturing the whole, like, the content of the conversation, and offload the content of the conversation in a JNAi, to somewhere else, for example, directly to S3. So we could think about using the same kind of pattern to say, we capture the body, but what we capture is just a reference on something that is stored as binary elsewhere.
Trask Stalnaker (Microsoft Corporation) 00:16:49 Yeah, what do we say about…
Lauri Tulmin 00:16:54 How do you plan to use the captured body?
Sylvain Juge (Elastic) 00:16:59 This one?
Lauri Tulmin 00:17:00 Like, when you capture the request body, what do you plan to do with it?
Sylvain Juge (Elastic) 00:17:05 Because, like, we have an equivalent feature, within, Elastic product.
And so we store it, and the way users used to do it, is mostly, like, they need to debug, and, for example, like, they need to debug errors, or… Some of the transactions, and they are not able, like, to intercept what is, like, in between their services, so they just use this, just a way to capture the body.
But, no.
Trask Stalnaker (Microsoft Corporation) 00:17:36 I've seen… I thought that we had a more… I thought we had a more upvoted issue for that, but maybe not.
I've definitely heard this feature request, like, once a year for… 6 years now.
Yeah, Jack.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:17:58 Hey, so, on the content encoding bit, so you got some payloads which are, compressed. That's probably what's going on here, right? And, it's not that useful to send Compressed data, that is… you don't know the compression, codec up to the server, because then it's just gibberish.
And so this, this, there's a similar thing that's happening, or a similar conversation that's happening in OpenTelemetry Java. Somebody was complaining about, like.
our OTLP exporters, which send ZSTD compressed payloads up to an OTLP server, and they advertise that they can only accept GZIP-encoded responses.
But the servers disobey that and send ZSTD-encoded responses back, and we can't decode those, because we don't… know how to decode CSTD, even though we can encode it. And so, I think there's a need in the core to add a decompressor registry. We already have, like, a compressor SPI, but I think we need, like, a decompressor SPI as well.
And if there was a general purpose compressor and decompressor SPIs available, then instrumentation could use those to, you know, get, like, the plain text representation of these request bodies and record it.
Just…
Sylvain Juge (Elastic) 00:19:27 Yeah, it would be great. So, as a shortcut for now, do we just, like, ignore them? Because I assume, like, the most generic use case is more, capturing, like, binary payload, but, like, small amount of JSON that people send. And usually, in this case, it's not compressed.
But I realized, in the case of, like, general purpose, it would be better.
Trask Stalnaker (Microsoft Corporation) 00:19:50 So, Sylvain, is it limited to… is your concern limited to compressed format… compressed data, or, is it also for just… Because you're reading it via the output stream, and so you're getting byte data, and you have to apply the Just regular text encoding to it.
Sylvain Juge (Elastic) 00:20:14 Yes, and, like, because basically we have… sometimes have to guess, like, sometimes the char set is provided, sometimes it's not, and we have to basically guess and almost say, if we have nothing, we try to decode it as YUF8, and then decide what to do with it.
And… And so, yeah, this is where I think most of the complexity is, and so we have to describe something a bit complicated as a heuristic, whereas if it was just capture this amount of binary and hopefully somewhere else, it would be, We probably would just need to, like, capture a few headers to allow something else to decode it properly.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:21:22 Imagine that first bullet point there, ignore when content encoding as a different value than identity, that's gonna… that's gonna be a pretty, severe filter.
Most HTTP servers I've ever dealt with encode their responses.
Sylvain Juge (Elastic) 00:21:40 Yeah, the response is, but not, like, what the client sends.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:21:45 Oh, I mean that too. I want my clients to encode it as well.
Sylvain Juge (Elastic) 00:21:49 Yeah.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:21:52 But yeah, like, something's better than nothing, but, like, yeah, I guess, You know, we can do better than, than this if we abstract away, like a compressor and decompressor registry.
Trask Stalnaker (Microsoft Corporation) 00:22:09 How common is that?
Lauri Tulmin 00:22:11 Is the compression actually an issue? Like, How would a regular Java application handle compression?
I would assume that the servlet container internally handles something.
But everything else, like, how do you do it? Like, with the Charlotte filter, I assume?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:22:28 Yeah, that's true. You don't want to do it twice, either. Once for… you don't want to decompress once for instrumentation and once for the actual, like, application to consume that decompressed data, so…
Lauri Tulmin 00:22:37 And if you want to go.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:22:37 Speaking into the wrong place.
Lauri Tulmin 00:22:39 And if you want to do something more fancy, then maybe you place something in front of your Java server that does the compression.
Sylvain Juge (Elastic) 00:22:47 I think it should be more or less similar to what we have with multi-part data, where there is probably a servlet filter somewhere that implements decoding and splitting its parts, so…
Lauri Tulmin 00:23:00 Yeah, like, I can understand multi-part filters, like, people are using them, because that's the only way to upload a file.
But everything else, like, how common are those, actually?
Has anybody seen, like, some sort of, like, compression filter in the applications?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:23:23 Like, a compression? Like, something in the application that can take a compressed request body and decompress it?
Lauri Tulmin 00:23:30 Yeah.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:23:32 I use that in practice all the time, in all the applications that I've built. Yeah, like, all my servers except compressed payloads.
Lauri Tulmin 00:23:40 But… If you are, like, capturing the request, like, If you manage to hook up your capturing code in the… after, like, the… The filters, then the compression part would already be handled.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:23:55 Exactly, yeah, so that's kind of… I think we're saying the same thing. Yeah, somewhere in the… the filter chain, you know, the application framework is doing this decompression for you, so that, you know, it doesn't have to be done in application code, it's done in, like, a generic way. And so, it'd be silly if the instrumentation had to repeat that decompression that's already happening.
Lauri Tulmin 00:24:18 Yeah, but it might be difficult to discover, like, where exactly this should be done, I guess.
Or maybe, like, when the code reaches the first servlet.
Like, then the request must have passed through all the filters, and maybe there you can assume that, Whatever the request wrappers there are… there are, like, can already do the decompression and stuff like that.
Sylvain Juge (Elastic) 00:24:43 And I haven't even looked at it, but I assume if there is any kind of, like, servolet filter that provides a way to compress and decompress it.
And I assume it's more or less generic, and more or less everyone reused the same, or at least a limited set of libraries, because… I don't think people, usually implement this themselves.
Lauri Tulmin 00:25:06 Yeah, to all, like, I think some versions of struts could be set up so that they used only server filters and not servlets.
So… Could be difficult to figure out where exactly you can read the request.
Trask Stalnaker (Microsoft Corporation) 00:25:33 I guess, I mean, overall, I mean, since it's sort of a new experimental Future, as long as we kind of clearly know what we support, as long as there's a clear, like, message to users.
What is… what works and what doesn't?
You all have… you have it in your… the Elastic agent today, so…
Sylvain Juge (Elastic) 00:26:16 Yes.
Trask Stalnaker (Microsoft Corporation) 00:26:16 You have some experience with that.
And I assume users are using it, and they're using it successfully.
Sylvain Juge (Elastic) 00:26:29 Yeah, so there is, maybe a significant implementation difference. It's in Elastic Agent, like, the data is only buffered once, so directly from the… when the data is read, it's copied directly to, the output buffer, more or less. Whereas here, we need to store it in byte buffer, and then copy from the byte buffer to a semantic convention attribute. So it's… there is one more copy, and probably, like, doubles the amount of allocation.
But apart from that, like, the heuristic is more or less similar.
Trask Stalnaker (Microsoft Corporation) 00:27:07 So… Oh, are you streaming it directly to… where are you streaming it to in the… in your native agent?
Sylvain Juge (Elastic) 00:27:21 In a byte buffer, but the byte buffer is just copied, like, passed as is from, like, collection to being exported.
Trask Stalnaker (Microsoft Corporation) 00:27:30 Hmm. Oh, I see.
Yeah.
Sylvain Juge (Elastic) 00:27:35 And so, I try to make a kind of, like, attributes that would be passively copied and avoid duplication, but it's not possible, so…
Trask Stalnaker (Microsoft Corporation) 00:27:46 That would be, we'd have to add that into the SDK to have, like, a byte buffer.
attribute.
Sylvain Juge (Elastic) 00:27:55 there is a way to do that. I think it's called, like, value buffer, or something like this.
And… but, there is still, one copy.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:28:14 Yeah, I'm trying to remember how value works. Yeah, value… Value has a constructor which accepts a byte array, and the generic type of value for a byte array is a byte buffer, but there's no constructor for a that accepts a byte buffer as is. So, because I think, like, we, what do we do?
Trask Stalnaker (Microsoft Corporation) 00:28:36 to be immutable or something. Yeah.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:28:38 we convert it to a read-only byte buffer, but, like, I don't know, maybe we could relax that in some way, and…
Trask Stalnaker (Microsoft Corporation) 00:28:45 Safe, unsafe byte attribute.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:28:49 Yeah, or just, like, you know, have a validation in there, right? That, like, you know, if you're passing in a byte buffer, you know, you've already, you know, you're guaranteeing that it's read-only, so we're gonna validate that for you.
I'm open to that, if someone wants open to PR.
Trask Stalnaker (Microsoft Corporation) 00:29:14 Sylvain, sir, anything else you want Feedback on…
Sylvain Juge (Elastic) 00:29:19 Yeah, mostly feedback on the architecture, and, like.
Does the oop points make any sense?
It was a kind of pleasure to learn about all the variants and, like, supporting, like, JT, Tomcat, and every case was quite fun.
Trask Stalnaker (Microsoft Corporation) 00:29:39 Yeah, I mean, honestly, I'm surprised it's only 2600 lines of code.
So, that's encouraging.
Alright, let's… Then move on.
Jack.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:30:10 Hey, what's my first topic?
Oh, yeah, so… I gotcha. So I just came from the injector SIG before this, and this PR was merged to the spec a couple of weeks back, and it's all about establishing the criteria for auto instrumentations, like the Java agent, and their relationship to, injector components, like the operator and the injector, and anything that's going to install these automatically. And… The idea here is that, the main idea is that, you know, we establish a vocabulary, so there's, like, something called an injectable distribution, and that's, like.
a software component that we're, you know, the injector or the operator is going to inject. And we need these things to be safe, because we want to roll these out across entire fleets. So we want to say something like, inject instrumentation on every, pod in a big polyglot Kubernetes environment. And so, in order for that to be safe, we need a contract.
So we need the, a combination of the injector, the thing that's, like, that's gonna install the Java agent, and the Java agent, to be able to kind of collaborate on evaluating the application context, and making sure that they don't mount the Java agent in places where it's going to crash the application.
Right? That's what we want to avoid. We want this to be safe to do in all cases.
And so, there's certain things that a Java agent can detect, and can gracefully degrade when it detects, and there's certain things that aren't really practical for the Java agent to detect. Like, for example, the Java agent can't detect if it's running on, like, a sub-1.8 version. Like, that's not what it does, and so the injector takes care of that.
And, So we want all of these, these requirements about, like, you know, what constitutes, like, an environment where… for their safe injection, and who is going to be doing that validation, whether it's, like, the Java agent or the injector. We want all that to be, like, encoded in a contract.
And the contract is just, like, pros. Think like a Markdown file somewhere.
But we want that to be, you know, treated like a contract that is subject to semantic versioning. So, like, you couldn't do something like, add an additional requirement that the injector needs to check.
without, like, a major version change, or you, like, the Java agent couldn't, like, tighten, you know, its criteria without a major version change, that type of stuff, because we… we need these two kind of parties, the injector and the Java agent, to kind of collaborate.
And, and work well together. So, Yeah, so, I was thinking about sort of leading the path with this, and sort of sketching out an example of one of these contracts.
for the Java agent, and just, like, you know, going back and forth and seeing if we can arrive on something. And then, you know, if we like what we have, using it as an example for the other languages to follow. So I wanted to kind of bring that up as a topic and get your feedback.
Josh, obviously.
Trask Stalnaker (Microsoft Corporation) 00:33:41 crazy.
Jack Shirazi 00:33:43 Yeah, nothing would actually stop us from, Creating a second… jar, a second Java agent jar, which is 1.6 compatible, which includes the… Real jar.
And only detects the version… so when it's loaded, it detects the version, and if it is the right version, it loads the agent, and if it isn't, then it does nothing.
I'm not saying we should…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:34:14 I just brought that up at the last meeting as, like, something that, like, you know, could happen. But I think there are some versions of Java that, like, don't even support, like, the Java agent flag.
And so, like, if you tried to, like, if you tried to inject it and use that Java agent flag and it wasn't supported, you would crash that application.
So it's like… it's like that type of thing, where there is no opportunity for the Java agent to, to detect and gracefully degrade within its own source code, because it's just like, you know, something's gonna crash before it gets reached.
That's where the injector has to step in and uphold, you know, portions of that contract.
Yeah, and this person, Nicola, who's, like, you know, a colleague of mine from Grafana, just, like, you know, did some wizardry in the injector to, detect, you know, the… all different Java runtimes and all different Java versions, and, you know, in the effort to, improve the safety and confidence of, like, you know, mounting the OTEL Java agent, so… Some of this is in flight, and I think, like, you know, it's just a matter of, like, encoding it somewhere.
Writing it… writing down, like, these sort of implicit assumptions that we've all been operating under.
Bruno?
Bruno Baptista 00:35:41 Hey, hi Jack. Can you please give us a couple of examples of things that can be injected?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:35:49 Yeah, so, the set of injectable distributions right now are, like, the Node Auto Instrumentation, and Python auto-instrumentation, and .NET agent, and… Ruby has one as well, and PHP has one, so that's the set of languages that have One of these.
So, in, you know, an ideal world, we would like all of these things to document a contract in which they define their activation mechanism. How is it that you go and activate one of these instrumentations, distribution things? Language is hard. And, And what are the prerequisites for doing it safely, and who is responsible for enforcing those prerequisites? Either the, you know, that software package itself, or the injector, the thing that would be, that would be installing it.
Bruno Baptista 00:36:52 Okay, but this… is this to actually activate the whole agent, or parts of the agent?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:37:00 This is to activate the whole agent. The agent is, like, one thing in this, like, one example, and it's not about, like, activating individual instrumentations within the… within the agent. You know, Although, like, you know, there are some… there are some languages where… The auto instrumentations, like, they… are not good at detecting, like, an instrumentation incompatibility and gracefully degrading. Like, they're just like, hey, you know, we have HTTP library support for 1.1, and this library only has 0.9, but, like, we're just gonna install it anyways, and it breaks the application.
So, like, like… We, as, like, an open telemetry community, we want the auto instrumentations to evolve into being more safe in those cases, and doing more, like, internal jumping through hoops to make sure that they don't crash applications, to make sure that they safe… Gracefully degrade when there's some sort of incompatibility that, of that sort.
But the Java agent, I think, does a good job of it today.
Bruno Baptista 00:38:13 Okay, thanks.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:38:21 Whose question was this? What if conflicting instrumentations exist? Micrometer tracing, native spring boot, hotel starter?
Jay DeLuca 00:38:28 It's me, because we actually have a customer who just hit this, where they used the auto-injection, it injected the Java agent, they already were using micrometer tracing, and it caused all kinds of… Not fun stuff.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:38:42 So what, like, yeah, can you elaborate on not fun stuff? Because I think there's, like, there's different failure modes, there's, like.
at the most extreme end, there's the application crashes, and it's in, like, a crash back-off loop, and it can't respond to any of its main functions. Like, a lesser but still serious failure mode is, like, the telemetry is all borked. It's, like, incorrect, you know, because different things are stomping on each other.
And I think, like, what are you describing here? Which of that, which of those, or maybe something different?
Jay DeLuca 00:39:17 The latter. It was a bunch of traces, ID mismatches, context propagation issues.
Jack Shirazi 00:39:25 So the context propagation crashes… clashes, rather. We've seen that as well.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:39:32 Yeah, so in terms of, like, like, severity levels, like… Stopping the application from crashing is the most important goal, but to the extent that we, that we can, you know, detect existing telemetry that would conflict with the Java agent.
You know, I think that's a good thing to do, to try to detect that.
But, you know, obviously lower priority than… Things that would crash the app.
Jack Shirazi 00:40:04 Jay, did you see, Logs that, just had repeated exception traces.
From the… from that clash.
Jay DeLuca 00:40:15 I didn't see that in, particular, no, we saw just a bunch of, like, the MDC… Trace IDs being all out of whack.
Jack Shirazi 00:40:26 I think we saw, like, logs spamming because of the exception traces just… just repeating as the conflicts, Went in there.
We just told them to disable one of them.
Jay DeLuca 00:40:42 We're actually experimenting with, A feature in our extension that… Can identify whether the micrometer stuff exists, and then basically just not start the agent.
I don't know if that's the best way to handle it, but… Yeah, just trying to explore workarounds.
Trask Stalnaker (Microsoft Corporation) 00:41:05 I would be fine with that.
Bruno Baptista 00:41:08 I can also imagine that if someone tries to activate the agent like this in the Quarkus application already running the OpenTelemetry extension, it could also blow up.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:41:25 Yeah, so we wanna, you know, there's gonna be a long tail of these types of situations, just, like, different types of application contacts that, when they run with the Java agent, something happens that is, like, unexpected, that's bad. And, I'm trying to think, you know, what the right way is to frame this in a contract, because there's going to be unknown unknowns. We can't know about all of these, like, you know, different situations ahead of time, and we can't detect them all ahead of time, and so we almost have to, like, learn as we go and be okay with that.
You know, somebody could always invent a new, you know, equivalent of the Quarkus OpenTelemetry extension, and… you know, they invent it, it doesn't play nice with the hotel Java agent, and, you know, the OTEL Java agent, you know, then breaks it when it installs, or, you know, maybe it doesn't crash the app, but, like, the telemetry is wrong.
So… How do we encode that… that reality in this contract?
Jack Shirazi 00:42:34 Just going back to that contract, where… it's a document, right? Where is it gonna live?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:42:41 I think it should live in the Java agent repo somewhere, and maybe there's, like, an index in some more centralized place that links to all of the languages and their contracts?
Something like that. But, you know, I think it's the, you know, it falls under the ownership of the Java agent maintainers.
Trask Stalnaker (Microsoft Corporation) 00:43:09 Yeah, I would say, yeah, open an issue, Jack, and let's start listing, like.
Gathering requirements there, or known… anything known that people think of, and… we can… It's pretty easy to… How the agent goes spin up with, you know, micrometer tracing, or, you know, these different scenarios, and kind of see what happens.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:43:36 Yeah.
All right, will do. Thanks.
Trask Stalnaker (Microsoft Corporation) 00:43:45 Yeah, because I think it's going to be a case-by-case of, like, whether it's something we want to address in the agent itself.
Or if it's something we want to just state as a prerequisite.
Or if it's something we want to potentially you know, Have the agent back off.
Although that hasn't been… that hasn't been something… do we have any cases, Lauri, today, where… We kind of know, intentionally back off.
Lauri Tulmin 00:44:20 Like, you mean that we don't run the agent at all?
Trask Stalnaker (Microsoft Corporation) 00:44:24 Yeah… Other than, like, failures, startup failures, we'll back it off, we'll back off.
Lauri Tulmin 00:44:32 No, I don't think so.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:44:34 Well, that, like.
Lauri Tulmin 00:44:34 What constitutions have those.
Like, we back off in case of those, when, somebody's running an internal Java command.
Trask Stalnaker (Microsoft Corporation) 00:44:49 Oh, yes.
Yes.
Jack Shirazi 00:44:53 And also, if the agent is already installed.
Lauri Tulmin 00:45:12 Like, generally, I think it's impossible to give out, like, some sort of absolute guarantees that when you add the agent, it's definitely going to work.
There are, like, just too many things that go… can go wrong, like… Even agent writing something into the standard output can totally break the… whatever is, like, Expecting, some certain output.
Trask Stalnaker (Microsoft Corporation) 00:45:39 Yeah, this has been something that, like, we've explicitly not supported in the Java agent repo is… If people are running it along with, like, Dynatrace, or New Relic, or some other, Java Agent.
We have a… an issue open, and our… our stance is that You know, we'll accept Patches to make that experience better, but it's not something we're going to test, and… officially support.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:46:17 Lauri, on the… on the, you know, the point about, like, there's a long tail of, like, things that you can't anticipate that could cause the application to break.
I think… The distinction in my head is, like.
you know, if somebody comes… if somebody comes to you and says, like, hey, I had this type of application, and I installed the Java agent, and you know, my application checked all of the boxes, the prerequisite boxes, and it's still… it still crashed. Like, would the response be, like, too bad, and I want to add a new prerequisite box? Or would the response be, hey, that's a bug, and we're going to address that?
Like, can you confidently say that, like, you have this set of prerequisite boxes, and that anything that's, like, outside of those, within the best of your ability, you'll go and address as a bug?
Lauri Tulmin 00:47:12 I think, this far we have been, like, pretty lenient about, like.
whenever somebody has an issue, we consider it a bug, I think.
Almost always.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:47:26 And I suppose, in terms of, like, encoding those prerequisites in a contract, like.
you know, you can still make breaking changes that are considered bugs, right? Like, we make breaking changes to the spec pros, because we said, like, hey, we misunderstood the situation, and this was… we did the wrong thing. This is a bug.
And so, I guess, like, there may be still be a, like, a carve-out for those types of things. Like, some situation that, we didn't consider, and that we later want to modify the contract in a breaking way, but we're, like, characterizing the change in contract as a bug. Like, we missed something.
Trask Stalnaker (Microsoft Corporation) 00:48:08 And just to kind of qualify, what Lauri said, like, that has… that's… Definitely our stance for, like, application crashing and application behavior, breaking applications.
That… not necessarily our stands for… Telemetry conflict.
Like, the micrometer tracing scenario.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:48:38 Yeah, somehow we need to distinguish those two.
I'll think about it, and of course you all have the final say, but, like, I'll spend some brainpower on it and see if… I can… I can sketch something out that you all like.
Lauri Tulmin 00:48:56 Yeah, like, the only problem maybe is that, This far, like.
Usually, we accept stuff as our bugs and fix them if we can.
But, we are, like, taking no obligations. If you have some sort of rules, like, maybe this can be viewed as, like, Us actually, like, taking an obligation to support those applications.
Trask Stalnaker (Microsoft Corporation) 00:49:20 It's still best effort, is what we want to… Say.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:49:27 Yeah.
Trask Stalnaker (Microsoft Corporation) 00:49:29 And,
Jack Berg (Raintank, Inc. – Grafana Labs) 00:49:29 You don't want to commit to, like, unknown unknowns without, like, an uncapped, right?
Trask Stalnaker (Microsoft Corporation) 00:49:35 Yeah.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:49:36 I definitely see that.
Trask Stalnaker (Microsoft Corporation) 00:49:38 As long as we can… are allowed to evolve the list of requirement checks, Then, that seems reasonable.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:49:49 Well, and you always want in major versions, too, remember that, right? This is semantically versioned, so, like, you know, the Java agent, it's doing major release bumps every… every X day.
Trask Stalnaker (Microsoft Corporation) 00:50:00 So, we wouldn't… I mean, we wouldn't break something that previously ex… didn't work.
Without a major version bump.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:50:08 But…
Trask Stalnaker (Microsoft Corporation) 00:50:09 If somebody found a new edge case that's always been an edge case, For 6 years.
Wee… May not be able to… fix that.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:50:24 Right, and so…
Lauri Tulmin 00:50:26 Actually, we are going to do a breaking change in the next release.
We are going to remove one, instrumentation.
Or, like, we are going to remove support for old versions.
for RESTLAT library, and they're doing it for a good reason.
It would be a shame if we somehow managed to take that kind of ability away from ourselves.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:50:49 No, no.
Trask Stalnaker (Microsoft Corporation) 00:50:49 That's fine in major version bumps.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:50:53 I wouldn't even say it's fine, it might have.
Lauri Tulmin 00:50:54 In the 2X branch.
Trask Stalnaker (Microsoft Corporation) 00:50:56 Oh, yeah.
That's fair.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:50:58 I would say it's fine in minor versions as well, because this contract is all legit about, like, safe installation. It's not about, like, making any additional guarantees in terms of the telemetry schema or anything like that. That's, like, an orthogonal concern.
Lauri Tulmin 00:51:12 Yeah, I think we probably are going to, like, make a really small list, and Just continue as we are doing now.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:51:20 Yeah, right.
Jason Plumb (Splunk Inc.) 00:51:22 But I hope that we continue to draw the line at the JVM version, though. Like, jumping through a bunch of hoops to not crash an older JVM that we explicitly say we don't support?
That seems unwarranted to me.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:51:34 Well, and it's not… it's not necessary either, because… so, like, you know, there's some types of prerequisite conditions that were… are, like, impractical for an injector component to detect, and therefore enforce.
JVM version, we've already solved that at the injector, so, like, it's no problem for the, like, the Java agent to be like, no, we just, we support 1.8, and somebody else has to verify that.
Jason Plumb (Splunk Inc.) 00:51:58 Yeah, that's cool.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:52:00 But, like, you know, in other languages, in other contexts, like, and this is where it becomes, like, a back and forth. It's like, we want to automatically install these things as broadly as possible, and, you know, but we want to do so safely, so there's, like, a tension in terms of, like, who should check what, and what's actually technically feasible to check at different stages of the installation process.
Jack Shirazi 00:52:20 What's injection.
Lauri Tulmin 00:52:21 Only on a few JVM versions, like, what about all those unsupported versions in between?
does somebody, like, need to, like, does the injector need to figure out that, oh, somebody's running something like Java 18 and SP, like… That's not supported.
Although, maybe it works, maybe it doesn't, we don't know, we don't test it.
Jack Shirazi 00:52:45 There's also all the early 1.8 versions that aren't supported.
Where it will crash.
Lauri Tulmin 00:52:51 No, it doesn't.
Trask Stalnaker (Microsoft Corporation) 00:52:54 It doesn't crash, it backs off.
Or did we…
Lauri Tulmin 00:52:58 No, it somehow works. We made a hack so that it works. We say that it doesn't… we say it isn't supported, but actually, it doesn't crash anymore.
Trask Stalnaker (Microsoft Corporation) 00:53:09 We have a crazy smoke test for this.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:53:12 And by the way, that's the most important thing from the injector's standpoint, is, like, not crashing, right? So, like, a back-off from the agent where it doesn't do anything at all is dramatically preferred, versus, like, crashing.
Like, having requirements in terms of, like, what additional is required for telemetry to activate, for telemetry to be, like, emitted, that's, like, perfectly fine and encouraged. It's just, like, we gotta collaborate to not crash applications.
Lauri Tulmin 00:53:44 Is crashing really the worst thing? Like… I think that the good thing about crashing immediately is that it's obvious that something went wrong.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:53:54 In the context of the injector, where we want to install this broadly across, like, entire environments, sight unseen.
Like, crashing, it, it causes, like, reputational and trust harm.
Lauri Tulmin 00:54:08 Hmm.
Yeah, I'd still advise, like, testing the agent before running it in production.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:54:19 I would as well. And, like, I would say that whatever you're doing in production, in terms of automatic installation, you should do in your dev environment first.
Lauri Tulmin 00:54:26 Yeah.
Trask Stalnaker (Microsoft Corporation) 00:54:33 Alright, so it sounds like we've got a good… Next steps there.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:54:38 Yep.
And we're gonna learn as we go, by the way, so yeah, like, I don't… we don't have all the answers to all this stuff.
Trask Stalnaker (Microsoft Corporation) 00:54:47 Alright, we've got, a couple minutes left. Jack, anything you want to… highlight here.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:54:58 I'll try to speedrun some of this stuff. So, the first one is a PR from Jonathan Holliday was merged that, adds process context sharing, and so what this is all about is it is an extension mechanism that On startup, we'll write resource context to a shared memory location that a profiler can pick up to get, like, the exact resource context from the Java SDK, from reading that shared memory location. So, this only works in Java 25, there's… there's… there's more to talk about, but, you know, this did get merged, this was proposed and, you know, open for a while, and, you know, I think we should be thinking about, like, next steps in incorporating into the Java agent, and just, like, kind of how that looks.
Trask Stalnaker (Microsoft Corporation) 00:55:48 This is a new module.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:55:49 New module, that's right.
Jason Plumb (Splunk Inc.) 00:55:53 Does that OTEP discuss entities?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:55:57 No, I don't believe it does.
Jason Plumb (Splunk Inc.) 00:56:00 That's fun.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:56:03 But, you know, there's a proto-representation in terms of how this process context is written to the shared memory location, and so, I'm sure that the proto will update to include entity information, and, you know, it's pretty straightforward how you would do that.
Jason Plumb (Splunk Inc.) 00:56:21 But then how does a consumer of that shared memory location know when to re-read it?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:56:26 There's a separate mechanism for that. There's, like, some timestamp writing thing where it, like.
Jason Plumb (Splunk Inc.) 00:56:31 I'm just…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:56:31 For a change in time.
Jason Plumb (Splunk Inc.) 00:56:33 Awesome, man.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:56:33 represents the change.
Jason Plumb (Splunk Inc.) 00:56:35 Awesome, this is killer. I love it. I love it. Yeah.
Trask Stalnaker (Microsoft Corporation) 00:56:40 So, as far as getting it into the Java agent, it just needs to be, The component just needs to be added.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:56:50 I think so, and then I think it would automatically work. Although, like, somebody should test this out in, like, Java examples, and just, like, do, like, an end-to-end test type of thing.
Trask Stalnaker (Microsoft Corporation) 00:57:01 Alright, well, PR Welcome.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:57:04 Yeah.
The next thing, so there's this, there's somebody that wrote… added some additional diagnostic logging in, like, the log SDK, and I put together that, like, you know, we basically can't do any JUL-based logging in the log SDK hot path, because it presents the opportunity for, recursion.
Where the, you know, some log bridge component picks up that JUL log, and then writes it back into the log SDK, and then, you know, there's more diagnostic logs, and around and around we go. The Java agent has protection for this already. It has this, like, call depth mechanism thingy, But, like, having the log SDK depend on that call depth mechanism from the Java agent just seems too fragile, too brittle. And so, basically what I do here is I introduce, like, a new mechanism for the log SDK that, you know, will, you know, all the internal diagnostic logs from the log SDK route through this, and it protects from this recursion problem. And, you know, there's new guidance that says, hey, if you're ever doing any internal logging from the log SDK, you have to go through this mechanism.
And that will just, like, add some safety. So, take a look at this, because I'm blocking some other PR on… on them using this.
And… that's… that's that.
Jason Plumb (Splunk Inc.) 00:58:26 Is…
Jack Berg (Raintank, Inc. – Grafana Labs) 00:58:26 Orlando.
Jason Plumb (Splunk Inc.) 00:58:27 Yeah, Jack, is the context a reasonable way to, like, storing something in the context and then pulling it out later, is that not something that works for this?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:58:35 It would, right? But, context is built on top of thread local, and so, like, this is just kind of doing the same thing.
Jason Plumb (Splunk Inc.) 00:58:42 Yeah, okay.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:58:43 Although, maybe context is better for some reasons, like, I don't know, maybe I should consider doing that instead.
Jason Plumb (Splunk Inc.) 00:58:49 I was just thinking, it's analog to what we have to do for some of the HTTP instrumentation gating for export.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:58:56 True. Yeah. True.
Jason Plumb (Splunk Inc.) 00:58:59 Cool.
Trask Stalnaker (Microsoft Corporation) 00:59:03 Any reason not to simplify this? Guardedlogger.get guard… guardedlogger.getLogger.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:59:11 Yeah, more constructors, but yeah, fine. Yeah, it's all internal, right? So we can… we can be fast and loose with it.
Trask Stalnaker (Microsoft Corporation) 00:59:19 Oh, I see, yeah, yeah.
Oh, yes, time.
Jack Berg (Raintank, Inc. – Grafana Labs) 00:59:25 And then finally, so if you all have anything that we on the core side need to be thinking about or prioritizing in response to these ominous warnings that are all happening all over social media right now. Like, give me a heads up in private or, like, or, you know, in the back channel, like, the Slack channel, whatever.
Yeah, like, if there's something that needs to be addressed, I want to prioritize it, that's all.
Lauri Tulmin 00:59:53 Isn't it mostly about public key cryptography?
Jack Berg (Raintank, Inc. – Grafana Labs) 00:59:59 it's unknown. It's all speculative right now. They just say, like, that the warnings from, like, the, like, the Cloudflare CEO and the other people are like, hey, we've been briefed.
John Watson 01:00:09 And the NSA, and warnings from the NSA.
Jack Berg (Raintank, Inc. – Grafana Labs) 01:00:13 the NSA, they say, we've been briefed, something is happening, it affects, like, cryptography standards that are in use broadly, and they are affected, and it's not clear which of those are affected.
Lauri Tulmin 01:00:25 I think generally they are… they mean, like, the public key cryptography, like the RSA or Electric Curve.
Because, there is a quantum algorithm for factoring numbers.
But, but, like, the hash functions or the symmetric crypto, they just do some sort of will do.
or the quantum… Doesn't help my chiff Inc.
Jason Plumb (Splunk Inc.) 01:00:49 They're also worried about LLMs finding a shortcut.
Jack Berg (Raintank, Inc. – Grafana Labs) 01:00:53 Yeah, in the math.
Jason Plumb (Splunk Inc.) 01:00:54 In the math.
Jack Berg (Raintank, Inc. – Grafana Labs) 01:00:56 Big prime numbers are factorable.
John Watson 01:00:59 It's only gonna take 250,000 pages of lean code to, prove it, though.
Jason Plumb (Splunk Inc.) 01:01:06 I get that reference, Watson.
Trask Stalnaker (Microsoft Corporation) 01:01:11 Alright, folks.
Jack Berg (Raintank, Inc. – Grafana Labs) 01:01:14 That's the thing.
Trask Stalnaker (Microsoft Corporation) 01:01:14 Everyone?
Right?
Bruno Baptista 01:01:19 Bye-bye.
