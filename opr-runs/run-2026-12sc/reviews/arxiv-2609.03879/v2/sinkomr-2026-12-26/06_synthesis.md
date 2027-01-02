# Review of "Multi-tesla operation of high-temperature superconducting cavities for accelerated axion dark matter searches"

| | |
|---|---|
| Paper | arXiv:2609.03879v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports cavities made from REBCO tape with the metal substrate peeled off, and an axion search with one of them. The measured results mostly stand: an unloaded quality factor of about 1.4 × 10^7 at 8 T and 5.4 GHz, a system noise temperature near 180 mK, a fivefold loaded-Q gain over an earlier copper cavity, and new limits to 1.4 × KSVZ in a 13 MHz band. The explanations and the framing go further than the data. No measurement isolates what the copper backing does about seam losses or what limits each cavity, and one stated mechanism disagrees with the paper's own numbers. The 8.3-fold scan-rate figure compares two different set-ups: volume, form factor, field and noise temperature supply a factor of 4.8, as much as the quality factor does or more.

**In plain language.** The team built a superconducting box that rings much longer than a copper one, even in a strong magnet, and used a related box to look for dark matter. The measurements look sound. The reasons given for why some boxes work better than others have not been tested. About half or more of the advertised speed-up of the search comes from things other than the superconductor.

## 2. What the paper establishes

- **Peeled tape works as a cavity wall** (A-01, A-03, A-04). Meridional segments run along the TM010 wall currents, and the copper stabilizer backs them.
- **The high-field quality factor** (C-01, C-02). A three-channel fit with weak coupling gives 1.42 × 10^7 at 8 T, about two hundred times what cryogenic copper would give. Fig. 2a shows the value is (1.20 ± 0.03) × 10^7 while the field is ramping and about 1.37 × 10^7 after the hold. One device.
- **The other cavities' values** (C-03, C-04, C-08) as read from Fig. 2a.
- **Seam physics, as far as the model goes** (A-05, A-06). The below-cutoff argument and the decibel values are correct for transmission through a slot.
- **Surface-resistance context** (B-03, B-05).
- **The operating haloscope** (D-01, D-02, D-04, D-05, D-06, D-07): stable loaded Q and coupling, cold cavity, and a noise temperature consistent with its own noise budget.
- **The search** (F-01 to F-04). Rough signal-to-noise and scaling estimates agree that the quoted sensitivity is reachable; the raw and filtered spectra and the near-Gaussian grand spectrum are shown.
- **The tabulated hardware ratio of 20.0** recomputes factor by factor (E-01).
- **Cited prior work** is reported correctly where it could be opened (C-09, G-03 to G-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The credit given to the copper backing and to wedge rigidity is not isolated (A-07, A-08, C-05)

The 14-seam cavity reaching 1.4 × 10^7 shows that seams need not prevent a high Q. It does not show which design feature achieves this. Eqs. (1)–(2) give how much of the wave leaks out through a slot, not the ohmic loss on the slot faces, which sits in the top few µm: the film edge and, below it, silver and copper. My estimate puts that loss at 2 to 4 µΩ for gaps of 10 to 20 µm in cavity No. 4, small against 31 µΩ, uncertain by a factor of 2 or more. The same simple model is in the authors' favour on one point: a resistive substrate in place of the deeper copper would add very roughly 10 to 40 µΩ. That is a model result which neither the paper nor any measurement establishes.

The two comparisons offered do not settle it. For prototype No. 1, the source of the earlier work shows that the Ni-9W substrate costs a great deal at low field: Q rises from 180,000 to 335,000 as the alloy saturates near 0.23 T, about 1 mΩ of loss [C-002]. So fields do reach that substrate, more strongly than my slot estimate (0.07 mΩ on an assumed 0.1 Ω) predicts. What remains at 8 T, and whether gap depth is the route, is not shown, and No. 1 also differs in film, pinning and frequency. The 2.27 GHz cavity has about 100 µΩ of loss where ν² scaling predicts 5.5 µΩ, but on the same rough model seams would need to be about 0.6 mm wide to supply it. No gap width, warm or cold, is reported. The text gives the tolerance as below 10 µm, below 20 µm and 10 to 20 µm in different places.

**Would resolve it:** a delaminated and non-delaminated pair of the same geometry and film, and measured cold gaps or a gap-width series.

#### I-2: The limiting loss of each cavity is stated but not measured (C-06, C-07)

The paper says the 5.40 GHz cavity is governed predominantly by flux pinning (C-06). Its own values are 22.30 µΩ at 0 T and 31.36 µΩ at 8 T, so 71% of the loss is present without field (the paper calls this part seam and test-cell losses) and only 29% is the field-induced vortex part (about 40% if the ramping value is used). Pinning governs the field dependence, not most of the loss.

For the GdBCO cavity (C-07), Q0 = 5.1 × 10^5 means about 0.70 mΩ. The stated 5% of normal metal gives at most about 0.23 mΩ on copper-like values, in a region of weak field. The GdBCO film itself is a candidate that is not examined: an earlier preprint from the group warns that Gd-based REBCO may have a zero-field surface resistance near 1 mΩ [C-011].

**Would resolve it:** a rutile measurement of each tape and a loss budget by surface.

#### I-3: About half or more of the 8.3-fold figure is not from the quality factor or the superconductor (E-02, E-03)

The abstract gives 8.3-fold as corresponding to the system's 180 mK noise temperature and fivefold loaded-Q gain, and Table 4 lists every factor:

| Factors | Value |
|---|---|
| Q0, coupling, linewidth (4.602 × 0.991 × 0.905) | 4.1 |
| Volume, form factor, field, noise temperature (1.794 × 1.778 × 0.868 × 1.748) | 4.8 |
| Baseline-filter penalty | 0.417 |
| Quality-factor part if the whole penalty is charged to it | 1.7 |
| Total | 8.3 |

The number is a fair comparison of these two set-ups. It is not a measure of superconductor against copper: the comparator is a different split cavity whose Q had degraded by oxidation, and one of its two runs had 260 mK noise from a poor thermal contact [C-001]; its better run (220 mK) alone lowers the total to about 7.3. Volume and form factor are design choices and noise temperature a receiver and thermal property. Part of the heavier filter loss may follow from the higher Q, which is not tested. The Fig. 5 legend nevertheless states the advantage over conventional copper haloscopes. No uncertainty is given, and the arXiv listing abstract says ∼8.4.

**Would resolve it:** state the figure as a comparison of two set-ups with the factors split, or run a copper twin of the new cavity in the same receiver.

#### I-4: Scalability is concluded from single devices, with Q falling at larger volume (G-01)

The 1.4 × 10^7 value is for 0.12 L. At 1.5 L a fixed-frequency cavity reached 3.5 × 10^6, about 40 times copper, and the operated tunable one about 4 × 10^5; the shortfall of the first is unexplained. These show that peeled REBCO walls are practical in a litre-scale haloscope. The Discussion says assembly needs further validation and then calls the platform scalable, and the Introduction says this is firmly established. That is a prospect, not a demonstrated result.

**Would resolve it:** a larger cavity near 10^7, or a loss model built on measured gaps that predicts one.

## 4. Minor and cosmetic points

- B-01: ΔRs∥ = +5.13 µΩ is measured from a fit intercept; the plotted data at 0 and 8 T give about −11 µΩ through Eq. (10). The stated ±0.15 µΩ is fit covariance only, as the paper says.
- B-02: the data give about 160 µΩ against the fitted 180 µΩ; about 10% systematic is stated for this kind of measurement [C-007].
- B-04: 9.06 µΩ carries about ±2 µΩ and becomes about 15 µΩ with the ramping value; G = 446.7 Ω exceeds the closed-pillbox 367 Ω and its model is not described.
- C-01 (Supported): say that 1.4 × 10^7 is the value with the field held.
- E-04: linear scan-rate gain at very high Q depends on assumptions; another cited treatment saturates [C-006]. No numerical effect here.
- D-03: the rod-port explanation is untested. A-02: the protective residue is not shown.
- F-05: the 8% budget omits baseline efficiency and coupling.
- G-02: the 30 L prospect rests on lossless simulations and tolerance grades.
- C-10 (Cannot Evaluate): the 5.40 GHz search is only "in preparation".
- Cosmetic: 8.3 against ∼8.4; β "1.5–1.9" and "1.52–1.88" against about 1.90 in Fig. 3b; four markers in Fig. 4c for five candidates.

## 6. References

[47], [23] and [39] support their use. [17], [22], [14] and [21] support it in part: [17] shows the copper comparator was not at design performance; [22] supports the six-fold ratio, a large substrate effect at low field and lossless gap simulations, not that gap depth sets the 8 T value; [14] has a different high-Q limit; [21] does not reach the low temperature of the 120 GHz extrapolation. [38] was read as an abstract only, which does not name the 2.27 GHz cavity. [27] carries a 2021 correction whose content was not read. All 47 references with a DOI or arXiv identifier match their records.

## 7. Methods

The resonance fit (weak coupling, three channels, consistent linewidths), the two-step noise calibration, the simulated filter efficiency and the full table of scan-rate factors are sound. The gaps are: no one-variable controls for loss attribution; no uncertainty on Tsys or baseline efficiency; fit-only errors on surface resistance; an undescribed geometry model; field history of Q0 not stated; data only on request.

## 8. What would settle the open questions

Items 1 to 3 and 6 would resolve the Major findings; there are no Critical ones.

1. Rutile measurements of both tapes at 0 and 8 T, and a loss budget by surface for each cavity.
2. Measured cold gap widths, and a matched pair with and without substrate removal.
3. The scan-rate comparison restated with material and design factors separate, with uncertainties.
4. Q0(B) with temperature, power, ramp and hold history; a ring-down check.
5. Tsys and baseline efficiency with uncertainties; rescan spectra and limit data.
6. A larger high-Q cavity.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: copper backing suppresses seam leakage and keeps high Q | established in part |
| C-01: Q0 = 1.4 × 10^7 at 8 T | established |
| C-02: two orders of magnitude over copper | established |
| D-05: system noise about 180 mK | established |
| D-06: fivefold loaded Q over the copper reference | established |
| E-02: corresponding 8.3-fold scan-rate improvement | established in part |
| F-03: sensitivity 1.4 × KSVZ | established |
| F-04: most stringent limits near 9.46 µeV | established |
| G-01: scalable and practical platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | delamination keeps the film working | 2 | Supported | none | Medium |
| A-02 | residual buffer protects the surface | 1 | Unsupported | Minor | Medium |
| A-03 | segmentation aligns seams with current | 1 | Supported | none | High |
| A-04 | copper deepens the conducting wall at gaps | 1 | Supported | none | High |
| A-05 | gap field is evanescent | 1 | Supported | none | High |
| A-06 | attenuation values | 1 | Supported | none | High |
| A-07 | backing suppresses seam leakage and keeps high Q | 2 | Partially Supported | Major | Medium |
| A-08 | prototype No. 1 limited by seam leakage | 2 | Partially Supported | Major | Medium |
| B-01 | parallel-field resistance increase | 2 | Partially Supported | Minor | High |
| B-02 | perpendicular-field resistance increase | 2 | Partially Supported | Minor | High |
| B-03 | planar pinning suppresses motion | 1 | Supported | none | Medium |
| B-04 | cavity field-induced increase | 2 | Partially Supported | Minor | High |
| B-05 | cavity lies within film bounds | 1 | Supported | none | Medium |
| C-01 | Q0 of 1.4e7 at 8 T | 2 | Supported | none | High |
| C-02 | two orders over copper | 2 | Supported | none | Medium |
| C-03 | 2.27 GHz cavity value | 2 | Supported | none | High |
| C-04 | GdBCO cavity value | 2 | Supported | none | High |
| C-05 | wedge rigidity governs seam leakage | 2 | Unsupported | Major | Medium |
| C-06 | performance governed by nanorod pinning | 2 | Contradicted | Major | High |
| C-07 | GdBCO Q limited by normal metal | 2 | Unsupported | Major | Medium |
| C-08 | resilience in high field | 1 | Supported | none | High |
| C-09 | 2.27 GHz cavity used for AQN search | 1 | Supported | none | Medium |
| C-10 | 5.40 GHz cavity used for a search | 2 | Cannot Evaluate | Minor | High |
| D-01 | stable QL and coupling | 1 | Supported | none | High |
| D-02 | run-averaged Q0 | 1 | Supported | none | High |
| D-03 | cause of Q reduction with rod | 2 | Unsupported | Minor | Medium |
| D-04 | cold cavity | 1 | Supported | none | Medium |
| D-05 | system noise temperature | 2 | Supported | none | Medium |
| D-06 | fivefold loaded Q over copper | 2 | Supported | none | High |
| D-07 | sapphire loss subdominant | 1 | Supported | none | Medium |
| E-01 | ideal hardware speed-up | 2 | Supported | none | High |
| E-02 | 8.3-fold analysis-adjusted scan rate | 2 | Partially Supported | Major | Medium |
| E-03 | HTS cavities dramatically accelerate the search | 2 | Partially Supported | Major | High |
| E-04 | linear scan-rate gain at ultra-high Q | 2 | Partially Supported | Minor | Medium |
| F-01 | candidates rejected | 1 | Supported | none | Medium |
| F-02 | Gaussian background | 1 | Supported | none | High |
| F-03 | limit reaches 1.4 × KSVZ | 2 | Supported | none | Medium |
| F-04 | most stringent limits | 2 | Supported | none | Medium |
| F-05 | 8% systematic allowance | 1 | Partially Supported | Minor | High |
| G-01 | scalable platform | 2 | Partially Supported | Major | Medium |
| G-02 | 30 L high-Q cavities | 2 | Unsupported | Minor | Medium |
| G-03 | ideal simulations of gaps | 1 | Supported | none | High |
| G-04 | earlier YBCO cavity six times copper | 1 | Supported | none | High |
| G-05 | RADES 1.5-fold | 1 | Supported | none | High |
| G-06 | films used in a tunable cavity | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kim, J. et al., Near-quantum-noise axion dark matter search at CAPP around 9.5 µeV, Phys. Rev. Lett. 130, 091602 (2023) | full_text | confirmed |
| C-002 | Ahn, D. et al., Biaxially textured YBa2Cu3O7−x microwave cavity in a high magnetic field for a dark-matter axion search, Phys. Rev. Applied 17, L061005 (2022) | full_text | confirmed |
| C-003 | Ahyoune, S. et al., RADES axion search results with a high-temperature superconducting cavity in an 11.7 T magnet, J. High Energy Phys. 2025, 113 (2025) | full_text | confirmed |
| C-004 | Lee, J. et al., Search for axion dark matter around 15.6 µeV with a broadly tunable high-temperature superconducting cavity (2026) | full_text | confirmed |
| C-005 | Cervantes, R. et al., Deepest sensitivity to wavelike dark photon dark matter with superconducting radio frequency cavities, Phys. Rev. D 110, 043022 (2024) | full_text | confirmed |
| C-006 | Kim, D., Jeong, J., Youn, S., Kim, Y. and Semertzidis, Y. K., Revisiting the detection rate for axion haloscopes, J. Cosmol. Astropart. Phys. 2020, 066 (2020) | full_text | confirmed |
| C-007 | Romanov, A. et al., High frequency response of thick REBCO coated conductors in the framework of the FCC study, Sci. Rep. 10, 12325 (2020) | full_text | confirmed |
| C-008 | Kim, J. et al., First dedicated search for axion-quark-nugget dark matter, Phys. Rev. D 112, L121305 (2025) | abstract | confirmed |
| C-009 | Brubaker, B. M., Zhong, L., Lamoreaux, S. K., Lehnert, K. W. and van Bibber, K. A., HAYSTAC axion search analysis procedure, Phys. Rev. D 96, 123008 (2017) | full_text | confirmed |
| C-010 | Khalil, M. S., Stoutimore, M. J. A., Wellstood, F. C. and Osborn, K. D., An analysis method for asymmetric resonator transmission applied to superconducting devices, J. Appl. Phys. 111, 054510 (2012) | full_text | confirmed |
| C-011 | Ahn, D. et al., Superconducting cavity in a high magnetic field, arXiv:2002.08769 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- [38] was read as an abstract only. The other sources were read as arXiv versions, except [21], read in its published version; [14], [21], [23], [39], [47], [51], the filter-procedure paper [C-009] and the group's earlier preprint [C-011] were read only in the relevant sections.
- Not opened: [20], [24–26], [27] and its correction, [30–32], and the background references.
- Recalled and not sourced: indium's superconducting transition temperature, sapphire's cryogenic loss tangent.
- The seam, loss-budget and sensitivity estimates are my own order-of-magnitude calculations, with assumed wall resistivities and field amplitude; they are not simulations. The slot-loss model falls well short of the substrate effect seen in prototype No. 1, so its absolute values are weak.
- Plot readings come from the embedded figure images. The underlying data and code were not available.
- The novelty of the limits was checked by web search only.
