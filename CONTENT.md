# Content ledger

This file records the public evidence behind the portfolio and the rules for adding material. It is deliberately limited to publishable information.

Public site: https://www.vasanthmohan.com/ . The repository `CNAME` names the `www` host; the apex and former GitHub Pages project address redirect there. Canonical and sharing URLs use the live `www` address.

The Pages Actions workflow generates the root `sitemap.xml` from validated HTML pages, with each page's `lastmod` taken from the date of its last git commit (the workflow checks out full history; a page with uncommitted edits uses the build date), and a `robots.txt` that allows crawling and advertises that sitemap. Branch-based Pages publishing is still enabled and its built-in deployment can overwrite the Actions artifact. Therefore both generated files are also committed to the branch until the owner switches Pages Source to GitHub Actions. The build test verifies byte-for-byte parity between branch snapshots and the generated artifact. Proxy-injected directives must be checked on the published URL, and indexing or ranking cannot be inferred from these site-side settings.

## Current profile links

| Label | URL | Use |
|---|---|---|
| LinkedIn | https://www.linkedin.com/in/v-mohan | Public profile link |
| GitHub | https://github.com/vmohan7 | Public profile link |

Current public positioning used on the site: Vasanth Mohan's LinkedIn headline identifies him as Senior Director, Product Marketing and Developer Relations at SambaNova; his About description calls the role Senior Director of Technical Product Marketing and Developer Relations. He is based in San Jose, California. Focus areas are agentic AI, coding agents, fast and energy-efficient inference, sovereign AI, AI infrastructure, enterprise adoption, developer communities, and technical storytelling.

## Published selections

### Homepage curation

- The homepage highlights, newest first: the December 9 AI Infra Summit 6 panel Vasanth moderated, the Intel Spotlight Series session at AWS re:Invent (2026; exact date unconfirmed, so shown by year), the November 15 SambaNova article on its Intel partnership, the October 14 Generationship interview, and the October 1 AI Conference discussion. The September 30 Disambiguation interview moved off the homepage in December 2026 to keep five selections; it remains on Presentations. Titles, dates, credits, and summary scope derive from the verified records below.
- It reuses the Intel Spotlight and conference photographs and publisher-provided episode artwork already documented here, with no new image claims or downloads. The tall Intel Spotlight photo is cropped toward its upper portion so the session slide stays visible. Episode artwork is contained rather than cropped. The writing mark is an original, decorative inline document icon, and the AI Infra Summit panel uses an original, decorative inline panel-table icon; both are hidden from assistive technology.
- The page retains its portrait, current role, cream/ink typography, canonical URL, and navigation. Presentation anchors lead to source-backed details; Writing and Gallery remain accessible. No new articles or unpublished Substack content are introduced.

### Biography wording

- The homepage and About-page introduction use the LinkedIn headline: **Senior Director, Product Marketing and Developer Relations at SambaNova**. The copyable short bio is a two-sentence tightening of the LinkedIn **About** text, approved by Vasanth in December 2026: it keeps the About card's own more specific title, "Technical Product Marketing," and its facts (developers and enterprises, agentic AI, fast inference on SambaCloud, thousands of developers, VR/AR, edge computing, AI) and drops the closing filler phrase. Whether to align the two title wordings is an open question for Vasanth; neither is changed without his confirmation. Source: https://www.linkedin.com/in/v-mohan
- About prose was transcribed from a screenshot supplied by Vasanth in the portfolio conversation. The image itself is private and is not committed or published. Browser profile output had loaded only the headline and Activity sections, which is why a direct DOM read did not capture the About card. Claims such as the developer count and SambaCloud focus are attributed to Vasanth's own About copy, not independently measured.
- The full bio is original, third-person speaker copy revised to follow Vasanth's requested VR → telecom edge → AI journey. Its three paragraphs cover FusedVR and O'Reilly authorship, MobiledgeX developer advocacy, and current SambaNova work, respectively. It names no events or appearances; those belong on the Presentations page. Paragraph breaks remain in the copied text.
- The historical MobiledgeX role and prototype-to-production developer-support description come from the official AWE USA 2021 speaker biography: https://www.awexr.com/usa-2021/speaker/2796-vasanth-mohan
- Inference topics are grounded in the SambaNova bylined article and recorded talks below. AR/VR and 5G topics are grounded in the AWE panel record. FusedVR teaching, O'Reilly co-authorship with Erin Pangilinan and Steve Lukas, and the EnterVR appearance are grounded in the original sources below.
- The biography does not infer degrees, employer tenure, audience figures, awards, production credits, or responsibility for hardware engineering from those sources.

### Writing: The Air-Cooled Token Factory

- Title: **The Air-Cooled Token Factory: Intel GPU D-Series + SambaRack SN50**
- Source: https://sambanova.ai/blog/the-air-cooled-token-factory-intel-gpu-d-series-sambarack-sn50
- Public date: November 15, 2026, displayed on the publisher page; not inferred from the request date.
- Public byline: **SambaNova | SuperComputing**, not a personal byline. Vasanth directly confirmed that he wrote the piece on behalf of SambaNova and requested public portfolio inclusion with the Intel partnership context.
- Portfolio credit: **Written by Vasanth Mohan on behalf of SambaNova**. Partnership: **SambaNova & Intel**, corroborated by the article body. This does not claim Intel co-authorship, personal endorsement, or hardware engineering ownership.
- Original summary covers the article's Intel D-Series prefill / SN50 decode architecture, open serving software, and existing air-cooled facilities. Performance figures, deployment guarantees, and forecast claims are not repeated as independently verified facts.
- Artwork: `assets/writing/air-cooled-token-factory-2026.jpg` (1200 × 630), a JPEG conversion of the article's own public `og:image`: https://sambanova.ai/hubfs/sambanova-intel.webp . Publisher title artwork with SambaNova and Intel marks, linked to the article; it does not imply Intel endorsement of the portfolio.
- Placement: first on Writing at `#air-cooled-token-factory`, and replaces the older homepage writing selection. The June 3 bylined article remains on Writing. The full text remains with the publisher; no cross-post or new canonical page is created.

### Writing: Disaggregated inference demo

- Display title: **The First Disaggregated Inference Demo for AI Agents Is Live**
- Source: https://sambanova.ai/blog/first-disaggregated-inference-demo-for-ai-agents-live
- Public byline: Vasanth Mohan
- Public date: June 3, 2026
- Portfolio credit: **Author**
- Summary scope: from the public article body — the live COMPUTEX demo of disaggregated inference for AI agents (Nvidia B200 GPUs for prefill, SambaNova SN40 RDUs for decode) running in Vector Core Compute's (VC2) data center, why long-running coding agents make decode the bottleneck ("the right chip for the right workload"), and a preview of the upcoming SN50. The article's speed, throughput, and cost figures and its customer claims are not repeated.
- Artwork: `assets/writing/disaggregated-inference-demo-2026.jpg` (1200 × 630), an optimized copy of the article's own public `og:image`: https://sambanova.ai/hubfs/The%20First%20Disaggregated%20Inference%20Demo%20for%20AI%20Agents%20Is%20Live.jpg . Publisher title artwork, linked to the article; not a photograph of Vasanth.

### Panel: AI Infra Summit 6

- Display title: **The Agent-Ready Data Center: Latency, Power, and the Cost to Serve**
- Official agenda: https://www.aiinfra.live/ — lists this panel on the Main Stage of AI INFRA SUMMIT 6, December 9, 2026, The Midway, San Francisco, "Moderated by Vasanth Mohan of SambaNova," with Raja Koduri (OXMIQ), Emilio Andere (Wafer), and Alan Butler (SF Compute). The agenda page is labeled a first look and subject to change; the post below confirms the panel took place.
- Post-event confirmation and source link: https://www.linkedin.com/posts/thomaseugene_aiinfrastructure-agents-semiconductors-activity-7537033886531325952-PWNf — a public post by Thomas Eugene Green (OXMIQ), published December 10, 2026 (Pacific), recapping Raja Koduri's view from "the panel talk at the AI INFRA SUMMIT in SF" and thanking "our moderator Vasanth Mohan from SambaNova" and fellow speakers Emilio Andere and Alan Butler.
- Credit: **Moderator**. Summary paraphrases the official session abstract (throughput at usable latency, tokens per watt, utilization, cost to serve). Quotes and takeaways attributed to other panelists are not repeated as Vasanth's views. No recording is verified or claimed.
- Image: none. The post's photograph comes from another person's post, and gallery photographs are selected only from Vasanth's own public LinkedIn posts, so it was not downloaded. Presentations and the homepage use an original, decorative panel-table icon instead. The existing gallery photo labeled AI Infra Summit comes from Vasanth's own earlier post (May 2026) and is not presented as this panel.
- Placement: first recent Presentations entry at `#ai-infra-summit-2026`, with "Session details" and "View on LinkedIn" links, and first homepage selection.

### Talk: Intel Spotlight Series at AWS re:Invent

- Display title: **Building Responsive AI Agents with Intel GPU D-series, Xeon 6, and SambaNova RDUs**, transcribed from the visible session slide in the supplied post's photograph.
- Source: https://www.linkedin.com/feed/update/urn:li:ugcPost:7533727698494427136/
- Vasanth's own public recap confirms speaking with Intel at its AWS re:Invent Spotlight Series, on D-Series GPUs, SN50 RDUs, vLLM, disaggregated inference, and agentic workloads.
- Credit: **Speaker**. Year **2026** is visible on the slide. An exact session date is not confirmed and is omitted rather than inferred from the post ID or relative post age.
- The recap mentions a roundtable “tomorrow”; it is not represented as a completed appearance or added as a separate session. No recording is verified or claimed.
- Photograph: `assets/gallery/intel-spotlight-reinvent-2026.jpg` (800 × 1066), optimized from the post's supplied image with metadata removed. It depicts a presenter at an Intel lectern under the session-title slide; identity is grounded in the user's recap, not inferred from a face.
- Placement: second recent Presentations entry (after the December 9 AI Infra Summit panel) and one photo at the start of Gallery, both linked to the original post with “View on LinkedIn.” It is the second homepage selection, linking to the Presentations entry.

### Talk: The AI Conference 2026

- Display title: **Premium Inference for the Agentic AI Era**
- Official session: https://agenda.aiconference.com/?session=10d6a43c-96d6-4e44-94c8-47cac67ccb83
- Official agenda confirms October 1, 2026, 4:00–4:25 p.m. Pacific, Theater 2, AI Builders track, San Francisco. Vasanth Mohan and Jason Goodison (CTO, General Compute) are listed on stage.
- Portfolio credit: **Speaker**; described as a discussion, not a solo talk, hosted interview, or production credit.
- Summary paraphrases the session abstract on inference latency and responsive multi-step agents. No recording or benchmark claim is made.
- Vasanth's public photo recap: https://www.linkedin.com/feed/update/urn:li:activity:7511573090246524928/ — explicitly describes the AI Conference discussion with Jason Goodison and infrastructure from chips to agents.
- Photograph: `assets/gallery/ai-conference-2026.jpg` (800 × 600), optimized from the first photo in the recap's image viewer (1280 × 960); EXIF removed. Visible scene: two attendees beside the branded conference stage. Identities are not inferred from facial appearance.
- Placement: newest Presentations entry and one photograph at the top of Gallery, with “View on LinkedIn” source labeling. Reuses one local asset across both pages; not a video preview or official poster.

### Podcast: Generationship

- Display title: **The Killer App for AI** — episode 60 of Heavybit's Generationship.
- Official episode and transcript: https://www.heavybit.com/library/podcasts/generationship/ep-60-the-killer-app-for-ai-with-vasanth-mohan
- Publisher announcement: https://x.com/heavybit/status/2110402518366736612 — identifies Vasanth Mohan of SambaNova as Rachel Chalmers' guest.
- Release date: October 14, 2026, displayed on the official episode page; not a recording date. The audio filename contains an earlier date and is not used to infer publication.
- Credit: **Podcast guest**. No host or producer credit is implied. The publisher's historical role wording is not adopted as Vasanth's current title.
- Summary scope: the official overview and visible transcript discuss inference latency, coding agents, engineering judgment, and business value versus token/code-volume metrics. No full playback or quantitative productivity claim is made.
- Artwork: `assets/presentations/generationship-2026.jpg` (800 × 800), optimized, metadata-free copy of the official show cover displayed on the episode page: https://cdn.sanity.io/images/50q6fr1p/production/20f1ba4a8726f5453a36db0c061b7373ec74981e-3000x3000.jpg . This is show artwork, not episode-specific portrait photography.
- Placement: newest recent Presentations entry and first homepage selection, replacing the homepage's Code Story slot. Code Story remains on Presentations. Gallery is unchanged. Generic Apple Podcasts and YouTube playlist links are not labeled as episode links.

### Podcast: Disambiguation

- Display title: **The Right Chip for the Right Workload: How Inference Speed Shapes the AI Agentic Era**
- Official recording: https://www.youtube.com/watch?v=YDTazNT1N-E — published by Disambiguation Podcast; the user-supplied Google share URL redirects to this video.
- Public release date: September 30, 2026, verified in the expanded YouTube description and publication metadata; not a recording date.
- Credit: **Podcast guest**; the episode description identifies Vasanth Mohan from SambaNova and Michael Fauscette as host.
- Summary scope: inference speed, purpose-built silicon, disaggregated inference, and enterprise agent infrastructure, based on the publisher's description. Full playback and transcript were not reviewed.
- The publisher's biography includes an unverified education claim and uses “Product Marketing Lead” as a title. Neither is adopted into the portfolio biography; the entry uses the verified guest credit. Performance and deployment claims in the description and artwork are not asserted by the portfolio summary.
- Preview asset: `assets/presentations/disambiguation-2026.jpg` (1280 × 720), optimized from the video metadata thumbnail, https://i.ytimg.com/vi/YDTazNT1N-E/maxresdefault.jpg, with EXIF removed. It is publisher-provided episode artwork, not a gallery photograph or production credit.
- Placement: second in recent Presentations, after the October 1 conference discussion and before September 24 Code Story. Existing homepage selections and Gallery are unchanged.

### Podcast: Code Story

- Display title: **The Enterprise AI Chip War: Rethinking LLM Silicon & Inference**
- Official episode: https://www.codestory.co/episodes/s13-bonus-the-enterprise-ai-chip-war-rethinking-llm-silicon-inference-with-vasanth-mohan-director-of-product-at-sambanova/
- Additional publisher page: https://news.codestory.co/p/the-enterprise-ai-chip-war-rethinking
- Public release date: September 24, 2026, per the official episode page; not a recording date
- Portfolio credit: **Podcast guest**, with Noah Labhart hosting, as stated on the official episode page
- Summary scope: the episode's published notes and transcript discuss agentic workloads, inference latency, disaggregated inference, and infrastructure decisions. The whole audio was not reviewed.
- The publisher's headline calls Vasanth “Director of Product”; the episode body and his verified profile describe developer relations and product marketing. The portfolio omits that conflicting title and uses only the verified guest credit.
- Episode artwork: `assets/presentations/code-story-2026.jpg` (800 × 800), optimized from the official episode's `og:image`: https://media.redcircle.com/images/2026/8/28/17/46df0bb8-fff3-4196-8513-27fd19cb3404_vashant_sq2.jpg . The publisher associates the art with this episode; no person is identified from image appearance.
- Placement: first in recent Presentations and featured in the existing homepage Selected work row.

### Talk: Daytona & SambaNova AI Builders — San Jose

- Official agenda: https://luma.com/ai-builders-san-jose — the September 23, 2026 event in San Jose, hosted by Daytona and SambaNova. It explicitly lists Vasanth Mohan as speaker of **Fast Tokens, More Responsive Agents** at 5:50–6:05 p.m. The agenda's historical job title is not used as a current title on the site.
- Talk summary is paraphrased from the official agenda: prefill on GPUs, fast decoding on RDUs, and orchestration/tool calls on CPUs to reduce agent-loop latency. No recording is claimed.
- LinkedIn posts read individually and linked directly, not inferred from a search-results title:
  - Vasanth's own recap and photos: https://www.linkedin.com/posts/v-mohan_first-sambanova-developer-meetup-since-we-activity-7508716381841063937-zdbg — identifies the first SambaNova developer meetup in the San Jose office and thanks speakers and Daytona, You.com, and WeAreDevelopers.
  - SambaNova's live event photo post: https://www.linkedin.com/posts/sambanova_happening-now-its-a-full-house-at-our-hq-activity-7508713949685669888-YpFU — explicitly names Vasanth, the speakers, and partners at AI Builders in San Jose.
  - Daytona's speaker announcement: https://www.linkedin.com/posts/daytonaio_were-bringing-daytona-ai-builders-to-san-activity-7504289733158760450-tCDL — names Vasanth and SambaNova in the lineup.
  - Daytona's photo recap: https://www.linkedin.com/posts/daytonaio_san-jose-showed-up-last-nights-daytona-activity-7508934575268724736-FFG6 — explicitly calls it the Daytona & SambaNova AI Builders event in San Jose.
  - Abhi Ingle's team recap: https://www.linkedin.com/posts/ingle-abhi_its-alway-exhilarating-to-host-builders-activity-7509051502699794433-q_S7 — adds personal event commentary and quotes the SambaNova post; not represented as a distinct photo set.
- Related attendee/conference posts without specific evidence about Vasanth's session are omitted.
- Preview asset: `assets/presentations/daytona-ai-builders-2026.jpg` (800 × 800), derived from the official Luma page's square event cover at https://images.lumacdn.com/cdn-cgi/image/format=auto,fit=cover,dpr=1,background=white,quality=75,width=800,height=800/uploads/cd/b87ac315-a74c-41d0-8631-94b0d35f55a7.png . The source image was viewed on the event page and saved as an optimized local JPEG without metadata after Vasanth requested the image. It is linked to the event agenda and is not treated as a photograph of the speaker or a talk recording.
- Placement: second in recent Presentations, after September 24 Code Story and before September 18 What's Up with Tech?.

### Podcast: What's Up with Tech?

- Title: **How Enterprise AI Agents Break Budgets And How To Fix It**
- Source: https://www.youtube.com/watch?v=7vLJW37wEQ8
- Show: **What's Up with Tech?**; published on Evan Kirstel's YouTube channel
- Public release date: September 18, 2026, confirmed by the expanded description and YouTube publication metadata; this is not a claim about the recording date
- Portfolio credit: **Podcast guest**; the episode description explicitly identifies Vasanth Mohan from SambaNova
- Summary scope: enterprise AI-agent costs, inference hardware, and disaggregated inference, based on the publisher's episode description; no transcript or full-playback review is claimed
- Preview asset: `assets/presentations/whats-up-with-tech-2026.jpg` (1280 × 720)
- Image source: the official episode's YouTube `og:image`; stored as an optimized local JPEG with EXIF metadata removed rather than publishing the source URL's query parameters
- The preview is publisher-provided episode artwork, not a claim that the illustrated person is Vasanth
- Placement: second in recent Presentations; previously featured in the homepage Selected work row
- Additional episode destinations, not host or guest profile pages:
  - LinkedIn: https://www.linkedin.com/feed/update/urn:li:activity:7506750675796733952/ — Evan Kirstel's original post names Vasanth and embeds the exact episode title. The post body was verified in the publisher's activity feed; direct navigation redirects to the matching LinkedIn event theater. Full playback was not verified.
  - X / Twitter: https://x.com/EvanKirstel/status/2100984986874888450 — the publisher's September 18, 2026 post carries the exact episode title and tags SambaNova.
  - Audio: https://www.buzzsprout.com/2228835/episodes/19826653-how-enterprise-ai-agents-break-budgets-and-how-to-fix-it — official episode page with the same title, release date, guest description, and a 28:19 audio player.
- Explicit YouTube, LinkedIn, X / Twitter, and Listen actions sit under this episode's description. Personal profile links elsewhere on the site are unchanged.

### Podcast: So What About AI Agents

- Display title: **Why AI Is About to Get MUCH Faster**
- Recording: https://www.youtube.com/watch?v=zrAEfTV6B5U — published by **So What About AI Agents by Docsie**; video title includes Vasanth Mohan and SambaNova
- Official episode links: https://open.spotify.com/episode/5SpsC92AbQtAvqbDaW5i5I and https://podcasts.apple.com/us/podcast/why-ai-is-about-to-get-much-faster-vasanth-mohan-sambanova/id1782807907?i=1000789825071 . These are the matching episode pages, not show homepages.
- Public release date: September 15, 2026, per YouTube publication metadata and Apple Podcasts (not a recording date)
- Credit: **Podcast guest**; Apple’s episode description identifies Philippe Trounev as the interviewer and Vasanth Mohan of SambaNova as the guest. The host surname is spelled **Trounev** by the publisher.
- Summary scope: agentic-workflow latency, inference speed, prefill and decode, and hardware tradeoffs. No transcript/full-playback review or hardware performance claim is made in the displayed summary.
- Preview asset: `assets/presentations/so-what-about-ai-agents-2026.jpg` (1280 × 720), optimized from the official video `og:image` at https://i.ytimg.com/vi/zrAEfTV6B5U/maxresdefault.jpg with metadata removed. The artwork is linked as a video preview, not reused as a gallery photograph or proof of production credit.
- Placement: third in recent Presentations, below the September 24 Code Story and September 18 What's Up with Tech? appearances.

### Recorded talk: AI By the Bay

- Display title: **Beyond GPUs: Why AI Agents Need New Hardware**
- Source: https://www.youtube.com/watch?v=7klpNFoI6Cs
- Exact source title: **Beyond GPUs: Why AI Agents Need a Need New Hardware | Vasanth Mohan, AI By the Bay 2025**
- Display cleanup: the duplicated “a Need” in the source metadata is corrected without changing the meaning
- Event/year shown in source title: AI By the Bay, 2025
- Portfolio credit: **Speaker**
- Preview: https://i.ytimg.com/vi/7klpNFoI6Cs/maxresdefault.jpg
- Omitted because not verified: exact event date, upload date, duration, production credit

### Recorded talk: Hacking Agents

- Display title: **Why Agentic AI Needs Faster Inference**
- Source: https://www.youtube.com/watch?v=ekB2HKu8__M
- Exact source title: **Why Agentic AI Needs Faster Inference | Vasanth Mohan, SambaNova**
- Event context in public description: Hacking Agents
- Portfolio credit: **Speaker**
- Preview: https://i.ytimg.com/vi/ekB2HKu8__M/maxresdefault.jpg
- Omitted because not verified: event date, upload date, duration, production credit

## Selected earlier work

Earlier work stays below the recent selections and carries its original date. The Presentations page includes talks, podcast appearances, and panels at the existing `talks.html` URL; its format is not limited to AI. Do not list upcoming appearances until their public details are confirmed.

### AWE USA panel

- Display title: **5G Edge Compute: Essential Infrastructure to Scale AR & VR**
- Source: https://www.awexr.com/usa-2021/agenda/2443-5g-edge-compute-essential-infrastructure-to-scale-
- Speaker cross-check: https://www.awexr.com/usa-2021/speaker/2796-vasanth-mohan
- Event date: November 11, 2021, on the official AWE USA 2021 agenda
- Credit: **Panelist**; the description explicitly identifies a panel and lists Vasanth Mohan of MobiledgeX
- Session-information link remains attached to the title and details action
- Official recording: https://www.youtube.com/watch?v=CXUXfpjjcPQ
- Recording publisher: **AWE XR**; exact video title matches the official session, with publication metadata dated December 29, 2021 (not the event date)
- Preview asset: `assets/presentations/awe-2021.jpg` (1280 × 720)
- Image source: the official recording’s YouTube preview, https://i.ytimg.com/vi/CXUXfpjjcPQ/maxresdefault.jpg
- Use: a linked video thumbnail, not a gallery photo or a claim that the person pictured is Vasanth; no production credit is inferred

### EnterVR podcast

- Display title: **Exploring the Current Landscape of the Metaverse**
- Exact episode title: **Exploring the current landscape of the metaverse with Vasanth Mohan from Fused VR**
- Source: https://www.iheart.com/podcast/256-entervr-30992177/episode/exploring-the-current-landscape-of-the-metaverse-with-vasanth-mohan-from-fused-vr-54189932
- Public release date: December 17, 2019
- Credit: **Podcast guest**; episode notes name Vasanth and describe a conversation about VR adoption, headsets, and the metaverse
- iHeart labels the episode explicit; no claim is made that it is a recent appearance or that audio playback was tested
- Preview asset: `assets/presentations/entervr-2019.jpg` (328 × 328)
- Image source: the episode artwork advertised in the iHeart page’s image `srcset`, https://i.iheart.com/v3/catalog/episode/54189932?ops=ratio%281%2C1%29%2Cscale%28328%2C0%29&cacheable=true
- Use: original episode artwork showing an illustrated island house, not an event photograph or a portrait; the square artwork is displayed without cropping
- Both added presentation previews are optimized local JPEGs with EXIF metadata removed, avoiding dependencies on temporary image URLs

### AR/VR book

- Title: **Creating Augmented and Virtual Realities**
- Publisher source: https://www.oreilly.com/library/view/creating-augmented-and/9781492044185/cover.html
- Date: April 2019
- Public publisher byline: Erin Pangilinan, Steve Lukas, Vasanth Mohan
- Display attribution: “With Erin Pangilinan and Steve Lukas”; no sole-authorship or unverified chapter-credit claim
- Only the public publisher listing and contents preview were inspected, not subscription-only book content

### FusedVR developer education

- Tutorial: **Implementing VR Scene Transitions**
- Source: https://medium.com/fusedvr/implementing-vr-scene-transitions-c27861a9ac77
- Byline: Vasanth Mohan; published June 8, 2017
- Credit: **Author**; historical Unity/SteamVR tutorial, not current-version API guidance
- Video archive: https://www.youtube.com/c/FusedVR
- The tutorial's publication description links this channel; the channel's public description identifies Fuseman as Vasanth Mohan
- The archive link is a collection, not a claim that every video is a conference presentation

## Published photographs

The local photographs below are selected from Vasanth Mohan’s own public LinkedIn presence and are included in this portfolio at the owner’s request. Event captions avoid unverified speaking roles and exact dates; the Intel Spotlight speaking credit is supported by Vasanth's own session recap.

The selected images were visually checked against their source posts. The portrait is 800 × 800; ten event photos are 800 × 600, the Daytona and Step SF photos are 800 × 533, the AI Agents meetup photo is 800 × 534, and the Intel Spotlight photo is 800 × 1066. Optimized local JPEGs retain no EXIF/location metadata and do not depend on expiring LinkedIn CDN URLs. Announcement screenshots, benchmark graphics, and photographs from other people’s reposts were not selected. The fourteen-image gallery keeps recent selections first and follows with earlier event highlights; all images load lazily. Every gallery source link uses the same concise label, “View on LinkedIn.”

### Daytona & SambaNova AI Builders — San Jose

- Asset: `assets/gallery/daytona-ai-builders-talk.jpg` (800 × 533)
- Source and public-use request: Vasanth's own photo recap at https://www.linkedin.com/posts/v-mohan_first-sambanova-developer-meetup-since-we-activity-7508716381841063937-zdbg ; Vasanth requested one event photo for his public gallery. The source link is labeled simply “View on LinkedIn.”
- Visible scene: a presenter with a microphone beside an inference slide and Daytona banner (first image). The gallery does not infer the presenter's identity or a separate speaking credit from the photograph.
- The source image was opened at 1280 × 853 and saved as an optimized, metadata-free local JPEG. The official event poster remains a Presentations preview, not a gallery photograph.

### Portrait

- Asset: `assets/vasanth-mohan-portrait-v3.jpg`
- Context: photograph supplied by Vasanth with an explicit request to use it as the site's main profile image.
- Visible scene: outdoor portrait in a SambaNova cap beside rocks, foliage, and a stream.
- Treatment: revised square head-and-shoulders crop with the subject shifted right within the frame, following the corrected framing request, and the background camera excluded by cropping (not retouching); cap retained. Optimized to 800 × 800 with EXIF/location metadata removed. Used on Home and About. The original attachment stays outside the public repository.
- Source: directly supplied by Vasanth for public portfolio use; replaces the previous LinkedIn portrait.

### Share card

- Asset: `assets/vasanth-mohan-share-card.jpg` (1200 × 630), used as every page's `og:image` and `twitter:image` (`summary_large_image`) at its absolute `https://www.vasanthmohan.com/assets/` URL.
- Built from the portrait above on the site's cream background with ink serif type reading "Vasanth Mohan — Selected Work," the section names, and the domain. No other imagery, logos, or claims are added. Regenerate it if the portrait changes.

### RAISE Summit, Paris

- Asset: `assets/gallery/raise-summit.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7480532691969536000/
- Caption scope: attendance and conversations at RAISE Summit in Paris; no speaker role stated
- Visible scene: visitors at the SambaNova exhibition booth (third image in the source post)

### AI Infra Summit

- Asset: `assets/gallery/ai-infra-summit.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7456100760976789504/
- Caption scope: event attendance; no role or date inferred
- Visible scene: two speakers in conversation on a lounge-style stage (first image in the source post)

### Developer gatherings around GTC

- Asset: `assets/gallery/gtc-community.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7440461672286240768/
- Caption scope: developer community gatherings around GTC; not presented as an official GTC main-stage talk
- Visible scene: attendees talking in a crowded event venue (first image in the source post)

### SambaHouse, Germany

- Asset: `assets/gallery/sambahouse-germany.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7426775333942566912/
- Caption scope: the post describes a SambaHouse event with INFERCOM and European partners in Germany, discussing sovereign AI
- Visible scene: five attendees posing in a wood-paneled room (first image in the source post)

### CrewAI Signals

- Asset: `assets/gallery/crewai-signals.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7397782776374202369/
- Caption scope: attendance and conversations with teams building production agents at CrewAI’s Signals event; no speaker role claimed
- Visible scene: a group beside the event sign (first image in the source post)

### Step SF

- Asset: `assets/gallery/step-sf.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7365762381819400194/
- Caption scope: the post describes a discussion about foundation models, inference, and enterprise-scale applications
- Visible scene: a seated panelist speaking into a handheld microphone (third image in the source post); no identity is inferred from facial appearance
- The local asset preserves the source’s 800 × 533 dimensions; the gallery uses its existing centered 4:3 presentation

### LlamaCon

- Asset: `assets/gallery/llamacon.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7323033654866169856/
- Caption scope: attendance with the SambaNova team as LlamaCon begins; no speaking role claimed
- Visible scene: three attendees taking a selfie in front of the stage and audience (first image in the source post)

### AI Agents meetup

- Asset: `assets/gallery/ai-agents-meetup.jpg` (800 × 534), optimized from the first photograph in Vasanth's own public post and saved without EXIF metadata
- Source post: https://www.linkedin.com/posts/v-mohan_incredible-ai-agents-meetup-in-our-office-activity-7308894743264997377-0MsG
- Caption scope: an office meetup with presentations and demos about agents, inference, trust and security; no specific speaking role or location is inferred
- Visible scene: five attendees standing together in front of blue event screens; identities are not inferred from appearance
- Included at Vasanth's request to showcase earlier SambaNova events from his LinkedIn history

### HackUTD

- Asset: `assets/gallery/hackutd.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7264755844301352960/
- Caption scope: exploring projects built with SambaNova at the UTD hackathon; no audience counts or awards are claimed in the gallery
- Visible scene: developers gathered around a laptop and hardware project (fourth image in the source post)

### AI Agents Builders & Founders meetup

- Asset: `assets/gallery/builders-founders-meetup.jpg` (800 × 600), optimized from the first photograph in Vasanth's own public post and saved without EXIF metadata
- Source post: https://www.linkedin.com/posts/v-mohan_we-just-kicked-off-our-first-ai-agents-builders-activity-7262539734206296065-CPEF
- Caption scope: Vasanth describes an early Builders and Founders gathering for companies building AI applications; no attendee identities or performance numbers inferred
- Visible scene: three people taking a selfie at an indoor meetup; identities are not inferred from appearance
- Included at Vasanth's request to showcase earlier SambaNova events from his LinkedIn history

### Austin developer meetup

- Asset: `assets/gallery/austin-meetup.jpg`
- Source post: https://www.linkedin.com/feed/update/urn:li:activity:7247411762680004610/
- Caption scope: the post describes the first local developer meetup in Austin and agent demos
- Visible scene: attendees seated on sofas listening to a speaker (second image in the source post)

## Material not yet published

Keep the following documentation-only until exact public evidence is available:

- production credits with exact role and linked asset
- additional social profiles
- additional archive material, including any GTC appearance, until exact event and session details are verified

Do not fill these gaps with stock photography, inferred credits, estimated dates, or generic event records.

## Adding an item

Before publishing, record:

1. exact public title and canonical URL
2. Vasanth’s precise role: author, speaker, panelist, host, interviewer, producer, or another confirmed credit
3. public date only when verified by the source body or first-party event material
4. image source and permission or license
5. a concise description that does not import unsupported performance, audience, award, or achievement claims

For videos, use the platform’s official preview only as a linked video thumbnail. Do not treat it as a gallery photograph or evidence of a production credit.

For gallery images, add optimized originals under `assets/gallery/`, write useful alt text, and include a short caption and source/permission note here.

## Editing conventions

- keep the type and spacing restrained, with separate pages rather than an all-in-one scrolling presentation
- bump the shared stylesheet query version across all five pages when changing CSS, and update the matching static check, so returning visitors do not keep stale styles
- newest verified work appears first
- recent work remains in the main sequence; older highlights move to a clearly labeled archive
- visible link text should describe the destination
- external links open in a new tab and include `rel="noopener noreferrer"`
- every copy change should preserve valid heading order and plain-language link labels
- run `python3 tests/check_navigation.py`, `python3 tests/check_static.py`, `node --check script.js`, and `node tests/check_copy.js` after edits
