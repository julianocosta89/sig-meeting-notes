SIG: Collector SIG (NA)
Date: 2026-12-09
Duration: 60 minutes
============================================================

## Zoom Recording Transcript

**Alex Boten** 05:14 Hey, everyone.
It looks like… 4 minutes, and we can probably get started. We usually go through the… any issues around the stability phase one? I think, Tyler, you're… items that are directly related to that, so do you wanna… do you wanna start?
**Tyler Helmuth** 05:34 Yep. We opened a couple issues last week, or two weeks ago, to help move forward one of the longer-running items for a graduation of a component, and that is the call for adoption evidence. So, as part of our process for marking something as stable in V1, We ask that the community give attestation that it is in use, and it is useful, and something that people want, and they use. So these are issues that we've got open already for work that we know we want to do for our V1 milestone in the spring.
If you're a user of any of these components, this is the filter processor, file log receiver.
What else is in here?
I should have put names on all of these. Filter processor, resource detection processor, the… I think KubeletStats receiver might be in this list, Prometheus receiver.
If you're a user of any of the components in this list, and you want to help out our 1.0 effort, please share how you're using it in that, in those issues. If you would like to give attestation, but you aren't allowed, or you don't feel comfortable posting in public.
Please reach out to one of the code owners on Slack, and you can give private attestation, and they'll just note that someone told me that they're using this, and it is Quantifiable, but they won't post any details about who, or at one company, or anything like that.
And that's all?
Do you want to walk the board today, or do you want to go straight to… earlier this update.
**Alex Boten** 07:39 Yeah, I mean, we could walk the board, but I don't have any particular issues that need discussing that I can think of.
So if anybody has any issues, they want to discuss.
Now's the time, or we can always come back to it after… The rest of the agenda.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 07:53 Yeah, I was gonna say, or if you don't mind, because then I have to jump to other calls to give a similar update to other SIGs happening at the same time. If I can just, yeah.
Share my… my update.
So yeah, for those who don't know, so the contributor experience, we had some surveys in some repos, and the Collector is one of them, so if you notice, the first time somebody merged a PR, there is, like, a link for, like, we want to hear from you, and get your opinion, so we have both for the core and contrib.
So I'm just sharing here the results for the first couple months. I've been doing this, yeah, for a while, so we're trying to combine a few so we can continue being, like, anonymous. So for core, we got 6 reply. All of them gave a score of 5 out of 5, so really nice to see. A lot of compliments, telling you it was a great experience, helpful container, and fast review. So.
Thank you, all of you, for doing an awesome job on that one. For Contrip, a lot more replies, 58, a little lower score, but, still had a lot of compliments. Same thing, it's kind of, like, funny, because a lot of compliments, like, fast reviews, and, like, a lot of good feedback, and then compliments.
like, low reviews, like, take too long, so it's like, depending on who is creating the… can be, like, a different experience, so we want to make sure that it's consistent all around.
So some of them are complaining it's taking months, and a few more specific comments that they added there was.
the, like, for example, Stalebots are closing PRs that are waiting on the reviews, so they're like, it's not fair that I'm opening a PR, and I'm waiting for a maintainer to review or approve it to review, and then you close without looking, and they have to be the one to, maybe take a look at the stale PR, if anything that can be done, for that.
the… there's complaining a lot of inactive code owners that they have to keep tagging the code owners, or going to, like, find them on Slack to find… to get some review. Challenge MCI, so a lot of, like, flaky tests, hard to understand some of them, because at least, like, there are a few repos that have, for example, if something fails, shows a message, like, fix with this command, or things like that, so they were saying, like, they would like to see more of this on this repo.
Cause there's also, like.
failures, like, in general, or integration tests as well. So is there anything that can be done on the documentation to help out? That would be great as well.
But yeah, in general, it was mostly, like, compliments, but those points that I think there are actions that can be done here that can improve the experience for our contributors.
**Tyler Helmuth** 10:41 We thank you for sharing. I don't think any of these are a surprise to anybody. These are definitely known issues that are… Difficult, but yeah, we'll keep thinking about them.
**Alex Boten** 10:53 One… one question for you, Marylia. I know you've been involved with the automation to, address, like, maintainers, approvers that have been active in different SIGs. Is there any plan to add automation around inactive code owners for different repositories, or is that something that is being discussed at all at a higher level? Because I suspect this is a problem across.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 11:14 No.
**Alex Boten** 11:15 Various contrib repos.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 11:16 So that is actually one update that I was going to do to the, like, the move to Emeritus. It's just because, like, for that, it has to be a little different, because it's just not… they're not active. It's like, an issue, or PR was open, and they were not active. So, just because it was… needed a little more tests.
I need to actually have the time to actually check this, but it is indeed part of the plan.
**Alex Boten** 11:43 Great, thank you. I know there's been at least a few different folks involved in the Collector Control Repo that have done some automation around this. If you need any, input or assistance or whatever, you can feel free to reach out.
**Marylia Gutierrez (Raintank, Inc. – Grafana Labs)** 11:55 Thanks.
Any other questions? Or otherwise, I might jump to the next updates on other things.
I'm good.
**Alex Boten** 12:09 Thank you.
Alright, I have the… the next two items. The first one, just a heads up, we turned on OSS Scanner. For those of you who don't know, there's a… there's a project from Anthropic that allows open source projects to sign up to have, their models scanning repositories and open security advisories for the findings. We… Intentionally left the bar for what is being reported too low, because we wanted to get, like, a first, kind of.
dump of ideas or issues that we can identify within the repositories. That has finally come through, so the repository was scanned, I think, a few days ago. That ended up, causing a lot of different bugs and, and, Reports to be filed.
We're working through notifying all of the code owners. If you've already been notified and you've looked at them, thank you. If you've been notified and you haven't looked at the different, advisories, please take a look and help us get through them.
There's, there's not insignificant number of them, which we kind of expected. The control repo is a very large repository, so, not… nothing to be alarmed of, but something we need help to kind of get through. So if you're a code owner, please check your GitHub notifications and look for these, advisories.
Notifications.
Questions or comments?
Alright.
I'll go into the next topic, which is pretty quick. There's an OTAL Unplugged that's happening, in February… I guess February 1st, next year. Thank you for whoever filled in the date.
If you are interested in going, there's some details in the blog post.
Apparently, it was a great success last time, I don't know if anybody on this call was there last time.
Yeah.
Any other topics? Let's see, Rob, you… Put in a question in the chat, do you want to talk about it?
**Robb Kidd (he/him)** 14:50 Sure, it's a GitHub feature that's new to me today. Slash pulls, with you logged in, gives you a better, in my opinion, query interface to what pull requests are open, and why they're asking… you might be able to make better views than GitHub notif… for those of you overwhelmed with GitHub notifications, Give slash pulls a try, and see if you can filter to… Slices of the… Things that you're interested in.
**Alex Boten** 15:35 Alright, any other… Topics.
Alright. If not, we can give everybody some time back.
Have a great Wednesday.
**Evan Bradley** 15:53 Bye, one.
