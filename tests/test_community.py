"""Tests for scraper/community.py — sigs.md parsing and slug lookup."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

import scraper.community as community
from scraper.community import (
    SigInfo,
    _name_to_full_key,
    _name_to_key,
    _parse_sigs,
    get_meeting_notes_url,
    get_sig_info,
)

# ---------------------------------------------------------------------------
# Minimal sigs.md fixture in the community repo's auto-generated format
# ---------------------------------------------------------------------------

_SAMPLE_SIGS = """\
# OpenTelemetry Special Interest Groups

<!-- This file is auto-generated. To make changes, see CONTRIBUTING.md#updating-sig-information. -->

This page contains detailed information for all OpenTelemetry Special Interest Groups (SIGs).

## Specification SIGs

### Semantic Conventions: General

- **Meeting time:** Monday at 08:00 PT
- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/semconv-doc-id)
- **Slack channel:** [#otel-semantic-conventions](https://cloud-native.slack.com/archives/C041APFBYQP)
- **Repositories:** [open-telemetry/semantic-conventions](https://github.com/open-telemetry/semantic-conventions), [open-telemetry/semantic-conventions-conformance](https://github.com/open-telemetry/semantic-conventions-conformance)
- **Governance Committee liaison:** [Someone](https://github.com/someone)

### Semantic Conventions: K8s

- **Meeting time:** Every other Tuesday at 07:30 PT
- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/k8s-doc-id)
- **Slack channel:** [#otel-k8s-semconv-sig](https://cloud-native.slack.com/archives/C07Q1L0FGKX)

### Policies

- **Meeting time:** tbd
- **Slack channel:** [#otel-policies](https://cloud-native.slack.com/archives/C000)

## Implementation SIGs

### Collector

- **Meeting time:** Wednesday at 09:00 PT
- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/collector-doc-id)
- **Repositories:** [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector)

### Go: SDK + Automatic Instrumentation

- **Meeting time:** Tuesday at 08:00 PT
- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/go-doc-id)
- **Repositories:** [open-telemetry/opentelemetry-go](https://github.com/open-telemetry/opentelemetry-go)

### Java: SDK + Instrumentation

- **Meeting time:** Thursday at 09:00 PT
- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/java-doc-id)
- **Repositories:** [open-telemetry/opentelemetry-java](https://github.com/open-telemetry/opentelemetry-java), [open-telemetry/opentelemetry-java-instrumentation](https://github.com/open-telemetry/opentelemetry-java-instrumentation)

### .NET: Automatic Instrumentation

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/dotnet-auto-doc-id)
- **Repositories:** [open-telemetry/opentelemetry-dotnet-instrumentation](https://github.com/open-telemetry/opentelemetry-dotnet-instrumentation)

### .NET: SDK

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/dotnet-sdk-doc-id)
- **Repositories:** [open-telemetry/opentelemetry-dotnet](https://github.com/open-telemetry/opentelemetry-dotnet)

## Cross-Cutting SIGs

### Communications (Website, [Documentation](https://opentelemetry.io/docs/), etc.)

- **Meeting time:** Monday at 10:00 PT
- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/comms-doc-id)
- **Repositories:** [open-telemetry/opentelemetry.io](https://github.com/open-telemetry/opentelemetry.io)
"""


class TestNameToKey:
    def test_simple_name(self) -> None:
        assert _name_to_key("Go") == "go"

    def test_colon_prefix(self) -> None:
        assert _name_to_key("Java: SDK + Instrumentation") == "java"

    def test_multi_word_prefix(self) -> None:
        assert _name_to_key("Semantic Conventions: Telemetry Schema") == "semantic-conventions"

    def test_markdown_link_url_colon_is_ignored(self) -> None:
        name = "Communications (Website, [Documentation](https://opentelemetry.io/docs/), etc.)"
        assert _name_to_key(name) == "communications"

    def test_parenthetical_dropped(self) -> None:
        assert _name_to_key("Bengali (bn)") == "bengali"

    def test_strips_html_tags(self) -> None:
        name = 'Go: SDK<a id="sig-go" href="#sig-go"><sup>🔗</sup></a>'
        assert _name_to_key(name) == "go"

    def test_strips_nbsp_entity(self) -> None:
        assert _name_to_key("Go&nbsp;SIG") == "go-sig"

    def test_hyphenated_name(self) -> None:
        assert _name_to_key("End-User SIG") == "end-user-sig"


class TestNameToFullKey:
    def test_keeps_part_after_colon(self) -> None:
        assert _name_to_full_key(".NET: SDK") == "net-sdk"

    def test_plus_sign_dropped(self) -> None:
        assert _name_to_full_key("Java: SDK + Instrumentation") == "java-sdk-instrumentation"

    def test_name_without_colon(self) -> None:
        assert _name_to_full_key("Collector") == "collector"


class TestParseSigs:
    def test_extracts_sigs_with_notes(self) -> None:
        result = _parse_sigs(_SAMPLE_SIGS)
        assert set(result) == {
            "semantic-conventions",
            "semantic-conventions-general",
            "semantic-conventions-k8s",
            "collector",
            "go",
            "go-sdk-automatic-instrumentation",
            "java",
            "java-sdk-instrumentation",
            "communications",
            "net",
            "net-automatic-instrumentation",
            "net-sdk",
        }

    def test_java_info(self) -> None:
        result = _parse_sigs(_SAMPLE_SIGS)
        assert result["java"] == SigInfo(
            "https://docs.google.com/document/d/java-doc-id",
            "https://github.com/open-telemetry/opentelemetry-java",
        )

    def test_first_repository_is_used(self) -> None:
        result = _parse_sigs(_SAMPLE_SIGS)
        assert (
            result["semantic-conventions"].repository_url
            == "https://github.com/open-telemetry/semantic-conventions"
        )

    def test_first_sig_wins_on_shared_key(self) -> None:
        # "Semantic Conventions: K8s" must not overwrite "Semantic Conventions: General"
        result = _parse_sigs(_SAMPLE_SIGS)
        assert (
            result["semantic-conventions"].meeting_notes_url
            == "https://docs.google.com/document/d/semconv-doc-id"
        )

    def test_sig_without_repositories(self) -> None:
        text = (
            "## Group\n\n### Specification: Sampling\n\n"
            "- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/sampling-id)\n"
        )
        result = _parse_sigs(text)
        assert result["specification"] == SigInfo(
            "https://docs.google.com/document/d/sampling-id", ""
        )

    def test_skips_sig_without_notes(self) -> None:
        result = _parse_sigs(_SAMPLE_SIGS)
        assert "policies" not in result

    def test_bullets_do_not_leak_across_group_heading(self) -> None:
        text = (
            "### Alpha\n\n"
            "- **Meeting time:** Monday\n\n"
            "## Next Group\n\n"
            "- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/stray)\n"
        )
        assert _parse_sigs(text) == {}

    def test_last_section_is_flushed(self) -> None:
        result = _parse_sigs(_SAMPLE_SIGS)
        assert (
            result["communications"].meeting_notes_url
            == "https://docs.google.com/document/d/comms-doc-id"
        )

    def test_empty_text(self) -> None:
        assert _parse_sigs("") == {}

    def test_no_sig_sections(self) -> None:
        assert _parse_sigs("# Just a heading\n\nSome prose.") == {}

    def test_readme_table_is_not_parsed(self) -> None:
        table = (
            "| Name | Meeting Notes |\n|------|---------------|\n"
            "| Go | [Google Doc](https://docs.google.com/document/d/go) |\n"
        )
        assert _parse_sigs(table) == {}


class TestGetSigInfo:
    def setup_method(self) -> None:
        # Reset module-level cache before each test
        community._cache = None

    def _mock_resp(self, text: str = _SAMPLE_SIGS) -> MagicMock:
        mock_resp = MagicMock()
        mock_resp.text = text
        mock_resp.raise_for_status = MagicMock()
        return mock_resp

    def test_fetches_sigs_md(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()) as mock_get:
            get_sig_info("go")
        assert mock_get.call_args.args[0] == community.SIGS_URL
        assert community.SIGS_URL.endswith("/sigs.md")

    def test_exact_slug_match(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            info = get_sig_info("go")
        assert info == SigInfo(
            "https://docs.google.com/document/d/go-doc-id",
            "https://github.com/open-telemetry/opentelemetry-go",
        )

    def test_slug_with_sig_suffix(self) -> None:
        # 'go-sig' is aliased to 'golang-sdk', which the fixture lacks, so the
        # generic prefix match on 'go' is used instead
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            url = get_meeting_notes_url("Go-SIG")
        assert url == "https://docs.google.com/document/d/go-doc-id"

    def test_collector_slug_with_region_suffix(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            url = get_meeting_notes_url("Collector-SIG-EUET")
        assert url == "https://docs.google.com/document/d/collector-doc-id"

    def test_multi_word_slug(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            url = get_meeting_notes_url("Semantic-Conventions-SIG")
        assert url == "https://docs.google.com/document/d/semconv-doc-id"

    def test_more_specific_key_wins(self) -> None:
        # 'net-sdk-sig' must reach '.NET: SDK', not the first '.NET: …' SIG
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            sdk = get_sig_info("NET-SDK-SIG")
            auto = get_sig_info("NET-Automatic-Instrumentation-SIG")
        assert sdk.meeting_notes_url == "https://docs.google.com/document/d/dotnet-sdk-doc-id"
        assert auto.meeting_notes_url == "https://docs.google.com/document/d/dotnet-auto-doc-id"

    def test_exact_short_key_beats_longer_reverse_prefix(self) -> None:
        # 'semantic-conventions' is an exact key; the longer
        # 'semantic-conventions-k8s' must not win through a reverse-prefix match
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            url = get_meeting_notes_url("Semantic-Conventions")
        assert url == "https://docs.google.com/document/d/semconv-doc-id"

    def test_reverse_prefix_prefers_shortest_key(self) -> None:
        text = (
            "### Semantic Conventions and Instrumentation: GenAI\n\n"
            "- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/genai-id)\n\n"
            "### Semantic Conventions: General\n\n"
            "- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/general-id)\n"
        )
        with patch("scraper.community.requests.get", return_value=self._mock_resp(text)):
            url = get_meeting_notes_url("Semantic")
        assert url == "https://docs.google.com/document/d/general-id"

    def test_specific_semconv_slug(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            url = get_meeting_notes_url("Semantic-Conventions-K8s-SIG")
        assert url == "https://docs.google.com/document/d/k8s-doc-id"

    def test_communications_slug(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            info = get_sig_info("Communications-SIG")
        assert info.repository_url == "https://github.com/open-telemetry/opentelemetry.io"

    def test_unknown_slug_returns_empty(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()):
            assert get_sig_info("Unknown-SIG-XYZ") == SigInfo()
            assert get_meeting_notes_url("Unknown-SIG-XYZ") == ""

    def test_cache_is_used_on_second_call(self) -> None:
        with patch("scraper.community.requests.get", return_value=self._mock_resp()) as mock_get:
            get_meeting_notes_url("go")
            get_sig_info("java")
        # requests.get should only be called once despite two lookups
        mock_get.assert_called_once()

    def test_network_error_returns_empty(self) -> None:
        with patch(
            "scraper.community.requests.get",
            side_effect=community.requests.RequestException("timeout"),
        ):
            assert get_meeting_notes_url("go") == ""

    def test_http_error_returns_empty(self) -> None:
        mock_resp = MagicMock()
        mock_resp.raise_for_status.side_effect = community.requests.HTTPError("404")
        with patch("scraper.community.requests.get", return_value=mock_resp):
            assert get_sig_info("go") == SigInfo()

    def test_reverse_prefix_match(self) -> None:
        """key = 'collector-sig', target = 'collector' → key.startswith(target + '-') match."""
        text = (
            "### Collector SIG: Core\n\n"
            "- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/reverse-id)\n"
        )
        with patch("scraper.community.requests.get", return_value=self._mock_resp(text)):
            url = get_meeting_notes_url("collector")
        assert url == "https://docs.google.com/document/d/reverse-id"


_ALIAS_SIGS = """\
## Implementation SIGs

### GoLang: SDK

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/golang-sdk-id)
- **Repositories:** [open-telemetry/opentelemetry-go](https://github.com/open-telemetry/opentelemetry-go)

### GoLang: Compile-Time Instrumentation

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/golang-compile-id)

### .NET: Automatic Instrumentation

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/dotnet-auto-id)

### .NET: SDK

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/dotnet-sdk-id)

## Localization Teams (part of SIG Communications)

### Spanish (es-ES)

- **Meeting notes:** [Google Doc](https://docs.google.com/document/d/spanish-id)
"""


class TestSlugAliases:
    def setup_method(self) -> None:
        community._cache = None

    def _lookup(self, slug: str) -> SigInfo:
        mock_resp = MagicMock()
        mock_resp.text = _ALIAS_SIGS
        mock_resp.raise_for_status = MagicMock()
        with patch("scraper.community.requests.get", return_value=mock_resp):
            return get_sig_info(slug)

    def test_exact_alias(self) -> None:
        assert self._lookup("Go-SIG") == SigInfo(
            "https://docs.google.com/document/d/golang-sdk-id",
            "https://github.com/open-telemetry/opentelemetry-go",
        )

    def test_alias_prefix(self) -> None:
        info = self._lookup("Go-SIG-APAC")
        assert info.meeting_notes_url == "https://docs.google.com/document/d/golang-sdk-id"

    def test_longer_alias_wins(self) -> None:
        info = self._lookup("Go-Compile-Time-Instrumentation-SIG")
        assert info.meeting_notes_url == "https://docs.google.com/document/d/golang-compile-id"

    def test_alias_beats_generic_match(self) -> None:
        # Without the alias, 'net-sig' would prefix-match the first '.NET: …' SIG
        info = self._lookup("NET-SIG")
        assert info.meeting_notes_url == "https://docs.google.com/document/d/dotnet-sdk-id"

    def test_localization_alias(self) -> None:
        info = self._lookup("es-ES-Localization-SIG-Communications")
        assert info.meeting_notes_url == "https://docs.google.com/document/d/spanish-id"

    def test_alias_with_missing_target_falls_back_to_empty(self) -> None:
        # 'sampling-sig' → 'specification-sampling', absent from the fixture
        assert self._lookup("Sampling-SIG") == SigInfo()

    def test_aliases_are_lowercase_slugs(self) -> None:
        for alias, key in community.SLUG_ALIASES.items():
            assert alias == alias.lower() and " " not in alias
            assert key == key.lower() and " " not in key
