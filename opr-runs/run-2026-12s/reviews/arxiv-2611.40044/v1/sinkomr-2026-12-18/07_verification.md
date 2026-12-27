# Verification log

Done in a fresh context: yes (a separate sub-agent that had the skill and the review files, not the reasoning behind them)
Web access: yes (arXiv, Crossref, nature.com; the APS, OUP, RSC and Springer hosts were blocked)

## 1. Sources

All outside sources cited anywhere in phases 1–6 were collected by searching the files. The synthesis table had C-001 to C-015; three more were found and added: Pfeiffer 2018 (checklist item P-24, no id; now C-016), and the two reference-list volume corrections made in Phase 1 (Eisebitt 2004, now C-017; Bran 2023, now C-018). Körber 2021a (TetraX) and the other references of the paper itself that Phase 1 record-checked (Shapiro, Dierolf, Desjardins, Favre-Nicolin, Mille, Gutt, Rychły, Gómez-Cruz ACS Nano) are mentioned only as the paper's own references and carry no statement of the review, so they have no entry. `verify_citations.py` was run on `citations.json`: 16 records match (first author, year, title), one has no identifier (C-012); C-016 (removed) is not looked up by the script.

Sources opened this run: abstracts of C-001 to C-008, C-011, C-013, C-014, C-016, C-017, C-018 (arXiv listings and nature.com pages); records only (Crossref) of C-009, C-010, C-015.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Wintz et al. 2016 (vortex-core spin-wave emitters) | abstract | error | unsupported (in part) | Phase 3 cited it for emission by "vortex cores and DWs ... in thin films and flat elements"; the abstract covers driven vortex cores in antiferromagnetically coupled layers, not DWs. Statement narrowed in D-01; no verdict change (the sentence is background). Status corrected. |
| C-014 | Álvaro Gómez et al. 2022 (chemical modulations) | abstract | error | unsupported (in part) | Phase 3 cited it for switching "reported with static before/after imaging" and "with a threshold"; the abstract reports switching by the Œrsted field at about 10^12 A/m² for 100 nm (microscopy, modelling), with no such protocol and no threshold. Statements in C-01 and C-04 corrected (and the 10^12 against 3×10^11 A/m² difference noted); verdicts unchanged (C-04 stays Unsupported on the paper's own lack of data). Status corrected. |
| C-016 | Pfeiffer 2018 (ptychography review) | abstract | error | unsupported | Listed in Phase 1 as a benchmark for item P-24 (quantified resolution); the abstract says nothing on how resolution is quantified. Dropped from P-24; entry kept as removed. |
| C-009 | Otálora et al. 2016 | metadata | could not open | – | Record matches (Crossref); APS page blocked. Stays unverified; supports only the title-level statement in G-04, which rests on C-004 as well. |
| C-010 | Finizio et al. 2018 (PolLux) | metadata | could not open | – | Record matches; publisher blocked. Stays unverified (A-03 convention, F-04 "SLS and BESSY"). |
| C-012 | Gubaidulin et al. 2024 (IPAC) | none | could not open | – | Two Crossref searches found only other papers by that first author; not found. Stays unverified; F-05 stays Supported only as arithmetic (9 ps × 2.355 = 21.2 ps) with the design value unverified, Low confidence. |
| C-015 | Stancil and Prabhakar 2009 | metadata | could not open | – | Crossref lists the book; Springer blocked. Stays unverified; D-04 does not rest on it. |

Valid (opened, supports the statement the review attaches to it): C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-017, C-018 (11 sources). Details worth recording: C-003 supports only that stroboscopic soft X-ray imaging is established (the abstract does not give the bunch-length convention or the low-bunch-mode use, which the review already marks as its own judgement); C-005's abstract does not mention the reduced absorption in so many words; C-007's arXiv title differs from the published title and the arXiv page links the erratum PRL 125, 249901 (content not read); C-006's journal reference is PRB 114, 134425 (the paper prints 144), as the review says.

No source underlies a Contradicted verdict or a Critical severity (there are none). The Major findings rest on the paper itself (Sec. 3.4 p. 16, Sec. 3.5 pp. 17–18, Figs. 5 and 6), not on an outside source; C-004 (basis of D-01) was opened and supports what it is used for.

## 2. Numbers

Every figure the Major findings (I-1: D-01, D-03, D-04; I-2: E-01) rest on was recomputed; five others were taken at random (E-03, E-05, F-01, A-07, G-01) and several more checked on the way.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 (I-1) spacing of maxima in Fig. 5d | "170–190 nm (±15 nm)" | mean 171 nm, median 172 nm, s.d. of a single spacing 27 nm, n = 35, s.e. ≈ 5 nm | Page 27 rendered at 400 dpi; the six blue curves are vector paths (pdftocairo SVG); x calibrated on the frame box, 0 to 1200 nm = 98.62 pt; peaks found on each curve with a prominence filter: spacings per trace averaged 183, 168, 159, 184, 174, 161 nm; single spacings run from 97 to 240 nm, the irregular ones near the grey DW band | Partly: the reading 170–190 nm was a little high at the upper end; the mean agrees with the paper's 170 nm. Text corrected |
| D-01 phase velocity | 180 m/s | 181 m/s | λ f = 171×10^-9 m × 1.05661×10^9 Hz = 180.7 m/s (170 nm gives 179.6, 190 nm gives 200.8) | Yes |
| D-01 amplitude of Fig. 5d traces | "up to about 1%" | 1.5–1.9% peak to peak (about ±0.9%) | Peak-to-peak height of each curve divided by the 1% scale bar (22.27 pt): 1.75, 1.52, 1.87, 1.91, 1.60, 1.67 | Yes, as an amplitude; wording made explicit |
| D-01 f for the third harmonic | 1056.61 MHz | 1056.606 MHz | 3 × 352.202 | Yes (the "1056,51" in the Fig. 5 label is a typo, as noted) |
| D-02 one wavelength per period | consistent | phase advance per frame about 27–40 nm (λ/6 = 28.5 nm) | rightward shift of the same maximum across consecutive frames in the vector curves, e.g. trace 0 to 2: 127 → 154 → 193 nm | Yes |
| I-2 / E-01 harmonics | 704.404, 2817.616 MHz; eleventh 3885.222 MHz (paper) | 704.404, 2817.616; eleventh 3874.222 MHz | 2 × 352.202 = 704.404; 8 × 352.202 = 2817.616; 11 × 352.202 = 3874.222; 14 × 352.202 = 4930.83 (the "4.93 GHz" is right) | Two agree; the paper's eleventh harmonic is 11 MHz (0.3%) too high. The review had copied it; now flagged |
| E-01 current drop | about 30% at 2 GHz | not recomputable | stated by the paper (Sec. 3.5, p. 17) | – |
| E-03 Œrsted field | 0.93 mT | 0.933 mT | μ0 J r / 2 = 4π×10^-7 × 2.2×10^10 × 67.5×10^-9 / 2 = 9.33×10^-4 T | Yes |
| E-05 Gaussian attenuation | 0.89 / 0.82 (47 ps, 3.9 / 5 GHz); 0.78 / 0.49 (89 ps, 3 / 5 GHz) | 0.887, 0.822; 0.776, 0.494 | exp[−(2π f σ)²/2] with σ = FWHM/2.355 | Yes |
| F-01 adiabatic heating | 16 K (3 ns, 3.6×10^11 A/m²); about 100 K (5 ns, 7×10^11) | 15.8 K; 99 K | ρ J² t / C = 15×10^-8 × (3.6×10^11)² × 3×10^-9 / 3.7×10^6 = 5.83×10^7 / 3.7×10^6; 15×10^-8 × (7×10^11)² × 5×10^-9 = 3.675×10^8 J/m³, /3.7×10^6 = 99 K | Yes (permalloy ρ and heat capacity are textbook values, not from an opened source, as Appendix C says) |
| A-07 photon-budget ratio | 30 | 30 | 150 / 5 = 30; 5 = 500 mA / 100 mA; 8-bunch interval 147.64 ns (1181.14 ns / 8) | Yes |
| F-02 S/N | 2.24 | 2.236 | √5 | Yes |
| G-01 dipolar exchange length | 3–7 nm | 4.0, 5.7, 3.5, 3.4 nm | √(2A/(μ0 Ms²)): (10 pJ/m, 10^6 A/m) 3.99; (13 pJ/m, 8×10^5) 5.69; (15, 1.4×10^6) 3.49; (21, 1.7×10^6) 3.40 | Yes |
| F-07 data rate | 67 Gbit/s | 67.1 Gbit/s | 2048² × 16 × 1000 = 6.71×10^10 | Yes |
| A-08 period | 2.839 ns | 2.8393 ns | 1 / 352.202 MHz | Yes (Table 1 prints 252.202 MHz, a typo) |
| A-03 margin and jitter | 11%; 99.7 ps | 11%; 99.73 ps | (100 − 89)/100; √(89² + 45²) | Yes |
| A-09 FWHM against rms | 11% | 10.9% | 2.355 × 18 = 42.4 ps against 47 ps | Yes |
| F-05 | 21.2 ps | 21.2 ps | 9 × 2.355 | Yes |
| B-03 sinusoidal bound | 376 m/s | 376 m/s | 2π × 352.2×10^6 × 170×10^-9 | Yes |
| B-03 / B-01 values read from Fig. 3a | 445 ± 90 and 470 ± 60 m/s; excursion 340 ± 30 nm | single intervals up to about 550–590 m/s, 475 m/s over two intervals; excursion about 450 nm on a half-contrast edge, 320 nm on the dashed guide | Re-read from the 12 embedded 950×300 px frames: 1.09 nm per px (500 nm bar = 191 page px at 400 dpi; image 395 page px = 950 px); half-contrast edge positions 285, 415, 510, 505, 439, 395, 367, 281, 201, 62, 121, 159 nm; differences over 236.6 ps | Partly. The earlier readings were one definition among several; the finding "640 m/s cannot be reproduced" was too strong and was lowered to "not checkable; at or above the top of the readings" (B-03 stays Partially Supported, Minor) |
| A-02/B-01 frame spacing | 12 × 236 ps = one period | 2832 ps against 2839 ps | 2839.28 / 12 = 236.6 ps | Yes |
| C-04 | 3.6×10^11 is 20% above 3×10^11 | 20% | 3.6/3.0 | Yes |

## 3. Quotations

`build_claims.py` matched all 42 claim texts against the paper text: 37 exactly, 5 only with numbers and symbols ignored (B-07, C-04, E-02, E-03, F-04); none not found. Those five were compared by hand with `paper.txt` and agree (differences are the extraction's superscripts, "Fe70 Ni30" spacing and a line break); none belongs to a Major finding. The claim texts of the Major findings (D-01, D-03, D-04, E-01) match exactly or with the ellipsis the block shows. Every quoted phrase in the synthesis, the scrutiny blocks, methods and checklist was also tested mechanically against the paper text with hyphenation and punctuation removed; the ones that did not match were either abstracts of other works or pairing errors of the test, and four real misquotations were found and corrected:

- "a few hundred ps" (synthesis, C-02 block) was not verbatim; the paper says "a few hundreds of picoseconds".
- "one wavelength per period" (synthesis I-1) is not in the paper; it now quotes "one wavelength 170 nm over one period".
- "One wavelength over one period" (D-02 block) likewise.
- "as a balance between dichroic response and transmission" (G-02) lacked "the" before "dichroic response".

The arXiv abstract's wording against the paper's (synthesis, Minor points) was compared with the saved arXiv listing in the paper work folder (abs.html, not re-fetched) and agrees with the review's statement. Not matched: none left.

## 4. Consistency

Verdict, severity, confidence and tier of every claim were compared across the scrutiny block (through `build_claims.py --write`), `claims.json` and the Appendix A table of the synthesis: no differences, after D-04 was set to Minor in both places. Counts: 22 Supported, 9 Partially Supported, 9 Unsupported, 2 Cannot Evaluate; severities 22 none, 16 Minor, 3 Major, 1 Cosmetic, 0 Critical (Phase 3 had 4 Major). The headline-claim rule (Partially Supported headline = Major) holds for D-01 and E-01. The synthesis summary, I-1 heading and Section 4 were brought in line with the change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (I-1) | The abstract's "spin-wave emission and propagation" is shown by Fig. 5d: a wave of 170 nm that moves by one wavelength per period, on both sides of the wall, as the Damon–Eshbach conditions predict; a frequency series is under way in another paper | Yes: Topic D-01 (no null, one frequency, own text doubts the source); the reply's "one wavelength per period" is answered in D-02 | none; Major kept (headline narrowed to a periodic travelling contrast next to a wall) | Sec. 3.4 p. 16: "results are shown here for only one value of each" and "no SW is emitted from one of two DWs"; Fig. 5 shows six frames at one frequency |
| D-03 | Hedged ("We believe"), a TetraX simulation "confirmed" the one-way gap, details follow in Curci et al. 2027; waves from walls n−2, n, n+2 are still emitted by DWs, so the abstract stands | Partly: the block said nothing is shown; the reply was added in Phase 7 together with the paper's own two incompatible statements (Fig. 5b "illustrating the emission of spin waves from an oscillating DW" against "no SW is emitted from one of two DWs") | answered with evidence; Major kept | Sec. 3.4 p. 16, same paragraph, and p. 16 "outside the field of view": nothing about the neighbouring walls or the simulation is shown |
| D-04 | In the Damon–Eshbach geometry the paper describes (p. 15) the waves are forward waves, so phase fronts moving towards a wall cannot have left it; "always positive" means directed away from the emitter | No (the block argued only that phase and group velocity may differ in sign and that waves on both sides have opposite k) | severity lowered Major → Minor; the verdict stays Unsupported (the forward character of this wire's waves is not shown) | Sec. 3.4 p. 15 (Damon–Eshbach geometry) and p. 16 ("We believe ..."): the step is sound for forward waves and is part of a hedged explanation; any narrowing of the headline claim is carried by D-01 and D-03. The statements about forward and backward waves remain my own reasoning, no source opened |
| E-01 (I-2) | The section is titled "towards ferromagnetic resonance", says "we illustrate the potential", and states openly that the phase could not be tracked; the abstract means that the technique can monitor the response of a magnetic system up to several GHz, and Fig. 6 shows the response at 2.8 GHz, near the expected 3.7 GHz mode | Yes: the block quotes the same caveats and the closing sentence of the section ("rather suited to the resonance of magnetization textures"); the abstract still says "magnetic resonances" were monitored | none; Major kept | Sec. 3.5 p. 18: "we cannot discuss this response in relation to the resonance frequency"; "may however be lower"; p. 17: current "could not be quantified at higher frequencies". The paper states the limitation but its abstract ignores it, so the rubric's "unless the conclusions go on to ignore it" applies |

Re-rating on the rubric tests alone: D-01 and E-01 (headline claims that survive only in a narrower form) are Major; D-03 is Major only because it leaves "emission" without data for any wall in the field of view (borderline: if it were rated Minor the narrowing would still be carried by D-01); D-04 is Minor. The Minor findings were not re-opened except B-03, whose figure reading was checked (see Section 2) and whose wording was softened.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although its argument is sound for forward waves and is a step in a hedged explanation | Severity lowered to Minor; defence added; issue I-1 now lists D-01 and D-03; Minor list, Appendix A, summary line updated | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-04 (I-1) | Severity: Major → Minor; verdict unchanged |
| 2 | Peak spacing in Fig. 5d given as 170–190 nm "±15 nm" from the raster crop | Measured on the vector curves: mean 171 nm, s.e. about 5 nm; phase velocity 181 m/s; amplitude stated as ±1% (1.5–1.9% peak to peak) | group_D.md (D-01, D-02), 06_synthesis.md, 00_extraction.md, 05_methods.md | D-01, D-02 | No |
| 3 | B-03 said 640 m/s is 1.4–2.5 times anything readable; a second reading with another DW definition gives up to 550–590 m/s per interval and 475 m/s over two intervals; excursion 320–450 nm, not 340 nm | B-03 reworded (not checkable; at or above the top of the readings), B-01 and Fig. 3 summary lines reworded | group_B.md, 06_synthesis.md, 00_extraction.md | B-01, B-03 | No (B-03 stays Partially Supported, Minor) |
| 4 | The paper's eleventh harmonic (3885.222 MHz) is wrong (11 × 352.202 = 3874.222 MHz) and the review had repeated it | Flagged in E-01, I-2, Minor points, methods | group_E.md, 06_synthesis.md, 05_methods.md | E-01 | No |
| 5 | C-013 cited for emission by vortex cores "and DWs"; abstract covers vortex cores only | Literature line of D-01 corrected; status corrected | group_D.md, citations.json, 06_synthesis.md | D-01 | No |
| 6 | C-014 cited for static before/after imaging and a threshold; abstract reports Œrsted-field switching at about 10^12 A/m² for 100 nm | C-01 and C-04 literature lines corrected | group_C.md, citations.json, 06_synthesis.md | C-01, C-04 | No |
| 7 | Pfeiffer 2018 used as a benchmark for P-24 without an entry and without support | Removed from P-24; entered as C-016 (removed) | 01_checklist_and_references.md, citations.json, 06_synthesis.md | none | No |
| 8 | Eisebitt 2004 and Bran 2023 corrections had no citation entry | Entered as C-017 and C-018 (confirmed) | citations.json, 06_synthesis.md | none | No |
| 9 | Four non-verbatim quotations (see Section 3) | Made verbatim | 06_synthesis.md, group_C.md, group_D.md, group_G.md | C-02, D-02, G-02 | No |
| 10 | Section 6 and Appendices B and C did not match the sources as opened | Rewritten (18 sources: 11 confirmed, 2 corrected, 1 removed, 4 unverified); vector-curve readings noted in the limits | 06_synthesis.md | – | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: C-013 and C-014 appear only in their corrected wording, C-016 only as "removed", and no file still says "record only" for them.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Otálora 2016: only the title-level statement of G-04, which C-004 also supports); C-010 (Finizio 2018: the time-resolution convention in A-03 and the SLS/BESSY sentence in F-04); C-012 (Gubaidulin 2024: the design value of the bunch length behind F-05, Low confidence); C-015 (Stancil and Prabhakar 2009: not relied on; D-04 rests on my own reasoning). Nothing that is Critical or Contradicted rests on an unverified source (there are none of either). Not checked at all: the content of the Schöbitz erratum; all sources beyond their abstracts; the supporting papers the paper defers to (Curci et al. 2027, Gómez-Cruz 2027a/b); the page and article numbers of the Gómez-Cruz PRB entry.
