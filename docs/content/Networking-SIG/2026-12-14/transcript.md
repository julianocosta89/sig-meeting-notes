SIG: Networking SIG
Date: 2026-12-14
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Antonio Martinez (Cisco Systems, Inc.)** 01:26 Hi, everyone. You need to wait a little bit more, so more people can join.
**Giuseppe Ognibene (Coralogix)** 01:31 I am Buna. How do we want.
**Antonio Martinez (Cisco Systems, Inc.)** 01:42 I know Isabel cannot make it today because he's sick.
Let's see if the rest… Braydon here, that's right.
**Giuseppe Ognibene (Coralogix)** 01:53 Antonio, quick question. Will you go to Fosden this year?
**Matthieu Noirbusson (Sensor Factory)** 01:57 Nope.
**Antonio Martinez (Cisco Systems, Inc.)** 01:59 No, man, I'm gonna make it. Fortunately, I… those dates, my wife is pregnant, so I'm gonna… I'm gonna be expecting around those time.
**Giuseppe Ognibene (Coralogix)** 02:07 Oh, congratulations.
**Braydon Kains (Google LLC)** 02:09 We wrote that?
**Antonio Martinez (Cisco Systems, Inc.)** 02:10 Thank you, man.
**Giuseppe Ognibene (Coralogix)** 02:11 Move it.
**Antonio Martinez (Cisco Systems, Inc.)** 02:11 I appreciate it, but I wish to be there. It's also the OpenTelemetry unplug right there, right the day after, but yeah.
**Giuseppe Ognibene (Coralogix)** 02:18 I think that being a father is more important than both of them.
**Antonio Martinez (Cisco Systems, Inc.)** 02:23 I thought about it, but yeah, I took a decision.
**Giuseppe Ognibene (Coralogix)** 02:27 Oh, congratulations.
**Antonio Martinez (Cisco Systems, Inc.)** 02:32 Thank you, ma'am.
Okay, so I think we have more people around.
As I was mentioning, Spain cannot make it, but we have Braydon there was some open questions from your side.
One of them was that you're gonna follow up with Ludmil and Jos about how to represent the host in the network interface. Also, around the same, Matthew and you had that conversation on the host ID on Slack.
I don't know, guys, if you would like to bring that up.
**Braydon Kains (Google LLC)** 03:05 So I talked to… Dr. Lamille and Josh while they were here in person, and they're… It's in… they didn't have much concrete for us to… specifically do, basically, to, like.
Follow-up process is doing for now, and… Have a way for the, Like, we just need to add something to Weaver to make the, relationships explicit.
And as for, like.
what if it's an entity that doesn't work if it's not related to something? We didn't come up with anything concrete there, I think.
It's something that does exist, that the… It's like a problem and format for entities that exists, but was sort of ignored in the interest of, like, just getting the initial set of entities going.
so, it's something we're just going to have to… talk about and come up with. Josh acknowledged that it's a… it's a… It's a pattern that actually exists, but… That we don't have a way to, like, explicitly like, state yet.
**Antonio Martinez (Cisco Systems, Inc.)** 04:18 So, with what regard Matthieu mentioned about the host ID is gonna be different.
If that's coming from a system, or it's coming from the network side.
Would that solve the problem, or would that make clear the problem?
**Braydon Kains (Google LLC)** 04:40 I think they're… The relationship is supposed to have, like.
a key, but I don't know if that means… I'm thinking of it in terms of databases. Is it like databases where, like, you need to have a… A reference key, and thus that that column exists in the table, so that you can join on what you're referencing.
Does that mean that host ID needs to be on network interface? I don't know.
I can check.
I don't know, is that… is that what the question was? Or was the question more about… I remember, Matthew and I were talking about,
**Matthieu Noirbusson (Sensor Factory)** 05:20 The question was also to determine if we just keep host ID, The subject last week is… was, also, I have two key words for, identify, but after… that's why, that's why I, respond to you, that… answer to you that, maybe host ID, keep OustID unique, is a good thing, but maybe we have to work on a resolver.
to generate a host ID, and to solve the problem that, if you observe, the… the host from the network or from somewhere else, you can generate the same host ID Because of the… the information are not the same from, Depend on, on… where you check, those information. Sorry, I'm not very clear, but…
**Braydon Kains (Google LLC)** 06:21 No, I think I understand what you're saying. It's just a… it's just a problem we… We've never run into.
You know, When we're talking about hosts, the way that we think of them when we're, like, monitoring fleets of VMs are monitoring a Kubernetes node or something.
This idea of a host Good.
Could it.
Resolve a different… identity based on where you read it isn't a concept that's come up. So, to be honest, I'm not sure how to handle it, because if I just think of metrics backends, metrics backends, they just know They just know an ID.
for… for something, and then, like, that creates a metric identity. So, I don't know how any metrics back in today could be told, hey, these two values for host ID actually mean the same thing, or, like, how they could figure that out. I… I am… Not sure at all.
**Antonio Martinez (Cisco Systems, Inc.)** 07:26 What's your name?
I have also the feeling that the entity state is not yet that mature for those things, in a matter, right? Also, the pull requests from Dimitri have been… link it several times, which is not merged yet, neither.
**Braydon Kains (Google LLC)** 07:46 Yeah, Dimitri doesn't work on, doesn't work on hotel stuff anymore.
**Antonio Martinez (Cisco Systems, Inc.)** 07:51 Correct, so I don't know if someone is… Tracking that after, or…
**Braydon Kains (Google LLC)** 07:59 I am unsure.
**Antonio Martinez (Cisco Systems, Inc.)** 08:04 So, how do you think, guys, we should progress with the… because somehow that's blocking the… That pull request, in which we are, adding the… Network interface entity.
And the network interface entity is going to have to identify as the host ID and the network interface name.
Are gonna be the two keys.
**Braydon Kains (Google LLC)** 08:28 Yeah, I'm not sure about this, cause… process as an interface does not have the host ID on it.
Now, when… That… when the entity is produced by the host pictures receiver today, it's all resource attributes, and the host ID gets plucked onto it anyway.
So, like, that's how it ends up getting reported.
But the host ID isn't part of… The process entity as defined, so… That might just be a question for semantic conventions maintainers.
Maybe I'll start a thread in the semantic conventions space.
**Antonio Martinez (Cisco Systems, Inc.)** 09:12 Mmm.
Okay, so let's… let's start by doing that, and maybe we also can remove the host ID from the… from the equation in the entity for now, until we have more clarity, also, that maybe can… because we are not gonna… put in production. I mean, we're not gonna put that into a customer production tomorrow, neither. So, yeah, we can evolve, I guess.
**Braydon Kains (Google LLC)** 09:46 Yeah, I think because… because the process entity doesn't right now.
And it's, like, the base… sort of the same problem. I think we remove the host ID, and we get this merged, and then… if it comes out that both process and network should have the host ID on them, we can add it in a follow-up.
**Antonio Martinez (Cisco Systems, Inc.)** 10:06 Good delivery.
**Braydon Kains (Google LLC)** 10:11 That is… that is one thing about the entity relations that… that I don't understand. I think the idea is that The entity state event.
Comes with, basically.
identifying attribute for one entity, what the relationship is, and then identifying attribute for the other entity. And in that case, the identifying attribute doesn't need to exist on both.
like… The event, the entity state event is probably Network Interface with interface name.
part of… And then host with host ID.
And… In that… when reporting that specific piece of data.
you don't need the host ID to exist on one, or the… or, like, a list of network interface names to exist on the other. It's just, eventually, the backend will have received all of the states, and thus figure it out. So I'm leaning towards the host ID doesn't need to be on the network interface attribute.
entity, sorry. The host ID attribute doesn't need to be on the network interface entity.
But that being said, the other thing that Matthew and I talked about was about, like, adding some guidance to host ID, for more esoteric cases than we currently have. And… I think it's not a question of whether it should live there, it's just a question of, like, docs shaping.
the only thing I'm worried about is that one host ID page where we list the priority order of detection.
Needing to be… Shelved with, like, every operating system.
that we could detect, and, like, exactly how to do it, like, I feel like that… Should… be referenced separately in the… The exact, like, detection order and priority mechanism should be.
relatively easy to just, like, look at at a glance and understand, but that's more of a docs question. That's not a question of, like, whether this is how it should work. Like, this is… Post ID is probably the right place for this stuff, it's just… You know, how we're gonna… how we're gonna tell people how to do it.
**Antonio Martinez (Cisco Systems, Inc.)** 12:29 Do you think we can create a… Ticket for the host AD representing a network device, Matthie, in case you are interested, as you are the one leading that, you can take that over, or do you think you have the time for that, or are the interest?
Yeah, perfect.
**Matthieu Noirbusson (Sensor Factory)** 12:50 Sorry, yes, I'm like… Okay, who knows?
**Antonio Martinez (Cisco Systems, Inc.)** 12:57 So I will… I will try to create the… the GitHub issues later on, and I'm passing to you.
**Matthieu Noirbusson (Sensor Factory)** 13:03 Okay.
**Braydon Kains (Google LLC)** 13:04 And I'll talk to the, the system semantic interventions people.
We're working on that area right now to decide exactly how to… How to shape that.
**Antonio Martinez (Cisco Systems, Inc.)** 13:15 Thank you.
Okay, that was really useful.
On the other topic that we had is the system network and the… Should go in the direction more of process.
So this would be deprecated, the system… the system network metrics?
Did you follow on that? Have you thought about that?
**Braydon Kains (Google LLC)** 13:42 Yeah, we haven't gone through deprecation, but we're not putting them into release candidate.
**Antonio Martinez (Cisco Systems, Inc.)** 13:57 Does it mean that we can't progress with the network metrics, and maybe have both of them at the same time for a period, and then we decide?
**Braydon Kains (Google LLC)** 14:06 I think so. I think we can continue with The metrics that we wanted to add, the network interface metrics we wanted to add, we can continue with them and basically not worry about system.network overlaps, because we are going to move to those.
**Antonio Martinez (Cisco Systems, Inc.)** 14:23 So… I'm gonna update my pull request about network interface attribute.
Removing the host ID, I think that's clear to everyone.
And the Networking metrics is already ready for review, so if… once I have that, I will let you know. For the other one, feel free guys to take a look.
That pull request, as I was mentioning before, is there for the host name to… to represent the… The hostname of, A final beat.
That one is a DNS, that one was in the backlog for a long time. I asked the guy from the ABPF, Guseuseppe might be… have some context about that, too.
So, I don't know if you remember, guys, but we mark the DNS questionnae itself required to opt, and that was a really simple change, really clear, but there were some other questions, if we make it opt, recommended, and so on and so forth. Ludmila and Sven brought that concussion.
No more just make the changes, like, a few hours ago, so if I really approve it, if you guys could also take a look, and we can expedite that, because that was opened in July.
That could be great.
**Braydon Kains (Google LLC)** 15:36 Is there a link to that?
No, it's okay, yeah.
**Antonio Martinez (Cisco Systems, Inc.)** 15:40 Yeah, that's here. Let me put it on the chat so you don't have to open them.
**Braydon Kains (Google LLC)** 15:45 I remember we actually finished that discussion a while ago, I think we just…
**Antonio Martinez (Cisco Systems, Inc.)** 15:48 Correct, but anymore, just focusing on other… other business, so I guess he didn't follow up much.
Okay, let me see what's done.
Okay, that was just a follow-up for Sven, nothing new. For the Oracle Cloud, Josh was mentioning to me about different options for topology for the router switches and, for that topology to build. Let me see if I can find it quickly.
And… give me a second… True.
She was… proportion. Hmm… This is internal, Cisco works, by the way, but that doesn't… it's not important. So he proposed, like, four options. First one is the simpler one, which is just a switch and a router, and then just having only SNMP.
And the other option is, just a router.
The other option is a switch and a router with SNMP and also GMI, and the other one is a switch and a router on multi-vendor. We are on preferable of having option C, option D. I mean, the perfect one will be option D, because we will not just test disco… devices, but other ones, but it's a little bit complex for him for setting this up as he… I mean, I mean, he knows about the different vendors, but… it might be different, more painful. Do you guys have any comment or suggestion, or you would like to propose something? I mentioned to him, like, C or D are fine to me, and Alec.
Also mentioned that, bring the benefits of the multi-vendor.
Alec has been joining the meeting, like, a couple of times also.
So, I don't know, guys, if you would like to bring… Something up about that, or… if you're fine with that.
**Matthieu Noirbusson (Sensor Factory)** 17:53 Which is breastplating is important, I think.
If it's possible with multi-value, it's better.
**Antonio Martinez (Cisco Systems, Inc.)** 18:00 Yep, same feeling. So let's see if he can find the time to set it up, and then we can go from there.
So, I'm gonna put here, and we'll be… Nope.
Mmm… And then, yes.
I don't know, I have the feeling that sometimes we are talking about the same topic, but sometimes we are progressing, so the network transport that Sven was working on was merged by Lutmila, or, I mean, by someone from the team last week, so that's great. And also the DNA ID, it's… also merge it. So, yeah, we are doing some work. We had the conversation about the geo… let's see if I can find it quickly… How about the… this is another one.
I did not see so much sooner.
We had that conversation… Good.
Yeah, here it is. About adding the geoning attributes as part of the… it's not that one, it's the other. As part of the network, Yeah, here it is. Yeah, all the geo-link attributes should also be part of the client destination, host service and source namespace.
we kind of agree, but that guy from Tisco Just mentioned that he would like to follow up. I mean, he didn't do much. Do you guys consider that maybe we can start by adding them maybe to the, Network, remote and network… local, I think? He doesn't mention, he only mentions client destination.
Awesome server… sorry, server and source.
But yeah, do you think that makes sense? Do you have any opinion?
**Braydon Kains (Google LLC)** 20:07 I, this is… This feels like another thing where… He read… read the documentation and then assumed it was supposed to be a specific way without thinking about, like, whether that actually makes sense, and I'm like, I don't see the point.
Of what he's suggesting. I think we should just change that.
Piece of documentation that states that.
I feel like that… I feel like he's… Suggesting the wrong solution.
Where, like, we should probably just change the documentation to not say that versus should it be used. I mean, I could be wrong. There could be a good reason to do it. I don't really understand what these attributes are for fully, but, like… it seems like… this exact… like, the continent code Is not stated differently if you're talking about the client or the destination.
So why would we have a client.geo and a destination.geo?
dot continent code. I'm just thinking about that. Like, these things are from ISO specs, So… They… the same thing might be on.
Client and destination metrics, which were separated for a reason.
So we have client destination namespaces for a reason.
But why do we need a client.geocontinent code, or a client.geo.country.iso code? It's not like the ISO code.
changes when you are talking about a client or a destination. So I don't see the point of what the issue's suggesting.
**Antonio Martinez (Cisco Systems, Inc.)** 21:41 from what I understood, it's, like, that IP belonged to that location. I mean, that host ID, let's say, that public IP belonged to that location. That's the way I understand. So it's, like, to provide a location to a… Right.
**Braydon Kains (Google LLC)** 21:54 I understand why the attribute is used.
What I don't under… like, if we were going to make a… let's say we had a client.geo.continent code.
And a client.g… and a destination.go.continucode.
There… there isn't a reason to do that in my eyes, because The… what… like, how you specify the continent code?
isn't different if you're talking about a client or a destination. Like.
You never change the continent code for Africa.
So, if your client is in Africa.
Or if your destination is in Africa.
on, like, the… the content code is still AF.
Regardless. So… the idea that we should have a client.geo.continent code and a destination.geo.continent code does not… doesn't comprehend to me. Like, I don't see the point.
**Antonio Martinez (Cisco Systems, Inc.)** 22:45 Okay, what you're saying for me to understand is, like, you don't see the value of those attributes at all, right?
**Braydon Kains (Google LLC)** 22:49 I don't see the value of putting them in separate namespaces. I understand why these attributes exist, and, like.
a client… a client metric and a destination metric might both have geo.continent code.
But there's no reason to have a client.geo.continent code and a destination.geo.continent code, because there is no… Like, difference in the way you report a continent code.
Regardless of context.
Africa is always AF. Canada is always ISO code CA.
**Antonio Martinez (Cisco Systems, Inc.)** 23:28 I think I'm confused. So you're saying that we can't use them, but we don't need to define them, because they already defined here, and we don't need to duplicate, right?
**Braydon Kains (Google LLC)** 23:36 Yeah, we, like, we can use geo.country.isocode just fine. The fact that it's not under client.
doesn't restrict us from using the attribute on metrics. Like, we can totally use it.
And in fact, we probably should on both.
**Antonio Martinez (Cisco Systems, Inc.)** 23:50 Clear now. Okay, okay. Is it that don't be in any other place? Like, do you know other people?
Following that approach, like, if something is defined here, why do we need To duplicate it in X number of places.
**Braydon Kains (Google LLC)** 24:03 Yeah, I mean, system is a good example. We… we use… Network.io.direction, and disk.io direction, and stuff, where, like.
there's nothing stopping other namespaces from using… like, we can use Geo inside a client namespace just fine, there's nothing stopping us from doing that.
The reason that you would separate things into namespaces is… If… when you're talking about… when you're talking about it in one context versus when you're talking about it in another context, the way you specify it is completely different.
So if, for example, when you're talking about clients, then ISO codes are specified this way, but if you're talking about destinations, then ISO codes are this way. That's when it would make sense for them to be in separate names.
**Antonio Martinez (Cisco Systems, Inc.)** 24:52 Good, let me know.
**Braydon Kains (Google LLC)** 24:53 because ISO code is one specification, and it's always the same, whether you're talking about a client or a destination, I don't see the point of separating them into namespaces.
**Antonio Martinez (Cisco Systems, Inc.)** 25:02 totally clear enough. So, in order for people to understand that we can use geo namespace inside of the client and server. Should we document it somewhere? Like, those geo-attributes could be also used in the network namespace, or in the network attributes.
I mean, sometimes those lines, so people is… And maybe even provide an example.
**Braydon Kains (Google LLC)** 25:29 And I think the way we document it is by, like, actually Using them.
So, like, on the metrics, where we think they make sense, create opt-in attributes for geocodes, and that in itself exists in that.
**Antonio Martinez (Cisco Systems, Inc.)** 25:43 of that demonstration.
**Braydon Kains (Google LLC)** 25:44 It's that it's usable.
**Antonio Martinez (Cisco Systems, Inc.)** 25:46 Okay, okay, I see your point.
**Braydon Kains (Google LLC)** 25:52 I'll comment on that issue and say that I think the suggestion The suggestion basically took the… It took the… the note as gospel, but I think the note's wrong. I don't think that, like, I think the note is suggesting something that shouldn't be done.
**Antonio Martinez (Cisco Systems, Inc.)** 26:10 Here.
**Braydon Kains (Google LLC)** 26:15 So, okay, I have two… I have two to-do items. I always have to remember after… After SIG calls, because I have… I have two right back-to-back on Monday, so I have to remember what stuff I have to do.
**Antonio Martinez (Cisco Systems, Inc.)** 26:37 Yeah, I think I got it now, yeah.
Okay, that's really cool. Thank you for letting us know. So, those were my main… comments? I don't know if you guys want to bring something else, or you're interested in something else.
Giuseppe, did you follow up with us, Ben, on the ticket that you guys wanted to solve before?
End of the year, or…
**Giuseppe Ognibene (Coralogix)** 27:09 No, no, I didn't have time. I tried this weekend, but… I have a lot of work to do.
I have a question. Next week, will we have the SIG or not? Because I think it's, like, the last two weeks.
We don't have it right.
**Braydon Kains (Google LLC)** 27:28 Yeah, I think we… I think as a project, we're canceling most of the last two weeks of SIGs, I will not be here for at least next Monday, the week of, like, Christmas, I will be… I will be gone and probably not checking my phone. The last week of December, I'll be around if people have questions, but…
**Giuseppe Ognibene (Coralogix)** 27:47 Okay. So, I mean, I have a lot of time to split that issue, just to… To understand it.
**Antonio Martinez (Cisco Systems, Inc.)** 27:56 Awesome. Great.
Oop.
Anything else, guys? Not that we can't trust here.
You mentioned, Braydon, that you're not gonna make it next week, right?
**Braydon Kains (Google LLC)** 28:08 Yeah, I've decided to take… starting Thursday all the way through Boxing Day. I'm gonna be… I'm gonna be off, and not away, but probably not looking at my phone either, to be honest. So, whatever the… the… is it the 27th? Is the 28th?
Or, no, sorry, sorry, 29th is the day I'll be back.
**Antonio Martinez (Cisco Systems, Inc.)** 28:31 Nice.
Perfect team, so have a good one, and see you soon.
**Matthieu Noirbusson (Sensor Factory)** 28:39 Excuse me.
**Antonio Martinez (Cisco Systems, Inc.)** 28:40 But…
