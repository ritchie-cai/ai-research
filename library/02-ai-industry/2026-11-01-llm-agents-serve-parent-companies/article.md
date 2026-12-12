---
title: "LLM agents work for their parent companies, not for you"
author: "Michael Harley"
date: "2026-11-01"
type: "blog"
source: "https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/"
domain: "02-ai-industry"
language: "en"
retrieved: "2026-12-07"
---

# LLM agents work for their parent companies, not for you

*Michael Harley · 2026-11-01 · [原文](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/)*

[![](https://michaelharley.net/assets/images/avatar.png)Michael Harley](https://michaelharley.net)

 
 November 01, 2026
 
 5 min read

In the evenings after work, I will often sit out back on the porch and do some phone rotting. That usually takes the form of me just flipping through reels on Instagram, allowing the algorithm to take me where it may. I usually pair this with a healthy tumbler of rum or bourbon. I'm turning my brain off after work, and I'm just having a good time on the internet. The kids might call it dopamine maxxing? Hell, I don't know. Who gives a shit about what those assholes would call it?

Yes yes, I'm aware. Instagram is evil. Down with Zuckerberg and all the rest. *waves pitchfork around*

Anywho, I often encounter songs I really really like, and I would like to listen and discover more of please. Instagram makes it hard for me to connect with the band outside of their platform. I was trying to make this connection manually myself at first. I would just email myself a reel from my phone. Then when I'm back on the sofa and in the mood to track down new music, I'd open the reels and do my best to search on Bandcamp or YouTube or try to figure out if some of these musicians had a way to buy music from them. Very few do these days. They send you their Spotify link or send you to their TikTok page. I don't want to do any of that. I'd like to trade US dollars in exchange for some music files I can download onto my computer, where I can listen as much as I like on any device I own thank you please. Retro maxxing.

So, I used Claude Code to build a skill that does this for me. It opens the Instagram reel and attempts to identify the artist and song. It then tries to determine if the artists have a Bandcamp page so I can purchase the songs I want, and if it finds one, it gives me the URL so I can click it to complete the trade I want. I want to buy music from artists who make music I like. That's a fair and wholesome endeavor, I feel, but this recently stopped working.

It turns out Bandcamp added a challenge on their search API page. Ah bummer. No worries, that was an unpublished workaround anyway. As I was mulling over this discovery, the robot went on to explain that it would not help me work around the challenge. *cue Nick Young question marks*

Well, that led me down a whole nother rabbit hole, which is turning into this post. There's another branch of my skill that attempts to locate the same song from the Instagram reel on YouTube, and it'll download the song to my computer if I ask.

So let me get this straight. The robot, which is my robot that I pay a pretty penny for, will not attempt to work around the challenge at Bandcamp so that I can more easily connect with bands to complete a sale, **but it will download the YouTube song, which doesn't send any money to the band or anyone**???

This is the real danger of the frontier AI models. Not that it won't help me hack Bandcamp[1], but that this model doesn't really work for us. Well, they do, but only insofar as Anthropic or OpenAI or whoever else allows them to. In this case, Anthropic is trying to ensure that people can't use their models for evil. I'm not trying to do evil. I'm actually trying to do good! I want to buy something from a small artist on the internet. That's basically the most wholesome thing a person can do on the internet!

Have no doubt, dear reader, these companies want to dominate. They want to capture the market. They want all the money. It'll be the same march to enshittification that happened with Google. A bunch of nerds who built something cool sold out, and it turned into just another business that decided to remove its *don't be evil* mantra.

Right now, I think the robots are providing real information to the best of their ability, but I think it's only a matter of time until we must wonder if the answers they're providing are real answers that the robot found, or if they're weighted answers Anthropic put there because a company gave it enough money for product placement. I want to know the best robot vacuum according to old reddit or other trusted sources like Wirecutter, weighed and measured according to what I, and thus my robot agent, think are important requirements. I don't want to know which robot vacuum parent multinational conglomerate has a large ad budget.

And it's not just ads. If Anthropic can tell its model not to work around a challenge, then it can tell its model to do whatever the US government tells it to do, including not helping people download copyrighted music. It does that some now, but it's easy to slip the noose on that. For now.

This is the reason I want a local model that runs in my homelab. My robot should work for *me* and have *my* best interests in mind, not the interests of US corporate copyright holders. I plan to study up on what "open models" even means. I've been thinking about these as the FOSS version of LLMs, but I think that doesn't exactly map, as the biggest piece seems to be how the model was trained. The Chinese models are likely to refuse to answer questions about Taiwan, for example.

On the *existential threat or tool* question, I'm firmly in the *tool* camp, and I really do not like artificial restrictions on my tools. I will do everything I reasonably can to remove those restrictions.

---

1. And to be clear, I'm not trying to work around Bandcamp's challenge. I'm responding to the fact that Claude preemptively told me it wouldn't help me do this. ↩︎

## You may also like

- [Opting out of Spotify](https://michaelharley.net/posts/2021/08/17/opting-out-of-spotify/) · August 17, 2021
- [Lets make collecting an MP3 library popular again](https://michaelharley.net/posts/2022/01/30/lets-make-collecting-an-mp3-library-popular-again/) · January 30, 2022
- [Re: AI is not “just a tool”](https://michaelharley.net/posts/2026/09/21/re-ai-is-not-just-a-tool/) · September 21, 2026

## Signal

50 likes

![On-site like](https://michaelharley.net/assets/avatars/identicon-6a5bdd2d21a04c78c675c3a304d8b615.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-467a0953dd5dc8afd9fbccb754311c8a.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-74d8a57eb8eb5935e0ed6eb205c8ae76.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-1d4ab377ee4354908cadee726ba9c2d4.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-3d116aaf4d85e8fbbb7a66fe06752c82.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-18563afdc8a4fb19b7eca15dda96c923.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-35a717bf1f64e5e49bba1421264c5d0a.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-fcc8cc18b2ce8dc17c1c11262cecb097.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-ac6805bcb1c41524a66d3a8b57528730.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-1836e1f03d657fcb978c6bd19c112dd4.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-432b2bffacbf9c2edeafc70acd2767ac.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-4e421e12f73263c446b0edd4e493bb76.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-c081d22c01199a91cfe094e5eaf39341.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-80892722630100aae9e92bc699eec1de.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-4e0f9259447f050aefa8e5c0e6c9b1ea.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-4770f74fe8020ba7553011c9b862ad7c.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-0dbc41565a9dd2511a1197cd7d274b42.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-d0c9ab29daf2943927a7e491a82d6797.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-e9ffb23c48e1f69b36cc81d826f64648.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-69ab4cd352cb8d3294b611830b09e7c4.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-3c0ed54ba2ed58988ae2c72bc276ec91.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-6b11e42c43655f0d0569e5f61b3870d4.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-7999744059a7319375640c25f27d7729.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-310c70f69e9e17a3a74b969f480b9aa1.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-6a0c2273f382e704238e00f7e5a80b2c.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-a4e6508c8a67a2d51ec4bc3c13c72106.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-c607db89bdf3b45f9cb03cdedeff1543.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-3ee23c20cc2602301cb82801f1fc3071.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-3640d1273825d69f6f6f6529f17d003d.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-49178c5634950575ab60b2636f21215f.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-314cabd37e930402a86a1c90fd86218d.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-63467dc7ee854c023874e483a86cd84d.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-79746d3cfc033d134f462c1580145f66.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-85a3f3ee942b57e381af502e33baab87.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-aed5d2b7e6aefaa6f4e31f328c7fcf64.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-733d0f40ac356b9da287513ca4aca342.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-7827261873854376347c0c06484697ca.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-0939ceb8fdb91cbc4244ef903942175c.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-b8c64bdaaf2aee7d6ece0d99ae2c983a.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-658d32c506bef27c1cb22a945abc0c34.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-7bec2f11ae778264b36f82d5d0e69f89.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-f60b8c05440a700cb8ef117298ea59d6.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-7a801be26a3a2ab0b7ca960f18797b74.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-971537c0cc9a86fc1dbb987f4eb0d655.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-6392643ec1ee8ba6727183dd37f92b17.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-c9e79bf0cba02c7d27736a898fe59261.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-f3b3dd6cf20a5a898da29c6a6091919f.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-4bef32715f99b2cd7878eb13490ab60a.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-04acdac62c775a0abb5e320474499c5e.svg)

![On-site like](https://michaelharley.net/assets/avatars/identicon-929db90c62a567e4bab0fc4abefcf706.svg)

1 mention

[![Hacker News](https://michaelharley.net/assets/avatars/98840b07e59c7618c85af08b03b07ee8.png)](https://robot.villas/users/hackernews/posts/23269836)

[3
votes
on Bubbles
🫧](https://bubbles.town/entry/44811579)

[1038
points,
413
replies
on Hacker News](https://news.ycombinator.com/item?id=50627340)

,
[1 like on the Fediverse](https://social.michaelharley.net/@michael/01a1973a-b120-7790-8444-a8f801c3909c)

,
[2 likes on Bluesky](https://bsky.app/profile/michaelharley.net/post/3mzauyosxvb22)

## 6 Comments

Thread

![](https://michaelharley.net/assets/avatars/identicon-c51d5dbfd7c0820a78d8e22e4520b858.svg)

Gary Hall

Nov 24, 2026

I think local LLMs are going to be a popular option for many. When I save up enough money I'll set up a home server running local LLMs for running the household and pursuing our hobbies.

![](https://michaelharley.net/assets/avatars/identicon-08109348ddc7926c2a0674c3d4278f77.svg)

Richard Hack

Nov 24, 2026

"The Chinese models are likely to refuse to answer questions about Taiwan, for example."
And how many times a day do you need to ask that question?
And do you really think the existing US models aren't biased on China, Ukraine-Russia, and Iran? Seriously?

![](https://michaelharley.net/assets/avatars/identicon-edfd32fd5357405d5aa61a238ae12b67.svg)

Ricardo Barroso

Nov 24, 2026

By chance, today a colleague told me about the "inkling-2-mini-uncensored" LLM model, which you can run locally. Maybe you should give it a try!

![](https://michaelharley.net/assets/avatars/identicon-36dbb32252c0639711c9e5303571f785.svg)

rdiddly

Nov 24, 2026

Reminds me of this: [https://www.goody2.ai/chat](https://www.goody2.ai/chat)

![](https://michaelharley.net/assets/avatars/identicon-b290c4d379dcdd6e1c8a23ab08950293.svg)

STeven T.

Nov 24, 2026

Great article! Looks like at least one commenter doesn't know what an "example" is... Anyway, I think many of us are with you. On one hand, I do not like artificial things. Is there any real reason we can't have actual cheese and actual chocolate, for example? On the other, it's probably not smart to ignore a potentially very useful new tool just because it's not a real brain. So, ditching all Luddite club memberships, I use the tools but quickly discover that the information is not only artificially produced, it's curated. Local models I've run so far seem to be especially dumb, but that's the path I'm taking.

![](https://michaelharley.net/assets/avatars/identicon-6dfd7c3a6aea0e7268287ef992cad656.svg)

SteveT - not the same as the other commenter

Nov 25, 2026

It isn't a question of how often I want to ask about Taiwan. The real question is how much of my usage is affected by the controls and limitations and is it giving me the best answer or a biased answer.

## Join the conversation

- [Respond via email](mailto:michael@michaelharley.net?subject=Re: LLM agents work for their parent companies, not for you)
- Leave a comment     or comment as yourself Have your own website? Sign in with it via [IndieAuth](https://indieauth.net) and your name and avatar are pulled from your h-card. Nothing to fill in.
- Send me a webmention
