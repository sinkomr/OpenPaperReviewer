# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, without the reasoning that produced them)
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004 (4 sources). Records matched by `scripts/verify_citations.py` (4 of 4); each recorded supporting quotation was found mechanically in the downloaded arXiv text. The supplement of C-001 was found to argue for a narrow transparency spread in its own array, which the review had not reported (correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10, I-1 | 70/30 mix fitted by τ = 0.925, misfit 0.017, B0 6% | depends on the fit range: τ 0.88-0.97, max misfit 0.020-0.024; to 0.96 B0: τ 0.94, 0.022, B0 5% | f/f0 = [I(πb)/(πb)/I'(0)]^½ summed over the mix; grid fit of τ and B0 scale, 40 points, b ≤ 0.94-0.97 | partly; corrected |
| C-10 | uniform 0.805-0.995 matched by τ = 0.90 to 0.005 | τ 0.90-0.91, ≤ 0.008 | same | partly; corrected |
| C-11 | ΔN = 16.2 meV, N = 124; cooldown 2: LJ 124 pH, 24 meV, N 187 | 16.15 meV, 124; 124.5 pH, 24.2 meV, 187 | ħ²/(e²τLJ), ÷ 130 µeV; 180 × (2.37/2.85)² | yes |
| I-2 (old), C-11 | zero-field f 2.37 → 2.86 GHz | 2.37 → 2.85 GHz | read from Fig. C.2a | yes, within reading error |
| D-02 | 0.22 µA against plotted 0.05 | 0.219 µA; panel 3g peaks at 0.05 | Φ0/(2π × 1.5 nH) | yes; but panel g has its own unlabelled axis, not the 3e axis (correction 4) |
| C-05 | side lobes 0.58, 0.48, 0.41; sinusoid 0.47, 0.36, 0.30; τ = 0.896: 0.54, 0.43, 0.36 | same; τ → 1: 0.58, 0.46, 0.40 | Fig. 2b apexes over 2.83 GHz; model maximum per lobe | yes; wording of "agree" corrected (correction 3) |
| C-04 | B0 geometric 0.667 mT | 0.667 mT | Φ0/(1 µm × 3.1 µm) | yes |
| E-04, B-02 | 50.8 nH, 44 fF, 1.07 kΩ; θ1 0.704, f0 3.36 GHz | 50.76, 44.1, 1073 Ω; 0.704, 3.365 | 282 × 180 pH; θ tan θ condition at 2.368 and 11.17 GHz | yes |

## 3. Quotations

`build_claims.py` matched 29 of 31 claim texts exactly. A-02 and E-04 were not matched (column break, unit glyphs) and were checked by hand: both are verbatim and correctly located. Short paper quotations used in the Major findings were checked against the text and are verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Segmenting the film into submicron islands severely restricts vortex nucleation and flow; high impedance reduces the effect of residual loss (Sec. I) | no | answered with evidence; Major kept | — |
| C-10 | It is only "suggests"; [57] shows that a near-unity average implies a narrow spread; side lobes also follow high τ | no | answered with evidence (side lobes do not separate mixtures; the [57] argument uses small phase bias and its own array); numbers corrected; confidence High → Medium; Major kept, since the conclusion states "highly homogeneous" | — |
| C-11 | It is an estimate with an assumed gap and a stated ~20% on LJ; the sample aged 120 days in air between cooldowns | partly | severity lowered Major → Minor | Sec. III, p. 3 (~20% systematic); Sec. V, p. 5 ("we assume", "estimate"); App. C and Fig. C.2 (ageing). 123 follows from cooldown-1 data and no other claim uses it, so adding the uncertainty and cooldown label leaves every conclusion standing |
| E-01 | The method is established [57]; LJ and patterns were obtained for both devices; the failed fit on B is stated openly (Sec. V, Fig. 3) | yes, in E-01 | none: Sec. VI calls the tool "robust" without that limitation, and the headline claim survives only in narrower form (Major) | — |
| E-06 | "Candidate" is a prospect; gate tunability is known for the platform; 1.1 kΩ exceeds ħ/(4e²); impedance can be raised | yes, in E-06 and I-3 | none: the sentence says "ideal", no loss is measured and [C-002] reports high loss in this material (Major kept) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The case for a narrow spread made in [57] was not reported or answered | Added and answered | group_C, synthesis, ref_57, citations.json | C-10 | no (confidence High → Medium) |
| 2 | Mixture-fit numbers held only for one fit range | Range stated; side-lobe test of mixtures added | group_C, synthesis | C-10 | no |
| 3 | Unfitted side lobes were said to "agree" or be "compatible" with the fit, although they lie above the τ ≈ 0.9 prediction | Reworded; noted as a residual | group_C, synthesis | C-06, C-08, C-05 summary text in synthesis | no |
| 4 | Fig. 3g said to share the µA axis of 3e | Own, unlabelled axis; µA is an inference | group_D, synthesis | D-02 | no (confidence High → Medium) |
| 5 | C-11 rated Major | Minor; finding moved to the minor list; I-3, I-4 renumbered I-2, I-3 | group_C, synthesis | C-11 | severity only |
| 6 | The paper's design argument against vortex loss was missing | Added and answered | group_A, registry, synthesis | A-04 | no |
| 7 | E-06 registry listed [90] as cited for the sentence | Removed; [90] is cited in Sec. I | registry | E-06 | no |

Final sweep: no source was marked as an error. A search for the old mixture values and old finding numbers found no remaining use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Other references of the paper were checked as records at most, and the review says so.
