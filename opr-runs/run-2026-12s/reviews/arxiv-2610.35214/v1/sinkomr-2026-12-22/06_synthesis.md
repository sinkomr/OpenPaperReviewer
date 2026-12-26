# Review of "Optical Thermometry in Monolayer WS2: Raman and Photoluminescence Spectroscopy from 5 K to 1273 K"

| | |
|---|---|
| Paper | arXiv:2610.35214 v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplement and the data deposit were not available.

## 1. Summary

The paper calibrates the A1g Raman shift and the neutral-exciton PL of monolayer WS2 against temperature, using a cryostat and a SiC micro-heater. The measurements span 5–1273 K, and the two Raman slopes and the Pässler curve reproduce from the figures. The framing is stronger than the data: neither indicator can read a temperature below roughly 40 K, the Raman linearity is not sampled over the whole stated range for either sample, and the quoted uncertainties are fit residuals or fit errors with no independent test. The paper itself notes poor sensitivity at low temperature, but its Abstract and Conclusion still claim thermometry from 5 K. The most important reason for narrowing is that the data show calibration curves for two particular flakes, not a validated thermometer from 5 to 1273 K.

**In plain language.** The authors shine a laser on an atom-thick crystal and track how the colour of the light it returns changes as it gets hotter. That change is real and large enough to be useful from about room temperature, and somewhat below, to 1000 °C. Near absolute zero the colour barely changes, so it cannot serve as a thermometer there. How accurate it would be on a new sample has not been tested.

## 2. What the paper establishes

- A1g slopes of −0.0138 cm−1/K (bare, 298–1223 K) and −0.0121 cm−1/K (encapsulated, fitted points) reproduce by refit (B-02, B-03, B-06). The ~120 K transfer error holds for a 0 K anchor (B-07, in part).
- The exciton redshifts monotonically from 2.052 to 1.648 eV over 5–1273 K (C-01), and the linewidth follows 0.129 meV/K from 250 to 1000 K (C-11).
- The two samples need different Raman calibrations (B-08). Raman is unusable below about 100 K (B-17).
- The PL sensitivity comparison recomputes (C-15), and the Pässler parameters reproduce the plotted curve (C-03).
- The other claims judged Supported are A-01, A-02, B-10, B-12, E-04 and E-06.
- Covering cryogenic to 1273 K on one platform, with encapsulated-sample PL and Raman, is a substantial data set.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Thermometry from 5 K to 1273 K" is not demonstrated (E-03)
By Eq. (2) with the fitted parameters, E0 moves by 0.005 meV between 0 and 20 K and 0.08 meV by 40 K, against a 5 meV linewidth; Raman is flat or non-monotonic below ~100 K (Fig. 2c). Spectra exist from 5 K; temperatures cannot be read from them there. The paper says sensitivity is poor at low temperature (pp. 7, 9), but its Abstract and Conclusion still say 5 K. Raman was taken at ~1 mW with no power series, so self-heating is untested. Resolve by stating a usable range and testing blind readout.

#### I-2: Raman linearity and curvature (B-01)
The bare sample has no data below 298 K; the encapsulated one none between 373 and 923 K. Linear residuals for the bare sample are structured (+0.32, −0.48, +0.58 cm−1, about ±40 K), and local slopes from a quadratic run from −0.0167 to −0.0109 cm−1/K. Resolve with data in the gaps and a residual plot.

#### I-3: The encapsulation comparison is confounded (B-05)
Two chips, one flake each, different sampling. The difference survives fitting the bare data to the same windows (−0.0140) but vanishes within error above 923 K alone (−0.0123 ± 0.0007 vs −0.0118 ± 0.0009). It cannot be assigned to encapsulation. That the two calibrations are not interchangeable still holds (B-08). Resolve with both sample types on one membrane.

#### I-4: Accuracy of the PL thermometer (C-02, C-06, C-08)
"Excellently described" is stronger than the fit shows, because the Pässler residuals are systematic: −9 meV near 130 K, +13 meV near 350 K, −14 meV near 620 K, +22 meV at 1273 K (≈ 25–60 K). "∼ 21 K" is the in-sample rms. No second run, second flake or post-anneal test exists. Resolve with repeated runs and prediction errors versus temperature, including heater-calibration uncertainty.

#### I-5: Linewidth indicator precision (C-10)
"~13 K" is the residual rms; the plotted error bars near 1000 K (±12–15 meV) correspond to about ±100 K for one spectrum. Resolve with single-spectrum uncertainty versus temperature.

#### I-6: Stability after heating (D-02, D-03)
"Intact" and "extends the thermal stability" rest on one flake of each type, on different chips, one temperature step (1223 vs 1273 K) apart, with no spectra after cooling. Ref. [7], as the paper's own Introduction says, reports annealing-induced defect emission in encapsulated WS2 near 1100 K [C-001]. Resolve with before/after spectra and co-heated replicates.

#### I-7: Framing of prior work (E-01)
Ref. [7] already reports a Raman calibration to about 1223 K and PL-based temperatures for monolayer WS2 [C-001]. The abstract's "only over narrow temperature windows spanning a few hundred kelvin" should be narrowed and the new content relative to [7] stated.

## 4. Minor and cosmetic points

- A-05: the text says Raman and PL were taken under identical laser conditions; the Methods give ~1 mW and ≲10 µW (contradicted; the sentence needs correcting).
- B-07: "∼120 K at 1000 K" holds for a 0 K anchor; a room-temperature anchor gives about 85–100 K, and transferring the whole calibration about 240 K. State the anchor.
- C-16: "below 1 K" is statistical only, and no per-spectrum errors or repeats are shown.
- C-17: "∼12 K" and "∼13 K" are fit errors; encapsulated Raman scatter above 900 K is ~25 K rms and PL model error reaches ~60 K.
- A-03: no bare-sample PL shows photodoping. A-04: [14] tested MoSe2 on h-BN, not encapsulated WS2.
- B-04: the anti-Stokes value cannot be checked from [7]'s main text. B-09: 0.4 cm−1 is about 30 K.
- B-11: wrinkling is tentative in [12]. E-02: [12] cites studies to 623 K and 773 K.
- B-13: hBN-constraint explanation untested. B-14: Fig. 2b shows larger counts than 2a, without normalization.
- B-16: the A1g is not determined at every temperature in the encapsulated sample.
- B-15, C-05, C-12, C-13, C-14, D-01, E-07: rest on the supplement or deposit, not available.
- C-04: Pässler parameters in [7] differ (α by 3.9σ) though curves agree within 14 meV.
- C-07: the resolution-limit statement gives no number. C-09: width is flat above 1173 K.
- D-04: no evidence shown for the absence of drift. E-05: only WS2 measured.
- Fig. 1c labels (E2g1 350.8, 2LA 344.7) differ by 1–4 cm−1 from the text (∼352, ∼349).

## 6. References

[13] and [30] support their use. [7], [12] and [14] support it in part (see 04_references). [19] could not be reached; [10] and [21] were not opened.

## 7. Methods

Temperature calibration (no uncertainty), self-heating (no power series), replication (one flake each) and residual analysis are the gaps. Wide coverage, reproducible slope fits and a fit-range check are sound.

## 8. What would settle the open questions

1. Blind temperature readout on a second run and flake, with per-spectrum uncertainty and heater-calibration error.
2. Raman shift versus laser power at three temperatures.
3. Bare and encapsulated regions on one membrane, filling the 373–923 K and 100–298 K gaps.
4. Spectra before and after the high-temperature cycle.
5. The supplement and the data deposit.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: earlier 2D thermometry covers only narrow windows | established in part |
| E-03: thermometry from 5 K to 1273 K | established in part |
| B-01: A1g linear above 100 K | established in part |
| B-02: bare slope | established |
| B-03: encapsulated slope | established |
| B-08: calibration not transferable | established |
| C-01: exciton redshifts continuously | established |
| C-02: well described by Pässler | established in part |
| C-06: PL thermometer by inversion | established in part |
| C-08: ~21 K uncertainty | established in part |
| C-10: linewidth indicator ~13 K | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Uniform heating | 1 | Supported | none | Low |
| A-02 | Manufacturer calibration | 1 | Supported | none | Medium |
| A-03 | Bare sample photodoping | 1 | Unsupported | Minor | Medium |
| A-04 | Encapsulation suppresses photodoping | 1 | Partially Supported | Minor | High |
| A-05 | Simultaneous, identical conditions | 1 | Contradicted | Minor | High |
| B-01 | A1g linear above 100 K | 2 | Partially Supported | Major | High |
| B-02 | Bare slope | 2 | Supported | none | High |
| B-03 | Encapsulated slope | 2 | Supported | none | High |
| B-04 | Anti-Stokes value | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Controlled comparison | 2 | Partially Supported | Major | High |
| B-06 | Scale-combination check | 1 | Supported | none | High |
| B-07 | Transfer error | 2 | Partially Supported | Minor | High |
| B-08 | Not transferable | 2 | Supported | none | Medium |
| B-09 | Small curvature | 1 | Partially Supported | Minor | High |
| B-10 | Spread of coefficients | 1 | Supported | none | High |
| B-11 | Huang wrinkling | 1 | Partially Supported | Minor | High |
| B-12 | Intrinsic softening | 1 | Supported | none | Medium |
| B-13 | hBN constraint | 2 | Unsupported | Minor | Medium |
| B-14 | Overall intensity | 1 | Unsupported | Minor | Medium |
| B-15 | Resonance explanation | 2 | Cannot Evaluate | Minor | Medium |
| B-16 | Unambiguous A1g | 1 | Partially Supported | Minor | High |
| B-17 | Raman low-temperature limit | 1 | Supported | none | High |
| C-01 | Continuous redshift | 1 | Supported | none | High |
| C-02 | Pässler description | 2 | Partially Supported | Major | High |
| C-03 | Pässler parameters | 2 | Supported | none | Medium |
| C-04 | Agreement with [7] | 2 | Partially Supported | Minor | High |
| C-05 | Model comparison | 1 | Cannot Evaluate | Minor | High |
| C-06 | PL thermometer | 2 | Partially Supported | Major | High |
| C-07 | Lower limit by resolution | 1 | Unsupported | Minor | Medium |
| C-08 | 21 K uncertainty | 2 | Partially Supported | Major | High |
| C-09 | Monotonic broadening | 1 | Partially Supported | Minor | High |
| C-10 | Linewidth indicator | 2 | Partially Supported | Major | High |
| C-11 | Linear slope | 1 | Supported | none | High |
| C-12 | Levelling off | 1 | Cannot Evaluate | Minor | Medium |
| C-13 | Phonon dephasing | 1 | Cannot Evaluate | Minor | Medium |
| C-14 | Intensity activation | 1 | Cannot Evaluate | Minor | High |
| C-15 | Sensitivity comparison | 1 | Supported | none | High |
| C-16 | Sub-kelvin statistics | 2 | Unsupported | Minor | Medium |
| C-17 | Above 900 K | 2 | Partially Supported | Minor | High |
| D-01 | Bare dissociation | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | Encapsulated survives intact | 2 | Partially Supported | Major | Medium |
| D-03 | Encapsulation extends stability | 2 | Unsupported | Major | High |
| D-04 | No drift under heating | 1 | Unsupported | Minor | Medium |
| E-01 | Prior windows narrow | 2 | Partially Supported | Major | Medium |
| E-02 | Literature window | 1 | Partially Supported | Minor | High |
| E-03 | 5–1273 K thermometry | 3 | Partially Supported | Major | High |
| E-04 | Novelty of range | 2 | Supported | none | Low |
| E-05 | Broader applicability | 2 | Unsupported | Minor | Medium |
| E-06 | Distinct mechanisms | 1 | Supported | none | High |
| E-07 | Data deposit | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., arXiv:2512.16579 | full_text | confirmed |
| C-002 | Huang et al., Sci. Rep. 6, 32236 | full_text | confirmed |
| C-003 | Cadiz et al., 2D Mater. 3, 045008 | full_text | confirmed |
| C-004 | Lanzillo et al., APL 103, 093102 | full_text | confirmed |
| C-005 | Nagarkar et al., arXiv:2512.02754 | full_text | confirmed |
| C-006 | Brainard, NASA TN D-5141 | none | unverified |
| C-007 | Androulidakis and Galiotis, 2D Mater. 7, 045011 | metadata | unverified |

## Appendix C: Limits of this review

- Supplement S1–S7 and the Zenodo deposit (zenodo.org blocked) were not read; ntrs.nasa.gov was also blocked.
- Plot values were read from the embedded figure images (about ±0.05 cm−1, ±2 meV); refits are of digitized points and ignore error weights.
- Refs [10], [19], [21], [26], [27] were not opened; the journal versions of [7] and [30] were not opened.
- Prior-work searches were brief.
