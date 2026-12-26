# Review of "Photon-induced ultrafast nonthermal modulation of ferroelectric order in BaTiO3"

| | |
|---|---|
| Paper | arXiv:2612.10312v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps BaTiO3 crystals above the band gap and follows the optical anisotropy by polarization rotation and angle-resolved reflectivity. It reports that both show a valley at 0.56 ± 0.04 mJ/cm2, that this is a near-total suppression of the ferroelectric polarization and evidence of a nonthermal phase transition, and that it happens in 610 ± 40 fs. The data do show a sub-mJ/cm2, long-lived, non-monotonic change of optical anisotropy. They do not establish a near-zero polarization or a phase transition. The reflectometry shows a large reduction, but the polarimetry changes three to five times less than that reduction implies, even allowing for the thin pumped layer; carriers are not separated by any measurement shown; and the two valleys sit at different fluences (0.40-0.50 and about 0.62 mJ/cm2).

**In plain language.** A short laser pulse changes how a ferroelectric crystal reflects polarized light, without heating it much. The paper reads this as the crystal's electric polarization almost disappearing. The measurements shown do not establish that: the change could include effects of the excited electrons, and the paper's two optical methods disagree about how large it is.

## 2. What the paper establishes

- Above-gap excitation changes the in-plane optical anisotropy of (100) BaTiO3 (A-01, B-01, C-01), in a way that lasts to about 20 ps and is read optically (F-04).
- The dependence on fluence is non-monotonic in both readouts (D-11), with no in-plane rotation of the optical axes at the fluences shown (C-03).
- The (001) crystal shows only a short transient, so the long-lived rotation needs an in-plane polar axis. This control is a good design choice in the data shown.
- Single-pulse heating at the valley stays below Tc under either assumption tested (D-02), and the transition assignment is consistent with cited theory (D-08). The equilibrium birefringence relation is established (A-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Near-zero polarization is not established (B-04, C-09)

The reflectometry does show a strong reduction: the fitted Δn falls to about 10% (Fig. 3d), and the raw polar anisotropy from 2.1% to about 0.5-0.6% (Fig. 3c). Because the probe also sees unexcited crystal below the pumped layer, a residue of that size does not by itself refute a suppressed surface layer. The polarimetry does not match. From Fig. 3b the static rotation is about 5.8 mrad (A/4). Allowing for a 31 nm pumped layer, and assuming an 800 nm probe, complete suppression would change the signal by about 3.3 mrad; Fig. 2b changes by at most 1.0 mrad. At 0.30 mJ/cm2, Fig. 3b implies -3.2 mrad and Fig. 2b shows -0.8 to -0.9. The paper does not state the probe wavelength, spot or polarimeter calibration that could reconcile them.

The readout also needs carriers to be unimportant (I-3).

Resolution: an order-parameter probe (SHG or diffraction) at the same fluences on the same crystals, and the static rotation.

#### I-2: No evidence specific to a phase transition (F-03)

The abstract offers the threshold-like feature as experimental evidence for a nonthermal phase transition. What is shown is a smooth minimum in an optical anisotropy, at two different fluences in two readouts, with no symmetry probe and no critical behaviour. Two competing contributions can produce that. The hedged wording on p. 3 ("may involve") does not carry over to the abstract. Resolution: SHG polarimetry or diffraction across the valley.

### 3.2 Major

#### I-3: The order-parameter readout is not isolated (A-04, C-08)

The readout needs carriers to be unimportant. The notes that would show this are not supplied, and the Fig. 3 caption attributes the difference between the two probe polarizations to carrier effective mass (C-02). The index difference "close to zero" and the "nearly perfect circle" are a tenth of the low-fluence value in the fit and about a quarter in the raw polar data. Resolution: Notes 1-3 and unnormalized polar data.

#### I-4: The threshold value and the agreement of the two readouts (B-02, C-06, C-07)

The minima in Fig. 2b are at 0.50, 0.46, 0.42, 0.42 and 0.40 mJ/cm2 for 2.5 to 12.5 ps (about ±0.03); Fig. 3d has its minimum near 0.62. The polarimetry minima do not match 0.56 ± 0.04, and the two readouts differ by about 0.16 mJ/cm2. No extraction method is given. The valleys themselves stand. Resolution: tabulated data and a common fit.

![Fig. 2b and Fig. 3d with 0.56 mJ/cm2 marked](figures/minima_fig2b_fig3d.png)

*What to look at: the dashed green line (added by this review, at 0.56 mJ/cm2) against the lowest points on each side. From Figs. 2b and 3d of Lv et al., arXiv:2612.10312v1; cropped, placed side by side, line added.*

#### I-5: Fresnel inversion is not reproducible (C-05)

The procedure is in an unsupplied note. A normal-incidence estimate from Fig. 3b with an assumed n = 2.36 gives Δn = 0.012 at 0.30 mJ/cm2, where Fig. 3d shows 0.0070. A thin-layer model could account for the difference. Resolution: Note 3 and unnormalized data.

#### I-6: Timescale and its attribution (E-04, E-05, F-02)

The drawn fit curve in Fig. 4 gives 0.68 ps for one exponential over the whole rise, 0.82 ps from 0.3 ps on, and fits far better with 0.25 and 0.93 ps. So 610 ± 40 fs cannot be reproduced from the figure. The signal is mostly complete within about 1 ps. That it times ferroelectric order, rather than the optical anisotropy including carriers, is not shown. Resolution: fit function, window, response function and data.

#### I-7: Mechanism (D-10)

Carrier-driven modification of the potential-energy surface is a reasonable hypothesis with support in calculations [C-002, C-008] and a film experiment [C-001]. The paper words it cautiously and says screening and photothermal effects are not excluded (p. 5). These data do not isolate polarization, so they do not select a mechanism.

#### I-8: Novelty statement (F-01)

The paper says nonthermal ultrafast modulation via potential-surface deformation has not been demonstrated. Its own reference [26] reports, in a BaTiO3 film under above-gap pumping, a sub-ps nonthermal reduction of polarization attributed to Ti-O bond softening by charge transfer [C-001] (read as arXiv:2503.19808v1). Page 1 calls direct experimental evidence "scarce"; page 3 says it has not been demonstrated. The present work differs in using bulk crystals with in-plane polarization.

## 4. Minor and cosmetic points

- A-02: [34], cited for the depths in BaTiO3, is a study of silicon [C-003] (abstract read). Minor.
- B-03: Δθ is a change, so it can be proportional only to the change in P squared. Minor.
- B-05: recovery of the signal is shown, not of P; the two readouts recover by different fractions. Minor.
- B-06: the phase-transition proposal in the text is not supported by the number of unit cells probed. Minor.
- B-07: the valley position drifts from 0.50 to 0.40 mJ/cm2 with delay. Minor.
- C-02: the carrier effective-mass explanation in the Fig. 3 caption has no estimate. Minor.
- C-04: "contract then expand" does not match the normalized polar plots. Cosmetic.
- D-01: 7 K matches excess-energy heating only; full thermalization gives about 50 K (assumed R = 0.25, C = 2.6 J/cm3 K). Minor.
- D-03: the strain bound cannot be checked without Note 5. Minor.
- D-04: the comparison with [39] is a factor of about 250, not ten [C-012]. Minor.
- D-05: "well below" the thermal threshold holds for excess-energy heating; with full thermalization it is under a factor of two. Minor.
- D-06: no probe fluence is given. Minor.
- D-07: [26] used a 1.3 mJ/cm2 SHG probe [C-001]. Minor.
- D-09: no predicted threshold in mJ/cm2 was found in the preprint of [22] [C-002]. Minor.
- E-01: the plotted peak is at 0.10-0.15 ps, not within 70 fs. Minor.
- E-02: the (001) transient is not shown to be a modulation of P. Minor.
- E-03: subtraction of separately normalized traces affects early times only. Minor.

## 6. References

[10] supports the equilibrium relation (abstract). [22] supports the potential-surface picture but the preprint read gives no threshold in mJ/cm2. [26] supports a carrier-driven nonthermal mechanism and predates the novelty statement. [34] concerns silicon. [39] reports strains far above the paper's comparison. [31] concerns LiNbO3 and LiTaO3. [38] (abstract) does not address the point cited. The record of [42] was not found in Crossref; a preprint by the same authors on LiNbO3 was read. Background references matched their records, and [15] has a published correction that no claim depends on.

## 7. Methods

Sound: the angle-resolved reflectivity, the two crystal orientations, and the conclusion that one pulse does not heat the sample to Tc. Gaps: no static rotation or calibration; undescribed Fresnel inversion; no definition of the threshold; unspecified kinetic fit on subtracted normalized traces; probe wavelength, probe fluence, repetition rate, spot sizes and replicate numbers absent; supplement not available.

## 8. What would settle the open questions

1. SHG polarimetry or ultrafast diffraction on the same (100) crystals across 0.05-2.5 mJ/cm2. (Smallest set for the Critical findings: this plus item 2.)
2. The static rotation and static indices at the probe wavelength, with Notes 1-3.
3. Tabulated fluence data with a defined threshold, fluence calibration and a common fit.
4. Probe-wavelength dependence to separate carrier optics from lattice birefringence.
5. Kinetic model, instrument response and unnormalized traces.
6. Repetition rate and a heating estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: the P-squared relation dominates over carrier response | not established |
| B-02: polarimetry valley at 0.56 ± 0.04 mJ/cm2 | established in part |
| B-04: polarization falls to near zero | not established |
| C-06: reflectometry feature at 0.56 ± 0.04 mJ/cm2 | established in part |
| C-09: in-plane polarization almost vanishes | not established |
| D-10: photocarrier-modified potential surface is plausible | established in part |
| E-04: timescale 610 ± 40 fs | established in part |
| E-05: modulation of polar order within a sub-ps interval | established in part |
| F-02: nonthermal modulation of ferroelectric order in a few hundred fs | established in part |
| F-03: evidence for a nonthermal phase transition | not established |
| F-04: optical access to metastable anisotropy at low fluence | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Excitation is above the gap | 1 | Supported | none | High |
| A-02 | Pump and probe depths | 1 | Unsupported | Minor | Medium |
| A-03 | Equilibrium birefringence relation | 1 | Supported | none | Medium |
| A-04 | Order parameter dominates over carriers | 2 | Cannot Evaluate | Major | Medium |
| B-01 | Fast change then plateau | 1 | Supported | none | High |
| B-02 | Valley at 0.56 ± 0.04 mJ/cm2 in polarimetry | 2 | Partially Supported | Major | High |
| B-03 | Δθ proportional to P squared | 2 | Partially Supported | Minor | High |
| B-04 | Polarization falls to near zero | 3 | Unsupported | Critical | Medium |
| B-05 | Recovery above the valley | 2 | Partially Supported | Minor | Medium |
| B-06 | Phase transition proposed | 3 | Unsupported | Minor | Medium |
| B-07 | Valley unchanged across delays | 2 | Partially Supported | Minor | Medium |
| C-01 | Anisotropic transient reflectivity | 1 | Supported | none | High |
| C-02 | Carrier effective mass explains the ΔR anisotropy | 2 | Unsupported | Minor | Medium |
| C-03 | No in-plane rotation | 1 | Supported | none | Medium |
| C-04 | Polar plots contract then expand | 1 | Partially Supported | Cosmetic | Medium |
| C-05 | Refractive indices from Fresnel fits | 2 | Cannot Evaluate | Major | Medium |
| C-06 | Valley at 0.56 in Δn | 2 | Partially Supported | Major | Medium |
| C-07 | Excellent agreement of the two thresholds | 2 | Contradicted | Major | High |
| C-08 | Near-zero index difference, nearly circular plot | 2 | Partially Supported | Major | Medium |
| C-09 | In-plane polarization almost vanishes | 3 | Unsupported | Critical | Medium |
| D-01 | Lattice heating of about 7 K | 2 | Partially Supported | Minor | Medium |
| D-02 | Below the Curie temperature | 1 | Supported | none | Medium |
| D-03 | Thermal strain bound | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Strain comparison | 1 | Contradicted | Minor | Medium |
| D-05 | Below the thermal threshold | 2 | Partially Supported | Minor | Medium |
| D-06 | Low probe fluence | 1 | Cannot Evaluate | Minor | High |
| D-07 | SHG needs several mJ/cm2 | 1 | Partially Supported | Minor | Medium |
| D-08 | Same electronic transition | 1 | Supported | none | Medium |
| D-09 | Threshold above theory | 2 | Cannot Evaluate | Minor | Low |
| D-10 | PES modification is plausible | 2 | Partially Supported | Major | Medium |
| D-11 | Anisotropy rises above threshold | 1 | Supported | none | High |
| E-01 | Peak within 70 fs | 1 | Unsupported | Minor | Medium |
| E-02 | (001) crystal reveals only electric modulation of P | 2 | Unsupported | Minor | Medium |
| E-03 | Subtraction to isolate the in-plane response | 2 | Partially Supported | Minor | High |
| E-04 | Timescale 610 ± 40 fs | 2 | Partially Supported | Major | Medium |
| E-05 | Modulation of P within a sub-picosecond interval | 2 | Partially Supported | Major | Medium |
| F-01 | Not yet demonstrated experimentally | 3 | Contradicted | Major | Medium |
| F-02 | Abstract: effective nonthermal modulation in a few hundred fs | 2 | Partially Supported | Major | Medium |
| F-03 | Abstract: evidence for a nonthermal phase transition | 3 | Unsupported | Critical | Medium |
| F-04 | All-optical access to metastable anisotropy | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hoang et al., Nat. Commun. 16, 7966 (2025) | full_text (preprint) | confirmed |
| C-002 | Lian et al., J. Phys. Chem. Lett. 10, 3402 (2019) | full_text (preprint) | confirmed |
| C-003 | Sabbah and Riffe, Phys. Rev. B 66, 165217 (2002) | abstract | confirmed |
| C-004 | Merz, Phys. Rev. 76, 1221 (1949) | abstract | confirmed |
| C-005 | Kaminow and Johnston, Phys. Rev. 160, 519 (1967) | abstract | confirmed |
| C-006 | Cardona, Phys. Rev. 140, A651 (1965) | abstract | confirmed |
| C-007 | Lv et al., ACS Photonics 12, 185 (2025) | abstract | confirmed |
| C-008 | Paillard et al., Phys. Rev. Lett. 123, 087601 (2019) | abstract | confirmed |
| C-009 | Kwaaitaal et al., Sci. Rep. 14, 24956 (2024) | full_text (preprint) | confirmed |
| C-010 | Wong et al., arXiv:2606.27494 | full_text (preprint) | confirmed |
| C-011 | Rubano et al., Phys. Rev. B 88, 245434 (2013) | abstract | confirmed |
| C-012 | Wang et al., Adv. Sci. 11, 2401657 (2024) | abstract | confirmed |
| C-013 | Karvounis et al., Adv. Opt. Mater. 8, 2001249 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 1-6 were not available (none on arXiv).
- The thin-layer factor (57% at 800 nm, 84% at 400 nm) assumes a probe wavelength the paper does not state, n = 2.36 and a change following the pump's exponential depth profile.
- Values were digitized from the figures; no data files exist. Reading uncertainties are about ±0.02 mrad, ±0.02e-2 in Δn and ±0.1% in polar-plot anisotropy.
- Publisher sites were not reachable. [22], [26] and [41] were read as arXiv preprints; [42] as a preprint by the same authors whose identity with the cited article is unconfirmed; several others as abstracts only.
- Refractive index (2.36), surface reflectivity (0.25) and heat capacity (2.6 J/cm3 K) used in estimates are assumptions from recall, not checked sources.
- Most background references were checked only as records.
