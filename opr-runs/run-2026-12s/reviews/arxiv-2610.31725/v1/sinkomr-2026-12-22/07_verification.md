# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Maity et al. 2026, ref. [30] | metadata | could not open | — | entry added (it was cited in B-02 without one); kept as unverified; no finding rests on its content |
| C-011 | Mali et al. 2022, ref. [19] | metadata | could not open | — | entry added (named in the limits); kept as unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). C-001 and C-002 were checked against the cached full texts; C-003 to C-009 against abstract records (OpenAlex). The record lookup returned HTTP 429 for C-004 on the last run; its title, authors, year, volume and article number were confirmed through OpenAlex.

Two reference strings were completed, with no change to any statement: a year on C-001, and authors, volume and page on C-007.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 step absorption | residuals ≤ 2.8 (x = 0.1), 2.2 (x = 0) cm−1 for a 10 cm−1 step | 2.7–3.0, 2.0–2.3 | independent script: κ = 0, modes at 143, 460, 630 cm−1, 27-point and 5 K grids, two-sided fit of ω0 + C f(T) | yes |
| E-02, added | a κ ≥ Λ complete rotation mimics a partial one | fit rms 0.3–0.7 noiseless; 1.0–1.5 with 1.5 cm−1 noise | complete rotation, step 8 cm−1, κ = Λ to 3Λ, same pipeline, then grid fit of Eq. (8) plus offset | new result |
| E-02, defence | — | κ = 0: residual peak about 2 cm−1, no large bump | same script | qualifies the finding |
| B-04 | ratio 4.2; about 7 in absolute units | 4.25; 7.4 | 3.1/0.73; 5.2/0.7 (Fig. 5c, re-read) | yes |
| E-08 | full widths 112–136, 82–97 K; 54 ± 21, 15 ± 8 K | same | 2Δ from Table 3; errors in quadrature | yes |
| C-04, added | Gaussians at 40–85 % of peak at innermost baseline points | 0.43 (250 K) to 0.87 (310 K) | exp(−(T−Tc)²/2σ²) with Table 3 values, at 250, 275, 310, 315 K | yes |
| C-07 | threshold 2.97 | 3.00 (covariance), 2.66 (correlation) | 4000 sets of 27 × 12 unit noise | yes |
| D-04 | 0.975, 0.970 | 0.975, 0.970 | correlation of P and P² | yes |
| D-05, E-07 | 1.4×10⁶ erg cm−3; regions about 5 nm; 18–38 nm | 1.43×10⁶; 4.9 nm; 17.6–38 nm | (Kc−Ka)S² = 0.054 meV per Fe over 60.5 Å3; Eq. (28) | yes |
| A-05 | Ni/(Fe+Ni) 0.061; (Fe+Ni)/La 0.89 | 0.061; 0.885 | weight fractions over atomic masses | yes |
| C-09 | 3.1 %, 2.3 % | 3.1 %, 2.3 % | 14/450; 10.5/459.5 | yes |

Figures looked at again: Fig. 4a at 1200 dpi (the ZFC curve dips near 290 K and spikes near 322 K; the FC curve is smooth at both, as the review says), Figs. 5 and 7 (values confirmed), Fig. 2c (label confirmed).

## 3. Quotations

All 45 claim texts were matched by program: 33 exact, 2 as words only (A-02, B-08), 10 not found (A-06, B-06, C-03, C-05, D-01, D-02, D-06, E-01, E-07, E-11). All 12 were then compared by hand with the extracted text or page images and are verbatim apart from hyphenation, column interleaving and symbols. Paper quotations in the synthesis were compared; none was found wrong.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was brought into line with the blocks after the severity changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | The wording is "favors" and "indirect", and neutron work is proposed | partly | answered: abstract and conclusions still draw implications from it; Critical kept | — |
| E-02 | A step-dominated complete rotation cannot make the large localized bump | no | severity lowered Critical to Major; shape argument and its limit written into the block | §3.5, Eq. (7) and Fig. 9: with \|Λ\| > \|κ\| a complete rotation gives mainly a ramp, not the bump seen, so the preference survives in a conditional form |
| F-01 | "Suggest" is cautious; reorientation without magnetic rare earth is known | yes | none | — |
| F-02 | Only an "indirect probe" is claimed | yes: never benchmarked | none | — |
| B-02 | Dips recur at three fields and in two samples | yes, FC lacks them | none | — |
| B-03 | Field-independent temperature argues for a real feature | yes | none | — |
| B-04 | The ratio compares each sample's main anomaly | yes | none | — |
| B-05 | Worded as "suggest" | yes; the conclusions rely on it | none | — |
| C-04 | Windows were chosen from χ to avoid selection bias, and the response is weak at its edges | yes; numbers added showing it is not weak there | answered with evidence | — |
| C-05 | Figs. 7 and 9 show the return | yes: partly imposed by the fit | none | — |
| C-06 | PC1 far exceeds the noise null | yes: shared instrumental or fitting causes untested | none | — |
| C-11 | "Common" need not mean all of the variance | yes | none | — |
| E-03 | The size argument excludes wobbling independently of position | noted only in passing | severity lowered Major to Minor | §3.6, p. 10 and Eq. (28): the size argument, stated for x = 0, applies to the larger x = 0.1 bump, so wobbling stays disfavoured |
| E-07 | Worded as "possibly through strain or defects" | yes: the loss of anisotropy is unmeasured and E-01 needs it | none; wording about single-ion anisotropy made exact | — |
| E-08 | The direction of narrowing holds | yes | none | — |
| E-09 | Only consistency is claimed | partly | verdict and severity kept: a headline claim judged Partially Supported is Major by the rubric; block states what "consistent with" does support | — |
| E-11 | Nothing in the abstract or conclusions depends on a larger rotation | no | severity lowered Major to Minor | §4 Conclusions, p. 11 (no rotation size is claimed) and App. A.3: the conclusions stand without the sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 omitted the shape argument in the paper's favour | added, with a second simulation; severity Major | group_E.md, 06_synthesis.md | E-02 | no |
| 2 | E-03 and E-11 rated above what their removal does to the conclusions | Minor; issue headings and §4 updated | group_E.md, 06_synthesis.md | E-03, E-11 | no |
| 3 | E-07 called removing single-ion anisotropy "all of it", ignoring DM terms | reworded | group_E.md | E-07 | no |
| 4 | Hematite facts recalled from memory not marked; Morin transition worded as ordering | marked as recalled; reworded | group_A.md, group_B.md, group_E.md | A-07, B-08, E-09 | no |
| 5 | C-04 lacked the size of the overlap; x = 0 upper range given as 315 K only | added | group_C.md | C-04 | no |
| 6 | B-03 did not note the paper's "no ZFC–FC bifurcation" | added | group_B.md | B-03 | no |
| 7 | [30] cited without a table entry; [19] not in the table | C-010, C-011 added as unverified | citations.json, 06_synthesis.md | B-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (B-02: that the pristine data were previously reported, which is the paper's own statement) and C-011 (none). Neither carries a verdict or a severity. Numbers the paper takes from [14] were not checked (C-008 confirms only that it reviews spin reorientation). Recalled hematite facts are marked as such where used.
