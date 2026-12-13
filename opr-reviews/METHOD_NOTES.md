# OpenPaperReviewer method-review notes (seed list, from the batch runs)

Reminder: after round 3 finishes (or work stops on the limit), raise a session with the user to review
the process, methods, code, and what is superfluous.

Observations so far:
- Headline-severity rule in rubric/validator drives post-hoc changes to severity, verdict or headline flag
  (>=9 of 30 in rounds 1-2, many more in round 3); direction varies (softening and hardening).
- Phase 7 is meant to run in a fresh context, but general-purpose agents have no sub-agent tool, so it never does.
- `--posting` always fails on 00_extraction.md reproducing the abstract (by design) — check whether that's the right design.
- Supplementary material is usually missing from arXiv; many Cannot Evaluate claims. Method has no step to fetch
  published-version SI or to flag "decisive evidence in SI".
- Figure values read by eye from rendered pages: least reliable verdicts; no step records reading uncertainty or
  a figure-digitizing tool.
- Citation verification limited by publisher blocks (APS 403/Cloudflare, Springer, IEEE, OSTI); many "partial".
- Selection: 3 non-experimental papers slipped in (theory, review article, 2020 published paper reposted).
- Cost: ~260-360k tokens and 15-27 min per review; 5 concurrent -> ~16-20 reviews per 5-hour window.
- Agent self-corrections repeatedly found: wrong DOIs it entered, misquoted figure values, wrong page numbers.
- run.json/prompt.md record batch context only roughly ("batch of 10" in rounds 1-2).
- An agent wrote a made-up author name in Phase 1 (2611.37817) and fixed it later; the method has no check that review-side author names come from a fetched record.
- Review dates: brief4 hardcodes 2026-12-12; reviews started on later days record the wrong date. Fix: take date from the system at run time.
- Retraction checks run only on the paper's references; a review's own outside sources are checked late (one retracted source caught only in Phase 7 of 2611.16234). Run notices on the review's sources in Phase 4.
