# Review of "Nonlinear Photocurrent Spectroscopy and Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6"

| | |
|---|---|
| Paper | arXiv:2609.16577, v1 (submitted 15 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-20: one version, no withdrawal, no journal reference) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

One outside source remains unverified: the dissertation that is the paper's Ref. [4] could not be reached. Nothing in this review is attributed to its content. Three hosts that hold cited works could not be reached from the review environment, so several references were read as abstracts only (Appendix C).

## 1. Summary

The paper reports optical and photocurrent measurements on exfoliated CuScP2S6: photoluminescence, differential reflectance and a one-photon photocurrent spectrum on a lateral device; a photocurrent spectrum under a tunable femtosecond laser, read as two-photon absorption with narrow excitonic peaks; and a zero-bias photocurrent in one vertical graphite/CuScP2S6/graphite device whose sign depends on photon energy and on linear polarization, read as a shift-current bulk photovoltaic effect. The linear-optics part holds: the crystal is a photoconducting semiconductor with its lowest strong transition at 2.33 to 2.38 eV and further transitions near 3.4 and 3.7 eV, and the zero-bias photocurrent with its two sign changes is a real observation in the device measured. The two non-linear headline interpretations do not hold as stated. The narrow "excitonic" peaks sit at the three wavelengths where the laser power used to normalize the spectrum has its minima, and the photocurrent implied by the paper's own figures is flat across them; no power dependence was measured, so a two-photon origin is not shown. The shift-current reading is not separated from the photocurrents of the device's two unequal Schottky contacts, and the non-centrosymmetric structure it requires rests on sources that are unreadable or that describe the crystal as centrosymmetric. The single most important reason is the first: the paper's own Fig. A5, set against Fig. 2a, accounts for the peaks without any property of the sample.

**In plain language.** The authors shine light on thin flakes of a layered crystal and measure the electrical current it produces. The basic measurements, which show what colours of light the crystal absorbs, are sound. The sharp peaks they attribute to an exotic two-photon effect appear exactly where their laser happened to be weakest, which is what dividing a small constant current by a small laser power produces, so the peaks are probably not a property of the crystal. The current they attribute to a quantum-geometric bulk effect is real, but the experiment cannot tell it apart from the ordinary current produced at the two electrical contacts.

## 2. What the paper establishes

- **A photoconducting semiconductor with a gap near 2.35 eV (B-01, C-01, B-10).** Three techniques place the lowest strong transition at 2.33 to 2.38 eV, the photocurrent sets in near 2.2 eV, and the value agrees to about 0.1 eV with the computed bulk gap of 2.23 eV in the paper's Ref. [1] and the 2.2 to 2.3 eV quoted in its Ref. [2]. No uncertainty is given; ± 0.1 eV is a fair reading.
- **Transitions above the gap (B-03).** Features near 3.35 to 3.40 eV and 3.71 to 3.73 eV appear in both the reflectance and the photocurrent spectra.
- **Two strong sub-gap emission bands at 1.32 and 2.01 eV** (B-07, B-08 as observations).
- **A zero-bias photocurrent in one vertical device (D-01)** that changes sign at about 3.41 eV (D-02, D-03), changes sign between orthogonal linear polarizations at 405 nm with a 180° period (D-05, D-06), and is linear in power at low power and sub-linear, compatible with a square root, at high power (D-07). These are clear observations for the device and spot measured.
- **Device characteristics (A-05, A-06).** Both devices have blocking, unequal contacts; the paper says so itself.
- **Careful source calibration (A-07, C-01).** The lamp's wavelength, linewidth and power were measured at the sample position at every step, the polarization optics were characterized (extinction ratio 8997, recomputed), and the laser's power spectrum is published. That last figure is what allows the check in I-1.
- **Arithmetic that checks (C-04, C-06, A-07, D-03).** The tabulated peak positions, their slope and the quoted responsivities agree with the figures.
- **A literature statement (E-07).** Two of the cited works, read in full, do report a linear to square-root power dependence and say it agrees with a shift-current model.

## 3. Main problems

### 3.1 Critical

#### I-1: The narrow sub-gap peaks coincide with the minima of the normalizing laser power (C-05, C-07)

The "2PA PR" spectrum of Fig. 2a is the measured current divided by the laser power spectrum of Fig. A5 (Sec. II E). Both figures were digitized. Peaks 1, 2 and 3 lie at 1075.5, 1013.5 and 945 nm (± 3 nm). The three deep minima of the laser power lie at 1073, 1010 and 938 nm (± 1.5 nm), where the power is 0.44, 0.87 and 2.2 mW against 5 to 7 mW between them. Multiplying the two curves back gives the current before normalization: 1.2 to 2.4 pA at the three peaks and at the baseline points between them, while the power varies 17-fold. The peak heights follow the inverse of the power. An independent second digitization made during verification gave the same positions and powers, 0.6 to 2.5 pA over the whole stretch from 932 to 1078 nm, and a correlation of 0.93 between the logarithms of the plotted ratio and of the inverse power, greatest within 1 nm of zero wavelength offset. A current that does not follow the laser power, divided by a power spectrum with deep minima, gives narrow peaks at those minima. A genuine two-photon resonance would do the opposite under this normalization, because current over power is then proportional to power and dips where the power dips. Peaks 4 and 5 are at the noise of the trace. The paper itself writes that it "cannot conclusively determine the exact origins of peaks 1-5"; the abstract ("sub-band gap multiphoton excitonic transitions") and the conclusions drop the caveat.

The even spacing that is read as a phonon progression (C-07) fails separately against the paper's own data: 85.4 meV is 689 cm⁻¹, while the highest feature in the Raman spectrum of Fig. A1 is near 615 cm⁻¹, and for a two-photon process the spacing in total energy would be 171 meV (1378 cm⁻¹). The spacing matches that of the laser's power minima (72 and 94 meV).

Confidence is Medium: the finding rests on values read from published figures, and the raw current is not available. What would resolve it: the unnormalized current plotted beside the laser power, and one scan at constant power.

### 3.2 Major

#### I-2: A two-photon origin of the sub-gap photocurrent is not shown (C-02)

A current of 1 to 25 pA is measured under femtosecond light at photon energies below the gap. It is called two-photon only because of the photon energy. The defining test, growth as the square of the power [C-008], was not made, and the spectrum is normalized as a linear response. Where the paper's figures allow a test, the implied current changes by a factor of 1.2 when the power changes by 10.5 (1042 to 1075 nm); a two-photon current would change by about 110. The lamp measurement cannot exclude a linear sub-gap response of this size: its scatter below 2 eV is 30 to 80 nA/W, and the laser signal is 0.3 to 3 nA/W. The paper reports emissive defect levels at 1.3 and 2.0 eV, inside the scanned range, and a dark current that jumps by about 100 pA near the working bias. The related "secondary transition edge at ≈ 3.0 eV" (C-03, Minor) appears only in the ratio; the implied current is flat there. What would resolve it: current against laser power on logarithmic axes at several wavelengths, with the dark current shown.

#### I-3: The zero-bias photocurrent is not separated from the contacts (E-01, E-02, E-04, E-05)

The vertical device has two unequal Schottky junctions, as its I-V shows and the paper states, and the paper's own schematic draws their photocurrents as opposed. The difference of two such currents changes sign with photon energy when the absorption depth shortens (here just above the strong absorption at 3.35 to 3.40 eV), changes sign with polarization if the monoclinic crystal absorbs differently along its two in-plane axes (at 405 nm the response averages only about +0.9 nA/W with a modulation of ± 1.6 nA/W, so a modest anisotropy would do), and goes sub-linear at high power through recombination. All three observations offered for a shift current are therefore also what the contacts give. The paper's one argument against this, that the positive and negative peaks are of comparable size (E-04), points the other way: comparable sizes are what two opposed junctions predict. A response of about +1 nA/W below the gap (about 0.03 pA) shows that something other than interband absorption in the crystal, or an uncorrected offset of that size, is present in the spectrum. The power law does not separate the two either. The paper's Refs. [38] and [41] do say that a linear to square-root transition agrees with a shift-current model [C-005, C-006], and the abstract of [40] says a power-dependence analysis confirmed a shift-current origin there [C-011], so the paper's word "characteristic" has backing in the literature it cites; in its Ref. [5] the shift current is "proportional to light intensity" [C-007]. But the paper's own explanation of the square root is recombination, which bends a junction photocurrent in the same way. An order-of-magnitude estimate shows the size is no guide: the measured 2.5 to 6.6 nA/W is roughly 10⁴ to 10⁵ times below a simple shift-current estimate and 10⁻⁸ to 10⁻⁷ of full junction collection. The paper's Ref. [37], read in full, states that in vertical heterostructures the two effects "are comparable" and removes the anisotropic absorption before assigning anything to the bulk [C-004]; no such step is taken here. No thickness series, photocurrent map, second device or matched-contact device is reported.

The abstract's wording, "consistent with a shift-current origin", survives in the weak sense that a shift current is not excluded (E-01, Partially Supported). The body's "solid evidence for a polarization sensitive BPVE" (E-02) and the reading of the polarization sign change as a tunable shift-vector component (E-05) are not supported. What would resolve it: a thickness series or a scanning photocurrent map at both polarizations and on both sides of 3.41 eV.

#### I-4: The non-centrosymmetric structure is not established (A-03, A-04)

A bulk photovoltaic effect needs broken inversion symmetry. The paper shows no structural data for its crystals and cites its Refs. [3] and [4] for space group Cc. The abstract of [3] reads "Notable SHG signal from centrosymmetric CuScP2S6 is seen" [C-001]; Ref. [2], cited for other purposes, says the crystal "crystallizes in a monoclinic C2/c structure" [C-002], which is centrosymmetric; and [4], a dissertation, could not be read [C-010]. The verdict on the cited structure is therefore Cannot Evaluate, not a finding that the structure is wrong: the dissertation may contain the refinement. But the abstract's "establishing it as an ... non-centrosymmetric semiconductor" is not something this paper's data establish (A-04). The growth method is also stated two ways (flux in the methods, CVT in the results). What would resolve it: the refinement and SHG data for the crystals used, with Cc tested against C2/c.

#### I-5: The concluding claims of significance go beyond the evidence (F-01)

The abstract ends by saying the findings "establish CuScP2S6 as a multi-functional platform for polarization-sensitive non-linear optoelectronics". What is established is a photoconducting crystal and, in one device, a polarization-dependent zero-bias photoresponse of a few nA/W, about a thousand times below the same material's one-photon response under bias. The non-linear and bulk origins that "these findings" refer to are the subjects of I-1 to I-3. What would resolve it: the controls named there, on several devices.

## 4. Minor and cosmetic points

- A-02: phase purity is inferred from Raman and PL; the XRD and EDS results are mentioned but not shown.
- A-08: the 1.75 nm linewidth is called FWHM in the methods and σ in the appendix and Fig. A4; as σ it is a FWHM of 3.5 to 4 nm. No conclusion changes.
- B-02, B-06: emission is taken as the mark of a direct transition and its absence as the mark of an indirect one. Weak emission up to 0.8 eV above the gap, with no substrate spectrum, does not show the first; missing emission 1 eV above the gap is expected in any case.
- B-04: the photocurrent fit was seeded from the other two spectra, so its agreement with them is not independent.
- B-05: the band assignments are matched by eye to a dense band structure; the paper calls them preliminary. The reproduced figure's legend lists Ag.
- B-07 (cosmetic): the text gives reflectance peaks at 1.03 and 1.3 eV; Table I gives 1.30 and 2.03 eV.
- B-08: the sub-gap bands are called defect states in the introduction; the results section allows self-trapped excitons as well.
- B-09: photocurrent "out to at least 5.0 eV" is claimed; the figures end at 4.0 and about 4.6 eV.
- C-03: see I-2.
- D-04: the zero-bias features at 2.65 and 3.21 eV lie 0.06 to 0.19 eV from the transitions they are matched to.
- D-08: the two transition powers in Fig. 3d are where fit segments were joined; no criterion or uncertainty is given.
- E-03: no calculation supports a reversal of the Berry-connection term with photon energy.
- E-06: the cited SHG pattern could not be read; a 180° period is common to every second-order response.
- E-08: the introduction gives the two terms of the shift vector separate physical roles; the cited source says each is gauge-dependent and only their sum is physical [C-007].
- F-02, F-03: "ultrafast" has no time-resolved data behind it, and the paper's own devices show slow trapping; "quantum-geometric optoelectronics" rests on I-3.
- Other slips: "Figure 1d" (no such panel); "DB5" and "DE1 - DE4" (not in Table I); the caption of Fig. A4 swaps panels b and c; electrode spacing is given as 10 µm where the image shows about 35 µm between fingers; Ref. [10] prints a DOI in place of its article number.
- The responsivity at 405 nm is about 3.8 nA/W in the lamp spectrum (Fig. 3a) and between −0.7 and +2.5 nA/W in the laser data (Fig. 3b). The lamp's polarization state is not given.

## 5. Concerns raised at intake

None: this is a standard review. The intake question could not be asked because the run was automated.

## 6. References

All 42 references with a DOI match their records, and none carries a correction or retraction. Thirteen were examined more closely.

- **Support their use:** [38] and [41] (the linear to square-root power dependence in other devices), read in full.
- **Support in part:** [1] (abstract: confirms the computed bulk gap of 2.23 eV; the band structure could not be checked); [40] (abstract: a power-dependence analysis is said to confirm a shift-current origin; the form of the dependence is not given); [2] (full text: supports the trap-state statement, but describes the crystal as C2/c); [5] (full text: gives the shift-vector expression, but not the separate roles the paper assigns to its two terms, and gives a current linear in intensity); [34] (full text: a sign change with a model parameter, not with wavelength); [36] (abstract: current direction depends on frequency in BaTiO3); [37] (full text: reports a polarization-dependent bulk response only after separating a comparable interface contribution).
- **Could not be judged:** [3] (abstract only; it calls CuScP2S6 centrosymmetric, contrary to the use made of it, and names no space group); [4] (dissertation, not reachable); [42] (main text has no power-law statement; supplement not read); [43] (abstract does not mention a power law).

The reference closest to the paper's own experiment, [37], is cited only as a precedent; its method for separating interface from bulk response is the control the paper lacks.

## 7. Methods

- **Lamp photocurrent spectroscopy:** calibration at the sample plane is thorough; how dark current was removed is not described.
- **Femtosecond-laser spectrum:** divided by a power spectrum that varies 70-fold, with no measurement of the power exponent. This is the basis of I-1 and I-2.
- **Zero-bias photocurrent:** clear observations in one device; no measurement separates bulk from contacts (I-3). Lamp-excited currents are below 1 pA with no stated noise level.
- **Polarization measurement:** polarization purity and power control are sound; spot position, crystal axes and the flake's polarized absorption are not reported.
- **Sample and structure:** Raman identifies the thiophosphate framework; the structure is not shown and the growth method is stated two ways (I-4).
- **Fitting and assignments:** the strong features need no fit; the weak components depend on it and carry no uncertainties.
- **Replication and uncertainty:** one device of each kind, single scans, one quoted uncertainty in the whole paper.
- **Consistency:** several mismatches between text, table, captions and appendix, mostly cosmetic; the numbers that can be recomputed do check.
- **Availability:** data on request only; the raw laser-scan current would settle I-1 at once.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding.

1. **The unnormalized photocurrent of the laser scan plotted against wavelength beside the laser power, with a dark trace** (I-1, I-2). If the current is flat where the power dips, the peaks are an artefact.
2. **One laser scan at constant power**, or current against power on logarithmic axes at fixed wavelengths including 945, 1013 and 1040 nm (I-1, I-2). A quadratic dependence would establish two-photon absorption; a peak that survives constant power would be real.
3. **A thickness series or a scanning photocurrent map of the vertical device**, at 405 nm for both polarizations and at photon energies either side of 3.41 eV (I-3).
4. **A device with matched contacts, or with the flake turned over**, and a second and third device of each kind (I-3, D-01).
5. **The diffraction refinement and SHG data for the crystals used**, testing Cc against C2/c (I-4).
6. **Polarized absorption of the flake and the crystal axes relative to θ = 0°** (E-05).
7. **A substrate PL spectrum, fit uncertainties, and all linear spectra at one temperature** (B-02 to B-06).
8. **A time-resolved photocurrent measurement**, if "ultrafast" is to be kept (F-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: an optoelectronically active non-centrosymmetric semiconductor | established in part (photoconduction yes; non-centrosymmetry not shown) |
| B-01: a band gap of 2.35 eV | established (to about ± 0.1 eV) |
| B-03: several higher-energy interband transitions | established |
| C-01: one-photon-absorption photocurrent | established |
| C-02: two-photon-absorption photocurrent | established in part (a sub-gap photocurrent is shown; its two-photon origin is not) |
| C-05: sub-gap multiphoton excitonic transitions | not established |
| D-01: zero-bias photocurrent in vertical devices | established (one device) |
| D-02: polarity depends on photon energy | established (one device) |
| D-06: polarity depends on polarization orientation | established (one device, one wavelength) |
| D-07: linear to square-root power dependence | established (exponent not fitted) |
| E-01: consistent with a shift-current origin of a bulk photovoltaic effect | established in part (not excluded; not distinguished from contact photocurrents) |
| F-01: a multi-functional platform for polarization-sensitive non-linear optoelectronics | established in part (a polarization-dependent photoresponse in one device) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thiophosphates as candidates for non-linear optics | 1 | Supported | none | Medium |
| A-02 | Raman and PL confirm phase-pure flakes | 1 | Partially Supported | Minor | Medium |
| A-03 | Reported inversion-symmetry breaking, space group Cc | 2 | Cannot Evaluate | Major | Medium |
| A-04 | An optoelectronically active non-centrosymmetric semiconductor | 2 | Partially Supported | Major | Medium |
| A-05 | Lateral I-V consistent with Schottky contacts and trapping | 1 | Supported | none | Medium |
| A-06 | Asymmetric Schottky junctions in the vertical device | 1 | Supported | none | High |
| A-07 | Polarization extinction ratio of 9000:1 | 1 | Supported | none | High |
| A-08 | Monochromator linewidth below 1.75 nm FWHM | 1 | Contradicted | Minor | High |
| B-01 | A band gap of 2.35 eV | 2 | Supported | none | Medium |
| B-02 | PL shows the transitions are direct | 2 | Unsupported | Minor | Medium |
| B-03 | Several higher-energy interband transitions | 2 | Supported | none | Medium |
| B-04 | Close agreement of fitted peaks across the three spectra | 1 | Partially Supported | Minor | Medium |
| B-05 | Assignment of the transitions to calculated bands | 2 | Unsupported | Minor | Medium |
| B-06 | No PL, hence indirect | 1 | Unsupported | Minor | Medium |
| B-07 | Sub-gap PL bands and their reflectance counterparts | 1 | Partially Supported | Cosmetic | High |
| B-08 | Two emissive deep-level defect states | 1 | Partially Supported | Minor | Medium |
| B-09 | Photocurrent out to at least 5.0 eV | 1 | Partially Supported | Minor | High |
| B-10 | Agreement with the computed electronic structure | 1 | Supported | none | Medium |
| C-01 | One-photon photocurrent | 1 | Supported | none | High |
| C-02 | Two-photon-absorption-induced photocurrent | 2 | Partially Supported | Major | Medium |
| C-03 | A secondary two-photon edge near 3.0 eV | 2 | Unsupported | Minor | Medium |
| C-04 | Three narrow features at 1.15, 1.23 and 1.31 eV | 1 | Supported | none | High |
| C-05 | Sub-gap multiphoton excitonic transitions | 2 | Unsupported | Critical | Medium |
| C-06 | A slope of 85.4 ± 2.2 meV | 1 | Supported | none | High |
| C-07 | The spacing is the energy of the phonon modes involved | 2 | Contradicted | Major | Medium |
| D-01 | A zero-bias photocurrent in the vertical device | 1 | Supported | none | Medium |
| D-02 | The photocurrent changes sign at 3.41 eV | 2 | Supported | none | Medium |
| D-03 | Peak responsivities of 6.6 and −5.7 nA/W | 1 | Supported | none | High |
| D-04 | The spectral features match DB2 and IB1 | 1 | Unsupported | Minor | Medium |
| D-05 | A sinusoidal dependence on polarization with a 180° period | 1 | Supported | none | Medium |
| D-06 | Polarity set by the polarization orientation | 2 | Supported | none | Medium |
| D-07 | A change from linear to square-root power dependence | 2 | Supported | none | Medium |
| D-08 | An earlier transition for θ = 0° | 1 | Partially Supported | Minor | Medium |
| E-01 | Sign changes and power law are consistent with a shift-current origin | 3 | Partially Supported | Major | Medium |
| E-02 | Solid evidence for a polarization-sensitive BPVE | 3 | Unsupported | Major | Medium |
| E-03 | The spectral sign change reflects a reversal of ∆χcv | 2 | Unsupported | Minor | Medium |
| E-04 | The comparable magnitudes are hard to explain by the Schottky contacts | 2 | Unsupported | Major | Medium |
| E-05 | The polarization sign change reflects a tunable shift-vector component | 2 | Unsupported | Major | Medium |
| E-06 | The 180° period mirrors the two-fold symmetry of reported SHG | 1 | Cannot Evaluate | Minor | Low |
| E-07 | The same power-law transition occurs in other BPVE materials | 1 | Supported | none | Medium |
| E-08 | Separate roles for the two terms of the shift vector | 2 | Unsupported | Minor | Medium |
| F-01 | A multi-functional platform for polarization-sensitive non-linear optoelectronics | 2 | Partially Supported | Major | Medium |
| F-02 | A candidate for ultrafast two-photon and polarization-sensitive photodetection | 2 | Unsupported | Minor | Medium |
| F-03 | From a passive material to a platform for quantum-geometric optoelectronics | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. P. Siebenaller, M. Y. Noor, A. Fisher, C. Kuz, M. A. Susner, E. Chowdhury, Second Harmonic Generation in Bulk AgScP2S6 and CuScP2S6 Metal Thiophosphates, CLEO 2024, paper JTh2A.1 (2024) | abstract | confirmed |
| C-002 | A. Ghosh, D. Sen, S. Ray, R. T. Nair, A. Rasyotra, R. Gusmao, Z. Sofer, S. Das, Light-induced giant random telegraph noise in CuScP2S6/MoS2 heterostructures and their use in noise resilience image inference, Nature Communications 17, 5297 (2026) | full_text | confirmed |
| C-003 | F. M. Oliveira, J. Paštika, I. Plutnarová, V. Mazánek, K. Strutyński, M. Melle-Franco, Z. Sofer, R. Gusmão, 2D layered bimetallic phosphorous trisulfides MIMIIIP2S6 (MI = Cu, Ag; MIII = Sc, V, Cr, In) for electrochemical energy conversion, Small Methods 7, 2201358 (2023) | abstract | confirmed |
| C-004 | A. Abdelsamie, L. You, L. Wang, S. Li, M. Gu, J. Wang, Crossover between Bulk and Interface Photovoltaic Mechanisms in a Ferroelectric Vertical Heterostructure, Physical Review Applied 17, 024047 (2022) | full_text | confirmed |
| C-005 | Z. Liang, X. Zhou, L. Zhang, X.-L. Yu, Y. Lv, X. Song, Y. Zhou, H. Wang, S. Wang, T. Wang, P. P. Shum, Q. He, Y. Liu, C. Zhu, L. Wang, X. Chen, Strong bulk photovoltaic effect in engineered edge-embedded van der Waals structures, Nature Communications 14, 4230 (2023) | full_text | confirmed |
| C-006 | Y. Zhou, X. Zhou, X.-L. Yu, Z. Liang, X. Zhao, T. Wang, J. Miao, X. Chen, Giant intrinsic photovoltaic effect in one-dimensional van der Waals grain boundaries, Nature Communications 15, 501 (2024) | full_text | confirmed |
| C-007 | L. Z. Tan, F. Zheng, S. M. Young, F. Wang, S. Liu, A. M. Rappe, Shift current bulk photovoltaic effect in polar materials—hybrid and oxide perovskites and beyond, npj Computational Materials 2, 16026 (2016) | full_text | confirmed |
| C-008 | C. Wang, A. Ali, J. Wu, W. Huang, H. Lu, K. J. Karki, Effects of impurity band on multiphoton photocurrent from InGaN and GaN photodetectors, arXiv:2310.17991 (2023) | abstract | confirmed |
| C-009 | S. M. Young, A. M. Rappe, First Principles Calculation of the Shift Current Photovoltaic Effect in Ferroelectrics, Physical Review Letters 109, 116601 (2012) | abstract | confirmed |
| C-010 | R. P. Siebenaller, Nonlinear Optical Properties in a Few Novel Layered Metal Thiophosphates: A Foundation for Synthesis and Nonlinear Optical Material Design, PhD dissertation, The Ohio State University (2025) | none | unverified |
| C-011 | Y. Zhang, R. Taniguchi, S. Masubuchi, R. Moriya, K. Watanabe, T. Taniguchi, T. Sasagawa, T. Machida, Switchable out-of-plane shift current in ferroelectric two-dimensional material CuInP2S6, Applied Physics Letters 120, 013103 (2022) | abstract | confirmed |
| C-012 | S. Qiao, J. Liu, C. Yao, N. Yang, F. Zheng, W. Meng, Y. Wan, P. C. Y. Chow, D.-K. Ki, L. Zhang, Y. Shi, L.-J. Li, Boosting bulk photovoltaic effect in transition metal dichalcogenide by edge semimetal contact, Light: Science & Applications 14, 22 (2025) | full_text | confirmed |
| C-013 | A. M. Cook, B. M. Fregoso, F. de Juan, S. Coh, J. E. Moore, Design principles for shift current photovoltaics, Nature Communications 8, 14176 (2017) | full_text | confirmed |
| C-014 | A. Mushtaq, M. Y. Noor, R. Siebenaller, E. DeAngelis, A. Fisher, L. Clink, J. Twardowski, G. K. Salman, R. C. Myers, E. Rowe, B. S. Conner, M. A. Susner, E. Chowdhury, AgScP2S6 van der Waals Layered Crystal: A Material with a Unique Combination of Extreme Nonlinear Optical Properties, The Journal of Physical Chemistry Letters 14, 3527 (2023) | abstract | confirmed |
| C-015 | Y. Yan, J. Tu, J. Liu, J. Wang, X. Yan, J. Tian, Z. Liu, Self-Trapped Excitons and Nonlinear Dielectric Modulation in Van Der Waals Ferroelectric CuInP2S6, Advanced Functional Materials 36, e28961 (2026) | abstract | confirmed |
| C-016 | X. Zhou, Y. Liu, C. He, S. Yang, S. Liu, Q. Xia, M. Zhong, Cd Doping Induced Giant Bulk Photovoltaic Effect in Noncentrosymmetric InSe via Shift Current Mechanism, Advanced Functional Materials 36, e76098 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- **Sources not reached.** The publisher sites for the paper's Refs. [1] (Wiley), [3] (Optica) and the repository for [4] (OhioLINK) could not be reached from the review environment. [1] and [3] were read as abstracts from Semantic Scholar and Crossref; [4] was not read at all. The structural question (I-4) therefore ends in Cannot Evaluate, not in a finding.
- **Abstract-level reading.** [15], [18], [36], [40], [43] and the benchmark arXiv:2310.17991 were read as abstracts only. The supplements of [2] and [42] were not read.
- **References not opened.** [6]-[14], [16], [17], [19]-[33], [35], [39] and [44] were checked as records only. The quotation attributed to [11] in the paper's introduction was not checked against its source.
- **Values read from figures.** The findings in I-1 and I-2 rest on values digitized from Fig. 2a and Fig. A5, with the reading uncertainties stated; the digitization was repeated independently during verification and agreed. The raw data are not public. It is assumed, as Sec. II E says, that Fig. A5 is the spectrum used for the normalization and that the laser power was not otherwise held constant.
- **Estimates.** The size estimates in I-3 are order-of-magnitude calculations by the reviewer with an assumed shift vector of 0.1 nm and an absorbed fraction of 0.1 to 1. The contact mechanism described in I-3 is offered as an untested alternative, not as a demonstrated explanation; no outside source was opened for it beyond [37]. That recombination makes a junction photocurrent sub-linear is the reviewer's reasoning, not a cited result, and the paper's Refs. [38], [40] and [41] treat the power dependence as evidence for a shift current.
- **Not evaluated.** The band-structure figure reproduced from [1] (its legend lists Ag) could not be compared with its source. The Raman comparison with [1] and [2] could not be made.
- **No human has checked this review.**
