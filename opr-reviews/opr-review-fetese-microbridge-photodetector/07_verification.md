# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, including this phase, ran in one agent (SKILL.md allows this). To reduce the risk of confirming what was expected, the quotation and source checks below were done by script against the downloaded texts rather than from memory.
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org, api.semanticscholar.org reachable; pubs.aip.org and link.springer.com refused by the session's network proxy; AIP via doi.org returned HTTP 403).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Skocpol, Beasley, Tinkham 1974 | metadata | could not open | — | kept as unverified; no verdict rests on it (C-06 is Cannot Evaluate for the missing SI) |
| C-007 | Gol'tsman et al. 2001 | metadata | could not open | — | kept as unverified benchmark for P-53; P-53 also rests on C-005 and C-008, which were read |
| C-021 | Wang et al. 2026 erratum to [47] | metadata | could not open | — | kept as unverified; recorded as a notice on [47]; C-001 statement read in the preprint |
| C-022 | Homes et al. 2010 | metadata | could not open | — | kept as unverified; A-08 rests on arithmetic |
| C-024 | Bulaevskii, Graf, Kogan 2012 | metadata | could not open | — | kept as unverified; C-10 rests on Fig. 4d |

Valid: C-001, C-002, C-003, C-005, C-006, C-008, C-009, C-010, C-011, C-012, C-014, C-015, C-016, C-017, C-018 (15 sources). For each, the record (authors, title, venue, year, DOI) was confirmed through Crossref and `verify_citations.py`, and the supporting quotation in `citations.json` was found in the text read (arXiv preprint full text, or the abstract for C-016 and C-018). Thirteen quotations were matched by script after whitespace normalization; four (C-003, C-005, C-014, C-017) span a line break or hyphenation in a two-column layout and were matched chunk by chunk and by eye.

Notes on use: C-001 was read as the arXiv preprint; the published article has an erratum (C-021) whose content is unknown. C-006 is described in the paper as a "thermal-fluctuation" model, while the source attributes jitter to absorption position and Fano fluctuations; this is listed as a minor point in the synthesis. C-012 supports single-photon detection in µm-wide wires; the amplitude-independence part of D-03 rests on C-003.

Citation ids C-013, C-019, C-020 and C-023 were reserved in planning and never used; no file cites them.

`verify_citations.py` on the paper's 67 references (DOIs found by Crossref bibliographic search; the paper prints none): 67 matches. Notices: correction on [47] (C-021); Publisher's Notes on [25] and [41]; self-referencing correction flags on [3] and [53].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | R□ ≈ 417 Ω/□ | 416.7 | 3500 Ω / 8.4 | yes |
| A-05 | ρ ≈ 1500 µΩ cm | 1500 | 416.7 Ω × 36 × 10⁻⁷ cm | yes |
| A-06 | Ir/Ic = 0.88 | 0.879 | 21.8 / 24.8 | yes |
| A-07 | Ic(10.1 K) ≈ 11.8 µA | 11.8 | 27.2 × (1 − (10.1/13.3)²)^0.97 = 27.2 × 0.4233^0.97 | yes |
| A-08 | ∆0 = 1.99 meV | 1.991 | 1.764 × 8.617 × 10⁻⁵ eV/K × 13.1 K | yes |
| A-08 | photon/gap ≈ 1170 | 1170 | 2.33 eV / 1.99 meV | yes |
| B-06 | Lk□ = 43.9 pH | 43.9 | 1.0546 × 10⁻³⁴ × 417 / (π × 1.99 × 10⁻³ × 1.602 × 10⁻¹⁹) | yes |
| B-06 | Lk = 0.369 nH | 0.369 | 43.9 pH × 8.4 | yes |
| B-06 | τ30 ≈ 1 ps / 9 ps | 0.99 / 8.9 | ln(10/3) × 0.369 nH / 450 Ω; / 50 Ω | yes |
| B-05 | 1000 squares → 0.1–1 ns | 0.12 / 1.06 ns | 1.204 × 44 nH / 450 Ω; / 50 Ω | yes |
| B-07 | 10.1 K vs 8 K ≈ 3 standard errors | 2.9 | (267 − 215) / √(13² + 12²) | yes |
| C-03 | 12% | 11.7% | √(115² − 54²) = 101.5; 1 − 101.5/115 | yes |
| C-07 | model 541 and 319 ps at 10.1 K | 541 / 319 | 72 × √(1 + 12.25 × 0.4²) × 4.367; 72 × √(1 + 12.25 × 0.05²) × 4.367 | yes |
| C-08 | model 3.7→7.0 K rise 1.55× | 1.54 | (1/(1 − 7/13.1)) / (1/(1 − 3.7/13.1)) = 2.148/1.394 | yes |
| C-08 | 10.1/3.7 K model ratio 3.1 | 3.13 | 4.367/1.394 | yes |
| C-08 | model at 3.7 K, 0.6 Ic ≈ 172 ps | 172 | 72 × 1.720 × 1.394 | yes |
| C-08 | absolute bias 22 vs 10.6 µA | 22.3 / 10.6 | 0.9 × 24.8; 0.9 × 11.8 | yes |
| D-04 | η ≈ 6 × 10⁻⁵ | 5.9 × 10⁻⁵ | −ln(1 − 0.48) / 1.1 × 10⁴ | yes |
| D-04 | p ≈ 0.89 at 170 nW | 0.89 | 1 − exp(−5.9 × 10⁻⁵ × 1.1 × 10⁴ × 170/50) | yes |
| D-04, E-02 | diversion 48% / 89% | 48.1% / 88.6% | 417/867; 3500/3950 | yes |
| D-05 | photons per fJ | 1.15 × 10⁴ | 4.3 × 10⁻¹⁵ J / (2.33 × 1.602 × 10⁻¹⁹ J) | yes |
| D-05 | incident at 50 nW 5.4 × 10⁴; absorbed fraction ≈21% | 5.36 × 10⁴; 21% | 50 nW / 2.5 MHz / 3.73 × 10⁻¹⁹ J; 1.15/5.36 | yes |
| D-07 | 0.48 | 0.48 | 1.2 × 10⁶ / 2.5 × 10⁶ | yes |
| E-02 | residual device current 0.47 Ic | 0.47 | 0.9 × (1 − 0.481) | yes |
| E-07 | cross-section ratio ≈ 91 | 91.2 | (0.95 µm × 36 nm) / (0.075 µm × 5 nm) | yes |

## 3. Quotations

All 42 claim texts in `claims.json` were compared by script with the pdftotext output of the paper after removing whitespace. 38 matched directly. The other four (B-09, D-03, E-04, E-08) differ only where a compound hyphen ("liquid-helium", "nanosecond-scale", "iron-based") falls at a line break, or where a page number interrupts the sentence; they are verbatim. Locations were checked against the printed page numbers. Quotations from the paper inside the scrutiny blocks (e.g. "The measured τ30 is therefore not solely an L/R time", "the acquisition bandwidth and packaging, which may limit the reported reset times") were spot-checked and are verbatim.

## 4. Consistency

Verdict, severity and confidence were compared for all 42 claims between the scrutiny files, Appendix A of the synthesis and `claims.json` (which is generated from the scrutiny files by script). No differences. The verdict totals (26 / 8 / 3 / 0 / 5) agree across the group summaries, the synthesis and `claims.json`.

Headline flags: Phase 0 listed nine headline claims H-1 to H-9. In the registry, the reset-time comparison with low-Tc detectors (E-04, H-7) and the novelty statement (E-06, H-8) were marked not headline, because neither the title nor the abstract depends on them; the abstract's reset-time sentence is covered by B-03 and B-04 instead. This changed no verdict or severity. The nine headline claims in `claims.json` are B-03, B-04, B-09, C-01, C-02, C-08, D-04, E-01, E-08. The headline claims judged Partially Supported (B-04, C-08, D-04) all carry severity Major, as the rubric requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 | τ30 is defined explicitly as the output-pulse decay (p. 5), follows the convention of [14], and the paper itself says it is "not solely an L/R time" and may be bandwidth-limited; a band-limited readout can only make the decay look slower, so "sub-nanosecond" is a safe upper bound. | yes, in B-04 (alternatives 1 and 2; upper bound holds only if the passband keeps slow components, which is not stated) and in B-03, which is Supported | none |
| C-08 | The abstract claims only qualitative consistency, and the paper states that the fit does not exclude other models. | yes, in C-08: the data between 3.7 and 7 K disagree in kind (flat vs predicted rise), and the bias dependence is an input, so even qualitative consistency holds only for the high-temperature part | none |
| D-04 | Even if a single-photon process with η ≈ 6 × 10⁻⁵ were present, the device would still not be a single-photon detector in any useful sense, and the continued amplitude growth at 170 nW, where nearly every pulse switches, points to energy dependence. | yes, in D-04: the narrower statement (not a practical single-photon detector) is accepted; the amplitude growth is expected in this circuit under either picture by the paper's own diversion fraction | none |
| B-01 | The hysteretic I–V and the steep bias threshold of the switching rate are the standard signatures of switching; amplitudes after a band-limited amplifier need not scale with Ib. | partly: B-01 accepts switching of at least part of the channel and notes the paper's own caveat (p. 9) that the rate rise may reflect amplitude growth | none |
| C-06 | The derivation exists in SI S5. | yes: the verdict is Cannot Evaluate for that reason | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 listed A-06 under used_for, which does not cite it | removed A-06; used_for is B-06 and references | citations.json | none | no |
| 2 | E-07 listed D-05 under blocked-by, but its partial verdict does not rest only on D-05 | removed blocked-by | 03_scrutiny/group_E.md, claims.json | E-07 | no |
| 3 | Group E summary miscounted Supported verdicts (3 instead of 4) | corrected to 4 | 03_scrutiny/group_E.md | none | no |
| 4 | E-04 and E-06 flagged headline although neither title nor abstract depends on them | headline set to no, with a note in the registry | 02_claims_registry.md, claims.json | E-04, E-06 | no |
| 5 | Empty "Blocked by: none" lines left in blocks, against the template | removed | 03_scrutiny/*.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be in error; five remain unverified and are labelled as such wherever they appear.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 (Skocpol et al. 1974): mentioned in C-06 and ref_58 only as the paper's cited basis; no verdict rests on it.
- C-007 (Gol'tsman et al. 2001): named as a benchmark for checklist item P-53, alongside C-005 and C-008, which were read.
- C-021 (erratum to [47]): content unknown; noted in ref_47, synthesis §4 and §6.
- C-022 (Homes et al. 2010): source of the 2.5 and 5.1 meV gaps quoted by the paper (A-08); A-08 rests on arithmetic.
- C-024 (Bulaevskii et al. 2012): named in C-10 as the cited vortex theory; C-10 rests on the paper's own Fig. 4d.
