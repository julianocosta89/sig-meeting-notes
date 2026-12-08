SIG: Networking SIG
Date: 2026-12-07
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

Giuseppe Ognibene (Coralogix) 00:01:11 Hi, everyone.
Antonio Martinez (Cisco Systems, Inc.) 00:02:07 Morning, everyone.
Giuseppe Ognibene (Coralogix) 00:02:11 Hi, Antonio.
Matthieu Noirbusson (Sensor Factory) 00:02:13 Hello?
Antonio Martinez (Cisco Systems, Inc.) 00:02:21 I'll do it a little bit more so other people can join. Josh… Oh, Cisco already mentioned that he cannot make it today.
Sven Cowart (ElastiFlow Inc) 00:03:25 Hello, everyone.
Antonio Martinez (Cisco Systems, Inc.) 00:03:27 Or maybe we're gonna sum up?
Perium.
So today, we also have a new member in the group, Colin.
In case you want to introduce yourself.
Colin Wood (Grafana Labs) 00:03:41 Hey everybody, I'm Colin from Grafana Labs. I've just been working with some folks at Grafana on these similar types of things, and so I thought I'd join and Just get in touch.
Thanks, Antonio.
Antonio Martinez (Cisco Systems, Inc.) 00:03:57 Yeah, welcome.
Sven Cowart (ElastiFlow Inc) 00:03:59 Can you expand on what the similar things are that you're trying to do there?
Colin Wood (Grafana Labs) 00:04:04 Yeah, so I wrote, I developed a Prometheus… so at Grafana, we've… We don't have, sort of.
a great, sort of, network observability solution right now, and… We're big proponents and supporters of OpenTelemetry as well, so we're sort of watching this closely, and then… Sort of on the side, I had been working on sort of a Prometheus topo… like, a network topology exporter.
Oh, cool. And, yeah, and then, just developing… sort of, We also get lots of people coming from SolarWinds solutions, right? And so I've been working with tons of… I'm on the go-to-market side as a solution engineer, so working with, But I have a computer science background, so then just working with customers on Again, open source.
solutions to the same problem space, I think.
Antonio Martinez (Cisco Systems, Inc.) 00:04:58 Oh, yeah, that's awesome.
Sven Cowart (ElastiFlow Inc) 00:05:00 Thank you.
Colin Wood (Grafana Labs) 00:05:02 Nice to meet everybody. I joined a couple weeks ago, a few weeks ago.
Sven Cowart (ElastiFlow Inc) 00:05:04 I remember your face, yeah.
Colin Wood (Grafana Labs) 00:05:06 Yeah, so…
Antonio Martinez (Cisco Systems, Inc.) 00:05:09 Pleasure.
Sven Cowart (ElastiFlow Inc) 00:05:10 Thanks for coming back.
Colin Wood (Grafana Labs) 00:05:11 Yeah, no.
Antonio Martinez (Cisco Systems, Inc.) 00:05:13 So… Excuse me.
Colin Wood (Grafana Labs) 00:05:14 Thanks for… thanks for… thanks to you guys for leading all this, it's good. We need it in… it's this… it's the part of the open telemetry we don't have, right?
Antonio Martinez (Cisco Systems, Inc.) 00:05:23 So I wonder.
With regard to what you mentioned, that's our goal indeed, like, instead of companies building their own network exporter or their network monitoring solution, we all go to an open telemetry standard, and then at the end of the day, it's how you visualize the data, how you correlate, and how you take advantage of the data, but at least we follow some sort of Same strategy for… for accessing that.
Awesome. Okay, so today I think we have a cool, interesting topic, Sven, if you want to start there.
Sven Cowart (ElastiFlow Inc) 00:05:54 Yup, can you open that Slack message?
Antonio Martinez (Cisco Systems, Inc.) 00:05:58 I'll do that.
Sven Cowart (ElastiFlow Inc) 00:06:00 I… and I just linked directly to it, because I think we were talking past each other a little bit, or not understanding each other.
Particularly the message there at the end.
that I added.
Oh, I… sorry, I just woke up and was with family, so I haven't seen the last two messages there. Let me just catch up then.
Antonio Martinez (Cisco Systems, Inc.) 00:06:25 So here, for giving a little bit of context, everyone, I see Matthieu, who is also in the call.
commented out on… on a… on a… on a comment on the… on the chat, during the last call, that the host CD will not be the proper way to… identify a host when we are using SNMP. It will be the proper way when we are using the host receiver, absolutely. And then he was bringing up proposal how you guys are doing it today, right, Matthieu? If you want to clarify also?
Matthieu Noirbusson (Sensor Factory) 00:07:04 You can also just read my message, but, the, the sim… the thing we saw first with Sven is that we can't resolve reserve, de… Giuse, From the same way, from… if you are in an agent locally, or if you… get, some information from SNMP.
So, we propose a solution to give a name, to give an identifier, and from the different protocol, you could have the same identifier. So, the main subject is that the backend have to To recon… to reconciliate that.
Antonio Martinez (Cisco Systems, Inc.) 00:07:58 Here's where that's coming from. Yep, you can… you can go.
Sven Cowart (ElastiFlow Inc) 00:08:03 Yeah, and I agree. I think the backend will have to reconcile that.
Because I think also the needs of each backend is probably going to be different. Not all backends are shaped the same way, so there's different solutions that will work for different… backends that you're building. I… I think the crux here is under… is actually relying on… Or how can we rely on entity relationships?
To then allow us to model the network interface entity.
Cause it seems to me… that… What will happen is you'll have… Well… Hmm, but… Matteo, I think that on network device ID, This is the part where I'm not sure… I know this is based on your system, right, a custom attribute that you have in your system, but that… device ID, and I understand what you're doing there.
But I think at the end of the day, it all was gonna come down to what the entity model says as a host, and if a network device is also a host.
then there… the backends will have some concept of similar IDs.
And… That's for… I'm not sure that that will… Be able to stick long-term.
But… I don't think that's up to me, or… the community decide. There's… I do think, though, that in order to move forward, we need to make a little more progress, or at least understand where they're going with these relationships and that, issue that you mentioned, the 5361, and that Josh brought up in the entities call last week. So, my goal is still, I've spent a ton of work this last week trying to come up with an entity model.
Said… That will work. I don't have it documented quite yet, because I'm just working through all the details still.
But I will have that this week, and I can bring it back here next week, and then at the same time, I'll try to understand 5361 a little better, to know, like, this is what… so I can at least have some way to make a recommendation or something of what makes sense for the network interface entity here.
But I don't… based on what I see in process ID, and this is the part I don't understand, maybe, Matthieu, you know it, but based on what I see in process, process doesn't have anywhere the relationship's defined to a host, but it's the same problem, which is what Josh brought up last week, is that, process ideas, You can't rely on it.
And it's only unique within with a relationship to a host, and so I'm not quite sure that… how… like, I… maybe I missed something, but I thought that would have been documented somehow, but it's not, at least what I couldn't find anything, so I need to go back and ask.
What the… what the plan is there.
Braydon Kains (Google LLC) 00:11:07 It's… it's not documented right now, just kind of works by coincidence.
The way it ends up working when we report it is… the process scraper in Host Metrics Receiver, it will scrape all processes in their own resource each. So each process gets a resource, and then the expectation is that resource detection was configured after it, and puts the host ID into every process resource as well.
Sven Cowart (ElastiFlow Inc) 00:11:42 Okay.
Braydon Kains (Google LLC) 00:11:42 or whatever you want to identify the host. Right now, that's not restricted to host ID. Like, for example, when we use it on the GCE agent.
It's the cloud instance ID.
But, you know, whatever… whatever thing identifies it just gets shoved into every process resource. Like, that same attribute is duplicated, there's no proper… like… the… the… I think the eventual idea is… along with each process resource, some, like, part of entity event would be reported at the same time, so that the backend can know that each process is associated with each host ID, and then the host doesn't need to be part of every resource, but that is not the way it works today.
I don't think Andrew's a backend that can work with those yet.
Sven Cowart (ElastiFlow Inc) 00:12:33 So then on that point, is that, if you go back to the document, I think that goes right into my next point. And Brayden, I needed to make sure I understood this right.
Actually, let's not quite go there. Is it as simple as, then, for the network entity to drop the host ID as the identifying attribute, and it's just the network interface name?
Braydon Kains (Google LLC) 00:12:59 Yeah, base… the way… like, if we were gonna report these system network metrics with a network… like, the new model instead.
We would do the same thing as what we do with process, so… The network resource would only report its interface name, and then… Presumably.
A resource detector is configured after.
Like, you hope so. And then the resource detector sees all of those interface resources and shoves the host ID onto them.
Antonio Martinez (Cisco Systems, Inc.) 00:13:31 Just to, just to confirm also, if I'm on the same page as you're talking, your proposal is, like, the host ID for when we are using system. It's what, yes, Braydon just explained, which is clear to me, and when we are using SNMP or any other network monitoring.
We are gonna… describe, then… device ID, or as Matthieu is calling it, network device ID, as the host ID. So, host ID will also have that representation, as today, Google Cloud is using it for the cloud ID, at the end of the day.
Right, so there will be a single attitude, which is host ID, and it will be set to different teams in different scenarios.
Braydon Kains (Google LLC) 00:14:12 Well, you'll probably need to call it something else, because the host ID is pretty specifically specified down to, like, identifying a compute resource.
And I don't know if you'd be able to use it.
Sven Cowart (ElastiFlow Inc) 00:14:27 Yeah, and I think this is the problem of coming up with an actual identifier for this that works for wherever it comes from, right? And this is where Matthieu and I were getting to, is that there's a number of places where you get these identifying attributes, and the… and… It has to be up to the backend to figure out how To actually use those, to then say that in the global data that exists, wherever the data ends up living, and long-term.
this is how I uniquely identify it.
Because it can't be by… reliably from host id… or reliably to… or rely on host ID alone.
And… And the message that… above, that I was talking about in the Slack thread was more about my… the way I've built it in our backend.
Which, the one further up, right, where I, like, I have these… attributes that I call anchor attributes, and those are things like what Matteo has that he resolves, to create his, network device ID, and, and, And then those are all potential attributes that… can lead us to understand in a centralized backend that it's all the same host ID. But for my sake, I want a UID and a UID… I'm using a UUID V7, just so that I have a stable Low collision ident- identifier across large… telemetry systems that I can use repeatedly over and over again.
So, yeah. But I… but if we want to move in the direction of process ID, then maybe I think you actually can move forward on this PR, and just drop the host ID from the entity altogether as an identifying property on it. Because… It's only through the relationship that it becomes… Globally unique.
Antonio Martinez (Cisco Systems, Inc.) 00:16:26 I see your point.
Sven Cowart (ElastiFlow Inc) 00:16:27 ugly unit.
Matthieu Noirbusson (Sensor Factory) 00:16:28 The, the main, the…
Sven Cowart (ElastiFlow Inc) 00:16:30 Rob, we can.
Matthieu Noirbusson (Sensor Factory) 00:16:31 The most important thing is to define a schema, and each observer has to rebuild exactly as the same way, the unique, network identifier.
So, so we have to provide a schema, maybe, you know?
Braydon Kains (Google LLC) 00:16:49 I think we can… we can allow relationships other than just host. It's like, interface as an entity can make sense when it's reported as part of a host.
But there might be other ways That we could say network interface can be related in this way to a completely different Entity, and we can allow that there should be no restriction for that. So, like, network interface could be… Identified by being… related to a host, or it could be identified by being related to some other entity in a totally different way. I don't think there's an issue with that.
Matthieu Noirbusson (Sensor Factory) 00:17:33 P.
Sven Cowart (ElastiFlow Inc) 00:17:34 And part of the entity model I'm going to propose is that network devices are hosts.
So, it's… But the unfortunate part is, with SNMP, we just have no way to get the same identifier.
as, like, the machine ID that you would get that more populated host ID.
Antonio Martinez (Cisco Systems, Inc.) 00:18:02 That way, you will need to have, like, some sort of combination of things, right, to build that ID?
Sven Cowart (ElastiFlow Inc) 00:18:07 Yeah.
Antonio Martinez (Cisco Systems, Inc.) 00:18:09 But if we specify that properly, I think that's valid, still valid.
Let me specify how we build that.
Sven Cowart (ElastiFlow Inc) 00:18:17 I mean, that would… that would… that was the other way that we could go about this, right? Which is that Matteo's network device ID is another way that… to express a host ID, and you'd have to change the definition of a host ID. Which, I don't know why that wouldn't be appropriate, because host ID already now means four different… there's four different methods to get a host ID.
most concretely, it seems like it is the machine ID, but when you don't have access to that, then you're using, like, a cloud instance ID, or something like that, which is not really the same thing.
So, I just don't know… it seems like, Braydon, specifically to you, that hasn't been something that seems reasonable or acceptable.
Braydon Kains (Google LLC) 00:19:04 Well, host as an entity has been… Largely optimized for… identifying a single machine in a fleet of machines under some context, and that context is usually some VM provider or, like, a physical Proxmox with a ton of VMs under it in a data center. Like, that is the way that we've been thinking about it, is largely in this, like.
enterprise fleet of VMs type of way, so this… the Etsy machine ID is actually, like, the lowest… the lowest Like, priority in terms of our detection And the reason for that is that outside of the context of that single machine, most people Like, unless they have something within their VM provider that is, like.
setting the Etsy machine ID to something obvious outside of the machine's context itself. Most people would get… they might get the machine ID as a host ID attribute and, like, not know what that means out of context, versus if something is, like, an EC2 instance ID, then they can… they go to AWS, and they… they can automatically figure out, oh yeah, that's the… that's this machine.
So it's mostly about, like, identifying and, like, needle in a haystack type of identification. It's not about, like.
really detailed identification of individual systems. That's why the… it probably isn't meeting the standard here.
Sven Cowart (ElastiFlow Inc) 00:20:36 I, I think it's more about, the direction of… or… How do we integrate?
a network device as an entity into OpenTelemetry. Do we say that it is a different entity, or is it just the host?
In my mind, it's just a host.
Antonio Martinez (Cisco Systems, Inc.) 00:20:52 Yeah, same here, because honestly, network… does not… Gi Farm.
definition of a device, in my opinion. If we want to network device ID, honestly, I would prefer to have device ID, but why use device ID if we already have POS ID?
That could be…
Braydon Kains (Google LLC) 00:21:10 How is, like, a network device ID usually determined? Is it Etsy machine ID, or some equivalent in, like, a different operating system?
Sven Cowart (ElastiFlow Inc) 00:21:18 It… it… there isn't… I guess it just depends what level of access you have. I mean, you could… you could get the same Etsy ID if you're not using SNMP, but if you're using SNMP, it's just that that particular method of pulling an ID doesn't work. You can't… there's no SNMP maker object to pull that thing down, which is… Oh.
Yo.
Can you try again?
Braydon Kains (Google LLC) 00:21:47 Yeah, Rob, your audio doesn't seem to be.
Rob 00:21:49 Anybody?
Sven Cowart (ElastiFlow Inc) 00:21:50 There we go.
You just had to yell. Yo!
Rob 00:21:56 Dude, if I turn my mic up anymore, I'm gonna have feedback. Like, it was totally fine on my last call. I don't…
Sven Cowart (ElastiFlow Inc) 00:22:02 It's…
Antonio Martinez (Cisco Systems, Inc.) 00:22:02 It's worked out.
Braydon Kains (Google LLC) 00:22:03 I mean, you're fine now. I don't know if you've been trying… you've probably been trying to talk this whole time.
Rob 00:22:07 I have been trying to talk this whole time, actually.
I think the challenge is, is even on the network side, It's a big, fat, huge, it depends.
by what information or data… for example, let's leave S&P off the table. I'm getting all these metrics from streaming telemetry.
Or I get a… so what I have… maybe it sins?
a hostname, maybe it sends an IP address, maybe you just get the IP address out of the source IP of the packet that was sent. Same if it sends a syslog message, like, you might have a hostname in there, you might have an IP address.
here, like, the LLDP chassis ID. Well, we have in our lab, now we've… I will admit, we've intentionally tried to build the lab in such a way that we have a wide variety of stuff, but we have some devices, for example, that support LLDP to communicate with neighbors, but they don't support the LLDP MIB. So, you can't… Get that piece of information from them.
Just by polling them. You'd have to get it from somebody else that happens to be its neighbor that you polled it from. And so, I wouldn't say there is one single rule that would definitively give you a network device ID, either.
This is just taking a step back more broadly. Also, as I was listening, probably a month and a half, two months ago on the entities call, as they were talking about, how do you identify a host?
At some point, I don't see how there's not some type of… like… host resolution service. Kind of like a DNS server.
Braydon Kains (Google LLC) 00:23:50 That's essentially where we landed.
Rob 00:23:50 That everything talks to, yeah, and says, hey, what? I have this piece of information, which host is this? And then… then that… that collector, or whatever it is, remembers that every time from this particular source, it sees, say, this engine ID.
Sven Cowart (ElastiFlow Inc) 00:24:06 That's what we… that's what… Braydon… that's what is… that's what exists in the collector now.
Rob 00:24:13 Okay, so, so what's the… why couldn't we use that here?
It sounds like he probably just needs more network-specific rules.
Sven Cowart (ElastiFlow Inc) 00:24:20 Yeah, it's not about… I don't think it's about host ID necessarily right now. I think there's disagreement, or maybe not understanding, or maybe not even disagreement, just not… We have not vocally said a network device, like a router or a switch, is a host And that is the unobvious thing here that needs to be agreed upon. And if it is, then yes, we can come up with…
Rob 00:24:45 I would have said that's totally obvious, but,
Sven Cowart (ElastiFlow Inc) 00:24:51 And that's why…
Braydon Kains (Google LLC) 00:24:52 I don't know anything about networks and switches. The reason I asked my original question about Etsy Machine 90, like, what I was trying to get at was, like.
If you were just going to call this a normal… a router, a normal computer, how are you identifying it today? And, like, what's the disconnect between that and how you would identify a computer in a context?
Rob 00:25:12 So, Brayden, let me ask you this question.
I pull out my… 40-year-old Tandy color computer, too, that I had when I was, like, 16 or whatever. It's a computer?
It don't have Etsy machine ID.
You know, or any other thing that would be recognizable on a given, you know, to, like, what we typically think of as a computer. But the reality is, every network device is very similar. I know that's an absurd example, but the reality is every network device is similar. Some are, like, let's say it's running Sonic, which is a collection of container-based Demons, if you will, that provide a network device.
or network capability, okay, that's a Linux box with containers on it. That's very clearly a computer, although if you go to Dell and order a bunch of Sonic family switches, it very much looks like a network switch.
A router. What is a router? It's just a, you know, it has a… it has compute, it has memory, it has, an operating system. From Cisco, it's like iOS, or iOS Xe, or from Juniper, it's Junos, and Arista has whatever, I forget the name of theirs off the top of my head.
AXOS or some… someone's got that. Anyway, so they have compute, they have an operating system, they have, a lot of them, file systems and whatever.
It's just not the same operating system that's typically on what we would call a computer.
Yano.
And that's why I would argue it's a host. It has all of the same aspects. What it doesn't have is all of the same… file system… resources and things of that nature that, you know, classical compute has, you know. Does that make sense?
Braydon Kains (Google LLC) 00:27:05 And so, yeah, that… that is fine. I think… so, with the host entity, a lot of… What we ended up designing was, like, this sort of, like.
Fallback system, and the reason for that is that it's basically, kind of like what you said, any computer out in the open world is only uniquely identifiable within some context. Like, there has to.
Rob 00:27:29 Correct, I agree, yeah.
Braydon Kains (Google LLC) 00:27:31 truly globally identify any computer under any circumstance, ever, and so our fallbacks is all based on context, and sometimes that context is obvious and popular, like, it's… like it's a VM provider.
And sometimes that context is not obvious, like a user running their own data center doing their own thing.
And we try and support Both of those, and when they get down to that point of, like, we no longer recognize you as being part of some obvious, common… Context for identifying fleets of machines.
You do it yourself.
You tell us what your host ID is, and we'll just believe you because we can't find any other thing, other way to identify you, and if you are giving us a host ID of something, of some kind, and I say Etsy machine ID just because, like.
Rob 00:28:23 Sure, sure.
Braydon Kains (Google LLC) 00:28:23 Linux boxes are where my brain.
Rob 00:28:25 But, like.
Braydon Kains (Google LLC) 00:28:26 Whatever it is.
it doesn't matter specifically, but, like, you're giving us an ID, because if we can't determine that we… we've gone through all these steps to try and detect that you're some other well-known ID or well-known context with which to identify an instance of compute.
you tell us. And that's… and we'll have to… we'll work with that, and like, you know, you lose… Things like deduplication, or like, you need to be more careful when you get to that point, because if If you're giving us multiple host IDs, you're giving us custom host IDs, and you give us the same one twice, we have no way to know that, like, you've shot yourself in the foot.
Rob 00:29:06 misidentified.
Braydon Kains (Google LLC) 00:29:07 Across multiple machines.
Rob 00:29:08 Or, for example, you have NAT somewhere in the environment, in the network contacts, right? So, you potentially have overlapping IP spaces, and… you gotta… you can't just go off IP address and interface name, because there's a possibility that's gonna overlap with somewhere else in your own network, yeah.
Braydon Kains (Google LLC) 00:29:30 I think… I think that this is… a lot of this that I'm saying about hosts is probably not well enough written or well enough specified, and it's mostly just because we have we haven't run into a case where we can… we need to tell someone… someone this. Like, the… the person who's been doing most of the spec work on this is from Datadog, and they have a very clear idea of, like, they're multi-cloud, so they want to be able to identify people on multi-cloud, or people on their own VMware, and how to identify it on their Datadog backend. So, like, that's where… that's where their head is at.
For most of this. So I think it's… I think we can get there, in terms of… Making things like arbitrary network devices identifiable as hosts by Amending the… the specification and sort of… the way that I'm saying, where now we have a real concrete example of, like.
There isn't a super well-known way to identify them, and you need to come up with your own network of identification, your own scope that makes sense for you and your observability scenario.
Rob 00:30:30 So taking a step back then, fundamentals. For semantic conventions to be semantic conventions, there also needs to be, like, a reference implementation, right?
Braydon Kains (Google LLC) 00:30:42 I think we… we haven't said… we haven't said that explicitly, but, like, basically, yes.
Rob 00:30:47 Okay.
Braydon Kains (Google LLC) 00:30:48 the way we've always put it for now is… is not strictly that it needs to exist, but that you kind of need to… like, the reason we recruit groups of experts to come up with this stuff is so that what we talk about is rooted in the realities of the situation, and not just, like.
Us trying to, like, For, like, yeah.
Rob 00:31:11 So, to sell.
Braydon Kains (Google LLC) 00:31:12 So…
Rob 00:31:13 So the point I was trying to get to was then, it would seem to me that if we were going to do even, like, even for a sub-slice of what we're doing, hosts… this thing of interfaces, for example, is going to be kind of a core item, no matter what. And… and it would probably be in a reference implementation, so we're going to need some way to… I'm just trying to think to the to-do list. So, is the… would the end game be there'd have to be some modifications proposed to this… particular piece of the collector that… that… Takes whatever gets input into it and says, okay, this is the host, and adds the host part.
So there'd need to be some modifications for potential things network devices could send.
That would figure out what the host is that it should be associated with.
Is that true?
Braydon Kains (Google LLC) 00:32:10 So, yeah, there's multiple ways we could do that.
So the resource detection processor with the, like, the fall-through host identification thing that I talked about, we're currently working on making that the default. Like, when you configure a resource detection processor, it is automatically configured to do this detection in this order.
And that is specifically what we've called out in the host ID spec. Part of that is the ability to escape hash that and just provide your own custom host name. But another thing we could do is… Add a resource detector for network devices to do the more specific things that we want to do.
and tell users, like, if you're using an SNMP receiver, for example.
Either configure your resource detector to have this specific network detector, or whatever we're talking about, Or… just do that detection as part of SNMP, but maybe we want this to be applicable across multiple input sources, so Resource Detector might be the place to do that.
Sven Cowart (ElastiFlow Inc) 00:33:23 I think it's the right place, yeah.
Rob 00:33:24 Yeah, I was gonna say, the point I was trying to get to is it sounds like we don't have to worry about what the host ID is, but we do have to worry about ensuring that there are specific… opt-in attributes. Is there, like, an exclusive OR or something, whatever the right term is. Basically, basically, you have to have at least one of these things that's an indicator of what host you are. Right. Like, some group of attributes, there's… this is not a bad list to start. I would throw, like, IP in there, sys name needs to be… like, those four that are, on there, or wherever Matthew's list, I thought he had something, too. But basically, like, you have… there's probably, like, 6 or 7 things that could be on the list, and so you have to have at least one of these.
And if you, and in some cases, maybe, maybe even two. Like, I could… I could see where serial number would require serial number plus some other piece of information. But, like, sysname and serial number, for example, and then it would be okay.
because, like, I might have a device that has default host sys names, and then they don't change it in the device config, and so I'm getting the same sys name, but the serial number's different. So now I still know they're two separate devices, right?
And… And so… Some combination of attributes, but then whatever it is downstream does need to then be, at some point, have some… You know, process, algorithm, whatever you want to call it, that munches on those attributes that get sent and says, this is the unique host identifier, how this will be known for.
Does that sound right to everybody? Like…
Sven Cowart (ElastiFlow Inc) 00:35:18 Yeah, yep, that sounds right to me.
Rob 00:35:19 Yeah.
Antonio Martinez (Cisco Systems, Inc.) 00:35:20 The only part that I still have a small doubt is how the resource detection, this is more a detail, honestly, is gonna decide, okay, this is going to be a network thing, is it going to be based on configuration, or how are they gonna know that they don't have to look for the cloud ID, cloud provider ID, and they have to do that Building that ID based on IP, system name, and serial number.
Because… if it's a simulation, it's running on the cloud, maybe they also have access to the cloud ID somehow, I don't know. They're thinking loud here.
How… is it a config thing that they are gonna need to know, or… Because if that's…
Braydon Kains (Google LLC) 00:35:56 the way that.
Antonio Martinez (Cisco Systems, Inc.) 00:35:57 maybe it's better to do it on the SNMP receiver, thinking.
Thinking twice.
Braydon Kains (Google LLC) 00:36:01 there's… there… The way we're talking about it, it sounds like… A resource detector probably is the right place, at least, to come up with a reference.
If not the end-all, be-all solution, but… With this sort of, like.
is compound ID the right word? Where, like, there are… there are multiple ways that you could, and we should try to detect multiple combinations of them to potentially identify It does sound like it should be a resource detector, where the resource detector has that sort of business logic of, like.
Trying to detect as many of these things as it can to come up with a reasonable ID, and when it has one, that it feels so… sufficiently identifies whatever the device is, Then it, like, puts those attributes onto the resource, and… Probably that…
Sven Cowart (ElastiFlow Inc) 00:37:05 You…
Braydon Kains (Google LLC) 00:37:05 would be…
Sven Cowart (ElastiFlow Inc) 00:37:08 It'll have to be, yeah, because, like, you're not even… in an SNMP receiver, you're not going to be guaranteed that all the objects come back in the exact same polling cycle. And so there might be, like, one that arrives 30 seconds in between… there might be 30 seconds time of two different values that could qualify as a host ID for this.
network device. So… and this is… that part is actually the very challenging part that I think, Matteo, you're very well familiar with, as well, is that Because of that, now you have to have… maintain some sort of state, to resolve… a host ID, and I'm not sure that… we're going to even want to do that in the collector. Like, is that a viable solution?
it's probably fine, but it's just something to consider, like, this is… there's a time component now to this, which I don't think you have in the existing The existing scope for what is a host and how the resource section works, because you can get the value instantly and guarantee that it's there.
Braydon Kains (Google LLC) 00:38:18 Yeah, I'm… I'm… I haven't looked at the resource detection implementation from this angle, so I have to check if this is something that we can do. Like, for… for host detection, it ends up being, like, you have all the detectors.
And they get invoked in a wave at the start of the collector, Eventually.
one… one down the priority queue correctly resolves, and like, I have a valid host ID, and we take the highest priority one, and then that just gets applied for the rest of the lifetime of the collector. But I can't remember if that's because of the way those detectors are implemented, or because of the way resource detection as a procedure is implemented. I don't… I don't… Remember, I might have to come back on that.
I… it feels like it should be… A reasonable use case to have a detector that is more dynamic, changing over time, maintaining state about entities that it's seen over time.
That seems reasonable to me, I just don't remember if that works, because I can't think of an example detector that does it right now.
Rob 00:39:28 Can I ask a fundamental question here?
Braydon Kains (Google LLC) 00:39:31 Yeah.
Rob 00:39:32 It is… Is the only reason that this is necessary, like, at the collector level?
Is it only necessary because that's the mechanism by which you can… associate… One particular chunk of data with another particular chunk of data?
To somehow say they're related?
I'm thinking, for example, like.
to make sure that all spans have the same trace ID, for example, right? Like, that type of interrelation of stuff. Is that the only reason that this is important? Because what I'm sitting here thinking is saying.
Okay, let's say I have, you know, 6 or 7 different attributes, some combination of which could be used to identify the host.
But… what… what… What, constitutes a host, and how it's identified.
Is a problem of the downstream system receiving this information.
You got what I'm saying? Like, is there a reason it has to happen at that ingest period?
Or is that more relevant?
Antonio Martinez (Cisco Systems, Inc.) 00:40:53 For me, that's the main one, to correlate a network with a device, so we don't have two network interface names with the same name.
So, with, Kiwoki.
I mean, we need to differentiate them somehow, so we need to correlate the network interface with… to which device that belong to.
Rob 00:41:12 Sure, sure, but let me just give you an example, Antonio. I mean, I could have, you know, I'm just gonna take logs for a second, like, IP traps, or maybe… let's take syslog messages, because they could be different. Like, sometimes a syslog's message has a hostname, sometimes it has an IP address.
You… you received those messages?
And unless I'm intentionally trying to, at the edge collector level, correlate that with some other entities, like, unless there's a specific reason to do that, why would I not just throw whatever comes with… whatever identifying information comes with the message in the OTEL payload, and then it's… it's, you know.
Datadog's problem, ThousandEyes' problem, Grafana's problem, to however they want to then handle that correlation or to other things. Like, I guess I'm trying to say, like, are we trying to solve a problem that's really the receiving platform's problem?
And not a problem for telemetry to solve?
Does that make sense?
Sven Cowart (ElastiFlow Inc) 00:42:30 I get the question, I don't have an answer.
Colin Wood (Grafana Labs) 00:42:33 Yeah, that makes… that makes sense to me a bit, which is, like, what the boundary is, because, like, as you said, like at Grafana, we have that idea of, like, we build a knowledge graph, but, like, that's not present in all the data, right? And if you're running an app in Kubernetes.
The host could change a million times, but the app doesn't have to… the app itself's telemetry isn't necessarily going to tell me it's host. It's up to me to correlate that after.
Rob 00:42:57 Yep.
Colin Wood (Grafana Labs) 00:42:58 Right? But do we… do we want to do that? And again, so I guess I'm just confirming if I understand the question correctly.
Rob 00:43:04 You're correct, that's what I'm saying. Like, we've had to work out ourselves, like, how are we going to… identify things and be able to correlate things. But, and that's a good example. Like, the way we do it, the way Grafana does, it's two different ways. It's our problem to figure it out, based on the user experience we want to give our users. All that's important to me, from the payload side.
That would be coming from the device, is that… I have, of course, the raw metrics, or logs, or whatever it is, and in the case of, like, a network interface, yes, I must have a network interface name.
And whatever other identifying information was available. Is it an IP address? Is it a host name? Is it a MAC address? A sys name? Like, whatever there happened to be.
if you have it, optionally send it, but I need at least one or two or whatever. I'd have to go through the list to know whether I'd need more than one or two, but
Antonio Martinez (Cisco Systems, Inc.) 00:44:03 I wanted to answer that also. I see your point on, most likely this is how today network monitoring works, so since whatever you have, and then the cool tooling, we try to put the relationship somehow, as Colleen just mentioned, but if we are trying to solve the entity problem on OpenTelemetry, I know this is not done, Braydon can confirm, it is not done for many areas in the… in different domains of OpenTelement disemantic, but if we are starting and the entity's been setting up.
Why we cannot just try to solve it also.
I mean, I see your case, and we can say, okay, send whatever you have, IP system and serial number, and then Grafana will do the magic. But if we can start thinking about how they identify the entity, in my mind, this is what system group is also doing themselves.
liquid.
Say, sends whatever you have.
Colin Wood (Grafana Labs) 00:45:02 My instinct would be, if possible, I'd rather solve it, like, these types of things at the collector, right? Like, I would rather say, like.
we, as the platforms, or the vendors or whoever you send it to, doesn't need to do this. If possible, yeah. It would be awesome if it came… the data came out with this data already in it.
Sven Cowart (ElastiFlow Inc) 00:45:26 I don't think we can say that we have an entity model if we can't describe how something is identified, and then actually builds that relationship, because we're going to have to say that these network interfaces relate to a host.
And if I can't identify the host, then I can't say that either. So, the collector… if the collector is responsible for emitting entity events about the relationships of entities, then… It has to be there somehow, I think.
Rob 00:45:57 We'll see where it goes. I'm open to innovative ideas, but my gut feeling is, is that because it's this part in the collector.
I think that task is impossible.
I think there is no way around having some type of centralized unique ID identification.
Sven Cowart (ElastiFlow Inc) 00:46:25 Oh, I agree with you.
Rob 00:46:26 Like, it's like a deal.
Sven Cowart (ElastiFlow Inc) 00:46:27 Yeah, that's true.
Rob 00:46:28 Basically, where you say, like, hey man, I don't freaking know, can you… here's what I have, tell me, and it responds back and goes, this is the unique global identifier of your thing across all 27 collectors you've deployed.
Sven Cowart (ElastiFlow Inc) 00:46:42 Yeah, I was gonna make that point earlier and didn't get to.
Rob 00:46:44 As soon as you make it a single collector, to me, this whole thing falls apart.
Sven Cowart (ElastiFlow Inc) 00:46:48 We don't…
Matthieu Noirbusson (Sensor Factory) 00:46:49 Smit?
Yeah, sorry, I'm agreeing with you, but…
Sven Cowart (ElastiFlow Inc) 00:46:53 Oh, so go for it.
Matthieu Noirbusson (Sensor Factory) 00:46:54 Yeah, I agree with you, Robert. Does we really need the certitude that it's the unique one? Does, Percentage of, okay, it's probably this, is enough.
Sven Cowart (ElastiFlow Inc) 00:47:16 Is that… was that a question, or a statement?
Matthieu Noirbusson (Sensor Factory) 00:47:18 Yeah, it's a question.
Sven Cowart (ElastiFlow Inc) 00:47:20 Yeah.
Matthieu Noirbusson (Sensor Factory) 00:47:21 We want to… sorry.
Good.
Sven Cowart (ElastiFlow Inc) 00:47:25 I don't think we get away from the centralized systems have to have their own process of uniquely identifying hosts, because one, I mean, you could… Maybe they messed up the configuration of the resource detector, or maybe they don't have it enabled at all. Like, and at that point, you're just relying on the attributes, period. So I don't think that the centralized system's gonna have to… or that want to do something useful with this, and do host identification are gonna get away from having to do it centrally.
But I think, to Matteo Year's point, like, what the collector can do is say, like.
Here's a best guess.
Now, you figure out the rest downstream.
Like…
Braydon Kains (Google LLC) 00:48:05 With some of the more complicated entity relationships, I think that's… Eventually going to be… the idea.
is… I'm… individual… basically, like, given one OTLP signal.
You might not necessarily have every piece of identifying information within one batch. You would essentially hope that a backend has already received entity events to figure out how to correlate this stuff, but that is also… quite far in the future, I think. It's gonna be a long time before backends actually work that way.
Antonio Martinez (Cisco Systems, Inc.) 00:48:45 Indeed.
Sven Cowart (ElastiFlow Inc) 00:48:55 Alright, did we, did we… I think we discussed this one enough.
And… we have… I think the action items out of this that need to come?
Antonio Martinez (Cisco Systems, Inc.) 00:49:10 from the perspective that I understood, it's like.
Network devices are host also, so we… we should use host ID to defy them. That's clear to everyone here. And we need to use the resource detection, or something else from what I am hearing.
to build that hostility for the network device.
Also, from what I got, it would be a combination of different extra attitude, like IP, system name, serial number, and many others, when available.
That's kind of the conclusion that I got.
In that conversation. And honestly, we are not ready today to… to do that, in terms of… That resource detection to build that, but that's our ambition.
I guess.
Sven Cowart (ElastiFlow Inc) 00:49:54 I think that's right.
We need to make progress on the SNMP receiver first, is that what you're saying?
Antonio Martinez (Cisco Systems, Inc.) 00:50:00 In between all… between others, yeah.
Sven Cowart (ElastiFlow Inc) 00:50:02 Yeah. Yeah.
And… I'm not.
Antonio Martinez (Cisco Systems, Inc.) 00:50:05 They're on the…
Sven Cowart (ElastiFlow Inc) 00:50:06 everything. Go ahead.
Antonio Martinez (Cisco Systems, Inc.) 00:50:08 what I wanted to mention is, like, but it does not stop that we can define a network interface entity, as I was mentioning here, as the interface named as The… sorry, the host name, saying that the host name is gonna be the, not the collector or the survey reported hosting must be determined according to the definite… okay, that might be too… okay, I will need to improve that, but it's what we agreed before, it's like the host ID would represent, if it is a system one, it's gonna be the one the collector is running, and if it is a… SNMP or any other network monitoring, it's gonna be what you are monitoring to, and you are getting the data from.
Yep.
Sven Cowart (ElastiFlow Inc) 00:50:52 But I think, though.
Antonio Martinez (Cisco Systems, Inc.) 00:50:52 decision.
Sven Cowart (ElastiFlow Inc) 00:50:54 I do think host ID just drops from this, because we're gonna model it after process, and process doesn't do this either.
And I… and this is where I don't know if… is that a problem of process the way it's documented?
But it doesn't actually work that way, because Braydon, based on what you said, it actually, in the resource detection, stamps a host ID onto the process metrics.
Braydon Kains (Google LLC) 00:51:14 So, yeah.
Antonio Martinez (Cisco Systems, Inc.) 00:51:15 That's right.
Braydon Kains (Google LLC) 00:51:15 Basically, don't… we don't actually work… We don't work the way we're documented right now, and because we're the only real usage of the process entity.
We've kind of ignored that, I guess? Like… And also, like, the proper entity relationship between process and host, like, we can't actually effectively report that yet, like, it's not supported in the protocol yet, so we essentially do it Not the real way that semantic conventions would… say… is that the right way to put it? I think it's… I think it's… it's more like something that we've swept under the rug for a long time, because the way that we tell people to configure the host metrics receiver, it ends up just working.
It's probably more… more that than… than anything else.
Sven Cowart (ElastiFlow Inc) 00:52:07 So then… what do we do here? Should we… should we drop it and mimic, at least from a documentation standpoint, model it after a process, or…
Antonio Martinez (Cisco Systems, Inc.) 00:52:16 But we don't have that modeling after process today.
So I would say we should… Keep it online.
Braydon Kains (Google LLC) 00:52:24 Probably, we should… figure out the right way to say this in the semantic conventions repo, this idea of there is an entity that does not make sense on its own, like, that doesn't make sense isolated, it has to be attached to something, and I don't think there is a way to express that right now.
Sven Cowart (ElastiFlow Inc) 00:52:46 Yeah.
Braydon Kains (Google LLC) 00:52:47 Ludmila and Josh are both here in the office today, so I can ask them in person.
If they have an opinion on how we should say this, but… probably.
Antonio Martinez (Cisco Systems, Inc.) 00:52:57 That's.
Braydon Kains (Google LLC) 00:52:58 the answers. We need to come up with a way to say within semantic conventions, here is an… here is an entity, it doesn't make sense without being attached to something else, and these are the things it can be attached to to properly identify itself.
Antonio Martinez (Cisco Systems, Inc.) 00:53:14 Here, okay.
So let's also get their opinion, I guess. This is something new.
Braydon Kains (Google LLC) 00:53:21 Yeah, I'll ask them.
probably we should just do the same. I think… Model interface after process is, like, technically correct, it's just process is also underspecified in this specific area, so we should just make sure we specify both of them in the same way, because they have the same restriction.
Sven Cowart (ElastiFlow Inc) 00:53:38 That makes sense to me.
Antonio Martinez (Cisco Systems, Inc.) 00:53:39 video.
Braydon Kains (Google LLC) 00:53:41 The difference is that process can only be associated with And, well, okay, actually, that's not true. There's two… there's two ways the process can be associated, either with a host or with a process namespace, which is itself associated with a host, but that's getting into the weeds.
Sven Cowart (ElastiFlow Inc) 00:53:59 Right.
Braydon Kains (Google LLC) 00:54:01 Yeah, I'll ask them about this. I'll mention on the Hotel Network Slack channel what comes out of that.
Sven Cowart (ElastiFlow Inc) 00:54:08 Sounds good.
Thank you.
Antonio Martinez (Cisco Systems, Inc.) 00:54:13 You have a follow-up topic, I don't know.
If you want to bring that up.
Sven Cowart (ElastiFlow Inc) 00:54:18 Gosh.
Oh, yeah, this was, if we're going to model it after the process, then does system.metrics become deprecated?
Braydon Kains (Google LLC) 00:54:33 So, my opinion is yes.
Okay.
I… I couldn't… I didn't end up being able to make it to the host… sorry, the system metric SIG on Thursday, where I was gonna tell them about this, so… I'll tell him about it this week at the…
Sven Cowart (ElastiFlow Inc) 00:54:51 Okay.
Braydon Kains (Google LLC) 00:54:52 But I think that's gonna be the idea, is… And I think it'll make sense to them if I say that basically, like.
Metrics about network interfaces are going to be treated the same as process, and thus go into a network namespace.
I think that probably makes sense.
Sven Cowart (ElastiFlow Inc) 00:55:11 Cool.
And… and just to be clear, we'll still have the host ID, or something of that akin to it.
Braydon Kains (Google LLC) 00:55:19 Yeah.
Sven Cowart (ElastiFlow Inc) 00:55:19 So you still get…
Braydon Kains (Google LLC) 00:55:20 You'll get there.
Sven Cowart (ElastiFlow Inc) 00:55:21 doping. Yeah.
Braydon Kains (Google LLC) 00:55:22 Yeah.
Sven Cowart (ElastiFlow Inc) 00:55:22 Yeah, you still get the right metric attributes to do show me sums or aggregates in the downstream system, and show me individual ones like you have today, so that doesn't break. Like, what gets sent downstream doesn't break at all, it's just purely a matter of where does it live in…
Braydon Kains (Google LLC) 00:55:39 Yeah, it's gonna be expressed in a different manner, There will be a separate discussion that I'll have with the host metrics receiver maintainers about the way that we're gonna have to change how we report this, and how that's gonna work with, like, the semantic conventions migration, which is a whole mess on the host metrics receiver, but we'll get there. I think probably this is the right call.
Antonio Martinez (Cisco Systems, Inc.) 00:56:03 Awesome. That's some really good news indeed.
Okay, so we don't have much time moving on. Oracle Cloud Approve It, Activate. I don't know if you guys received an email about that.
Sven Cowart (ElastiFlow Inc) 00:56:14 I did, yes.
Braydon Kains (Google LLC) 00:56:15 Yep, I registered my account.
Antonio Martinez (Cisco Systems, Inc.) 00:56:17 Okay, so I think we haven't done anything else apart from just registering. I don't know, Josh is not here today, so maybe we can discuss that next Monday, but he had some ideas about what to put there. I don't know if someone else is also… have experience on building network, system using cloud, so if… That's your… your business, and you want to build something?
Feel free to create the conversation on the OQL Network Group and bring a proposal, maybe even a GitHub issue, and then we can build it from there. That would be my proposal, yeah.
You're, you are mute, Marina, in case you're talking.
Braydon Kains (Google LLC) 00:56:57 Nope, sorry.
Antonio Martinez (Cisco Systems, Inc.) 00:56:59 So, I don't know. Do you have something in mind as well, or do we want to give that opportunity to Josh to do this himself? I don't know. What's your idea?
Sven Cowart (ElastiFlow Inc) 00:57:11 I don't know… I don't know enough about Oracle Cloud to… to know.
Antonio Martinez (Cisco Systems, Inc.) 00:57:17 Let's see next Monday we can bring that up again. If not, we can do so, LLM Bagic, I guess.
Oke, this is the conversation about what we just discussed before, so nothing… nothing new, nothing that we can't confirm yet. There are other pull requests, the hostname, sven provides some feedback, I apply, and then for the network transport, I think you are also waiting for Ludmila to merge it, right? There is…
Sven Cowart (ElastiFlow Inc) 00:57:43 Yeah, I'm waiting for one more approval, and one… yeah, so, I mean, if anybody in this call wants to go and approve, that'd be great.
I'm trying to be a squeaky wheel.
Antonio Martinez (Cisco Systems, Inc.) 00:57:57 Okay, hopefully that will be merged this week, most likely. I don't know if you got that notification, but, So I did a proposal to the eBPF instrumentation a long time ago about, if we have access to the network flows, and we have access to the application trace, why we don't… we don't represent the network flows as a trace, and we even can use this in Trace ID. So that was some sort of the proposal that they had at that time.
that was, like, almost a few… some months ago, but then you also mentioned something, here, Sven, I don't know where it was, but… You were mentioning something? Here it is. So, you were able to propose that, and then… Taylor from Splan just answered you also one week ago, that if it's anyone interesting, or is you are still planning to put them in functionality here.
Sven Cowart (ElastiFlow Inc) 00:58:52 Didn't see that, but thanks for pointing that out. Yes, that's still the plan.
Antonio Martinez (Cisco Systems, Inc.) 00:58:59 So feel free to follow up there. I think this is a really good opportunity for us to put the network flows that we were talking… in the instrumentation, the one that the customer, OpenTelemnity customer using it.
And that was just the comment that you had before, and then Giuseppe, you have also a comment? I don't know if you are there.
Giuseppe Ognibene (Coralogix) 00:59:18 Yeah, I just wanted to point out if you had any chance to look to this very, very old issue.
It's not urgent, but just to… To keep in mind.
Antonio Martinez (Cisco Systems, Inc.) 00:59:34 I think one of my comments when we discussed it last time is what you just said is a large issue, so I know it's hard to split big issues sometimes, but And we… it's the same that I did with the network interfaces. Sven asked me, like, what about the rest? Here was his comment, like, there are a bunch of other interesting attributes about network interfaces. Why are we not adding it into that GitHub issue and that pull request? The reason why is, like, if we have more and more things.
things get more complicated than ever and in a place or something, so if you don't mind creating a small GitHub issues based as this parent for representing it, like, this is quite similar to what I just proposed, like, systemNetwork.io, I was proposing network.io.
So, for the packing drop-it is the same. We… what I was proposing was the network I.O. with the drop-it reason, so we are counting on the same. So, things have been updated a little bit since you created that, most likely. So, if you don't mind, for that one, most likely we will… I mean, I didn't cover the connections.
But for those ones, you don't have to create anything, most likely. You can link it to my GitHub issue, but for the network, TCP and UDP, maybe you can create two different ones.
Giuseppe Ognibene (Coralogix) 01:00:46 Okay.
Antonio Martinez (Cisco Systems, Inc.) 01:00:48 I don't know, try to split it small, update it what it's… we have been doing during the last months, and yeah, ping us on the OTL network directly so we can… refreshed there, I guess. And if you're interested even in contributing, so you can create the GitHub issue. Once you agree, you can create the progress.
Giuseppe Ognibene (Coralogix) 01:01:05 Okay, so… I can do that.
I don't know if Sven wanted to look at the issue, but just to, just to remember it. Also, another thing is, related to the previous item, I remember that…
Sven Cowart (ElastiFlow Inc) 01:01:24 Before we move on, I'll take a look at this again, but I think… A part of where we got stuck is we didn't know exactly where these things are gonna land.
Giuseppe Ognibene (Coralogix) 01:01:32 Okay.
Sven Cowart (ElastiFlow Inc) 01:01:33 And I think we've made a lot of progress on that now, so it's… worth… I'm gonna revisit, because I'm pretty sure we… This becomes much more clear now.
With recent discussions.
Giuseppe Ognibene (Coralogix) 01:01:45 Okay.
Yeah, no, no problem.
The other thing is related to the previous item. So, I remember that there are two other issues that you opened in OBA repo.
Sven Cowart (ElastiFlow Inc) 01:01:58 Yeah.
Giuseppe Ognibene (Coralogix) 01:01:58 I don't know if you commented on it, but I remember that We had an internal question about if you… you plan to do it in, this, year, It's called Potter.
Sven Cowart (ElastiFlow Inc) 01:02:13 The naming? Yes, the attribute renaming?
Giuseppe Ognibene (Coralogix) 01:02:16 Yeah, there were two… yeah, one is this one, and…
Sven Cowart (ElastiFlow Inc) 01:02:19 Yep.
Antonio Martinez (Cisco Systems, Inc.) 01:02:23 There was one that we said that is… Doable this, this, this quarter?
I mean, this year?
Sven Cowart (ElastiFlow Inc) 01:02:31 Yep.
I'm, I'm still…
Antonio Martinez (Cisco Systems, Inc.) 01:02:34 what's wrong?
Sven Cowart (ElastiFlow Inc) 01:02:35 At this point, the year's coming to a rapid close. I'm trying. I'm very sorry that I haven't done this, but it's not the most high-priority item I can work on right now. And so, yes, I'm trying, I want to do this.
I might get to it this week.
No.
Giuseppe Ognibene (Coralogix) 01:02:51 Sven eventually, no problem. From our point of view, it was just to let us know if you want to move it for next year. If you can just comment it, it's fine for us.
Sven Cowart (ElastiFlow Inc) 01:03:02 Okay, the, if you scroll down a little bit here, there was the thing about hostname, sorry, not that far.
Oh, yeah, okay, thank you. If you go up a little further. In my original table there, there was, not the complete list, there was these other ones that I needed to find a home for.
And source.name was one of those problems, so… If we have… if we do the thing where we add host.name to source and destination, I now can do this one as well. The only one that… won't be there is the direction one, which will rely on the flow semantic conventions that I have not proposed yet, but I need to propose those flow semantic conventions before I port Mermin's functionality over, which is why I haven't done that yet. So, for me, the order here is I propose flow semantic conventions, then I can open the P… well, at the same time, I can open a PR to adjust all of them, except for this last tape, row item here, and then I can come with a follow-up after the low semantic conventions are accepted, and then I can port Mermin over to OBI, but I don't want to… port Mermin over to OBI before we've agreed upon the flow semantic conventions and make a bunch of updates to OBI, again, to just conform to the semantic conventions.
Before I get to this, I'm going to propose an entity model.
As soon as I propose the entity model, which I hope to have done this week.
then I can move on to the next item, so… Nope.
Giuseppe Ognibene (Coralogix) 01:04:32 Okay.
Sven Cowart (ElastiFlow Inc) 01:04:32 But there's… there's a likelihood that it still happens this year, especially this one. The flow one, it will be next year.
Pretty certain about that at this point.
I might have the flow semantic conventions done by the end of the year, but I will… porting Merman over to OBI is not… is a completely non-trivial task, so that probably will take me… Few weeks.
I hope… I mean… Maybe it's not non-trivial, or maybe it is a trivial task if I, if AI just can magically convert a bunch of Rust code to Go code, but I've got my doubts.
Antonio Martinez (Cisco Systems, Inc.) 01:05:13 By the way, Guseppe, in case you want to know more, this is the request that Sven is talking about the hosting, in case you want to take a quick look.
Giuseppe Ognibene (Coralogix) 01:05:22 This time Matthieu's gonna… okay.
Antonio Martinez (Cisco Systems, Inc.) 01:05:24 I'll put it also here.
In the chat.
Giuseppe Ognibene (Coralogix) 01:05:29 Okay, thank you.
Antonio Martinez (Cisco Systems, Inc.) 01:05:33 Awesome, so I know we are running out of time. Is there any other important thing in follow-up that you want to highlight, guys?
Sven Cowart (ElastiFlow Inc) 01:05:53 I think that's it.
Antonio Martinez (Cisco Systems, Inc.) 01:06:01 Okay, in my email.
So I'll see you next Monday. Have a good one.
Sven Cowart (ElastiFlow Inc) 01:06:04 Take care. Bye.
Giuseppe Ognibene (Coralogix) 01:06:06 By the way.
