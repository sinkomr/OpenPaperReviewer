# Review of "A programmable superconductor created by light"

| | |
|---|---|
| Paper | arXiv:2607.14567v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that femtosecond laser pulses write a persistent superconducting state into a 15 nm Al film on Si, with resistive onsets up to about 8.5 K, reversible by further pulses. The transport evidence that light changes the device, and that a zero-resistance state appears where there was none, is direct and convincing. The explanation is not established: no measurement shows that light changes the misfit-dislocation period (the SI reports no discernible change), and a metastable Al-Si alloy, known to superconduct up to about 8.35 K [C-001, C-002], is not excluded. The claimed BKT features and quantum phase disorder are not shown by the data.

**In plain language.** Shining very short laser pulses on a thin aluminium film on silicon makes it lose electrical resistance at a higher temperature than aluminium normally does, and the change can largely be undone. That part is well supported. Why it happens is still open. The paper's answer, that light rearranges a regular pattern of crystal defects, has not been observed.

## 2. What the paper establishes

- A single pulse at 1.5 K produces zero resistance below about 1.9 K in a device that showed none before (B-01); a pulse at 10 K produces a resistance drop (B-02).
- Longer pulse trains give resistive onsets near 8.3-8.5 K (B-05), stable below about 50 K and lost at room temperature (B-12), in several devices (B-13).
- The permanent drop in normal resistance, accompanied by grain growth (B-04), is separate from the reversible change (B-14), and film granularity or thickness effects do not explain the reversibility (D-10).
- Misfit dislocations with a period near 3.7 nm and periodic strain are present at the interface (D-02; D-01 in part).
- Below about 2 K the response is non-linear, ohmic at low current just above (C-05), with a critical current near 700 µA (C-01), H_c2 near 0.12 T for the first state (C-08), and a second component with different field scales (C-06). The stiffness estimate from the critical current reproduces (C-13).

What this amounts to: a reproducible, light-written and largely erasable superconducting response in Al on Si, of unknown structural origin.

## 3. Main problems

### 3.1 Critical

#### I-1: The dislocation mechanism is not observed (D-03, D-04, D-05, D-12, D-13, D-14)

The abstract and discussion attribute the effect to light control of a misfit-dislocation superlattice. All microscopy was done at room temperature, where the state relaxes. SI 3 reports no discernible difference in period before and after exposure (3.67 ± 0.49 and 3.71 ± 0.65 nm), apart from occasional 2.87 nm grains in the exposed lamella, without counts. No T_c is measured or calculated against spacing (D-13), enhanced coupling is asserted (D-03), and the flat-miniband argument assumes a period much longer than the lattice constant in both directions, whereas one is 0.59 nm (D-14). Kinks and their role come from simulation only (D-12). Resolution: microscopy of written and erased regions that were never warmed, with period statistics, and a calculated T_c(spacing).

#### I-2: No BKT signature is established (C-03, C-04)

Near-cubic segments appear only over short windows just below 2 K; at colder temperatures the traces in Fig. 3b are mostly noise, the same slope-3 guide is drawn throughout, and no α(T) is fitted. A BKT transition gives α rising through 3 and higher on cooling [C-005]. Non-linear V-I also arises from inhomogeneity and heating. Resolution: fitted α(T) over a decade of voltage, with stiffness consistency.

#### I-3: Quantum phase disorder and the vortex picture are not tested (C-07; related: C-14, C-15)

The flat tail and S-shaped transition fit inhomogeneity, series segments or noise as well. The paper's own stiffness is far above k_B T_c, which argues against phase fluctuations controlling the transition. Field-activated behaviour is seen (C-10, C-15), consistent with creep in a thin film, but neither two-dimensionality nor tunnelling is tested. Resolution: filtered-line transport, angle dependence and a local gap probe.

### 3.2 Major

#### I-4: A metastable Al-Si alloy is not excluded (A-05, A-06, D-06, D-07, D-08, D-09, E-03)

Al-Si prepared out of equilibrium superconducts at 6.2 K (quenched) and 8.35 K (implanted) [C-001, C-002, C-003], close to the paper's maximum. Such a layer could be written by strong pulses and decomposed by weak ones or at room temperature. The paper's arguments do not reach it: reversibility is compatible with it (D-06); the diffusion length is for one pulse, and the reviewer's estimate for thousands of pulses is nanometres if each reaches the simulated temperature (D-07, assumption-sensitive); EDS/EELS were taken after warm-up (D-08); a thin layer would not raise the film's resistance (D-09); the sapphire control shows no data and would be null for either mechanism (A-06). Peak temperatures quoted span 850 to about 1250 K against an 850 K eutectic (A-05) [C-006]. This alternative is a hypothesis of the review, not a demonstration; a never-warmed written region with no excess Si in the Al would falsify it.

#### I-5: Critical temperatures and coherence are overstated (B-06, C-16)

"1.8 to 8.5 K" joins a zero-resistance temperature to an onset. Zero resistance is shown only up to about 2 K; above that the trained state keeps a small residual resistance (p. 4). Transport alone shows paths, not the extent of a coherent phase. Resolution: onset, midpoint and zero for each state, and one thermodynamic or spectroscopic probe.

#### I-6: Control is partial and the interfacial location is not shown (B-08, B-09, E-02)

Raising and lowering the onset is shown, with scatter. "Complete erasure" is contradicted by SI 5 and SI Fig. 13, which say and show that a resistance drop remains (B-09). Transport cannot place the superconductor at the junction (E-02).

#### I-7: The priority statement is too broad (E-01)

The paper says such a state "has remained elusive" and reports it "for the first time". A 2015 study, not cited, already induced superconductivity with light through a photoswitched double layer [C-008] (abstract read only; zero resistance and persistence not checked). The narrower statement, femtosecond-pulse writing in Al on Si, may well be new.

## 4. Minor and cosmetic points

- Pristine T_c of 1.19 K is assumed (A-02); "well below" the Si absorption threshold holds for the direct gap only (A-03); absorbed fraction is given as about 3% and 7% (A-04).
- ρ_N is said to saturate at 0.6 of its value; figures show 0.79-0.97 (B-03). Curve 3 of Fig. 2a has its onset near 2.7 K, not below 1.7 K (B-10). Only the low state is written by a single pulse (B-11).
- The cited ref. 24 interface carries microamperes, so it does not support the comparison with 700 µA (C-02).
- The Fig. 3d inset reads about ten times higher than the Fig. 3d main panel and Fig. 3e, apparently an axis-label error.
- The stiffness and gap do not explain the S-shaped transition; inhomogeneity, which the paper also invokes, does (C-14).
- H_c2 of SC2: 3 T gives 10.5 nm, not below 10 nm (C-09); the creep fit's 1 T is called consistent with 3 T (C-11).
- Θ(0) = 16U0 = 22 meV, not 69 meV: a factor of π (C-12).
- Fig. 2d shows a spacing of 2.7 nm where the text cites it for 3.6 nm (D-01). The F-K run ends with four discommensurations, not the initial three (D-11). The gap-potential correspondence is loose (D-15); EMA parameters are not given (D-16).
- Ref. 40 (Si diffusion) is cited for quasiparticle traps; ref. 27 is dated 1995 instead of 1996 and ref. 47 1998 instead of 1999; refs. 21 and 56 are incomplete; the device outlook is untested (E-04).

## 6. References

Support their use: 41 (hexagonal Si). In part: 27, 31, 37, 43, 44, 47. Do not support: 24 (current comparison), 33, 34, 38 (as an exclusion of alloying; they document the alternative), 51 (no hybridisation or trapping on Si(100)). Could not access: 40. Ref. 28 supports the external-noise reading of flat resistance [C-017]. Not cited but relevant: Suda et al. 2015 [C-008].

## 7. Methods

Before/after transport on the same device is sound and carries the main observation. Microscopy soundly shows misfit dislocations but not their control. The BKT and vortex analysis, the alloy exclusion, the heating estimate and the models have gaps (05_methods.md). No data or code availability statement was found.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) and (3).

1. Cryogenic, never-warmed STEM-EELS or atom-probe analysis of written and erased regions: Si in Al and dislocation period.
2. The same pulse protocols on sapphire and on Al/Si with a thin diffusion barrier, with data.
3. Fitted α(T) from low-noise, filtered I-V, and ρ(T) with stated criteria.
4. Susceptibility or tunnelling on an exposed area.
5. One documented heating simulation and a cumulative-dose diffusion estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Zero resistance after one pulse | established |
| B-05: Highest onset temperature | established |
| B-06: Range of critical temperatures | established in part |
| B-08: Increase or erase at will | established in part |
| C-04: BKT features | not established |
| C-06: A second state above about 2 K | established |
| C-07: Quantum phase disorder | not established |
| C-15: Vortex pinning and creep in two dimensions | established in part |
| D-04: Light controls the superlattice period | not established |
| D-05: Origin of the effect | not established |
| D-12: Kinks impart metastability | established in part |
| E-01: First light-created and light-controlled zero resistance | established in part |
| E-02: A state at the Al-Si junction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device fabrication and geometry | 1 | Supported | none | High |
| A-02 | Pristine T_c | 1 | Partially Supported | Minor | High |
| A-03 | Photon energy and the Si absorption edge | 1 | Partially Supported | Minor | Medium |
| A-04 | Cavity enhancement of absorption | 1 | Partially Supported | Minor | High |
| A-05 | Computed electron and lattice temperatures | 2 | Partially Supported | Major | Medium |
| A-06 | Sapphire control | 2 | Unsupported | Major | High |
| B-01 | Zero resistance after one pulse | 2 | Supported | none | High |
| B-02 | Single pulse at 10 K | 1 | Supported | none | High |
| B-03 | Normal-state resistivity saturates at 0.6 | 1 | Partially Supported | Minor | High |
| B-04 | Grain growth explains the drop in ρ_N | 1 | Supported | none | Medium |
| B-05 | Highest onset temperature | 3 | Supported | none | High |
| B-06 | Range of critical temperatures | 3 | Partially Supported | Major | High |
| B-07 | Residual resistivity between the two temperatures | 1 | Supported | none | Medium |
| B-08 | Increase or erase at will | 3 | Partially Supported | Major | High |
| B-09 | Complete erasure | 2 | Contradicted | Major | High |
| B-10 | First erase step | 1 | Contradicted | Minor | Medium |
| B-11 | Write and erase by individual pulses | 2 | Partially Supported | Minor | High |
| B-12 | Stability and relaxation | 2 | Supported | none | High |
| B-13 | Reproducibility across devices | 2 | Supported | none | Medium |
| B-14 | Two independent mechanisms | 1 | Supported | none | High |
| C-01 | Critical current | 1 | Supported | none | High |
| C-02 | Comparison of I_c with interfacial systems | 1 | Unsupported | Minor | Medium |
| C-03 | Power law with exponent 3 | 2 | Partially Supported | Major | Medium |
| C-04 | BKT features | 2 | Unsupported | Critical | High |
| C-05 | Linear V-I above T_c(1) | 1 | Supported | none | High |
| C-06 | A second state above about 2 K | 2 | Supported | none | Medium |
| C-07 | Quantum phase disorder | 3 | Unsupported | Critical | High |
| C-08 | Upper critical field and coherence length of SC1 | 1 | Supported | none | High |
| C-09 | Critical field of SC2 | 2 | Partially Supported | Minor | High |
| C-10 | Arrhenius to flat crossover | 2 | Supported | none | Medium |
| C-11 | Collective-creep fit | 2 | Partially Supported | Minor | High |
| C-12 | Stiffness from the creep barrier | 2 | Contradicted | Minor | High |
| C-13 | Stiffness from the critical current | 2 | Supported | none | Medium |
| C-14 | Stiffness and gap explain the S shape | 2 | Unsupported | Minor | Medium |
| C-15 | Vortex pinning and creep in two dimensions | 2 | Partially Supported | Major | Medium |
| C-16 | Full coherence ascertained | 3 | Partially Supported | Major | High |
| D-01 | Misfit dislocation period | 1 | Partially Supported | Minor | High |
| D-02 | Periodic strain around the dislocations | 1 | Supported | none | Medium |
| D-03 | Strain enhances electron-phonon coupling | 3 | Unsupported | Major | High |
| D-04 | Light controls the superlattice period | 3 | Unsupported | Critical | High |
| D-05 | Origin of the effect | 3 | Unsupported | Critical | High |
| D-06 | Reversibility excludes alloying | 3 | Unsupported | Major | High |
| D-07 | Diffusion calculation | 2 | Partially Supported | Major | Medium |
| D-08 | EDS and EELS exclude interdiffusion | 2 | Partially Supported | Major | High |
| D-09 | Normal resistance argues against alloying | 2 | Unsupported | Major | High |
| D-10 | Other known mechanisms | 2 | Supported | none | Medium |
| D-11 | Recovery of dislocation density in the model | 2 | Contradicted | Minor | Medium |
| D-12 | Kinks impart metastability | 3 | Partially Supported | Major | High |
| D-13 | Three mechanisms by which spacing sets T_c | 3 | Unsupported | Major | High |
| D-14 | Flat minibands from a long period | 3 | Unsupported | Major | High |
| D-15 | Gap map of the disordered superlattice | 2 | Partially Supported | Minor | Medium |
| D-16 | Effective-medium reproduction of ρ(T) | 1 | Partially Supported | Minor | High |
| E-01 | First light-created and light-controlled zero resistance | 3 | Partially Supported | Major | Medium |
| E-02 | A state at the Al-Si junction | 3 | Partially Supported | Major | High |
| E-03 | Fundamentally new persistent state | 3 | Partially Supported | Major | High |
| E-04 | Device applications | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lamoise et al. 1976 | abstract | confirmed |
| C-002 | Meunier et al. 1977 | abstract | confirmed |
| C-003 | Chevrier et al. 1987 | abstract | confirmed |
| C-004 | Chevrier et al. 1994 | abstract | confirmed |
| C-005 | Venditti et al. 2019 | full_text (preprint) | confirmed |
| C-006 | Chesser et al. (arXiv:2301.11172) | full_text | confirmed |
| C-007 | Li, Koju, Mishin (ref. 51) | full_text (preprint) | confirmed |
| C-008 | Suda et al. 2015 | abstract | corrected |
| C-009 | Yeh et al. 2023 | full_text (preprint) | confirmed |
| C-010 | Ephron et al. 1996 | abstract | confirmed |
| C-011 | Liu et al. 2023 | abstract | confirmed |
| C-012 | Sacépé et al. 2019 | full_text (preprint) | confirmed |
| C-013 | Gornostyrev et al. 1999 | abstract | confirmed |
| C-014 | Chang et al. 1985 | abstract | confirmed |
| C-015 | Benfatto et al. 2009 | full_text (preprint) | confirmed |
| C-016 | Fujikawa et al. 1978 | metadata | unverified |
| C-017 | Tamir et al. 2019 (ref. 28) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 33, 34, 37, 38, 27, 41, 44, 47 and Suda were read as abstracts only; hal.science was refused by the network policy.
- Refs. 24, 31, 43, 51, 30 were read as arXiv versions, published versions not opened. Ref. 40 was not read. Ref. 39 was not located. The full text of Suda et al. was looked for again in verification; the two hosts tried were not reachable.
- Figure values were read by eye or from pixel positions of the PDF; the raw data are not available.
- Several physical constants and the BMO coefficient were taken from the reviewer's general knowledge and are marked as such where used.
- No human has checked this review.
