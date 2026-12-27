# Verification log

Done in a fresh context: yes
Web access: yes

Mechanical checks run first: `verify_citations.py` (16 sources: 10 match, 6 flagged "year" only, see below; the C-014 DOI lookup that had been rate-limited now succeeded) and `build_claims.py --write` (46 claims; final run: 0 problems, 6 warnings, all resolved by hand in section 3).

## 1. Sources

No source is an error. Two kinds of flag from the script were resolved by hand:

- Year mismatches (C-002, C-004, C-007, C-009, C-011, C-013): the arXiv preprint year differs from the journal year printed in the paper; the Crossref record of the published version agrees with the review's reference text in every case (Nat. Phys. 18, 893 (2022); PRL 117, 117001 (2016); PRB 93, 125129 (2016); Chin. Phys. Lett. 42, 027404 (2025); PRB 93, 020504 (2016); Science 372, 1447 (2021)). Notes added in `citations.json`.
- C-014 (Kimura et al., PRL 101, 037002 (2008)): the record is now confirmed (Crossref: authors, title, year, article number), so access is raised from none to metadata. The paper was not opened, so the status stays unverified. The paper under review does not cite it (searched in the paper text).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Kimura et al. 2008 | metadata | could not open (record confirmed only) | none | stays unverified; the one statement resting on it (an uncited earlier study) is already marked as unverified |
| C-015 | Clementi, Raimondi 1963 | metadata | could not open (record confirmed only, title and pages agree) | none | stays unverified; the Zeff statement (D-08) rests on Slater's rules, labelled as a calculation |
| C-016 | Li et al. 2015 | metadata | could not open (record confirmed only) | none | stays unverified; A-02 is Supported on the paper's own step-height data, Medium |

Valid: C-001 to C-013 (13 sources). Opened in full text in `/root/opr-work/S0074/refs/` or by abstract (C-005, C-010, C-012, as recorded). Every recorded quotation was matched against the source text (C-010: abstract only, not re-fetched here; it was read in Phase 4) and is verbatim (two-column and line-break artefacts aside), within 40 words, and supports the statement it is attached to. Sources behind the Major finding I-1 and behind the E-02 finding:

- C-001 (Choubey, Hirschfeld): "Current JSTM technology can only measure |Ic(r)|", "Ic(r) vanishes along the Cu-Cu directions ...", the lowest-order and point-like-tip assumptions and the "independent of the particulars of the s-wave tip" sentence are all in the text; its statement that Kimura et al. demonstrated a Josephson I-V characteristic with spatially resolved JSTM "not reported" is also there.
- C-002 (Karan et al.): the abstract says "We detect the sign change in the critical current by exploiting a second transport channel as reference in analogy to a superconducting quantum interference device (SQUID)"; the system is V-V with a YSR state, as the note says. Supports D-09 in a different system (as written).
- C-003 (Fan et al.): "plain s-wave paring symmetry" and the Anderson-theorem sentence are verbatim.
- C-004 (Zhang et al.): the hybridisation, "cannot be explained by a single d-wave, extended s-wave, or s± gap function", "either a sign change or orbital-dependent pairing" and "The overall energy resolution was 5 meV" passages are verbatim; no non-observation of mixing is reported, so D-07 Partially Supported stands.
- C-006 (Agterberg et al.): the vso, 15 meV Å and k0 = 0.2 Å⁻¹ passage is in the Supplemental Material of that paper, where its ref. [2] is C-004; noted in `citations.json`.
- C-012 (Ge et al., abstract level): the quoted sentence is verbatim.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, sampling | pitch 0.035 nm; kδ = 0.29; sin = 0.29; gJ ≤ 0.08 | 0.0350 nm; 0.291; 0.287; 0.082 | pitch = 1/√816 = 0.03501 nm; half pixel = 0.0175 nm; δ = 0.0175/√2 = 0.01238 nm; kδ = 2π × 0.01238/0.267 = 0.2913; sin = 0.2872; squared = 0.0825 (aFe = 0.38/√2 = 0.2687 nm gives 0.284 and 0.081) | yes |
| B-05, Fig. 2D ratio | ≈ 8 % in gJ, Ic ≈ 0.28 | 0.1/1.3 = 7.7 %; √0.077 = 0.277 | as shown | yes |
| B-05 / B-07, after background | gJ − g0 ≲ 4 %, Ic ≲ 0.2; g0 ± 0.02 µS gives ≤ 5 % | (0.02 + 0.03)/1.3 = 3.8 %, √0.038 = 0.196; 0.06/1.3 = 4.6 % | as shown | yes |
| C-01, κ | 0.96-1.15 Å⁻¹ | 0.512 √3.5 = 0.958; 0.512 √5 = 1.145 | as shown | yes |
| C-01, exp(2κΔz), Δz = 0.7 Å | GN × 3.8-5.0; gJ × 14-25 | exp(1.341) = 3.82; exp(1.603) = 4.97; squares 14.6 and 24.7 | as shown | yes |
| C-01, added in Phase 7 | spectra overlap ≈ 15 % | Δz = ln 1.15/(2 × 1.0 Å⁻¹) ≈ 0.07 Å; GN² ratio 1.15² = 1.32, against gJ ratio > 10 (170 nS against 0 ± 15 nS in fig. S4B, re-read) | yes (the figure agrees: fig. S4A spectra overlap, S4B midpoint 170 nS) |
| C-02, I2(x)/I1(x), x = 4κa | 0.17 (0.7); 0.33 (1.4); 0.43 (2); 0.72 (5) | 0.1715; 0.3245; 0.4331; 0.7193 | power series Σ (x/2)^(2k+n)/(k!(k+n)!), 60 terms | 0.33 at x = 1.4 is 0.32; corrected in group C |
| C-02, observed 2Q/Q | ≈ 4.5 | Fig. 2E re-read at 300 dpi: peak ≈ 9 at q = 2, ≈ 2 at q = 1 → 4.5 | | yes |
| C-05 | 0.19/1.7 = 0.11; q ratio ≈ 9 | 0.1118; 2π/0.19 = 33.07 nm⁻¹, 2π/1.7 = 3.70 nm⁻¹, ratio 8.95 | | yes |
| D-07, vso·k0 | 3 meV | 15 meV Å × 0.2 Å⁻¹ = 3.0 meV (the source also gives 12 meV Å → 2.4 meV) | | yes |
| D-08, Slater's rules, Fe (Z = 26) | 3d: 6.25; 4s: 3.75 | 3d: S = 18 × 1.00 + 5 × 0.35 = 19.75, Zeff = 6.25; 4s: S = 1 × 0.35 + 14 × 0.85 + 10 × 1.00 = 22.25, Zeff = 3.75 | | yes |
| E-05 (random choice) | 6 nS = 13 % of the maximum | 6/46 = 13.0 % | | yes |
| B-05, a/2 (random choice) | aTe/Se/2 = 0.19 nm for 0.38 nm | 0.38/2 = 0.19 | | yes |

Figure re-reads (300 dpi): Fig. 2D (maxima 1.2-1.45 µS, minima ≈ 0.1 µS) and 2E agree with B-02/B-05; fig. S18B (minima ≈ 0.0-0.05 µS, maxima 1.1-1.4 µS) agrees with 0.02 ± 0.03 µS; fig. S4A, B agree (overlapping spectra; midpoint peak ≈ 170 nS, others ≈ 0 ± 15 nS). Fig. 3B (a map) was not re-read: no Major finding rests on a value read from it. One wording point in C-01 was corrected: the spectra of S4A are still rising at 14 mV, so the setpoint is at the gap edge, not "above the sum of the gaps"; the conclusion rests on the overlap of the spectra over the whole window, which gives the same tip height.

## 3. Quotations

All 46 claim texts of the registry were compared with the paper text after normalising line-break hyphens and the page-number line, and their pages were checked against the form-feed pages of the text (all locations agree). 40 matched exactly by `build_claims.py`; the six flagged by the script (C-05, D-04, D-06, D-09, D-11, F-03) were matched by hand: each is verbatim and differs from the script only in a line-break hyphen ("symmetry-/derived", "single-/particle", "phase-/difference", "phase-/sensitivity", "sub-/unit-cell") or, for C-05, a page number ("7") inside the sentence. Quoted passages in the scrutiny blocks and synthesis were matched mechanically against the paper and the opened sources; most non-matches were stray quotation marks, and these were corrected as not verbatim: D-11 and registry D-11 ("only reflects" → "only reflect"); F-07 title and Appendix A row (added "the"); F-05 ("directly probing the pairing symmetries"); F-01 summary (the title's wording); the synthesis phrases for F-05 and the plain-language sentence; B-06 ("intrinsic properties of ..."). The C-009 quotation in group A ("The coherence length ξ ≈ 1.7 nm ...") has a symbol lost in the text extraction of the source; the sentence is on its fig. S11 and was checked by hand. Not matched and not corrected (symbols or two-column text): none of consequence to a Major finding.

## 4. Consistency

Verdict, severity, confidence and tier of the 46 rows of Appendix A were compared with `claims.json` (built from the blocks): no differences after the repairs below. The synthesis counts were recomputed: 37 Supported and 9 Partially Supported; 7 Minor and 2 Major; 11 headline claims, the same ones as in section 9. Each Major claim (F-01, F-06) appears in exactly one issue heading (I-1); no Critical claim. Group summaries were updated (C: 4 Supported, 2 Partially Supported; F: 4 Supported, 3 Partially Supported). The first draft's counts ("37 of 46") held after the changes (one verdict lowered, one raised).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (title) | "Direct imaging" refers to the real-space image of a state whose sign structure shows up as symmetry-enforced zeros; the SM defines phase-sensitivity as outcomes "determined by the phase structure of the superconducting order parameter" and the abstract says "consistent with" | yes (Alternatives and strongest reading in F-01; I-1) | none: Partially Supported, Major kept | SM pp. 21-22 state that only the magnitude of Ic is measured and the sensitivity is partial; the main text (pp. 1-11) never says so and the title does not hedge, so the headline needs narrowing to a symmetry-based inference (Major, not Minor, because it is the title) |
| F-03 (abstract) | The SM defines the word broadly (SM p. 21) and the sentence follows "consistent with the sign-reversal nodeless d-wave" (p. 1) | partly (the block conceded "the statement holds in that sense") | verdict raised to Supported, severity none (was Partially Supported, Major) | SM p. 21: the sensitivity "indicates that the experimental outcomes (the real space patterns of gJ) are determined by the phase structure"; SM p. 22 "partial"; in that sense the relative sign on the mirror-related pockets is phase information. The clarification is recorded as a Minor point |
| F-06 (conclusion) | Destructive interference of coherent channels is the key evidence for d-wave symmetry in the SQUID work and here alike (SM p. 22); "evidence", not "observation" | yes (F-06 block) | none: Partially Supported, Major kept | the individual channels Ic+ and Ic− are shown only in the model (fig. S14D, E); "precise ... directly in real space" in the Conclusion (p. 11) ignores the SM's own limit, and the narrowed form (consistent with destructive interference) stands |
| E-02 (p. 10) | "suggesting" is a hedge; the statement concerns the two known members of the heavily electron-doped monolayer class; the paper says the symmetry is "less understood" (p. 2) | partly | severity lowered from Major to Minor (verdict stays Partially Supported) | p. 10 (single, hedged use of "universal"); Conclusion p. 11 limits the d-wave identification to "the monolayer Fe(Te,Se)/STO" and uses FeSe/STO only as "further supporting"; no title, abstract or other conclusion depends on it, so narrowing leaves every conclusion standing. The unaddressed conflict with C-003 stays as a Minor literature gap |

Supported claims examined from the other side: B-05, B-06, D-02, D-05, D-06 keep their verdicts: the zero lines are shown in three maps with two tips, the residual of about 8 % is what sampling alone gives (recomputed), the SM gives the assumptions, and the s± scan limits are already recorded (D-05, Medium). C-01 keeps Supported (equal-GN comparison at 14 mV, the 5 mV gap recorded). C-02 was lowered: its own block says that "demonstrate" is stronger than the argument (a 2Q topographic component or a nonlinear response is not excluded by wavevectors alone), so the verdict is Partially Supported, Minor; basis: Fig. 3C, D and the Bessel calculation above.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Major although hedged, single-use and not relied on by the conclusion | severity Minor; defence passage added; I-2 removed from the Major section and moved to section 4 | group_E, 06_synthesis (summary, 3.2, 4, 8, App. A), ref_14 | E-02 | severity Major → Minor |
| 2 | F-03 rated Partially Supported / Major although the paper defines the sense of "phase-sensitivity" in the SM | Supported, none, Medium; I-1 now lists F-01 and F-06 only | group_F, 06_synthesis | F-03 | Partially Supported → Supported |
| 3 | C-02 judged Supported while its block says the wording exceeds the argument | Partially Supported, Minor, with a "would settle it" line; synthesis section 2 and 4 adjusted | group_C, 06_synthesis | C-02 | Supported → Partially Supported |
| 4 | C-01 said the 14 mV setpoint is above the sum of the gaps; S4A is still rising at 14 mV | rewritten (gap edge; equal tip height follows from the overlapping spectra, with the number) | group_C | C-01 | no |
| 5 | Bessel ratio 0.33 at x = 1.4 | 0.32 | group_C | C-02 | no |
| 6 | Non-verbatim quotations (see section 3) | made verbatim | group_B, D, F, 02_claims_registry, 06_synthesis | B-06, D-11, F-01, F-05, F-07 | no |
| 7 | C-014 access "none" although its record is now confirmed; used_for incomplete for several sources; notes on year differences | access metadata, url added; `used_for` and notes completed | citations.json, 06_synthesis App. B | none | no |
| 8 | `claims.json` did not exist | built with `build_claims.py --write` from the corrected blocks | claims.json | all | n/a |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and no remaining "I-2", "Major" rating for E-02 or F-03, or "three headline statements" in the synthesis or the other phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the uncited earlier SJTM study, a Minor point and a remark in F-04, whose verdict does not rest on it); C-015 (the Zeff attribution in D-08, Minor point; the Slater's-rules figures are a calculation); C-016 (the composition calibration of A-02, Supported with Medium). No Critical severity or Contradicted verdict exists; the two Major findings rest on the paper itself and on C-001 and C-002, which were opened in full text.
