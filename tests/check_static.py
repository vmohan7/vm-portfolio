#!/usr/bin/env python3
"""Dependency-free structure, content, and provenance checks for the portfolio."""

from __future__ import annotations

from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGE_NAMES = ("index.html", "writing.html", "talks.html", "gallery.html", "about.html")
CSS_PATH = ROOT / "styles.css"
JS_PATH = ROOT / "script.js"
EXPECTED_IMAGES = {
    "index.html": ["assets/vasanth-mohan-portrait-v3.jpg", "assets/gallery/intel-spotlight-reinvent-2026.jpg", "assets/presentations/generationship-2026.jpg", "assets/gallery/ai-conference-2026.jpg"],
    "writing.html": ["assets/writing/air-cooled-token-factory-2026.jpg", "assets/writing/disaggregated-inference-demo-2026.jpg"],
    "talks.html": [
        "assets/gallery/intel-spotlight-reinvent-2026.jpg",
        "assets/presentations/generationship-2026.jpg",
        "assets/gallery/ai-conference-2026.jpg",
        "assets/presentations/disambiguation-2026.jpg",
        "assets/presentations/code-story-2026.jpg",
        "assets/presentations/daytona-ai-builders-2026.jpg",
        "assets/presentations/whats-up-with-tech-2026.jpg",
        "assets/presentations/so-what-about-ai-agents-2026.jpg",
        "https://i.ytimg.com/vi/7klpNFoI6Cs/maxresdefault.jpg",
        "https://i.ytimg.com/vi/ekB2HKu8__M/maxresdefault.jpg",
        "assets/presentations/awe-2021.jpg",
        "assets/presentations/entervr-2019.jpg",
    ],
    "gallery.html": [
        "assets/gallery/intel-spotlight-reinvent-2026.jpg",
        "assets/gallery/ai-conference-2026.jpg",
        "assets/gallery/daytona-ai-builders-talk.jpg",
        "assets/gallery/raise-summit.jpg",
        "assets/gallery/ai-infra-summit.jpg",
        "assets/gallery/gtc-community.jpg",
        "assets/gallery/sambahouse-germany.jpg",
        "assets/gallery/crewai-signals.jpg",
        "assets/gallery/step-sf.jpg",
        "assets/gallery/llamacon.jpg",
        "assets/gallery/ai-agents-meetup.jpg",
        "assets/gallery/hackutd.jpg",
        "assets/gallery/builders-founders-meetup.jpg",
        "assets/gallery/austin-meetup.jpg",
    ],
    "about.html": ["assets/vasanth-mohan-portrait-v3.jpg"],
}
EXPECTED_DECLARED_DIMENSIONS = {
    "assets/writing/air-cooled-token-factory-2026.jpg": ("1200", "630"),
    "assets/writing/disaggregated-inference-demo-2026.jpg": ("1200", "630"),
    "assets/gallery/intel-spotlight-reinvent-2026.jpg": ("800", "1066"),
    "assets/presentations/disambiguation-2026.jpg": ("1280", "720"),
    "assets/gallery/ai-conference-2026.jpg": ("800", "600"),
    "assets/vasanth-mohan-portrait-v3.jpg": ("800", "800"),
    "assets/presentations/code-story-2026.jpg": ("800", "800"),
    "assets/presentations/daytona-ai-builders-2026.jpg": ("800", "800"),
    "assets/presentations/so-what-about-ai-agents-2026.jpg": ("1280", "720"),
    "assets/presentations/whats-up-with-tech-2026.jpg": ("1280", "720"),
    "assets/presentations/awe-2021.jpg": ("1280", "720"),
    "assets/presentations/entervr-2019.jpg": ("328", "328"),
    "assets/gallery/daytona-ai-builders-talk.jpg": ("800", "533"),
    "assets/gallery/raise-summit.jpg": ("800", "600"),
    "assets/gallery/ai-infra-summit.jpg": ("800", "600"),
    "assets/gallery/gtc-community.jpg": ("800", "600"),
    "assets/gallery/sambahouse-germany.jpg": ("800", "600"),
    "assets/gallery/crewai-signals.jpg": ("800", "600"),
    "assets/gallery/step-sf.jpg": ("800", "533"),
    "assets/gallery/llamacon.jpg": ("800", "600"),
    "assets/gallery/ai-agents-meetup.jpg": ("800", "534"),
    "assets/gallery/hackutd.jpg": ("800", "600"),
    "assets/gallery/builders-founders-meetup.jpg": ("800", "600"),
    "assets/gallery/austin-meetup.jpg": ("800", "600"),
}
ADDITIONAL_GALLERY_SOURCES = {
    "sambahouse-germany": "7426775333942566912",
    "crewai-signals": "7397782776374202369",
    "step-sf": "7365762381819400194",
    "llamacon": "7323033654866169856",
    "hackutd": "7264755844301352960",
    "austin-meetup": "7247411762680004610",
}
REQUIRED_SOURCES = {
    "https://www.youtube.com/watch?v=YDTazNT1N-E",
    "https://agenda.aiconference.com/?session=10d6a43c-96d6-4e44-94c8-47cac67ccb83",
    "https://www.linkedin.com/feed/update/urn:li:activity:7511573090246524928/",
    "https://luma.com/ai-builders-san-jose",
    "https://www.linkedin.com/posts/v-mohan_first-sambanova-developer-meetup-since-we-activity-7508716381841063937-zdbg",
    "https://www.linkedin.com/posts/sambanova_happening-now-its-a-full-house-at-our-hq-activity-7508713949685669888-YpFU",
    "https://www.linkedin.com/posts/daytonaio_were-bringing-daytona-ai-builders-to-san-activity-7504289733158760450-tCDL",
    "https://www.linkedin.com/posts/daytonaio_san-jose-showed-up-last-nights-daytona-activity-7508934575268724736-FFG6",
    "https://www.linkedin.com/posts/ingle-abhi_its-alway-exhilarating-to-host-builders-activity-7509051502699794433-q_S7",
    "https://www.youtube.com/watch?v=zrAEfTV6B5U",
    "https://open.spotify.com/episode/5SpsC92AbQtAvqbDaW5i5I",
    "https://podcasts.apple.com/us/podcast/why-ai-is-about-to-get-much-faster-vasanth-mohan-sambanova/id1782807907?i=1000789825071",
    "https://www.codestory.co/episodes/s13-bonus-the-enterprise-ai-chip-war-rethinking-llm-silicon-inference-with-vasanth-mohan-director-of-product-at-sambanova/",
    "https://www.linkedin.com/feed/update/urn:li:activity:7506750675796733952/",
    "https://x.com/EvanKirstel/status/2100984986874888450",
    "https://www.buzzsprout.com/2228835/episodes/19826653-how-enterprise-ai-agents-break-budgets-and-how-to-fix-it",
    "https://www.youtube.com/watch?v=7vLJW37wEQ8",
    "https://sambanova.ai/blog/first-disaggregated-inference-demo-for-ai-agents-live",
    "https://www.youtube.com/watch?v=7klpNFoI6Cs",
    "https://www.youtube.com/watch?v=ekB2HKu8__M",
    "https://www.youtube.com/watch?v=CXUXfpjjcPQ",
    "https://www.linkedin.com/in/v-mohan",
    "https://github.com/vmohan7",
    "https://www.linkedin.com/feed/update/urn:li:activity:7480532691969536000/",
    "https://www.linkedin.com/feed/update/urn:li:activity:7456100760976789504/",
    "https://www.linkedin.com/feed/update/urn:li:activity:7440461672286240768/",
    "https://www.awexr.com/usa-2021/agenda/2443-5g-edge-compute-essential-infrastructure-to-scale-",
    "https://www.iheart.com/podcast/256-entervr-30992177/episode/exploring-the-current-landscape-of-the-metaverse-with-vasanth-mohan-from-fused-vr-54189932",
    "https://www.oreilly.com/library/view/creating-augmented-and/9781492044185/cover.html",
    "https://medium.com/fusedvr/implementing-vr-scene-transitions-c27861a9ac77",
    "https://www.youtube.com/c/FusedVR",
}
VOID_ELEMENTS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
REQUIRED_SOURCES.update(
    f"https://www.linkedin.com/feed/update/urn:li:activity:{activity}/"
    for activity in ADDITIONAL_GALLERY_SOURCES.values()
)


class PortfolioParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicate_ids: set[str] = set()
        self.hrefs: list[tuple[str, dict[str, str]]] = []
        self.images: list[dict[str, str]] = []
        self.heading_levels: list[int] = []
        self.scripts: list[dict[str, str]] = []
        self.link_elements: list[dict[str, str]] = []
        self.copy_targets: list[str] = []
        self.live_regions: list[dict[str, str]] = []
        self.bio_h3_count = 0
        self.stack: list[tuple[str, set[str]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        classes = set(data.get("class", "").split())
        element_id = data.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.add(element_id)
            self.ids.add(element_id)
        if tag == "a":
            self.hrefs.append((data.get("href", ""), data))
        elif tag == "img":
            self.images.append(data)
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.heading_levels.append(int(tag[1]))
            if tag == "h3" and any("bio-block" in ancestor_classes for _, ancestor_classes in self.stack):
                self.bio_h3_count += 1
        elif tag == "script":
            self.scripts.append(data)
        elif tag == "link":
            self.link_elements.append(data)
        if data.get("data-copy-target"):
            self.copy_targets.append(data["data-copy-target"])
        if data.get("role") == "status":
            self.live_regions.append(data)
        if tag not in VOID_ELEMENTS:
            self.stack.append((tag, classes))

    def handle_endtag(self, tag: str) -> None:
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                return


class Checks:
    def __init__(self) -> None:
        self.total = 0
        self.failures: list[str] = []

    def check(self, condition: bool, message: str) -> None:
        self.total += 1
        if condition:
            print(f"PASS  {message}")
        else:
            print(f"FAIL  {message}")
            self.failures.append(message)


def is_external(reference: str) -> bool:
    return reference.startswith(("http://", "https://", "mailto:", "tel:"))


def resolve_local(reference: str, source_path: Path) -> Path | None:
    clean = reference.split("#", 1)[0].split("?", 1)[0]
    if not clean:
        return source_path
    if clean.startswith("/"):
        return None
    target = (source_path.parent / clean).resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        return None
    return target


def main() -> int:
    checks = Checks()
    page_paths = {name: ROOT / name for name in PAGE_NAMES}
    required = [
        *page_paths.values(),
        CSS_PATH,
        JS_PATH,
        ROOT / "README.md",
        ROOT / "CONTENT.md",
        ROOT / ".nojekyll",
        ROOT / "assets/favicon.svg",
        ROOT / "tests/check_navigation.py",
        ROOT / "tests/check_copy.js",
    ]
    checks.check(all(path.is_file() for path in required), "all five pages and required public files exist")

    html_by_page = {name: path.read_text(encoding="utf-8") for name, path in page_paths.items()}
    parsers: dict[str, PortfolioParser] = {}
    for name, markup in html_by_page.items():
        parser = PortfolioParser()
        parser.feed(markup)
        parser.close()
        parsers[name] = parser

    checks.check(all(not parser.duplicate_ids for parser in parsers.values()), "HTML ids are unique within every page")
    checks.check(
        all(parser.heading_levels and parser.heading_levels[0] == 1 and parser.heading_levels.count(1) == 1 for parser in parsers.values()),
        "every page starts its outline with exactly one h1",
    )
    checks.check(
        all(all(next_level - level <= 1 for level, next_level in zip(parser.heading_levels, parser.heading_levels[1:])) for parser in parsers.values()),
        "heading levels do not skip downward on any page",
    )

    unresolved_fragments: list[str] = []
    missing_local_refs: list[str] = []
    for name, parser in parsers.items():
        source_path = page_paths[name]
        refs = [href for href, _ in parser.hrefs]
        refs.extend(data.get("src", "") for data in parser.images)
        refs.extend(data.get("src", "") for data in parser.scripts if data.get("src"))
        refs.extend(data.get("href", "") for data in parser.link_elements if data.get("href"))
        for reference in refs:
            if not reference or is_external(reference):
                continue
            target = resolve_local(reference, source_path)
            if target is None or not target.is_file():
                missing_local_refs.append(f"{name}: {reference}")

        for href, _ in parser.hrefs:
            if is_external(href) or "#" not in href:
                continue
            path_part, fragment = href.split("#", 1)
            if not fragment:
                continue
            target = resolve_local(path_part, source_path)
            target_name = target.name if target else ""
            if target_name not in parsers or fragment not in parsers[target_name].ids:
                unresolved_fragments.append(f"{name}: {href}")

    checks.check(not missing_local_refs, "all local page, stylesheet, script, icon, and image references resolve")
    checks.check(not unresolved_fragments, "same-page and cross-page fragments resolve")
    checks.check(
        all(
            [data.get("href", "") for data in parser.link_elements if "stylesheet" in data.get("rel", "").split()] == ["styles.css?v=9"]
            for parser in parsers.values()
        ),
        "all five pages use the versioned shared stylesheet",
    )
    canonical_domain = "https://www.vasanthmohan.com/"
    checks.check(
        (ROOT / "CNAME").read_text(encoding="utf-8").strip() == "www.vasanthmohan.com"
        and all(
            f'<link rel="canonical" href="{canonical_domain}{"" if name == "index.html" else name}">' in html
            and f'<meta property="og:url" content="{canonical_domain}{"" if name == "index.html" else name}">' in html
            and "vmohan7.github.io/vm-portfolio" not in html
            for name, html in html_by_page.items()
        )
        and f'"url": "{canonical_domain}"' in html_by_page["index.html"],
        "canonical, sharing, and Person URLs use the live www domain on every page",
    )
    share_card = canonical_domain + "assets/vasanth-mohan-share-card.jpg"
    meta_values = {
        name: dict(re.findall(r'<meta (?:property|name)="((?:og|twitter):[^"]+)" content="([^"]*)">', html))
        for name, html in html_by_page.items()
    }
    descriptions = {
        name: re.search(r'<meta name="description" content="([^"]+)">', html)
        for name, html in html_by_page.items()
    }
    checks.check(
        all(
            meta.get("og:image") == share_card and meta.get("twitter:image") == share_card
            and meta.get("og:image:width") == "1200" and meta.get("og:image:height") == "630"
            and meta.get("twitter:card") == "summary_large_image"
            and meta.get("og:title") and meta.get("twitter:title") == meta.get("og:title")
            and meta.get("og:description") and meta.get("twitter:description") == meta.get("og:description")
            and len(meta.get("og:image:alt", "")) >= 12
            and html_by_page[name].count('name="twitter:card"') == 1
            for name, meta in meta_values.items()
        )
        and len({meta.get("og:title") for meta in meta_values.values()}) == len(PAGE_NAMES)
        and len({meta.get("og:description") for meta in meta_values.values()}) == len(PAGE_NAMES)
        and all(descriptions.values())
        and len({match.group(1) for match in descriptions.values() if match}) == len(PAGE_NAMES),
        "every page has distinct titles and descriptions plus a large share card for Open Graph and X",
    )
    card_path = ROOT / "assets/vasanth-mohan-share-card.jpg"
    card_bytes = card_path.read_bytes() if card_path.is_file() else b""
    sof = re.search(rb"\xff[\xc0\xc2]..\x08(..)(..)", card_bytes, re.DOTALL)
    checks.check(
        card_bytes.startswith(b"\xff\xd8\xff") and 1024 < len(card_bytes) < 300_000
        and bool(sof) and (int.from_bytes(sof.group(2), "big"), int.from_bytes(sof.group(1), "big")) == (1200, 630),
        "the share card is a 1200x630 JPEG under 300 KB",
    )

    external_links = [data for parser in parsers.values() for href, data in parser.hrefs if href.startswith(("http://", "https://"))]
    checks.check(
        all(data.get("target") == "_blank" and {"noopener", "noreferrer"}.issubset(set(data.get("rel", "").split())) for data in external_links),
        "external content links use safe new-tab attributes",
    )

    actual_images = {name: [data.get("src", "") for data in parser.images] for name, parser in parsers.items()}
    checks.check(actual_images == EXPECTED_IMAGES, "images match the source-backed per-page inventory")
    recent_presentations = re.findall(r'<article class="talk-entry"[^>]*>.*?</article>', html_by_page["talks.html"], re.DOTALL)
    checks.check(
        all(v in recent_presentations[0] for v in (
            'id="ai-infra-summit-2026"', 'Moderator', 'AI Infra Summit 6', 'datetime="2026-12-09"',
            'The Agent-Ready Data Center: Latency, Power, and the Cost to Serve',
            'Raja Koduri of OXMIQ', 'Emilio Andere of Wafer', 'Alan Butler of SF Compute',
            'href="https://www.aiinfra.live/"',
            'href="https://www.linkedin.com/posts/thomaseugene_aiinfrastructure-agents-semiconductors-activity-7537033886531325952-PWNf"',
            'class="panel-mark" aria-hidden="true"',
        )) and '<img' not in recent_presentations[0] and 'Watch' not in recent_presentations[0],
        "AI Infra Summit panel leads Presentations with official title, date, moderator credit, and no third-party photo or recording claim",
    )
    checks.check(
        all(v in recent_presentations[1] for v in (
            'id="intel-spotlight-reinvent-2026"', 'Speaker', 'Intel Spotlight Series at AWS re:Invent',
            'Building Responsive AI Agents with Intel GPU D-series, Xeon 6, and SambaNova RDUs',
            'https://www.linkedin.com/feed/update/urn:li:ugcPost:7533727698494427136/',
            'src="assets/gallery/intel-spotlight-reinvent-2026.jpg"', 'vLLM',
        )) and 'Watch' not in recent_presentations[1] and 'datetime=' not in recent_presentations[1],
        "Intel Spotlight speaking session follows the panel with slide title, source photo, and no invented exact date or recording",
    )
    checks.check(
        all(v in recent_presentations[2] for v in (
            'id="generationship-2026"', 'The Killer App for AI', 'Rachel Chalmers',
            'Podcast guest', 'datetime="2026-10-14"',
            'https://www.heavybit.com/library/podcasts/generationship/ep-60-the-killer-app-for-ai-with-vasanth-mohan',
            'https://x.com/heavybit/status/2110402518366736612',
            'src="assets/presentations/generationship-2026.jpg"',
        )) and 'playlist?' not in recent_presentations[2],
        "Generationship leads Presentations with verified guest credit, date, show cover and episode-specific sources",
    )
    token_factory_url = "https://sambanova.ai/blog/the-air-cooled-token-factory-intel-gpu-d-series-sambarack-sn50"
    checks.check(
        all(v in html_by_page["writing.html"] for v in (
            'id="air-cooled-token-factory"', token_factory_url,
            'The Air-Cooled Token Factory: Intel GPU D-Series + SambaRack SN50',
            'Written by Vasanth Mohan on behalf of SambaNova', 'SambaNova &amp; Intel',
            'datetime="2026-11-15"',
        ))
        and html_by_page["writing.html"].index(token_factory_url) < html_by_page["writing.html"].index('https://sambanova.ai/blog/first-disaggregated-inference-demo-for-ai-agents-live')
        and 'href="writing.html#air-cooled-token-factory"' in html_by_page["index.html"]
        and 'Intel partnership' in html_by_page["index.html"],
        "new SambaNova writing preserves corporate authorship context, Intel partnership, verified date and homepage detail link",
    )
    conference_source = "https://www.linkedin.com/feed/update/urn:li:activity:7511573090246524928/"
    checks.check(
        all(value in recent_presentations[3] for value in (
            'id="ai-conference-2026"', 'Premium Inference for the Agentic AI Era',
            'Speaker', 'Jason Goodison', 'datetime="2026-10-01"',
            'https://agenda.aiconference.com/?session=10d6a43c-96d6-4e44-94c8-47cac67ccb83',
            conference_source, 'src="assets/gallery/ai-conference-2026.jpg"',
            'View on LinkedIn',
        )) and 'Watch' not in recent_presentations[3],
        "the October 1 conference discussion leads Presentations with official details and a sourced photo, not a recording claim",
    )
    code_story = "The Enterprise AI Chip War: Rethinking LLM Silicon &amp; Inference"
    checks.check(
        all(value in recent_presentations[4] for value in (
            'id="disambiguation-2026"', 'The Right Chip for the Right Workload: How Inference Speed Shapes the AI Agentic Era',
            'href="https://www.youtube.com/watch?v=YDTazNT1N-E"', 'Michael Fauscette',
            'Podcast guest', 'Disambiguation Podcast', 'datetime="2026-09-30"',
            'src="assets/presentations/disambiguation-2026.jpg"', 'loading="lazy"',
        )) and 'Stanford' not in recent_presentations[4],
        "Disambiguation follows the conference with verified episode title, date, guest credit and artwork",
    )
    code_story_url = "https://www.codestory.co/episodes/s13-bonus-the-enterprise-ai-chip-war-rethinking-llm-silicon-inference-with-vasanth-mohan-director-of-product-at-sambanova/"
    checks.check(
        len(recent_presentations) == 11 and all(value in recent_presentations[5] for value in (
            'id="code-story-2026"', f'href="{code_story_url}"',
            'src="assets/presentations/code-story-2026.jpg"',
            'loading="lazy"', 'Podcast guest', 'Code Story',
            'datetime="2026-09-24"', code_story,
        )),
        "the verified Code Story podcast follows the newest conference discussion",
    )
    daytona = recent_presentations[6] if len(recent_presentations) > 3 else ""
    checks.check(
        all(value in daytona for value in (
            'id="daytona-ai-builders-2026"', 'Speaker', 'Daytona &amp; SambaNova AI Builders',
            'Fast Tokens, More Responsive Agents', 'datetime="2026-09-23"',
            'href="https://luma.com/ai-builders-san-jose"',
            'class="video-preview event-artwork"',
            'src="assets/presentations/daytona-ai-builders-2026.jpg"',
            'width="800" height="800"', 'loading="lazy"',
        )),
        "the official Daytona agenda grounds the talk, date, and linked event-cover image",
    )
    event_links_group = re.search(
        r'<div class="profile-links" role="group" aria-label="LinkedIn posts about the event">(.*?)</div>',
        daytona, re.DOTALL,
    )
    event_links = [href for href in re.findall(
        r'<a\b[^>]*href="([^"]+)"[^>]*>',
        event_links_group.group(1) if event_links_group else "",
    )]
    checks.check(
        event_links == [
            "https://www.linkedin.com/posts/v-mohan_first-sambanova-developer-meetup-since-we-activity-7508716381841063937-zdbg",
            "https://www.linkedin.com/posts/sambanova_happening-now-its-a-full-house-at-our-hq-activity-7508713949685669888-YpFU",
            "https://www.linkedin.com/posts/daytonaio_were-bringing-daytona-ai-builders-to-san-activity-7504289733158760450-tCDL",
            "https://www.linkedin.com/posts/daytonaio_san-jose-showed-up-last-nights-daytona-activity-7508934575268724736-FFG6",
            "https://www.linkedin.com/posts/ingle-abhi_its-alway-exhilarating-to-host-builders-activity-7509051502699794433-q_S7",
        ],
        "the event links to five distinct, verified Vasanth, SambaNova, and organizer/team posts",
    )
    podcast_title = "How Enterprise AI Agents Break Budgets And How To Fix It"
    checks.check(
        len(recent_presentations) == 11 and all(value in recent_presentations[7] for value in (
            'id="whats-up-with-tech-2026"',
            'href="https://www.youtube.com/watch?v=7vLJW37wEQ8"',
            'src="assets/presentations/whats-up-with-tech-2026.jpg"',
            'loading="lazy"',
            "Podcast guest", "What's Up with Tech?", "Evan Kirstel", podcast_title,
            'datetime="2026-09-18"',
        )),
        "the new podcast leads Presentations with its verified title, guest credit, date, and thumbnail",
    )
    episode_links_group = re.search(
        r'<div class="profile-links" role="group" aria-label="Episode links">(.*?)</div>',
        recent_presentations[7], re.DOTALL,
    )
    episode_links = [
        (href, unescape(re.sub(r"<[^>]+>", "", text)).replace("↗", "").strip())
        for href, text in re.findall(
            r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
            episode_links_group.group(1) if episode_links_group else "", re.DOTALL,
        )
    ]
    checks.check(
        episode_links == [
            ("https://www.youtube.com/watch?v=7vLJW37wEQ8", "YouTube"),
            ("https://www.linkedin.com/feed/update/urn:li:activity:7506750675796733952/", "LinkedIn"),
            ("https://x.com/EvanKirstel/status/2100984986874888450", "X / Twitter"),
            ("https://www.buzzsprout.com/2228835/episodes/19826653-how-enterprise-ai-agents-break-budgets-and-how-to-fix-it", "Listen"),
        ],
        "the podcast entry links to the exact episode on each platform, not personal profiles",
    )
    docsie_episode = recent_presentations[8] if len(recent_presentations) > 5 else ""
    checks.check(
        all(part in docsie_episode for part in (
            'id="so-what-about-ai-agents-2026"',
            'src="assets/presentations/so-what-about-ai-agents-2026.jpg"',
            'loading="lazy"', 'Why AI Is About to Get MUCH Faster',
            'So What About AI Agents', 'Philippe Trounev', 'Podcast guest',
            'datetime="2026-09-15"',
            'href="https://www.youtube.com/watch?v=zrAEfTV6B5U"',
            'href="https://open.spotify.com/episode/5SpsC92AbQtAvqbDaW5i5I"',
            'href="https://podcasts.apple.com/us/podcast/why-ai-is-about-to-get-much-faster-vasanth-mohan-sambanova/id1782807907?i=1000789825071"',
        )),
        "the Docsie episode has its verified title, date, guest and host credits, artwork, and exact platform links",
    )
    checks.check(
        html_by_page["index.html"].count('class="selection-title"') == 5
        and all(f'href="talks.html#{anchor}"' in html_by_page["index.html"] for anchor in ('ai-infra-summit-2026', 'intel-spotlight-reinvent-2026', 'generationship-2026', 'ai-conference-2026'))
        and 'href="talks.html#disambiguation-2026"' not in html_by_page["index.html"]
        and html_by_page["index.html"].index('href="talks.html#ai-infra-summit-2026"')
        < html_by_page["index.html"].index('href="talks.html#intel-spotlight-reinvent-2026"')
        < html_by_page["index.html"].index('href="writing.html#air-cooled-token-factory"')
        < html_by_page["index.html"].index('href="talks.html#generationship-2026"')
        < html_by_page["index.html"].index('href="talks.html#ai-conference-2026"')
        and 'Moderator · AI Infra Summit 6 · December 9, 2026' in html_by_page["index.html"]
        and 'Intel Spotlight Series at AWS re:Invent · 2026' in html_by_page["index.html"]
        and 'class="selection-visual panel-visual" aria-hidden="true"' in html_by_page["index.html"]
        and 'class="selection-visual writing-visual" aria-hidden="true"' in html_by_page["index.html"],
        "homepage features five sourced selections in reverse-chronological order, led by the AI Infra Summit panel",
    )
    archive_previews = re.findall(
        r'<li class="archive-item talk-entry"[^>]*>.*?</li>', html_by_page["talks.html"], re.DOTALL
    )
    checks.check(
        len(archive_previews) == 2 and all(
            f'assets/presentations/{name}.jpg' in item
            and f'href="{source}"' in item
            and 'class="video-preview' in item
            and 'loading="lazy"' in item
            for name, source, item in zip(
                ("awe-2021", "entervr-2019"),
                ("https://www.youtube.com/watch?v=CXUXfpjjcPQ",
                 "https://www.iheart.com/podcast/256-entervr-30992177/episode/exploring-the-current-landscape-of-the-metaverse-with-vasanth-mohan-from-fused-vr-54189932"),
                archive_previews,
            )
        ),
        "both earlier presentations have lazy-loaded source-linked previews in the shared talk layout",
    )
    gallery_figures = re.findall(r"<figure\b[^>]*>.*?</figure>", html_by_page["gallery.html"], re.DOTALL)
    checks.check(
        "Source post on LinkedIn" not in html_by_page["gallery.html"]
        and all(figure.count("View on LinkedIn") == 1 for figure in gallery_figures),
        "every gallery photo uses the concise View on LinkedIn source label",
    )
    checks.check(
        'assets/gallery/intel-spotlight-reinvent-2026.jpg' in gallery_figures[0]
        and 'https://www.linkedin.com/feed/update/urn:li:ugcPost:7533727698494427136/' in gallery_figures[0]
        and 'View on LinkedIn' in gallery_figures[0],
        "one source-linked Intel Spotlight session photo leads Gallery",
    )
    checks.check(
        all(value in gallery_figures[1] for value in (
            'src="assets/gallery/ai-conference-2026.jpg"', conference_source,
            'loading="lazy"', 'View on LinkedIn',
        )) and sum('assets/gallery/ai-conference-2026.jpg' in figure for figure in gallery_figures) == 1,
        "one photo from the new AI Conference recap leads Gallery",
    )
    checks.check(
        len(gallery_figures) == 14 and all(
            sum(
                f'src="assets/gallery/{name}.jpg"' in figure
                and f'https://www.linkedin.com/feed/update/urn:li:activity:{activity}/' in figure
                and 'loading="lazy"' in figure
                for figure in gallery_figures
            ) == 1
            for name, activity in ADDITIONAL_GALLERY_SOURCES.items()
        ),
        "fourteen gallery photographs retain their own source links and new images load lazily",
    )
    daytona_source = "https://www.linkedin.com/posts/v-mohan_first-sambanova-developer-meetup-since-we-activity-7508716381841063937-zdbg"
    checks.check(
        f'src="assets/gallery/daytona-ai-builders-talk.jpg"' in gallery_figures[2]
        and daytona_source in gallery_figures[2]
        and 'loading="lazy"' in gallery_figures[2]
        and 'View on LinkedIn' in gallery_figures[2]
        and gallery_figures[2].count('assets/gallery/daytona-ai-builders-') == 1
        and not any('assets/gallery/daytona-ai-builders-room.jpg' in figure for figure in gallery_figures),
        "one Daytona event photo follows the newest conference photo with a concise LinkedIn source link",
    )
    checks.check(
        all(
            sum(f'src="assets/gallery/{name}.jpg"' in figure and url in figure and 'loading="lazy"' in figure
                for figure in gallery_figures) == 1
            for name, url in (
                ("ai-agents-meetup", "https://www.linkedin.com/posts/v-mohan_incredible-ai-agents-meetup-in-our-office-activity-7308894743264997377-0MsG"),
                ("builders-founders-meetup", "https://www.linkedin.com/posts/v-mohan_we-just-kicked-off-our-first-ai-agents-builders-activity-7262539734206296065-CPEF"),
            )
        ) and not any('Vasanth’s photo recap on LinkedIn' in figure for figure in gallery_figures),
        "older SambaNova meetup photographs each link to their original LinkedIn post",
    )
    checks.check(
        all(
            len(data.get("alt", "").strip()) >= 12 and data.get("alt", "").strip().lower() not in {"image", "photo", "portrait", "thumbnail"}
            for parser in parsers.values()
            for data in parser.images
        ),
        "all images have meaningful alt text",
    )
    checks.check(
        all(
            (data.get("width", ""), data.get("height", "")) == EXPECTED_DECLARED_DIMENSIONS[data["src"]]
            for parser in parsers.values()
            for data in parser.images
            if data.get("src") in EXPECTED_DECLARED_DIMENSIONS
        ),
        "local image dimensions match the supplied JPEG files",
    )

    local_image_paths = {
        resolve_local(data["src"], page_paths[name])
        for name, parser in parsers.items()
        for data in parser.images
        if data.get("src") and not is_external(data["src"])
    }
    checks.check(
        all(path and path.stat().st_size > 1024 and path.read_bytes().startswith(b"\xff\xd8\xff") for path in local_image_paths),
        "local portfolio photographs are non-empty JPEG files",
    )

    combined_html = "\n".join(html_by_page.values())
    content_ledger = (ROOT / "CONTENT.md").read_text(encoding="utf-8")
    checks.check(all(source in combined_html for source in REQUIRED_SOURCES), "all verified public sources remain linked from the appropriate pages")
    checks.check(all(source in content_ledger for source in REQUIRED_SOURCES), "CONTENT.md retains every published source")
    checks.check(
        {"earlier-work", "awe-2021", "entervr-2019"}.issubset(parsers["talks.html"].ids)
        and {"earlier-work", "ar-vr-book-2019", "vr-transitions-2017"}.issubset(parsers["writing.html"].ids)
        and all(f'datetime="{date}"' in html_by_page[page] for page, date in (
            ("talks.html", "2021-11-11"), ("talks.html", "2019-12-17"),
            ("writing.html", "2019-04"), ("writing.html", "2017-06-08"),
        )),
        "four verified earlier selections are grouped and explicitly dated",
    )
    checks.check(
        all("https://www.linkedin.com/in/v-mohan" in markup and "https://github.com/vmohan7" in markup for markup in html_by_page.values()),
        "every page retains the verified profile links",
    )
    checks.check("June 3, 2026" in html_by_page["writing.html"] and "AI By the Bay · 2025" in html_by_page["talks.html"], "verified publication and event dates remain attached to their sources")
    checks.check(not re.search(r"\b20\d{2}\b", re.sub(r"<[^>]+>", "", html_by_page["gallery.html"])), "gallery copy does not infer event dates")
    checks.check(
        all(caption in html_by_page["gallery.html"] for caption in ("RAISE Summit, Paris", "AI Infra Summit", "Developer gatherings around GTC")),
        "gallery retains the original conservative event captions",
    )
    checks.check(
        "Senior Director, Product Marketing and Developer Relations at SambaNova" in combined_html
        and "San Jose, California" in combined_html
        and "Head of Dev Rel" not in combined_html
        and "Head of Developer Relations" not in combined_html,
        "profile role and location match the verified LinkedIn wording",
    )
    linkedin_headline = "Senior Director, Product Marketing and Developer Relations at SambaNova"
    headline_versions = [
        re.search(pattern, html_by_page[page])
        for page, pattern in (
            ("index.html", r'<p class="page-lede">([^<]+)</p>'),
            ("about.html", r'<p class="about-lead">([^<]+)</p>'),
        )
    ]
    checks.check(
        all(match and unescape(match.group(1)).strip() == linkedin_headline for match in headline_versions),
        "the page introductions use the current LinkedIn headline verbatim",
    )
    short_bio = (
        "Vasanth Mohan serves as Senior Director of Technical Product Marketing and Developer Relations at SambaNova, "
        "where he helps developers and enterprises unlock the value of agentic AI with fast inference on SambaCloud. "
        "In previous roles, he worked with thousands of developers to build scalable solutions across emerging "
        "technologies, including VR/AR, edge computing, and AI."
    )
    short_bio_match = re.search(r'<p id="short-bio">([^<]+)</p>', html_by_page["about.html"])
    checks.check(
        bool(short_bio_match and unescape(short_bio_match.group(1)).strip() == short_bio)
        and "business challenges" not in html_by_page["about.html"],
        "the copyable short bio is the approved two-sentence tightening of Vasanth's LinkedIn About text",
    )
    full_bio_match = re.search(r'<p id="full-bio">(.*?)</p>', html_by_page["about.html"], re.DOTALL)
    full_bio_text = unescape(re.sub(r"<[^>]+>", "", full_bio_match.group(1))).strip() if full_bio_match else ""
    checks.check(
        115 <= len(full_bio_text.split()) <= 190
        and len(full_bio_text.split("\n\n")) == 3
        and full_bio_text.find("FusedVR") < full_bio_text.find("MobiledgeX") < full_bio_text.find("SambaNova")
        and all(topic in full_bio_text for topic in (
            "Unity", "SteamVR", "Creating Augmented and Virtual Realities",
            "telecom edge", "5G", "agentic AI", "coding agents", "inference",
        ))
        and not any(event in full_bio_text for event in ("AI By the Bay", "Hacking Agents", "AWE USA", "EnterVR")),
        "the copyable long bio traces VR to telecom edge to AI without event references",
    )

    prohibited_copy = ("forthcoming", "credits will appear", "no stock", "official gtc", "main-stage", "main stage")
    checks.check(not any(phrase in combined_html.lower() for phrase in prohibited_copy), "public pages contain no placeholder or inflated event copy")
    checks.check("production credits" not in combined_html.lower(), "unverified production credits remain documentation-only")

    about = parsers["about.html"]
    checks.check(
        about.copy_targets == ["short-bio", "full-bio"] and all(not parsers[name].copy_targets for name in PAGE_NAMES if name != "about.html"),
        "copy controls are present only for the two About-page bios",
    )
    checks.check(set(about.copy_targets).issubset(about.ids) and about.bio_h3_count == 2, "each copy control targets a bio-block with its h3 label")
    checks.check(
        'class="page-label"' not in combined_html
        and 'class="bio-group-title"' not in combined_html
        and 'id="profile-title"' not in html_by_page["about.html"]
        and "A short index" not in combined_html,
        "decorative eyebrow labels and redundant biography headings are removed",
    )
    checks.check(
        len(about.live_regions) == 1 and about.live_regions[0].get("aria-live") == "polite",
        "copy feedback has one polite live region on About",
    )
    checks.check(
        [data.get("src", "") for data in about.scripts if data.get("src")] == ["script.js?v=2"]
        and all(not [data.get("src", "") for data in parsers[name].scripts if data.get("src")] for name in PAGE_NAMES if name != "about.html"),
        "the copy script loads only where the controls exist",
    )

    text_suffixes = {".html", ".css", ".js", ".md", ".py", ".svg"}
    text_names = {".gitignore", ".nojekyll"}
    public_text_parts: list[str] = []
    text_decode_ok = True
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() not in text_suffixes and path.name not in text_names:
            continue
        try:
            public_text_parts.append(path.read_text(encoding="utf-8"))
        except UnicodeDecodeError:
            text_decode_ok = False
    public_text = "\n".join(public_text_parts)
    checks.check(text_decode_ok, "declared text files decode as UTF-8 while binary assets are skipped")
    sensitive_patterns = [
        r"/(?:root|home)/[^\s<]+",
        r"(?<!\d)-\d{9,}(?!\d)",
        r"(?:api|auth|bot)[_-]?(?:key|token)\s*[:=]",
    ]
    # Public LinkedIn post URLs contain long activity IDs; exclude URL bodies from
    # the standalone-identifier check while still scanning all text for paths/secrets.
    text_without_urls = re.sub(r"https?://[^\s<>\"')]+", "", public_text)
    checks.check(
        not re.search(sensitive_patterns[0], public_text, re.IGNORECASE)
        and not re.search(sensitive_patterns[1], text_without_urls, re.IGNORECASE)
        and not re.search(sensitive_patterns[2], public_text, re.IGNORECASE),
        "public text excludes path, identifier, and secret-shaped data",
    )

    css = CSS_PATH.read_text(encoding="utf-8")
    js = JS_PATH.read_text(encoding="utf-8")
    checks.check(
        set(re.findall(r"font-family:\s*([^;]+);", css)) == {"var(--serif)"}
        and "--sans" not in css
        and '"Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif' in css,
        "all site text uses the main section's existing serif font family",
    )
    checks.check("prefers-reduced-motion" in css and ":focus-visible" in css, "CSS includes reduced-motion and visible-focus treatments")
    checks.check(
        bool(re.search(r"\.cover-preview img\s*\{[^}]*object-fit:\s*contain\b", css))
        and bool(re.search(r"\.cover-preview img\s*\{[^}]*object-position:\s*center\b", css)),
        "podcast artwork is centered without cropping inside the shared preview frame",
    )
    mobile_css = css.split("@media (max-width: 760px)", 1)[-1].split("@media", 1)[0]
    checks.check(
        bool(re.search(r"\.portrait-frame\s*\{[^}]*justify-self:\s*center\b", mobile_css)),
        "Home and About portraits are centered in the single-column mobile layout",
    )
    checks.check(
        "font-size: clamp(2.15rem, 5vw, 3rem)" in css and "font-size: clamp(1.55rem, 3vw, 1.875rem)" in css,
        "type scale caps page titles at 48px and section titles at 30px",
    )
    checks.check("text-transform: uppercase" not in css and "calc(100vh" not in css, "CSS avoids heavy all-caps and viewport-filling sections")
    checks.check("navigator.clipboard" in js and 'document.execCommand("copy")' in js, "copy control includes modern and fallback clipboard paths")
    checks.check(not re.search(r"(?:src|href)=[\"']/", combined_html), "asset references are project-path-safe")

    passed = checks.total - len(checks.failures)
    print(f"\n{len(checks.failures)} failure(s); {passed}/{checks.total} checks passed.")
    if checks.failures:
        print("Failures:")
        for failure in checks.failures:
            print(f"- {failure}")
        if missing_local_refs:
            print("Missing local references:")
            for reference in missing_local_refs:
                print(f"- {reference}")
        if unresolved_fragments:
            print("Unresolved fragments:")
            for reference in unresolved_fragments:
                print(f"- {reference}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
