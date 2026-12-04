# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This tool downloads OpenTelemetry SIG meeting transcripts from Zoom recording pages. It discovers recordings from the LFX platform's public meetings API and the (retiring) public Google Spreadsheet of OTel SIG recordings, then uses Playwright to scrape each Zoom recording page and extract the transcript, saving it as a plain-text file organized by SIG name and date. It also fetches meeting notes (attendees + agenda) from Google Docs and generates AI summaries via Claude (Haiku).

## Commands

```bash
# Install dependencies and Playwright browser
make install

# Fetch transcripts from the start of the current month
make fetch

# Fetch transcripts since a specific date
make fetch SINCE=2026-02-01

# Fetch transcripts within a date range
make fetch BETWEEN=2026-01-01/2026-02-28

# Fetch a specific SIG only (substring match; prompts if ambiguous)
make fetch SIG=collector
make fetch SINCE=2026-02-01 SIG=go

# Run directly with uv
uv run python main.py --since 2026-02-01
uv run python main.py --between 2026-01-01 2026-02-28
uv run python main.py --sig collector
uv run python main.py --since 2026-02-01 --sig go
```

## Architecture

The pipeline has three stages:

1. **Discovery** — two sources, merged by `main.py` (the LFX record wins when both cover the same SIG+date):
   - **`scraper/lfx.py`** — The primary source. Calls the LFX platform's public `/public/meetings/opentelemetry/past` API (the data behind https://zoom-lfx.platform.linuxfoundation.org/meetings/opentelemetry). Skips records flagged `restricted` or non-public, since the output is a public site. The API only returns roughly the last few weeks, and its `duration` is the scheduled length, not the recording length.
   - **`scraper/sheet.py`** — The legacy Google Sheet (`SHEET_CSV_URL`), still used for older history while it exists. Parses it into `Meeting` dataclasses and filters by date range. Column detection is case-insensitive and tries multiple synonyms (e.g., `name`/`sig`/`topic` for the SIG name), falling back to any header whose last word is `name` (the sheet's first header cell now carries a banner pointing to LFX). `_CANONICAL_SLUGS` normalizes slugs for SIGs that appear under multiple names (e.g. `OpenTelemetry-CC-SIG` → `CC-SIG`).

2. **`scraper/zoom.py`** — Uses a Playwright `Page` to navigate to each Zoom recording URL. Zoom serves two variants of the recording player, and both must be supported: a newer one (`[data-testid='transcript-list']`, items keyed by `data-row`, windowed to ~100 items in the DOM) and the `oldStyle` one (`ul.transcript-list` inside `.transcript-container .zm-scrollbar__wrap`, items keyed by an `id="transcript-list-item-N"` suffix). It scrolls the transcript container in steps and snapshots every `.transcript-list-item` at each step, so a windowed list is still collected in full. Raises `ZoomScrapeError` for known failure modes (password-protected, expired, no transcript).

3. **`scraper/transcript.py`** — Parses the collected `.transcript-list-item` HTML with BeautifulSoup into `"Speaker Name MM:SS utterance"` lines (text from `.text-inner` in the newer player, `.timeline .text` in `oldStyle`), merging mid-sentence continuation items into the previous line. Falls back to the legacy `<ul class="transcript-list">` `<li class="speaker">` layout.

Supporting modules:

- **`scraper/gdoc.py`** — Fetches the Markdown export of a Google Doc and extracts attendees and agenda for a given meeting date. Called during transcript processing when a `metadata.md` meeting-notes URL is present.
- **`scraper/community.py`** — Fetches the OTel community `sigs.md` once per session to bootstrap `metadata.md` files by mapping SIG slugs to their Google Doc meeting-notes URL and first repository URL.
- **`scraper/transcript_io.py`** — Shared I/O helpers: `parse_header()`, `parse_reference()`, and the `SEPARATOR` constant. Used by `build_site.py` and `generate_summaries.py`.

**`main.py`** orchestrates the pipeline: fetches all date-range meetings, then runs `_resolve_sig()` when `--sig` is given. Before matching, the filter is looked up in `_SIG_ALIASES` (e.g. `gc` → searches for `"gc"` in the slug, `semconv` → `semantic-convention`/`semconv`/`sem-conv`); unrecognised values are used as-is. If the (expanded) terms match multiple SIG slugs it prints a numbered list and prompts the user to pick one interactively. After disambiguation it filters to the chosen slug, then processes recordings with one fresh Playwright browser context per recording (to avoid session state leakage), skipping already-downloaded transcripts, and writing output to `docs/content/{sig-slug}/YYYY-MM-DD/transcript.md`. Meeting notes are fetched from Google Docs and written to `meeting-notes.md` alongside the transcript.

## Output Structure

`docs/content/` is the single source of truth — `main.py` writes there directly and `build_site.py` reads from there (no copy step).

```
docs/content/
  {SIG-Slug}/
    metadata.md          # Stable SIG metadata (Meeting Notes URL, Repository URL)
    YYYY-MM-DD/
      transcript.md      # Header + ## Zoom Recording Transcript
      meeting-notes.md   # Attendees + Agenda (optional, only if non-empty)
      summary.md         # AI summary (optional, generated by generate_summaries.py)
```

Slug is generated from the SIG name by stripping special characters and replacing spaces with hyphens. `_CANONICAL_SLUGS` in `sheet.py` then remaps certain slugs to a canonical form so that SIGs recorded under multiple names in the spreadsheet share one directory:

| Raw slug | Canonical slug |
|----------|----------------|
| `OpenTelemetry-CC-SIG` | `CC-SIG` |
| `GC-Project-Management-EU` | `Governance-Committee` |
| `FaaS-WG` | `FAAS-WG` |
| `GO-SIG` | `Go-SIG` |
| `eBPF-Instrumentation` | `eBPF-instrumentation` |

Slugs that differ only in letter case must always be merged this way: they collide on case-insensitive filesystems (macOS), leaving files that show as modified and can't be restored.

To merge a new SIG, move its existing transcript files into the canonical directory and add an entry to `_CANONICAL_SLUGS`.
