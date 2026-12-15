SIG: Resources and Entities SIG
Date: 2026-12-14
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Josh Suereth (Google LLC)** 01:21 Hey, folks.
**Jake Dern (F5, Inc.)** 01:29 Bye.
**Josh Suereth (Google LLC)** 01:32 How we all doing?
**Jake Dern (F5, Inc.)** 01:37 Doing good. How are you?
**Josh Suereth (Google LLC)** 01:39 Good.
I, I only have 30 minutes here, because our… we do our end-of-the-year, like, reviews and stuff, and I have, like, so many hours of meetings, so I'm a little… unfortunately not quite as available as I'd like to be, but yeah, looking forward to a holiday season, and I believe… for everybody to just be aware of, OpenTelemetry usually, cancels all meetings for, like, the last two weeks of the year. So this is technically our last meeting of the year.
I don't know if the Governance Committee has actually sent that through, but just wanted to give everybody a heads up. I'll put it in the notes quick.
But with that, since we don't have a lot of time, Jake, do you want to get us kicked off?
**Jake Dern (F5, Inc.)** 02:36 Sure, yeah. So the, the agenda item that I added here, reporting Entities via instrumentation scope. This is the same agenda item that I originally wanted to bring up six weeks ago when I first joined the SIG, but I feel a little bit more prepared to talk about it now, having reviewed a lot of the kind of ongoing work.
That's been done, and, you know, what's, what's been tried, and, what the considerations are, and that kind of stuff. So I had filed that, preliminary issue, that was in the document there.
It's not a full RFC or anything, it was just, trying to outline, sort of, some motivation, for why this might be useful.
And why I think reporting entities on scope would be a nice thing to have.
I think what I'm looking for here is, is sort of… just kind of a temperature check, with the entity SIG, since I'm kind of new here, and seeing, hey, you know, does this sound like something that would be worth pursuing? And if so, kind of how can we start taking the next step? You know, would that be an OTEP? Would that be… You know, more conversations on the issue. Yeah, open to any feedback here.
**Josh Suereth (Google LLC)** 03:55 I can tell you about the history. This is something that was raised, man, like a year or change ago.
When we were initially talking about entities.
And I think I might have been the one who proposed it, by the way. So, like, I'm supportive of this as a direction. I think the main thing, there were a bunch of concerns, and I don't remember what they are, and they… I looked for this, like, 6 weeks ago.
All of our conversations were on a Splunk document, and when Splunk moved away from Google Docs.
all of our data got deleted. So, like, the links in our notes to some of the documents we have, we no longer have. So I actually don't remember what the objections are at all, and unfortunately, there's now no paper trail. Which is why, note to self.
the governance committee, like, requires everything to be owned by an OpenTelemetry account now for Drive, and if you write Google Documents, please use that, or give ownership to that so that we don't lose history. Anyway, I'd be… I'd be supportive of, like, if you want to work on a proposal around this.
I think this would be a great direction, and the next step might be a design doc, or, like, a proposal, or a scope, or, you know, those sorts of things. But one thing I want to call out is actually, so the… Inability to report more than one entity of the same type under the same resource. This is a limitation that we agreed to, and I don't know if that's the same as reporting entities under scope attributes. So I wanted to check on this one for, like, how important is… by the way, is this readable to people? Should I zoom in a bit?
Ultimately…
**Jake Dern (F5, Inc.)** 05:39 to me, so…
**Josh Suereth (Google LLC)** 05:41 I'll make it a little bit bigger. Yeah, so this second one, like, if you were to prioritize these three main problems.
Are you looking to try to resolve all three, or are you trying to scope to, like, the second one, and… The first one, right?
**Jake Dern (F5, Inc.)** 05:57 Yeah, I actually think the second one is the most important of the three, because this is, like, the main driver for, sort of, efficiency in terms of representation, at least from the point of view that we have.
**Josh Suereth (Google LLC)** 06:11 Okay. What, what's the use case you're specifically looking at? The same… Same resource.
**Jake Dern (F5, Inc.)** 06:18 Yeah, so the… I mean, you know, naturally, I think, at least in the case of the DFE or even the OTel collector, you have many entities of the same type, right? You have components or nodes, you might have pipelines, that kind of thing, that all fit under the umbrella of the application that's running.
Additionally, we tend to have a lot of, you know, resource attributes and resource level entities representing things like the containing, you know.
container, pod, namespace, Kubernetes environment, VM, you know, service, blah blah blah, right? There's a lot of stuff that ends up on resource.
And so, you know, if you have multiple entities of the same type commonly in an application, and you want to report entity information on all of those, having to introduce additional resources where you duplicate all of those kind of shared things.
really kind of hurts the efficiency of the representation. And so it would be nice to be able to have Entities reported on scopes, where you can just add another scope, and not have to repeat everything that's on the resource, in order to report another entity.
**Josh Suereth (Google LLC)** 07:28 Okay, so if I can rephrase the problem here…
**Jake Dern (F5, Inc.)** 07:31 Yep.
**Josh Suereth (Google LLC)** 07:32 It is that if you have a single application reporting many entities.
**Jake Dern (F5, Inc.)** 07:36 Yep.
**Josh Suereth (Google LLC)** 07:37 The cost of using resource is insanely high.
**Jake Dern (F5, Inc.)** 07:40 Yes.
**Josh Suereth (Google LLC)** 07:41 Yes, okay.
Gotcha. I… because that I absolutely agree with. Okay.
Cool.
And then… Did you have a proposal in this, or is this calling out issues?
**Jake Dern (F5, Inc.)** 07:55 This is mostly calling out issues, and at the end there, I have kind of a few bullet points, just sketching out a couple of ideas. Again, you know, not a full proposal, just some stuff that we were kicking around. But, you know, the way that we kind of designed it, or are designing it in the DFE, is to correspond every scope specifically to one entity.
And so something that we're probably going to do, whether or not this, like, work goes anywhere, is to place the entity type in the scope name field, and so that's, like, what that first bullet point is there. Maybe we would add… an additional field, like entity.type or something, to say, hey, the scope is an entity. It could be something that's purely additive, or maybe it's just a convention.
The ability to indicate non-identifying entity dimensions, for metric re-aggregation, so this is just kind of raising the fact that, if one scope corresponds to one entity, some of the attributes there are going to be identifying, and some of them are going to be, like, a metadata of sorts.
In the case of the DFE, something like that would be, like, a core relationship. Like, we have pipelines that are pinned to cores, and so, like, which core it runs on would be present on the scope attributes, so that you could re-aggregate by core, but you could also, you know, drop that dimension if you wanted to.
Another third thing there is kind of just maybe a way that we could, you know, implement something like that, like a scope-level entity ref. I don't think it would be exactly the same as what's on resource, because in, you know, the… my view, like, having one entity correspond to a scope.
makes sense, so not multiple, but at the very least, being able to specify, you know, which subset of the attributes is an identity, or maybe, like, which subset of the attributes represents even, like, a meaningful reaggregation boundary could be something that's cool, but… Not necessary, but yeah, just a few ideas there.
**Josh Suereth (Google LLC)** 09:41 Yeah, let me show… you… we have talked about this, right? The, where's Entities?
We've talked about this thing here, right?
**Jake Dern (F5, Inc.)** 09:52 Yep.
**Josh Suereth (Google LLC)** 09:53 of, and again, this is what we ended… we wound up with. There was a bunch of pushback around using scope.
Which I can walk into a little bit if you want, Because I… we'll probably have to pull a David Ash poll for that, because he was the one who pushed back against this on scope, but this was the idea that you can… Call for an entity, and you get something similar to a scope.
back, right? But it is effectively a sub-resource against the current resource that has an additional entity.
And this doesn't actually fix the protocol to make this efficient to report, which I think is also something that you're worried about, but it is kind of like a similar API that was proposed, to be able to do this, like, in OpenTelemetry APIs and SDKs.
So, like, what you're proposing is actually, instead of, like, for entity, when you grab a scope, you would actually pass in the entity in some fashion.
**Jake Dern (F5, Inc.)** 10:47 Sure, yeah, as an alternative kind of API, yeah.
**Josh Suereth (Google LLC)** 10:51 Yeah, and this is, the other thing that we… that you might want to think of, that I think is implicit in Dataflow, is how it might interact with, OpenTelemetry's runtime context.
So, this is… there was a… I don't remember where that… OTEP sits, hold on.
It might still be open, but I thought it was merged. Is it under… I don't see context here.
Huh.
The notion of context attributes was another thing that we, had debated, where you can, like, throw… stuff into context, and then it gets duplicated everywhere. But what you're literally trying to avoid is the duplication, right?
**Jake Dern (F5, Inc.)** 11:39 Yes, exactly.
**Josh Suereth (Google LLC)** 11:40 Yeah, okay. Yeah, I think… I think putting together a proposal of what this could look like, and what it means for OTLP, and OTAP would actually be a good thing. Have you… I forget where this conversation was, but I was told to talk to you about modeling entities in OTAP, by the way, as well. Have you thought about how you would actually model them inside of OTAP to report them?
**Jake Dern (F5, Inc.)** 12:02 Very little. It would probably involve adding another table of some kind. But, yeah, we haven't thought too deeply about it.
**Josh Suereth (Google LLC)** 12:11 Oh, that's fine. Yeah, I… I… that's also my gut reaction. Okay, so let's go back to your issue. I want to hear from other folks here. Sorry, I've been doing a lot of talking.
**krajo (Grafana Labs)** 12:33 Well, I guess, from Prometus' side, I'm just wondering how this will look like on a Prometus exporter, but… It's early days.
I mean, from… I'm certainly from, like, Primitive's point of view, These kind of entities have always been just dynamic labels, basically, so we didn't… Model them in a special way.
And I'm not sure if we will… do it, or it makes sense. Anyway, I will have to take a look at the proposal that Jake… Producers to have a better idea.
But I guess what I would ask from Jake is to write some you know, some idea about what you expect on the databases side, like, about searchability, usability, like, what do you expect us to provide on the database side? So not just the exposure, like, emission, but, like, you know, when we store it.
**Josh Suereth (Google LLC)** 13:43 And for context, Craig, you're… like… we still flatten everything in Prometheus, right? So, like, all the important labels get flattened into a big old time series of key-value pairs.
In Entity World, right?
**krajo (Grafana Labs)** 13:57 Yes, entities just give us the information of how to make that flattened time series unique.
So we do fatten everything, and also provide, like, an additional targeting for Series, which gives you the descriptive attributes and, like, the resource attributes.
So it's a little bit more complicated, but yeah, essentially, we flattened it.
And that's why I'm, like, a little bit… this hasn't really come up in Prometus Word, for example, you know, I, modeling… Entities inside applications, because you have the labels that just Give you that.
Out of the box, like… So I'm not sure, like… Again, I would be interested in what you want to do with them on the databases, right?
**Jake Dern (F5, Inc.)** 14:50 Yeah, just, a couple of, additional points. I did… take some notes that, yeah, I should think about features provided on the database side, A couple of additional things, so… Having, you know, some way, officially in OpenTelemetry to say that, like, some scope corresponds to an entity, you know, is nice because it, you know, kind of gives a backend a way to say, you know, hey, these signals are explicitly associated with this entity without having to have some kind of out-of-band information.
So that's, like, one aspect that we're after. I think something else that we're after is… you know… The intersection of this with, entity events, because we're very interested in also reporting on status information for entities, using some kind of standardized, like, open telemetry system.
And so if, you know, part of the existing proposal that's open, for, entity identity, an identity scope.
That one.
A lot of the kind of mechanics of that proposal, you know, intersect with this question of, can you have more than one more than one entity of a given type under a resource. And so, if you have, or if you can report entities via scope.
And you can have more than one entity of a given type, which I think would be very natural if you're reporting via scope.
then I think that would influence, you know, existing proposals around entity identity, and identity scope, and also how, you know, things related to entity events as well. So… That's another thing that we're kind of concerned about, in the short term, is making sure that the system overall can accommodate that.
**Josh Suereth (Google LLC)** 16:43 So one thing I'll add, the reason why you can't have more than one entity in a resource is actually a practical one, not a, like, conceptual one. It is, for backwards compatibility with systems that treat resource attributes as the only identifying labels, right?
We want to make sure that we don't break existing hotel users when entities come out. So, if we moved all the data into a new location, you actually have a breaking change where you can't move to entities until everything supports them, including back-end databases. So we want to make sure those attributes… Go into places that databases pay attention to.
The main problem we have with scope right now is that most of the ecosystem ignores it in some way.
Not most of the ecosystem, sorry. There's enough of the ecosystem that ignores scope.
that it's… it's a question of how much can you rely on putting data in it, is one of my concerns, right? So… you might want to do a little review, because I think you'll run into the same problem with scope and scope attributes. Scope attributes are relatively new to OTEL, And I don't know the current level of support across the ecosystem, because you didn't need to support them for OTLP 1.0, but by, like, 1.7 or 1.8 or somewhere around then, scope attributes now were, like, a requirement, right? So, it's… It's not guaranteed that every database will interact with them. Also, because today, you can completely ignore them, and your users might not even know that you have.
Right? So that's actually one of the more practical concerns here of, in the data model, what we tell databases, scope attributes are identifying.
And so, if you put an entity in there, those attributes become identifying as a layer underneath resource. In terms of having multiple different entity types, if you have the same entity type both in the resource and in the scope.
We can actually define what that means semantically, because there's actually a distinguishing feature here. It would be the same as if you have an attribute of name A in resource, an attribute of name A in scope, right? We have that problem today. So.
you have more wiggle room, the scope of what you can do that is backwards compatible. But the question becomes… like, the question again is not, what can we do, what are we allowed to do, what does the spec allow? It is how… how are users using it today with databases? And if we start sending them this data, is it a broken experience?
Or does it work? That's, like, the main question to answer here.
**Jake Dern (F5, Inc.)** 19:18 Yeah, Yeah, and, you know, I'll admit, this is not something that I've really thought about much before, but… in my head, anyway, I was, you know, viewing kind of this entity, like, let's call it, like, metadata, as sort of, like, a purely additive thing, in the sense that, like, if your system functioned before.
You know, and with all the OpenTelemetry semantics, as far as, you know, what constitutes, like, an identifying, you know, attribute or piece of information for a metric stream or something like that.
Knowing that then some subset of those attributes correspond to an entity, and that the scope corresponds to an entity is just, like, additional information that you could take advantage of if you, if you were able. So that… that was kind of a central idea to this issue. But maybe there's more stuff there that I'm not… I'm not thinking about.
**Josh Suereth (Google LLC)** 20:11 No, that's… that's 100% what I'm trying to say. I guess the TLDR, though, is go look at how many OTLP endpoints support scope attributes as identifying, first.
Because you might find them not well adopted. And so if we start putting identifying attributes there, that could be where we start to find all the problems with the ecosystem, right? Like, it should work, theoretically.
And I would like it to work, because I, like, again, I think the proposal is just very natural, especially no-tell, it's very clean. It's just, I don't know how much that part of the ecosystem has been adopted, because you kind of could ignore it previously. In fact, even internally, when I have to talk to our storage teams and get them to store this data, they're like, what is this data? Why do I need it?
For scope, specifically.
**Jake Dern (F5, Inc.)** 21:00 Yep.
**Josh Suereth (Google LLC)** 21:01 Yeah.
**Jake Dern (F5, Inc.)** 21:02 Yeah, I think the more interesting, like, potentially breaking thing that you mentioned, that I don't fully understand yet is you said that having more than one entity of a given type per resource could be considered a breaking change.
just semantically, semantically speaking. And so that's something that I'm interested in learning more about, because I'm… I was not aware of that.
**Josh Suereth (Google LLC)** 21:25 Oh, yeah, so, there's a few decisions that lead into this, so I'll go through the decisions, so you can, like, unwind which one, you know, you don't agree with, but… so let's start with, right now, an entity is basically a grouping of attributes.
So, host.id is the identifying attribute for host, but host.name is descriptive. An entity is a way for us to know what's identifying descriptive, but the attributes actually remain the same.
There is no such a thing as, like, you could… you could theoretically say that we have an entity called host, and it has an attribute called ID. But what we've done is we say, okay, the entity just has a set of attributes in it.
That are identifying are descriptive, and the identifying ones have to go into resource, or we break databases.
Descriptive ones don't have to go into, resource anymore.
Right? But we are keeping them there, because otherwise we break the existing OpenTelemetry ecosystem.
If I want the same entity in resource, I need to give it some kind of a role, or some sort of distinguishing Feature set to it.
when I do that, that would probably be a different attribute of some fashion, right? Naturally, when people do that no-till today, what they do is they actually prefix all of the attributes in resource. So if you have, like, two entities in a resource, they will… they will have one that would be, like, host, and one that would be, like, destination host or something, if they were doing that.
So, that's the area we have to go explore, of what the hell does that look like, what does that mean? And you're getting into a bunch of, like, things we sort of hand-waved or took short circuits on in initial Entities SIG, which is… We're requiring the entity type and the attribute names to be kind of the same. Like, there's this soft requirement that, you know, all of the attributes in a host entity start with host.
all the attributes in a Keats entity start with kates dot, you know, that kind of thing.
That's a soft requirement, that's not a hard requirement.
The more we model, the more that you're looking at, we might need to actually put some hard requirements around this in the future.
If you, if you want some examples of, like, how people are using entities and things, one thing I would recommend looking at, because we spent a lot of time on this, to make sure people understand the space we're in. In the OTEP for… I think it is this one here.
Yeah, I don't think it's a data model, I think it's the one about resource. If you look at use cases.
This is where we started to talk about how people are actually using OpenTelemetry.
how resource detection is working in practice to fill out, like, resources, and then we start talking about, like, the issues with databases and connection, and how these attributes all join together to form basically the same resource you had before to not break users, but also with the entity data model. So it covers the behavior, what we want, all that kind of stuff. So if you haven't looked through this.
This kind of walks through the constraints we put on ourselves when we did all the resource data modeling. Like, why it is the way it is, you know, that sort of thing. Try to keep this relatively… It's relatively clear, I hope. If not, just ask questions. But then here is the other part, is a survey of all the attributes people depend on, that the collector provides, and, like, where there's some wonkiness around providing entities. So, like, the Heroku resource detector, for example.
Provides Heroku things, it provides service things, and it provides cloud provider things.
What we ended up going with is we actually are saying this provides 3 separate entities.
And there's some sort of relationship between them.
there are times where that gets a little bit awkward. I think, for example, this one here, it provides Kate's cluster name, which I think is unique.
And that's what the… I have to go check how they modeled the entity. I think this is just the identity of that cluster, but there were some of these where we were getting, oh yeah, like, GCE provides a host ID, a host name, but it doesn't provide the other host attributes, and then the host detector provides host name and host ID, but it's a different host ID. Things get really, really ugly there.
That's where things started to fall apart. Same with the EC2, has the same host ID problem, right?
But this should give you an idea of the space of all the things that we have going on, like what Java does detection for, what the collector does detection for, and the space of entity detection right now.
What we haven't done is, for your proposal, like, understanding how scope is used generally in OTEL, I think… Yeah, that's the rubric. I don't think we have anything that did any evaluation of that that I can offer off the top of my head. I think that would be new… a new investigation of just, like, how is scope used? What can we do that won't break people?
Right? And how much flexibility. My intuition is you actually have a lot of flexibility in what you can do with scope.
What I don't know is what, what databases actually depend on. I'm hoping that they have adopted enough scope that you have a lot of flexibility and not a lot of constraints, because no one's really using it in depth. And you'd be the first one to say, hey, we can make this useful.
It's possible that we find out scope is a no-go because no one interacts with it, or we have to go through a whole layer of, well, let's start making it useful.
In a non-breaking way, and then kind of expand You know, make people want to integrate with it, kind of a thing.
I… Anyway, hopefully you get what I'm going for here, of, like, I think there's an investigation task, which is the next step, of looking into how things work today and how you can interact with them.
Yeah, here's…
**Jake Dern (F5, Inc.)** 27:34 I mean, but…
**Josh Suereth (Google LLC)** 27:34 By the original rationale for only one.
**Jake Dern (F5, Inc.)** 27:38 Okay.
I will… I will definitely review this whole document, because I, yeah, I didn't realize that this contained, that rationale in particular, and… and other constraints, so… that'll be really good. I guess the… yeah, this is the central question to me, you know, the resources only having one associated entity, and I assume this is of a given type, not… Not, like, one associated entity in general.
**Josh Suereth (Google LLC)** 28:04 Yeah, this, this is of a given type, but…
**Jake Dern (F5, Inc.)** 28:09 Yeah, because I definitely understand, like, all the existing, you know, wonkiness and usage you mentioned, and maybe some things that kind of sounded like conflicting, you know, sort of semantic conventions regarding what does things like host.id mean, and… and that kind of stuff. I guess, yeah, the central question in my mind is, if all of a sudden somebody says, hey, there's two entities of this type under a resources, is something gonna blow up?
Not necessarily, like, can existing, you know, vendors or systems take advantage of that information, which I feel like is always going to be kind of a lagging, a lagging thing, as with any new… extension to the protocol. But is that… is that the right way to think about it?
**Josh Suereth (Google LLC)** 28:47 Yeah, I mean, the main thing is, like, If I have an existing OpenTelemetry instrumentation that works today, and I add in scope entities.
**Jake Dern (F5, Inc.)** 28:57 Yep.
**Josh Suereth (Google LLC)** 28:57 That changes identity of metrics significantly, but the database isn't using it. What happens is, now, I had a working solution, I upgrade, and suddenly I get, like, duplicate metric rights, because scope attributes are ignored, but they are identifying and important, right? That, I would consider, like, an ecosystem-breaking change. If that doesn't happen, which maybe krao's gonna tell us about Prometheus, it's fine, but if that doesn't happen, then we're great, right? Like, we can move forward and expand. Go ahead.
**krajo (Grafana Labs)** 29:29 Yeah, I just wanted to mention, I looked into this quickly in Prometus.
land.
That, we put the scope attributes and scope information as labels on all time series, so they are identifying by default.
We can turn it off and not use them if somebody wants to get rid of them, but by the default, we put them there. So, as long as you don't intend to do, like, descriptive scope attributes for some Reason, this… basically works out of the box, like, we… you will not know what entities there are, but you cannot really break things.
And then the question becomes, like, in the future, what do we expect from the database?
We do have a design document about native metadata that tries to define use cases related to resources, entities, semantic conventions, blah blah blah, to be a bit more sophisticated on the database side. But that's just Prometus, so I can't… Look for other databases, obviously.
**Josh Suereth (Google LLC)** 30:39 Unfortunately, I need to drop.
But I would say, Jake, next steps, if you want to start putting together, a little bit of research into how you'd, like, model this in OTLP, I think building out a proposal would be good, whatever you're most comfortable with there. If you want to put together a PR, you want to do an issue, you want to do a Google Drive document, please we can assign it to the hotel GC so we don't lose it again. But I want to make sure, like, all the rationale and discussions we have are kind of captured somewhere public, and, in a document.
So… Sound good?
**Jake Dern (F5, Inc.)** 31:14 Yeah, absolutely. Yeah, I'll probably do either an issue or a PR, something of that nature. And yeah, I'll send a message in the channel.
Yeah, this is, this is good, thank you guys, this is very helpful. Yeah, I'll admit, a lot of these things are not, stuff that I usually think about, because I, I, like.
historically haven't really been super concerned with the SDK and other things. I've only really ever been concerned about semantic modeling and open telemetry, just kind of in general. I always work directly with the protocol and everything that I've ever done. I don't usually use SDKs and other stuff, so…
**Josh Suereth (Google LLC)** 31:51 Let's…
**Jake Dern (F5, Inc.)** 31:51 A lot of this is context and considerations that I don't necessarily take into account regularly.
**Josh Suereth (Google LLC)** 31:57 Yeah, that's, that's fun. That's where the rubber meets the road, right? If we don't have instrumentation that generates it, kind of doesn't matter if we have a protocol, because we can't write the protocol, right? So, awesome. Alright, look forward to the discussion. Thanks. See ya.
