# Review of "Optical observation of interlayer spin correlation"

| | |
|---|---|
| Paper | arXiv:2609.38825v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports broad Raman bands between about 45 and 97 meV in a 50 nm CrSBr flake, shows that their intensity falls in a magnetic field, and reads them as pairs of magnons, one in each of two adjacent layers, hence as the first direct optical probe of interlayer spin correlations. The measurements of broad bands and of their field and temperature dependence are informative. The interpretation is not established. The most important reason: an earlier study that the paper itself cites reports the same bands at the same laser wavelength and assigns them to multiphonon scattering, and the paper does not discuss this. In addition, for the detection geometry described, the measured polarization pattern breaks a mirror symmetry that the proposed mechanism has, the calculated spectrum differs from the measured one, and the phonon lines used as the control also change strongly with field.

**In plain language.** The authors shine a laser on a layered magnet and see some broad extra signals. They say these come from pairs of magnetic waves shared between neighbouring layers. The signals do respond to a magnet, but so do ordinary vibration signals, and others had explained the same features as ordinary vibrations. More tests are needed before the magnetic explanation can be accepted.

## 2. What the paper establishes

- Broad second-order-like bands exist in CrSBr at low temperature (A-02) and are strongly, though not completely, suppressed by a magnetic field (D-01), with no visible shift in energy (D-07).
- With neutron-derived exchanges, linear spin-wave theory gives the two magnon branches and a pair-spectrum edge near 46 meV, coincident with a measured band (B-04, B-05). The Fleury–Loudon selection of the diagonal interlayer bond follows within that model (B-03), and the description of what such a cross-section measures is correct (B-10).
- Phonon lines are polarized along b (C-01); the two main broad bands have a different, off-axis pattern as measured (C-02).
- Near 908 nm the features below about 52 meV stay at fixed Raman shift as the laser is tuned (E-02), and the 45 meV band's count rate is much higher than at 633 nm (part of E-01).
- Above 1.5 T (B∥c) and beyond the spin flip (B∥b) the broad bands stay lower than the phonons relative to zero field (D-01, D-04).
- Temperature, power and field series are shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The two-magnon assignment is not established (A-04, A-01, A-03)

Fig. 1b's bands near 47, 62, 68–75 and 90 meV with a shoulder to 96 meV match the second-order spectrum of bulk CrSBr measured at 633 nm in ref. [44] [C-001], which assigns it to multiphonon processes. The paper says the range had not been investigated (A-01). Doubling the highest first-order phonon (367.5–385 cm⁻¹) gives 91–96 meV (my arithmetic). Vanishing on warming (A-03) does not separate magnons from resonant phonons. Resolution: excitation-energy and isotope tests, and a two-phonon calculation.

#### I-2: The field response does not by itself identify a spin-correlation probe (D-04, F-01)

Phonon intensities change by up to a factor of three in the same sweeps, so the optical resonance changes with the magnetic state. The bands fall further than the phonons and do not recover, but that does not isolate the matrix element while the assignment is open. Neither the faithful-probe claim nor the priority claim stands. Interlayer spin alignment had already been read from CrSBr exciton energies [C-002].

### 3.2 Major

#### I-3: Polarization pattern is not shown to follow the stated vertex (C-03, C-04)

Jz1 bonds run along both diagonals (Table S1), so with parallel or unpolarized detection the Fleury–Loudon intensity must be the same at +θ and −θ about a crystal axis. Fig. 1e has about 395 and 315 counts at 55° from a, against roughly 85 and 70 at the mirror angle. An analyzer-like selection along one diagonal would reproduce this, but none is described. The reading that spins point along one diagonal (C-04) contradicts the model's b-axis moments and could not affect a Heisenberg vertex anyway.

#### I-4: Agreement with the model is partial (B-01, B-02)

The upper peak is calculated at 82.4 meV and measured at 89.8 meV; measured bands at 62–75 meV are missing from the model; a calculated 50–80 meV continuum is largely absent from the data; the offered correction is fitted to the observed peak (Eq. S27). What stands is that unadjusted positions lie near two measured bands.

#### I-5: Text disagrees with the field data (D-01, D-02, D-03)

Phonons do not "barely move" (one doubles, one falls to about 0.3) and are not "unaffected" at the spin flip (they drop 40–65 %). The broad bands fall to about 0.15, not to zero.

#### I-6: The interaction explanation of the blueshift (B-07)

Magnons in different layers interact through J⊥ only, at most about 0.03 meV, against the 10–15 meV invoked. The cited source [54] treats a different problem [C-006].

#### I-7: Exciton-mediated variant (E-01, E-04, E-06)

The gain is read from uncorrected counts on a much larger background (about 15–20 times for one band; the upper band is not seen). The band vanishes by about 0.8 T, unlike at 633 nm, so the responses are not identical; the text attributes this to detuning. No observation is specific to a charge-transfer exciton.

## 4. Minor and cosmetic points

- B-06: the 82 meV saddle is not at the M corner; M is a maximum of the optical band.
- B-08: no antibound resonance is computed or shown.
- B-09: J⊥ from the spin-flip field is 7.7, not 3.9 µeV, with the counting of Eq. S1; K is unaffected.
- C-05: the angle definition in SI S6 does not match Fig. 1e.
- E-05: the solid line in Fig. 4c is not the stated cos⁴θ envelope with Bsat = 2.1 T.
- F-03: no thin, twisted or proximitized sample is measured; the Outlook itself calls the thin limit demanding.
- D-05: the cos⁴θ curve follows the data to about 1.5 T only, and two phonons follow it as closely to 1.3 T.
- D-06, D-08, E-03: the spin–orbit residue, persistence to TC and resonance explanation of the missing high shifts are asserted.
- F-02: whether any experiment had isolated interlayer two-magnon scattering was not checked.
- Fig. 4 Raman-shift axis is offset by about 2 meV from Figs. 1 and 3; 632 and 633 nm both appear; "we use have used" (p. 7).

## 6. References

[44] contradicts the novelty statement [C-001]. [54] does not support its use [C-006]. [62] supports in part [C-007]. [40], [43], [33], [45], [23], [47] support their uses [C-003, C-002, C-004, C-005, C-008, C-009]. Corrections are attached to refs. [38] and [60]; no finding here rests on them.

## 7. Methods

Sound: neutron-derived dispersion; phonons recorded alongside as controls; temperature, power and field series. Gaps: no discrimination against multiphonon scattering; no resonance correction; undefined detection geometry; no response correction, integration windows, uncertainties or sample count; fitted and unshown RPA correction; data and code on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1), then (3); (2) settles the main Major finding on polarization.

1. Track the 90 meV and 47 meV bands with at least two further excitation energies, and compare with isotope-substituted crystals or a computed two-phonon spectrum.
2. Repeat the polarization measurement in co- and cross-polarization with the sample rotated.
3. Field sweeps at several excitation energies with band-to-phonon ratios.
4. Overlay data and full calculation with residuals; compute the magnon–magnon vertex.
5. Response-corrected resonance profile; state the Fig. 4c function.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: two-magnon assignment | not established |
| B-01: parameter-free agreement | established in part |
| D-01: signal only in the AFM state, vanishing in FM | established in part |
| D-04: faithful probe of interlayer correlations | not established |
| E-01: tenfold exciton enhancement | established in part |
| F-01: first direct optical probe | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Novelty of the 45–100 meV features | 2 | Contradicted | Major | High |
| A-02 | Two-particle origin from the line shape | 1 | Supported | none | Medium |
| A-03 | Magnetic origin from the temperature dependence | 2 | Unsupported | Major | High |
| A-04 | Two-magnon assignment of the two main features | 3 | Unsupported | Critical | High |
| B-01 | Parameter-free agreement | 3 | Partially Supported | Major | High |
| B-02 | Model captures the full spectrum | 2 | Contradicted | Major | High |
| B-03 | Only the diagonal interlayer bond is active | 1 | Supported | none | High |
| B-04 | Acoustic and optical magnon branches | 1 | Supported | none | High |
| B-05 | 46 meV edge from the optical gap | 1 | Supported | none | High |
| B-06 | 82 meV peak from the M-point saddle | 1 | Contradicted | Minor | High |
| B-07 | Blueshift from magnon–magnon repulsion | 3 | Contradicted | Major | High |
| B-08 | Flat optical band gives a well-defined antibound resonance | 2 | Unsupported | Minor | High |
| B-09 | Effective interlayer exchange | 1 | Contradicted | Minor | High |
| B-10 | Probe reports the dynamical bond correlator | 1 | Supported | none | High |
| C-01 | Phonons peak along b | 1 | Supported | none | High |
| C-02 | Magnon bands peak off axis | 3 | Supported | none | Medium |
| C-03 | Polarization pattern as the Fleury–Loudon fingerprint | 3 | Unsupported | Major | Medium |
| C-04 | Single magnetic domain with spins along the diagonal | 3 | Contradicted | Major | High |
| C-05 | Definition of the polarization angle | 1 | Contradicted | Minor | High |
| D-01 | Signal only in the antiferromagnetic state | 2 | Partially Supported | Major | High |
| D-02 | Phonons barely move with out-of-plane field | 1 | Contradicted | Major | High |
| D-03 | Phonons unaffected across the spin flip | 1 | Contradicted | Major | High |
| D-04 | Faithful probe of the interlayer correlations | 3 | Unsupported | Critical | Medium |
| D-05 | Canting envelope reproduces the collapse | 2 | Partially Supported | Minor | Medium |
| D-06 | Residue due to spin–orbit coupling | 2 | Unsupported | Minor | High |
| D-07 | Peak energies do not shift with field | 1 | Supported | none | Medium |
| D-08 | Persistence to TC through intralayer magnons | 2 | Unsupported | Minor | High |
| E-01 | Tenfold exciton enhancement | 2 | Partially Supported | Major | Medium |
| E-02 | Raman peaks fixed while luminescence moves | 1 | Supported | none | High |
| E-03 | Suppression of high shifts by the resonance condition | 2 | Unsupported | Minor | Medium |
| E-04 | Same field response in both excitation channels | 2 | Contradicted | Major | High |
| E-05 | Quartic canting envelope in Fig. 4c | 2 | Contradicted | Minor | High |
| E-06 | Interlayer charge-transfer exciton | 3 | Unsupported | Major | High |
| F-01 | First direct optical probe of interlayer correlations | 3 | Unsupported | Critical | High |
| F-02 | Earlier magnetic Raman saw only one layer | 2 | Cannot Evaluate | Minor | Low |
| F-03 | Extension to twisted bilayers and heterostructures | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pawbake et al. 2023 | full_text | confirmed |
| C-002 | Wilson et al. 2021 | full_text | confirmed |
| C-003 | Scheie et al. 2022 | full_text | confirmed |
| C-004 | Morr et al. 1996 | full_text | confirmed |
| C-005 | Uykur et al. 2025 | full_text | confirmed |
| C-006 | Andrei et al. 2026 | full_text | confirmed |
| C-007 | Heißenbüttel et al. 2025 | full_text | confirmed |
| C-008 | Devereaux and Hackl 2007 | full_text | corrected |
| C-009 | Mondal et al. 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources were read as arXiv versions, not the published ones.
- Values from figures were read from rendered panels; no raw data were available.
- Citation verification covers the sources this review relies on (Appendix B). The paper's other references were checked only as records, or not at all, and statements the paper takes from them were not assessed.
- The multiphonon assignment of ref. [44] was not independently verified; no two-phonon calculation was done here.
- The symmetry and dispersion calculations are mine and were not run with the authors' code (not supplied).
