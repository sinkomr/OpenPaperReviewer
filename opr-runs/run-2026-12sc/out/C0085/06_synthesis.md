# Review of "High-Q Superconducting Quarter-Wave Resonator for Cavity Levitodynamics"

| | |
|---|---|
| Paper | arXiv:2611.38326v1 |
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

The paper measures 5.4 GHz niobium and Nb3Sn-coated quarter-wave cavities and then models a levitated 1 mm magnet inside. The measured high-Q cavity and the Nb3Sn temperature behaviour are real results, and several model numbers (loss budget, mode frequencies, readout arithmetic) recompute. The main weaknesses are these: Q0 = 3.3×10^9 is extracted at a coupling factor of about 25 with no uncertainty budget; Figure 3 plots a potential with a factor-of-two error that moves the equilibrium away from the one the text quotes; the finite-element results do not agree with the model as closely as stated; and the heating of the levitated magnet under the proposed drive is not considered. No headline claim fails outright, so no finding is Critical.

**In plain language.** The team built a small superconducting box that holds microwaves well, and calculated what would happen if a tiny magnet floated inside it. The box works, though how well is less certain than the single number suggests. The floating-magnet part is calculation only, one of its figures has an error, and the calculation leaves out that the microwaves would warm the magnet.

## 2. What the paper establishes

- A compact bulk-Nb quarter-wave cavity with Q0 of order 3×10^9 near 1.55 K (A-01, in part), with etching improving on the 300 °C-baked state (A-04).
- An Nb3Sn-coated cavity keeps Q0 of roughly 5×10^8 to 4 K, like the bulk cavities at 2 K (A-02).
- Within the model: the loss budget at 1 mm (B-04), the frequency pull of 5.46 kHz/µm (B-05), and the loss regimes with height (B-06, B-07).
- The mode frequencies 157, 53 and 319 Hz (C-03), reproduced independently here to 2%.
- Readout and sideband arithmetic (D-02, D-03, D-07, D-08, D-09).
- A proposed, modelled design that would integrate the cavity with a levitated magnet (E-01, E-02); the text itself reports what the magnet does to the linewidth.
- The paper states that the magnet part is modelled, and that ground-state cooling is out of reach at present parameters.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Uncertainty of the headline Q0 (A-01)

At 1.5 K the input coupler is overcoupled with β1 ≈ 25, so Q0 is obtained by multiplying the loaded value by about 26 (p. 2–3). The sensitivity is dQ0/Q0 = 26 dQL/QL − 25 dQext/Qext. For power-based coupling measurements, ΔP/P = 2% gives about 17% on Q0 and 5% about 43% (my estimate from Eqs. 9–10 of [C-007]). Fig. 1b shows bars of about ±17% without saying what they contain, and its best curve starts at 1.55 K with Q0 ≈ 3.0×10^9, not at 1.5 K. A measurement near β = 1, or a calibration and uncertainty budget, would settle it.

#### I-2: Figure 3, Eq. (1) and the finite-element check (C-01, C-02, C-06)

Eq. (1) is twice the energy of a dipole with its induced image [C-006]. Figures 3b and 3d are plotted with it: at gap 0.25 mm and h = 1 mm the plotted total, about 16 µJ, matches Eq. (1) as printed; the correct value is 4.6 µJ. With the printed formula the minimum lies near a 1.7 mm gap, while the text places it 10 µm below the 1 mm cooling height. The quoted frequencies follow the correct formula, so the error is in Eq. (1) and Fig. 3, not in the frequencies.

The finite-element (FEM) points in Fig. 3d do not agree closely with the plotted total below about 0.5 mm (about 8.5 against 14 µJ at 0.27 mm). They do not match the corrected total either (3.9 µJ at 0.27 mm, and −1.4 µJ against about 0 at 1 mm). The combined FEM points stop near 1.1 mm and show no minimum, although p. 8 says FEM and image modelling identify stable equilibria. Stability of an ideal, fully pinning surface stands; the figures and the FEM check need to be redone.

#### I-3: Magnet heating at the proposed operating point (D-05)

At the 0.6 µW drive for cooperativity 1, about 87 nW is dissipated in the magnet (76% of the loss). The magnet is levitated in vacuum. Radiation alone would balance that at roughly 26–47 K for emissivity 1 to 0.1 (my estimate; residual gas and exchange gas neglected). The cooperativity arithmetic is unchanged, but the mechanical Q of 10^4 is not established for a magnet in that state, and any damping internal to the magnet would see a bath far above 1.5 K. A heat balance, pulsed operation or a low-loss magnet would address it.

## 4. Minor and cosmetic points

- The data do not saturate below 2 K (A-03).
- The best surface is a BCP-etched one; the 300 °C bake layer is removed by the 10 µm etch (A-05).
- Power independence is asserted without data (A-06).
- The comparison with other coaxial cavities mixes high drive with single-photon values (A-07).
- "Raised" Q0 of Cavity 1 has no earlier measurement to compare with (A-09).
- The magnet loss is an upper bound only for an uncoated, weakly permeable sphere (B-01).
- The ferrite loss-tangent limit is not derived (B-02).
- α is quoted from 6 GHz data at small fields (B-03).
- The FEM benchmark [40] uses the H formulation on high-Tc bulks and fits its parameters on one test before predicting others; "without free parameters" needs that qualification (C-07).
- Uncoupled fθ = 255 Hz cannot be right; 106² + 255² ≠ 53² + 319². It should be near 305 Hz (C-04).
- Eq. (3) rotates the frozen image with the magnet (C-05).
- Ref. [32] has no 1.5 K data and used differently treated samples; the Jc(B) used is not given (C-08).
- The g0/κ comparison depends on the bias point chosen in [42] (D-01).
- The robustness statement over height lacks G(z) and Ωz (D-04).
- "102 W" should be about 120 W on the paper's numbers (D-06).
- Mechanical Q of 10^7 is not "similarly high" as 10^10 (E-06).
- Most magnet-induced loss is eddy current in the magnet. An Nb3Sn surface could act on it only indirectly, through greater levitation height, which is not shown (E-03).

The abstract calls the integrated resonator "ultrahigh-coherence" without giving the loaded value. The text does: with the magnet at 1 mm the predicted photon lifetime is 0.22 ms, against 97 ms for the bare cavity (E-02).

## 6. References

[25] supports its use. [24] supports in part (single-photon value). [31] supports α in part (6 GHz). [32] does not support a 1.5 K measurement. [40] supports "without free parameters" only in part: parameters were fitted on one test. [42] supports the comparison only for some bias points. [12] supports the mechanical Q and, with [11], the NV statement. [9] and [10] report Q of 5600 and 10^3–5×10^4, around the 10^4 used. Sources were mostly read as arXiv versions.

## 7. Methods

Magnetic-field control and the staged surface treatments with in-situ temperature sweeps are well set up. The gaps are the coupling-factor systematics, single measurements per state, no model convergence or sensitivity study, the Fig. 3 error, no heat balance, and no data or code statement.

## 8. What would settle the open questions

1. Q0 at 1.5 K with β1 near 1, or a full uncertainty budget (I-1).
2. Fig. 3 recomputed with the induced-image factor, and FEM compared as forces (I-2).
3. A heat balance for the magnet, or a measured magnet temperature under drive (I-3).
4. A measurement with a magnet in the cavity, which every magnet result here awaits.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Q0 = 3.3×10^9 at 1.5 K | established in part |
| A-02: Nb3Sn Q0 = 5×10^8 up to 4 K | established |
| B-05: high sensitivity to magnet displacement (model) | established |
| C-01: stable levitation equilibria (model) | established in part |
| E-01: proposed electromechanical architecture | established |
| E-02: regime of cavity levitodynamics | established, as a modelled proposal |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Data give about 3×10^9 at 1.55 K, but with β1≈25 the systematic uncertainty can far exceed the plotted bars. | 2 | Partially Supported | Major | Medium |
| A-02 | Curve 5 stays at 4.5–6.4×10^8 to 4.0 K, matching the bulk-Nb curves at 2 K (2.7–5.5×10^8). | 2 | Supported | none | High |
| A-03 | Curves 2 and 4 are still rising steeply at the lowest temperature plotted. | 1 | Contradicted | Minor | High |
| A-04 | Curve 2 lies well above curve 1 below 2 K. | 1 | Supported | none | High |
| A-05 | The best surface is a BCP-etched one; the 10 µm etch removes the layer the 300 °C bake had modified. | 1 | Partially Supported | Minor | Medium |
| A-06 | No Q0-versus-power data are shown, over a claimed six decades of drive. | 1 | Unsupported | Minor | Medium |
| A-07 | Numerically true against 3×10^9 and 1.4×10^9, but those are single-photon values and A-01's uncertainty applies. | 2 | Partially Supported | Minor | Medium |
| A-08 | True; curve 3 is in fact about four times lower than curve 2. | 1 | Supported | none | High |
| A-09 | 1.4×10^9 is shown, but no earlier measurement of Cavity 1 shows that the treatment raised it. | 1 | Partially Supported | Minor | High |
| A-10 | Routine practice; sensors are outside the chamber, not at the cavity. | 1 | Supported | none | Medium |
| B-01 | It bounds a bare, weakly permeable conductor; coating and RF permeability are not addressed. | 2 | Partially Supported | Minor | Medium |
| B-02 | No calculation is shown and magnetic loss of the ferrite is not considered. | 2 | Unsupported | Minor | Medium |
| B-03 | The source gives 0.7 nΩ/mG at 1.5 K for 6 GHz, at small trapped fields. | 1 | Partially Supported | Minor | High |
| B-04 | The loss budget recomputes (76% magnet, 18% flux, QL = 7.4×10^6) within the model. | 2 | Supported | none | Medium |
| B-05 | Consistent with the slope of Fig. 2d and the quoted linewidth; it is a simulation, and the abstract says so. | 2 | Supported | none | Medium |
| B-06 | Qmag is below Qflux up to about 4–5 mm in Fig. 2d. | 1 | Supported | none | High |
| B-07 | 1/(1/3.3e9 + 1/1.3e8 + 1/7.3e10) = 1.25×10^8. | 1 | Supported | none | High |
| C-01 | A stable point follows in an ideal, fully pinning image model; Fig. 3 plots a different potential and the FEM results do not show the equilibrium. | 2 | Partially Supported | Major | Medium |
| C-02 | Eq. (1) is twice the induced-image energy; Fig. 3b,d use it and put the equilibrium near 1.7 mm, not 1 mm. | 2 | Contradicted | Major | High |
| C-03 | Independently reproduced: 160, 52 and 317 Hz with a flat-surface fixed-image model. | 2 | Supported | none | High |
| C-04 | The sum of squared frequencies must be invariant: 106² + 255² ≠ 53² + 319². | 1 | Contradicted | Minor | High |
| C-05 | Eq. (3) rotates the frozen image with the magnet, which is not a static image. | 1 | Partially Supported | Minor | High |
| C-06 | At 0.27 mm the plotted model total is about 14 µJ, the FEM point about 8.5 µJ and the corrected model 3.9 µJ. | 2 | Contradicted | Major | High |
| C-07 | Ref. [40] fits the superconductor parameters on one test, then predicts others; it uses the H formulation and HTS, so "without free parameters" needs that qualification. | 2 | Partially Supported | Minor | High |
| C-08 | Ref. [32] measured from 2 to 8 K, not at 1.5 K, on electropolished and 120 °C-baked samples. | 1 | Partially Supported | Minor | High |
| D-01 | The ratio to Ref. [42] ranges from a few tens to several hundred depending on its bias point, which is not stated. | 2 | Partially Supported | Minor | Medium |
| D-02 | Recomputes: nd = 7.0×10^12 and imprecision 6.8×10^-15 m/√Hz. | 1 | Supported | none | High |
| D-03 | 1.5×10^-11 against 7×10^-15 m/√Hz recomputes; heating would raise the thermal motion further. | 2 | Supported | none | Medium |
| D-04 | The height dependence of the frequency pull and trap frequency is not given. | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | The arithmetic holds, but at that drive the levitated magnet absorbs about 90 nW and is not shown to stay at 1.5 K. | 2 | Partially Supported | Major | Medium |
| D-06 | The paper's own 0.6 µW times n_th = 2.0×10^8 is 120 W. | 1 | Contradicted | Minor | High |
| D-07 | Recomputes to 2.1 W. | 1 | Supported | none | High |
| D-08 | ħω/(k ln 2) = 0.37 K. | 1 | Supported | none | High |
| D-09 | 7×10^-4 × 723/5460 = 9×10^-5. | 1 | Supported | none | High |
| E-01 | As a proposed, modelled design; no magnet was placed in the cavity. | 2 | Supported | none | Medium |
| E-02 | A forward statement about a modelled design; the paper itself reports that the magnet cuts the loaded lifetime from about 100 ms to 0.2 ms. | 2 | Supported | none | Medium |
| E-03 | 76% of the loss is eddy current in the magnet; a higher-Jc surface could act on it only indirectly, through greater levitation height, which is not shown. | 2 | Partially Supported | Minor | Medium |
| E-04 | 157/(2 × 1.64) = 48; inherits the uncertainty of A-01. | 1 | Supported | none | High |
| E-05 | Established background. | 1 | Supported | none | Medium |
| E-06 | Cited mechanical Q is about 10^7, two to four decades below the SRF values it is likened to. | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Takenaka et al., Three-dimensional niobium coaxial cavity with 0.1-second lifetime, Physical Review Applied 25, 034076 (2026) | full_text | confirmed |
| C-002 | A. E. Oriani et al., Niobium coaxial cavities with internal quality factors exceeding 1.4×10^9 for circuit quantum electrodynamics, Physical Review Applied 24, 044080 (2025) | full_text | confirmed |
| C-003 | D. Bafia et al., Quantifying trapped magnetic vortex losses in niobium resonators at mK temperatures, Applied Physics Letters 127, 152601 (2025) | full_text | confirmed |
| C-004 | A. S. Dhavale, P. Dhakal, A. A. Polyanskii, G. Ciovati, Flux pinning characteristics in cylindrical niobium samples used for superconducting radio frequency cavity fabrication, Superconductor Science and Technology 25, 065014 (2012) | full_text | corrected |
| C-005 | F. Sass, G. G. Sotelo, R. de Andrade Junior, F. Sirois, H-formulation for simulating levitation forces acting on HTS bulks and stacks of 2G coated conductors, Superconductor Science and Technology 28, 125012 (2015) | full_text | confirmed |
| C-006 | A. Vinante et al., Ultralow mechanical damping with Meissner-levitated ferromagnetic microparticles, Physical Review Applied 13, 064027 (2020) | full_text | confirmed |
| C-007 | J. P. Holzbauer et al., Systematic uncertainties in RF-based measurement of superconducting cavity quality factors, arXiv:1602.02689 (2016) | full_text | confirmed |
| C-008 | P. Schmidt et al., Remote sensing of a levitated superconductor with a flux-tunable microwave cavity, Physical Review Applied 22, 014078 (2024) | full_text | confirmed |
| C-009 | J. Gieseler et al., Single-spin magnetomechanics with levitated micromagnets, Physical Review Letters 124, 163604 (2020) | full_text | confirmed |
| C-010 | C. Timberlake et al., Acceleration sensing with magnetically levitated oscillators above a superconductor, Applied Physics Letters 115, 224101 (2019) | full_text | confirmed |
| C-011 | T. Wang et al., Dynamics of a ferromagnetic particle levitated over a superconductor, Physical Review Applied 11, 044041 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, FEM files or magnet measurements are available; model values other than those recomputed were not reproduced.
- Figure readings carry about ±0.05 decade (Fig. 1b) and ±1 µJ (Fig. 3d).
- All sources except [40] were read as arXiv versions, not published ones (the Q0 error analysis [C-007] is cited as a preprint); findings on [32] rest on the preprint.
- Refs. [36]–[39] were not opened.
- The BCS fit used as a plausibility estimate in A-03 and the Ni-plating remark in B-01 are recollections, not verified.
- The heating and flux-pinning remarks are estimates, not measurements.
