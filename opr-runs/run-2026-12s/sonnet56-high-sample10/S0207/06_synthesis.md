# Review of "Detecting a large magneto-optical shift in Py/NiO bilayers"

| | |
|---|---|
| Paper | arXiv:2609.27106v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a magnetic field of up to 5 kOe moves a spectral feature of a Py(20 nm)/NiO(200 nm) bilayer by about 400 nm in "reflection", and the two-magnon Raman band by 74 cm^-1, and concludes that this demonstrates field control of antiferromagnetic magnon energies. None of the headline claims stands. The most important reason is that the field-on data are not shown to be independent measurements: the 5 kOe traces reproduce the zero-field traces displaced, including fine structure in the Raman tail that carries no signal. In addition, the described setup (a 532 nm laser only) gives no light between 4 and 12 μm; the "400 nm" is the difference of the reciprocals of two Raman shifts, while the scattered light actually moves by 2.4 nm; and every printed energy is wrong, the headline "10^7 eV" being 10 MeV. What does stand is a polycrystalline NiO film identified by diffraction and several pieces of established background.

**In plain language.** The paper says a small magnet strongly changes the colour of light coming off a thin nickel-oxide film. The pictures offered as proof look like the no-magnet curves slid sideways, and the setup described could not record the kind of light plotted. The energy numbers are off by many factors of ten. The claim may or may not be true in some form, but this paper does not show it.

## 2. What the paper establishes

- A polycrystalline NiO film with (111) the strongest reflection (A-03), in a stack containing Ni, O and Fe (A-02, A-05).
- NiO's two zone-centre magnon branches, near 1.07 and 0.14 THz, consistent with published measurements (B-01, B-02), and the established background that thin NiO carries spin current (B-03, B-05).
- A broad Raman band near 1400 cm^-1 at zero field, reasonably assigned to two-magnon scattering (D-03).
- A sound order-of-magnitude argument that spin current from the permalloy cannot reach the surface of 200 nm of NiO (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The reflection spectra and their 400 nm shift are not established (C-02, C-03, C-04, C-06, C-05, D-06)

The only light source described is a 532 nm, 5 mW laser (p. 4). Reflected light keeps its wavelength, so a reflectance spectrum from 4 to 12 μm (Fig. 3a) cannot come from the setup as described. The paper names a mid-infrared photodiode as the detector (pp. 4–5), but no infrared source, reference or calibration is given. In shape, the 5.2 kOe trace is the zero-field trace moved by about 0.43 μm (r ≈ 0.998), and the broad undulations far from the peak move by about the same amount (finer noise cannot be compared at this resolution). Fig. 3b's points lie on a straight line and a flat plateau with a scatter of only about 1 nm, although the peak they locate is about 1.1 μm wide with several maxima, and no spectra, uncertainties or return sweep are shown.

The paper presents "about 400 nm" from Fig. 3 and "74 cm^-1" from Raman as agreeing. The 400 nm is the wavelength equivalent of the Raman shifts (10^7/1326 − 10^7/1400 = 399 nm), and Fig. 3b starts and ends at 1/(1400 cm^-1) and 1/(1326 cm^-1). It is not a change in any light detected in the Raman experiment, where the Stokes light moves from 574.8 to 572.4 nm. The match would corroborate the shift only if Fig. 3 were an independent mid-infrared measurement, and no mid-infrared source is described. The saturation above 5 kOe argues against steady drift, but a one-way ramp without spectra cannot exclude a field acting on the apparatus.

*Would resolve it:* a full account of the optics, with source, reference and calibration, and raw spectra at each field, up and down, on the bilayer and a control.

#### I-2: The 74 cm^-1 two-magnon shift is not established (D-05, D-08)

A field of 0.5 T gives a single S = 1 spin a Zeeman energy of 0.47 cm^-1; even without the usual cancellation in a two-magnon pair, the first-order shift is below about 1 cm^-1, some 80 times less than claimed. In Fig. 4b the fine structure of the 5 kOe trace between 1850 and 2380 cm^-1, where there is no peak, matches that of the zero-field trace moved by 80 cm^-1 (correlation up to 0.8, against at most about 0.4 at any other offset). Independent acquisitions do not share noise. Below 1100 cm^-1 the two traces match with an offset of only 5–10 cm^-1. So the selectivity offered as proof of magnetic origin cannot be relied on. These values were read from a 208 ppi embedded figure; raw files would settle the matter. The review says nothing about how the traces came to be this way.

*Would resolve it:* raw files of repeated acquisitions at 0, +5, −5 and again 0 kOe with a calibration line.

#### I-3: The energy analysis is wrong throughout (E-04, E-05, E-06, E-01, E-02, E-07)

With the paper's own inputs, γhΔλΔH/λ = 3.0 x 10^-7 eV, not 1.1 or 1.6 x 10^7 eV. The abstract's 10^7 eV is 10 MeV. The zone-centre splitting from Fig. 2b is 3.8 meV, not 2.6 x 10^7 eV. γ is printed a factor of 1000 too small and combined with h where ħ belongs; h is 4% high. The formula has no derivation and divides a shift near 7 μm by a 532 nm laser wavelength. A dropped minus sign does not rescue the comparison: the formula's value is some 13 000 times below the splitting, and with a correct γ still more than ten times below (it would then be about half the energy of the lower mode alone, 0.58 meV, which is not the quantity the paper compares with). No model connects the shift to a coupling strength.

*Would resolve it:* removing the formula or deriving an energy from a stated model, then recomputing.

#### I-4: Magnetic origin, mechanism and significance do not follow (F-02, F-05, F-03, F-04, F-06)

Ruling out spin current from the permalloy does not show that intrinsic NiO magnons cause the effect, or that there is an effect. No control, temperature check or thickness series is shown. No measurement probes a magnon current. The zero-field splitting is a zone-centre property and nothing links it to a shift of zone-boundary magnon pairs. A 5% change of an exchange-scale energy in 0.5 T would be exceptional and needs independent replication.

*Would resolve it:* first establishing the shift (I-1, I-2), then controls and a model.

### 3.2 Major

#### I-5: The bilayer hysteresis loop is indistinguishable in shape from the Py loop (A-07)

In Fig. 1d the two branches of the Py/NiO loop lie 59.06 ± 0.12 pixels (about 52 Oe) from those of the Py loop at all 41 heights sampled. Exchange coupling to NiO normally raises coercivity substantially as well as shifting the loop. The figure does not show that the bilayer trace was measured separately.

*Would resolve it:* the raw loops of both films.

## 4. Minor and cosmetic points

- A-01: a 200 nm "native" oxide is not plausible; native oxide is 1–2 nm.
- A-04: "well textured" is stronger than the pattern supports.
- A-06: EDS detects far below 10 wt%; the Fe reading also looks low against 20 nm of permalloy (estimate).
- B-04: Ref. [44] is theory with spin-Hall torque, not a magneto-optical demonstration.
- B-06: the 7 nm length is attributed to a paper on CuMnAs; measured values are about 10 nm.
- C-01: heating is not estimated.
- C-07: the cited works opened do not report the plasmonic-crystal study described.
- C-08: the suggested analogy to magnetoplasmonic structures lacks a plasmonic element, and its field scale does not match the permalloy loop.
- D-01: second-order phonon positions are 80–130 cm^-1 below published NiO values.
- D-02 (cosmetic): the 1400 cm^-1 band is not the most intense.
- D-04: no one- or four-magnon feature is identified.
- D-07: phonon peaks are offset by about 7 cm^-1 between the traces.
- D-09: saturation in Raman is asserted without spectra.
- D-10: the cited methodology papers do not supply the method; polarization geometry is missing.
- E-03: Planck's constant is 4.136 x 10^-15 eV s.

## 6. References

Of the references read for their use: [39] supports the NiO terahertz dynamics, not the Raman method. [25] supports spin transport through NiO. [32] does not mention NiO, yet carries the 7 nm length. [43] concerns Fe3O4/polyaniline. [44] is a theoretical spin-Hall proposal cited as a magneto-optical demonstration. [46] is about garnet electronic transitions. [53] is about Co–Cu nanowires. [49] and [50] could not be judged from their abstracts. References [3] and [4] are missing from the list, and five works are listed twice. A directly relevant study of field effects on NiO magnons (Milano and Grimsditch, 2010) is not cited.

## 7. Methods

- **Reflection spectroscopy:** no source at the plotted wavelengths, no reference, calibration or peak rule.
- **Raman:** no instrument settings, calibration, repeats or polarization geometry.
- **Trace independence:** three pairs of curves (Figs. 1d, 3a, 4b) behave as displaced copies.
- **Energy analysis:** wrong constants, units and arithmetic.
- **Controls:** none; no field reversal or return sweep.
- **Statistics:** no uncertainties or sample counts.
- **Characterization:** diffraction is a fair demonstration of phase; EDS and oxide statements need correction.
- **Availability:** data on request only.

## 8. What would settle the open questions

The first two items are the smallest set that would resolve the Critical findings.

1. Release the raw spectrometer and Raman files with acquisition times and every processing step.
2. Repeat both measurements independently at 0, +5, −5 and 0 kOe, with calibration lines, and with Si/Py and Si/NiO controls.
3. Describe the light source and optical path for the 4–12 μm spectra.
4. Release the raw MOKE loops.
5. Derive any energy from a stated model with correct constants.
6. Monitor sample temperature in the field.
7. Measure a NiO thickness series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: monotonic shift saturating at 5 kOe | not established |
| C-04: shift of about 400 nm | not established |
| C-06: strong magneto-optical coupling | not established |
| D-05: 74 cm^-1 two-magnon shift | not established |
| D-08: effect purely magnetonic | not established |
| E-05: energy of order 10^7 eV | contradicted |
| E-06: comparable to magnon energy scale | contradicted |
| F-02: magnons intrinsic to NiO | not established |
| F-05: field control of AF magnon energies | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 200 nm native SiO2 | 3 | Contradicted | Minor | Medium |
| A-02 | Py 20 nm / NiO 200 nm sputtered | 1 | Supported | none | Medium |
| A-03 | Polycrystalline NiO, (111) preference | 1 | Supported | none | Medium |
| A-04 | Well textured, robust AF | 1 | Partially Supported | Minor | Medium |
| A-05 | Strong O and Ni in EDS | 1 | Supported | none | Medium |
| A-06 | EDS limit about 10% explains weak Fe | 3 | Contradicted | Minor | High |
| A-07 | Bilayer loop shifted (exchange bias) | 2 | Unsupported | Major | Medium |
| B-01 | NiO magnon branches (Fig. 2b) | 1 | Supported | none | High |
| B-02 | Zero-field magnon splitting | 1 | Supported | none | High |
| B-03 | Thin NiO carries spin current | 1 | Supported | none | Medium |
| B-04 | NiO THz oscillator demonstrated | 3 | Contradicted | Minor | High |
| B-05 | NiO role in three fields | 1 | Supported | none | Medium |
| B-06 | 7 nm spin diffusion length from Ref. [32] | 1 | Partially Supported | Minor | High |
| C-01 | 5 mW limits heating | 1 | Partially Supported | Minor | Medium |
| C-02 | Reflection spectra 4–12 μm | 3 | Unsupported | Critical | Medium |
| C-03 | Monotonic shift saturating at 5 kOe | 3 | Unsupported | Critical | Medium |
| C-04 | Shift of about 400 nm | 3 | Unsupported | Critical | Medium |
| C-05 | Rules out thermal variation | 2 | Unsupported | Major | Medium |
| C-06 | Strong magneto-optical coupling | 3 | Unsupported | Critical | Medium |
| C-07 | Consistent with plasmonic-crystal work | 2 | Unsupported | Minor | Medium |
| C-08 | Related magneto-optical mechanism | 3 | Unsupported | Minor | Medium |
| D-01 | Phonon band positions | 1 | Partially Supported | Minor | Medium |
| D-02 | 1400 cm^-1 band is most intense | 1 | Contradicted | Cosmetic | High |
| D-03 | 1400 cm^-1 is two-magnon | 1 | Supported | none | Medium |
| D-04 | One-, two-, four-magnon seen | 2 | Unsupported | Minor | High |
| D-05 | 74 cm^-1 field shift | 3 | Unsupported | Critical | High |
| D-06 | 74 cm^-1 is 400 nm, agrees with Fig. 3 | 2 | Unsupported | Major | Medium |
| D-07 | Phonons unchanged | 1 | Partially Supported | Minor | Medium |
| D-08 | Purely magnetonic effect | 3 | Unsupported | Critical | Medium |
| D-09 | Saturation above 5 kOe in Raman | 2 | Unsupported | Minor | High |
| D-10 | Method as in [39], [50] | 1 | Partially Supported | Minor | Medium |
| E-01 | Splitting energy 2.6 x 10^7 eV | 1 | Contradicted | Major | High |
| E-02 | γ = 2π x 2.8 MHz/kOe | 1 | Contradicted | Major | High |
| E-03 | h = 4.3 x 10^-15 eV s | 1 | Contradicted | Minor | High |
| E-04 | Formula giving 1.1 and 1.6 x 10^7 eV | 3 | Contradicted | Critical | High |
| E-05 | Energy of order 10^7 eV | 3 | Contradicted | Critical | High |
| E-06 | Comparable to magnon energy scale | 3 | Contradicted | Critical | Medium |
| E-07 | Shift measures coupling strength | 2 | Unsupported | Major | Medium |
| F-01 | Py spin current negligible at surface | 2 | Supported | none | Medium |
| F-02 | Effect from intrinsic NiO magnons | 3 | Unsupported | Critical | High |
| F-03 | Magnon current in NiO | 3 | Unsupported | Major | High |
| F-04 | Arises from zero-field non-degeneracy | 3 | Unsupported | Major | Medium |
| F-05 | Field control of AF magnon energies | 3 | Unsupported | Critical | High |
| F-06 | Promising platform | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Satoh et al., Spin oscillations in antiferromagnetic NiO triggered by circularly polarized light, Phys. Rev. Lett. 105, 077402 (2010) | full text | confirmed |
| C-002 | Wadley et al., Electrical switching of an antiferromagnet, Science 351, 587 (2016) | full text | confirmed |
| C-003 | Wang et al., Antiferromagnonic spin transport from Y3Fe5O12 into NiO, Phys. Rev. Lett. 113, 097202 (2014) | full text | confirmed |
| C-004 | Cheng, Xiao and Brataas, Terahertz antiferromagnetic spin Hall nano-oscillator, Phys. Rev. Lett. 116, 207603 (2016) | full text | confirmed |
| C-005 | Hildever et al., Exploring the effects of ultraviolet radiation on the properties of Fe3O4/PANI nanostructures, Next Materials 4, 100209 (2024) | abstract | confirmed |
| C-006 | Hildever et al., Transferring optical characteristics into magnetic matter through magneto-optical interactions, Applied Optics 63, 4518 (2024) | abstract | confirmed |
| C-007 | Vidyasagar et al., Giant Zeeman shifts in the optical transitions of yttrium iron garnet thin films, Appl. Phys. Lett. 109, 122402 (2016) | abstract | confirmed |
| C-008 | Rezende et al., Magnon dispersion relations in the noncollinear antiferromagnet IrMn3, Phys. Rev. B 102, 054435 (2020) | abstract | confirmed |
| C-009 | García et al., Magnetization reversal dependence on effective magnetic anisotropy in electroplated Co-Cu nanowire arrays, J. Mater. Chem. C 3, 4688 (2015) | abstract | confirmed |
| C-010 | Cunha et al., Nonlinear dynamics of three-magnon process driven by ferromagnetic resonance in yttrium iron garnet, Appl. Phys. Lett. 106, 192403 (2015) | abstract | confirmed |
| C-011 | Milano and Grimsditch, Magnetic field effects on the NiO magnon spectra, Phys. Rev. B 81, 094415 (2010) | abstract | confirmed |
| C-012 | Dietz, Parisot and Meixner, Infrared absorption and Raman scattering by two-magnon processes in NiO, Phys. Rev. B 4, 2302 (1971) | abstract | confirmed |
| C-013 | Hutchings and Samuelsen, Measurement of spin-wave dispersion in NiO by inelastic neutron scattering and its relation to magnetic properties, Phys. Rev. B 6, 3447 (1972) | abstract | confirmed |
| C-014 | Kaur et al., Bulk-like structural, magnetic and optical properties of (111)- and (001)-NiO thin films, arXiv:2412.03047 | full text | confirmed |
| C-015 | Feldl et al., Magnetic characteristics of epitaxial NiO films studied by Raman spectroscopy, arXiv:2007.11982 | full text | confirmed |
| C-016 | Mohr, Newell, Taylor and Tiesinga, CODATA recommended values of the fundamental physical constants: 2022, arXiv:2409.03787 | full text | confirmed |
| C-017 | Michel, Chaiken, Wang et al., Exchange anisotropy in epitaxial and polycrystalline NiO/NiFe bilayers, arXiv:cond-mat/9701115 | full text | confirmed |
| C-018 | Newbury and Ritchie, Performing elemental microanalysis with high accuracy and high precision by SEM/SDD-EDS, J. Mater. Sci. (PMC4555346) | full text | confirmed |
| C-019 | Krzeminski et al., Silicon dry oxidation kinetics at low temperature in the nanometric range: modeling and experiment, arXiv:1106.3160 | full text | confirmed |
| C-020 | Morita et al., Growth of native oxide on a silicon surface, J. Appl. Phys. 68, 1272 (1990) | abstract | confirmed |
| C-021 | Lin et al., Enhancement of thermally injected spin current through an antiferromagnetic insulator, Phys. Rev. Lett. 116, 186601 (2016) | abstract | confirmed |
| C-022 | Grimsditch, McNeil and Lockwood, Unexpected behavior of the antiferromagnetic mode of NiO, Phys. Rev. B 58, 14462 (1998) | abstract | confirmed |
| C-023 | Mendes, Rezende and Holanda, Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; no raw data were available.
- Figure comparisons rest on images embedded in the PDF at 138–226 ppi; offsets near one pixel are uncertain.
- Sources read only as abstracts are marked in Appendix B. References [45], [54] and [55] and most background references were checked only as bibliographic records or not at all.
- The NIST constants page was not reachable; the CODATA 2022 paper was used instead.
- That a NiO powder has (200) as its strongest reflection, and the densities in the EDS estimate, are recollection and were not checked.
- A search found no report of a field shift of this size in the NiO two-magnon band; that is not proof of absence.
- All sources in Appendix B were opened in Phase 7, several only as abstracts. [32] was read as its arXiv preprint.
- No person has checked this review.
