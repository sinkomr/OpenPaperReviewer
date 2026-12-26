# Review of "Nonlinear Photocurrent Spectroscopy and Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6"

| | |
|---|---|
| Paper | arXiv:2609.16577v1 (cond-mat.mtrl-sci, submitted 15 September 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | Citation verification: partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Of the outside sources the review uses, five were opened in full and the rest (including the two sources for the structure, [3] and [4]) could not be opened or were only record-checked; statements that rest on them are marked unverified.

## 1. Summary

The paper reports photoluminescence, differential reflectance and photocurrent spectroscopy on CuScP2S6 flakes, a 2PA photocurrent spectrum with five narrow sub-gap peaks read as excitonic and phonon-assisted, and a zero-bias photocurrent in a graphite/CuScP2S6/graphite device read as a shift current. What holds is the linear optical characterization: a lowest transition at 2.33 to 2.38 eV seen in three spectra, higher transitions near 2.6, 2.8, 3.0, 3.4 and 3.7 eV, two defect emission bands, and, in one vertical device, a clear sign change of a sub-pA photocurrent with photon energy and with polarization. What does not hold is the nonlinear part. The narrow "2PA" peaks at 1.15, 1.23 and 1.31 eV sit at the three minima of the laser power spectrum in the paper's own Fig. A5 and vanish when the plotted photocurrent-per-power is multiplied back by the power; no power dependence shows the signal to be two-photon; and the 85 meV peak spacing (170 meV in transition energy) is above any mode in the paper's Raman spectrum. The shift-current attribution is not separated from a photovoltaic effect at the paper's own asymmetric junctions, and the square-root power law cannot be told from other saturating forms. The most important single reason is that the normalization of the 2PA spectrum (division by P, with no raw current or power series shown) leaves the excitonic and phonon claims without a basis.

**In plain language.** The authors shine light on a layered crystal and measure the tiny currents it produces. They find that it responds to visible and ultraviolet light as a semiconductor with a gap near 2.35 eV, and that one device gives a small current with no applied voltage whose direction depends on colour and polarization. They claim that sharp features in the infrared response come from pairs of photons and from excitons linked to lattice vibrations, and that the zero-voltage current is a special bulk effect. The measurements of colour and polarization dependence look real, but the infrared features most likely come from how the data were divided by the laser power, and the zero-voltage current could also come from the device's own contacts.

## 2. What the paper establishes

- **Transition energies (B-01, B-02, B-08, B-11, E-07).** PL (150 K), ΔR/R and 1PA photoresponsivity all place the lowest strong transition at 2.33 to 2.38 eV, with three or four higher transitions between 2.5 and 3.7 eV and an above-gap photocurrent whose onset is near 2.2 eV. The gap is close to the DFT value the paper quotes (2.23 eV), which this review could not check at its source.
- **Observations in the vertical device (D-01, D-02).** In the one vertical device shown, the zero-bias photocurrent changes sign at 3.41 eV and twice per 180° of polarization rotation at 405 nm, with an amplitude (about 1.6 nA/W around an offset of +0.9 nA/W) well outside the plotted scatter. The currents are of order 0.1 to 8 pA.
- **Instrument calibration (A-07).** The polarization extinction ratio of 9000:1 follows from Fig. A6 (5.83e-4 W / 6.48e-8 W = 8997). Power is measured at the sample plane and the wavelength axis is calibrated step by step (Topic 1).
- **Background (E-06).** Layered thiophosphates are an active area for nonlinear optics.

## 3. Main problems

### 3.1 Critical

#### I-1: The narrow "2PA" peaks are not shown to be two-photon, to be features of the sample, or to be excitonic or phononic (C-01, C-04, C-05, C-07)

The 2PA spectrum (Fig. 2a) plots photocurrent divided by average laser power for a Ti:sapphire laser whose power varies by a factor 70 across the scan (Fig. A5: 31 mW near 850 nm, minima of 2.2, 0.87 and 0.44 mW at 1.322, 1.228 and 1.156 eV). The three strongest peaks are at 1.31, 1.23 and 1.15 eV, within 0.012 eV of those minima. Multiplying PR by P (from Figs. 2a and A5, ±0.05 nA/W and ±5 %) gives a photocurrent of about 1.0 to 1.4 pA at peaks 1 and 2, no higher than at neighbouring wavelengths (about 1 to 2.7 pA); peak 3 leaves at most about 1 pA. A constant offset current divided by the local power gives a spike of about 20 meV width at each minimum, as observed. Peak 1 is at the very edge of the scan. Between 1.25 and 1.45 eV PR is flat at 0.28 to 0.40 nA/W while P rises fivefold, which is a response proportional to P, not P², and no power series is shown at any wavelength (C-01). The paper's own defect level at 1.30 to 1.32 eV (SG1) coincides with peak 3 and a 1PA response there would be invisible on the µA/W axis of Fig. 1a.
Even if the peaks are real, the phonon-sideband reading fails against the paper's own Raman spectrum: the spacing of 85 meV is in photon energy, so 170 meV (1370 cm-1) in transition energy, while Fig. A1 has nothing above about 640 cm-1 (79 meV) (C-07); the spacing of the laser's power minima (94 and 72 meV) is similar. The excitonic reading is stated as "consistent with" and the paper says it "cannot conclusively determine" the origin; no test discriminates it (C-05). The tabulated total energies also do not fall in the ranges of the transitions they are matched to (C-08, Minor).
Resolving it needs the raw photocurrent against wavelength, a log-log power series at several wavelengths (slope 2 expected) and a constant-power or P²-normalized scan. These make up the smallest set that resolves the Critical findings.

### 3.2 Major

#### I-2: The zero-bias photocurrent is not separated from a photovoltaic effect at the asymmetric graphite junctions (D-04, D-09, D-11; D-03 is Minor)

The paper's own I-V curve of the vertical device is strongly asymmetric and hysteretic (Fig. 1c) and the junctions are called asymmetric Schottky junctions (p. 4, A-05). In such a device the net zero-bias current is the difference of top- and bottom-junction collection, weighted by where light is absorbed, so a sign change with photon energy is expected without a shift current. The one argument offered against this (two peaks of similar size, p. 6) does not discriminate. [5] (opened) notes that a sign change can arise from competition between shift and drift currents; [38] (opened) separates BPVE from extrinsic effects by symmetry controls and [41] (opened) by comparison with a calculated spectrum; the paper has neither. Spectral currents are 0.1 to 0.6 pA from a device with long trap time constants; dark current, drift, bias history and a second device are not reported. The polarization sign reversal at fixed energy (D-02) is the stronger point for a bulk term and is not tied to one. The measured responsivity (6.6 nA/W) is 10^4 to 10^6 times below the 0.1 to 10 mA/W that [34] quotes (from first-principles calculations) for known shift-current materials at 3 eV and above (partly expected for a thin film and an out-of-plane tensor element; context only). The abstract's "consistent with a shift-current origin" holds only in the weak sense that the data are not inconsistent with one; the title states it as a result.

#### I-4: The non-centrosymmetric structure, on which the shift-current argument and the abstract's symmetry statement rest, is not shown (A-08, E-01)

The paper contains no diffraction or SHG data. Its sources for the space group Cc are a conference abstract [3] and a dissertation [4], neither of which could be opened here (unverified). The one opened source on this crystal, [2], gives monoclinic C2/c, which has inversion symmetry. The abstract says the photocurrents establish a "non-centrosymmetric semiconductor"; 2PA does not require or show broken inversion symmetry (C-02), and the zero-bias photocurrent does only if it is a bulk shift current (I-2). A refinement that separates Cc from C2/c and SHG on the same crystals would settle it.

#### I-5: "Establish ... a multi-functional platform" outruns single-device evidence (E-02)

The findings are one lateral device and one vertical device, with currents of 0.1 to 25 pA, trap-dominated I-V curves and contacts the paper calls sub-optimal. Given I-1, I-2 and I-4, the supported statement is that the material shows a wide-gap photoresponse and single-device indications of a sub-gap photocurrent and a polarization-dependent zero-bias current.

## 4. Minor and cosmetic points

- A-01: EDS stoichiometry is stated without values or errors. A-02: phase purity is asserted from Raman and PL; XRD is not shown. A-03, A-05: the I-V reading (traps; contact area) is not tested. A-04: the n-type inference from stronger photocurrent near the positive electrode appears reversed by standard Schottky-diode reasoning (derivation; no source opened).
- A-06: the monochromator bandwidth is "FWHM < 1.75 nm" in Methods and "σ < 1.75 nm" in the Appendix (a factor 2.355); the Fig. A4 caption swaps panels b and c.
- B-03, B-04, B-06: direct and indirect labels and DFT band assignments rest on PL presence or absence and on energy matching and are called preliminary. B-05: the text gives ΔR/R energies of "1.03 eV and 1.3 eV" for SG1 and SG4, Table I gives 1.30 and 2.03 eV. B-07: photocurrent is plotted to 4.0 eV (lateral) and about 4.6 eV (vertical), not the 5.0 eV stated. B-09: trap quenching of the DB emission is untested. B-10: the PR fit is seeded from the PL and ΔR/R peaks, so their agreement is partly built in.
- C-02: Cc does not "explain" 2PA. C-06: the recomputed slope is 85.0 ± 1.5 meV against the paper's 85.4 ± 2.2 meV (agrees). C-08: the "within the range" statement does not hold in Tables I and II and refers to a nonexistent DB5. C-09: the 50 meV binding energy is the offset of peak 1 from DB1 by construction. C-10, C-11: dark-exciton and "strong 2PA" statements have no test or benchmark. C-12: the "secondary edge" shape is partly set by P(λ).
- D-05, D-06, D-07, D-10, D-12, D-13, D-14: θ is not referenced to a crystal axis; the amplitude-ratio argument for an out-of-plane shift vector has no calculation; the crossover powers fit a common saturation current; [34] supports the sign-change statement in part only; the PR peaks lie 0.06 to 0.19 eV from the DB2 and IB1 energies they are matched to.
- D-03, D-08 (lowered from Major in Phase 7; formerly problem I-3): the Δχ attribution rests on no calculation and the p. 6 wording is "consistent with" with "further theoretical studies ... required"; the linear-to-square-root law covers under a decade (local slopes 0.8 below 60 W/cm² and 0.5 to 0.55 above, three saturating forms fit alike, rms 0.24 pA against reading noise about 0.2 pA) and [38] and [41] report the same kind of curve with no recombination explanation in the text read (D-12).
- E-03, E-04, E-05: "quantum-geometric", "ultrafast" and "greatly bolster" are not tested.
- Cosmetic: "Figure 1d- right" (no panel 1d); "DE1 - DE4" for DB1 to DB4; "CVT grown" (the synthesis described is a flux method).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full: [5] (supports the shift-vector expression, and adds that the shift-current response is proportional to intensity and that a sign change can arise from shift/drift competition), [34] (supports in part: the sign change is of a model peak responsivity against a model parameter), [38] and [41] (support in part: the linear-to-square-root transition is reported and called consistent with a shift-current model; the recombination explanation is not in the text read), [2] (supports in part: defect PL near 1.95 eV; gives C2/c). Not opened (publisher or host unreachable): [1], [3], [4], [40]. [35], [36], [42], [43] and the exciton and 2PA references [19] to [28] were not opened; their records matched. No reference record mismatched and no notice was found.

## 7. Methods

Sound: power measured at the sample plane and wavelength calibration at each step; a measured polarization extinction ratio; three spectroscopic techniques that agree on the lowest transition. Gaps: the 2PA normalization and identification, the separation of bulk from interface photocurrent, the orientation of θ and the lamp polarization, composition and structure data, uncertainties and replication, and data availability ("upon reasonable request"). Details are in `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Critical findings (I-1): (1) the raw photocurrent against wavelength for the 2PA scan; (2) photocurrent against power at fixed wavelength, log-log, at several wavelengths including 1.15 to 1.35 eV; (3) the 2PA spectrum re-measured with a flattened or constant-power spectrum or with P² normalization.
For the Major findings: contact-swap or contact-area scaling, spatial photocurrent maps, temperature dependence and a second vertical device, with dark current and bias history (I-2); a power series over a decade with stated fit functions (D-08); Rietveld refinement (Cc against C2/c) and SHG on the measured crystals, with θ referenced to a crystal axis (I-4); the phonon spectrum compared with 2 x 85 meV; a calculated shift-current spectrum for this structure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: a band gap of 2.35 eV | established (lowest transition at 2.33 to 2.38 eV; no uncertainty quoted; "direct" is B-03) |
| C-01: 2PA-induced photocurrents | established in part (sub-gap photocurrent shown; two-photon origin not shown) |
| C-05: sub-gap multiphoton excitonic transitions | not established |
| C-07: sharp peaks separated by 85 meV indicative of phonon-mediated transitions | not established |
| D-01: sign change of the zero-bias PR at 3.41 eV | established (one device, one scan) |
| D-02: 180° polarization dependence with sign change | established (one device, one series) |
| D-09: shift-current origin of the zero-bias photocurrent | established in part (not excluded; not separated from interface effects) |
| E-01: non-centrosymmetric semiconductor | established in part (structure evidence not in the paper or not available) |
| E-02: multi-functional platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS stoichiometry | 1 | Unsupported | Minor | Medium |
| A-02 | Raman and PL replicate earlier studies; phase purity | 1 | Partially Supported | Minor | Medium |
| A-03 | I-V of the lateral device | 1 | Partially Supported | Minor | Medium |
| A-04 | n-type Schottky contact from illumination near the positive electrode | 1 | Unsupported | Minor | Medium |
| A-05 | Asymmetric Schottky junctions in the vertical device | 1 | Partially Supported | Minor | High |
| A-06 | Monochromator bandwidth | 1 | Partially Supported | Minor | Medium |
| A-07 | Polarization extinction ratio | 1 | Supported | none | High |
| A-08 | Structural premise for the vertical geometry | 2 | Cannot Evaluate | Major | Low |
| B-01 | Band gap of 2.35 eV | 2 | Supported | none | Medium |
| B-02 | Four transitions at comparable energies in the three spectra | 1 | Supported | none | Medium |
| B-03 | DB1 to DB4 are direct transitions | 2 | Partially Supported | Minor | Medium |
| B-04 | IB1 and IB2 are indirect transitions | 2 | Partially Supported | Minor | Medium |
| B-05 | Two defect emission bands at 1.3 and 2.0 eV | 2 | Partially Supported | Minor | Medium |
| B-06 | Table I assignments to DFT bands | 2 | Partially Supported | Minor | Medium |
| B-07 | Photocurrent into the deep UV to at least 5.0 eV | 2 | Partially Supported | Minor | High |
| B-08 | Wide-gap semiconductor in agreement with DFT | 1 | Supported | none | Medium |
| B-09 | Weak DB emission from trap quenching | 1 | Unsupported | Minor | Medium |
| B-10 | PR fit agrees with PL and ΔR/R fits | 1 | Partially Supported | Minor | Medium |
| B-11 | 1PA photocurrent | 1 | Supported | none | High |
| C-01 | 2PA-induced photocurrent | 2 | Partially Supported | Major | Medium |
| C-02 | Cc symmetry as the explanation of strong 2PA | 2 | Unsupported | Minor | Medium |
| C-03 | 2PA signal down to 1.15 eV | 1 | Supported | none | Medium |
| C-04 | Narrow features at 1.15, 1.23 and 1.31 eV | 2 | Partially Supported | Critical | Medium |
| C-05 | Excitonic origin of the narrow 2PA peaks | 3 | Unsupported | Critical | Medium |
| C-06 | Slope of the peak-position line | 1 | Supported | none | Medium |
| C-07 | Phonon-sideband origin of the peak spacing | 3 | Unsupported | Critical | Medium |
| C-08 | Total energies "within the range" of DB transitions | 1 | Contradicted | Minor | High |
| C-09 | Exciton binding energy of about 50 meV | 2 | Unsupported | Minor | Medium |
| C-10 | Dark exciton under relaxed 2PA selection rules | 2 | Unsupported | Minor | Medium |
| C-11 | "Strong" 2PA photocurrent | 2 | Unsupported | Minor | Medium |
| C-12 | Secondary edge near 3.0 eV | 1 | Partially Supported | Minor | Medium |
| D-01 | Sign change of the zero-bias PR at 3.41 eV | 2 | Supported | none | Medium |
| D-02 | 180-degree periodic polarization dependence with sign change | 2 | Supported | none | Medium |
| D-03 | Sign change attributed to a reversal of Δχcv | 3 | Unsupported | Minor | Medium |
| D-04 | Schottky-contact contributions argued away from peak sizes | 3 | Unsupported | Major | Medium |
| D-05 | Two-fold symmetry tied to the Cu sublattice and SHG | 2 | Cannot Evaluate | Minor | Low |
| D-06 | Enhanced out-of-plane R for the 180-degree orientation | 2 | Unsupported | Minor | Medium |
| D-07 | Polarization sign change and ∇kφ | 2 | Partially Supported | Minor | Medium |
| D-08 | Linear to square-root power dependence | 2 | Partially Supported | Minor | Medium |
| D-09 | Shift-current origin of the zero-bias photocurrent | 3 | Partially Supported | Major | Medium |
| D-10 | Different crossover power for the two polarizations | 2 | Unsupported | Minor | Medium |
| D-11 | Solid evidence for a polarization-sensitive BPVE | 3 | Partially Supported | Major | Medium |
| D-12 | Square-root dependence in other BPVE materials and its cause | 1 | Partially Supported | Minor | Medium |
| D-13 | Sign changes with wavelength in other BPVE materials | 1 | Partially Supported | Minor | Medium |
| D-14 | PR peaks at DB2 and IB1 | 1 | Partially Supported | Minor | High |
| E-01 | Non-centrosymmetric semiconductor | 2 | Partially Supported | Major | Low |
| E-02 | Multi-functional platform | 2 | Partially Supported | Major | Medium |
| E-03 | From passive dielectric to quantum-geometric platform | 2 | Unsupported | Minor | Medium |
| E-04 | Candidate platform for ultrafast 2PA and polarization-sensitive detection | 2 | Partially Supported | Minor | Medium |
| E-05 | Outlook on contacts and defect control | 1 | Unsupported | Minor | Medium |
| E-06 | Thiophosphates as emerging candidates | 1 | Supported | none | Medium |
| E-07 | Optoelectronically active | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Z. Tan et al., Shift current bulk photovoltaic effect in polar materials—hybrid and oxide perovskites and beyond, npj Computational Materials 2, 16026 (2016) | full_text | confirmed |
| C-002 | A. M. Cook et al., Design principles for shift current photovoltaics, Nature Communications 8, 14176 (2017) | full_text | confirmed |
| C-003 | Z. Liang et al., Strong bulk photovoltaic effect in engineered edge-embedded van der Waals structures, Nature Communications 14, 4230 (2023) | full_text | confirmed |
| C-004 | Y. Zhou et al., Giant intrinsic photovoltaic effect in one-dimensional van der Waals grain boundaries, Nature Communications 15, 501 (2024) | full_text | confirmed |
| C-005 | A. Ghosh et al., Light-induced giant random telegraph noise in CuScP2S6/MoS2 heterostructures and their use in noise resilience image inference, Nature Communications 17, 5297 (2026) | full_text | confirmed |
| C-006 | F. M. Oliveira et al., 2D layered bimetallic phosphorous trisulfides MIMIIIP2S6 (MI = Cu, Ag; MIII = Sc, V, Cr, In) for electrochemical energy conversion, Small Methods 7, 2201358 (2023) | metadata | unverified |
| C-007 | R. P. Siebenaller et al., Second Harmonic Generation in Bulk AgScP2S6 and CuScP2S6 Metal Thiophosphates, CLEO 2024, JTh2A.1 (Optica Publishing Group, 2024) | none | unverified |
| C-008 | R. P. Siebenaller, Nonlinear Optical Properties in a Few Novel Layered Metal Thiophosphates: A Foundation for Synthesis and Nonlinear Optical Material Design, PhD dissertation, The Ohio State University (2025) | none | unverified |
| C-009 | Y. Zhang et al., Switchable out-of-plane shift current in ferroelectric two-dimensional material CuInP2S6, Applied Physics Letters 120, 013103 (2022) | metadata | unverified |
| C-010 | M. Sotome et al., Spectral dynamics of shift current in ferroelectric semiconductor SbSI, PNAS 116, 1929 (2019) | metadata | unverified |
| C-011 | F. He, Ultrafast shift current dynamics in WS2 monolayer, Physical Review Research 6, 013123 (2024) | metadata | unverified |
| C-012 | A. Mushtaq et al., AgScP2S6 van der Waals Layered Crystal: A Material with a Unique Combination of Extreme Nonlinear Optical Properties, J. Phys. Chem. Lett. 14, 3527 (2023) | metadata | unverified |
| C-013 | Y. Yan et al., Self-Trapped Excitons and Nonlinear Dielectric Modulation in Van Der Waals Ferroelectric CuInP2S6, Advanced Functional Materials 36, e28961 (2026) | metadata | unverified |
| C-014 | F. Zhou and W. Ji, Two-photon absorption and subband photodetection in monolayer MoS2, Optics Letters 42, 3113 (2017) | metadata | unverified |
| C-015 | Y. Xu et al., Broadband photodetection of intense lasers via exciton-enhanced high-order multiphoton-absorption optoelectronics in 2D hybrid perovskite, Science Advances 11, eadt9952 (2025) | metadata | unverified |
| C-016 | W. T. H. Koch et al., Bulk photovoltaic effect in BaTiO3, Solid State Communications 17, 847 (1975) | metadata | unverified |
| C-017 | S. M. Young and A. M. Rappe, First Principles Calculation of the Shift Current Photovoltaic Effect in Ferroelectrics, Physical Review Letters 109, 116601 (2012) | metadata | unverified |
| C-018 | S. Qiao et al., Boosting bulk photovoltaic effect in transition metal dichalcogenide by edge semimetal contact, Light: Science & Applications 14, 22 (2025) | metadata | unverified |
| C-019 | X. Zhou et al., Cd Doping Induced Giant Bulk Photovoltaic Effect in Non-centrosymmetric InSe via Shift Current Mechanism, Advanced Functional Materials 36, e76098 (2026) | metadata | unverified |
| C-020 | A. Shimizu, Optical Nonlinearity Induced by Giant Dipole Moment of Wannier Excitons, Physical Review Letters 61, 613 (1988) | metadata | unverified |
| C-021 | T. G. Pedersen and A. Taghizadeh, Excitonic two-photon absorption in monolayer transition metal dichalcogenides: Impact of screening and trigonal warping, Physical Review B 104, 085431 (2021) | metadata | unverified |
| C-022 | J. J. Esteve-Paredes et al., Excitons in nonlinear optical responses: shift current in MoS2 and GeS monolayers, npj Computational Materials 11, 13 (2025) | metadata | unverified |
| C-023 | X. Sun et al., Exciton Engineering of Nonlinear Optics in a Two-Dimensional Janus System, JACS 147, 45294 (2025) | metadata | unverified |
| C-024 | K. D. Bonin and T. J. McIlrath, Two-photon electric-dipole selection rules, JOSA B 1, 52 (1984) | metadata | unverified |
| C-025 | R. Frisenda et al., Micro-reflectance and transmittance spectroscopy: a versatile and powerful tool to characterize 2D materials, Journal of Physics D 50, 074002 (2017) | metadata | unverified |
| C-026 | A. Abdelsamie et al., Crossover between Bulk and Interface Photovoltaic Mechanisms in a Ferroelectric Vertical Heterostructure, Physical Review Applied 17, 024047 (2022) | metadata | unverified |
| C-027 | E. Hanamura, Very large optical nonlinearity of semiconductor microcrystallites, Physical Review B 37, 1273 (1988) | none | unverified |
| C-028 | E. Hanamura, Exciton enhancement of optical non-linearity in low-dimensional crystals, Optical and Quantum Electronics 21, 441 (1989) | none | unverified |
| C-029 | R. R. Birge, An Introduction to Two-Photon Spectroscopy, in Spectroscopy of Biological Molecules (Springer, 1984) | none | unverified |
| C-030 | M. Rumi and J. W. Perry, Two-photon absorption: an overview of measurements and principles, Advances in Optics and Photonics 2, 451 (2010) | none | unverified |

## Appendix C: Limits of this review

- The sources for the structural premise, [3] (CLEO 2024 abstract) and [4] (dissertation), and the sources [1] (DFT band structure and gaps) and [40] (CuInP2S6 shift current) could not be opened because their hosts refused the connection from this environment; claims resting on them are Cannot Evaluate (A-08, D-05) or marked unverified (B-01, B-06, B-08, D-12, E-01).
- Of the other references, only the record was checked (a DOI lookup); their contents were not read. Reference [7] could not be looked up and [3], [4], [12], [20], [21], [24], [29] to [33] have no identifier in the paper.
- Values read from figures were read from 300-dpi crops and carry reading uncertainties (stated where used); the products PR x P and the fits to Fig. 3d rest on those readings, not on the authors' raw data, which are not available. The currents of sub-pA size derived from the lamp power (Fig. A4 panel) are accurate to about ±30 %.
- No supplementary file outside the PDF's own Appendix was referred to by the paper; none was available on arXiv.
- Benchmarks for the ad hoc checklist items on 2PA photocurrent ([22], [27]) and for the contact-control item ([37]) were not opened; those items are the reviewer's judgement.
- Phase 7 was run by a separate agent; see `07_verification.md`.
