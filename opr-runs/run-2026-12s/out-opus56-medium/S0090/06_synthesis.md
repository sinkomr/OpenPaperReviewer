# Review of "Nonlinear Photocurrent Spectroscopy and Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6"

| | |
|---|---|
| Paper | arXiv:2609.16577v1 (15 Sep 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports photocurrent in the layered crystal CuScP2S6 under one-photon, sub-gap pulsed and zero-bias conditions. It concludes that the material has a 2.35 eV gap, sub-gap excitonic two-photon resonances and a shift current that light polarization can reverse. The above-gap photocurrent and the zero-bias current that changes sign with photon energy and polarization are well shown. The excitonic resonances do not stand. The three strong peaks fall at or beside the three minima of the laser power used to normalise the data, and the current recovered from the paper's own figures has no peaks there. The other nonlinear claims survive only in weaker form: the two-photon origin has no power dependence behind it, and the shift-current origin is not separated from the opposed Schottky junctions the device contains.

**In plain language.** The authors shone light of many colours on a thin crystal and measured the small currents it produced. To compare colours fairly they divided each current by the laser's power, but the laser is very weak at three particular colours, and dividing a small constant background by a very small number makes a false peak. Those false peaks were read as a new effect in the crystal. The paper also finds a current that flows without a battery and reverses when the light's polarization is turned. That effect is real, but the electrical contacts could cause it as well as the crystal itself.

## 2. What the paper establishes

- CuScP2S6 flakes give a clear one-photon photocurrent above about 2.3 eV, rising to about 3.5 uA/W at 4 eV (B-01).
- The lowest strong optical feature is at 2.33 to 2.38 eV, close to the computed 2.23 eV gap (E-03), and two further features lie near 3.4 and 3.7 eV (B-04). Strong emission at 1.3 and 2.0 eV is reasonably assigned to defects or self-trapped excitons (B-08).
- A vertical graphite device gives a zero-bias current that changes sign at 3.41 eV (D-02) and follows a two-fold sinusoid with polarization at 405 nm (D-05). Currents of opposite sign that grow from zero with power rule out a fixed offset (D-01).
- The plotted two-photon responsivity does have maxima where stated (C-03); the problem is what they mean.
- The light sources are calibrated and their spectra are shown in full (A-08, methods Topic 4). This is what allows the two-photon data to be checked.
- Linear to square-root power dependence is reported in the cited work on other materials (D-10).

## 3. Main problems

### 3.1 Critical

#### I-1: The "excitonic" two-photon peaks are normalisation features (C-04, C-05)

Fig. 2a (p. 5) plots current divided by laser power. Fig. A5 (p. 11) gives that power.

| Peak in Fig. 2a | Nearest power minimum in Fig. A5 | Power there | Recovered current at the peak |
|---|---|---|---|
| 1: 1.155 eV | 1.156 eV (1072 nm) | 0.44 mW | 0.95 pA |
| 2: 1.228 eV | 1.229 eV (1009 nm) | 0.87 mW | 0.67 pA |
| 3: 1.312 eV | 1.323 eV (937 nm) | 2.2 mW | 1.6 pA |

The first two peaks match their minima within reading error; the third lies 11 meV from its minimum, on the low-power shoulder beside it. Between the peaks, where the power is highest, the recovered current is larger (1.7 and 2.4 pA), not smaller. One constant current of about 0.8 pA divided by the measured power, plus a constant responsivity, explains 94% of the variance below 1.345 eV. The peak heights fall as the minimum power rises, and the noise grows at each peak. A real two-photon resonance would raise the current itself. The dark current of the same device is about 70 pA at 3 V and swings by tens of pA (Fig. 1b, p. 3), so a 1 pA residual is easy to explain.

Two related statements fall with this one:

- The 85 meV phonon (C-05): in a two-photon process the final-state spacing is twice the photon-energy spacing, 171 meV (1378 cm-1). The highest Raman mode in Fig. A1 is near 620 cm-1.
- The 50 meV exciton binding energy (C-06, Minor): it rests on peak 1 and on a gap value whose own spread is 50 meV. The paper offers it only as a possible explanation and does not conclude from it.

Four of the five peaks also have total energies above the quoted gap, so "sub-band gap" fits them only as a description of the photon energy. The body says the origin of the peaks is not determined (p. 5), but the abstract and conclusions present them as excitonic.

To resolve: show raw light-on and light-off current against wavelength, or repeat the scan at constant power.

### 3.2 Major

#### I-2: Shift current is not separated from contact photocurrent (D-03, D-04, D-06, D-07, D-08, D-09)

The vertical device has a Schottky junction at each graphite contact, and Fig. 1c draws their currents in opposite directions. The conclusions call the contacts "back-to-back Schottky contacts" (p. 7). Each piece of evidence offered for a bulk shift current can also come from those junctions.

- Sign change with photon energy (D-03, D-04). The sign change is compatible with a shift current, but two opposed junctions can also reverse the net current when the absorption moves between them [C-006]. The reversal at 3.41 eV is where the absorption rises steeply. This can give peaks of similar size and opposite sign, so they do not count against it. The current is about 8e-9 electrons per photon at 405 nm, so a very small imbalance is enough.
- Polarization (D-06). Ref. [37], which the paper cites, shows that bulk and interface effects both give a sinusoid, 90 degrees apart in phase, and used measured absorption anisotropy to separate them [C-005]. That measurement is missing here, so the shift vector cannot be inferred.
- Power law (D-07). Over the regions of Fig. 3d labelled square-root, the log-log slope is about 0.7 for both polarizations. Only the top quarter of the range is compatible with 0.5 (0.46 ± 0.07 and 0.42 ± 0.14), and the curves are still bending there. Sublinearity is a sign of recombination and is not specific to shift current.

What stands is a polarization-sensitive zero-bias photocurrent that is compatible with a bulk effect. The title and "solid evidence" (p. 6) go further. To resolve: reversed illumination, a thickness series, polarized absorption, and a calculated shift-current spectrum.

#### I-3: The non-centrosymmetric structure is assumed, and cited sources disagree (A-04, A-05)

A bulk shift current needs a crystal without inversion symmetry. The abstract says the photocurrents establish this, but one- and two-photon absorption occur in centrosymmetric crystals too. The paper cites refs. [3] and [4] for space group Cc. The abstract of ref. [3] says "centrosymmetric CuScP2S6" [C-001], and ref. [2] reports C2/c, which is centrosymmetric [C-002]. Ref. [4], a dissertation, could not be opened and may hold the Cc refinement. To resolve: show the refinement for these crystals against C2/c.

#### I-4: Two-photon origin of the sub-gap photocurrent is not tested (C-01)

Above about 1.35 eV there is a real sub-gap photocurrent, up to about 25 pA. No power dependence is shown, though a quadratic law is the standard test [C-011]. The paper reports defect states below the gap. The one-photon spectrum has a noise level of roughly 20 to 50 nA/W there, ten times the two-photon signal, so linear defect absorption is not excluded.

#### I-5: The 2.35 eV band gap lacks an uncertainty and a direct test (B-02)

The value averages fitted peak centres, one of them taken at 150 K, with no edge analysis or uncertainty. It agrees with the computed gap and with the 2.2 to 2.3 eV quoted in ref. [2] [C-002]. A later study of crystals made by the same flux recipe finds a direct gap of about 2.7 eV by Tauc analysis [C-004]. The 2.35 eV feature is real; whether it is the direct gap is open.

#### I-6: The claim to establish a platform goes beyond the data (E-01)

One device of each kind is shown, with responsivities of a few nA/W. The nonlinear mechanisms named are the ones in I-1, I-2 and I-4.

## 4. Minor and cosmetic points

- Response "all the way down to" 1.15 eV is overstated: a current that follows the laser power is seen to about 1.19 eV, and at 1.15 eV the signal cannot be told from the constant offset (C-02).
- The 50 meV exciton binding energy has no independent basis (C-06; see I-1).
- Crystals are described as flux-grown in the Methods and as CVT-grown in the Results (A-03).
- XRD and EDS results are mentioned but not shown (A-01, A-02).
- Broken inversion symmetry does not explain strong two-photon absorption, which is third order (A-06).
- The 1.75 nm linewidth is a standard deviation; the FWHM reaches about 4 nm. The caption of Fig. A4 swaps panels b and c (A-07).
- The PR fit starts from the PL and reflectance energies, so the agreement is partly built in. The PL peak at 3.11 eV sits at the pump's second harmonic (B-03).
- Direct and indirect labels rest only on whether PL is seen (B-05, B-06). The paper calls them preliminary.
- Response to 5.0 eV is stated, but plots end at 4.63 eV (B-09).
- DB5 is not in Table I, and the matches between peaks and transitions are misnumbered (C-07).
- The SHG symmetry comparison has no data shown (D-11).
- Suitability for ultrafast detection is stated without a speed measurement, and slow traps are reported (E-02).
- Sub-gap reflectance energies in the text (1.03 and 1.3 eV) do not match Table I (B-07, cosmetic).

## 5. Concerns raised at intake

None; this is a standard review.

## 6. References

- Ref. [3] supports the SHG signal but calls the crystal centrosymmetric. Ref. [4] could not be read.
- Ref. [37] supports a polarization-dependent bulk effect and also shows that interfaces give the same dependence.
- Refs. [2], [36], [38] and [41] (full text) and [1] and [40] (abstract) support their use.
- Of the paper's 44 references, 41 records were confirmed by identifier; [4], [12] and [35] were not.

## 7. Methods

Source calibration is thorough and openly reported. The gaps are the missing dark-current description and power series in the two-photon work, the missing tests between bulk and interface in the vertical device, fits without residuals or uncertainties, and no structure data or device count.

## 8. What would settle the open questions

1. Raw light-on and light-off current for Fig. 2a, or a scan at constant power. **This alone resolves the Critical finding (C-04).**
2. Two-photon current against power at two or three wavelengths, on log axes (C-01).
3. The zero-bias spectrum with light entering from the other side, and for several thicknesses (D-04, D-08).
4. Polarized absorption at 405 nm on the same flake (D-06).
5. The crystal-structure refinement compared with C2/c (A-04, A-05).
6. A calculated shift-current spectrum for the Cc structure (D-03, D-08).
7. Fig. 3d over at least two more decades of power (D-07).
8. Temperature-matched absorption-edge analysis (B-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: active non-centrosymmetric semiconductor | established in part |
| B-01: one-photon photocurrent | established |
| B-02: band gap of 2.35 eV | established in part |
| B-04: higher interband transitions | established |
| C-01: two-photon photocurrent | established in part |
| C-04: sub-gap multiphoton excitonic transitions | contradicted |
| D-01: zero-bias photocurrent with switchable sign | established |
| D-08: consistent with a shift-current origin | established in part |
| D-09: solid evidence for BPVE | established in part |
| E-01: multi-functional platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Raman and PL identify the flakes | 1 | Partially Supported | Minor | Medium |
| A-02 | Stoichiometric composition | 1 | Cannot Evaluate | Minor | High |
| A-03 | Crystal growth route | 1 | Contradicted | Minor | High |
| A-04 | Inversion symmetry breaking (Cc) | 2 | Partially Supported | Major | Medium |
| A-05 | Active non-centrosymmetric semiconductor | 2 | Partially Supported | Major | High |
| A-06 | Strong 2PA explained by broken inversion | 2 | Unsupported | Minor | High |
| A-07 | Monochromator linewidth | 1 | Contradicted | Minor | High |
| A-08 | Polarization extinction ratio | 1 | Supported | none | High |
| B-01 | One-photon photocurrent | 1 | Supported | none | High |
| B-02 | Band gap of 2.35 eV | 2 | Partially Supported | Major | Medium |
| B-03 | Four transitions common to three spectra | 2 | Partially Supported | Minor | Medium |
| B-04 | Higher interband transitions | 2 | Supported | none | Medium |
| B-05 | PL implies direct transitions | 2 | Unsupported | Minor | Medium |
| B-06 | No PL implies indirect transitions | 2 | Unsupported | Minor | High |
| B-07 | Sub-gap reflectance energies | 1 | Contradicted | Cosmetic | High |
| B-08 | Sub-gap emission from traps | 1 | Supported | none | Medium |
| B-09 | Response out to 5.0 eV | 2 | Unsupported | Minor | High |
| C-01 | Two-photon photocurrent | 2 | Partially Supported | Major | High |
| C-02 | Response down to 1.15 eV | 2 | Partially Supported | Minor | High |
| C-03 | Three narrow features in the plotted spectrum | 1 | Supported | none | High |
| C-04 | Sub-gap multiphoton excitonic transitions | 3 | Contradicted | Critical | High |
| C-05 | 85 meV phonon energy | 2 | Contradicted | Major | High |
| C-06 | Exciton with 50 meV binding energy | 2 | Unsupported | Minor | High |
| C-07 | Peaks match direct transitions | 1 | Contradicted | Minor | High |
| D-01 | Zero-bias photocurrent with switchable sign | 2 | Supported | none | High |
| D-02 | Sign change at 3.41 eV | 1 | Supported | none | High |
| D-03 | Sign change from Berry connection | 3 | Partially Supported | Major | High |
| D-04 | Contacts cannot explain the sign change | 2 | Unsupported | Major | High |
| D-05 | 180-degree sinusoid | 1 | Supported | none | High |
| D-06 | Polarization dependence means larger shift vector | 3 | Unsupported | Major | High |
| D-07 | Linear to square-root transition | 2 | Partially Supported | Major | High |
| D-08 | Consistent with a shift-current origin | 3 | Partially Supported | Major | High |
| D-09 | Solid evidence for BPVE | 3 | Partially Supported | Major | High |
| D-10 | Same transition in other BPVE materials | 1 | Supported | none | High |
| D-11 | Same symmetry as earlier SHG | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Multi-functional platform | 2 | Partially Supported | Major | Medium |
| E-02 | Candidate for ultrafast detection | 2 | Unsupported | Minor | High |
| E-03 | Agreement with computed bands | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. P. Siebenaller et al., Second Harmonic Generation in Bulk AgScP2S6 and CuScP2S6 Metal Thiophosphates, CLEO 2024, JTh2A.1 (2024) | abstract | confirmed |
| C-002 | A. Ghosh et al., Light-induced giant random telegraph noise in CuScP2S6/MoS2 heterostructures and their use in noise resilience image inference, Nature Communications 17, 5297 (2026) | full_text | confirmed |
| C-003 | F. M. Oliveira et al., 2D Layered Bimetallic Phosphorous Trisulfides MIMIIIP2S6 (MI = Cu, Ag; MIII = Sc, V, Cr, In) for Electrochemical Energy Conversion, Small Methods 7, 2201358 (2023) | abstract | confirmed |
| C-004 | R. Rao, R. P. Siebenaller, M. A. Susner, Photoluminescence from quaternary layered metal chalcophosphates under deep UV excitation, arXiv:2612.00303 (2026) | full_text | confirmed |
| C-005 | A. Abdelsamie et al., Crossover between Bulk and Interface Photovoltaic Mechanisms in a Ferroelectric Vertical Heterostructure, Physical Review Applied 17, 024047 (2022) | full_text | confirmed |
| C-006 | Zhang, Zhai, Wang, Self-Powered Wavelength-Dependent Dual-Polarity Response Photodetector Based on CdS@PEDOT:PSS@Au Sandwich-Structured Core-Shell Nanorod Arrays, ACS Applied Materials & Interfaces 15, 45970 (2023) | abstract | confirmed |
| C-007 | Z. Liang et al., Strong bulk photovoltaic effect in engineered edge-embedded van der Waals structures, Nature Communications 14, 4230 (2023) | full_text | confirmed |
| C-008 | Y. Zhang et al., Switchable out-of-plane shift current in ferroelectric two-dimensional material CuInP2S6, Applied Physics Letters 120, 013103 (2022) | abstract | confirmed |
| C-009 | Y. Li et al., Enhanced bulk photovoltaic effect in two-dimensional ferroelectric CuInP2S6, Nature Communications 12, 5896 (2021) | full_text | confirmed |
| C-010 | Bai et al., Anomalous Photocurrent Reversal for the Same Polarization Direction in van der Waals Ferroelectric CuInP2S6, PRX Energy 3, 023004 (2024) | abstract | confirmed |
| C-011 | M. Piccardo et al., Mid infrared two-photon absorption in a room-temperature extended-wavelength InGaAs photodetector, arXiv:1712.03580 (2017) | full_text | confirmed |
| C-012 | Y. Zhou et al., Giant intrinsic photovoltaic effect in one-dimensional van der Waals grain boundaries, Nature Communications 15, 501 (2024) | full_text | confirmed |
| C-013 | S. M. Young, A. M. Rappe, First Principles Calculation of the Shift Current Photovoltaic Effect in Ferroelectrics, Physical Review Letters 109, 116601 (2012) | full_text | confirmed |
| C-014 | R. P. Siebenaller, Nonlinear Optical Properties in a Few Novel Layered Metal Thiophosphates, PhD dissertation, The Ohio State University (2025) | none | unverified |
| C-016 | F. Zhou, W. Ji, Two-photon absorption and subband photodetection in monolayer MoS2, Optics Letters 42, 3113 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 1 to 3 and A4 to A5 were read from the embedded images. The recovered currents carry roughly 10 to 20% reading error, more where the trace is noisy. The raw data were not available.
- The dissertation cited as ref. [4] could not be opened (C-014). It may settle the space group. Statements A-04 and D-11 are affected.
- Refs. [1], [3] and [40], and outside sources C-006, C-010 and C-016, were read as abstracts only.
- C-004 was posted after the paper; the paper could not have taken it into account.
- The data are available from the authors on request only and were not requested.
