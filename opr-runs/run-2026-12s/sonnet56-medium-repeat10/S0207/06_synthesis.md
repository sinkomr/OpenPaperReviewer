# Review of "Detecting a large magneto-optical shift in Py/NiO bilayers"

| | |
|---|---|
| Paper | arXiv:2609.27106v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a field of about 5 kOe shifts an optical response of a Py(20 nm)/NiO(200 nm) bilayer by about 400 nm, and concludes that the field controls antiferromagnetic magnon energies. The growth and the exchange bias are reasonably shown. The central result is not established. The 400 nm figure is the difference between the reciprocals of two Raman shifts (1326 and 1400 cm^-1); with 532 nm excitation the corresponding change in scattered wavelength would be about 2.4 nm. The separate 4-12 µm "reflection" spectra cannot be reflected light from the 532 nm laser described, and their origin is not stated. The remaining evidence, one pair of Raman spectra without repeat or control, shows a 74 cm^-1 difference that is far larger than 0.5 T is known to produce in NiO. The energies printed as 10^7 eV do not follow from the stated inputs.

**In plain language.** The authors say a small magnet changes the colour of light from a thin magnetic film by a large amount. The "large amount" comes from converting units in a way that does not describe any real light. The one set of data that could support a smaller effect has not been repeated or checked against a sample that should show nothing.

## 2. What the paper establishes

- The sample was grown in a 300 Oe field (A-01); XRD shows polycrystalline NiO with some (111) preference (A-02); Ni and O are present (A-03).
- The Py/NiO hysteresis loop is shifted by about 50 Oe relative to a centred Py loop, consistent with antiferromagnetic NiO at the interface (A-05).
- NiO has two zone-centre magnon branches split at zero field (B-01), and Py-generated spin current would not cross 200 nm by diffusion (B-03).
- A broad band near 1400 cm^-1 is reasonably assigned to two-magnon scattering (D-03).
- The two plotted Raman spectra differ by about 74 cm^-1 in that band (D-06), while the other bands coincide (D-08). This is a statement about these two curves, not about the cause.

## 3. Main problems

### 3.1 Critical

#### I-1: The 400 nm wavelength shift is not an optical wavelength shift (C-02, C-03, C-04, D-07)

Page 9 equates 74 cm^-1 with 400 nm. 1/(1326 cm^-1) - 1/(1400 cm^-1) = 399 nm, which is not the change in wavelength of any light. At 532 nm excitation the Stokes wavelengths are 574.8 and 572.4 nm, a 2.4 nm change toward shorter wavelength (the Raman excitation is not stated; other visible or 785 nm lasers give under about 6 nm). Fig. 3(a) shows spectra from 4 to 12 µm with a 532 nm source (p. 4, Fig. 3 caption) and a "mid-infrared photodiode"; reflected 532 nm light stays at 532 nm. The maxima, 7.14 and 7.54-7.56 µm, equal 1e4/1400 and 1e4/1326. Fig. 3(a) is not simply Fig. 4(b) replotted (no peak near 10 µm, where the 1000 cm^-1 band would fall), so what it shows is unknown. Fig. 3(b) gives positions every 0.25 kOe with a scatter of a few nm on peaks about 1 µm wide, with no procedure or uncertainty. Resolution: raw spectrometer files, instrument, source, detector, axis conversion and peak-position method; otherwise report the shift in cm^-1 or meV only.

#### I-2: Field control of the magnon energy is not demonstrated (D-05, E-05, E-06, E-07)

Fig. 4(b) is one spectrum at 0 and one at 5 kOe (text: 5.2 kOe). There is no repeat, reversal, field order, temperature check or sample without Py. The size needs strong evidence: the Zeeman energy at 0.5 T is about 0.47 cm^-1 per magnon, cancels to first order for a two-magnon pair, and is about 160 times smaller than the reported 74 cm^-1; a 7 T field is reported to move NiO Raman magnon frequencies by less than about 3 cm^-1 [C-004, citing C-005, which concerns zone-centre modes, not the two-magnon band]. The observation is therefore unexplained rather than impossible. Heating moves the same band down and affects the 2LO phonon much less [C-004], a hypothesis the paper does not test. The claims of strong coupling and of a platform depend on this. Resolution: repeated, reversible, randomized field cycles with thermometry, on Py/NiO, NiO without Py, and a non-magnetic reference. The effect would be falsified if the band did not return on removing the field, or moved equally in the reference, or tracked laser power.

#### I-3: The energy values are wrong (E-01, E-03)

The abstract states a magneto-optical energy of order 10^7 eV (10 MeV). The formula with the paper's own inputs gives 3.0e-7 eV; the two printed results (1.1 and 1.6 x 10^7 eV) disagree with each other; γ is given in MHz/kOe where 2.8 GHz/kOe applies (E-02). The zero-field splitting from Fig. 2(b), 0.93 THz, is 3.8 meV, not 2.6 x 10^7 eV. NiO magnon energies reach about 117 meV [C-006]. A dropped minus sign would not reconcile the numbers. Resolution: derive the expression and recompute from the measured Raman shift (9.2 meV).

#### I-4: The origin and mechanism of the effect (E-04, E-08, C-05, D-09, B-06, E-09, E-10)

The paper attributes the effect to intrinsic NiO magnons and a magnon current. No current is detected or modelled. The attenuation argument (B-03) excludes Py spin current but does not show that the field effect arises in NiO: no sample without Py or with another thickness was measured. A monotonic trend does not exclude thermal effects (C-05). Selectivity of the two-magnon band (D-09) does not identify a magneto-optical cause. The zero-field gap is a zone-centre property whereas the measured band involves zone-boundary magnons (E-09), and no relation between shift and coupling strength is derived (E-10). Resolution: the controls of I-2 and a model.

### 3.2 Major

No further Major issues beyond those grouped above (C-05, D-09, B-06, E-09 and E-10 are Major and appear under I-4).

## 4. Minor and cosmetic points

- A-04: EDS detects well below 0.1 mass fraction [C-007]; the 10 % limit is wrong.
- A-06: texture is moderate, not strong.
- B-02: Ref. [32] (CuMnAs) does not give a NiO decay length; Ref. [25] reports about 9-11 nm [C-015].
- B-04: the zero-field splitting from the paper's own Fig. 2(b) is about 3.8 meV, not 2.6 x 10^7 eV.
- B-05: Ref. [44] is a theoretical spin Hall oscillator, not a demonstration via magneto-optics.
- C-01: heating at 5 mW is not assessed.
- C-06: cited works do not describe the stated plasmonic crystals.
- C-07: the magnetoplasmonic analogy, worded as a suggestion (p. 6), has no plasmonic element in this stack.
- D-01: the two-phonon (and two-magnon) Raman positions sit about 90-100 cm^-1 below bulk values [C-004]; check calibration.
- D-02: 1400 cm^-1 is not the most intense band in Fig. 4(a).
- D-04: no one- or four-magnon band is identified.
- D-10: no Raman data above 5 kOe are shown.
- E-02: γ units.
- Field stated as 5 and 5.2 kOe for Fig. 4(b); "1F" and "1P" labels differ; reference list lacks [3] and [4] and repeats five papers; Fig. 3 caption has "(a) (a)".

## 6. References

[32] does not support the NiO statements attached to it; [44] is theory with a different mechanism; [43] is about Fe3O4/PANI; [54] and [55] concern CrBr3 tunnelling and graphene/WS2; the record at the cited volume and page for [53] is a Co-Cu nanowire study; [46]-[48] do not concern the plasmonic crystals described. [25], [35] and [52] support their use; [39] and [51] support in part. [22], [49] and [50] could not be judged from abstracts.

## 7. Methods

Sample growth with XRD, EDS and a MOKE reference loop is a sound basic characterization. The reflection measurement is not interpretable as described; the Raman experiment has a useful internal reference (unchanged phonons) but no replication, controls, thermometry, calibration or stated excitation; the quantitative analysis does not compute; raw data are only "on reasonable request".

## 8. What would settle the open questions

1. Raw spectra and instrument details for Figs. 3 and 4, with the axis conversions (smallest set for I-1, with item 3).
2. Repeated, reversed, randomized field cycles with thermometry, plus NiO without Py and a non-magnetic reference (smallest set for I-2 and I-4).
3. Recalculated energies in meV (I-3).
4. Raman calibration against Si and bulk NiO.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: Field-induced wavelength shift in reflection | not established |
| C-03: Monotonic shift saturating at 5 kOe | not established |
| C-04: 400 nm shift | contradicted |
| D-05: Field-induced Raman shift | not established |
| E-01: Magneto-optical energy | contradicted |
| E-03: Energy of order 10^7 eV, like NiO magnons | contradicted |
| E-04: Intrinsic NiO magnons, not Py spin currents | not established |
| E-05: Direct evidence of field control | not established |
| E-06: Strong magneto-optical coupling | not established |
| E-07: Promising platform | not established |
| E-08: Shift originates from a magnon current | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field during NiO deposition | 1 | Supported | none | High |
| A-02 | Polycrystalline, (111)-preferred | 1 | Supported | none | Medium |
| A-03 | Ni and O in EDS | 1 | Supported | none | Medium |
| A-04 | EDS sensitivity below 10% | 1 | Contradicted | Minor | High |
| A-05 | Exchange bias | 2 | Supported | none | High |
| A-06 | Well textured, robust AF | 2 | Partially Supported | Minor | Medium |
| B-01 | Zero-field magnon splitting | 1 | Supported | none | High |
| B-02 | Decay length attributed to Ref. [32] | 1 | Contradicted | Minor | High |
| B-03 | Py spin current negligible at the NiO surface | 1 | Supported | none | Medium |
| B-04 | Magnon splitting energy | 1 | Contradicted | Minor | High |
| B-05 | THz generation via magneto-optical interactions | 1 | Contradicted | Minor | High |
| B-06 | Surface spin current from NiO magnons | 2 | Unsupported | Major | High |
| C-01 | Power chosen to avoid heating | 1 | Unsupported | Minor | Medium |
| C-02 | Field-induced wavelength shift in reflection | 3 | Unsupported | Critical | High |
| C-03 | Monotonic shift saturating at 5 kOe | 3 | Unsupported | Critical | Medium |
| C-04 | 400 nm shift | 3 | Contradicted | Critical | High |
| C-05 | Thermal variation ruled out | 2 | Unsupported | Major | Medium |
| C-06 | Consistent with surface-magnon studies | 1 | Unsupported | Minor | Medium |
| C-07 | Related magnetoplasmonic mechanism | 2 | Unsupported | Minor | High |
| D-01 | Phonon band positions and assignments | 1 | Partially Supported | Minor | Medium |
| D-02 | Most intense band | 1 | Contradicted | Minor | High |
| D-03 | 1400 cm^-1 band is two-magnon | 1 | Supported | none | Medium |
| D-04 | One-, two- and four-magnon excitations | 1 | Unsupported | Minor | High |
| D-05 | Field-induced Raman shift | 3 | Unsupported | Critical | Medium |
| D-06 | 74 cm^-1 difference | 2 | Supported | none | Medium |
| D-07 | 74 cm^-1 equals 400 nm | 2 | Contradicted | Critical | High |
| D-08 | Only the 2M band moves | 2 | Supported | none | Medium |
| D-09 | Purely magnonic, detected magneto-optically | 2 | Unsupported | Major | High |
| D-10 | No further shift above 5 kOe | 2 | Unsupported | Minor | High |
| E-01 | Magneto-optical energy | 2 | Contradicted | Critical | High |
| E-02 | Gyromagnetic factor | 1 | Contradicted | Minor | High |
| E-03 | Energy of order 10^7 eV, like NiO magnons | 2 | Contradicted | Critical | High |
| E-04 | Intrinsic NiO magnons, not Py spin currents | 3 | Unsupported | Critical | High |
| E-05 | Direct evidence of field control | 3 | Unsupported | Critical | High |
| E-06 | Strong magneto-optical coupling | 3 | Unsupported | Critical | High |
| E-07 | Promising platform | 3 | Unsupported | Critical | High |
| E-08 | Shift originates from a magnon current | 3 | Unsupported | Critical | High |
| E-09 | Zero-field energy enables coupling | 2 | Unsupported | Major | Medium |
| E-10 | Shift measures interaction strength | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wadley et al., Electrical switching of an antiferromagnet, Science 351, 587 (2016) | full_text | confirmed |
| C-002 | Cheng, Xiao, Brataas, Terahertz Antiferromagnetic Spin Hall Nano-Oscillator, Phys. Rev. Lett. 116, 207603 (2016) | full_text | confirmed |
| C-003 | Satoh et al., Spin Oscillations in Antiferromagnetic NiO Triggered by Circularly Polarized Light, Phys. Rev. Lett. 105, 077402 (2010) | full_text | confirmed |
| C-004 | Lacerda et al., Variable-Temperature Inelastic Light Scattering Spectroscopy of Magnons and Phonons in Nickel Oxide (arXiv:1702.04366) | full_text | confirmed |
| C-005 | Milano and Grimsditch, Magnetic field effects on the NiO magnon spectra, Phys. Rev. B 81, 094415 (2010) | abstract | confirmed |
| C-006 | Hutchings and Samuelsen, Measurement of Spin-Wave Dispersion in NiO by Inelastic Neutron Scattering, Phys. Rev. B 6, 3447 (1972) | abstract | confirmed |
| C-007 | Newbury and Ritchie, Performing elemental microanalysis with high accuracy and high precision by SEM/SDD-EDS, J. Mater. Sci. 50, 493 (2015) | full_text | confirmed |
| C-008 | Lin et al., Enhancement of Thermally Injected Spin Current through an Antiferromagnetic Insulator, Phys. Rev. Lett. 116, 186601 (2016) | full_text | confirmed |
| C-009 | Hildever et al., Exploring the effects of ultraviolet radiation on the properties of Fe3O4/PANI nanostructures, Next Materials 4, 100209 (2024) | abstract | confirmed |
| C-010 | Rezende et al., Magnon dispersion relations in the noncollinear antiferromagnet IrMn3, Phys. Rev. B 102, 054435 (2020) | abstract | confirmed |
| C-011 | Arana et al., Unraveling intricate properties of exchange-coupled bilayers by broadband FMR and spin pumping, Phys. Rev. B 102, 104405 (2020) | abstract | confirmed |
| C-012 | Gandhi et al., Short-Range Magnon Excitation in NiO Nanoparticles, J. Phys. Chem. C 117, 18666 (2013) | abstract | confirmed |
| C-013 | Vidyasagar et al., Giant Zeeman shifts in the optical transitions of yttrium iron garnet thin films, Appl. Phys. Lett. 109, 122402 (2016) | abstract | confirmed |
| C-014 | Cunha et al., Nonlinear dynamics of three-magnon process driven by ferromagnetic resonance in yttrium iron garnet, Appl. Phys. Lett. 106, 192403 (2015) | abstract | confirmed |
| C-015 | Wang et al., Antiferromagnonic Spin Transport from Y3Fe5O12 into NiO, Phys. Rev. Lett. 113, 097202 (2014) | full_text | confirmed |
| C-016 | Ghazaryan et al., Magnon-assisted tunnelling in van der Waals heterostructures based on CrBr3, Nat. Electron. 1, 344 (2018) | full_text | confirmed |
| C-017 | Ghiasi et al., Charge-to-Spin Conversion by the Rashba-Edelstein Effect in 2D van der Waals Heterostructures, Nano Lett. 19, 5959 (2019) | abstract | confirmed |
| C-018 | García et al., Magnetization reversal dependence on effective magnetic anisotropy in electroplated Co-Cu nanowire arrays, J. Mater. Chem. C 3, 4688 (2015) | abstract | confirmed |
| C-019 | Milano, Steren, Grimsditch, Effect of Dipolar Interaction on the Antiferromagnetic Resonance Spectra of NiO, Phys. Rev. Lett. 93, 077601 (2004) | abstract | confirmed |
| C-020 | Hildever et al., Transferring optical characteristics into magnetic matter through magneto-optical interactions, Appl. Opt. 63, 4518 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; raw data were not available.
- Several sources were read only as abstracts ([22], [35], [43], [46], [48]-[53], [55], and Milano and Grimsditch 2010).
- References [1], [2], [5]-[13], [15], [16], [18]-[21], [23], [24], [26]-[31], [33], [34], [36]-[38], [40]-[42], [45] were not checked for content.
- No direct study of the NiO two-magnon band versus field was found; the size argument rests on zone-centre data and an estimate.
- The XRD powder intensity ratios are from recollection.
- Pixel readings of figures carry the stated uncertainties.
