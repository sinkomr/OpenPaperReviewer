# Review of "Probing Local Density Response of Quantum Hall Bulk and Edge States with Microwave Microscopy"

| | |
|---|---|
| Paper | arXiv:2612.12070v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports microwave impedance microscopy (MIM) on gated monolayer graphene at 8 T and interprets it through the density response function. The imaging data are rich: resolved integer and fractional states, a QH-edge peak whose 90 nm width does not change from 0.41 to 4.91 GHz, and broad edge features at partial filling. The linear-response framework and the reading of the edge width as probe geometry stand. The quantitative thermodynamics does not. The reconstructed chemical potential changes by about 0.97 eV between ν = −3 and +3, while the paper's own gaps allow about 0.30–0.41 eV. The reported integer gaps are, in effect, the gate-voltage widths of the regions where the dissipative signal is below noise, times a constant. The polarizability is supported only to order of magnitude, and the Hall-pileup mechanism is shown to be sufficient but not isolated.

**In plain language.** The microscope clearly sees where graphene becomes insulating and how its edge behaves. The paper also turns the signal into energies, and those energies do not add up, even by the paper's own numbers. The explanation of the edge images is plausible but not yet tested against rival explanations.

## 2. What the paper establishes

- A-04, A-05: MIM admittance is a weighted density response; for a diffusive compressible sheet it takes a series-RC form in c_q and σxx.
- A-02, C-01: integer and third-filling states are resolved; insulating fillings keep a small reactive signal above the substrate.
- D-01, D-02, D-04: the edge phenomenology (no peak at ν = 0, sharp peaks at ν = 1, 2, broad features between), seen in two devices.
- D-05, D-06: the ν = 2 edge peak is reactive only and its width is independent of frequency over a factor of 12. This is the best-controlled result: it argues against a width set by edge-magnetoplasmon wavelength, and is consistent with tip geometry.
- The supplement states detection limits, the gap-integration procedure and the simulation equations in enough detail that the gap numbers can be reproduced.

## 3. Main problems

### 3.1 Critical

#### I-1: The chemical potential and gaps do not stand (B-02, B-01, B-03)

Fig. 2f reads μ(ν=−3) ≈ −0.49 eV and μ(ν=+3) ≈ +0.48 eV. The paper identifies Δ±2 ≈ 150 meV with the N = 0→1 spacing (p. 6), so ν = ±3, inside the N = ±1 levels, should differ by at most about 0.30 eV. Even adding every integer gap of Fig. 2g gives only 0.41 eV. Capacitance [C-001] and static measurements [C-002] find μ nearly flat, or falling, between integer steps; the paper subtracts a positive 0.15 eV/V background, about 65 meV per filling or 0.40 eV over this range.

That background corresponds to c_q ≈ 0.58 µF/cm² (c_b = 0.103 µF/cm²). Such a c_q would lower a gate capacitor to 85 % of geometric. Capacitance data at 12 T show no such reduction between Landau-level gaps [C-001]. MIM is weakly sensitive to large c_q, so calibration or geometry error can be absorbed into the fitted value (B-01).

The best reply is charge conservation: plateau positions in gate voltage fix how far μ must rise for a given gate capacitance c_b. But a physical μ at ν = ±2 then requires c_b ≈ 0.08 µF/cm², well below the 0.103 implied by the stated 30 nm hBN. Either c_b or the reconstructed μ is wrong.

The integer gaps reproduce from the plateau windows of Fig. 2e:

| ν | window width (V) | × (0.86 − 0.15) eV/V (meV) | paper, Fig. 2g (meV) | capacitance at 8 T [C-001] (meV) |
|---|---|---|---|---|
| ±2 | 0.21 | 149 | about 150 | about 100–110 |
| 0 | 0.085 | 60 | about 60 | about 8–15 |
| −1 / +1 | 0.045 / 0.03 | 32 / 21 | 32 / 21 | about 2–15 |

The values in the last column are read from a figure and carry a few meV of reading error; the devices differ. States that do not charge at GHz frequencies widen such a window without belonging to the gap. The sentence that the gaps agree with Refs. 36 and 37 is not borne out: Ref. 36 gives transport activation gaps of broken-symmetry states (about 11 meV for ν = 0 at 8 T [C-003]), and neither gives the ν = ±2 gap (B-03).

*What would resolve it:* static or capacitance measurement of μ on the same stack, and an inversion that reproduces it.

![Fig. 2e–g of the paper](figures/fig2efg.png)

*Compare the μ axis of panel (f) (±0.5 eV) with the 150 meV gap at ν = ±2 in panel (g). From Fig. 2 of Yan et al., arXiv:2612.12070v1; cropped to panels e–g.*

### 3.2 Major

#### I-2: Polarizability and quantum geometry are established only to order of magnitude (C-02, C-03)

The excess signal at ν = ±2 is about 4 ± 1.5 % of the metallic contrast over an off-flake reference. No control separates the Landau-level term from other differences between the two regions. The main text compares 36 ± 15 nm with the 39 nm 0→1 term using the paper's own gap. The SM gives 48.8 nm for all transitions, and with an independent gap of 108 meV [C-001] the total is about 66 nm. The measured value and the full prediction agree in order of magnitude. *Resolve with:* fixed-pixel field sweeps, a calibration uncertainty budget and an independent gap.

#### I-3: Hall-driven pileup is sufficient, not isolated (E-01)

No simulation with σxy = 0 is shown, fringing-field density accumulation at a gated edge is not considered, and the inputs c_q and σxx come from the inversion of I-1. *Resolve with:* those two simulations overlaid on data.

#### I-4: Agreement of simulation and data is in shape and width (E-03, F-01)

Profiles are never overlaid; the edge FEA uses a static gap without tapping demodulation; strip parameters are chosen. The abstract's "quantitative local probe of electrodynamics, thermodynamics, and quantum geometry" survives only as a sensitive local probe, quantitative for none of the thermodynamic values shown (I-1) and loose for geometry (I-2). *Resolve with:* demodulated FEA overlays and independent benchmarks on one device.

## 4. Minor and cosmetic points

- A-01: numbers come from D1 only; D2 and D3 are qualitative.
- A-03: inhomogeneity and calibration as causes of the off-dome data are not tested.
- A-06: the Zenodo DOI did not resolve on 2026-12-26.
- B-04: the negative-c_q inference depends on a freely chosen polarization offset.
- C-04: B^-1/2 is compatible with the data; so is a constant.
- C-05: the ν = ±1 minima are sharp dips, not flat floors (Fig. 3a inset), so incomplete gapping below the detection limit could give the larger signal; collective modes are not singled out. Temperature and field dependence would decide.
- C-06: "quantitative" priority claim limited by ±40 % bars.
- D-03: per-frequency scaling is not stated.
- D-07: the 30 GHz EMP estimate omits the gate 30 nm below; a rough screened value is about 8 GHz. The absent frequency dependence still argues the data are off resonance.
- E-02: the double peak is reproduced only after inserting, "phenomenologically", an 80 nm insulating interval (S9.3). The interval is physically motivated, but p. 11 should state it and its width should be derived.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Refs. 31 and 17 support their use. Ref. 45 supports the metric relation. Ref. 35 supports the capacitance method, but its values disagree with the paper's. Ref. 37 supports negative compressibility and gives no ν = ±2 gap. Ref. 36 does not support the stated agreement of gaps. All were read as arXiv versions.

## 7. Methods

The multi-frequency, multi-field edge measurements are well designed, and detection limits and procedures are stated. Gaps: unquoted calibration constants and no validation of the inversion; no calibration uncertainty in c_q, gaps or α2D; edge simulation without demodulation or a Hall-off control; quantitative results from one device; data record not resolving.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. Publish raw data, s, b_Im, c_b and the inversion code.
2. Measure capacitance or static μ on the same stack and reconcile Fig. 2f,g.
3. σxy = 0 and edge-density-profile simulations, demodulated and overlaid.
4. Field sweeps of the insulating offset on fixed pixels; temperature dependence at ν = 0, ±1.
5. Gate-screened EMP estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: MIM probes the density response | established |
| A-05: series RC form in the bulk | established |
| B-02: μ and thermodynamic gaps extracted | contradicted |
| C-02: finite sheet polarizability detected | established in part |
| C-03: magnitude matches quantum metric | established in part |
| D-06: edge width set by geometry | established |
| E-01: Hall current pileup | established in part |
| F-01: quantitative probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three devices, consistent results | 1 | Partially Supported | Minor | High |
| A-02 | Fractional states resolved | 1 | Supported | none | High |
| A-03 | Conductivity-only model fails | 2 | Partially Supported | Minor | Medium |
| A-04 | MIM probes χ | 1 | Supported | none | High |
| A-05 | Series RC network form | 2 | Supported | none | High |
| A-06 | Data openly available | 1 | Cannot Evaluate | Minor | High |
| B-01 | c_q and σxx by inversion | 2 | Contradicted | Major | Medium |
| B-02 | μ and gaps extracted | 2 | Contradicted | Critical | High |
| B-03 | Gaps agree with literature | 2 | Contradicted | Major | Medium |
| B-04 | Negative c_q near ν=1 | 2 | Partially Supported | Minor | Medium |
| C-01 | Excess Im at insulating fillings | 2 | Supported | none | Medium |
| C-02 | Polarizability from LL mixing at ν=2 | 2 | Partially Supported | Major | Medium |
| C-03 | Magnitude matches quantum metric | 2 | Partially Supported | Major | Medium |
| C-04 | B^-1/2 dependence | 2 | Partially Supported | Minor | High |
| C-05 | ν=0, ±1 excess from collective modes | 2 | Unsupported | Minor | Medium |
| C-06 | First spatially resolved measurement | 2 | Partially Supported | Minor | Low |
| D-01 | Sharp peaks at ν=1, 2; none at 0 | 1 | Supported | none | High |
| D-02 | Broad peak at partial filling | 1 | Supported | none | High |
| D-03 | Frequency collapse, FWHM 90 nm | 2 | Partially Supported | Minor | Medium |
| D-04 | Weak field dependence | 1 | Supported | none | High |
| D-05 | Dissipationless edge channel | 2 | Supported | none | Medium |
| D-06 | Width set by geometry, not EMP | 2 | Supported | none | Medium |
| D-07 | EMP at 30 GHz | 2 | Partially Supported | Minor | Medium |
| E-01 | Hall-driven pileup | 2 | Partially Supported | Major | Medium |
| E-02 | Double peak from strip plus bulk | 2 | Partially Supported | Minor | Medium |
| E-03 | FEA accounts quantitatively | 2 | Partially Supported | Major | High |
| F-01 | Quantitative probe of three properties | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. L. Yu et al. (2013) | full_text (arXiv version) | confirmed |
| C-002 | F. Yang et al. (2021) | full_text (arXiv version) | confirmed |
| C-003 | A. F. Young et al. (2012) | full_text (arXiv version) | confirmed |
| C-004 | T. Wang et al. (2023) | full_text (arXiv version) | confirmed |
| C-005 | H. Yan et al. (2026) | full_text (arXiv version) | confirmed |
| C-006 | Z. Jiang et al. (2007) | full_text (arXiv version) | confirmed |
| C-007 | I. Komissarov et al. (2024) | full_text (arXiv version) | confirmed |
| C-008 | N. Kumada et al. (2014) | full_text (arXiv version) | confirmed |
| C-009 | A. Coissard et al. et al. (2023) | none | unverified |
| C-010 | J. Yu et al. et al. (2025) | none | unverified |
| C-011 | P. G. Silvestrov and K. B. Efetov (2008) | none | unverified |
| C-012 | D. B. Mast et al. (1985) | none | unverified |
| C-013 | D. C. Glattli et al. et al. (1985) | none | unverified |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions; published versions were not opened.
- Refs. 50, 51, 56–58 (C-009 to C-013) are mentioned but were not opened; no verdict rests on them.
- The gate-capacitance values inferred from Fig. 2 (I-1) rest on plot readings and assume 8 T and the paper's filling labels.
- The data DOI did not resolve, so no raw data were examined. One other data index (DataCite) was blocked by the network policy.
- Plot readings carry the stated uncertainties. The screened EMP value is an order-of-magnitude estimate by the reviewer.
- The claim of priority (C-06) was checked with a single web search.
