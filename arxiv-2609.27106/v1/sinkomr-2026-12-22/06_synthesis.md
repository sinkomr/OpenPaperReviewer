# Review of "Detecting a large magneto-optical shift in Py/NiO bilayers"

| | |
|---|---|
| Paper | arXiv:2609.27106v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a magnetic field of about 5 kOe shifts an optical feature of a Py/NiO bilayer by about 400 nm, and concludes that the field controls antiferromagnetic magnon energies. The film preparation is described and its exchange bias is shown. The headline results do not stand. The single most important reason: 400 nm is the difference between the reciprocals of two Raman shifts (1/1326 cm-1 - 1/1400 cm-1), not a change in the wavelength of any light in the experiment; at 532 nm excitation the corresponding change is about 2.4 nm. In addition, the energy values do not follow from the paper's own inputs, and the field shift of the Raman band rests on one pair of spectra with no controls.

**In plain language.** The authors shine light on a thin magnetic film and say a magnet changes the colour of what comes back by a large amount. The large number comes from a unit conversion that does not describe any light that was measured. One graph does show a peak moving when the magnet is on, but with a single measurement and no checks it cannot be said that the magnet moved it.

## 2. What the paper establishes

- A polycrystalline NiO film on Py with (111) as the strongest measured reflection (A-01, A-02 in part).
- The bilayer is exchange biased relative to a Py film, a clear result with a proper reference (A-04).
- Lower Raman bands that follow NiO's multiphonon pattern, at positions below published ones (E-01, in part).
- NiO's two magnon modes are non-degenerate at zero field, as established knowledge (D-01).
- In the two Raman spectra shown, the bands below about 1100 cm-1 coincide and the upper band differs in position (E-04). Full spectra are shown, which lets a reader see this.

## 3. Main problems

### 3.1 Critical

#### I-1: The 400 nm shift and the optical spectra (B-01, B-02, B-03, E-05)

The only light source described is a 532 nm laser (p. 4), yet Fig. 3a plots "reflectance" from 4 to 12 um; reflected 532 nm light, and Raman light for shifts to 2400 cm-1 (below 610 nm), lie nowhere near that range. The Fig. 3 peak positions, 7.14 and 7.54 um, equal the reciprocals of the Fig. 4b Raman shifts (1400 and 1326 cm-1), and p. 8 converts 74 cm-1 into "about 400 nm". Calculation: scattered wavelength = 1/(1/532 nm - shift) gives 574.8 and 572.4 nm, a 2.4 nm difference (2.0 to 5.7 nm for 488 to 785 nm excitation). Fig. 3a is not a plain replot of Fig. 4b (the band near 10 um is absent), and the paper does not say how it was obtained. Resolution: raw data, source, spectrometer and calibration for Fig. 3.

#### I-2: The energy analysis (C-02, C-04, C-05)

With the paper's own inputs the expression on p. 7 gives 3.0e-7 eV, not 1.1e7 or 1.6e7 eV. The printed value would be 10 MeV. The recomputed value is far below the NiO magnon scale read from Fig. 2b (about 3.7 meV). The expression has no derivation and multiplies γhΔH by the ratio of a shift on a 7 um axis to the 532 nm laser wavelength. Resolution: a derived model, correct constants, recomputed values.

#### I-3: Field-induced control of magnons and its origin (E-03, D-04, F-01, F-02)

Fig. 4b shows one spectrum at 0 and one at 5 kOe. The 74 cm-1 difference is over 150 times the Zeeman scale g μB H (about 0.49 cm-1), and a two-magnon pair of opposite spins has no first-order Zeeman shift (derivation). An earlier study of bulk NiO, [C-004], read only as quoted in [C-001], puts the Raman magnon shift below about 3 cm-1 at 7 T. Heating softens the two-magnon band [C-001] and is not controlled; no excitation wavelength, power or temperature is given. No Py-free, NiO-free or substrate measurement isolates NiO magnons; excluding Py spin current by thickness does not establish the alternative. Resolution: repeated field on-off cycles at low power, with temperature check, a NiO reference and the controls above. A shift that reverses with the field off, repeats, and does not follow laser power would falsify the thermal explanation; a shift that stays after field removal or scales with power would support it.

### 3.2 Major

#### I-4: Field-sweep curve (B-04)

The linear and saturated points in Fig. 3b lie within about 0.001 um rms of straight lines, under one image pixel, against a peak about 1.2 um wide. No uncertainties, spectra or fit method are given, and no reverse sweep. Monotonic behaviour does not exclude drift.

#### I-5: Constants and zero-field splitting (C-01, C-03)

γ/2π for g = 2 is 2.8 GHz/kOe, not 2.8 MHz/kOe; h is 4.136e-15 eV s, not 4.3e-15 (constants from recall). The zero-field splitting is printed as 2.6 x 10^7 eV where Fig. 2b gives about 4e-3 eV.

#### I-6: Raman band identification (E-01)

The pattern of the lower bands fits NiO, but multiphonon and two-magnon positions are about 90-100 cm-1 below published room-temperature values for bulk and thin-film NiO [C-001, C-002]. No calibration is reported.

#### I-7: Mechanism and further interpretation (D-05, E-06, F-03, F-04)

No calculation links the zone-centre anisotropy splitting to a shift of a zone-boundary two-magnon band. Selectivity for that band does not show a magnetic cause. No magnon current is measured. The platform statement rests on the claims above.

## 4. Minor and cosmetic points

- (111) preference is not quantified (A-02); the EDS explanation for weak Fe is unsupported (A-03).
- "Native SiO2 approximately 200 nm" has no evidence and is unlike a native oxide (A-05).
- The 7 nm spin diffusion length could not be checked, and the negligible-spin-current estimate is conditional on it (D-02, D-03).
- The magnetoplasmonic analogy has no demonstrated shared mechanism (D-06).
- The 1400 cm-1 band is not the tallest in Fig. 4a; it may be the strongest only by area (E-02).
- Raman saturation above 5 kOe is stated with no data (E-07). The field is 5.2 kOe in text and 5 kOe in Fig. 4.
- References [3] and [4] are missing; [12]=[24], [14]=[22], [20]=[29], [17]=[48], [23]=[45] are duplicates.

## 6. References

Of the paper's references only [54] was opened: it is a CrBr3 tunnelling study and does not support a NiO Raman assignment [C-003]. The others on the reading list ([22], [32], [39], [41-50]) were not read, so no judgement on them is made.

## 7. Methods

Sound: XRD phase identification, a Py reference loop for exchange bias, full Raman spectra shown. Gaps: the optical detection chain, Raman conditions and calibration, controls, replication, uncertainties, unit handling, and data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. State how Fig. 3 was measured, with raw data and the excitation wavelength for every spectrum.
2. Replace the wavelength and energy analysis with Raman shifts and a derived model.
3. Repeat field on-off Raman at low power with temperature monitoring, a calibration line and a bulk NiO reference.

Then: controls without NiO, without Py and on the substrate; intermediate fields in both sweep directions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: field produces a measurable spectral shift in reflectance | not established |
| B-03: shift of up to about 400 nm | contradicted |
| C-04: energy variation of order 10^7 eV | contradicted |
| C-05: comparable to the NiO magnon scale | contradicted |
| D-04: effect originates from NiO magnons | not established |
| E-03: field induces a Raman shift | not established |
| F-01: strong magneto-optical coupling | not established |
| F-02: field control of magnon energies | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample preparation | 1 | Supported | none | Medium |
| A-02 | Preferred orientation | 1 | Partially Supported | Minor | Medium |
| A-03 | EDS iron signal | 1 | Partially Supported | Minor | Low |
| A-04 | Exchange bias | 2 | Supported | none | Medium |
| A-05 | Native oxide thickness | 1 | Unsupported | Minor | Medium |
| B-01 | Detection chain | 2 | Unsupported | Major | High |
| B-02 | Field-induced spectral shift | 3 | Unsupported | Critical | High |
| B-03 | 400 nm shift | 3 | Contradicted | Critical | High |
| B-04 | Monotonic trend excludes artefacts | 2 | Unsupported | Major | High |
| C-01 | Zero-field magnon splitting | 2 | Contradicted | Major | High |
| C-02 | Energy expression | 2 | Unsupported | Major | High |
| C-03 | Constants used | 1 | Unsupported | Major | High |
| C-04 | Magneto-optical energy | 3 | Contradicted | Critical | High |
| C-05 | Comparison with magnon energy | 3 | Contradicted | Critical | High |
| D-01 | Zero-field non-degeneracy | 1 | Supported | none | Medium |
| D-02 | Spin diffusion length | 1 | Cannot Evaluate | Minor | Low |
| D-03 | Py spin current negligible | 2 | Partially Supported | Minor | Medium |
| D-04 | Origin in NiO magnons | 3 | Unsupported | Critical | High |
| D-05 | Mechanism from anisotropy | 3 | Unsupported | Major | Medium |
| D-06 | Magnetoplasmonic analogy | 2 | Unsupported | Minor | Medium |
| E-01 | Raman band assignments | 2 | Partially Supported | Major | Medium |
| E-02 | Strongest band | 1 | Partially Supported | Minor | Medium |
| E-03 | Field shifts two-magnon band | 3 | Unsupported | Critical | Medium |
| E-04 | Phonon bands unchanged | 2 | Supported | none | High |
| E-05 | Raman and optical agreement | 3 | Contradicted | Major | High |
| E-06 | Purely magnonic origin | 3 | Unsupported | Major | High |
| E-07 | Saturation in Raman | 2 | Unsupported | Minor | High |
| F-01 | Strong magneto-optical coupling | 3 | Unsupported | Critical | High |
| F-02 | Field control of magnon energies | 3 | Unsupported | Critical | High |
| F-03 | Magnon current | 3 | Unsupported | Major | High |
| F-04 | Platform | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lacerda et al., Appl. Phys. Lett. 110, 202406 (2017) | full_text | confirmed |
| C-002 | Kaur et al., arXiv:2412.03047 | full_text | confirmed |
| C-003 | Ghazaryan et al., Nature Electronics 1, 344 (2018) | full_text | confirmed |
| C-004 | Lockwood and Cottam, J. Appl. Phys. 64, 5876 (1988) | none | unverified |

## Appendix C: Limits of this review

- Most of the paper's references were not opened. Some hosts (among them NIST, APS and CORE) are refused by this environment's network settings. A helper started to fetch a list of pages, including these, was blocked by the tool's permission check, and those pages were not fetched by another route.
- Statements marked "from recall" (NiO zero-field mode splitting, physical constants, powder XRD ratio, EDS sensitivity, native oxide thickness) are unverified.
- The 7 T comparison [C-004] is second-hand, through C-001.
- Values read from figures carry the reading uncertainties given in the extraction. No raw data were available.
