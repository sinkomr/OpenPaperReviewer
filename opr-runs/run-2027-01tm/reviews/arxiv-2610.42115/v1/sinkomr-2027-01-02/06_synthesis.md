# Review of "Observation of light-induced Haldane gap in graphene"

| | |
|---|---|
| Paper | arXiv:2610.42115v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time- and angle-resolved photoemission on exfoliated monolayer graphene pumped at 310 meV, and a gap at the K point that appears during circularly polarized pumping and not during linear pumping or after the pulse. The existence of that gap, its circular-only and overlap-only character, and its reading as a light-induced Haldane-type mass are supported by the data together with Floquet theory. Two things are weaker than written. The quoted size, 203 +/- 30 meV, depends on the choice of fit model. The Berry curvature and Chern topology are calculated, not measured, and the calculations shown are for a weaker drive than the experiment; at the stated experimental field the partial Chern number has no plateau at 1 in this review's recalculation. The single most important point is that "Chern state" is not demonstrated.

**In plain language.** The researchers shone strong twisted (circularly polarized) infrared light on a single sheet of carbon and saw an energy gap open while the light was on. That observation holds up. The exact size of the gap is less certain than stated. The further statement that the light turns graphene into a topological material rests on theory that was not worked out at the light strength used.

## 2. What the paper establishes

- A gap at the Dirac point during circular pumping (C-01, C-06), absent under linear pumping with the field parallel to the measured momentum (D-01) and absent 200 fs later (C-02, C-03, C-05).
- A link to dynamical time-reversal-symmetry breaking (D-02) and, with Floquet theory, to a Haldane-type mass (E-04, E-02).
- Floquet simulations at the stated field reproduce the spectra (C-09); an independent K-point calculation gives 0.216 eV.
- The gap has the same size for both helicities as far as the spectra show (D-04).
- No equivalent earlier observation was found (A-01).
- Methods done well: the polarization and delay controls, measured polarization purity (B-02), short probe pulses (B-04), and a gapless reference spectrum (B-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Chern topology is not shown for the experimental conditions (E-03, E-05, E-06, F-01, F-02, F-03, A-04)

No topological quantity is measured. Extended Data Fig. 1, which carries the +1/-1 plateau, is computed "with a weak pump field"; Fig. 5b marks a gap of about 0.09 eV, less than half the measured one, which corresponds to about 0.6e8 V/m rather than 1.0e8 V/m. This review recomputed the partial Chern number with a continuum Dirac Floquet model. At 1e7 V/m it reproduces the paper's plateau at 1 followed by 3. At 1.0e8 V/m it rises through 0.17 (Lambda = 0.01 1/A), 0.68 (0.015), 1.66 (0.02) and 2.15 (0.0235) with no plateau at 1, because the mass scale (0.016-0.022 1/A) is comparable to the one-photon resonance momentum (0.024 1/A). A Wilson-loop calculation agrees modulo 2, and a tight-binding version of the paper's Eq. (1) gives the same values. The paper argues that the low-energy topology stays clear despite higher-order resonances (p. 19), but at this field the first-order resonance already overlaps the mass region. This does not show that the irradiated bands are trivial; it shows that the stated low-energy Chern number of 1 is not what the model gives at the experimental drive. The statement that a gap observation would directly establish topology (p. 6) also does not hold, since a gap alone does not fix wavefunction geometry [C-004]. What the evidence supports: a time-reversal-breaking mass-type gap near K, expected by weak-drive theory to carry Berry curvature.

To resolve it: publish Berry curvature and partial Chern numbers at 1.0e8 V/m, restate the topological claim accordingly, and measure helicity-dependent circular dichroism at K and K'.

#### I-2: The gap value depends on the fit model (C-08)

At K the data show broad maxima near -0.17 and +0.2 to +0.35 eV with a dip between; the components at +/-0.10 eV that define the gap are not separate maxima. Refits of the plotted data points give an inner splitting of 0.27 eV with six Lorentzians (near-equal solutions from 0.20 to 0.32 eV), 0.28 eV with five and 0.37 eV with four peaks, with residuals close enough that the data do not choose firmly. The 30 meV uncertainty does not include this. Even within the six-peak model, which follows Floquet theory, the quoted value is at the low end of the acceptable range, so it should be given as conditional on that model and with a wider uncertainty. The refit used points read from the figure, so its numbers are approximate. To resolve it: fit the raw EDCs with stated constraints and report the spread across models.

## 4. Minor and cosmetic points

- B-03: the pump field cannot be checked. By the formula of the preprint of ref. 29 [C-001], 9.0 mJ/cm2 in 121 fs is 7.5e8 V/m in vacuum (5.3e8 V/m as a circular amplitude), so the quoted 1.0 +/- 0.2e8 V/m needs a transmission of 0.13-0.19; ref. 29 used 0.38 for SiC, which here would give 2.0-2.8e8 V/m. The substrate is not stated and the value may well be right: the measured gap corresponds to about 0.96e8 V/m if Floquet theory is assumed, and the existence, polarization and timing results do not use it. State substrate, index, spot size and factor, or calibrate in situ.
- A-02: ref. 24 is cited among detections of dressed states but reports that no Floquet-Bloch states are formed in its graphene experiment [C-005].
- C-04: suppression of intensity at K with pump timing is also expected from transfer into sidebands; no linear-pump trace is shown.
- C-07: the tick marks include fit components rather than visible maxima; p. 11 speaks of fitting peak positions, the Methods of fitting EDCs.
- D-03: the linear-pump cut has k parallel to E, where no avoided crossing is expected or seen.
- D-05: helicity independence does not separate a mass gap from hybridization gaps; momentum location and circular-only occurrence do.
- E-01: Eq. (2) gives 0.291 eV at the experimental beta of 0.685, against 0.216 eV exactly.
- Not stated: substrate, temperature, resolution, number of flakes. Figure 4 uses 10 mJ/cm2 and prints no gap values.

## 6. References

Refs. 26, 27, 33 and 34 support their use. Ref. 20 supports in part (weak, off-resonant drive). Ref. 29 supports in part (method and anisotropy, read as preprint). Ref. 32 supports in part (cavity setting). Ref. 24 contradicts the use made of it. Ref. 34 carries a correction whose text could not be reached. Refs. 12 and 40-42, read as preprints, are consistent with the background sentence that cites them [C-010; C-011; C-012; C-013]; the preprint of ref. 43 reports a light-induced topological state and shows no statement on time-reversal breaking [C-014]. Concurrent work not cited by the paper, arXiv:2610.39695 [C-004], reports circular dichroism in driven graphene; it was posted a day earlier and is noted only for context.

## 7. Methods

Controls are sound. Gaps: resolution, substrate and replication unstated; field derivation not reproducible; fit model not tested; topology not computed at experimental parameters; no deposited data or code.

## 8. What would settle the open questions

1. Berry curvature and C_Lambda at the experimental field (smallest item for I-1, no new data needed).
2. Refit of raw EDCs with constraints and model spread (I-2).
3. Substrate, spot size, Fresnel factor or in-situ field calibration (B-03).
4. Fluence series: quadratic scaling of the K-point gap with field.
5. Circular-dichroism TrARPES at K and K'.
6. A second flake; a second linear polarization; R3 under linear pumping.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Novelty of the observation | established |
| C-01: Existence of the light-induced gap | established |
| C-05: Timing of the gap | established |
| D-01: Circular-only gap | established |
| D-02: Link to time-reversal breaking | established |
| E-04: Identification with the Haldane mass | established |
| E-05: Berry curvature and Chern topology | established in part |
| E-06: Haldane mass and low-energy topology | established in part |
| F-01: Creation of a Floquet Chern state | established in part |
| F-02: Graphene driven into a Chern state | established in part |
| F-03: Route to engineering symmetry and topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Novelty of the observation | 2 | Supported | none | Medium |
| A-02 | Prior detections of dressed states | 1 | Partially Supported | Minor | High |
| A-03 | What transport and photocurrents probe | 1 | Supported | none | Medium |
| A-04 | A gap alone does not establish topology | 3 | Unsupported | Major | High |
| A-05 | The theoretical proposal | 1 | Supported | none | High |
| B-01 | Gapless reference sample | 1 | Supported | none | Medium |
| B-02 | Pump polarization purity | 1 | Supported | none | Medium |
| B-03 | Pump field at the sample | 2 | Unsupported | Minor | Medium |
| B-04 | Time resolution | 1 | Supported | none | High |
| C-01 | Existence of the light-induced gap | 3 | Supported | none | Medium |
| C-02 | Recovery after the pulse | 1 | Supported | none | High |
| C-03 | Confinement to overlap | 2 | Supported | none | High |
| C-04 | What the Dirac-point suppression shows | 2 | Partially Supported | Minor | Medium |
| C-05 | Timing of the gap | 2 | Supported | none | Medium |
| C-06 | Suppression at K at overlap | 2 | Supported | none | Medium |
| C-07 | Extraction of the dispersion | 2 | Partially Supported | Minor | Medium |
| C-08 | Gap magnitude and its uncertainty | 2 | Partially Supported | Major | Medium |
| C-09 | Calculation reproduces the spectra | 2 | Supported | none | Medium |
| D-01 | Circular-only gap | 3 | Supported | none | Medium |
| D-02 | Link to time-reversal breaking | 3 | Supported | none | Medium |
| D-03 | Avoided crossings under linear pumping | 1 | Unsupported | Minor | Medium |
| D-04 | Helicity independence of the size | 2 | Supported | none | Medium |
| D-05 | What distinguishes the mass gap | 2 | Partially Supported | Minor | High |
| E-01 | High-frequency gap formula | 1 | Partially Supported | Minor | High |
| E-02 | Berry curvature sign in the two valleys | 1 | Supported | none | High |
| E-03 | Chern plateau at the experimental field | 3 | Partially Supported | Major | High |
| E-04 | Identification with the Haldane mass | 2 | Supported | none | Medium |
| E-05 | Berry curvature and Chern topology | 3 | Partially Supported | Major | High |
| E-06 | Haldane mass and low-energy topology | 3 | Partially Supported | Major | High |
| F-01 | Creation of a Floquet Chern state | 3 | Partially Supported | Major | High |
| F-02 | Graphene driven into a Chern state | 3 | Partially Supported | Major | High |
| F-03 | Route to engineering symmetry and topology | 2 | Partially Supported | Major | Medium |
| F-04 | Earlier platforms | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Wang et al., Observation of Floquet-induced gap in graphene, arXiv:2603.28725 (2026) | full_text | confirmed |
| C-002 | T. Kitagawa, T. Oka, A. Brataas, L. Fu, E. Demler, Transport properties of nonequilibrium systems under the application of light: photoinduced quantum Hall insulators without Landau levels, Phys. Rev. B 84, 235108 (2011) | full_text | confirmed |
| C-003 | M. Merboldt et al., Observation of Floquet states in graphene, Nat. Phys. 21, 1093 (2025) | full_text | confirmed |
| C-004 | S. Fragkos et al., Observation of light-induced topological state in graphene, arXiv:2610.39695 (2026) | full_text | confirmed |
| C-005 | S. Aeschlimann et al., Survival of Floquet-Bloch states in the presence of scattering, Nano Lett. 21, 5028 (2021) | full_text | confirmed |
| C-006 | D. Choi et al., Observation of Floquet-Bloch states in monolayer graphene, Nat. Phys. 21, 1100 (2025) | full_text | confirmed |
| C-007 | J. W. McIver et al., Light-induced anomalous Hall effect in graphene, Nat. Phys. 16, 38 (2020) | full_text | confirmed |
| C-008 | D. M. B. Lesko et al., Optical control of electrons in a Floquet topological insulator, Nat. Phys. (2026) | full_text | confirmed |
| C-009 | H. Liu, F. Troisi, H. Huebener, S. Latini, A. Rubio, Cavity-mediated electron-electron interactions: renormalizing Dirac states in graphene, Sci. Adv. 11, eadz1855 (2025) | full_text | confirmed |
| C-010 | Y. H. Wang, H. Steinberg, P. Jarillo-Herrero, N. Gedik, Observation of Floquet-Bloch states on the surface of a topological insulator, Science 342, 453 (2013) | full_text | confirmed |
| C-011 | G. Jotzu et al., Experimental realization of the topological Haldane model with ultracold fermions, Nature 515, 237 (2014) | full_text | confirmed |
| C-012 | M. C. Rechtsman et al., Photonic Floquet topological insulators, Nature 496, 196 (2013) | full_text | confirmed |
| C-013 | N. Bielinski et al., Floquet-Bloch manipulation of the Dirac gap in a topological antiferromagnet, Nat. Phys. 21, 458 (2025) | full_text | confirmed |
| C-014 | F. Chassot et al., Floquet topological state induced by light-driven band inversion in SnTe, Nat. Phys. 22, 1282 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data were not available; fit tests used points digitized from Fig. 3, and field and gap numbers from Figs. 4-5 were read from plots.
- The Chern-number recalculation uses a continuum Dirac model near K, checked with this review's own tight-binding implementation (the authors' code was not available), and does not address the Brillouin-zone Chern number.
- Refs. 12, 20, 26, 27, 29, 32, 33, 34 and 40-43 were read as preprints. Ref. 34's correction was not read. Refs. 11, 23, 25, 28, 30 and most background references were not opened.
- The novelty search was limited to web and arXiv searches on 2027-01-02.
