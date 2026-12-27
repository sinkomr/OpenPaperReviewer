# Review of "Pressure-induced symmetry breaking and polarity in the van der Waals magnet CrSBr"

| | |
|---|---|
| Paper | arXiv:2611.09202v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It covers arXiv v1; a version is listed as published in Inorganic Chemistry, which was not read. The supplementary material was not available.

## 1. Summary

The paper reports low-temperature diffraction, Raman and photoluminescence on CrSBr to about 12 GPa and concludes that it passes from Pmmn through monoclinic P21/m to a polar Pmm2 phase, with a direct-to-indirect gap crossover. The data show a real, sharp change between about 6.3 and 7.8 GPa (lattice parameters, Raman lines, loss of the exciton line) and a weaker change somewhere between 1 and 2 GPa. They do not establish that the high-pressure phase is polar, which is the title claim. The model choice is not testable from the main text, the Raman line count exceeds what the Pmm2 selection rules suggest and a group of new lines has no calculated counterpart, and the paper's own DFT is reported to relax the structure towards Pmmn.

**In plain language.** Squeezing this magnetic crystal at very low temperature clearly changes it at about 6.5 GPa. The paper says the new form has an electric polarity and a different kind of band gap. Neither was measured directly, and some of the paper's own data do not fit the proposed structure.

## 2. What the paper establishes

- The (-400) reflection changes shape with pressure (A-01).
- A discontinuity in the lattice parameters between 6.45 and 7.8 GPa, probably first order (A-02 in part, A-08), and an equation of state below it that reproduces the plotted volumes (A-06).
- A sharp change of the Raman spectrum between 6.3 and 6.8 GPa (B-04), loss of the exciton line by 7.1 GPa (C-03), and PL anomalies near 2 and 6.5 GPa (C-02).
- A smaller Raman hardening rate above about 1 GPa (B-02).

Methods done well: helium pressure medium and dense pressure points for diffraction; high-resolution Raman and broad-range PL at 5 K; three techniques that agree on a strong anomaly near 6.5-7 GPa; DFT for both magnetic states.

## 3. Main problems

### 3.1 Critical

#### I-1: The polar Pmm2 phase is not established (A-05, E-05)

The case in the main text is one refinement at 7 GPa (RF 0.045, 100 observed reflections, 26 parameters) and the statement that other models fit poorly, with the numbers in Tables S5-S6. An acentric subgroup of a pseudosymmetric structure adds free parameters, so a lower R factor alone does not show polarity; no forbidden reflections, significance test or displacement amplitude is given. The paper reports that DFT relaxation drives the structure towards ideal Pmmn (p. 10). With light along c (assumed), Pmm2 with six atoms allows about five A1 lines in backscattering; Fig. 2a shows about thirteen (calculation from symmetry, selection-rule reference unverified [C-008]). Strain-relaxed selection rules could account for the number, up to 15, but not for lines near 150-180 cm-1 where no mode is calculated. The claim of a previously unreported polar phase depends on this. The verdict has medium confidence: the supplement could contain tests that answer the crystallographic part. Resolved by second-harmonic generation at low temperature through the transition and by comparative refinements with absence violations.

### 3.2 Major

#### I-2: The first transition and its symmetry are weakly supported (A-03, A-04)

beta = 90.02(2)° is 90° within one standard uncertainty. The change of a and b slope near 2 GPa (about 18% and 40%) is comparable with the fall of about 35% in compressibility that the paper's own equation of state gives with no transition. The Raman slope change (B-02) and a step in the broad PL band show that something happens, but not that the symmetry changes. Onsets range from about 1 to 2 GPa. Ref. 7 reports a magnetic change from about 1 GPa at 5 K [C-002], and methanol-ethanol is non-hydrostatic at low temperature [C-006]; neither is considered. What survives: something changes between 1 and 2 GPa. Resolved by Pmmn and P21/m refinements of the same data and optics in helium.

#### I-3: The Raman data do not identify the high-pressure structure (B-09, B-10)

The text says observed phonons largely match the Pmm2 calculation. Many do, within about 10 cm-1, but new lines near 150-180 cm-1 fall where no calculated mode exists (crosses jump from 129 to 198 cm-1), and no polarization analysis is given. The data date two anomalies; they do not name the space groups.

#### I-4: The indirect gap is a calculation, not an observation (C-05)

The experiment shows the exciton line disappearing. The broad band has no anomaly at 6.5 GPa, and no absorption or lifetime is measured. DFT gives a Γ-Z gap below Γ-Γ by about 0.1 eV or less above roughly 4-6 GPa. Quenching by defects or a new dark exciton would look the same. Resolved by absorption or reflectance through 5-8 GPa.

#### I-5: Reversibility is not shown (E-04)

No decompression data are presented.

#### I-6: The abstract's "knob" statement holds only in part (E-07)

Pressure changes the lattice and spectra together near 6.5-7 GPa. Engineered polarity and gap character depend on I-1 and I-4.

## 4. Minor and cosmetic points

- a jumps at 7.0 GPa, b and c only at 7.8 GPa; not "simultaneous" as shown (A-02).
- Continuity of V does not show a second-order transition (A-07).
- The text's "doubling of the structural unit cell" is inconsistent with the refined cell; no conclusion rests on it (B-06).
- The lower PL anomaly is bracketed only between 0.95 and about 2.5 GPa (C-02).
- Fig. 2b positions at 0 GPa are 4-6 cm-1 below Fig. 2a and ref. 15 (B-01).
- The Raman/XRD pressure difference is assigned to temperature without test (B-03).
- About six new Raman lines at onset, about ten at 9.0-10.7 GPa (B-05).
- Smooth evolution does not indicate phase coexistence (B-07).
- The relaxed-structure frequencies could not be checked (B-08).
- The broad PL band rises about 50 meV below 2 GPa, not "nearly constant" (C-01).
- The polariton reading of the XA line is untested (C-04).
- A 1.32 eV exciton cannot come from the Kohn-Sham calculation (D-01).
- The "experimental" 6.3 GPa is not a measured crossover (D-02).
- The AFM gap is still open at 20-25 GPa by extrapolation; structures there are unstated (D-03).
- Refs. 5 and 7 are low-temperature pressure studies, contrary to the p. 3 sentence (E-01).
- 8.3(7) GPa does not agree with 6.5 GPa; recent neutron data give TN = 93 K at 5.7 GPa (E-02; abstract only [C-005]).
- Ref. 7 does not measure a direct gap under pressure (E-03).
- No magnetic measurement supports "changes in the magnetic order" (E-06).
- Fig. 3d,e are described in the caption but missing. K0 is printed in "GP a−1" (cosmetic).

## 6. References

Ref. 15 supports its use. Ref. 21 is a room-temperature study as cited, and reports no inversion breaking at 7.6 GPa at that temperature. Refs. 5 and 7 support their uses only in part. An uncited study, Kozlenko et al., Phys. Rev. B 114, 194107 (2026), online about three weeks before the preprint, reports pseudo-orthorhombic Pmmn to 8 GPa at room temperature, a possible transition near 8 GPa, and TN under pressure (abstract read only).

## 7. Methods

XRD: well set up, model selection not shown. Raman: good resolution, no geometry, polarization or background analysis. Pressure environment: helium for XRD but a frozen alcohol mixture for optics, which affects the comparison of onsets. PL: dense at high pressure, gaps at low pressure, no absorption. DFT: structures beyond the measured range unstated. No data or code statement.

## 8. What would settle the open questions

1. Second-harmonic generation at low temperature across 5-8 GPa (smallest set for I-1, with item 2).
2. Refinements of the same data in Pmmn, P21/m and Pmm2, with forbidden reflections, significance test and CIFs.
3. DFT total energies of the three structures at the measured cells.
4. Polarized Raman and a medium-only spectrum; optics in helium.
5. Absorption or reflectance through the crossover.
6. Decompression data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Pmmn to P21/m near 1.5 GPa | established in part |
| A-05: polar Pmm2 phase | not established |
| B-02: smaller hardening rate | established |
| B-04: abrupt Raman changes | established |
| B-10: Raman corroborates the sequence | established in part |
| C-02: PL anomalies | established |
| C-03: exciton line vanishes | established |
| C-05: indirect gap | established in part |
| E-05: unreported polar phase | not established |
| E-07: coupled tuning knob | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (-400) spot shape changes | 1 | Supported | none | High |
| A-02 | anomaly in c, a, b near 6.5 GPa | 2 | Partially Supported | Minor | High |
| A-03 | anomaly near 2 GPa in a and b | 2 | Unsupported | Major | Medium |
| A-04 | Pmmn to monoclinic P21/m | 2 | Partially Supported | Major | Medium |
| A-05 | polar Pmm2 phase | 3 | Unsupported | Critical | Medium |
| A-06 | equation of state parameters | 1 | Supported | none | High |
| A-07 | first transition is second order | 2 | Partially Supported | Minor | High |
| A-08 | second transition is probably first order | 2 | Supported | none | Medium |
| B-01 | linear hardening and constant widths below 1.5 GPa | 1 | Partially Supported | Minor | High |
| B-02 | smaller hardening rate above the first transition | 2 | Supported | none | Medium |
| B-03 | Raman/XRD pressure difference due to temperature | 2 | Unsupported | Minor | High |
| B-04 | abrupt Raman changes above 6.5 GPa | 1 | Supported | none | High |
| B-05 | six new modes | 1 | Partially Supported | Minor | Medium |
| B-06 | doubling of the unit cell | 2 | Contradicted | Minor | High |
| B-07 | coexistence of P21/m and Pmm2 | 2 | Unsupported | Minor | High |
| B-08 | relaxed structures revert to Pmmn frequencies | 1 | Cannot Evaluate | Minor | Low |
| B-09 | calculated Pmm2 phonons match experiment | 2 | Partially Supported | Major | Medium |
| B-10 | Raman corroborates the XRD sequence | 2 | Partially Supported | Major | Medium |
| C-01 | broad band constant below 2 GPa | 1 | Contradicted | Minor | High |
| C-02 | PL anomalies at 2 and 6.5 GPa | 2 | Supported | none | Medium |
| C-03 | exciton line vanishes | 1 | Supported | none | High |
| C-04 | loss of exciton-polariton signatures | 2 | Partially Supported | Minor | Medium |
| C-05 | direct-to-indirect crossover | 3 | Partially Supported | Major | Medium |
| D-01 | direct gap at Γ with a 1.32 eV exciton | 1 | Partially Supported | Minor | High |
| D-02 | calculated crossover agrees with experiment | 2 | Partially Supported | Minor | Medium |
| D-03 | metallic at 20-25 GPa | 2 | Unsupported | Minor | Medium |
| E-01 | prior work only at room temperature | 1 | Contradicted | Minor | High |
| E-02 | AFM-PM crossing agrees with 6.5 GPa | 2 | Contradicted | Minor | High |
| E-03 | direct gap and AFM retained to 6.5 GPa | 1 | Partially Supported | Minor | High |
| E-04 | reversible tuning | 2 | Unsupported | Major | High |
| E-05 | previously unreported polar phase | 2 | Unsupported | Critical | Medium |
| E-06 | changes in magnetic order | 2 | Unsupported | Minor | High |
| E-07 | coupled knob on structure, symmetry, electronic properties | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Telford, E. J. et al., Designing magnetic properties in CrSBr through hydrostatic pressure and ligand substitution, Adv. Phys. Res. 2, 2300036 (2023) | full_text | confirmed |
| C-002 | Pawbake, A. et al., Magneto-optical sensing of the pressure driven magnetic ground states in bulk CrSBr, Nano Lett. 23, 9587 (2023) | full_text | confirmed |
| C-003 | Langston, L. J. et al., Pressure-induced structural phase transitions in CrSBr, npj Quantum Mater. 10, 57 (2025) | full_text | confirmed |
| C-004 | Pawbake, A. et al., Raman scattering signatures of strong spin-phonon coupling in the bulk magnetic van der Waals material CrSBr, Phys. Rev. B 107, 075421 (2023) | full_text | corrected |
| C-005 | Kozlenko, D. P. et al., Pressure-induced structural modifications and suppression of antiferromagnetism in the van der Waals material CrSBr, Phys. Rev. B 114, 194107 (2026) | abstract | confirmed |
| C-006 | Tateiwa, N. and Haga, Y., Evaluations of pressure-transmitting media for cryogenic experiments with diamond anvil cell, Rev. Sci. Instrum. 80, 123901 (2009) | full_text | confirmed |
| C-007 | Hamilton, W. C., Significance tests on the crystallographic R factor, Acta Cryst. 18, 502 (1965) | metadata | unverified |
| C-008 | Loudon, R., The Raman effect in crystals, Adv. Phys. 13, 423 (1964) | metadata | unverified |
| C-009 | Mak, K. F. et al., Atomically thin MoS2: a new direct-gap semiconductor, Phys. Rev. Lett. 105, 136805 (2010) | abstract | corrected |

## Appendix C: Limits of this review

- Supplementary material not obtained: the publisher page returned HTTP 403 and the repository host is blocked here. B-08 cannot be evaluated; A-04, A-05 and B-09 could change.
- The published journal version was not read.
- Kozlenko et al. read as abstract only; Hamilton and Loudon not opened.
- Crystal orientation in the optical cell is assumed (c along the beam).
- Plot values were read from figure images with the stated tolerances; no raw data were available.
