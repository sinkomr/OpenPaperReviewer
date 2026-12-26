# Review of "Coupling of two individual magnon resonators via a superconducting microwave resonator operating in the strong coupling regime"

| | |
|---|---|
| Paper | arXiv:2608.30454v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper places two permalloy stripes at 50 degrees to each other on a superconducting resonator and rotates an in-plane field to tune their ferromagnetic resonances together or apart. The central demonstration holds: the deposited data show both stripes coupling to one resonator mode, separating with field angle, and adding collectively when degenerate. The quantitative case for strong coupling of each stripe does not hold as written. It rests on a magnon linewidth of 150 MHz from a measurement that is not shown, while the paper's own field maps, refitted here with a physical magnon dispersion, require about 1.6 to 2.2 times that. The coupling is then about equal to or smaller than the magnon half width, and the cooperativity is nearer 40 than 97. Several quoted couplings also disagree with the arrows drawn in the figures.

**In plain language.** Two tiny magnetic strips both "talk" to the same superconducting circuit, and turning the magnetic field lets the experimenters bring them in or out of tune. That part is convincing. How cleanly each strip exchanges energy with the circuit is overstated, because the strips lose energy faster than the paper assumes.

## 2. What the paper establishes

- A planar two-stripe device with no local bias coils, tuned by field angle alone (D-02, A-08, D-03).
- Both stripes couple coherently to one resonator mode, with a clearly larger collective coupling when degenerate (D-01, C-05, C-02, C-09). Refits give about 180 MHz against about 120 MHz for the one-stripe device at +/-25 degrees, close to the factor of about 1.47 expected for two slightly wider stripes.
- The expected shift of the resonance field with angle, in both devices (B-01, B-06, B-08, C-08), and the simulated trend (A-04, A-05).
- Resonator parameters that match the deposited fits (A-01, A-02).
- Raw data, scripts and simulation inputs are deposited, which allowed these checks.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The magnon linewidth is understated, and individual strong coupling is not established (B-03, B-05)

**What the paper says.** g/2pi about 140 MHz, gamma/2pi about 150 MHz (FWHM, "control sample"), kappa/2pi = 5.36 MHz, C about 97; "both individual ferromagnets exhibit strong coupling".

**What the data show (calculation on the deposited maps [C-001]).** A coupled-mode fit fixes g^2/S and gamma/S, where S is the slope of the magnon frequency with field. For physical slopes (75 to 105 MHz/mT) the magnon full width is about 235 to 330 MHz. The ratio g^2/gamma, which does not depend on S, is about 54 MHz at zero angle against 131 MHz for the paper's pair. The procedure recovers a true 150 MHz from synthetic data built with the same model. With the paper's kappa, C is then about 40 rather than 97 (about 50 with the kappa fitted on that map); C much larger than 1 survives (B-04, Minor).

**Consequence.** g/(gamma/2) is about 0.8 to 0.95 for one stripe at S = 75 to 105. In the two-stripe fits it is about 1.0 to 1.2 for the stripe near the field and 0.6 to 0.9 for the stripe at 45 to 65 degrees. The usual criterion, g above both damping rates [C-008], is therefore not met with any margin for individual stripes. The collective coupling at 25/-25 does exceed the half width, by about 1.1 to 1.35, so "strong coupling" survives for the degenerate pair and the title can stand in that sense. High cooperativity survives everywhere.

**Outside comparison.** A closely similar Py stripe at 1.4 K was given a half-width damping of 178 MHz [C-002], converted from field width in a different way. A half width of 150 MHz would agree with the refit; a full width of 150 MHz does not.

**What would resolve it.** A shown FMR linewidth of the same stripe geometry at 1.6 K and 5.5 GHz, and a joint fit of the maps with both widths and the dispersion stated.

**Limits of this finding.** It depends on a single-mode model and on the slope S, which the maps do not fix: with S = 54 they also allow 150 MHz (and then g near 100 MHz), with a somewhat worse residual. The review rules that out because a Kittel mode with the paper's simulation magnetization has S of at least 70. The confidence is Medium.

## 4. Minor and cosmetic points

- The cooperativity of 97 refits to about 40 with the paper's kappa (B-04); it remains much larger than 1.
- Quoted couplings at +/-25 degrees (145 and 127 MHz) do not match the figure's own 2g arrows (about 104 and 96 MHz) or refits, which give nearly equal values (B-11). The Fig. 4(d) arrow gives about 150 MHz against 171.5 in the text (C-03).

![Cropped panels with the drawn 2g arrows and the quoted values](figures/arrows_vs_text.png)

*Compare each arrow's frequency span with the value quoted in the text. From Figs. 3(b) and 4(d) of Kamalasanan et al., arXiv:2608.30454v1; cropped, with titles added by this review.*

- The statement that non-interacting stripes would add only intensity is wrong: two modes on one resonator add in g^2, which is the coupling through the resonator (C-04). The conclusion it was meant to support stands (C-05).
- g = 140 MHz has no stated method or uncertainty (B-02); "coupling largest at 0 degrees" is not separable from +25 and conflicts with the quoted 145 MHz (B-07).
- Resonance fields at +/-25 refit to 23.6 and 22.2 mT, not 24.25 and 21.5 (B-10). The attribution of the asymmetry to the resonator layout is untested; a field-angle offset is a simpler candidate (B-12).
- The 90-degree data are not shown (B-09); no 50 or 55 degree two-stripe data were found (C-07).
- No dynamic mode profile is shown despite the introduction (A-07). The generalization to macroscopic systems is undemonstrated (D-04). In Ref. [23] the coils are radio-frequency drives (D-05).
- A small second feature near 13 mT in the two-stripe maps is not discussed (C-02).
- The simulated stripe is 14 um wide against 12-13 um in the device (A-06).
- Cosmetic: the bare-resonator text cites Fig. 2(a) instead of 2(b); the Fig. 4 caption swaps panels (a) and (b); "ot exacty" in the Fig. 3 caption; the unit is missing after g = 140; the text says phi1 increases while phi2 decreases where magnitudes are meant.

## 6. References

Refs. [11], [12], [20], [21], [22] and [3] support their use (read as arXiv versions). Ref. [23] supports it in part. Ref. [25] was not opened.

## 7. Methods

Spectroscopy is adequately specified and the data are open. The main gap is the extraction of g and the linewidth, which is not described and uses a width from unshown data. The angle axis has no stated calibration and the resonance fields are not symmetric in angle. The simulations are adequate for the qualitative trend they support.

## 8. What would settle the open questions

1. FMR linewidth of the same film and stripe at the experiment's temperature and frequency (smallest set for I-1, with item 2).
2. A published joint fit of each map (g, kappa, gamma, magnon dispersion) with uncertainties.
3. A fine angular scan to calibrate the field direction.
4. The 90, 50 and 55 degree maps.
5. The origin of the feature near 13 mT, for instance by repeating with reversed sweep.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: coherent coupling of two stripes via the resonator | established |
| A-08: separate tuning by field rotation | established |
| B-05: each stripe strongly coupled | established in part |
| D-02: no local bias coils, easier integration | established |
| D-03: one or two resonance frequencies | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bare resonator | 1 | Supported | none | High |
| A-02 | Loaded resonators | 1 | Supported | none | High |
| A-03 | Origin of the added loss | 1 | Supported | none | Medium |
| A-04 | Simulated angle dependence | 1 | Supported | none | High |
| A-05 | Simulated static magnetization | 1 | Supported | none | High |
| A-06 | Shortened simulated stripe | 1 | Supported | none | Medium |
| A-07 | Extraction of spin-dynamics profiles | 1 | Unsupported | Minor | High |
| A-08 | Separate tuning by one field angle | 1 | Supported | none | High |
| B-01 | Avoided crossing with one stripe | 1 | Supported | none | High |
| B-02 | Coupling strength at zero angle | 2 | Partially Supported | Minor | Medium |
| B-03 | Magnon linewidth | 2 | Contradicted | Major | Medium |
| B-04 | Cooperativity | 2 | Partially Supported | Minor | Medium |
| B-05 | Individual strong coupling | 2 | Partially Supported | Major | Medium |
| B-06 | Minimum resonance field | 1 | Supported | none | High |
| B-07 | Coupling largest at zero angle | 1 | Partially Supported | Minor | Medium |
| B-08 | Crossing moves with angle | 1 | Supported | none | High |
| B-09 | No signal at 90 degrees | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Resonance fields at plus and minus 25 | 1 | Partially Supported | Minor | Medium |
| B-11 | Coupling differs between plus and minus 25 | 1 | Contradicted | Minor | Medium |
| B-12 | Cause of the asymmetry | 1 | Unsupported | Minor | Medium |
| B-13 | Resonator frequency depends on angle | 1 | Supported | none | High |
| C-01 | Choice of 50 degrees | 1 | Supported | none | Medium |
| C-02 | Symmetric case | 1 | Supported | none | Medium |
| C-03 | Collective coupling value | 2 | Partially Supported | Minor | Medium |
| C-04 | What non-interacting stripes would show | 1 | Contradicted | Minor | High |
| C-05 | Coupling through the resonator | 2 | Supported | none | Medium |
| C-06 | Widening and third state | 1 | Supported | none | Medium |
| C-07 | Onset of two separate crossings | 1 | Partially Supported | Minor | Medium |
| C-08 | Same systematics as one stripe | 1 | Supported | none | High |
| C-09 | Dark state | 1 | Supported | none | High |
| D-01 | Coherent coupling of two stripes | 2 | Supported | none | Medium |
| D-02 | No local bias coils | 1 | Supported | none | Medium |
| D-03 | One or two frequencies | 1 | Supported | none | High |
| D-04 | Method generalizes | 1 | Unsupported | Minor | Medium |
| D-05 | Prior local-coil experiments | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Data record, Zenodo 22125983 | full_text | confirmed |
| C-002 | Li et al. 2019 | full_text | confirmed |
| C-003 | Hou and Liu 2019 | full_text | confirmed |
| C-004 | Zhang et al. 2015 | full_text | confirmed |
| C-005 | Li et al. 2022 | full_text | confirmed |
| C-006 | Song et al. 2025 | full_text | confirmed |
| C-007 | Pishehvar et al. 2025 | full_text | confirmed |
| C-008 | Zhang et al. 2014 | full_text | confirmed |
| C-009 | Aharoni 1998 | none | unverified |

## Appendix C: Limits of this review

- Cited works were read as arXiv versions, not as published. Aharoni (1998) was not reached: OpenAlex listed no open copy and an arXiv title search gave nothing; the demagnetizing formula was used from recollection.
- The control-sample linewidth measurement is not available.
- The refits are the reviewer's own, with one model family; two alternative cross-checks were unstable. They use magnitude data only.
- The figure arrows were measured from a 300 dpi rendering, about +/- 10 MHz.
- Simulations were not rerun.
