SIG: Packaging SIG
Date: 2026-12-03
Duration: 30 minutes
============================================================

## Zoom Recording Transcript

**Denys Sedchenko** 00:16 Hello?
**Diego Hurtado (Dash0)** 00:19 Hello, Denise.
**Denys Sedchenko** 00:23 What's up?
**Diego Hurtado (Dash0)** 00:37 Can you hear me?
**Denys Sedchenko** 00:39 Yeah, yeah.
**Diego Hurtado (Dash0)** 00:41 Alright.
Working.
How's it going? Been a while.
**Denys Sedchenko** 00:48 It's good, I finally… Made the last part.
Of the packaging stuff.
basically… We need to upload packages to the blob storage.
I used AI for this, but unfortunately, it wasn't super productive. Basically, I had spent 25 rounds of review.
**Diego Hurtado (Dash0)** 01:14 You have to do what, sorry?
**Denys Sedchenko** 01:15 25 rounds of review. Basically, I'm using a thing called grid.
Which basically, like, lets you to review the changes made by AI.
And you can basically, like… like… like you're doing code review. And basically, like, you submit review, click next, submit review, it thinks, it replies, and basically each of those is, like, one turn, one review round.
And they spent, like, 25 review rounds to actually get it working.
**Diego Hurtado (Dash0)** 01:46 Yeah, it has happened to me before.
I don't know if I've ever done 24 rounds, but probably will some… someday. So I've been, pretty disconnected from… everything that has happened, you know, open telemetry, because, everybody at Dashiro was, Finishing an important project that we want to do.
Get ready before the event.
So… I don't know, is there anything in, I can help with… Right now, with packages, anything urgent?
Can help you?
**Denys Sedchenko** 02:26 Hmm, I don't know, maybe review? One thing is… there is an issue with Python auto-instrumentation.
Moments?
Which is… It's like a bug.
Found by Michaela.
Basically, it's, like, after cleanup issue, but… The fix should be easy.
**Diego Hurtado (Dash0)** 03:02 Okay, to some point.
**Denys Sedchenko** 03:05 Yeah, but it's not urgent?
Also… We had discussion about… Out-instrumentation.
on, for Python 3.9, Maybe you have any, like, updates or any news?
**Diego Hurtado (Dash0)** 03:26 That thing, right, yeah.
Okay, so… I don't know, I was, thinking that, Today is the Python SIG.
And, I didn't, bring it to… well, for your sig, I mean, I was… I'm sorry, I wasn't attending anything… any SIGs.
Since I was working on this project, so… It's, Let me see if I remember. If I remember correctly, this… this was happening because, red Hat… A version of Red Hat?
Had… 3 to 9, right?
**Denys Sedchenko** 04:22 Yeah, basically all of those enterprise Linuxes, they, like, ship very ancient Python, Python 3.9, And basically, if you install our repo and the package on it.
It will not work with the Python it supplies.
**Diego Hurtado (Dash0)** 04:40 Right, right, right, so… Okay, now, this is a… So, remind me again, why is this relevant for Grafana? You have a product that only works there, or…
**Denys Sedchenko** 05:02 It's not relevant to Grafana, it's basically relevant to the packages that OpenTelemetry will ship, like, we… like, a lot of enterprises, they will be using, like, some Red Hat Enterprise Linux, or OpenCUS Enterprise Linux.
And, they will try to install the Python auto-instrumentation on their machines.
And it's not going to work with the Python that those… those, those are shipping out of the box. You need to basically bring your own Python.
**Diego Hurtado (Dash0)** 05:35 Right?
**Denys Sedchenko** 05:36 Justin.
**Diego Hurtado (Dash0)** 05:37 Out of curiosity, I mean… You probably don't know, but, I don't know, just out of curiosity, do you know why they… Ship those ancient… Python versions?
**Denys Sedchenko** 05:52 So, basically, as those enterprise Linuxes Like, basically, it's almost the same answer why Debian ships ancient packages? Because of stability.
So, like, you have some distro, it's, like, stable, it has, like, 15 or 20 years of support.
And, like, enterprise companies, they like the stability, like, especially if those banks… it's almost impossible to update any version of the software.
for example, like, re… like, Oracle was trying to retire Java 8 for a very long time, Butts?
They gave, like, they are going to support Java 8 for more than, like, 10 years.
**Diego Hurtado (Dash0)** 06:38 Huh.
**Denys Sedchenko** 06:39 So, basically, enterprise, and, like, I assume, like, a lot of… Serious enterprises, like banks, They need this.
**Diego Hurtado (Dash0)** 06:49 Okay.
I'm gonna share my screen.
Real quick, can you see my screen?
**Denys Sedchenko** 06:58 Yeah, yeah, but it's a vertical window, maybe you can, like, switch to a different monitor, which is horizontal, not vertical.
**Diego Hurtado (Dash0)** 07:06 Yeah, yeah, okay, so I just lost… Where's Zoom? Okay, here it is.
Okay.
Alright, let me see if I can…
**Denys Sedchenko** 07:18 Yeah, I see it's end of life.
**Diego Hurtado (Dash0)** 07:21 Oh, I just stopped sharing.
Okay, let me just share again. I mean, it's a vertical motor, but I think you can… You can see right… oh, oh no, I haven't… I'll just move it here to this other monitor, which is nicer.
Okay.
You can see my,
**Denys Sedchenko** 07:41 Yeah, I see, it's end of life.
**Diego Hurtado (Dash0)** 07:43 Right? It's not only end of life, is, This thing is not getting any… security updates anymore. I mean, it's like… super dead.
And, yeah.
**Denys Sedchenko** 07:56 It's a Necro software, basically.
**Diego Hurtado (Dash0)** 07:59 Yeah, and it's also, 309 is not only the latest one to be the 3010, it's.
See? So, 309 is, like, not only dead, it also has a body on top.
I don't want to worry about that, right? So, of course, I mean, I'm not… Talking to the person who makes the decision of having 309 in this, in this, enterprise Linux, right? Just giving you some context.
**Denys Sedchenko** 08:34 Oh, wow.
**Diego Hurtado (Dash0)** 08:34 I'm giving you some context.
**Denys Sedchenko** 08:36 I have some…
**Diego Hurtado (Dash0)** 08:37 You were saying?
Oh, yeah.
**Denys Sedchenko** 08:39 I have some news.
**Diego Hurtado (Dash0)** 08:41 That's true.
**Denys Sedchenko** 08:42 Okay.
I found this one, this interesting article.
So basically, on Red Hat Enterprise Linux 9, Apparently, it has Python 3.9, 3.11, and 3.12.
But the default Python package when you install unversioned Python, it's 3.9.
**Diego Hurtado (Dash0)** 09:08 Okay, so it's just a matter for them to… Change a default.
Right.
Okay.
All right, I mean, well, this is a good news, right? Because it makes it easier for these people just to Okay, use something that's a little bit more recent?
It's also a good argument, because actually, you… I mean, If people are… Have… are using the argument of stability.
To use 309, they're using the wrong argument, because Or security even, right? Because 309 is more dangerous than 3.11, because it's not getting any security updates.
So, the, it should be… I mean, we do have a strong argument to tell people, 309 is… it's bad for you, right? I mean, and in… if… in Red Hat, it's… More or less easier to… I mean, or if it's not that hard, I think it's not that hard to install.
3 dot… 12, right?
**Denys Sedchenko** 10:25 Yeah, you just hit explicitly use the 3.11.
For example.
**Diego Hurtado (Dash0)** 10:31 good.
That's great. Alright, so… I'm giving you all this context because, If we wanted Support for 3.9.
in the Python distro, we will get a lot of pushback, right? Because the Python distro has this policy, That they stopped supporting python versions.
That fallout of… that die, basically, right? So the policy in the OpenTelemetry Python distro is that a Python version dies, and then they support it for 6 more months, and then they dropped.
They have been doing this for years, And, I remember I was, I think I was a maintainer then, when we made a decision, and… Yeah, the… The reason why, I mean, a strong motivation for that was the fact that there were… libraries in 309, standard libraries that have, like, uncompatible changes with the rest, so it was just a huge mess to support Import Lib, and so on. We made the decision. I don't think it's wrong. Other people will disagree.
Right? In any case, the… I mean… If, if you want, I mean… You… if you want to introduce this to the Python distro, and, you know, tell them, okay, this is the reason why, I mean, you can, of course, right? I just expect the reaction to be like this. Now, there is a… At the same time, I think the Python distro will immediately ask, okay, what's the motivation behind this? And we will tell them, okay, it's packages, right?
And they'll be like, oh, packages again, right? And they will be like, okay, we have been thinking about making this OpenTelemetry agent, which is like a thing that bundles up a bunch of stuff that is meant to be used for this particular scenario, maybe we can… I don't know.
Handle the old… support for old versions there?
So… Maybe, that could be a discussion, right? So… It'll be a tough sell, I think, to… persuade them to support, a 3.9 version?
So… Yeah, I don't know, I can… investigate more this… this idea of the Python agent, that, that's being proposed.
More or less recently.
Maybe this is something we can also do?
To… Add support for old Python versions?
**Denys Sedchenko** 13:46 Like, maybe it's not really critical, because technically you have an option to install different Python.
Just, like.
**Diego Hurtado (Dash0)** 13:52 Yeah.
**Denys Sedchenko** 13:53 Can you please share, like, your… what you just said, like, maybe briefly about, like.
Python support matrix in the issue to 217.
In the comments, because this is the issue that Michele created.
**Diego Hurtado (Dash0)** 14:09 2… 217?
**Denys Sedchenko** 14:12 Yeah, and also, like, if you will have some time, Resident issue 206.
Both of the issues are shared in a chat in a Zoom.
Which is, like, a small issue. I was thinking to take a look at it, the MFIX should be simple, but if you have also have some free time, you can also take a look.
And maybe, like, use it as a chance to understand how… How our packaging process actually works.
If you have some questions, I can briefly give you, like, just… Give you a small introduction.
**Diego Hurtado (Dash0)** 14:54 For the… in 206, you mean, right?
**Denys Sedchenko** 14:59 Yeah, in 206.
**Diego Hurtado (Dash0)** 15:01 Right. Okay, I'll… I'll do that, I'll… I'll discuss this with Michele, the fact that, Red Hat also supports… 311 and 12, right?
Maybe that's good enough?
Let's hope.
And, I do.
I don't know if you have anything else.
You want to…
**Denys Sedchenko** 15:28 Oh… Basically, I made the PR… To finally, like, almost finish our packaging saga.
It's PR225.
Any thumbs up would be appreciated during your review.
Number of files is a bit large, because the synchronization tool, which synchronizes, like, and uploads those packages from the… our… from the build service to the blob storage is a bit big.
**Diego Hurtado (Dash0)** 16:05 Right. But, like I…
**Denys Sedchenko** 16:07 Yeah, but I tested it… In a pull request description, in a testing table, Those are links to… GitHub Actions jobs, which are run on my personal fork machine and my personal blob storage.
And because of that, I'm paying for that blob storage, so please hurry up and review, don't take my money out of me.
Right. And also, there is a link to actually, like, in the… also, there is a link to actually, like, go and try to set up and install those built packages.
from my reposi… from my own blob storage. Basically, I tested all of that on my personal infrastructure. So, like, this definitely works.
**Diego Hurtado (Dash0)** 16:57 Okay, great. No, I'll… I'll start reviewing right away.
Same. 25, right?
**Denys Sedchenko** 17:04 Yeah, Michele is not available today, right?
**Diego Hurtado (Dash0)** 17:08 I don't think so, I think it's, the reinvent, I don't know if he's, giving a talk, or talking to customers, you know?
It's just there being… being popular.
No, you don't make it. You know why I do this.
**Denys Sedchenko** 17:22 Yeah.
**Diego Hurtado (Dash0)** 17:26 Alright.
Okay, great. No, I'll review this. In fact, I'll try to review as much as I can today from OpenTelemetry Packaging, because I've been… super away from OpenTelemetry for a while.
And I need to catch up with hundreds of things.
But, no, no, this looks great, I mean, good job. Well done, well done. Thank you. We're in good progress here.
**Denys Sedchenko** 17:49 Do you know if, like, after that's done.
And here we have repos now.
what we should do after that, like, probably we need to, like, add some documentation somewhere. There is, like, an official telemetry docs.
We need to add some documentation there, like, spread the word to say, like, hey.
We have repos, this is how you install them.
**Diego Hurtado (Dash0)** 18:14 Right, well, I guess, we can bring this to the… to the GC?
We just need to talk to the… to the cool kids.
The popular kids in OpenTelemith, you know the…
**Denys Sedchenko** 18:32 Yeah.
**Diego Hurtado (Dash0)** 18:33 And tell them, hey, there's this new thing, you know, they'll… They'll, they'll make some noise for us, and let everybody know.
**Denys Sedchenko** 18:41 Yeah.
**Diego Hurtado (Dash0)** 18:43 I think, yeah, we can… can tell Ted, or… Probably next, next week when… The rest of the gang is here.
Yeah, we can also tell him that, yeah, no. Oh.
Made it, man.
She's working.
**Denys Sedchenko** 19:06 Yeah, I can't believe, like, this thing took almost a year.
**Diego Hurtado (Dash0)** 19:14 Gotta see.
**Denys Sedchenko** 19:16 Yeah, like, 3 months of waiting was basically… was waiting for a wrong thing, and apparently the initial path was much, much, much faster.
**Diego Hurtado (Dash0)** 19:27 Yeah, hey, by the way, do we still, and I just don't remember… Where are we hosting these packages?
**Denys Sedchenko** 19:39 If you still have, like, 10 or 15 minutes, I can give you a full explanation of how all of this beast works.
**Diego Hurtado (Dash0)** 19:47 Totally. Go ahead.
**Denys Sedchenko** 19:49 Okay, maybe I should…
**Diego Hurtado (Dash0)** 19:50 I'll stop sharing, I'll stop sharing.
**Denys Sedchenko** 19:52 Okay.
**Diego Hurtado (Dash0)** 19:52 Scripture.
lawyers.
**Denys Sedchenko** 19:59 Okay… I open Excalibur drawer… Don't you see the screen? Okay.
**Diego Hurtado (Dash0)** 20:15 I see myself, yeah.
**Denys Sedchenko** 20:17 Yay.
I'll turn dark mode to save your eyes.
**Diego Hurtado (Dash0)** 20:22 Thank you.
**Denys Sedchenko** 20:24 Why it's still light? How can I set a dark mode here?
Okay. So, we're using a thing called… Which is called… Open Build Service. It's provided by OpenSUSE.
Like… Actually, it's a software, but they have a… running instance.
Which is, if you Google OpenSuse OBS.
It will be here.
Like… Like, I heard about it previously.
But Kubernetes, for example, is using it. Like, let me find their project.
life.
Here is the Kubernetes. Kubernetes is building their project here.
**Diego Hurtado (Dash0)** 21:19 Okay.
**Denys Sedchenko** 21:19 All of this stuff.
Like, if you go here… You see the… the repos.
I basically took their approach.
like, they had, like, they actually have some official sponsorship for OPS, But I couldn't get any information how they could do sponsorship. I just basically made an account here.
And, you're probably not invited here?
Let me check…
**Diego Hurtado (Dash0)** 21:56 Nope.
**Denys Sedchenko** 21:57 No. So basically, I register here, and I can add you as a someone, if you want.
**Diego Hurtado (Dash0)** 22:05 Sir, where do I need to register?
**Denys Sedchenko** 22:08 Let me share you…
**Diego Hurtado (Dash0)** 22:13 I can do it.
**Denys Sedchenko** 22:15 Here is the link.
**Diego Hurtado (Dash0)** 22:19 Okay, see…
**Denys Sedchenko** 22:24 Yeah.
**Diego Hurtado (Dash0)** 22:29 Okay.
Huh.
Sussell…
**Denys Sedchenko** 22:37 You can register later, Link.
**Diego Hurtado (Dash0)** 22:39 Good.
**Denys Sedchenko** 22:41 Just send… Just register, and then sign in, because It creates your account only after you sign in.
Because, like, you sign in in a separate IDP service.
So, basically, what this thing does… It's a… basically, it generates repositories for us, like, it builds the packages, And it creates, Repositories, let me show you.
So we, we have repositories here, and it actually builds and creates those repositories for us, I made free.
Debian, generic RPM packages, and Ubuntu. Just in case, maybe we have some derivate, like, difference between Ubuntu or Debian later. Right now, they're basically the same.
Okay, bud.
**Diego Hurtado (Dash0)** 23:36 It's,
**Denys Sedchenko** 23:37 it builds the packages, it generates repositories, and it signs the packages. We don't deal with PGP keys at all.
**Diego Hurtado (Dash0)** 23:46 Right, these repositories are not repositories in the sense of Git repositories, or are they?
**Denys Sedchenko** 23:52 No, it's… no, it's basically, like, like, homebrew bottles.
Basically. Like, it's, like, it's, It's just, basically the thing that you add to your package manager to install a package.
**Diego Hurtado (Dash0)** 24:09 Okay, okay. Debian or RPM package repository.
**Denys Sedchenko** 24:13 Yes, in the pull request, actually… That they sent you?
you can click this link. This link is in my personal bucket, where I basically, like, mirrored All of the repos, and here is the setup instructions.
Those are the repositories that actually this thing builds.
You can take a look later. Here are the jobs, so you can check the different scenarios that they actually tested. And all of that thing… It's actually based on a specification which we have.
In Doc's design, You can see the package publishing.
**Diego Hurtado (Dash0)** 25:02 Right.
**Denys Sedchenko** 25:02 Which actually describes all how it actually works.
Except the synchronization with the blob storage, which is, like, I did the specification there.
So basically, what this thing actually does… So, we have our… GitHub here.
Which we actually… Used previously to build our own packages.
The goal of the open build service is to basically also build packages, sign them, and generate the repository metadata.
My initial idea was maybe, like, Like, like, we have… our toolchain.
like, we have our toolchain written in Go, which… Build those packages.
which was made by Michele.
I wanted to basically just reuse it and ask OpenBuild Service to just run the same instrumentation and build those packages.
But the problem is that, like, there were problems with Go version.
like, like, we relied on a very fresh Go version, which was not available for Ubuntu.
and, like, Red Hot runners, because for each, like, distribution you want to build, you're basically using the runners. If you want to build packages for Debian, you will be using Debian Runner.
And Debian doesn't have the gold version we have.
Like, Go had a feature that it can download the Go version that it actually needs automatically.
by checking the GoMod file, but all the runners in OpenBuild Service, they are running without internet connection. They're, like, isolated runners. It's good for security and for reproducibility.
But it was bad for me.
So I basically took the same approach that, Ubuntu took when they tried to build our packages.
So, you have two types of packages, usually. You have, like, app package itself.
Which is, like.debian.rpm.
And also, you have a thing called Package Build Recipe.
Are you… what distribution are you… are you familiar with Arch Linux?
**Diego Hurtado (Dash0)** 27:47 Arch, Linux, no, I'm familiar with, Nix OS, and…
**Denys Sedchenko** 27:53 Okay, nice. So basically, with Nix… with Nix US, you can have a… you can have a flake which describes how to build a package.
Which is basically a build recipe. You can just submit the build recipe to any build farm, and it will build it.
So basically, Debian and RPM has a similar concept, which is called… In Debian, it's, It's called Source Package.
Which is basically a build recipe and a bunch of files that you attach to it.
in, RPM, it's called… SRPM specification.
But basically, it's like a build recipe plus artifacts.
Less, like, acids.
Which is, like, a terrible… So, what we're actually doing, when we want to build those packages, want to build a new version of a package.
We're basically our go-to chain on a GitHub Action site. Can I select this? I can select this.
Let's say, like… Let's call it this AIC Trigger.
We have a… Mmm… We're basically… Run a job, which actually built those source packages.
And then, we submit… those source packages to open build service, open build service, open source package, and out of the source package, produces an actual package.
Basically, we're just using it as a stuff to actually, like, construct the package out of the source.
**Diego Hurtado (Dash0)** 29:53 Huh.
**Denys Sedchenko** 29:53 And it automatically, based on what change we actually submit, it actually just, like, update, like, we update, we send there the version of the package.
And if it sees that the… version is the same, but the actual recipe changed. It updates the… basically, the suffix, which tells, like, what the packaging version of it is. And it makes the… builds the package for… Oh… for Labian RPM and Ubuntu.
generates the repository metadata, and that's all. And it signs those packages. We actually do nothing.
We don't manage keys at all.
So, this is basically what it actually does.
All the approach is described here.
So, one interesting thing, if you heard about, like, if you saw Debian before, you know that Debian source package is actually, like, a Debian directory.
**Diego Hurtado (Dash0)** 31:01 Yep.
**Denys Sedchenko** 31:04 I want to avoid that. I don't like huge directories, because, like, every time I want to build it, like, when I… when I need to build a source package, a recipe for OBS, I would need to generate a huge directory with a bunch of files.
So, RPM has a format called SRPM Specification. This is basically one file.
which is basically make a file and attach, like, assets to it. I will show it to you… This is the spec file.
It's a bit ugly, a bit unreadable, but it's better than have a huge directory.
I'm using the same format for Debian. Like, for the Debian tool.
which I call… which is called, DevBuild.
Basically, It's a thing that allows you to take RPM Specification repo file.
And built an API package out of it.
And because of that, We have one recipe.
In our case, it's a template that we reuse. And that recipe is used both to generate RPM and a Debian package.
That's why you.
**Diego Hurtado (Dash0)** 32:29 Really?
**Denys Sedchenko** 32:29 Yeah, that's why we…
**Diego Hurtado (Dash0)** 32:30 Oh, you see the…
**Denys Sedchenko** 32:31 Yeah, that's why you see those if statements here.
**Diego Hurtado (Dash0)** 32:34 Oh, yeah, yes.
**Denys Sedchenko** 32:35 They have a bit of differences, but basically.
We just make the thing, send to OBS, and it builds and generates the repo.
After it's finished the build, It basically gave us… Gives us free repositories.
And… Which is, like… somewhere… on Red Hat's… on, OpenSU CDN.
a holiday decks here… It can be also someone's mirror, because this is, like, like, some people… some companies, like, our projects provide their own mirrors, where OpenSuse will be… will push those builds.
Here, select Debian… repo here… Here we have the build.
Ubuntu repo… And… RPM repo.
The problem is that we are going to have a lot of, a lot of users.
Downloading our packages.
And they will be hitting, hitting… that CDN, like, that CDN, or, like, someone else's mirror.
And they might actually kill the open build service infrastructure.
so, I added an extra step, I added, blob storage.
Quote.
Cloud Layer R2.
Which is, like, F3, but… Pre-aggress.
**Diego Hurtado (Dash0)** 34:33 What do you mean with egress?
**Denys Sedchenko** 34:38 If someone downloads files from it, we don't pay money.
**Diego Hurtado (Dash0)** 34:42 Okay, so we only pay for… Storage.
**Denys Sedchenko** 34:47 Yeah, for storing files… And CNCF… Has some agreements with them, so basically, we just have an access for it.
**Diego Hurtado (Dash0)** 34:59 Okay.
**Denys Sedchenko** 35:00 So… Then, after build.
the people request that I actually gave to you to review.
What it basically does is, after these repos are built.
the… we have a job on GitHub which basically synchronizes Cloudflare's bucket with what we have here.
**Diego Hurtado (Dash0)** 35:40 Right?
**Denys Sedchenko** 35:41 And then… this thing… Is available for you to download.
on… On packages, open telemetry IU.
I uploaded some index.html file, which, like, I adapted from our GitHub pages.
What is here?
Right now, like, this bucket right now is empty. I basically just added a place… this is like a placeholder.
But, like… Then… This is the whole pipeline.
**Diego Hurtado (Dash0)** 36:20 Nice.
And this is already working, or this is, you need PR2020… 5…
**Denys Sedchenko** 36:38 All requests… affects this.
This is the.
**Diego Hurtado (Dash0)** 36:44 Alright, so that's… that's the part you need.
**Denys Sedchenko** 36:46 That's… yeah.
The left side is already implemented.
The remaining on the right side, the synchronization tool.
**Diego Hurtado (Dash0)** 36:56 Right, okay. I'm reviewing right now, so I should be getting a review soon. Hey, by the way, I tried creating this user in… In this open source thing, but I am not getting my verification email.
I already tried… to… going to send me another one, I don't know, maybe it's gonna take…
**Denys Sedchenko** 37:21 Maybe it can take some time, yeah, it might… it might a bit… a bit lag, because, like… Like, it's their software qualities also.
**Diego Hurtado (Dash0)** 37:31 Well, yeah, if their software quality is, as good as they're… Login form, I… Imagine this is gonna take a while.
**Denys Sedchenko** 37:44 Like, the open source is, like, their IDP service is a complete garbage.
But the runner, the build service, actually runs fine. Like, it's actually fast enough.
**Diego Hurtado (Dash0)** 37:54 Good. That's what matters.
All right.
Oh man, it's… should be in the injection. Do you go to injection meetings as well?
**Denys Sedchenko** 38:04 I'm not in the SIG.
**Diego Hurtado (Dash0)** 38:07 Oh, okay.
Okay, this has been great, thank you for your time.
Patience sustaining all this. I'll be reviewing our PR, so you should be getting comments and or approvals soon.
**Denys Sedchenko** 38:20 See ya.
**Diego Hurtado (Dash0)** 38:22 Alright, Denise, take care. Take care very much. See you around.
**Denys Sedchenko** 38:24 Right?
