# Review of "Observation of phase-space topology"

| | |
|---|---|
| Paper | arXiv:2612.24860v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds acoustic lattices whose bulk winding numbers vanish but that hold mid-gap modes of opposite chirality at the same position and different momenta, reconstructs a phase-space symbol from measured responses, and reports shell windings of ±1 that match the modes. The headline results for the one-dimensional chains hold: the reviewer rebuilt them from the public raw spectra and found the windings, traces and source contrasts as printed, stable under changes of processing. No Critical or Major problem was found. Four Minor ones concern how much the measurement shows beyond the design: measured coupling magnitudes are far from the designed ones in both chains; the strong isolation of the near-zero modes appears only after chiral symmetry is imposed; agreement of winding and mode trace from the same chiral matrix is expected from the theorem itself; and the two-dimensional experiment is consistent with, but does not test, the simulated topology.

**In plain language.** The authors made networks of small air cavities in which certain sound resonances are expected to hide from the usual topological bookkeeping but show up when position and wavelength are considered together. Their measurements do show this for the two chain-shaped devices. Some of the supporting checks are less independent than they sound, and for the square-lattice device the key numbers come from computer simulation.

## 2. What the paper establishes

- The designed chains have vanishing bulk winding and paired mid-gap modes of opposite chirality at each coupling zero (A-01, A-02, A-03, A-05, A-06, A-08), with simulated couplings matching the design (A-04).
- The symbol reconstructed from measured responses has vortices only where theory places them and shell windings −1, +1 (Case 1) and −1, +1, +1, −1 (Case 2) (B-01, B-04, B-05). Removing the time gate or the frequency alignment does not change them.
- The mode traces and their cancellation over position or momentum reproduce (B-03, B-06, B-08, B-09, B-10).
- Synthesised Gaussian sources select sublattice by momentum and position, also without projection onto the near-zero modes: about 20 dB in Case 1 and 13-15 dB in Case 2 (C-01 to C-04).
- In the lattice, the simulated three-dimensional windings reproduce, and measured intensities agree with simulation (D-01 to D-03).
- The raw spectra, simulation exports and code are openly available, which made these checks possible.
- No earlier measurement of a shell invariant was found (E-01), and the 1D results support the use of phase space as an experimental setting (E-02 to E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Coupling magnitudes (B-02).** The off-diagonal blocks of the inverse response give the designed signs, but most interior intracell couplings are well below design relative to the intercell ones (down to 20 % in Case 1, 24 % in Case 2), and Case 2 intercell couplings, designed uniform, vary by a factor 2.5. The overall relative error is 0.54 (0.27 in Case 1). The paper prints no such comparison. "Tomography" here fixes signs and zeros, not values.
- **Near-zero count (B-07).** The factor of more than 30 holds for the chirally projected operator. In the full −G⁻¹ (mean on-site term removed) the two and four states are still separate from the rest and give similar traces, but the next eigenvalue is larger in magnitude by only about 4 (Case 1) and 1.4 (Case 2).
- **Independence of winding and trace (B-11).** Both come from the same blocks; for a chiral operator the theorem predicts their agreement (traces from the unprojected matrix agree too). The unprojected sublattice contrast is the better evidence.
- **Two dimensions (D-04).** Only same-chirality receivers are shown; they hold 50-59 % of the response power. Chirality is assigned by that selection, and the windings are simulated.
- Projected contrasts of 33.5 and 33.7 dB are about 13 dB above the unprojected ones (C-02, C-03); quoting both would help.
- No uncertainties or repeat measurements (methods topic 6). Frequency shifts up to 17 Hz between source columns are not quantified in the main text (topic 1).
- The model is closely related to examples in refs. 43 and 53, which the paper does not point out (A-02).
- Cosmetic: the Fig. 3 caption's "midpoint" cell 8 against a coupling zero at cell 7.5; the data statement still says release is upon publication (topic 6).

## 6. References

The theory references 43, 44 and 53, and 25, support their use. Ref. 50 supports the dimer calibration of signed couplings; ref. 54 supports the principle of the reconstruction (in part), not the accuracy reached here. Most background references were not opened. One uncited related work (arXiv:2507.05095) is noted.

## 7. Methods

Sound: raw data to result is reproducible and robust to processing. Gaps: calibration accuracy and realised couplings not validated; chiral symmetry imposed before the mode side is evaluated; no control lattice; no repeatability estimate; two-dimensional topology rests on simulation.

## 8. What would settle the open questions

1. Show measured against designed couplings, and on-site terms, bond by bond (B-02).
2. Show the spectrum of the unprojected inverse response next to that of the chiral operator, or resolve the mid-gap resonances directly with their sublattice and momentum (B-07, B-11).
3. Measure enough of the lattice response matrix to evaluate the windings, or a control lattice without a sign change (D-04).
4. Remeasure one chain in a single session and quote spreads.

There are no Critical findings, so no minimum set for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: trivial bulk with paired opposite-chirality modes | established |
| B-01: symbol reconstructed from measured responses | established |
| B-05: measured shell windings match chirality | established |
| C-01: sources selectively excite either chirality | established |
| E-01: correspondence not observed before | established |
| E-02: phase space as experimental setting | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk winding vanishes | 1 | Supported | none | High |
| A-02 | Trivial bulk, paired opposite-chirality modes | 2 | Supported | none | High |
| A-03 | Near-zero spectra | 1 | Supported | none | High |
| A-04 | Coupling design | 1 | Supported | none | High |
| A-05 | Theoretical shell windings | 1 | Supported | none | High |
| A-06 | One zero mode per point | 1 | Supported | none | High |
| A-07 | Finite-size convergence | 1 | Supported | none | Medium |
| A-08 | Cancellation in real space | 2 | Supported | none | High |
| A-09 | Statement of the correspondence | 1 | Supported | none | High |
| B-01 | Reconstruction from measured responses | 2 | Supported | none | High |
| B-02 | Off-diagonal blocks as couplings | 2 | Partially Supported | Minor | High |
| B-03 | Measured chiral density | 2 | Supported | none | High |
| B-04 | Vortices in the measured symbol | 2 | Supported | none | High |
| B-05 | Measured shell windings | 2 | Supported | none | High |
| B-06 | Null and enlarged shells | 1 | Supported | none | High |
| B-07 | Near-zero count | 2 | Partially Supported | Minor | Medium |
| B-08 | Measured mode traces | 2 | Supported | none | High |
| B-09 | Frequency stability | 1 | Supported | none | High |
| B-10 | Cancellation of traces | 1 | Supported | none | High |
| B-11 | Independence of the two sides | 2 | Partially Supported | Minor | Medium |
| C-01 | Selective excitation | 2 | Supported | none | High |
| C-02 | Projected contrasts, Case 1 | 2 | Supported | none | High |
| C-03 | Gapped-momentum input | 1 | Supported | none | High |
| C-04 | Position selects sublattice | 2 | Supported | none | High |
| D-01 | Simulated S3 windings | 2 | Supported | none | High |
| D-02 | Simulated quadrant weights | 2 | Supported | none | Medium |
| D-03 | Experiment against simulation, lattice | 2 | Supported | none | High |
| D-04 | Four modes in 4D phase space | 2 | Partially Supported | Minor | High |
| E-01 | Novelty | 2 | Supported | none | Medium |
| E-02 | Phase space as a platform | 2 | Supported | none | Medium |
| E-03 | Stacking modes | 2 | Supported | none | High |
| E-04 | Higher-dimensional modes | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Jezequel et al., doi:10.21468/SciPostPhys.17.2.060 | full_text | confirmed |
| C-002 | L. Jezequel et al., doi:10.21468/SciPostPhys.18.6.193 | full_text | confirmed |
| C-003 | L. Jezequel et al., arXiv:2611.26160 | full_text | confirmed |
| C-004 | R. Ma et al., doi:10.1103/PhysRevA.95.062120 | abstract | confirmed |
| C-005 | J. C. Y. Teo et al., doi:10.1103/PhysRevB.82.115120 | abstract | confirmed |
| C-006 | D. Wang et al., doi:10.1103/PhysRevLett.131.157201 | abstract | confirmed |
| C-007 | M. F. Martinez et al., arXiv:2509.03632 | abstract | confirmed |
| C-011 | J. Lu et al., doi:10.1038/nphys3999 | abstract | confirmed |
| C-012 | R. Cote et al., arXiv:2507.05095 | abstract | confirmed |
| C-013 | W. Zhang et al., doi:10.5281/zenodo.25243398 | full_text | confirmed |

## Appendix C: Limits of this review

- Materials and Methods, Supplementary Notes 1-6, Figs. S1-S8 and Table S1 were not supplied; where possible the deposited data were used instead.
- The re-analysis relies on the deposit being the data behind the paper. No simulation was re-run; the finite-size series beyond N = 15 and the 2D quadrant weights were not recomputed. The deposit's raw archive for the lattice was not downloaded; D-03 and D-04 rest on its processed fields.
- References were read as arXiv versions, several only in part; most background references were not opened. Citation ids C-008 to C-010 were not assigned.
- The novelty check was a small number of web searches.
- The reviewer's numbers in this report come from scripts that are not part of this folder.
