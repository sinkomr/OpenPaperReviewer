# Review of "Suppressing Majorana Hybridization in Atomically Assembled Cr Chains on β-Bi2Pd"

| | |
|---|---|
| Paper | arXiv:2610.29446, v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds Cr chains of 4, 5, 8 and 12 atoms on β-Bi2Pd, measures their in-gap spectra and models them with a Green-function calculation. It concludes that the long chain is a topological Shiba chain whose end modes are localized over about three sites, so that their hybridization is strongly suppressed. The measurements show a real evolution with length, a soft dip at zero bias in the middle of Cr12 and zero-bias weight concentrated near its ends. They do not yet show a gap closing and reopening, a suppressing regime or a topological phase: one chain has separated end weight, the energy width of the features is about 0.2 mV, and no perturbation or length test excludes ordinary sub-gap states. The most specific problem is the quoted length: the splitting is computed, not measured, and the formula applied to it uses the host electron velocity that the paper itself says does not apply to the Shiba band.

**In plain language.** The authors placed magnetic atoms in a row on a superconductor and saw a signal at both ends of the longest row. Such a signal is expected from the sought-after Majorana states, but it can also arise for more ordinary reasons. The data are interesting and fit the hoped-for picture in part, but they do not yet single it out. The number given for how tightly the states sit at the ends comes from a calculation using a formula under conditions it was not made for.

## 2. What the paper establishes

- Chains of four lengths were assembled and measured atom by atom (A-01, A-02).
- Cr4 has low-energy weight near zero bias with no resolved mini-gap (B-01).
- Cr12 has a soft zero-bias dip between in-gap maxima at mid-chain (B-03) and zero-bias maxima near both ends, within the width of the features (B-04, D-01). The end-weighted profile is shown directly and is the clearest result.
- A model with a 6 % gradient in exchange coupling reproduces the imbalance between the ends (D-02, D-03).
- The model has opposite transverse spin near the two ends at zero energy (C-03).
- The microwave maps follow the expected photon-assisted redistribution at small drive (D-05, D-07). The simultaneous Tien–Gordon simulations in Fig. S4 are a useful consistency test.
- The cited prior work does predict end modes from about eight atoms in this system (A-06), and Mn/Nb chains do show oscillating end-state energies (A-04).

## 3. Main problems

### 3.1 Critical

None. Each headline claim that does not stand as written survives in a narrower form.

### 3.2 Major

#### I-1: The quoted localization length is not established by the splitting (E-02, E-03, E-05, F-03)

The splitting δε = 16.8 µeV is from the calculation at 5 µeV broadening; its spectrum is not shown. Eq. (1) is then evaluated with the free-electron mass and the host kF, although p. 3 states that the Shiba-band velocity is strongly renormalized. The source of the expression states that mass and wave vector are those of the wire band (arXiv:1211.0539, C-002). Smaller points: with δε = 16.8 µeV, the peak separation as p. 3 defines it, Eq. (1) gives 11.1 Å; it returns 10.4 Å, close to the quoted value, if half the separation is meant, and the paper should say which. cos(kF L) is 0.86, not 1, and 12 atoms span 52 Å, not 57 Å. Each of these moves ξM by less than 10 %. The prefactor matters much more: a rough estimate by this review with a gap-scale prefactor, δε ≈ 2Δ e^(−nL/ξ) (Δ = 84–204 µeV, n = 1 or 2, δε = 8.4 or 16.8 µeV), gives 15–50 Å. That estimate is heuristic and shows only that one splitting at one length does not fix ξ. The value is therefore not independent support for velocity renormalization (E-05). What does support a short length is the profiles themselves, which fall off within roughly 5–10 Å of their maxima (E-03). Resolution: compute the splitting against length, or fit the decay of the computed end wave function.

#### I-2: A gap closing and reopening is not shown (B-02, B-05)

Only Cr4, Cr5, Cr8 and Cr12 were measured. The centre weight lies within about 0.1 mV of zero for the first three, against feature widths near 0.2 mV, and Cr4 has no resolved gap that could then close. The clear change is between Cr8, filled at the centre, and Cr12, dipped. A finite-chain level moving with length gives the same pattern. Resolution: a dense length series beyond 12 with line spectra and fitted peak energies.

#### I-3: Suppressed hybridization, topology and the contrast with Nb chains rest on one long chain (F-01, F-02, F-05, E-06)

End weight at zero bias in one Cr12 chain can come from Majorana modes with small overlap, from a node of an oscillating splitting, from YSR states of the differently coordinated end atoms, or from partially separated trivial states. No length, defect or perturbation test distinguishes these; such tests exist for chains (arXiv:2211.00561) and the risk is documented (arXiv:1711.06256). A contrast with the length-dependent splitting of Mn/Nb chains needs a length dependence here. Resolution: longer chains and local perturbation of one end.

#### I-4: The calculation supports less than stated (A-03, C-01, C-02, C-04, C-06)

- J = 2.5 eV is called a fit to the single-adatom spectrum. The cited paper, read as arXiv:2104.06171, gives about 2 eV from single-Cr fits and adopts 2.5 eV as the value for the topological phase (C-003).
- At the Cr12 centre the computed map has one of its strongest lines near −0.11 meV, where the data have a dip with maxima near ±0.25 mV. The computed gap is 84 µeV at the αR used, against 204 µeV. Linewidth and tip path do not account for that difference.
- A spin-down level crosses zero in the model. No invariant, bulk spectrum or particle–hole decomposition is given, so a finite-chain level crossing is not excluded. The αR scan has the same limit.

Resolution: show the single-atom fit, scan J, compute the infinite-chain bands and invariant, and overlay broadened spectra on data.

#### I-5: Zero-energy character under the asymmetry is not shown (D-08)

The statement that the asymmetric end state keeps its zero energy has only a zero-energy profile behind it, and refs. 18 and 31 concern trivial states (C-008, C-009).

#### I-6: The energy scale called the topological gap, and the summary of evidence (D-04, F-04)

204 ± 50 µeV is compatible with the in-gap maxima at about ±0.25 mV, but no procedure or error budget is given, and calling it topological presumes I-3. The closing summary counts computed quantities among the observations.

## 4. Minor and cosmetic points

- A-05: ref. 20 is cited for a predicted suppression of moiré oscillation on Bi2Pd and for its observed absence with Cr. The version read (arXiv:2203.05934v1) mentions neither Bi2Pd nor Cr; the published version was not opened (C-004). The end profiles do not depend on it, and ξM changes by about 2 % with cos(kF L) = 0.86.
- A-07: ref. 32 reports Fermi velocities, not kF; the model uses vF = 0.15 a.u. while Eq. (1) uses 0.18.
- C-05: the electron–hole balance of the end modes is not plotted.
- C-07: the computed gap is larger at 2.5 than at the estimated 1.8 eV·Å.
- D-06: the atom-3 microwave map leans to negative bias at higher drive.
- D-09: the Dynes simulation does not reproduce the central rise under microwave drive.
- E-01: no figure of the computed splitting. E-04: "very good agreement" is unfitted.
- Cosmetic: the main text cites Fig. S5 for the maps shown in Fig. S4; S8 refers to "Fig. 4" for microwave data; S6 refers to "Fig. 3" for the edge asymmetry; "Cr ∗ 12" and "V ∗ RF" are typesetting errors; refs. 11 and 33 are the same work as article and preprint; the arXiv listing abstract has many typing errors.

## 6. References

Refs. 11 and 10 support their use. Ref. 23 supports the earlier prediction but not J = 2.5 eV as a single-atom fit. Ref. 19 gives the form of Eq. (1) for a wire band; ref. 24 supports velocity renormalization as a mechanism, not a number here; ref. 32 supports only a velocity equal in number to the quoted kF. Ref. 20, in the preprint read, does not support its use. Refs. 18 and 31 do not show that zero energy is preserved here. Das Sarma et al. (arXiv:1211.0539), which states the conditions on Eq. (1), is not cited.

## 7. Methods

Sound: controlled assembly, direct real-space zero-bias profiles, raw and subtracted spectra shown together, an αR sensitivity scan, and Tien–Gordon checks of the microwave maps. Gaps: energy resolution and setpoints not stated; one chain per length; no line spectra at the ends; model parameters not shown to be fitted; no uncertainty on the localization length; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Major findings, in order:

1. Cr chains at every length up to well beyond 12, with end and centre line spectra and fitted energies.
2. Local perturbation of one end of a long chain, watching both ends.
3. Infinite-chain band structure and invariant at stated J and αR, with the single-atom fit shown.
4. Computed splitting against length, or decay fits, replacing Eq. (1) with host parameters.

Then: superconducting-tip spectra of the end states; convolved theory–data overlays; data and code deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: short-localization-length regime suppresses hybridization | established in part |
| B-05: length-driven closing and reopening | established in part |
| B-02: gap closes at the fifth atom | established in part |
| B-03: gap at the Cr12 centre | established |
| B-04: zero-bias resonances at both ends | established |
| D-01: end-localized zero-bias weight | established |
| C-01: calculations reproduce the evolution | established in part |
| C-04: electron–hole exchange across the transition | established in part |
| E-03: localization of about three sites | established in part |
| F-02: topological Shiba-chain regime | established in part |
| F-03: explains stability of end modes | established in part |
| F-05: material route to suppression | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Chains built atom by atom in clean regions | 1 | Supported | — | Medium |
| A-02 | Normal tip: dI/dV probes sample LDOS | 1 | Supported | — | High |
| A-03 | Terms fitted to single-adatom spectrum | 1 | Contradicted | Major | High |
| A-04 | Mn/Nb end-state energies oscillate | 1 | Supported | — | High |
| A-05 | Bi2Pd predicted to suppress moiré splitting | 2 | Unsupported | Minor | Medium |
| A-06 | End modes predicted beyond about 8 atoms | 1 | Supported | — | High |
| A-07 | kF ≃ 0.18 a0⁻¹ from ref. 32 | 2 | Partially Supported | Minor | Medium |
| B-01 | Cr4: weight near zero, no resolved gap | 1 | Supported | — | High |
| B-02 | Gap closes at the fifth atom | 3 | Partially Supported | Major | Medium |
| B-03 | Zero-centred gap at Cr12 centre | 2 | Supported | — | High |
| B-04 | Zero-bias resonances at both ends | 2 | Supported | — | Medium |
| B-05 | Length-driven closing and reopening | 3 | Partially Supported | Major | Medium |
| C-01 | Calculations reproduce the evolution | 2 | Partially Supported | Major | High |
| C-02 | Differences due to linewidth and tip path | 2 | Unsupported | Major | Medium |
| C-03 | Opposite transverse spin at the two ends | 2 | Supported | — | Medium |
| C-04 | Electron–hole exchange across the closing | 2 | Partially Supported | Major | Medium |
| C-05 | Electron–hole balance at zero energy | 2 | Unsupported | Minor | Medium |
| C-06 | Rashba-driven topological transition | 2 | Unsupported | Major | Medium |
| C-07 | Gap maximum near estimated αR | 2 | Partially Supported | Minor | Medium |
| D-01 | End-localized zero-bias weight | 2 | Supported | — | High |
| D-02 | J gradient reproduces asymmetry | 1 | Supported | — | Medium |
| D-03 | Small coupling variation suffices | 2 | Supported | — | Medium |
| D-04 | Gap of 204 ± 50 µeV | 2 | Partially Supported | Major | Medium |
| D-05 | End peak under small RF drive | 2 | Supported | — | Medium |
| D-06 | RF maps symmetric in bias | 1 | Partially Supported | Minor | Medium |
| D-07 | RF redistribution consistent with broadening | 2 | Supported | — | Medium |
| D-08 | Zero-energy character preserved | 2 | Unsupported | Major | High |
| D-09 | Dynes simulation matches RF data | 2 | Partially Supported | Minor | High |
| E-01 | Computed splitting 16.8 µeV | 1 | Cannot Evaluate | Minor | Medium |
| E-02 | ξM ≃ 10.5 Å from the splitting | 2 | Unsupported | Major | High |
| E-03 | Localization of three sites | 2 | Partially Supported | Major | Medium |
| E-04 | Very good agreement with Fig. 4b | 2 | Partially Supported | Minor | Medium |
| E-05 | Consistent with velocity renormalization | 2 | Unsupported | Major | High |
| E-06 | Regime distinct from Nb chains | 2 | Unsupported | Major | High |
| F-01 | Short-ξ regime suppresses hybridization | 3 | Partially Supported | Major | Medium |
| F-02 | Long chains are topological | 3 | Partially Supported | Major | Medium |
| F-03 | Explains stability of end modes | 2 | Partially Supported | Major | Medium |
| F-04 | Combined evidence, not a single peak | 2 | Partially Supported | Major | High |
| F-05 | Material route to suppression | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Aguado, Majorana quasiparticles in condensed matter, Riv. Nuovo Cimento 40, 523 (2017) (doi:10.1393/ncr/i2017-10141-9) | full_text | confirmed |
| C-002 | S. Das Sarma, J. D. Sau, T. D. Stanescu, Splitting of the zero-bias conductance peak as smoking gun evidence for the existence of the Majorana mode in a superconductor-semiconductor nanowire, Phys. Rev. B 86, 220506 (2012) (doi:10.1103/PhysRevB.86.220506) | full_text | confirmed |
| C-003 | C. Mier et al., Atomic manipulation of in-gap states in the β-Bi2Pd superconductor, Phys. Rev. B 104, 045406 (2021) (doi:10.1103/PhysRevB.104.045406) | full_text | confirmed |
| C-004 | C. Mier, D.-J. Choi, N. Lorente, Moiré dispersion of edge states in spin chains on superconductors, Phys. Rev. Research 4, L032010 (2022) (doi:10.1103/PhysRevResearch.4.L032010) | full_text | confirmed |
| C-005 | E. Herrera et al., Magnetic field dependence of the density of states in the multiband superconductor β-Bi2Pd, Phys. Rev. B 92, 054507 (2015) (doi:10.1103/PhysRevB.92.054507) | full_text | confirmed |
| C-006 | Y. Peng, F. Pientka, L. I. Glazman, F. von Oppen, Strong localization of Majorana end states in chains of magnetic adatoms, Phys. Rev. Lett. 114, 106801 (2015) (doi:10.1103/PhysRevLett.114.106801) | full_text | confirmed |
| C-007 | L. Schneider et al., Precursors of Majorana modes and their length-dependent energy oscillations probed at both ends of atomic Shiba chains, Nature Nanotechnology 17, 384 (2022) (doi:10.1038/s41565-022-01078-4) | full_text | confirmed |
| C-008 | L. Schneider et al., Probing the topologically trivial nature of end states in antiferromagnetic atomic chains on superconductors, Nature Communications 14, 2742 (2023) (doi:10.1038/s41467-023-38369-w) | full_text | confirmed |
| C-009 | C. Moore, T. D. Stanescu, S. Tewari, Two-terminal charge tunneling: Disentangling Majorana zero modes from partially separated Andreev bound states in semiconductor-superconductor heterostructures, Phys. Rev. B 97, 165302 (2018) (doi:10.1103/PhysRevB.97.165302) | full_text | confirmed |
| C-010 | O. Peters et al., Resonant Andreev reflections probed by photon-assisted tunnelling at the atomic scale, Nature Physics 16, 1222 (2020) (doi:10.1038/s41567-020-0972-z) | full_text | confirmed |
| C-011 | L. Schneider et al., Topological Shiba bands in artificial spin chains on superconductors, Nature Physics 17, 943 (2021) (doi:10.1038/s41567-021-01234-y) | full_text | confirmed |
| C-012 | M. Rossner and K. M. Yamada, What's in a picture? The temptation of image manipulation, Journal of Cell Biology 166, 11 (2004) (doi:10.1083/jcb.200406019) | metadata | unverified |
| C-013 | M. R. Munafò et al., A manifesto for reproducible science, Nature Human Behaviour 1, 0021 (2017) (doi:10.1038/s41562-016-0021) | metadata | unverified |
| C-014 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) (doi:10.1038/sdata.2016.18) | metadata | unverified |
| C-015 | M. B. Nuijten et al., The prevalence of statistical reporting errors in psychology (1985-2013), Behavior Research Methods 48, 1205 (2016) (doi:10.3758/s13428-015-0664-2) | metadata | unverified |
| C-016 | E. M. Bik et al., The prevalence of inappropriate image duplication in biomedical research publications, mBio 7, e00809-16 (2016) (doi:10.1128/mBio.00809-16) | metadata | unverified |
| C-017 | N. Percie du Sert et al., The ARRIVE guidelines 2.0, PLoS Biology 18, e3000410 (2020) (doi:10.1371/journal.pbio.3000410) | metadata | unverified |
| C-018 | J. P. A. Ioannidis, Why most published research findings are false, PLoS Medicine 2, e124 (2005) (doi:10.1371/journal.pmed.0020124) | metadata | unverified |
| C-019 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) (doi:10.59161/JCGM100-2008E) | metadata | unverified |
| C-020 | K. S. Button et al., Power failure: why small sample size undermines the reliability of neuroscience, Nature Reviews Neuroscience 14, 365 (2013) (doi:10.1038/nrn3475) | metadata | unverified |
| C-021 | J. P. Simmons et al., False-positive psychology, Psychological Science 22, 1359 (2011) (doi:10.1177/0956797611417632) | metadata | unverified |
| C-022 | J. B. Carlisle, Data fabrication and other reasons for non-random sampling in 5087 randomised, controlled trials, Anaesthesia 72, 944 (2017) (doi:10.1111/anae.13938) | metadata | unverified |
| C-023 | American Statistical Association, statement on statistical significance and p-values, press release (2016) | metadata | unverified |
| C-024 | D. Sticlet, C. Bena, P. Simon, Spin and Majorana Polarization in Topological Superconducting Wires, Phys. Rev. Lett. 108, 096802 (2012) (doi:10.1103/PhysRevLett.108.096802) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 20 was read only as arXiv:2203.05934v1 (publisher returned HTTP 403, repository handle did not resolve); the A-05 finding rests on the preprint.
- Refs. 19, 23, 24, 28, 32, 10, 18, 31, 39 and arXiv:1211.0539 were read as preprints.
- Refs. 37, 38, 41 and 22 were not deep-dived; most other references were checked only as records.
- No raw data or code is available. Values read from plots carry the stated reading uncertainties.
- The benchmark sources of the methods checklist (C-012 to C-023) were checked as records at most and not opened; statements in the methods notes that cite them are unverified.
- The estimate of 15–50 Å in I-1 is this review's heuristic, not a calculation of the model.
