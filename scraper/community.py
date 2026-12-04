"""Community sigs.md parser for bootstrapping SIG metadata.

Fetches the OTel community ``sigs.md`` once per session and extracts the
Google Doc meeting-notes URL and the first repository URL for each SIG.
This module is used only to bootstrap missing metadata.md files; it is
NOT called on every scraper run.

``sigs.md`` is auto-generated in the community repo and has one
``### <Name>`` heading per SIG followed by bullets such as::

    - **Meeting notes:** [Google Doc](https://docs.google.com/document/d/<id>)
    - **Repositories:** [org/repo](https://github.com/org/repo), [...](...)

The community README tables used to carry the same links but no longer do.
"""

from __future__ import annotations

import re
from typing import NamedTuple

import requests

SIGS_URL = "https://raw.githubusercontent.com/open-telemetry/community/main/sigs.md"

# "### <Name>" heading that starts a SIG section
_SIG_HEADING_RE = re.compile(r"^###\s+(.+?)\s*$")

# "## <Group>" heading (or "#") that ends the current SIG section
_GROUP_HEADING_RE = re.compile(r"^#{1,2}\s")

# "- **Label:** value" bullet; label is captured without the trailing colon
_BULLET_RE = re.compile(r"^\s*[-*]\s+\*\*([^*]+?):\*\*\s*(.*)$")

# First Google Doc URL in a bullet value
_GDOC_URL_RE = re.compile(r"\((https://docs\.google\.com/[^)\s]+)\)")

# First link URL in a bullet value
_LINK_URL_RE = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")

# Markdown link: keep the text, drop the URL (its "https:" would break the colon split)
_MD_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")

# Parenthetical qualifier, e.g. "Communications (Website, Documentation, etc.)"
_PARENS_RE = re.compile(r"\([^)]*\)")

# Used to strip inline HTML from headings (e.g. anchor tags, <sup>)
_HTML_RE = re.compile(r"<[^>]+>")

# HTML entities (e.g. &nbsp;)
_ENTITY_RE = re.compile(r"&\w+;")

# Special characters to strip when building a slug key (keep word chars, spaces, hyphens)
_NONWORD_RE = re.compile(r"[^\w\s-]")

# Collapse whitespace
_SPACE_RE = re.compile(r"\s+")


# Meeting slugs whose names don't line up with the sigs.md headings.
# Key: slug key (lower-case), matched exactly or as a prefix followed by "-".
# Value: full-name key of the sigs.md section (see _name_to_full_key).
# Checked before the generic matching in get_sig_info(); longest alias first.
SLUG_ALIASES: dict[str, str] = {
    "agent-management-wg": "opamp",
    "cc-sig": "c-sdk",
    "cicd-semconv": "semantic-conventions-cicd",
    "client-sig": "client-instrumentation",
    "community-demo-app": "community-demo-application",
    "dart-flutter": "dart-and-flutter-sdk",
    "entities-sig": "specification-entities",
    "erlang": "erlangelixir-sdk",
    "event-wg": "specification-logs",
    "faas": "functions-as-a-service",
    "genai": "semantic-conventions-and-instrumentation-genai",
    "go-compile-time-instrumentation": "golang-compile-time-instrumentation",
    "go-sig": "golang-sdk",
    "k8s-semantic-convention": "semantic-conventions-k8s",
    "llm-semantic-convention": "semantic-conventions-and-instrumentation-genai",
    "log-sig": "specification-logs",
    "net-sig": "net-sdk",
    "networking": "network",
    "opentelemetry-net-auto-instrumentation": "net-automatic-instrumentation",
    "opentelemetry-php": "php-sdk",
    "opentelemetry-profiling": "profiling",
    "opentelemetry-specification-sig-maintainers-sync": (
        "specification-general-otel-maintainers-sync"
    ),
    "prometheus": "prometheus-interoperability",
    "resources-and-entities": "specification-entities",
    "sampling-sig": "specification-sampling",
    "semantic-convention-sig": "semantic-conventions-general",
    "semantic-convention-tooling": "semantic-conventions-tooling",
    "service-and-deployment-semconv": "semantic-conventions-service-and-deployment",
    "sig-injector": "injector",
    "sig-security": "security",
    "system-sem-conv-stability": "semantic-conventions-system-metrics",
    # Localization teams: "<lang>-Localization-SIG-Communications"
    "bn-localization": "bengali",
    "zh-cn-localization": "chinese",
    "fr-fr-localization": "french",
    "ja-ja-localization": "japanese",
    "pl-pl-localization": "polish",
    "pt-br-localization": "portuguese",
    "ro-ro-localization": "romanian",
    "es-es-localization": "spanish",
    "es-localization": "spanish",
    "uk-ua-localization": "ukrainian",
}


def _alias_target(target: str) -> str:
    """Return the sigs.md key aliased by the slug key ``target``, or ""."""
    for alias in sorted(SLUG_ALIASES, key=len, reverse=True):
        if target == alias or target.startswith(alias + "-"):
            return SLUG_ALIASES[alias]
    return ""


class SigInfo(NamedTuple):
    """Links for one SIG; either field is "" when sigs.md has none."""

    meeting_notes_url: str = ""
    repository_url: str = ""


# Module-level cache: populated on first lookup
_cache: dict[str, SigInfo] | None = None


def _clean_name(name: str) -> str:
    """Strip Markdown links, HTML, entities and parentheticals from a SIG name."""
    text = _MD_LINK_RE.sub(r"\1", name)
    text = _HTML_RE.sub("", text)
    text = _ENTITY_RE.sub(" ", text)
    return _PARENS_RE.sub("", text).strip()


def _slugify(text: str) -> str:
    """Apply the same slug normalisation as sheet.sanitize_sig_name()."""
    text = _NONWORD_RE.sub("", text)
    return _SPACE_RE.sub("-", text.strip()).lower()


def _name_to_key(name: str) -> str:
    """Derive a normalised slug key from a SIG name.

    Examples:
      'Java: SDK + Instrumentation'                     → 'java'
      'Semantic Conventions: General'                   → 'semantic-conventions'
      'Communications (Website, [Docs](https://…), etc.)' → 'communications'
    """
    text = _clean_name(name)
    # Use only the part before the first colon (e.g. "Java" from "Java: SDK + …")
    if ":" in text:
        text = text.split(":")[0].strip()
    return _slugify(text)


def _name_to_full_key(name: str) -> str:
    """Slug key for the whole SIG name, e.g. '.NET: SDK' → 'net-sdk'.

    Lets slugs such as 'NET-SDK-SIG' reach '.NET: SDK' rather than the first
    SIG that shares the short key 'net' ('.NET: Automatic Instrumentation').
    """
    return _slugify(_clean_name(name))


def _parse_sigs(text: str) -> dict[str, SigInfo]:
    """Return a key → SigInfo mapping parsed from sigs.md.

    Each SIG is stored under its short key (name before the first colon) and
    its full-name key. SIGs without a Google Doc meeting-notes link are
    skipped. When several SIGs share a key (e.g. every "Semantic Conventions: …"
    section), the first one wins; sigs.md lists the general group SIG first.
    """
    sig_map: dict[str, SigInfo] = {}
    name = ""
    notes_url = ""
    repo_url = ""

    def flush() -> None:
        if not name or not notes_url:
            return
        for key in (_name_to_key(name), _name_to_full_key(name)):
            if key and key not in sig_map:
                sig_map[key] = SigInfo(notes_url, repo_url)

    for line in text.splitlines():
        heading = _SIG_HEADING_RE.match(line)
        if heading or _GROUP_HEADING_RE.match(line):
            flush()
            name = heading.group(1) if heading else ""
            notes_url = repo_url = ""
            continue
        if not name:
            continue
        bullet = _BULLET_RE.match(line)
        if not bullet:
            continue
        label = bullet.group(1).strip().lower()
        value = bullet.group(2)
        if label == "meeting notes" and not notes_url:
            m = _GDOC_URL_RE.search(value)
            if m:
                notes_url = m.group(1)
        elif label in ("repositories", "repository") and not repo_url:
            m = _LINK_URL_RE.search(value)
            if m:
                repo_url = m.group(1)
    flush()
    return sig_map


def _load(sigs_url: str = SIGS_URL) -> dict[str, SigInfo]:
    """Fetch and parse sigs.md; return empty dict on any network error."""
    try:
        resp = requests.get(sigs_url, timeout=15)
        resp.raise_for_status()
    except requests.RequestException:
        return {}
    return _parse_sigs(resp.text)


def get_sig_info(slug: str, sigs_url: str = SIGS_URL) -> SigInfo:
    """Return the meeting-notes and repository URLs for the given SIG slug.

    Fetches and caches sigs.md on the first call. Returns an empty SigInfo
    if no match is found or if sigs.md cannot be fetched.

    A slug listed in SLUG_ALIASES resolves to its aliased sigs.md section
    when that section is present. Otherwise the first rule that matches any
    key wins:
    1. Exact match: slug key == name key (e.g. 'go' == 'go')
    2. Prefix match: slug starts with name key + '-' (e.g. 'go-sig' → 'go');
       longest key first, so 'net-sdk-sig' → 'net-sdk' before 'net'
    3. Reverse prefix: name key starts with slug + '-' (e.g. 'collector' in
       'collector-sig'); shortest key first, so the closest name wins
    """
    global _cache
    if _cache is None:
        _cache = _load(sigs_url)

    target = slug.lower()
    aliased = _cache.get(_alias_target(target))
    if aliased:
        return aliased

    exact = _cache.get(target)
    if exact:
        return exact

    by_length = sorted(_cache.items(), key=lambda item: len(item[0]))
    for key, info in reversed(by_length):
        if target.startswith(key + "-"):
            return info
    for key, info in by_length:
        if key.startswith(target + "-"):
            return info

    return SigInfo()


def get_meeting_notes_url(slug: str, sigs_url: str = SIGS_URL) -> str:
    """Return the Google Doc meeting-notes URL for the given SIG slug, or ""."""
    return get_sig_info(slug, sigs_url).meeting_notes_url
