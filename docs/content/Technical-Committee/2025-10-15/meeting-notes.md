## Meeting Notes

### Attendees
- Tigran
- Liudmila
- David
- Armin
- Reiley
- Josh M

### Agenda
- Community triage - Fuzz testing [https://github.com/open-telemetry/community/issues/3054](https://github.com/open-telemetry/community/issues/3054)
  - Primarily noise
    - Seems useful based on [https://opentelemetry.io/blog/2024/fuzzing-audit-results/](https://opentelemetry.io/blog/2024/fuzzing-audit-results/)
    - OSS security recommendation depends on Fuzz testing being enabled
    - Badge shows up on collector readme
  - TC is not the right owner - maintainers should be - we're the contact because of limitations
  - Good solution
    - Per-repo contact list
    - File them as issues on the repo
    - TC recommends to enable Fuzz testing, but the tool and config is up to maintainers
    - As a TC we can facilitate creating email lists, but are not responsible for individual repos / triage / resolution
    - Ask Go maintainers (who have tool enabled) to assess and share findings with other maintainers
      - Currently, OSS-Fuzz supports C/C++, Rust, Go, Python, Java/JVM, and JavaScript code. Other languages supported by [LLVM](https://llvm.org) may work too. OSS-Fuzz supports fuzzing x86_64 and i386 builds.
- SQLCommenter ([https://github.com/open-telemetry/opentelemetry-specification/issues/2279](https://github.com/open-telemetry/opentelemetry-specification/issues/2279))
  - [Tigran] ~~I was supposed to post a proposal last week, but didn't.~~ Closed now.
- Please review [Specification + Protocol Maintainer proposal](https://docs.google.com/document/d/1xQ2TSYiXvIgpjLLq_Yt15qO0eiVkcx1bZoDornQMcVk/edit?tab=t.d9opolh656g6) (offline)
