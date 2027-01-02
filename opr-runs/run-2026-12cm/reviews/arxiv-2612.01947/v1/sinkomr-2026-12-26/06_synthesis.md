# Review of "Effect of high strain-rate on the microstructure and microhardness of metastable austenitic steel 321: A case of the Taylor impact test"

| | |
|---|---|
| Paper | arXiv:2612.01947v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Taylor impact tests on steel 321 rods at 120-245 m/s, with hardness, microscopy, diffraction, annealing and a simulation. The hardness rise near the impact face (about 1900 to 3800 MPa), the twins, the broken-up δ-ferrite and the softening on annealing at 800°C are shown. Several headline statements are not: that martensite formed at every velocity, that the hardness dip shows dynamic recrystallization, that the fastest sample is softest after annealing, and that the measured hardening is more localized at high velocity (only the simulation shows that). The main reasons are that the text and the paper's own figures disagree in places, and in the martensite case the measurement that could decide it (magnetometry) is described but not reported.

**In plain language.** Steel rods were fired at a hard target and then examined. They clearly got harder where they hit. Whether a new magnetic crystal form appeared, and whether new grains grew during the impact, has not been shown. Some numbers in the text do not match the graphs.

## 2. What the paper establishes

- Hardness near the impact face roughly doubles (A-01, A-02), with linear axial profiles to first order (A-06).
- Twins form (B-02), a shear band is seen at 245 m/s (B-07), δ-ferrite is fragmented near the face at the velocities imaged (B-08), no cracks are seen (B-14), and no ultrafine austenite appears (E-04).
- Slip and twinning are the indicated hardening mechanisms, though their shares are not measured (E-03).
- Annealing at 800°C recrystallizes and softens the deformed end (C-02, C-03), giving fine grains (C-07). The HV profiles after annealing are a useful probe of how far stored strain reaches.
- The simulation maps are shown with scales; its strain rates and its qualitative match with hardness stand as model results (D-03, D-05).

## 3. Main problems

### 3.1 Critical

#### I-1: Martensite at all velocities is not shown, and its cause is not shown (B-03, E-05, B-05)

The evidence is one weak α(110) XRD shoulder (Fig. 4) whose height does not follow velocity. The steel already contains bcc δ-ferrite, which gives a line at nearly the same angle. The Discussion says EBSD "revealed no martensite formation up to 245 m/s" (p.17), and the phase map has only isolated α points. Magnetic phase analysis is described (p.6) but no reading appears, nor any source for "not exceeding 5%". The attribution to a triaxial stress state has no computed stress state behind it. Some α' is physically plausible: it forms in this alloy under dynamic compression, though less than at low rate [C-001]. Resolution: magnetometry on same-section samples before and after impact.

#### I-2: Dynamic recrystallization is inferred from a hardness dip (E-01, A-07)

Read from Fig. 7, the dips below the fitted lines are about 220, 170 and 155 MPa at 230, 245 and 120 m/s, not 600-700 MPa, and the 245 m/s dip is about the same as the 120 m/s one. No EBSD or grain measurement of the dip region before annealing shows new grains. The simulated heating is about 200 K and greatest at the face, not at 2 mm. Recovery, uneven strain from the inclined, bent impact, and scatter are not excluded. Resolution: EBSD of zone D against zone B and as-received steel.

### 3.2 Major

#### I-3: The fastest sample is not the softest after annealing (C-04)

Fig. 14 shows about 2030 MPa at the face for 165 m/s and 2220 MPa for 245 m/s, and the 165 m/s curve stays at or below the 245 m/s one over the first 3 mm. What stands is that the 245 m/s sample is softer than the 120 m/s one (2440 MPa). Either the labels or the abstract needs correction.

#### I-4: Localization at high rate is shown only in the simulation (E-02)

The four measured hardness slopes are nearly equal (59-73 MPa/mm) and no low-strain-rate test was made. The simulation does show strain falling from the face more steeply at 245 than at 120 m/s (Fig. A2), and the claim holds in that model form only.

#### I-5: Statements about the dip and annealing that the figures narrow or contradict (A-07, C-01, C-06)

The dip is not 600-700 MPa below the trend (see I-2). "No significant change" at 600-700°C sits beside recrystallization at 700°C reported in the body (C-01). The 245 m/s annealed profile ends at 9.5 mm still rising, so a maximum at about 11 mm was not measured; the outward trend with velocity does stand (C-06).

#### I-6: Simulated strain, temperature and constants need their inputs and checks (D-01, D-02, D-04)

The 70% strain is the top of the plot scale, and p.18 calls it experimental as well as modelled although no strain measurement is shown. The temperature map is clipped at 500 K; its top band covers rises of 188-205 K or more, so "about 200 K" is shown but not "did not exceed". The Johnson-Cook constants come with no fit residual, reference strain rate or melting temperature, and C = 0.2 is far above the published value the paper lists beside it (not checked at source). With an assumed reference rate of 1 /s it implies a flow stress near 4 GPa at 0.7 strain, against about 1.3 GPa suggested by the hardness.

#### I-7: No measurement of the martensite fraction is shown (B-05)

"Not exceeding 5%" has no reported measurement behind it; magnetometry is described but not reported.

## 4. Minor and cosmetic points

- A-03: comparison value from a source that could not be opened.
- A-04: hardness at 10-12 mm is 2700-3200 MPa, not the as-received 1882 MPa.
- A-05: Fig. 7 gives about 2710 MPa at 10 mm (120 m/s), not 2500-2580.
- B-04, B-06, B-09, B-10, B-11: EBSD phase map at one velocity; twin fraction, HAGB distributions and reference lattice parameter not shown; no 120 m/s ferrite image.
- B-12: FWHM is not monotonic in Fig. 12. B-13: instrumental broadening not stated.
- C-05: face hardness after 800°C differs by about 400 MPa between velocities.
- Cosmetic: "235 m/s" in Fig. 16 (not a test velocity); "Fig. 10" for Fig. 14 and "mm/s" on p.18; Table A1 column headed [91] for [98]; references 59 and 62 share a title and [59]'s DOI is a different paper; Appendix cites Fig. 5 for HV(x).

## 6. References

[22] (Sci. Rep. 2019) was read in full and also reports martensite under dynamic compression of this alloy [C-001]. It does not support the paper's use of it on p.2: it found compressed specimens more corrosion-resistant than undeformed ones, not less. [98], [86] and [20] were read as abstracts only; [21] and [46] only as records; [23] was not reached. Statements resting on [20], [21], [23], [46] and [86] are unverified.

## 7. Methods

Full hardness profiles with error bars, a measured baseline and simulation maps with scales are sound practice and allow checking. Gaps: unreported magnetometry, no replicate specimens or error-bar definition, no recrystallized fractions, an under-specified constitutive fit, data only on request.

## 8. What would settle the open questions

1. (Smallest set for I-1) Report magnetometry or feritscope values for as-received and each impacted sample.
2. (I-2) EBSD with orientation spread for zones B and D before annealing.
3. (I-3, I-4) Publish the profile data with replicate specimens, and check the Fig. 14 labels; measure diameter against distance for each rod.
4. State ε̇0, Tm and the fit residuals; give unclipped temperature and strain maxima.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Hardness rise near impact | established |
| A-03: Comparison with UFG steel | not established |
| B-02: Deformation twins induced | established |
| B-03: Martensite at every velocity | not established |
| B-07: Shear bands only at 245 m/s | established |
| B-08: Delta-ferrite refinement | established |
| C-01: No change at 600-700°C | established in part |
| C-02: Recrystallization at 800°C | established |
| C-03: Softening in the impact zone | established |
| C-04: Lowest hardness at 245 m/s | established in part |
| C-06: Position of the maximum | established in part |
| D-01: Plastic strain reaches 70% | established in part |
| D-02: Temperature stays below 200°C | established in part |
| D-04: Johnson-Cook parameters | established in part |
| E-01: Dynamic recrystallization | not established |
| E-02: Localization versus strain rate | established in part |
| E-03: Primary mechanisms | established |
| E-04: No significant grain refinement | established |
| E-05: Martensite caused by triaxial stress | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | As-received baseline | 1 | Supported | none | Medium |
| A-02 | Hardness rise near impact | 1 | Supported | none | High |
| A-03 | Comparison with UFG steel | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Far-field hardness equals baseline | 1 | Contradicted | Minor | Medium |
| A-05 | 120 m/s value at 10 mm | 1 | Contradicted | Minor | High |
| A-06 | Linear core profiles | 1 | Supported | none | High |
| A-07 | Size of the dip at 1.5-2.5 mm | 2 | Contradicted | Major | High |
| B-01 | No alpha phase before impact | 1 | Supported | none | Medium |
| B-02 | Deformation twins induced | 1 | Supported | none | Medium |
| B-03 | Martensite at every velocity | 2 | Unsupported | Critical | Medium |
| B-04 | EBSD finds no martensite | 1 | Partially Supported | Minor | Medium |
| B-05 | Martensite fraction at most 5% | 2 | Cannot Evaluate | Major | High |
| B-06 | Twin fraction and grain shape | 1 | Unsupported | Minor | Medium |
| B-07 | Shear bands only at 245 m/s | 2 | Supported | none | Medium |
| B-08 | Delta-ferrite refinement | 1 | Supported | none | Medium |
| B-09 | Ferrite fragmentation at 120 m/s | 1 | Unsupported | Minor | High |
| B-10 | Grain-boundary character | 1 | Cannot Evaluate | Minor | Medium |
| B-11 | Austenite lattice expansion | 1 | Unsupported | Minor | Medium |
| B-12 | Peak width monotonic in velocity | 1 | Contradicted | Minor | High |
| B-13 | Lattice microstrain | 1 | Partially Supported | Minor | Medium |
| B-14 | No microcracks | 1 | Supported | none | Medium |
| C-01 | No change at 600-700°C | 1 | Partially Supported | Major | High |
| C-02 | Recrystallization at 800°C | 1 | Supported | none | Medium |
| C-03 | Softening in the impact zone | 1 | Supported | none | High |
| C-04 | Lowest hardness at 245 m/s | 2 | Partially Supported | Major | High |
| C-05 | Velocity and recrystallized hardness at the face | 1 | Contradicted | Minor | High |
| C-06 | Position of the maximum | 2 | Partially Supported | Major | High |
| C-07 | Recrystallized grain size | 1 | Supported | none | Medium |
| D-01 | Plastic strain reaches 70% | 2 | Partially Supported | Major | Medium |
| D-02 | Temperature stays below 200°C | 2 | Partially Supported | Major | Medium |
| D-03 | Strain rates | 1 | Supported | none | Medium |
| D-04 | Johnson-Cook parameters | 2 | Partially Supported | Major | Medium |
| D-05 | Calculated yield strength follows hardness | 1 | Supported | none | Medium |
| E-01 | Dynamic recrystallization | 3 | Unsupported | Critical | Medium |
| E-02 | Localization versus strain rate | 2 | Partially Supported | Major | Medium |
| E-03 | Primary mechanisms | 2 | Supported | none | Medium |
| E-04 | No significant grain refinement | 1 | Supported | none | Medium |
| E-05 | Martensite caused by triaxial stress | 2 | Unsupported | Critical | High |
| E-06 | Rate dependence from the literature | 1 | Supported | none | Medium |
| E-07 | Novelty | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tiamiyu et al., Sci. Rep. 2019 [22] | full_text | confirmed |
| C-002 | Čilliková et al., Materials 18, 3714 (2025), strain rate and martensite in AISI 321 | abstract | confirmed |
| C-003 | Borodin et al. 2014 [86] | abstract | unverified |
| C-004 | Bragov et al. 2015 [98] | abstract | confirmed |
| C-005 | Järvenpää et al. 2020 [20] | abstract | unverified |
| C-006 | Beese and Mohr 2011 [46] | metadata | unverified |
| C-007 | Sohrabi et al. 2020 [21] | metadata | unverified |
| C-008 | Zotov et al. 2025 [23] | none | unverified |

## Appendix C: Limits of this review

- Several publisher hosts were blocked or returned 503; [20], [21], [23], [46], [86] and [98] were not read in full.
- Raw profiles, diffractograms, magnetometry and simulation inputs are not available.
- Values were read from figures, about ±30-40 MPa for hardness.
- Ad hoc checklist items have no opened benchmark and are unverified judgement.
- The search for prior Taylor-impact work was short.
