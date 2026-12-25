# Review of "Mn–Cr dopant association in dilute co-doped ZnAl2O4 revealed by combined EPR and optical spectroscopy"

| | |
|---|---|
| Paper | arXiv:2610.14262v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that Mn and Cr in ZnAl2O4 powders form an exchange-coupled, edge-sharing complex that brightens Cr3+ emission without energy transfer, obeys mass action and dissolves into EPR-silent species at high Mn. The measurements show that Mn co-doping changes both the optical and EPR signals: the Cr excitation band shifts red, the Mn2+ sextet and Mn emissions pass through maxima, and the narrow Cr EPR line drops. The complex itself is not established. The main reason is internal: in the high-Cr series the Cr EPR line falls by 64 % at a Mn content that could pair with at most a quarter of the Cr (E-11), so the lost signal does not count pairs, and the mass-action description built on that count is not established (E-02).

**In plain language.** The researchers added two kinds of metal atoms to a ceramic powder and saw its red glow change. They propose that the two atoms sit side by side and act as one unit. The data show that something changes when both are present, but not that they pair up in the way described. Some numbers in the paper disagree with one another.

## 2. What the paper establishes

- Spinel-phase powders with a constant Al/Zn ratio (A-01, A-05).
- Mn green emission is strongly suppressed in the high-Cr series (B-03), consistent with some Mn-Cr interaction (B-04).
- The Cr emission's Mn dependence is much weaker at 450 nm than at 380-400 nm excitation (B-08).
- A Cr3+ EPR line and a Mn2+ sextet consistent with tetrahedral Mn2+ (D-02, D-03), with a maximum of the sextet intensity at intermediate Mn (D-05). The octahedral B-B neighbour geometry is correctly computed (E-06).
- EPR-visible Mn and the emissions fall above an intermediate Mn content (D-05; the narrower part of E-08).
- In narrower form: higher Cr emission at some Mn contents in these powders (B-01), a red shift of the Cr excitation band (C-01, C-02), and a reduced Cr EPR line (D-04).

Sound practice shown: equal-mass luminescence samples, multi-power EPR with a DPPH reference, and multiplicity corrections reported for the correlations.

## 3. Main problems

### 3.1 Critical

#### I-1: The pair population does not follow from the EPR data (E-11, E-01, E-02)
The paper reads lost narrow-line Cr intensity as pairing. In the 0.32 % Cr series the line is at 0.627/1.748 = 0.36 of its Mn-free value at 0.08 % Mn, where Mn/Cr is 0.25 (same-basis counting) or 0.125 (methods basis); with one Mn per Cr at most 25 % of Cr can be paired (Table S4). At 0.08 and 0.16 % Mn the count needs more pairs than there are Mn ions. In the low-Cr series Table S4 reproduces the paper's Kd of (2-5) x 10^-4, but the values (2.0, 2.4, 4.6, 4.0 x 10^-4 at 0.08-0.20 % Mn) differ by more than the intensity errors, rest on subtracted rather than measured free Mn, and no single-constant fit is shown (Eq. 1). No pair-specific signature is observed, and strong isotropic exchange by itself does not move pair transitions out of the X-band window; anisotropy might, but this is not argued or simulated (D-07). The lowest Mn content equals rather than doubles the Cr content on the methods basis (E-12, minor). Resolution: absolute spin counts with Mn-free blanks, measured contents, and a pair-specific probe.

#### I-2: Stronger absorption from symmetry breaking is not measured (C-06)
No absorption, reflectance or lifetime measurement is reported and the excitation spectra are normalized. Resolution: quantitative diffuse reflectance and radiative lifetimes.

#### I-3: Re-partition into silent octahedral species, and the design implication (E-08, F-05)
The fall of EPR-visible Mn and of the emissions above an intermediate Mn content is shown. That Mn moves into silent octahedral configurations which quench is not: the body says "We speculate", the abstract states it, and no silent species is detected. The general implication that optima reflect speciation can stand only as a possibility. Resolution: total Mn valence and site measurement (XANES, magnetometry) across the threshold.

### 3.2 Major

#### I-4: Size and Cr-scaling of the enhancement (B-01, B-02)
Single powders, arbitrary units, no error bars; little or no enhancement at 0.08 % Mn in the low-Cr series; repeat measurements of the Mn-only series differ by up to sevenfold; two Cr contents cannot give a scaling.

#### I-5: Exclusion of energy transfer (A-07, C-05)
No critical transfer distance or decay measurement is given. Absence of sharp Mn2+ lines in the Cr excitation spectrum speaks only to tetrahedral Mn2+.

#### I-6: Spin counting is relative, not quantitative (D-01)
Only arbitrary units; Cr intensity grows 1.47-fold for eightfold Cr. A weak Mn sextet in the Mn-free high-Cr sample is not discussed.

#### I-7: Attributions that rest on no discriminating measurement (B-11, C-03, D-07, E-03, E-05, E-07)
The 650 nm octahedral-Mn2+ assignment rests on a weak structured band. The red shift is complete where most Cr cannot have an Mn neighbour. Exchange silencing is not demonstrated, and the free energy inherits the unestablished constant. The order-of-magnitude weakness of A-B coupling is not shown: chromite spinels have A-B (Mn-Cr) exchange of the same order as B-B (Cr-Cr) [C-002], with no edge-sharing Mn-Cr value; ref 53 was read in abstract only [C-004, unverified]. The valence assignment by antisite compensation uses defects not measured.

#### I-8: The statistical test does not discriminate (F-02)
The pattern test averages correlations that co-vary under any account, including pairs that measure one ion twice; the one model-specific pair (free Cr EPR against Cr emission) is not significant.

## 4. Minor and cosmetic points

- A-02, A-03: Table S1 shows no monotonic Mn trend and a Cr-series offset larger than it.
- A-04: the SEM images do not resolve smooth spherical particles.
- A-06: the random spacing with both dopants is about 1.0 nm, not 1.4 nm.
- B-05: the zero-Mn baseline is ambiguous between undoped and 0.04 % Cr material.
- B-09: tenfold single-point jumps in R2/APSB are not visible in the spectra.
- B-10: the 678 nm charge state rests on position alone.
- B-12: the 310 nm band is not monotonic in Mn.
- C-01, C-02, C-04: table disagrees with the stated onset; two B values are wrong and the 0 % rows are duplicated; Fig. 6c legend appears wrong.
- D-04, D-06, D-08: spread 0.10-0.39 around "a quarter"; ZAO32/ZAO4 sextet ratio reaches 26-34 %, not 1-2 %; non-detection on the plotted scale.
- B-06, B-07: the Mn-only series, which the paper calls qualitative, has optima far from the co-doped ones, and the rise drawn from it is no larger than its stated repeatability.
- E-09: the two maxima are one composition step apart, not coincident.
- E-12: on the methods basis Mn equals Cr at the lowest content; Kd shifts, the conclusion holds.
- F-03: "unambiguous evidence of the solution phase defect formation" has no solution-phase measurement; delete it.
- E-04: ref 92 studies Ni and Mn aluminates, not MnCr2O4 [C-001].
- E-10 (cosmetic): the Mn4+ level is about 1 kT above the Cr 2E, not 4 kT.
- F-01: PCA labels are interpretive. F-04: ref 19 could not be read.

## 6. References

Ref 92 does not contain the quoted chromite value in its abstract [C-001]. Ref 53 could be read only in abstract [C-004, unverified]; a later full-text source gives A-B exchange of the same order as Cr-Cr B-B exchange, which does not support the tenfold figure but gives no Mn-Cr B-B value [C-002]. Ref 24 supports Mn-Cr coupling as a proposal in ZnGa2O4 [C-003]. Ref 19 could not be read [C-005, unverified]. Refs 35 and 38, by their titles, concern other materials than the statements they support; not opened [C-009, C-012, unverified]. Ref 49, cited for Spearman correlation, is by its title a materials paper [C-016, unverified].

## 7. Methods

XRD and EDS host analysis are adequate. The EPR data are relative intensities; dopant contents are nominal with an inconsistent basis; luminescence intensities lack replication and decays; the crystal-field table has errors; the correlation statistics are reported carefully but do not test the model; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) measured Cr and Mn contents and absolute spins per gram, including Mn-free blanks, on replicate batches; (2) quantitative diffuse reflectance; (3) a pair-specific probe (multi-frequency or low-temperature EPR, or EXAFS). Further: time-resolved decays; Mn K-edge XANES or magnetometry across the threshold; DFT exchange and binding energies for both Mn sites; quantum yields.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Mn co-doping enhances Cr emission | established in part |
| C-05: enhancement without energy transfer | established in part |
| C-06: symmetry breaking strengthens absorption | not established |
| D-01: quantitative EPR spin counting | established in part |
| E-01: exchange-coupled edge-sharing complex | not established |
| E-02: population follows mass action | not established |
| E-08: re-partition quenches emissions | established in part |
| F-05: optima reflect speciation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase | 1 | Supported | none | High |
| A-02 | size and volume vs Mn | 1 | Contradicted | Minor | High |
| A-03 | Cr and lattice parameter | 1 | Contradicted | Minor | Medium |
| A-04 | morphology | 1 | Unsupported | Minor | Medium |
| A-05 | host stoichiometry | 1 | Supported | none | High |
| A-06 | random nearest-neighbour distance | 1 | Partially Supported | Minor | High |
| A-07 | no efficient random energy transfer | 2 | Unsupported | Major | Medium |
| B-01 | Mn co-doping enhances Cr emission | 2 | Partially Supported | Major | Medium |
| B-02 | optimum scales with Cr | 2 | Unsupported | Major | Medium |
| B-03 | Mn emission suppressed at high Cr | 1 | Supported | none | High |
| B-04 | dopants interact | 2 | Supported | none | Medium |
| B-05 | baseline sample | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | Mn-only series reproduces trends | 2 | Partially Supported | Minor | High |
| B-07 | co-doping and Cr content not needed | 2 | Unsupported | Minor | High |
| B-08 | fading at 450 nm | 1 | Supported | none | Medium |
| B-09 | line-ratio spike | 2 | Contradicted | Minor | Medium |
| B-10 | Mn4+ emission | 2 | Partially Supported | Minor | Medium |
| B-11 | octahedral Mn2+ emission | 3 | Unsupported | Major | Medium |
| B-12 | 310 nm band | 1 | Contradicted | Minor | High |
| C-01 | red shift | 1 | Partially Supported | Minor | High |
| C-02 | Racah B drop | 1 | Partially Supported | Minor | High |
| C-03 | shift from covalency of the associate | 2 | Partially Supported | Major | Medium |
| C-04 | no Mn features in Cr PLE | 1 | Partially Supported | Minor | High |
| C-05 | enhancement without energy transfer | 3 | Partially Supported | Major | High |
| C-06 | symmetry breaking strengthens absorption | 3 | Unsupported | Critical | High |
| D-01 | quantitative spin counting | 2 | Partially Supported | Major | High |
| D-02 | Cr3+ spectrum | 1 | Supported | none | Medium |
| D-03 | tetrahedral Mn2+ | 1 | Supported | none | Medium |
| D-04 | Cr line retains a quarter | 1 | Partially Supported | Minor | High |
| D-05 | Mn intensity maxima | 1 | Supported | none | High |
| D-06 | ZAO32 sextet level | 1 | Contradicted | Minor | High |
| D-07 | exchange silencing | 3 | Unsupported | Major | Medium |
| D-08 | Mn silent configurations | 2 | Unsupported | Minor | Medium |
| E-01 | the exchange-coupled Cr-Mn complex | 3 | Unsupported | Critical | High |
| E-02 | law of mass action | 3 | Unsupported | Critical | High |
| E-03 | association free energy | 2 | Unsupported | Major | High |
| E-04 | independent affinity values | 1 | Unsupported | Minor | Medium |
| E-05 | tetrahedral coupling weaker | 2 | Unsupported | Major | Medium |
| E-06 | octahedral neighbours | 1 | Supported | none | High |
| E-07 | oxidation state set by compensation | 3 | Unsupported | Major | Medium |
| E-08 | re-partition and quenching | 3 | Partially Supported | Major | High |
| E-09 | coincidence of maxima | 2 | Partially Supported | Minor | High |
| E-10 | level ordering | 1 | Partially Supported | Cosmetic | High |
| E-11 | three quarters paired | 3 | Unsupported | Critical | High |
| E-12 | lowest Mn twice Cr | 1 | Contradicted | Minor | High |
| F-01 | PCA two factors | 2 | Partially Supported | Minor | Medium |
| F-02 | pattern test of the model | 2 | Unsupported | Major | High |
| F-03 | solution-phase formation | 3 | Contradicted | Minor | High |
| F-04 | literature lifetime inconsistency | 1 | Cannot Evaluate | Minor | Low |
| F-05 | concentration optima reflect speciation | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Timuçin and Muan 1992 | abstract | confirmed |
| C-002 | Ederer and Komelj, arXiv:cond-mat/0611502 | full_text | corrected |
| C-003 | Su et al. 2018 | abstract | confirmed |
| C-004 | Tomiyasu et al. 2004 | abstract | unverified |
| C-005 | Zhu et al. 2021 | metadata | unverified |
| C-006 | Cornu et al. 2013 | metadata | unverified |
| C-007 | Khaidukov et al. 2020 | metadata | unverified |
| C-008 | Trung et al. 2020 | metadata | unverified |
| C-009 | Singh et al. 2007 | metadata | unverified |
| C-010 | Zhu et al. 2022 | metadata | unverified |
| C-011 | Vink and Meijerink 1998 | metadata | unverified |
| C-012 | Chen et al. 2018 | metadata | unverified |
| C-013 | Yang et al. 2023 | metadata | unverified |
| C-014 | Kröger and Vink 1956 | metadata | unverified |
| C-015 | Reiss et al. 1956 | metadata | unverified |
| C-016 | Bezerra et al. 2025 | metadata | unverified |
| C-017 | De Vos et al. 2016 | metadata | unverified |

## Appendix C: Limits of this review

Most publisher hosts were not reachable, so references other than those above were checked at record level at most, and most not read. No raw data are available. Values read from figures carry the stated reading uncertainty. Statements marked "recall" or "unverified" in the blocks were not checked against a source. Figure values for Fig. 5 are in arbitrary units.
