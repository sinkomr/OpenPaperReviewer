# Verification log

Done in a fresh context: no (this run had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent; SKILL.md allows this. The checks below were done by re-opening the sources and the paper rather than from memory.)
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). Each was opened in full text in this run (arXiv or accepted-manuscript versions for C-001, C-002, C-003, C-005, C-006; publisher open access for C-004, C-009; preprints C-007, C-008). `scripts/verify_citations.py citations.json` reports 9 matches. Each quotation in `citations.json` was compared with the extracted source text; the statements the review attaches to each source were re-checked against the passages:

- C-001: flip insufficient to separate ANE from demagnetization (Introduction); thin below about 20 nm, thick above about 40 nm (Fig. 5 discussion); demagnetization keeps sign on flipping; Fe penetration depth about 17.3 nm. Confirmed.
- C-002: 22-nm penetration depth, 1.55-eV pump. Confirmed.
- C-003: about 0.002 µB/Mn, 0.35 µV/K, Nernst nearly constant above about 100 G coercivity, tiny moment essential for switching. Confirmed.
- C-004: field-linear Hall five times ordinary, Nernst two orders above ordinary expectation, canting mechanism, field-linearity makes separation from ordinary terms difficult. Confirmed.
- C-005: kagome normal to film on MgO(110)/W, moment up to about 0.042 µB/Mn, feature near 150-175 K, AHE to 10 K, TN about 480-485 K. Confirmed.
- C-006: 0.002-0.05 µB/f.u. in Mn2.4Ga, 10-400 K hysteresis. Confirmed.
- C-007: standalone Pt film emission at 10 K and 7 T comparable to spintronic bilayers; field linear below 3 T; W/Ta opposite polarity to Pt; negligible window background; order-of-magnitude drop to 300 K; modelled gradient varies by about 6% (an increase). Confirmed.
- C-008: x = 0.2-0.65 ribbons; Td about 260 K for x = 0.2; structural transition near 160 K; below Td AFM configuration suppressed in Mn-rich samples. Confirmed.
- C-009: helicity-dependent photocurrents, 80-nm Mn3Sn, room temperature; photon-drag attribution. Confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, B-09, M1 | film ≈ 1.4 penetration depths | 1.36 | 30 nm / 22 nm | yes |
| B-09, M1 | Fe crossover 20-40 nm ≈ 1.2-2.3 penetration depths | 1.16-2.31 | 20/17.3, 40/17.3 | yes (1.36 inside) |
| C-01 | coercive field about 0.4 T | 0.4 | zero crossings at -0.3 and +0.5 T, mean of magnitudes | yes |
| C-01 | remanence about 34% | 0.34 | 1.5 / 4.45 | yes |
| B-02 | 0-T peak about 38% of 7-T peak in Fig. 1c | 0.39 | 1.5 / 3.85 | yes (raw peak, different from Eodd ratio) |
| D-03 | switching within about 3° of 90° | 3.3° | arccos(0.4/7) = 86.7° | yes |
| D-01 | Ex-Ey phase difference about 100° | 100° | Ey max 215° - Ex max 115° | yes |
| D-04 | Eeven sign change would split minima by about 3.6 a.u. | 3.6 | 2 × 1.8 | yes |
| E-02 | easy plane 24% | 0.236 | 2.1 / 8.9 | yes |
| E-02 | hard axis 16% | 0.164 | 0.95 / 5.8 | yes |
| E-04 | drop factors 4.2 and 6.1 | 4.24, 6.11 | 8.9/2.1, 5.8/0.95 | yes, after correction 1 |
| E-06 | slopes about -0.015 then about -0.04 a.u./K | -0.014, -0.038 | (6.3-8.9)/(190-10); (2.1-6.3)/(300-190) | yes, after correction 2 |

Note on E-04: the block first gave 6.2, from the rounded ratio 1/0.16; corrected to 6.1 (correction 1). The synthesis quotes 16% and is unaffected.
Note on E-06: the block first gave the post-kink slope as about -0.05 a.u./K, which is the steepest segment rather than the average; corrected (correction 2). The qualitative statement (steepening above about 190 K) stands.

## 3. Quotations

All 44 claim texts in `claims.json` were compared word by word with the paper's extracted text (normalized for line-break hyphenation and subscripts); every word is present, and the sequence and location were checked against the PDF pages for all 44. All are within 60 words. The quotation from the abstract in `00_extraction.md` was compared in full. No claim text was found to be non-verbatim or mislocated.

## 4. Consistency

Verdict, severity and confidence for all 44 claims were generated into `claims.json` directly from the Phase 3 blocks by script and compared with Appendix A of the synthesis: no differences. Counts: 26 Supported, 10 Partially Supported, 8 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Headline claims (A-02, B-01, B-12, C-01, C-05, D-07, D-08, E-03, F-03) match the synthesis Section 9.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-09 | 30 nm exceeds the penetration depth, and the preserved polarity on flipping (Fig. 1f) itself shows the bulk gradient dominates. | yes, in B-09 and Topic 1: preserved polarity is also what demagnetization radiation gives, so it cannot by itself show the regime; the cited source places 1.4 penetration depths in the competing range. | none |
| B-11 | Mn3X's net moment is about 10^-3 of a ferromagnet's, so demagnetization radiation must be negligible. | yes, in B-11: no moment is measured for this film, films can carry several times the bulk moment [C-005], and the authors' own cited bulk study reports a ferromagnetic-like low-T state for Mn-rich compositions [C-008]; the emitted amplitude is not compared with any reference. The reply is plausible, which is why the verdict is Unsupported (not shown) rather than Contradicted, with Medium confidence. | none |
| B-12 | The combination of zero-field remanence, polarization independence and flip invariance, plus the known large ANE of Mn3X, makes ANE the only sensible mechanism. | yes, in B-12: each property is shared by demagnetization radiation of a locked moment; the verdict credits everything except the specific mechanism. | none |
| C-05 | The 1-nm W cap is fully oxidized, and the field-linear signal is too large for ordinary Nernst in a poor metal like Mn3Ga; the temperature dependence is weaker than in heavy metals. | partly: the review cannot exclude either point because the paper gives no cap characterization or magnitude estimate; the temperature argument is discussed in E-04 (hard-axis drop factor 6.1 vs about 10). Verdict kept at Partially Supported, which already credits the observation. | none |
| D-01 | At 0 T only one remanent state exists, so any angle-dependent signal must come from the octupole; Eeven is negligible at the t = 0 peak. | yes, in D-01: Eeven at φ = 90° is reported comparable to Eodd (Fig. 2d) and also rotates with the crystal; whether it is negligible at the delay used is exactly what the paper does not state (Q-4). | none |
| D-07 | The weak moment is a by-product of the octupole; saying the octupole controls the emission is the standard language of the field. | yes, in D-07: the review accepts that the emitting order parameter is the easy-plane order (octupole with its locked moment) and narrows only the "rather than net magnetization" contrast, which the abstract makes explicitly. | none |
| D-08 | Fig. 2c already shows contact-free zero-field readout of the two states. | yes: the strongest reading credits exactly that at 10 K. | none |
| F-01 | The film's 10-K hysteresis and anisotropy show the antichiral state survives. | yes, in F-01: these are also consistent with a weakly ferromagnetic easy-plane state; no magnetometry is given. | none |
| F-03 | The abstract's conclusion is a fair summary of all the above. | yes, as a narrower form in F-03. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 drop factor for hard axis stated as 6.2 | 6.1 (5.8/0.95) | 03_scrutiny/group_E.md | E-04 | no |
| 2 | E-06 slopes overstated the post-kink average | "about -0.015 to about -0.04 a.u./K on average" | 03_scrutiny/group_E.md | E-06 | no |
| 3 | E-07 listed E-06 (Supported) under Blocked by | removed during Phase 3 | 03_scrutiny/group_E.md | E-07 | no |
| 4 | Citation-verification line first drafted as partial although every source the review relies on was opened and confirmed | set to all; Appendix C reworded | 06_synthesis.md, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References of the paper that were not opened ([22], [23], [27], [33], [38], [39], [41], [42] and background references) are mentioned only as what the paper cites, and no verdict rests on them.

Validator: see the end of this run's report (`scripts/validate_review.py`).
