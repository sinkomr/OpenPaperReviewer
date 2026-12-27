# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Chiles et al., WSi microwire detectors (2020) | full_text (arXiv:2002.12858, re-fetched) | error | unsupported | removed; it says nothing about pulse amplitude versus power. D-01 and synthesis I-2 now rest on C-003 and the paper pp. 7-8 |
| C-018 | Erratum to Wang et al., APL 129, 199901 (2026) | metadata | could not open (publisher page 403) | — | kept as unverified; no verdict depends on it |

Valid: C-001 to C-014, C-016, C-017 (16 sources). C-016 (ref. 2) and C-017 (ref. 47) were cited in the review without an entry and were added. The record lookup on C-001 to C-015 gave 13 matches and 2 year differences (C-003, C-005: arXiv year against journal year), not errors. C-009 and C-013 quotations were replaced by ones that support the statement they are cited for. Re-fetched for this check: C-001, C-003, C-012, C-015; others checked against the reviewer's saved copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 (Contradicted) | peak +0.30 ns, centroid +0.38 ns | +0.30, +0.37 ns | own pixel extraction, Fig. 3a at 600 dpi, 440 px/ns: peaks 59.74 and 60.04 ns; centroids 59.76 and 60.13 ns (tail cut near 60.57 ns) | yes |
| B-03 | rise and fall to 30% ≈0.2-0.25 ns; 10.1 K dips to 27%, returns to 38% | consistent | read from Fig. 2b: 0.85/3.15 = 0.27; 1.2/3.15 = 0.38 | yes |
| D-02 | 1.1 × 10^4 photons for 4.3 fJ | 1.15 × 10^4 | 4.3 fJ / (2.33 eV = 0.373 aJ) | yes |
| D-06 | 21% of incident | 21.5% | 4.3 / (50 nW / 2.5 MHz = 20 fJ) | yes |
| B-06 | 44 pH; 0.37 nH; 1 and 9 ps | same | ℏ·417/(π·1.99 meV); ×8.4; ln(10/3)·L/450 Ω and /50 Ω | yes |
| B-08 | 89%, 48% | 88.6%, 48.1% | 3500/3950; 417/867 | yes |
| C-07 | model ratio 3.1; data 2.1 to 3.2 | same | 545/175, 320/100; 472/220, 372/115 | yes |
| C-08 | 102 and 319 ps | same | 72·√(1+12.25·0.05²) / (1−T/13.1) | yes |
| C-10 | 75-220 ps | 75, 221 ps | 2.355·4.83 mV·0.35 ns / (53 or 18 mV) | yes (inputs are assumptions) |
| E-02 | volume ratio 70-140 | 68-137 | (950/100 to 950/50) × 36/5 | yes |

## 3. Quotations

All 46 claim texts were matched mechanically: 41 exact, 1 as words only (C-10, symbols), 4 not found (B-01, C-07, E-01, E-03). The four were checked by hand: they differ only by line-break hyphenation and are verbatim. None mislocated among Major findings.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json`. The extraction listed eight headline claims and the registry and synthesis seven; the eighth (reset time against low-Tc, E-03) is in neither abstract nor summary, and a note now says so.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The limitation is stated (pp. 6, 9); limited bandwidth only broadens a pulse, so sub-ns is an upper bound; τ30 of the output pulse is how ref. 14 reads dead time | only the first part | answered with evidence; verdict and Major kept: the sub-ns scale is likely, but 206 and 268 ps are given unqualified as device reset times and recovery was not measured | — |
| D-01 | Amplitude keeps growing with power at 170 nW, unlike a single-photon nanowire | partly, with a source that did not support it | answered with evidence (Poisson check of the two switching fractions; source replaced); verdict and Major kept | — |
| D-02 | The paper calls the extrapolated onset non-intrinsic and words the scaling conditionally ("If the present threshold…") | yes, in the block | none: "roughly 10^4 or more" is still stated as the response threshold on p. 3 with no data below 1.1 × 10^4 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-015 cited for amplitude being independent of power; it does not say so | removed; C-003 and paper pp. 7-8 | group_D, synthesis, citations | D-01 | no |
| 2 | Upper-bound reply to the reset-time finding not addressed | added | group_B, synthesis | B-03 | no |
| 3 | Ref. 2 and ref. 47 cited without entries; ref. 2 not opened | opened, entries C-016, C-017; erratum C-018 | group_C, synthesis, citations | C-11 | confidence Low to Medium |
| 4 | Verification recorded as "all" with an unopened erratum mentioned | "partial" | synthesis, run.json | — | no |
| 5 | Weak supporting quotations for C-009, C-013 | replaced | citations | A-07, B-01, E-10 | no |
| 6 | Headline-claim count differed between extraction and registry | note added | extraction | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-015 appears only as removed in the sources table and here).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 (erratum to ref. 47): only the statement that the erratum exists. No verdict or severity rests on it.
