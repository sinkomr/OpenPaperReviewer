# Review of "Unconventional Pressure Evolution of Spin-Density-Wave State in La3Ni2O7"

| | |
|---|---|
| Paper | arXiv:2608.17505v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows a B1g Raman peak in La3Ni2O7 under pressure and reads it as the spin-density-wave (SDW) gap. It reports that the gap and the transition temperature TSDW both rise, that 2Δ/kBTSDW stays constant (strong coupling), and that broadening shows enhanced damping and a less coherent SDW. The peak's hardening (Δ = half the peak energy, 41.3 to 49.6 meV between 1.23 and 13.51 GPa) and broadening (13 to 35 meV) are shown. The rise of TSDW is not: the paper's own values are flat within their scatter (0.1 ± 0.6 K/GPa with equal weights, 1.4 ± 1.3 K/GPa weighted). That matters most, because the "enhanced SDW", the parallel evolution of Δ and TSDW and the constant ratio are built on it. The method behind TSDW is in a supplement that is not available.

**In plain language.** The researchers squeezed a nickel-oxide crystal and watched how it scatters laser light. One feature in the light clearly moves to higher energy and gets wider under pressure. Their data do not show that the temperature at which the magnetic order sets in also goes up. What the feature is, and why it widens, is still open.

## 2. What the paper establishes

- A broad B1g feature near 670 cm-1 at 1.23 GPa (A-03) moves steadily to higher energy, levelling off above about 10 GPa (B-01). The shift is visible in the raw spectra.
- The feature broadens (B-03). The low-pressure part of the broadening needs no fit to be seen.
- All 14 spectra are shown with their fits, to 16.51 GPa in argon.
- Earlier NMR and µSR work does find TSDW rising below 3 GPa (A-04), and theory proposals are reported fairly (E-05).
- No earlier Raman study of this feature under pressure was found (E-06, low confidence).

## 3. Main problems

### 3.1 Critical

#### I-1: The data do not show TSDW rising (C-02, C-03, C-05, E-01, E-03)

The abstract says TSDW shows "an overall increase with pressure", and the text that it rises monotonically and in parallel with Δ. The Fig. 1 points are 157.6 K at 1.23 GPa, 141.8 at 2.98, 138.7 at 9.71 and 158.8 at 13.51, with bars mostly 10–21 K. Eight of the 12 successive steps are downward. A constant is not rejected. The weighted slope depends mainly on one point at 6.90 GPa whose bar (0.8 K) is far smaller than its neighbours'; without it the slope is −0.2 ± 1.1 K/GPa. Over the same points Δ rises clearly (0.71 ± 0.08 meV/GPa). So the parallel evolution (C-05), the "natural explanation" for both rises (E-01) and the contrast with other families built on both (E-03) lack their second half. A rise is not excluded: the 95% range reaches about 1.5 K/GPa with equal weights and 4 K/GPa weighted. µSR finds 2.8 K/GPa below 2.3 GPa [C-001], but that is a different measurement and cannot stand in for this one.

![Redrawn trends](figures/trends.png)

*Top: TSDW (red) shows no trend while Δ (blue) rises. Bottom: plotted ratios against ratios recomputed from Figs. 1 and 3a. Redrawn by this review from values read from the vector graphics of Figs. 1, 3a and 3b of Zhou et al., arXiv:2608.17505v2; T and Δ are divided by their means.*

**What would resolve it:** TSDW with few-kelvin statistical uncertainty, or a magnetic probe above 3 GPa.

### 3.2 Major

#### I-2: How TSDW was measured is not shown, and it disagrees with magnetic probes (C-01, C-04)

No temperature-dependent spectrum, integration window or intersection fit is given. The bars are the spread among four fits and range from 0.8 to 21 K. The Raman slope is lower than the µSR slope [C-001] (clearly with equal weights, by only about one standard error with bar weights), as the paper says; it attributes this to different probe sensitivity without a test. A transition has one temperature, so either the Raman number is not TSDW, or one extraction or sample condition differs (reasoning, not a sourced fact). A later preprint from an overlapping group replots these TSDW values with visibly different numbers at some pressures [C-010].

#### I-3: "Constant ratio" and "strong coupling" are narrower than stated (C-06, C-09)

Fig. 3b goes from 6.0 at 1.23 GPa to 6.8–7.9 above 3 GPa. The points from 2.98 GPa up agree with one another; the lowest one sits below them, and a linear fit gives 0.11 ± 0.04 per GPa, although the bars do not exclude a constant over all 13 points. The ratios are well above 3.52 if the B1g peak is a gap, but the ambient-pressure study the paper builds on also reports about 3.4 in B2g [C-005]. "Strong coupling" therefore applies to the B1g feature, not shown for the SDW state as a whole. Fig. 3b was also not updated to the v2 temperatures (section 4, C-08).

#### I-4: The gap assignment is assumed (B-02, D-01)

The paper states that a magnetic contribution is not excluded, then speaks of the "SDW gap" throughout the abstract and summary. One ambient-pressure study assigns the B1g feature to two-magnon scattering [C-006]; another to the gap [C-005]. Only 20 K B1g spectra are shown under pressure, so nothing separates the two. The "temperature evolution" cited for the association is not shown.

#### I-5: A broader peak does not show damping or a less coherent SDW (D-02, D-03, E-04)

Linewidth alone cannot separate damping from a spread of energies, as the Discussion allows ("and/or a broader distribution"), though the abstract does not. Argon is not ideally hydrostatic at these pressures [C-007]. A simple spread of 1–2 GPa would add only about 1.4–2.8 meV against a 21 meV increase (calculation from dΔ/dp), so pressure averaging alone is not enough; shear and disorder are untested. No quantity measures the coherence of the ordered state. The headline "enhanced but less coherent SDW" reduces to: the B1g feature hardens and broadens.

#### I-6: A conflicting high-pressure study is not discussed, and no SDW data reach the superconducting region (A-06, E-02)

Ref. [23] tracked a density-wave gap by pump-probe spectroscopy and found it falling from about 66 meV to about 20 meV by 13.3 GPa, with the transition falling from 151 to 110 K [C-003]. The paper cites it only among studies of phase boundaries. Probe, pressure medium or sample differences may explain the conflict; the paper should say which. "Superconductivity emerges near 14 GPa within the SDW-ordered regime" has no SDW measurement above 13.51 GPa, no parameter from the 16.51 GPa spectrum (the last data are about 0.5 GPa below the onset), and sits uneasily with the Discussion's "as the SDW state is suppressed at high pressure".

## 4. Minor and cosmetic points

- C-08: Fig. 3b matches the v1 Fig. 1 temperatures to 0.1 K, not those of v2 (differences up to 6.7 K; at 9.71 GPa the current data give 8.24, not 7.86). Replot.
- C-07: "around ∼7.5 over the entire pressure range": the mean is 7.2, with 6.0 at 1.23 GPa.
- A-01: "hydrostatic" should be qualified for argon; parameters stop at 13.51 GPa.
- A-02: show the B2g spectra that carry the null statement.
- A-05: the La5Ni3O11 source measures a transport TDW and only speculates that it is SDW.
- State that Δ is half the peak energy. The cyan guide in Fig. 2 keeps rising above 10 GPa where the fitted Δ is flat.

## 6. References

Full text (preprint versions) was read for [13], [19], [20], [21], [23], [34], [49], [50]. [13], [19], [20], [34] support their use; [21], [49], [50] in part; [23] in part, with the opposite gap trend left unsaid. Published versions were not opened. Other references were checked for record only.

## 7. Methods

Sound: spectra and fits shown for every pressure; ruby calibration; 95% intervals on Δ and Γ. Gaps: no pressure-spread data; fit parameters and background robustness absent; TSDW procedure not shown; trends not fitted; no gap-versus-magnon test; Fig. 3b out of date; no supplement or data statement.

## 8. What would settle the open questions

1. **Smallest set for I-1:** temperature series, integration window and intersection fits at every pressure, with statistical uncertainties and a fitted dTSDW/dp.
2. Temperature and B1g/B2g series under pressure to test gap against two-magnon.
3. A helium-medium repeat with ruby linewidths and decompression.
4. A magnetic probe above 3 GPa.
5. Raman and pump-probe on crystals from one batch in one medium.
6. Replot Fig. 3b.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: the peak energy shifts upward | established |
| B-02: the SDW gap rises about 20% | established in part |
| B-03: the peak broadens | established |
| C-02: TSDW rises overall | not established |
| C-06: ratio pressure independent | established in part |
| C-09: robust strong coupling | established in part |
| D-02: broadening indicates enhanced damping | established in part |
| D-03: SDW becomes less coherent | established in part |
| E-04: unusual evolution, enhanced but less coherent | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Raman study to 16.51 GPa | 1 | Partially Supported | Minor | Medium |
| A-02 | No B2g peak under pressure | 1 | Cannot Evaluate | Minor | High |
| A-03 | Feature near 700 cm-1 | 1 | Supported | none | High |
| A-04 | NMR, µSR: TSDW rises | 1 | Supported | none | High |
| A-05 | La5Ni3O11 TSDW rises to 13 GPa | 1 | Partially Supported | Minor | High |
| A-06 | Gap evolution poorly understood | 2 | Partially Supported | Major | High |
| B-01 | Peak shifts upward | 2 | Supported | none | High |
| B-02 | Gap 41.3 to 49.6 meV | 2 | Partially Supported | Major | Medium |
| B-03 | Peak broadens | 2 | Supported | none | Medium |
| C-01 | Gap and TSDW extraction | 2 | Cannot Evaluate | Major | High |
| C-02 | TSDW overall increase | 2 | Unsupported | Critical | High |
| C-03 | Both rise monotonically | 2 | Unsupported | Major | High |
| C-04 | Probe sensitivity explains difference | 2 | Unsupported | Major | Medium |
| C-05 | Δ and TSDW in parallel | 2 | Unsupported | Major | High |
| C-06 | Ratio pressure independent | 2 | Partially Supported | Major | Medium |
| C-07 | Ratio about 7.5 | 1 | Partially Supported | Minor | High |
| C-08 | Fig. 3b ratio | 1 | Contradicted | Minor | High |
| C-09 | Strong coupling | 2 | Partially Supported | Major | Medium |
| D-01 | Gap assignment | 2 | Unsupported | Major | Medium |
| D-02 | Enhanced damping | 2 | Partially Supported | Major | High |
| D-03 | Less coherent SDW | 3 | Partially Supported | Major | High |
| D-04 | Inhomogeneity may broaden | 1 | Supported | none | Medium |
| E-01 | Exchange explains both rises | 2 | Partially Supported | Major | Medium |
| E-02 | SC emerges within SDW regime | 3 | Unsupported | Major | Medium |
| E-03 | Distinct response among families | 2 | Partially Supported | Major | Medium |
| E-04 | Unusual evolution | 3 | Partially Supported | Major | High |
| E-05 | Theory: weakened order | 1 | Supported | none | Medium |
| E-06 | First such Raman study | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Khasanov et al., µSR (arXiv:2402.10485v3) | full_text | confirmed |
| C-002 | Zhao et al., NMR (arXiv:2402.03952v2) | full_text | confirmed |
| C-003 | Meng et al., pump-probe (arXiv:2404.19678v2) | full_text | confirmed |
| C-004 | Shi et al., La5Ni3O11 (arXiv:2502.01018v1) | full_text | confirmed |
| C-005 | He et al., ambient Raman (arXiv:2602.07998v2) | full_text | confirmed |
| C-006 | Gim et al., ambient Raman (arXiv:2602.05365v2) | full_text | confirmed |
| C-007 | Tateiwa and Haga, pressure media (arXiv:1001.0454) | full_text | confirmed |
| C-008 | Le et al. (arXiv:2501.14665v3) | full_text | confirmed |
| C-009 | Bötzel et al. (arXiv:2606.23022v1) | full_text | confirmed |
| C-010 | Zhang et al., later high-pressure Raman (arXiv:2611.39741v1) | full_text | confirmed |
| C-011 | Devereaux and Hackl, review (arXiv:cond-mat/0607554) | full_text | confirmed |
| C-012 | Mandyam et al. (arXiv:2510.02429v2) | full_text | confirmed |
| C-013 | Zhou et al., v1 of this preprint (arXiv:2608.17505v1) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available, so the TSDW extraction, fit details and B2g data were not assessed.
- External sources were read as preprints, in the parts relevant to each use (targeted reading, not cover to cover).
- Most of the paper's background references were not opened; no finding rests on them. Citation verification covers the sources this review relies on (Appendix B).
- The statement that a two-magnon energy would rise under pressure is the review's judgement; no source for it was opened.
- Values were read from the PDF's vector graphics; raw data are not available. Straight-line fits treat the plotted bars as weights although the TSDW bars are not statistical.
- No person has checked this review.
- Helper agents that only fetched web pages were used in Phases 0 and 3; the tool did not report their model. The only content taken from them is the paper's arXiv listing.
