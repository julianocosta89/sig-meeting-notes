## Meeting Notes

### Attendees
- Matt

### Agenda
- Review for this meeting
  - [https://github.com/open-telemetry/semantic-conventions-genai/issues/249](https://github.com/open-telemetry/semantic-conventions-genai/issues/249)
  - [https://github.com/open-telemetry/semantic-conventions-genai/issues/729](https://github.com/open-telemetry/semantic-conventions-genai/issues/729)
  - Message types
    - Make role optional: [https://github.com/open-telemetry/semantic-conventions-genai/issues/727](https://github.com/open-telemetry/semantic-conventions-genai/issues/727) (not all messages have role across providers)
    - Add discriminator to `ChatMessage` - [https://github.com/open-telemetry/semantic-conventions-genai/issues/728](https://github.com/open-telemetry/semantic-conventions-genai/issues/728) (some messages don't have parts and need different properties)
- All but discriminator optional [https://github.com/open-telemetry/semantic-conventions-genai/pull/688](https://github.com/open-telemetry/semantic-conventions-genai/pull/688)
  - Related side-quest: don’t differentiate missing from null
- Tool call response [https://github.com/open-telemetry/semantic-conventions-genai/pull/676](https://github.com/open-telemetry/semantic-conventions-genai/pull/676)
  - Felix is not responding, should we take over?
  - AI: Liudmila to re-send with Felixes commits
  - [aaron] #676 approach with one attribute and nested keys, vs two attributes directly on span
    - [trask] better to keep them together logically for routing and upload etc
