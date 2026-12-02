SIG: Networking SIG
Date: 2026-11-30
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Giuseppe Ognibene (Coralogix)** 01:10 Hi, everyone.
**Ewan Smart** 01:12 I just added it.
**Giuseppe Ognibene (Coralogix)** 01:13 easement.
**Sven Cowart (ElastiFlow Inc)** 01:16 4 days.
Can you guys tell me that that terminal? This is awful?
It was at the time.
**Ewan Smart** 01:33 What was that, sorry?
**Sven Cowart (ElastiFlow Inc)** 01:35 Do I have a lot of background noise, or is it fine?
**Ewan Smart** 01:38 Hey, no, it's okay.
**Sven Cowart (ElastiFlow Inc)** 01:40 Good, thank you.
**Ewan Smart** 01:42 Okay.
**Antonio Martinez (Cisco Systems, Inc.)** 02:14 Everyone.
**Josh Halley (Cisco Systems, Inc.)** 02:15 Antonio Evans.
**Sven Cowart (ElastiFlow Inc)** 02:19 No.
**Ewan Smart** 02:21 Hi, everyone.
**Antonio Martinez (Cisco Systems, Inc.)** 02:32 So, something that we missed on the last meeting was, some sort of round introduction for new people, so today we have Ewan, Yeah, so maybe you want to introduce yourself if… Interesting one.
**Ewan Smart** 02:48 Sure, thanks, Antonio. Hi everyone, my name's Ewan. I'm an SRE for Cisco IT, and the team that I'm in, we manage all of Cisco's on-prems data centers, and I focus specifically on observability of those data center platforms.
So, data center switching, firewalls, and then load balancing as well, just trying to get as much insight into what's going on in our network at any time.
Yeah, that's a very brief introduction.
**Antonio Martinez (Cisco Systems, Inc.)** 03:22 Awesome. I do have a quick question there. How much do you use OpenTelemetry? I mean, is the data that you are observing today using OpenTelemetry, or you're using your own protocols and standards today?
**Ewan Smart** 03:34 So, at the moment, we're not using OpenTelemetry. However, I've actually spent my day… we've got a big push to try and use OpenTelemetry, and to start getting OpenTelemetry data into… particularly, at the moment, Splunk Observability Cloud.
But until now, it's all been, it's all been through Cisco controllers and using their data models.
So yeah, we're getting into OpenTelemetry, but not quite there yet.
**Antonio Martinez (Cisco Systems, Inc.)** 04:02 Awesome, awesome. So, that's the right moment, because, I mean, we were also at Fiscal, and one of the topics that we were discussing was modeling data centers. I think this is one of your main use cases.
And today, you're using some sort of fiscal proprietary telemetry modeling, so yeah, it's a good timing for you to have your expertise here.
**Ewan Smart** 04:25 Yeah, definitely.
**Antonio Martinez (Cisco Systems, Inc.)** 04:26 Awesome, awesome. Okay, I guess everyone else is not new, so… but let's go today. I have added a few topics, let's see… If there are more from others. For the issue that we were discussing last week about modeling network interfaces, a pity that Braydon is not here, because he has good input on that sense, but have you guys had time to review both pull requests?
to start thinking about what are we gonna do with hardware network and system network on that sense. The two requests that I'm talking about are the attribute one and the metric one, so let me go first to the metric one.
**Sven Cowart (ElastiFlow Inc)** 05:19 I have not had time, Antonio.
**Antonio Martinez (Cisco Systems, Inc.)** 05:23 Don't put it on there.
**Sven Cowart (ElastiFlow Inc)** 05:24 should deter it.
Tomorrow.
**Antonio Martinez (Cisco Systems, Inc.)** 05:27 So… Awesome. So, the… my proposal is creating, like, a network I.O. that is gonna… count the receive and the transmit byte. Here, we're gonna have attitude, like, interface name, post ID, direction.
We're gonna have also something similar, remember, that's for bytes in the unit, network packets, and here we are not gonna focus only on the data received from both the reaction, but also which, packets addressing are we using, like unicast, multicast, or broadcast. Here, what we are going to be measuring are gonna be packets. We are also going to contemplate here if there was any drop reason, like, we are familiar with drop packets, unknown… if I open the pull request, we are going to see other options.
Let me see if I can find it quickly.
Damn.
As soon.
Unknown Protocol as well.
Yeah, this car, hero, unknown, yeah, unknown protocols, those are the ones coming from the… SNMP data model, so yeah, that's something that we wanted to model. And then another one that was interesting is the interface queue size, that's measure… what is the cubacy of… in the queue of the data points that we have there. So those are the ones that we're proposing. I know this is just a starting point, but we will continue from there.
I don't know if you guys have any questions or follow-up.
Cleman.
I know Giuseppe had a few comments, thank you for that.
I appreciate it.
So, as I was mentioning, please take a look. Here now for the… For the activity, it's a way more simpler API that we are… Creating, an entity today, and the entity is gonna… where it was… Here it is. The entity is going to have a… a way to… to identify which is going to be the interface name and the inter… sorry, interface ID interface name, but we're going to have a variety of other attributes, which are gonna be, like, the… the index.
The description, the alias… the type and the NTU of that interface, so those are gonna describe what the interface is doing. So yeah, those are subset of new attributes that we would not have before, and I think it's gonna be great. As part of that prequest, we are also doing the entity part.
I don't know if you guys have any comment questions there?
**Sven Cowart (ElastiFlow Inc)** 08:18 Antonio, what are your thoughts on, That's the right way to ask this question.
Level, or the order that we should attempt to merge these pull requests.
As it relates to the larger entity model that's being developed right now.
So what just came to my mind, and it's been on my mind, is that Working on a larger entity model that will define Various entities and relationships.
Between those entities, one of those Could be, most likely will be, The network interface.
As one entity.
My fear is… That some of these things will change As the entity model develops.
But at the same time, I want to balance that with… I hate to just leave this on a holding pattern, Indefinitely, as the larger Proposals get developed.
Like, it almost feels like we need to get the entity work to a piece, where we say, alright, this is draft version 1, And then… Make sure that this… Let's draft version 1, and then keep iterating on Both?
**Antonio Martinez (Cisco Systems, Inc.)** 09:52 When you say change, please clarify that. You mean change that you're gonna add new attribute, or you're gonna change the key of the existing, the attribute, because if you…
**Sven Cowart (ElastiFlow Inc)** 10:03 Actually, less so on these attributes. I think these attributes are… are probably much more… Well established, but on the metrics side.
I'm gonna just… and just, thinking about last week's conversation, where we went back and forth around, like, well, is this actually a system thing, or is this a… Network interface metric, right? And as we figure out where the actual home for those metrics are.
Right, the packet metrics, then there will probably be changes where we might create something that then will get Deplicated in a month or two, because we realize it's in the wrong place.
N.
I mean, if we're, like, if we say that's fine, because we'd rather rapidly iterate on this.
Then that's good, but it probably needs to then… like, we need to put a note on maybe the metrics or something, saying, like, this is very experimental. I mean, I guess that is the point of them being in developmental status, but the problem is, when everything's developmental.
Developmental is taken less serious, because everyone's building broad against developmental anyways.
So… Do you get where I'm coming from? A little bit?
**Antonio Martinez (Cisco Systems, Inc.)** 11:18 Yeah, I agree. That was one of the comments that they have today. Have you thought about the hardware network, system network, the comment that they led at the beginning? Of course, until we don't agree on that, doesn't make any sense to merge the metric for requests. I totally see that point, because… If we say that we are gonna live with both, with system, network, and… the new network metric, which could be one option, which I'm fine.
we can still go ahead. If we say that we're gonna remove the system network, maybe it's a good… about timing to… to make changes later on.
For, for the, with regard to the hardware network, I think we… we can mark them as deprecated once we merge that purpose. For that, I am totally… With that being said.
the interface attribute, or the entity interface, I think, is blocking, so we can progress on that direction. And for the metrics.
Yeah, once the teams agree, we can progress. Why not? Of course, we are not gonna do something that we're gonna change in two months. I don't like that idea.
**Braydon Kains (Google LLC)** 12:27 I can actually make it to the entity SIG today, so I'll bring this up.
**Antonio Martinez (Cisco Systems, Inc.)** 12:33 Thank you.
Josh, do you have a comment there?
**Josh Halley (Cisco Systems, Inc.)** 12:37 Yeah, I've got… I've got one question, guys. So, essentially, the… what… the attributes which we're generating here in OTel for Metrics, they should essentially be a superset of whatever is feeding in there, right? So, it doesn't matter if… your source is SNMP, or your source is MDT. Essentially, it's… it's a master group, so… I think some of the namings and terminologies that came from SNMP or elsewhere doesn't mean that we need to carry it anymore, right? I think we need to take a step back and distill it down to what are we actually looking at?
you know, what… what does system actually mean in this context? What… you know, essentially you're looking at interface, or potentially global control plane.
characteristics.
So I'm just trying to make sure that whatever… just considering whatever gets built, that it's global enough that it can anticipate different telemetry sources in the network space to be, you know, the global substrate for whatever comes in in the future, should someone decide, in the future, I'm changing from one telemetry source to another. If it's an interface metric for a network system, then OTEL essentially is the… the Global Truth.
Does that make sense? Or did I just confuse.
**Sven Cowart (ElastiFlow Inc)** 13:59 No, no, that totally makes sense, and that's exactly why I expressed my concern, or my fear, because I think, like, we need to… Define what that global thing is, and it's gonna have to be larger than just saying.
This is a network interface.
and opening only a PR for that. I think we need some type of High-level idea of, this is a network interface, and this is a system, and this is how they relate, and this is how all the other parts relate to those things.
And so that way, we can say.
Alright, S&MP feeds values in this way.
Versus something else, might feed values in a different way, but they'll populate the same entities.
I'm just concerned, I'm a little concerned that… and we're working on it, it's just a timing thing right now.
of… If we don't have that sun, At least a draft of the global entity model.
We might make some wrong decisions here that are going to be have to be undone in… Short time.
**Antonio Martinez (Cisco Systems, Inc.)** 15:09 Absolutely. In ideal world, we should have that entity, but… but, you know, it's… it can change. Even we build that entity, huge entity model with everything correlated, things could change, or new protocol could exist, and we will need to support it, or… someone came with a new idea, or whatever. So, I like the idea, if we can do it in some short time, in the sense, like, I remember Robert and you put to… When we have a session, it is actually recorded, where Robert said… shared with, a diagram where he put, like, the interface, IP, the device, the neighbors, so I remember there was a bunch of entities on that diagram, but it was, like, a short, quick meeting that we had. We didn't set up that anymore.
if we can have that, I'm fine, pause in those things, but the reason why it took over those, because we… we need to start progressing. We cannot just keep adding a small, small attribute, and…
**Sven Cowart (ElastiFlow Inc)** 16:12 Yeah, I think… And maybe that's just a… we just have to know that going in.
To this, is that… In the spirit of continuously iterating and making things better, we're gonna have to… Except things that might change in the future.
**Antonio Martinez (Cisco Systems, Inc.)** 16:35 Do you want to take that action item of creating that entity model? Because we… we talk about… we take a decision about the system, and the network, and the network metrics?
**Sven Cowart (ElastiFlow Inc)** 16:47 Absolutely.
**Antonio Martinez (Cisco Systems, Inc.)** 16:49 Okay.
**Sven Cowart (ElastiFlow Inc)** 16:49 This is what I'm working on right now, so I'll have something at some point this week.
**Antonio Martinez (Cisco Systems, Inc.)** 16:55 That's cool. I don't know if you need help, or if we need to… To support you in any way there.
**Sven Cowart (ElastiFlow Inc)** 17:00 Yeah.
**Antonio Martinez (Cisco Systems, Inc.)** 17:01 Okay, we will catch up there. Next one. Awesome.
**Sven Cowart (ElastiFlow Inc)** 17:06 By the way, I say all that, I'm still gonna review all those things you posted, because I… I would like to see them get merged. There's some clear deficits where I definitely think we can already agree and move forward.
And make progress.
**Antonio Martinez (Cisco Systems, Inc.)** 17:20 Yep, I think we're in a room.
Any other comments before we close that, guys?
Okay, there is a few other pull requests, which… that's the one I was mentioning, that are simpler, and we cannot just do a small pull request, but yeah, they are important also. That one is from you, Sven, I don't know if… If you are blocked, do you need a semantic team to review it, merge it, or what is the status?
**Sven Cowart (ElastiFlow Inc)** 17:45 I've already messaged Ludmilla. It's gotten to the point about to get merged, and then there's a merge conflict that's come up several times on the spell check file.
And that's why I think it keeps getting pushed out, so… I messaged her this morning, hopefully she sees it and can get it merged in soon.
**Antonio Martinez (Cisco Systems, Inc.)** 18:03 Lovely. Okay. Gionamide, that doesn't really belong to the network, but it was part of the network path that I was doing.
we have today a geo namespace on the OpenTelementary Semantic Convention, just to add the name ID as part of the latitude-longitude.
others that we have there, so please take a look if you find time. And the other one, which is more interesting, That one represents, the hustling of an IP. It could be extract from a… Dns, resolver, and… At this culture.
reverse… reverse DNS resolver, so from the AP, you can get the… the hostname, or vice versa, from the… hostname, you can extract the IP. But yeah, it's identified the host name of an IP at the end of the day. So please take a look. I remember that we discussed that at the beginning of the networks SIG group with Rob also.
Hmm… point them to… to look into them. Perfect. Some update about the SNMP receiver. As you know, guys, we are show the code owner, so we added the support for locks, recently. Logs will represent the… Trump? Mmm… Correct.
Right, here you have… Yeah, trap configuration. We will support now emitting those notifications as compared. We will support the different authentication also for that, for V3, the other versions. That is already merged, I remember.
follow-up tickets could be, like, the MIPS. Today, we are adding the IDs, and we are not putting the actual MIPS name, so that will be a follow-up GitHub piece that we have there, and also support informs. We… we don't support today V3 version 3 Informs.
That could be because I… I didn't want you to create a really huge pull request, but they are here, and they're easy, if you can find it.
Quickly.
So, other optional.
MIP name enrichment for trap locks, that's the one that I was mentioning, created, and then the other one is, It's not here, but I will create it later, it's the informed.
And then that… that ticket is more like, we need to do some brainstorming about how we are going to convert OIDs into actual metrics and attributes. That's also related with why we are doing today the… modeling the network interface, because once we have those attributes standardized on OpenTemity, we can say, okay, this is a profile that you have, so if you are… On that device, these are going to be the OIDs to convert into those metrics and activities. That's kind of the ambition that I see on that project.
also why we were on QFCON, I was talking with tracks, and one of the… his main comment there was, like, okay, you guys are gonna add a lot of new telemetry data, but there is no instrumentation for that, but the SNMP will be a really good use case to… to make sure we put our new semantic convention standards there.
So yeah, I don't know if there is someone also in the room interested in SNMP receiver, or if you guys want to help, but as I was mentioning, there are two tickets, like the inform I will create later on, on the… meets a names… identifier for the… Okay, feel free also to… to see what we have today on the SNMP and proposed new issues, and we can work on them.
So, those were kind of my topic. I don't know, guys, if you have any… I remember… I know also, Josh, I've been working with the… with the OpenTelemetry and Cloud Native leads to ask for the Oracle units, so we can do a better simulation. I don't know, Josh, if you have any updates.
**Josh Halley (Cisco Systems, Inc.)** 22:29 So, nothing newer since the last update, so… They're looking at spinning something up, it should be achievable, but just waiting on the last, last update and, further details so we can actually get something Deployed.
But right now, the idea is building out, I think 6 or 7 router topology.
Which has equal cost multipath in there, and, traffic simulation for metrics.
So that you've got the ability to see the neighbors, see your topology, our different systems, and, generate the metrics needed to be able to look at what you guys are looking at in SNMP, and obviously emit other metrics for the future if you're looking at consolidation, so… For me, it's easy to build up things with Cisco, but clearly, if we want to bring in any other virtual router switch device, you know, it's… I think it's also pretty easy to bring in Sonic or anything else, so… I think let's get the topology up and running first, get some metrics submitted, and when everyone's happy with that, then we can look at, you know, other tweaks and adjustments and changes that we feel may be… may be needed.
**Antonio Martinez (Cisco Systems, Inc.)** 23:51 Sounds super interesting, thank you.
**Josh Halley (Cisco Systems, Inc.)** 23:54 Welcome.
**Antonio Martinez (Cisco Systems, Inc.)** 23:59 Okay, so that's with regard to that. I don't know if there are more topics From the people in the room?
**Sven Cowart (ElastiFlow Inc)** 24:14 Antonio, does it make sense to create an SNMP receiver project plan?
**Antonio Martinez (Cisco Systems, Inc.)** 24:21 Could you repeat? SNMP receiver what?
**Sven Cowart (ElastiFlow Inc)** 24:23 Project plan.
**Antonio Martinez (Cisco Systems, Inc.)** 24:25 Up pre… yeah.
**Sven Cowart (ElastiFlow Inc)** 24:26 You actually get a little bit… More concrete on, like, this is what we're trying to achieve.
**Antonio Martinez (Cisco Systems, Inc.)** 24:32 Yep.
**Sven Cowart (ElastiFlow Inc)** 24:33 Instead of just trying to work one-off issues.
**Antonio Martinez (Cisco Systems, Inc.)** 24:35 Yeah, that was one of my… proposal for the QFCOM, I don't know where it's land now, but, Seems like a long time already.
SNMP receiver, and then…
**Sven Cowart (ElastiFlow Inc)** 24:52 Yeah.
**Antonio Martinez (Cisco Systems, Inc.)** 24:53 From my perspective… From my perspective, we… the way our ambition in a few months is gonna be, like, we're gonna have, like, profiles.
to map, IDs.
To… Best number.
telemetry data.
Like, that we're gonna be defining, like, that example, that could be… will be one.
You were also mentioning, like, auto-discovery was also a quite interesting piece. Yeah.
**Sven Cowart (ElastiFlow Inc)** 25:27 Boy, Discovery.
**Antonio Martinez (Cisco Systems, Inc.)** 25:31 And you also highlighted that you… in your product, you guys have an SNP that you would like to donate it, but we proposed that instead of donating, like, a totally new thing, we extended the existing one, because we… as it is in development, we can make changes on the config, which was one of the blockers.
**Sven Cowart (ElastiFlow Inc)** 25:49 Yep.
**Antonio Martinez (Cisco Systems, Inc.)** 25:51 That's Sylv.
**Sven Cowart (ElastiFlow Inc)** 25:51 That's the right move.
**Antonio Martinez (Cisco Systems, Inc.)** 25:53 And to the lien on… on treating, like, a plan or a proposal, and then we can critique it, and the different team members could… could help there, not just you and I.
**Sven Cowart (ElastiFlow Inc)** 26:04 that… That makes sense.
It might… It'd be good to create just another board, then.
in GitHub, specifically for the SNMP receiver role.
**Antonio Martinez (Cisco Systems, Inc.)** 26:17 Nope, nope, and I didn't act.
How do you… the board is simple, but the… project that we're gonna be working there? Is it something that you want to gather from your existing SNMP, from your product, or… Do you have something in mind that we want to do?
**Sven Cowart (ElastiFlow Inc)** 26:43 Sorry, say that again?
**Antonio Martinez (Cisco Systems, Inc.)** 26:46 for… for that board, are you… are you gonna be creating tickets? Do you have something in mind, or do you want that we do some sort of exploration there?
What's gonna be needed?
**Sven Cowart (ElastiFlow Inc)** 26:57 posts… I was thinking, so right now we have in the… we have that network SIG board?
For all things that kind of fall into the network SIG.
I mean, I guess I just have… we'd have to see how to reuse that, because I imagine that I'm undecided.
I think some… it feels like we're gonna be loading up, if we do the SMP receiver work, on the same board as the board we're using for semantic conventions and managing various state of that, that… It might get rather noisy.
But we can try just using the same boarding.
See how that works for a little while, and if it becomes, like, that's becoming too much, then… We can always break it out later.
And… And more so, maybe it's, we need to update the existing this is probably what it is. We have the existing Network SIG, project plan in the community rebuild.
Once we figure out what the roadmap looks like, we probably just need to update that project plan.
with the roadmap for the S&P receiver.
**Antonio Martinez (Cisco Systems, Inc.)** 28:15 Absolutely, yeah, I need ideas.
That's cool, and… and then… what was the other thing? Yeah, I remember all the interesting thing. Giuseppe also mentioned last week about the… that ticket, that we said that we can do it for 2026.
Do you need any help? Is this something that.
**Sven Cowart (ElastiFlow Inc)** 28:40 No, no. I'll take care of it.
**Antonio Martinez (Cisco Systems, Inc.)** 28:42 We need it right there.
**Sven Cowart (ElastiFlow Inc)** 28:43 Yep, it's on my radar.
When we met on Monday last week, I forgot it was Thanksgiving.
And, yeah.
Was busy flying on Thursday, and then family time Friday.
**Antonio Martinez (Cisco Systems, Inc.)** 29:01 No problem, no rush.
Okay, and then there was that guy, let me share the screen again.
So… James Thompson was creating a couple of Pick it.
for your name ID, for sure, for you, attributes, and then if you have a chance to see that.
Okay, he's come and go in the direction, like.
Today, I think even here he explained it.
Here he's explaining that, for example, those, elastic, ECS, like, the ACS is some sort of the… their semantic commission from Elastic. They have those geo-name attributes, which is quite similar to the one that we have, honestly, but they also mentioned that they are using it under client designation.
server source, and so on and so forth. In OpenTelemetry modeling, we don't have that capability, so we will need to do it one by one. That was actually something similar to what we wanted to do it for.
**Sven Cowart (ElastiFlow Inc)** 30:25 Wow.
**Antonio Martinez (Cisco Systems, Inc.)** 30:26 IP, like, we wanted to have, like, the prefix, yes, and number, all of those for all of them, but yeah. So, his comment is, let's add the name ID attribute under plan destination, host server on source.
I don't know… If that makes sense to you guys, or if we want to tackle that, that would be a very easy ticket for someone starting on the team, so… But later, first, we need to agree if that makes sense, because the part that I don't like it is, I'm not sure if all the geo name, geo name… Alright.
Here it is. I am not sure if all of them make sense for a… Our source and destination attributes, like, continent, country, look, Halley name.
**Sven Cowart (ElastiFlow Inc)** 31:20 My feeling is that that.
**Antonio Martinez (Cisco Systems, Inc.)** 31:22 performance.
**Sven Cowart (ElastiFlow Inc)** 31:23 It does make sense.
**Antonio Martinez (Cisco Systems, Inc.)** 31:26 Okay.
**Sven Cowart (ElastiFlow Inc)** 31:29 That's how we do it internally as well.
Sorry, Josh.
**Josh Halley (Cisco Systems, Inc.)** 31:33 Maybe a stupid question, but in terms of topology awareness, we've got things in Kubernetes like topology-aware scheduling, and other concepts, like how we handle data center zoning and everything else.
And if we want cohesion between potentially scheduling activities that exist in Kubernetes for other placements, from a broader sense, does it make sense to look at how this works together? Because you could have tasks linking in with, activities that we're doing on the network.
For combined network metric decisions.
I don't know if it's overkill, but I just figured there's already some form of semantics in terms of topology from a Kubernetes perspective, and if we align a little bit to that, then, It could be useful having combined metrics.
**Sven Cowart (ElastiFlow Inc)** 32:27 As far as the geo attributes go, I don't think there is.
**Josh Halley (Cisco Systems, Inc.)** 32:31 Hmm.
**Sven Cowart (ElastiFlow Inc)** 32:34 I think it's a good point.
**Josh Halley (Cisco Systems, Inc.)** 32:38 like, I think from a geo perspective, you've got zones and that sort of thing, but I guess the question is, does… maybe it's overkill, guys, and I don't mean to make things more complicated than they need to be, but… If there is already a level of topology awareness.
which is being metric'd on. Does it make sense to consider that?
Maybe not. Maybe this is something totally different, and there's no connection at all, but… I was just thinking.
**Sven Cowart (ElastiFlow Inc)** 33:10 When you say topology awareness, what… do you have an example of something?
**Josh Halley (Cisco Systems, Inc.)** 33:15 Like, for topology, we're scheduling for workloads in the data center, you're actually using the network topology of the data center links for scheduling the workloads.
And that then links in under circumstance if you're using things like Litmus or Gremlin for chaos engineering as a means to basically bring in decisions.
directly within Kubernetes. And, you know, they've got their existing using tasks. You know, it's more for a scheduling perspective, and more for draining workloads and that sort of thing.
just thinking from an… since there is that network element to it within the DC, whether there's an overlap here at all. But from the sounds of things, aside from me, nobody's saying that that makes sense, so I guess we can run with something different, so… If there's no, overlap here, that's fine. I was just thinking aloud.
**Sven Cowart (ElastiFlow Inc)** 34:15 I think there might be, I just… I think I'd need to see examples, because I'm not as… I'm not familiar exactly with what you're talking about there. I know right now, and the… in OpenTelemetry.
As far as Kubernetes goes, there is… defined entities for something that would just be considered Kubernetes resources, and, then there's the… HuBlitz stats, I think, receiver in the collector, which generates those stats for the defined conventions for Kubernetes.
I'm… Not aware of a relationship or how they consider topology in the sense that you're talking about.
But I think it's a really good point, and I would love to learn more.
Or…
**Josh Halley (Cisco Systems, Inc.)** 35:09 So, what I was thinking about was, to pull it, so, so TAS and tar, basically.
Right, so topology-aware scheduling and topology-aware routing.
there are some, some, definitions there, which… but whether that links in with the hotel already, I'm not too sure.
Where do you want to… We've seen it in the context of, circuit or link… survivability is… survivability in the case of GPU scheduling, in the case that we've got spine topologies in the DC, where, certain links are… problematic than… You can make the decisions in terms of workload placement and moving it around that.
I, I guess… it's trying to solve a bit of a different problem, I just figured, from a topology perspective, you've got that characteristic, too.
But maybe it's a different kettle of fish, guys, so… If you're not seeing the connection here, then we can certainly… Just wrong with what you're… what you were describing before.
**Antonio Martinez (Cisco Systems, Inc.)** 36:24 But would that modeling makes more sense under a Kubernetes standpoint, not… From a network at some point.
like, those… Locations and topologies, which makes more sense here.
**Josh Halley (Cisco Systems, Inc.)** 36:43 So the topologies are almost exclusively data center, right, Antonio? So it's not, like, a broader, wide area network, and I think that's where the gap is at the moment, right? So in the DC, you've got, obviously.
TASENTAR, which sort of fit in, but as soon as you go outside of the DC, which is often the case in the network.
than those… Definitions are largely missing, right?
No, no, provider edge, or CE, or P, or any of that sort of stuff.
In terms of link definitions, or geos for that matter, and beyond the zones and, resilience factors.
So…
**Antonio Martinez (Cisco Systems, Inc.)** 37:24 Okay, my opinion would be as we're not gonna take that ticket today, so we're not gonna create a coalition. Do you mind creating a GitHub issue also with a few examples or ideas, as you in mind that?
And then we can discuss it on a follow-up meeting.
**Josh Halley (Cisco Systems, Inc.)** 37:41 So, so I can reply in the, in the, in the issue, and indicating what… what I was looking at, that's no problem.
**Antonio Martinez (Cisco Systems, Inc.)** 37:48 That could be really interesting, yeah.
**Sven Cowart (ElastiFlow Inc)** 37:55 But I… based on the little reading I just did, what does make a lot of sense to me is that what the… what we decide on, on GEO and even those cloud attributes has to be compatible with Tar and Taz.
And the results of those?
processes, so I… Hope you think you're onto something, Josh?
It does seem like, even feels more so that GEO should be one of those reusable attribute groups.
As if now they need… and even some of these availability zone… Attributes that we see in the cloud namespace.
Because we really need to also then be… be able to be stamped on to Kubernetes resources.
**Josh Halley (Cisco Systems, Inc.)** 38:54 So, so I'll… I'll update the issue with my input, and yeah, I guess we can… we can look at what… whether it makes sense to… adopt anything, or just junk it, and run with the geo IDs, as is described, guys.
**Antonio Martinez (Cisco Systems, Inc.)** 39:13 Braydon, do you know who are leading the geo, namespace? Do you have any idea?
**Braydon Kains (Google LLC)** 39:19 I don't. I've… Never looked at it before.
**Antonio Martinez (Cisco Systems, Inc.)** 39:25 Who knows?
No problem. It would be great to have also their input, because most likely that could be reused, not only on Networking, but also in other places, but… Okay.
So I'm gonna put that ticket here.
That's all from my site. Would you like, guys, to bring anything else?
Braydon for the… you mentioned that you guys are gonna move from development to RC, the system metrics.
Are you guys gonna pause that for the system.network, or are you gonna go ahead, or what's the idea?
**Braydon Kains (Google LLC)** 40:24 So, we want to make all the metrics that the host metrics receiver uses to go RC relatively soon. I guess I can tell… I can tell them to hold off on system.network.
Let's… let me see if I can get some kind of productive advice in the entity SIG today.
Because I really don't know what the right way To handle this is, like.
It feels like those metrics make sense semantically in the system namespace, because we're getting the information from the system.
It's about interfaces, and we want to be able to get more metrics about those interfaces, so we want to put it into an entity, but the entity only makes sense when it's actually attached to the host, and sometimes you want to sum across all interfaces on one host, and there's not really a good way to do that.
And so, like, I actually just don't know how to fit this into the model.
And maybe… maybe something productive will come out of the entity SIG today?
And… If it does, that might help us.
forward, but.
**Antonio Martinez (Cisco Systems, Inc.)** 41:45 Yeah, feel free to… Just share it with us? The output there.
**Braydon Kains (Google LLC)** 41:49 I'll let you know what happens.
It seems like all the time.
**Sven Cowart (ElastiFlow Inc)** 41:52 with you.
**Braydon Kains (Google LLC)** 41:54 Okay, thank you.
**Sven Cowart (ElastiFlow Inc)** 41:55 I have a feeling this is gonna keep coming up.
**Braydon Kains (Google LLC)** 41:59 It seems like the previous entity SIG wasn't… Heavily attended, but I… Wonder if that was… If that was just a one-off or not.
**Sven Cowart (ElastiFlow Inc)** 42:12 Yes.
**Braydon Kains (Google LLC)** 42:13 Definitely wanna hope to get Josh there, because he would probably have the best The best advice to… to give.
**Antonio Martinez (Cisco Systems, Inc.)** 42:25 Huh?
Alright, I think that was all for today, unless there are anything else.
Take care. Have a good one.
