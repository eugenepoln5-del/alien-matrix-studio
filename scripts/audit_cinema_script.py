#!/usr/bin/env python3
"""
US YouTube Cinema Director (v2.0) — 9-Dimensional Pre-Shoot Minefield Auditor

Checks before spending ANY image/video generation credits:
1. Paired Title + Thumbnail linter (adapted from Jakeschincariol/youtube-agent-skill, MIT).
2. 5-Property Weakest-Link Hook scorer (SPECIFICITY, ADDRESS, STAKES, CURIOSITY, BREVITY).
3. Anti-Green-Screen Storyboard Grounding audit (2+ physical anchors & core action %).
4. IP Cross-Contamination, Alien Back Glow & Garbled On-Screen Text lock scanner.
5. Single-Frame Element Overload detector (dense/stacked prompts in short clips).
6. Anachronism & Physical Impossibility detector (vacuum wind, unsuited deep-sea, modern gear in history, magic morphs).
7. YouTube Monetization / Throttling Risk scanner (gore, extreme violence, self-harm, hate symbols, nudity).
8. AI-Collapse Camera Moves & Pacing/Ratio audit (360° orbit, hero FPV, static-FG hyperlapse,
   Static dead cam, ambiguous zoom, 45-60 shots @ 4-6s, 40-50% B-Roll, adjacent duplicate anchors, mixed voices).
9. US TV Crisp Dialogue checker (monologues >35 words, translationese/filler openings).

Python 3.9+ stdlib only.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Dict, List, Optional, Pattern, Set, Tuple


STOPWORDS: Set[str] = {
    "a", "an", "the", "and", "or", "but", "if", "then", "of", "to", "in", "on", "at",
    "by", "for", "with", "from", "into", "about", "is", "are", "was", "were", "be",
    "been", "being", "do", "does", "did", "have", "has", "had", "this", "that",
    "these", "those", "it", "its", "as", "not", "no", "so", "than", "too", "very",
    "can", "will", "just", "how", "why", "what", "when", "where", "who", "whom",
    "your", "you", "our", "we", "they", "their", "them", "he", "him", "his", "she",
    "her", "my", "me", "i", "us", "out", "up", "down", "inside", "outside",
}

VAGUE_TITLE_WORDS: Set[str] = {
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best",
    "powerful", "secret", "revolutionary", "mindblowing", "epic", "perfect", "complete",
    "everything", "shocking",
}

VAGUE_HOOK_WORDS: Set[str] = {
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "game", "changer",
    "secret", "powerful", "ultimate", "best", "revolutionary", "mind", "blowing",
    "unbelievable",
}

HOOK_FILLER_WORDS: Set[str] = {
    "basically", "actually", "literally", "just", "really", "very", "so", "kind",
    "sort", "like", "guys", "hey", "welcome", "today", "video", "subscribe", "channel",
}

STAKE_WORDS: Set[str] = {
    "lose", "lost", "wasting", "waste", "quit", "fail", "broke", "cost", "risk",
    "before", "stop", "never", "die", "dying", "dead", "trap", "trapped", "destroy",
    "vanish", "kill", "warn", "quarantine", "quarantined", "prison", "cage", "erase",
    "erased", "extinct", "extinction", "threat", "scare", "afraid", "fear", "locked",
}

CURIOSITY_WORDS: Set[str] = {
    "why", "how", "what", "which", "until", "before", "but", "nobody", "almost",
    "except", "reason", "not", "never", "quarantined", "hidden", "actually",
}

# Physical grounding signals (anti-green-screen sticker check)
CONTACT_RE = re.compile(
    r"\b(grip\w*|touch\w*|press\w*|trace\w*|wip\w*|brace\w*|lean\w*|rest\w* on|"
    r"palm|knuckle\w*|fingertip\w*|handrail|guardrail|railing|console|printout|"
    r"tablet|glass pane|pane|boulder|basalt|gravel|crunch\w*|hold\w+ (?:a |the )|pull\w+ (?:a |the )|"
    r"push\w+ (?:a |the )|pick\w+ up|set\w+ down|place\w+ (?:his|her) hand|point\w+ toward|"
    r"lift\w+|pin\w+ down|clutch\w*|crumpl\w*|fold\w+|slam\w*|knock\w*|tap\w+)\b",
    re.I,
)
LOCOMOTION_RE = re.compile(
    r"\b(walk\w*|step\w*|stride\w*|pacing|pace|edge\w* (?:toward|away|back|closer)|"
    r"cross\w*|enter\w*|exit\w*|turn\w* away|back\w* away|recoil\w*|approach\w*|"
    r"follow\w*|hustl\w*|drift\w* past|move\w* (?:across|toward|along|closer|back)|"
    r"not synchronized|unsynchronized|off-axis)\b",
    re.I,
)
ENV_PUSHBACK_RE = re.compile(
    r"\b(wind\b|breeze|gust\w*|whip\w*|spray|mist\b|fog\w*|rain\w*|sleet|snow|"
    r"dust\b|ash\b|ember\w*|condensation|vapor|breath\s+(?:fog|mist|cloud|vapor)|"
    r"squint\w*|shield\w* (?:his|her) (?:eyes|face)|glare|heat haze|shadow\w* (?:cross|sweep|fall)|"
    r"swept|rippl\w*|damp\w*|wet\b|soak\w*|cold\b|shiver\w*|glint\w* across)\b",
    re.I,
)
FOREGROUND_DEPTH_RE = re.compile(
    r"\b(foreground|blurred (?:shoulder|edge|pearl-white|dark navy|glass|rail|truss|foliage|frame)|"
    r"glass rib|truss edge|steel truss|behind (?:a |the )(?:glass|rail|rib|pillar|doorway)|"
    r"through (?:a |the )(?:glass|fog|mist|rain|fence)|reflection|over-the-shoulder|\bOTS\b|"
    r"three-layer|depth plane)\b",
    re.I,
)
PASSIVE_STICKER_RE = re.compile(
    r"\b(stands?\s+calmly|stands?\s+facing|stands?\s+still|holds?\s+(?:tense|silent|still)|"
    r"dead-still\s+silhouettes|listens?\s+silently\s+with\s+mouth\s+closed|facing\s+screen-(?:left|right))\b",
    re.I,
)

# Negation window helper to prevent false positives on explicit bans ("no wind", "NO glowing elements, lights, or core on back")
NEGATION_PREFIX_RE = re.compile(
    r"(?:\bno|\bzero|\bwithout|\bnever|\bavoid|\bavoiding|\bban|\bbanned|\bprohibit|\bprohibits|\bnot|\bnone|\bfree of)\b[^.;:\n]{0,42}$",
    re.I,
)

# IP Cross-Contamination registry
IP_ALIASES: Dict[str, str] = {
    "ip1": "ip1",
    "holdonhuman": "ip1",
    "holdonhuma": "ip1",
    "lookuphuman": "ip1",
    "ip2": "ip2",
    "notfirsthuman": "ip2",
    "ip3": "ip3",
    "quietnowhuman": "ip3",
}

IP_FORBIDDEN_PATTERNS: Dict[str, List[Tuple[str, Pattern[str]]]] = {
    "ip1": [
        ("other-IP name: Marcus", re.compile(r"\bMarcus\b", re.I)),
        ("other-IP name: Lyraen", re.compile(r"\bLyraen\b", re.I)),
        ("other-IP name: Vaelen", re.compile(r"\bVaelen\b", re.I)),
        ("other-IP name: Clara", re.compile(r"\bClara\b", re.I)),
        ("other-IP wardrobe: wire-frame glasses", re.compile(r"\bwire-frame glasses\b", re.I)),
        ("other-IP wardrobe: tan/camel jacket", re.compile(r"\b(?:tan/camel|camel canvas|tan canvas)\s+(?:utility\s+)?jacket\b", re.I)),
        ("other-IP wardrobe: black leather V-neck", re.compile(r"\bblack\s+(?:textured-)?leather\s+V-neck\b", re.I)),
        ("other-IP wardrobe: olive-drab field jacket", re.compile(r"\bolive-drab\s+(?:cotton\s+)?(?:utility\s+)?field\s+jacket\b", re.I)),
        ("other-IP wardrobe: gold embroidery", re.compile(r"\bantique-gold\s+embroidery\b", re.I)),
        ("other-IP wardrobe: charcoal tactical suit", re.compile(r"\bmatte\s+charcoal-black\s+segmented\b", re.I)),
    ],
    "ip2": [
        ("other-IP name: Ethan", re.compile(r"\bEthan\b", re.I)),
        ("other-IP name: Vaelen", re.compile(r"\bVaelen\b", re.I)),
        ("other-IP name: Clara", re.compile(r"\bClara\b", re.I)),
        ("other-IP wardrobe: pearl-white suit", re.compile(r"\bpearl-white\b", re.I)),
        ("other-IP wardrobe: diamond sternum core", re.compile(r"\bdiamond\s+sternum\s+core\b", re.I)),
        ("other-IP wardrobe: dark navy jacket", re.compile(r"\bdark\s+navy\s+(?:stand-collar\s+)?utility\s+jacket\b", re.I)),
        ("other-IP wardrobe: olive-drab field jacket", re.compile(r"\bolive-drab\s+(?:cotton\s+)?(?:utility\s+)?field\s+jacket\b", re.I)),
        ("other-IP wardrobe: charcoal tactical suit", re.compile(r"\bmatte\s+charcoal-black\s+segmented\b", re.I)),
    ],
    "ip3": [
        ("other-IP name: Ethan", re.compile(r"\bEthan\b", re.I)),
        ("other-IP name: Marcus", re.compile(r"\bMarcus\b", re.I)),
        ("other-IP name: Lyraen", re.compile(r"\bLyraen\b", re.I)),
        ("other-IP wardrobe: pearl-white suit", re.compile(r"\bpearl-white\b", re.I)),
        ("other-IP wardrobe: wire-frame glasses", re.compile(r"\bwire-frame glasses\b", re.I)),
        ("other-IP wardrobe: tan/camel jacket", re.compile(r"\b(?:tan/camel|camel canvas|tan canvas)\s+(?:utility\s+)?jacket\b", re.I)),
        ("other-IP wardrobe: dark navy jacket", re.compile(r"\bdark\s+navy\s+(?:stand-collar\s+)?utility\s+jacket\b", re.I)),
    ],
}

# Global visual locks
BACK_GLOW_RE = re.compile(
    r"\b(?:glowing|luminous|lit|illuminated|bioluminescent|pulsing)\s+(?:[a-z-]+\s+){0,4}(?:back|spine|backplate|rear\s+core|shoulder\s+blades?|dorsal)\b"
    r"|\b(?:lights?|core|leds?|strips?|elements?)\s+on\s+(?:the\s+|her\s+|his\s+|alien'?s\s+)?(?:back|spine|backplate)\b",
    re.I,
)
GARBLED_TEXT_RE = re.compile(
    r"\b(subtitles?|multi-line text|paragraph(?:s)? of text|readable chart|text overlay|"
    r"labeled dashboard|dense ui text|floating captions?|data table on screen|full page of text|"
    r"written explanation|on-screen text reading)\b",
    re.I,
)

# Physical impossibility & anachronism detectors
VACUUM_CONTEXT_RE = re.compile(
    r"\b(vacuum|airless|moon\b|lunar|outer space|deep space|deep-space|orbital|orbit\b|asteroid|exoplanet|jupiter|comet|interstellar)\b",
    re.I,
)
VACUUM_VIOLATION_RE = re.compile(
    r"\b(wind\b|breeze|gust\w*|blowing\s+(?:hair|dust|cape|fabric)|waving\s+(?:hair|flag)|drifting\s+smoke|curling\s+flames?|fiery\s+wind)\b",
    re.I,
)
UNDERWATER_CONTEXT_RE = re.compile(r"\b(underwater|deep-sea|deep sea|ocean floor|seafloor|beneath the ocean)\b", re.I)
UNDERWATER_VIOLATION_RE = re.compile(r"\b(speaking|talking|stands?\s+calmly|conversation|dialogue)\b", re.I)
SUIT_SAFETY_RE = re.compile(r"\b(submersible|diving suit|pressure suit|scuba|helmet|submarine|airlock|observation pod)\b", re.I)

HISTORIC_CONTEXT_RE = re.compile(
    r"\b(1903|19\d\d\b|prehistoric|triassic|cretaceous|devonian|jurassic|ancient\s+tribe|stone\s+age|ice\s+age|dinosaurs?)\b",
    re.I,
)
MODERN_ANACHRONISM_RE = re.compile(
    r"\b(smartphone|iphone|laptop|led\s+screen|neon\s+(?:sign|skyline|light)|skyscraper|helicopter|modern\s+car|tablet\s+computer|drone)\b",
    re.I,
)
MAGIC_MORPH_RE = re.compile(
    r"\b(morphs?\s+into|transforms?\s+seamlessly\s+from|magically\s+(?:becomes?|turns?\s+into))\b",
    re.I,
)

# YouTube monetization / throttling risks
MONETIZATION_RISK_RE = re.compile(
    r"\b(blood\s+splatter|decapitat\w*|dismember\w*|gory|gore\b|corpse\s+pile|mutilat\w*|"
    r"suicide|self-harm|slit\s+wrist|graphic\s+torture|terrorist\s+execution|swastika|nazi\s+symbol|"
    r"nude\b|naked\b|explicit\s+sex|severed\s+(?:head|limb))\b",
    re.I,
)

# Banned AI collapse camera moves
BANNED_CAM_PATTERNS: List[Tuple[str, Pattern[str]]] = [
    ("banned-360-orbit", re.compile(r"\b(?:360\s*(?:°|deg|degree|degrees)\s*(?:orbit|pan|spin|wrap|rotation)?|full[- ]circle\s+orbit)\b", re.I)),
    ("banned-hero-fpv", re.compile(r"\bFPV\b[^.;\n]{0,35}\b(?:hero|character|alien|human|chasing|tracking|subject|actor|man|woman|ethan|marcus|lyraen|vaelen|clara)\b|\b(?:hero|character|alien|human)\b[^.;\n]{0,25}\bFPV\b", re.I)),
    ("banned-static-fg-hyperlapse", re.compile(r"\bstatic\s+foreground\b[^.;\n]{0,40}\b(?:hyperlapse|timelapse|time-lapse)\b|\b(?:hyperlapse|timelapse|time-lapse)\b[^.;\n]{0,30}\b(?:behind|around)\s+static\b", re.I)),
    ("banned-dead-static-cam", re.compile(r"^\s*(?:static|locked[- ]off|fixed\s+tripod|no\s+camera\s+movement)\s*$", re.I)),
]
AMBIGUOUS_ZOOM_RE = re.compile(r"\bzoom(?:s|ing)?\s+(?:in|out)\b", re.I)
ZOOM_CLARIFIED_RE = re.compile(r"\b(?:optical\s+zoom|lens\s+zoom|zero\s+parallax|dolly)\b", re.I)

# Prompt element overload helper
ACTION_CLAUSE_RE = re.compile(
    r"\b(runs?|jumps?|falls?|explodes?|crashes?|strikes?|swings?|rotates?|flies?|sprints?|"
    r"walks?|steps?|turns?|points?|drops?|throws?|catches?|rips?|shatters?|collapses?|"
    r"morphs?|sweeps?|chases?|punches?|dodges?|kneels?|stands?\s+up|opens?|closes?)\b",
    re.I,
)

# Translationese / stiff AI dialogue patterns
TRANSLATIONESE_PATTERNS: List[Tuple[str, Pattern[str]]] = [
    ("as-a-matter-of-fact", re.compile(r"\bas a matter of fact\b", re.I)),
    ("it-is-worth-noting", re.compile(r"\bit is worth noting\b", re.I)),
    ("what-you-mean-to-say", re.compile(r"\bwhat you mean to say is\b", re.I)),
    ("in-other-words", re.compile(r"\bin other words\b", re.I)),
    ("from-a-certain-perspective", re.compile(r"\bfrom a certain perspective\b", re.I)),
    ("in-conclusion", re.compile(r"\bin conclusion\b", re.I)),
    ("as-you-know-exposition", re.compile(r"\bas you know\b", re.I)),
    ("actually-the-truth-is", re.compile(r"\bactually,?\s+the truth is\b", re.I)),
]


def clamp(v: float, lo: float = 0.0, hi: float = 100.0) -> int:
    return int(round(max(lo, min(hi, v))))


def norm_word(w: str) -> str:
    w = w.lower()
    if len(w) > 5 and w.endswith("ed"):
        return w[:-2]
    if len(w) > 5 and w.endswith("ing"):
        return w[:-3]
    if len(w) > 4 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def content_tokens(text: str) -> Set[str]:
    words = re.findall(r"[A-Za-z0-9]+", text)
    return {w.lower() for w in words if w.lower() not in STOPWORDS and len(w) > 2}


def unnegated_matches(text: str, pattern: Pattern[str]) -> List[str]:
    """Return matches of pattern NOT preceded within ~48 chars by a negation keyword."""
    hits: List[str] = []
    for m in pattern.finditer(text):
        prefix = text[max(0, m.start() - 48):m.start()]
        if NEGATION_PREFIX_RE.search(prefix):
            continue
        hits.append(m.group(0).strip())
    return hits


def stem_overlap(title: str, thumb: str) -> List[str]:
    t_map = {norm_word(w): w for w in content_tokens(title)}
    th_map = {norm_word(w): w for w in content_tokens(thumb)}
    hits: List[str] = []
    for k in sorted(t_map.keys()):
        if k in th_map:
            hits.append(f"{t_map[k]}/{th_map[k]}" if t_map[k] != th_map[k] else t_map[k])
        else:
            for tk in th_map.keys():
                if len(k) >= 6 and len(tk) >= 6 and k[:6] == tk[:6]:
                    hits.append(f"{t_map[k]}/{th_map[tk]}")
                    break
    return hits


def lint_title_thumb(title: str, thumb: str = "") -> Dict:
    issues: List[str] = []
    good: List[str] = []
    words = re.findall(r"[A-Za-z0-9'’-]+", title)
    length = len(title)

    if length > 100:
        issues.append(f"hard-cap: title length {length} > 100 chars")
    elif length > 60:
        issues.append(f"desktop-cut: title length {length} > 60 chars (tail truncated in search)")
    else:
        good.append(f"desktop-length-ok ({length} chars)")

    first40 = title[:40]
    if length > 40:
        good.append(f"mobile-check: confirm subject survives in first 40 chars -> '{first40}'")

    first3_content = [w for w in words[:3] if w.lower().strip("'") not in STOPWORDS]
    if first3_content:
        good.append("front-load-ok")
    else:
        issues.append("front-load: first 3 words contain no core content word")

    has_anchor = bool(re.search(r"\b\d+\b|\b(19\d\d|20\d\d)\b", title))
    proper_mid = [
        w for i, w in enumerate(words)
        if i > 0 and w[:1].isupper() and w.lower() not in STOPWORDS and len(w) > 2
    ]
    if has_anchor or proper_mid:
        good.append("concrete-anchor")
    else:
        issues.append("no-number/anchor: add a concrete number, date, or proper noun")

    vague = sorted({w.lower() for w in words if w.lower() in VAGUE_TITLE_WORDS})
    if vague:
        issues.append(f"vague-hype: {vague}")

    caps = [w for w in words if len(w) >= 2 and w.isalpha() and w.isupper()]
    if len(caps) > 2:
        issues.append(f"shouting: {len(caps)} ALL-CAPS words > 2 ({caps})")
    elif 1 <= len(caps) <= 2:
        good.append(f"caps-emphasis ({caps})")

    if title.strip().endswith("?"):
        good.append("open-question-bonus")

    if thumb:
        t_words = re.findall(r"[A-Za-z0-9'’-]+", thumb)
        if len(t_words) > 4:
            issues.append(f"thumb-length: {len(t_words)} words (>4 smear at feed size; target <=3)")
        elif len(t_words) == 4:
            issues.append("thumb-length: 4 words (tight; best <=3 words at feed size)")
        else:
            good.append(f"thumb-length-ok ({len(t_words)} words)")

        dups = stem_overlap(title, thumb)
        if dups:
            issues.append(f"duplicate-title-thumb: shared concepts {dups} (wastes click surface!)")
        else:
            good.append("zero-title-thumb-duplication")

    score = clamp(100 - 14 * len(issues) + 4 * len(good))
    return {
        "title": title,
        "thumb": thumb,
        "chars": length,
        "first_40": first40,
        "score": score,
        "issues": issues,
        "good": good,
    }


def score_hook(hook: str) -> Dict:
    raw_words = re.findall(r"[A-Za-z0-9'’-]+", hook)
    low_words = [w.lower().strip("'’-") for w in raw_words]
    n = len(raw_words)

    nums = re.findall(
        r"\b\d+(?:[.,]\d+)?\b|\b(?:hundred|thousand|million|billion|trillion|decade|century|years?|seconds?|minutes?|days?)\b",
        hook,
        re.I,
    )
    proper_mid = [
        w for i, w in enumerate(raw_words)
        if i > 0 and w[:1].isupper() and w.lower() not in STOPWORDS and w.isalpha() and len(w) > 2
    ]
    vague_n = sum(1 for w in low_words if w in VAGUE_HOOK_WORDS)
    filler_n = sum(1 for w in low_words if w in HOOK_FILLER_WORDS)
    spec = clamp(34 + 22 * len(nums) + min(18, 6 * len(proper_mid)) - 16 * vague_n - 5 * filler_n)

    you_total = sum(1 for w in low_words if w in {"you", "your", "you're", "yourself", "yourselves"})
    you_first6 = any(w in {"you", "your", "you're", "yourself"} for w in low_words[:6])
    addr = clamp(26 + 20 * you_total + (30 if you_first6 else 0))

    stakes_n = sum(1 for w in low_words if w in STAKE_WORDS)
    stakes = clamp(22 + 26 * stakes_n + (14 if nums else 0))

    cur_n = sum(1 for w in low_words if w in CURIOSITY_WORDS)
    self_resolve = bool(re.search(r"\b(?:because|so that|which means)\b", hook, re.I))
    cur = clamp(24 + 17 * cur_n + (18 if hook.strip().endswith("?") else 0) - (18 if self_resolve else 0))

    if 9 <= n <= 24:
        brev = 100
    elif n < 9:
        brev = clamp(max(30, 100 - (9 - n) * 11))
    else:
        brev = clamp(max(10, 100 - (n - 24) * 7))

    props = {
        "SPECIFICITY": spec,
        "ADDRESS": addr,
        "STAKES": stakes,
        "CURIOSITY": cur,
        "BREVITY": brev,
    }
    mean_v = sum(props.values()) / 5.0
    min_k = min(props, key=props.get)
    min_v = props[min_k]
    verdict_score = int(round(0.60 * mean_v + 0.40 * min_v))
    band = "STRONG" if verdict_score >= 72 else ("WORKABLE" if verdict_score >= 55 else "WEAK")

    fix_hints = {
        "SPECIFICITY": "Add a concrete number, date, or proper noun; cut vague hype & fillers.",
        "ADDRESS": "Put 'you/your' inside the first 6 words so the viewer feels personally implicated.",
        "STAKES": "Name the real cost/threat/loss if ignored (e.g. trapped, erased, quarantine, kill).",
        "CURIOSITY": "Open a gap with why/how/not/never or end on a sharp question; cut 'because/so that'.",
        "BREVITY": f"Current hook is {n} words; tighten into 9–24 words (~4–10s spoken).",
    }
    return {
        "hook": hook,
        "word_count": n,
        "properties": props,
        "verdict_score": verdict_score,
        "band": band,
        "weakest_property": min_k,
        "fix_hint": fix_hints[min_k],
    }


def parse_duration_sec(val: str) -> Optional[float]:
    m = re.search(r"(\d+(?:\.\d+)?)\s*s", val, re.I)
    return float(m.group(1)) if m else None


def strip_boilerplate(prompt: str) -> str:
    """Remove standard lock/voice suffix boilerplate so density checks measure real visual load."""
    s = re.sub(r"\[VOICE MODE:[^\]]*\]", "", prompt, flags=re.I)
    s = re.sub(r"Clear lip-sync by .*?dry clean .*?only\.", "", s, flags=re.I)
    s = re.sub(r"NO background music,.*?only\.", "", s, flags=re.I)
    s = re.sub(r"pale porcelain skin.*?sternum core(?:\s*\([^)]*\))?", "ALIEN_LOCK", s, flags=re.I)
    s = re.sub(r"30-year-old Caucasian man.*?left wrist", "HUMAN_LOCK", s, flags=re.I)
    return s.strip()


def is_mixed_voice(speaker_col: str, prompt: str) -> bool:
    sp = speaker_col.strip().upper()
    if sp in {"—", "-", "", "NONE", "SILENT"}:
        return False
    # Flag explicit dual-speaker patterns like "HUMAN + ALIEN", "H1 / A1", "BOTH"
    if re.search(r"\b(BOTH|HUMAN\s*(?:\+|&|/)\s*ALIEN|ALIEN\s*(?:\+|&|/)\s*HUMAN|ETHAN\s*(?:\+|&|/)\s*ALIEN|MARCUS\s*(?:\+|&|/)\s*LYRAEN|VAELEN\s*(?:\+|&|/)\s*CLARA)\b", sp):
        return True
    if re.search(r"\bH\d+\s*(?:\+|&|/)\s*A\d+|\bA\d+\s*(?:\+|&|/)\s*H\d+", sp):
        return True
    return False


def audit_storyboard(path: pathlib.Path, ip_key: str = "") -> Dict:
    text = path.read_text(encoding="utf-8")
    shots: List[Dict] = []

    for line in text.splitlines():
        if not re.match(r"^\|\s*`?S\d+-\d+`?\s*\|", line):
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) < 8:
            continue
        sid = parts[0].strip("`")
        edit_dur = parse_duration_sec(parts[2])
        # Support both 9-column EP05 format (|sid|time|edit|gen|anchor|type|cam|speaker|prompt|)
        # and 9-10 col bilingual format (extra CN intent column before EN prompt)
        anchor = parts[4].strip("`")
        stype = parts[5].strip("`").upper()
        cam_move = parts[6].strip("`")
        speaker = parts[7].strip("`")
        prompt = parts[-1].strip("`")
        shots.append({
            "shot_id": sid,
            "edit_sec": edit_dur,
            "anchor": anchor,
            "type": stype,
            "cam_move": cam_move,
            "speaker": speaker,
            "prompt": prompt,
        })

    broll_count = 0
    broll_sec = 0.0
    total_sec = 0.0
    char_shots: List[Dict] = []
    sticker_flags: List[Dict] = []
    ip_issues: List[str] = []
    back_glow_issues: List[str] = []
    text_garble_issues: List[str] = []
    overload_issues: List[str] = []
    anachronism_issues: List[str] = []
    monetization_issues: List[str] = []
    camera_issues: List[str] = []
    adj_dups: List[str] = []
    mixed_voice_shots: List[str] = []
    quoted_lines_from_sb: List[Tuple[str, str]] = []

    prev_anchor = ""
    prev_sid = ""

    for sh in shots:
        sid = sh["shot_id"]
        dur = sh["edit_sec"] or 0.0
        total_sec += dur
        anchor = sh["anchor"]
        stype = sh["type"]
        cam = sh["cam_move"]
        prompt = sh["prompt"]
        full_check_text = f"{cam}. {prompt}"

        # Adjacent duplicate anchor check (anti-spring-bounce snap-back)
        if anchor and anchor == prev_anchor:
            adj_dups.append(f"{prev_sid} -> {sid} (same anchor '{anchor}')")
        prev_anchor = anchor
        prev_sid = sid

        # Mixed-voice check
        if is_mixed_voice(sh["speaker"], prompt):
            mixed_voice_shots.append(f"{sid} ({sh['speaker']})")

        # IP cross-contamination check
        if ip_key and ip_key in IP_FORBIDDEN_PATTERNS:
            for label, pat in IP_FORBIDDEN_PATTERNS[ip_key]:
                hits = unnegated_matches(prompt, pat)
                if hits:
                    ip_issues.append(f"{sid}: {label} ({hits[0]})")

        # Alien back glow check
        bg_hits = unnegated_matches(prompt, BACK_GLOW_RE)
        if bg_hits:
            back_glow_issues.append(f"{sid}: possible alien back glow -> {bg_hits}")

        # Garbled on-screen text check
        tg_hits = unnegated_matches(prompt, GARBLED_TEXT_RE)
        if tg_hits:
            text_garble_issues.append(f"{sid}: AI-rendered text risk -> {tg_hits}")

        # Single-frame element overload check
        stripped = strip_boilerplate(prompt)
        stripped_words = re.findall(r"[A-Za-z0-9'’-]+", stripped)
        action_hits = ACTION_CLAUSE_RE.findall(stripped)
        if len(stripped_words) > 145:
            overload_issues.append(f"{sid}: dense prompt ({len(stripped_words)} non-boilerplate words > 145)")
        elif dur and dur <= 6.0 and len(action_hits) >= 4:
            overload_issues.append(f"{sid}: {len(action_hits)} actions packed into {dur:.1f}s shot ({action_hits[:5]})")

        # Anachronisms & physical impossibilities (check visual scene text, excluding quoted spoken dialogue)
        visual_scene = re.sub(r'"[^"]*"', "", prompt)
        if VACUUM_CONTEXT_RE.search(visual_scene):
            v_hits = unnegated_matches(visual_scene, VACUUM_VIOLATION_RE)
            if v_hits:
                anachronism_issues.append(f"{sid}: vacuum/lunar physics error -> {v_hits}")
        if UNDERWATER_CONTEXT_RE.search(visual_scene) and not SUIT_SAFETY_RE.search(visual_scene):
            u_hits = unnegated_matches(visual_scene, UNDERWATER_VIOLATION_RE)
            if u_hits:
                anachronism_issues.append(f"{sid}: unsuited underwater human action -> {u_hits}")
        if HISTORIC_CONTEXT_RE.search(visual_scene):
            m_hits = unnegated_matches(visual_scene, MODERN_ANACHRONISM_RE)
            if m_hits:
                anachronism_issues.append(f"{sid}: era anachronism -> {m_hits}")
        mm_hits = unnegated_matches(visual_scene, MAGIC_MORPH_RE)
        if mm_hits:
            anachronism_issues.append(f"{sid}: single-shot magic morph -> {mm_hits}")

        # YouTube monetization risk check
        mr_hits = unnegated_matches(prompt, MONETIZATION_RISK_RE)
        if mr_hits:
            monetization_issues.append(f"{sid}: yellow-icon/throttling risk -> {mr_hits}")

        # Banned AI camera moves
        for label, pat in BANNED_CAM_PATTERNS:
            target = cam if label == "banned-dead-static-cam" else full_check_text
            c_hits = unnegated_matches(target, pat)
            if c_hits:
                camera_issues.append(f"{sid}: {label} -> {c_hits[0]}")
        if AMBIGUOUS_ZOOM_RE.search(full_check_text) and not ZOOM_CLARIFIED_RE.search(full_check_text):
            camera_issues.append(f"{sid}: ambiguous 'zoom in/out' (specify optical zoom zero-parallax vs physical dolly)")

        # Collect quoted spoken lines from storyboard if needed
        for q in re.findall(r'"([^"]{10,})"', prompt):
            quoted_lines_from_sb.append((sid, q))

        # B-Roll vs Character Grounding
        if "B-ROLL" in stype or "NO SPEAKER ON SCREEN" in prompt:
            broll_count += 1
            broll_sec += dur
            continue

        has_contact = bool(CONTACT_RE.search(prompt))
        has_locomotion = bool(LOCOMOTION_RE.search(prompt))
        has_env = bool(unnegated_matches(prompt, ENV_PUSHBACK_RE))
        has_fg = bool(FOREGROUND_DEPTH_RE.search(prompt))
        has_passive = bool(PASSIVE_STICKER_RE.search(prompt))

        anchors_hit = []
        if has_contact:
            anchors_hit.append("contact/prop")
        if has_locomotion:
            anchors_hit.append("locomotion")
        if has_env:
            anchors_hit.append("env_pushback")
        if has_fg:
            anchors_hit.append("fg_depth")

        grounded = len(anchors_hit) >= 2
        core_physical = has_contact or has_locomotion
        rec = {
            "shot_id": sid,
            "type": stype,
            "anchors": anchors_hit,
            "has_core_physical_action": core_physical,
            "has_passive_cue": has_passive,
            "grounded": grounded,
        }
        char_shots.append(rec)
        if not grounded or (not core_physical and has_passive):
            sticker_flags.append(rec)

    total_shots = len(shots)
    total_char = len(char_shots)
    grounded_cnt = sum(1 for c in char_shots if c["grounded"])
    physical_cnt = sum(1 for c in char_shots if c["has_core_physical_action"])
    grounding_pct = round(grounded_cnt / total_char * 100.0, 1) if total_char else 0.0
    physical_pct = round(physical_cnt / total_char * 100.0, 1) if total_char else 0.0
    avg_shot_sec = round(total_sec / total_shots, 2) if total_shots else 0.0
    broll_pct = round(broll_sec / total_sec * 100.0, 1) if total_sec else 0.0

    pacing_notes: List[str] = []
    if total_shots and not (45 <= total_shots <= 60):
        pacing_notes.append(f"shot-count {total_shots} outside 45–60 target band")
    if avg_shot_sec and not (4.0 <= avg_shot_sec <= 6.5):
        pacing_notes.append(f"avg shot {avg_shot_sec}s outside ~4–6s target band")
    if total_sec and not (40.0 <= broll_pct <= 52.0):
        pacing_notes.append(f"B-Roll share {broll_pct}% outside 40%–50% target band")

    return {
        "file": str(path),
        "ip_checked": ip_key or "none",
        "total_shots": total_shots,
        "total_sec": round(total_sec, 1),
        "avg_shot_sec": avg_shot_sec,
        "broll_shots": broll_count,
        "broll_sec": round(broll_sec, 1),
        "broll_pct": broll_pct,
        "character_shots": total_char,
        "grounded_2plus_anchors": grounded_cnt,
        "grounding_score_pct": grounding_pct,
        "core_physical_action_shots": physical_cnt,
        "core_physical_action_pct": physical_pct,
        "sticker_risk_count": len(sticker_flags),
        "sticker_risk_shots": sticker_flags,
        "adjacent_duplicate_anchors": adj_dups,
        "mixed_voice_shots": mixed_voice_shots,
        "pacing_notes": pacing_notes,
        "ip_cross_contamination": ip_issues,
        "alien_back_glow": back_glow_issues,
        "garbled_text_risks": text_garble_issues,
        "frame_overload": overload_issues,
        "anachronism_and_physics": anachronism_issues,
        "monetization_risk": monetization_issues,
        "camera_violations": camera_issues,
        "_quoted_lines": quoted_lines_from_sb,
    }


def audit_dialogue(lines: List[Tuple[str, str]], source_label: str) -> Dict:
    long_monologues: List[str] = []
    translationese: List[str] = []
    word_counts: List[int] = []

    for label, text in lines:
        wc = len(re.findall(r"[A-Za-z0-9'’-]+", text))
        word_counts.append(wc)
        if wc > 35:
            long_monologues.append(f"{label}: {wc} words (>35 ceiling) -> '{text[:70]}...'")
        for tag, pat in TRANSLATIONESE_PATTERNS:
            if pat.search(text):
                translationese.append(f"{label}: [{tag}] -> '{text[:70]}...'")

    avg_wc = round(sum(word_counts) / len(word_counts), 1) if word_counts else 0.0
    return {
        "source": source_label,
        "lines_checked": len(lines),
        "avg_words_per_line": avg_wc,
        "long_monologues_gt35w": long_monologues,
        "translationese_hits": translationese,
    }


def parse_script_lines_file(path: pathlib.Path) -> List[Tuple[str, str]]:
    out: List[Tuple[str, str]] = []
    for idx, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("[") or line.startswith(">"):
            continue
        m = re.match(r"^([A-Za-z0-9_ ()/-]{1,20}):\s*(.+)$", line)
        if m:
            out.append((m.group(1).strip(), m.group(2).strip()))
        else:
            out.append((f"L{idx}", line))
    return out


def normalize_ip(raw_ip: str) -> str:
    if not raw_ip:
        return ""
    key = re.sub(r"[^a-z0-9]", "", raw_ip.lower())
    if key in IP_ALIASES:
        return IP_ALIASES[key]
    raise ValueError(f"Unknown --ip value '{raw_ip}'. Use ip1, ip2, or ip3.")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="US YouTube Cinema Director v2.0 — 9-Dimensional Pre-Shoot Auditor"
    )
    parser.add_argument("--ip", default="", help="Channel IP lock: ip1 (Look Up Human), ip2 (Not First Human), ip3 (Quiet Now Human).")
    parser.add_argument("--title", default="", help="YouTube title to lint.")
    parser.add_argument("--thumb", default="", help="Thumbnail text (paired with --title).")
    parser.add_argument("--hook", default="", help="Opening 15-second hook sentence(s) to score.")
    parser.add_argument("--storyboard", default="", help="Path to markdown storyboard with shot table.")
    parser.add_argument("--script", default="", help="Optional path to spoken script lines txt/md for US TV crisp-dialogue check.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    if not any((args.title, args.hook, args.storyboard, args.script)):
        parser.print_help()
        return 1

    try:
        ip_key = normalize_ip(args.ip)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1

    out: Dict = {}
    if args.title:
        out["packaging"] = lint_title_thumb(args.title, args.thumb)
    if args.hook:
        out["hook"] = score_hook(args.hook)

    quoted_fallback: List[Tuple[str, str]] = []
    if args.storyboard:
        p = pathlib.Path(args.storyboard).expanduser().resolve()
        if not p.is_file():
            print(f"ERROR: Storyboard file not found: {p}", file=sys.stderr)
            return 1
        sb = audit_storyboard(p, ip_key=ip_key)
        quoted_fallback = sb.pop("_quoted_lines", [])
        out["storyboard_audit"] = sb

    if args.script:
        sp = pathlib.Path(args.script).expanduser().resolve()
        if not sp.is_file():
            print(f"ERROR: Script file not found: {sp}", file=sys.stderr)
            return 1
        out["dialogue_craft"] = audit_dialogue(parse_script_lines_file(sp), str(sp))
    elif quoted_fallback:
        out["dialogue_craft"] = audit_dialogue(quoted_fallback, "storyboard quoted dialogue")

    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if "packaging" in out:
        pk = out["packaging"]
        print(f"=== [1] TITLE + THUMBNAIL AUDIT (Score: {pk['score']}/100) ===")
        print(f"  Title ({pk['chars']} chars): {pk['title']}")
        if pk["thumb"]:
            print(f"  Thumb: {pk['thumb']}")
        for g in pk["good"]:
            print(f"  [OK]   {g}")
        for i in pk["issues"]:
            print(f"  [FIX]  {i}")

    if "hook" in out:
        hk = out["hook"]
        print(f"\n=== [2] HOOK AUDIT: {hk['band']} ({hk['verdict_score']}/100, {hk['word_count']} words) ===")
        print("  " + " | ".join(f"{k}:{v}" for k, v in hk["properties"].items()))
        print(f"  Weakest link: {hk['weakest_property']} -> {hk['fix_hint']}")

    if "storyboard_audit" in out:
        sb = out["storyboard_audit"]
        print(f"\n=== [3] ANTI-GREEN-SCREEN GROUNDING AUDIT ===")
        print(f"  File: {sb['file']} | IP lock: {sb['ip_checked']}")
        print(
            f"  2+ Grounding Anchors: {sb['grounded_2plus_anchors']}/{sb['character_shots']} "
            f"({sb['grounding_score_pct']}%)"
        )
        print(
            f"  Core Physical Action (contact/prop or locomotion): "
            f"{sb['core_physical_action_shots']}/{sb['character_shots']} "
            f"({sb['core_physical_action_pct']}%)"
        )
        print(f"  Sticker-Risk Shots ({sb['sticker_risk_count']}):")
        for r in sb["sticker_risk_shots"]:
            print(
                f"    - {r['shot_id']} ({r['type']}) | anchors={r['anchors'] or ['NONE']} "
                f"| core_action={r['has_core_physical_action']} | passive={r['has_passive_cue']}"
            )

        print(f"\n=== [4–8] PRE-SHOOT MINEFIELD SCAN ===")
        print(
            f"  Pacing: {sb['total_shots']} shots | {sb['total_sec']}s total | "
            f"avg {sb['avg_shot_sec']}s/shot | B-Roll {sb['broll_shots']} shots ({sb['broll_sec']}s = {sb['broll_pct']}%)"
        )
        sections = [
            ("Pacing / Ratio Notes", sb["pacing_notes"]),
            ("Adjacent Duplicate Anchors (Snap-Back)", sb["adjacent_duplicate_anchors"]),
            ("Mixed-Voice Shots", sb["mixed_voice_shots"]),
            ("IP Cross-Contamination", sb["ip_cross_contamination"]),
            ("Alien Back Glow Violations", sb["alien_back_glow"]),
            ("Garbled On-Screen Text Risks", sb["garbled_text_risks"]),
            ("Single-Frame Element Overload", sb["frame_overload"]),
            ("Anachronisms & Physics Errors", sb["anachronism_and_physics"]),
            ("YouTube Monetization / Throttling Risks", sb["monetization_risk"]),
            ("AI-Collapse Camera Violations", sb["camera_violations"]),
        ]
        for title, items in sections:
            status = "PASS (0)" if not items else f"FLAG ({len(items)})"
            print(f"  [{status}] {title}")
            for it in items:
                print(f"      - {it}")

    if "dialogue_craft" in out:
        dc = out["dialogue_craft"]
        print(f"\n=== [9] US TV CRISP DIALOGUE AUDIT ===")
        print(f"  Source: {dc['source']} | Lines: {dc['lines_checked']} | Avg words/line: {dc['avg_words_per_line']}")
        if not dc["long_monologues_gt35w"]:
            print("  [PASS (0)] Long Monologues (>35 words)")
        else:
            print(f"  [FLAG ({len(dc['long_monologues_gt35w'])})] Long Monologues (>35 words)")
            for m in dc["long_monologues_gt35w"]:
                print(f"      - {m}")
        if not dc["translationese_hits"]:
            print("  [PASS (0)] Translationese / Filler Openings")
        else:
            print(f"  [FLAG ({len(dc['translationese_hits'])})] Translationese / Filler Openings")
            for t in dc["translationese_hits"]:
                print(f"      - {t}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
