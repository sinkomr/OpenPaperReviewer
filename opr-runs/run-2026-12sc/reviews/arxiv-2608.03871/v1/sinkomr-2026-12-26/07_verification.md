# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-010 (10 sources). Records: nine DOIs matched by `verify_citations.py`; the Zenodo DOI (C-008) is not in Crossref and was confirmed through the Zenodo API (title, authors, date, file name). Quotations of C-001 to C-007, C-009 and C-010 were matched against the downloaded arXiv texts. The C-001 quotation was replaced by one that shows the two-pump displacement.

Every outside source in phases 1 to 6 has an entry in the citations table. The paper's background references listed in Phase 1 were checked as records only, and no finding rests on them.

## 2. Numbers

The central calculation was repeated with new code written from the paper's Eqs. (1)-(2), by a different route: the time-dependent master equation in an undisplaced Fock basis (30 states; 36 states and twice the time steps at one point changed nothing at the quoted precision), integrated over one drive period to give the period propagator. Convention: each tone is F/2 (a e^{iω_j t} + h.c.) after the rotating-wave approximation, so H = -Δ̄a†a + K a†²a² + F cos(Ωt)(a + a†). This matches Eq. (4) with drive F/2 per tone, Eq. (5), and the F/2 terms in the authors' scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 05 Topic 1, exact, κD[a] | 4.42, 4.76, 4.22, 2.30 | 4.42, 4.75, 4.21, 2.30 | period propagator, -7.26, -6.7, -6, -4 MHz | yes (to 0.01) |
| 05 Topic 1, other points | 0.38, 2.21, 4.75, 0.46 | 0.38, 2.26, 4.78, 0.46 | same, -10, -9, -8, -2 MHz | yes (to 0.05) |
| 05 Topic 1, linear resonance | -3.50; -2.95 to -3.00 MHz | -3.50; -2.95, -3.00 MHz | minimum of weak-probe S21 at Δ̄ = -12, -2, 0 | yes |
| 05, I-1: exact with two-photon loss "the same" as the paper's | 4.10, 4.56, 4.16, 2.30 | 3.54, 4.19, 3.99, 2.25 with loss on the whole field | the first run had put the loss on the displaced field only | no: see correction 1 |
| single-mode reduction without two-photon loss | not given | 4.52, 4.77, 4.22, 2.30 | Eq. (5), own code; with κ/10 it reproduces the stored 4.11, 4.53, 4.13, 2.29 | added |
| 05 Topic 2, three-mode n3 with / without the 2K term | 0.47 / 0.90 at -4 MHz | 0.43 / 0.86 (stored 0.42) | own three-mode solve, 4-4-12 states | yes, and closer to stored |
| same, -6 MHz | not given | with term n1, n2, n3 = 1.14, 1.11, 2.07; stored 1.15, 1.11, 2.08 | same | reproduces stored data with the term |
| scripts contain -(Δ - 2K) | yes | yes | all three scripts in code/mesolve | yes |
| D-03, I-2: window of three-mode curve | -12.5 to -5 MHz | above half maximum -10.7 to -5.2 MHz | stored array | no: see correction 2 |
| D-03, I-2: implied shift | 3.5 (4.6) MHz | 3.6-4.5 (4.7-5.5) MHz | 4 × 0.523 × (n1 + n2), n1 + n2 = 1.70-2.14 stored; + 1.05 | corrected |
| I-3: measured dip, Fig. 2(c) | -7.1 to -7.6 MHz | -7.08 (Δ̄ = -6) to -7.55 (-11) | minimum of the raw array | yes |
| I-3: Fig. 2(b) shift | 0.40 ± 0.10 MHz | 0.38-0.42 MHz | dips -0.23 to -0.27 at Δ̄ = ±3, ±5; low-power reference about +0.15 | yes |
| I-3: scaled estimate | 6.4 ± 1.6 MHz | 6.4 ± 1.6 MHz | 0.40 × 100 (20 dB) × (40/100)² | yes |
| I-3: F for 7.3 MHz | 265 MHz | 264 MHz | \|α\|² = 7.3/(8 × 0.523) = 1.745; F = 200 × √1.745 | yes |
| I-3: pair drive | 3.7 MHz | 3.65 MHz | 4 × 0.523 × 1.745 | yes |
| C-06 | 3.2 MHz | 3.2 MHz | 8 × 0.523 × (175/200)² | yes |
| A-03 | nth = 0.01 is about 70 mK | 68 mK | hf/(k ln 101) at 6.548 GHz | yes |

## 3. Quotations

All 30 claim texts were matched against the plain-text extraction by `build_claims.py`: 24 exact and 3 as words only (A-02, B-05, C-03). A-03, E-02 and E-04 were not matched because of symbols and line-end hyphenation; they were checked by hand and agree with the text.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for C-04, D-03 and E-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The exact solution may contain an error, or a different drive convention | yes: second solver, same convention as Eq. (4) and the scripts | none | — |
| D-02, D-09 | Eqs. (1)-(2) also miss the data, so the experiment has something more | yes: a larger F explains the shift without quantum noise (I-3); extra physics would not be the vacuum of independent tone modes | none | — |
| D-03 | The three-mode window is centred near the measured one, and p.5 disclaims quantitative fits | partly | verdict lowered from Contradicted to Unsupported; severity stays Critical | p.5 (no quantitative fits) and Fig. 4(b) (centre near the window): no observable is computed, so the paper's data do not by themselves contradict the sentence, but nothing establishes "accurately reproduces" |
| D-04, D-05 | The sentences describe what the models do, and the models do show a shifted, saturated window | yes: the three-mode model does not solve Eqs. (1)-(2), and its stored curve has an extra term | none (D-05 confidence stays Medium) | — |
| D-06 | K > κ does invalidate mean field | yes: for the midpoint mode, which the single-mode Lindblad treats; the sentence concerns the pumps | none | — |
| D-01 | The deficit is evident at the stated F | yes | none | — |
| D-07 | The tones do hold about one photon each | yes: that part is granted; dominance is not shown | none | — |
| B-04 | Region III′ shows coexisting features | yes: granted in the narrower form | none | — |
| C-04 | The paper itself says "albeit at reduced detuning" and that the shift is underestimated | no | severity lowered Major to Minor | p.4: "albeit at reduced detuning" and "substantially underestimates the pump-induced AC Stark shift"; the conclusions build on the offset |
| E-03 | The claim says only "potential"; two-pump amplifiers are established and the instability is observed | no | verdict raised to Supported (a headline claim cannot be Partially Supported and Minor) | Abstract ("potential"), Fig. 2(c); no conclusion depends on a measured gain |
| E-04 | Parametric Kerr states are nonclassical in simulation | yes: no measured witness, and the stabilization rests on the three-mode model | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The exact-versus-single-mode comparison quoted an exact run with two-photon loss on the displaced field only, as "the same" loss | Compare like for like with single-photon loss only; state both placements of the two-photon loss; A-03 figures now from the single-mode model | 05, 06, group_D, group_A | D-02, A-03 | no |
| 2 | Three-mode window stated as -12.5 to -5 MHz; occupations as about 1.7 | Half-maximum range and 1.7-2.1; noted that the centre is near the data and that the extra term moves the curve about 1.05 MHz | 05, 06, group_D | D-03, D-05 | D-03, with correction 3 |
| 3 | D-03 judged Contradicted on an inferred shift | Unsupported | group_D, 06 | D-03 | yes |
| 4 | C-04 rated Major although the paper states the offset | Minor | group_C, 06 | C-04 | severity |
| 5 | E-03 judged against an amplifier claim stronger than the one made | Supported | group_E, 06 | E-03 | yes |

Final sweep: no source was marked as an error, so none remains in use. The phase files were searched for the replaced numbers.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the preprint-read sources were not opened (see the notes in `citations.json`).
