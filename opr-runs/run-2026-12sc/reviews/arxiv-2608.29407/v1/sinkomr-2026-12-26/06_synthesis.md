# Review of "Controlling Intertwined Electronic Orders in FeSe with Exfoliation"

| | |
|---|---|
| Paper | arXiv:2608.29407v1 (listed as published in Nature Communications, doi:10.1038/s41467-026-79535-0; the published version was not read) |
| Notices on the paper | none found on the arXiv listing or the Crossref record (2026-12-26); publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information was not available.

## 1. Summary

The paper reports that exfoliating FeSe weakens nematic order and turns its s-wave superconductivity into a d-wave-dominated state. The observations are interesting: thin flakes lack the bulk Raman maximum, and their edge contacts show large zero-bias conductance peaks that weaken as the edge turns away from [100], unlike the thick flake. The stronger statements are not yet established. The main reason is that the quoted Andreev fit parameters, put into the standard 2D-BTK expression, do not regenerate the plotted curves, so the gap amplitudes and their thickness trend cannot be checked. In addition, the thin-flake nematic-channel Raman susceptibility rises strongly on cooling, which does not show a suppressed nematic response.

**In plain language.** FeSe is a superconductor whose electrons also prefer one direction over the other. The authors peel it into thin flakes and report that this preference fades and that the superconductivity changes character. Their measurements point that way, but several numbers and arguments used to make the case do not hold up as written. Releasing the analysis code and a few more tests would settle much of it.

## 2. What the paper establishes

- Tc falls with thickness and the Hall response of thin flakes is linear, in line with earlier work (A-01, A-02), with self-consistent band fits (A-03, A-04).
- The c-axis spacing of thin flakes agrees with bulk, measured carefully by electron microscopy (A-05).
- The bulk Raman reference behaves as published (B-06).
- Thin-flake edge spectra differ sharply from the thick flake and change with edge orientation (C-05, C-08); two orthogonal peaked edges argue against px or py states (D-05).
- The thick-flake spectra are compatible with a nodeless gap (C-02, D-01).
- Low broadening and narrow transitions argue against severe inhomogeneity (D-12).
- The RPA model shows nematic coupling tuning the pairing channels (E-04), and the outlook is suitably hedged (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Andreev fits cannot be reproduced from the quoted parameters, and the symmetry claims lean on them (D-02, D-08, D-09, D-10, D-11)

With the expression of the cited review [C-001], the gap function on p. 14 and 1.3 K, the parameters printed in ED Fig. 4 give zero-bias values of 2.4 to 2.7 where the plotted fits reach 4.5 to 5.5, and the Fig. 5d curve at α = 0 gives 2.3 instead of about 4.0 (Methods Topic 1, with code). This may be an unstated convention in the authors' code rather than an error in the data; the supplement was not available. The peaks themselves could be reached with a larger Z, so this is a failure of the quoted parameters and fitted gaps, not evidence against a sign change. The paper's remark that absolute peak heights depend on barrier, normalization and temperature (p. 17) does not close the gap, since its gap amplitudes come from the same fits. Until it is resolved, "almost entirely d-wave", the thickness trend in Fig. 6c,d and the modelling part of the abstract's "confirm" are unverified. The thick-flake d weight is zero because no d component was fitted. The angle dependence itself does not depend on the fits and supports a sign-changing gap; that narrower statement is what stands. Resolving it needs the code, residuals, and fits of every thickness with one model on several devices.

#### I-2: Weakened nematicity is stated more strongly than the data show (B-01, B-02, B-05)

No bulk-like maximum appears in 15 and 23 nm flakes. Yet their B1g susceptibility rises 4 to 5 times from 230 K to 14 K (ED Fig. 2e), against about 1.6 from 230 K to the maximum in bulk (different lower cutoffs). In tetragonal FeSe1−xSx beyond the nematic end point, a low-energy peak that rises down to 17 K accompanies strong nematic fluctuations [C-004]. The B2g control also rises, with a step, so part of the signal is background, which the paper attributes to the Si substrate; B1g nevertheless rises about twice as much. The cited thickness series still detects a structural transition, with Ts near 83 K at 13 nm [C-002]. Electron microscopy at room temperature does not test nematic order. A background-corrected quasi-elastic analysis, or an order-parameter probe on the same flakes, would decide.

#### I-3: The field test does not select the Doppler model (C-06)

The out-of-plane zero-bias data in Fig. 4e are nearly linear. A straight line, which is the form of the vortex-smearing alternative, fits them with rms 0.14 (radius 8.8 nm) against 0.16 for the Doppler curve. The vortex curve the paper rejects uses 10.5 nm and goes below the normal-state value. Fits of full spectra with both models free would settle it.

#### I-4: The ballistic regime rests on unseen estimates (C-01)

Flat high-bias conductance and disappearance at Tc are shown. The paper reports nanometre-scale contact sizes; the estimate and its inputs are in Supplementary Section I. Dips below the normal value and very tall peaks make the critical-current alternative [C-005] worth excluding explicitly, although dips alone are not decisive.

#### I-5: Exclusion of s± depends on unseen analysis (D-04)

The in-text argument assumes a thin-flake s± state would keep the bulk orientation; the rest is in Supplementary Section III.

#### I-6: The mechanism is not tested, and the DFT route needs a lattice the flakes do not have (E-02, E-03)

No experiment changes nematicity at fixed thickness. The Lifshitz change in the DFT occurs near a = 3.94 Å (p. 19), 4.4% above bulk, while the paper's own microscopy gives a = 3.770 and 3.757 Å (ED Fig. 6f).

## 4. Minor and cosmetic points

- Ref. [54] had already obtained two gaps in FeSe by fitting point-contact spectra; only the separately visible maxima are new (C-03) [C-003].
- The 75 K inflection does not by itself show a strong suppression of the nematic instability (B-03); thin-flake Raman has an unexplained step near 110 to 130 K (B-04).
- The polarization-resolved Raman and five-flake statements rest on missing figures (A-06, C-04).
- Fit totals of about 2.5 meV imply 2Δ/kBTc near 11 at 5.2 K, without comment (D-03).
- The band 0.4 ≤ Z ≤ 0.6 sits below the fitted Z of 0.59 to 0.83 (D-07); independence of the fitted angles from SEM values is not documented (D-06).
- The in-plane current inference is weaker than stated (C-07); the split of the Tc reduction among causes is untested (E-01).
- Fig. 1d seems to plot the 20 nm ρxy ×5 without a label; RN = 19.7 Ω in Fig. 3b disagrees with about 15 Ω from Fig. 3d; 26 versus 28 degrees; 140 versus 150 meV; an unused magnetocaloric paragraph (Methods Topics 2 and 4).
- Clean-crystal line nodes in bulk FeSe [C-012] are not mentioned.

## 6. References

Zhu et al. [C-002] supports the Tc and Hall trends but not a strong Ts suppression. Chibani et al. [C-004] supports the bulk Raman signature, not reading a monotonic rise as suppression. Daghero et al. [C-001] supplies the model used to test the fits. Naidyuk et al. [C-003] supports the point-contact statement only in part. Sprau et al. [C-006] supports the bulk gap description. Most other references were not opened.

## 7. Methods

Sound: inert-atmosphere handling and transfer, EBSD and SEM orientation of edges, STEM with confidence intervals, temperature controls on the contacts, a thick-flake comparison. Gaps: irreproducible fit description, no plasma-damage control, uncorrected Raman background, field-model comparison, and no device counts, data deposit or code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Publish the BTK code and data, and show that the quoted parameters give the curves (I-1).
2. Fit all thicknesses with one model on several devices, and measure edges at 45 degrees or use an independent gap probe (I-1).
3. Background-corrected quasi-elastic Raman analysis, or a direct nematic probe, on thin flakes (I-2).
4. Full-spectrum field fits (I-3); contact-size estimate and contact-resistance series (I-4).
5. Vary nematicity at fixed thickness (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bulk nematic response suppressed | established in part |
| B-02: three probes establish weakened order | established in part |
| B-05: transition strongly weakened and unresolved | established in part |
| C-08: spectra evolve with orientation | established |
| D-02: gap almost entirely d-wave | established in part |
| D-08: thinner flakes have more d-wave | established in part |
| D-09: s-to-d crossover | established in part |
| D-10: exfoliation switches symmetry | established in part |
| D-11: angle, field, temperature, model confirm it | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc falls with thickness | 1 | Supported | none | High |
| A-02 | Hall response changes with thickness | 1 | Supported | none | High |
| A-03 | Pocket populations largely unchanged | 2 | Supported | none | Medium |
| A-04 | 350 nm needs a high-mobility carrier | 2 | Supported | none | Medium |
| A-05 | c-axis unchanged | 1 | Supported | none | High |
| A-06 | Polarization Raman shows no symmetry change | 2 | Cannot Evaluate | Minor | High |
| B-01 | Bulk nematic response suppressed | 2 | Partially Supported | Major | Medium |
| B-02 | Three probes establish weakened order | 2 | Partially Supported | Major | Medium |
| B-03 | Kink replaced by inflection near 75 K | 2 | Partially Supported | Minor | Medium |
| B-04 | No bulk-like redistribution down to 14 K | 2 | Partially Supported | Minor | Medium |
| B-05 | Transition strongly weakened, not resolved | 2 | Partially Supported | Major | Medium |
| B-06 | Bulk Raman reproduces prior work | 1 | Supported | none | High |
| C-01 | Contacts are ballistic | 2 | Cannot Evaluate | Major | Medium |
| C-02 | Thick flake looks nodeless | 2 | Supported | none | Medium |
| C-03 | Multigap features new to point contacts | 2 | Partially Supported | Minor | Medium |
| C-04 | Peak seen in five flakes | 2 | Cannot Evaluate | Minor | High |
| C-05 | Peak has intrinsic-like features | 2 | Supported | none | Medium |
| C-06 | Doppler shift rather than vortex smearing | 3 | Unsupported | Major | Medium |
| C-07 | Current is mainly in plane | 2 | Partially Supported | Minor | Medium |
| C-08 | Spectra evolve with edge orientation | 3 | Supported | none | Medium |
| D-01 | Bulk gap is anisotropic s-wave | 1 | Supported | none | Medium |
| D-02 | Gap almost entirely d-wave | 3 | Partially Supported | Major | Medium |
| D-03 | Total gap near 2.5 meV | 2 | Partially Supported | Minor | Medium |
| D-04 | Contradicts s± bound-state scenario | 3 | Cannot Evaluate | Major | Medium |
| D-05 | Pure p-wave disfavoured | 2 | Supported | none | Medium |
| D-06 | Fitted and SEM angles agree | 2 | Partially Supported | Minor | Medium |
| D-07 | Zero-bias values within Z = 0.4 to 0.6 curves | 2 | Unsupported | Minor | Medium |
| D-08 | Thinner flakes have more d-wave | 3 | Partially Supported | Major | Medium |
| D-09 | Crossover from s-dominant to d-dominant | 3 | Partially Supported | Major | Medium |
| D-10 | Exfoliation switches pairing symmetry | 3 | Partially Supported | Major | Medium |
| D-11 | Angle, field, temperature, model confirm it | 3 | Partially Supported | Major | Medium |
| D-12 | Broadening argues against severe inhomogeneity | 2 | Supported | none | Medium |
| E-01 | Tc reduction has several causes | 2 | Unsupported | Minor | Medium |
| E-02 | Weakened nematicity enables d-wave | 3 | Unsupported | Major | Medium |
| E-03 | Lattice relaxation gives a Lifshitz change | 3 | Partially Supported | Major | High |
| E-04 | Nematicity tunes pairing in the model | 2 | Supported | none | Medium |
| E-05 | Platform and insight statement | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Daghero (doi:10.1088/0034-4885/74/12/124509) | full_text (arXiv copy) | confirmed |
| C-002 | C. S. Zhu et al. (doi:10.1103/PhysRevB.104.024509) | full_text (arXiv copy) | confirmed |
| C-003 | Yu. G. Naidyuk et al. (doi:10.1103/PhysRevB.96.094517) | full_text (arXiv copy) | confirmed |
| C-004 | S. Chibani et al. (doi:10.1038/s41535-021-00336-3) | full_text (arXiv copy) | confirmed |
| C-005 | G. Sheet (doi:10.1103/PhysRevB.69.134507) | full_text (arXiv copy) | confirmed |
| C-006 | P. O. Sprau et al. (doi:10.1126/science.aal1575) | full_text (arXiv copy) | confirmed |
| C-007 | W. Zhang et al. (doi:10.1073/pnas.2020585118) | full_text (arXiv copy) | confirmed |
| C-008 | M. D. Watson et al. (doi:10.1103/PhysRevLett.115.027006) | full_text (arXiv copy) | confirmed |
| C-009 | L. Farrar et al. (doi:10.1038/s41535-020-0227-3) | full_text (arXiv copy) | confirmed |
| C-010 | D. Liu et al. (doi:10.1103/PhysRevX.8.031033) | full_text (arXiv copy) | confirmed |
| C-011 | P. Bourgeois-Hope et al. (doi:10.1103/PhysRevLett.117.097003) | full_text (arXiv copy) | confirmed |
| C-012 | S. Kasahara et al. (doi:10.1073/pnas.1413477111) | full_text (arXiv copy) | confirmed |
| C-013 | P. Massat et al. (doi:10.1073/pnas.1606562113) | full_text (arXiv copy) | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S11 and Sections I-XI were not available (no arXiv ancillary files; publisher page returned 503; supplementary host blocked).
- The published version was not read; findings apply to arXiv v1.
- References were read as arXiv copies, not the published versions.
- The fit recalculation uses the standard formula; the authors' implementation is unknown.
- No contradicted claim: every adverse verdict is partial, unsupported or not evaluable.
- Values read from figures carry about ±0.1 in G/GN.
- DFT and RPA calculations were not reproduced.
