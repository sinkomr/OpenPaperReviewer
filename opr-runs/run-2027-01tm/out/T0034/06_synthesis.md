# Review of "Anomalous Hall enhancement in fully compensated non-collinear antiferromagnetic Cr-doped Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2610.09727v1 (published later as Phys. Rev. B 114, 204422, doi:10.1103/kz93-vvjb; that version was not read) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper calculates that light Cr substitution moves a Berry-curvature peak of Mn3Sn to the Fermi level and raises the intrinsic anomalous Hall conductivity (AHC), and shows Hall data on sputtered Cr-containing films. The calculated shift of the peak is visible in the figures. The films with Cr do keep a much larger zero-field Hall signal on cooling than the undoped film. The weak point is the link between the two: the films appear to hold more Cr than the calculated optimum (estimated about 10-15 % for the best film and up to 30-42 % for the most heavily doped one plotted, against 4-6 %), and the Hall data and numbers match a 2021 preprint (ref. 29) without Sec. II.D saying so, so they are not a new test of the calculation.

**In plain language.** The authors' computer models say that adding a little chromium to a particular magnet should strengthen a useful electrical signal. Thin films with chromium do show a stronger signal, especially when cold. But the films seem to contain more chromium than the models call ideal, and the measurements had been posted before. The match between theory and experiment is therefore looser than the paper says.

## 2. What the paper establishes

- Symmetry allows only sigma_yz for the chosen magnetic order, and the calculation reproduces that (A-06).
- Within the virtual crystal approximation, sigma_yz at the Fermi level rises from about 157 to about 600 S/cm near 4-6 % Cr and falls at higher fractions, changing sign by 25 % (B-01, B-04), because the AHC peak moves toward the Fermi level (B-05).
- The in-plane disturbance from one Cr in the c-axis supercell fades within two layers (D-02).
- Sputtered films with low Cr content keep a Hall signal from 300 to 50 K while the undoped film loses it (E-04, E-06, E-07, E-09); at 300 K the best film's sigma_xy is 46 % above the undoped one (E-10). Loops are shown.
- The paper states that measured and computed values cannot be compared directly (F-01).
- The films have a small net moment at 300 K, and no large one appears with Cr (E-03).
- Background statements are largely borne out by the cited work (A-01, A-04, A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Film composition does not match the calculated window (E-12, E-11)
The agreement claimed between films and calculation rests on "low" Cr content. No composition is reported. Calculation: nominal thicknesses and bulk densities give Cr/(Mn+Cr) of about 10 % for t2 = 0.15 nm (the best film) and 30 % for 0.6 nm (05_methods, Topic 2). The XPS values in ref. 29 [C-001] give 42 % for 0.6 nm and, scaled, about 15 % for 0.15 nm. VCA puts the optimum at 4-6 % and a sign reversal by 25 % (Fig. 2d). At 10-17 % it still gives more than the pristine value, so the best film's gain is not excluded by the calculation; but the 0.6 nm film also keeps the Hall sign and exceeds the control in sigma_xy, where VCA does not predict a gain. The same preprint gives the undoped film as Mn 0.79, Sn 0.21, strongly Mn-rich, and Mn excess matters [C-002]. What survives: both show a non-monotonic dependence on Cr with an optimum (at different estimated concentrations), and Cr films give a larger measured sigma_xy, at low temperature mainly because the control leaves the triangular phase. A composition measurement would decide it.

#### I-2: The experimental data were reported earlier (E-01)
Fig. 5 and the Sec. II.D values match Fig. 3 and the text of arXiv:2107.00959 [C-001], which the paper cites in its introduction as earlier experiment. Sec. II.D presents the films as made "to test these predictions" and does not say the data are reused. Readers should count them as previously reported results compared with new calculations. A provenance statement would resolve it. Two numbers differ: 41.66 against 41.6, and 5.56 against 5.66, where Fig. 5c agrees with the preprint (E-08).

#### I-3: The microscopic mechanism beyond the energy shift is not shown (C-04, C-02)
The 22-fold velocity proxy is defined with v_x and v_y (Eq. 2), while symmetry leaves only sigma_yz; eta is not given; and it compares two different k points. Fig. 2c shows the peak height falling from about 870 to 720 S/cm while it moves to the Fermi level, so a rigid shift may explain the gain without gap or orbital changes. Overlaying VCA sigma_yz on the pristine curve at shifted filling, and integrating the 46/47 contribution with the right components, would decide it.

#### I-4: Intermixing is inferred from a probe with little contrast (E-13)
Mn3Sn and Cr have almost the same electron density at bulk values (1.99 and 2.00 e/A^3, calculation; dispersion corrections from memory change this to 1.96 and 1.99), so weak or missing XRR superlattice peaks do not show that the layers are gone. Ref. 29 itself presumes the multilayers remain modulated in composition [C-001]. Whether the "modulation-doped" films are alloys or stacks decides whether they can be compared with a uniform-alloy model. STEM-EDS or neutron reflectivity would show it.

#### I-5: Suppression of low-temperature phases and stabilization of order are stated more broadly than shown (E-05, F-02)
The evidence shown is Hall retention and magnetization for low-Cr films down to 50 K, about where a glass phase is reported [C-007]; 10 K Hall data are mentioned but are in the supplement. At higher Cr the paper itself reports a different magnetic phase. Magnetic structure was not measured. Supported form: low-Cr films show no sign of the helical transition and keep their Hall response to 50 K.

## 4. Minor and cosmetic points

- "About 400 %" enhancement: 603 against 157 S/cm is about 280 % (B-03).
- Fig. 3d: the largest channel is dx2-y2/dxz (0.082), not dx2-y2/dz2 (C-03); the caption's panel letters are swapped (C-06).
- Fig. 4b: standard deviation 18.5° exceeds RMS 10.7° for the same layer, by a similar factor in other layers, so the absolute angles are uncertain (D-03).
- 5.56 should read 5.66 µΩ cm (E-08).
- 'Fully compensated' (title) is not shown: ref. 29's films have about 0.02 µB per Mn at 300 K (calculation) and no computed moment is in the main text; 'nearly compensated' is supported (F-03).
- The 1 % Mn shift is reported for the Nernst maximum (A-02); ref. 19 places Weyl points, not hot spots, below E_F (A-03).
- Gap comparison uses two different k points (C-01).
- Supercell trend rests on one arrangement per point, with very different sizes (D-01).
- No comparison data for "comparable to other doped systems" (E-14); the link between doping route and supercells is not tested (E-15).
- Supplement-dependent claims could not be judged (B-02, B-06, C-05, D-04, E-02). B-02 is a headline claim.
- Ref. 32 is a placeholder; ref. 47 repeats ref. 16.

## 5. Concerns raised at intake

Not a focused review.

## 6. References

Refs. 29, 15 and 28 support their use. Ref. 14 supports the Mn sensitivity for the Nernst effect only. Ref. 19 supports Weyl points below E_F. Ref. 24 was read as abstract only; it supports the reproducibility and co-doping statements.

## 7. Methods

Sound: dense adaptive k sampling, symmetry check of tensor components, shown Hall loops, standard conversion to conductivity. Gaps: composition not measured or not reported; XRR contrast; no uncertainties or replicate films; rho_xx not shown; VCA and supercells differ by large factors; no data or code statement.

## 8. What would settle the open questions

1. Bulk and depth-resolved composition of every film (I-1, I-4).
2. A statement of which data come from ref. 29 (I-2).
3. Rigid-shift comparison and correct-component 46/47 analysis (I-3).
4. Replicate films with rho_xx, uncertainties and a composition-matched control (I-1).
5. Magnetization to 2 K or neutron diffraction on doped films (I-5), and moment values (F-03).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: VCA enhancement window | established (within VCA) |
| B-02: coplanar order largely preserved | not established from the material available (Cannot Evaluate) |
| C-04: mechanism | established in part |
| E-05: suppression of helical/glass phases | established in part |
| E-11: Cr enhances measured AHC | established in part |
| E-12: agreement with calculated trend | established in part |
| F-02: effective strategy over wide temperature range | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IT stability window | 1 | Supported | none | Medium |
| A-02 | 1 % Mn shifts the maximum | 1 | Partially Supported | Minor | High |
| A-03 | Hot spots below E_F | 1 | Partially Supported | Cosmetic | High |
| A-04 | Reported AHC of modulation-doped films | 1 | Supported | none | High |
| A-05 | Cr and Fe/Cr co-doping | 1 | Supported | none | Medium |
| A-06 | Symmetry selection in type-I order | 2 | Supported | none | High |
| A-07 | Pristine hot spot | 2 | Supported | none | Medium |
| B-01 | VCA enhancement window | 2 | Supported | none | Medium |
| B-02 | Coplanar order preserved | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | 400 % enhancement | 2 | Contradicted | Minor | High |
| B-04 | Decline and sign reversal | 2 | Supported | none | Medium |
| B-05 | Hot spot moved toward E_F | 2 | Supported | none | Medium |
| B-06 | Canting test | 2 | Cannot Evaluate | Minor | High |
| C-01 | Gap narrows at the selected point | 2 | Partially Supported | Minor | Medium |
| C-02 | Velocity proxy rises 22-fold | 2 | Unsupported | Major | Medium |
| C-03 | Dominant orbital channel | 2 | Contradicted | Minor | High |
| C-04 | Mechanism | 2 | Partially Supported | Major | Medium |
| C-05 | Local terms are smooth | 2 | Cannot Evaluate | Minor | High |
| C-06 | Fig. 3 panel assignment | 1 | Contradicted | Cosmetic | High |
| D-01 | Supercells show the same trend | 2 | Partially Supported | Minor | High |
| D-02 | Perturbation is localized | 2 | Supported | none | High |
| D-03 | Angle statistics in Fig. 4(b) | 2 | Contradicted | Minor | High |
| D-04 | Canting angles stay small | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Experimental test of the predictions | 2 | Partially Supported | Major | High |
| E-02 | Films keep the Mn3Sn structure | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | No large net moment | 2 | Supported | none | Medium |
| E-04 | Low-T transition suppressed in low-Cr films | 2 | Supported | none | Medium |
| E-05 | Suppression of helical or spin-glass phases | 2 | Partially Supported | Major | Medium |
| E-06 | Undoped film reference | 1 | Supported | none | High |
| E-07 | Optimum Cr thickness | 2 | Supported | none | Medium |
| E-08 | Temperature value at 50 K | 2 | Contradicted | Minor | High |
| E-09 | Zero-field AHC values | 2 | Supported | none | Medium |
| E-10 | Room-temperature enhancement of 46 % | 2 | Supported | none | Medium |
| E-11 | Cr enhances the measured AHC | 2 | Partially Supported | Major | Medium |
| E-12 | Agreement with the calculated low-doping trend | 2 | Partially Supported | Major | Medium |
| E-13 | Full intermixing | 2 | Unsupported | Major | Medium |
| E-14 | Retention comparable to other dopants | 2 | Unsupported | Minor | High |
| E-15 | Doping method and local configuration | 2 | Unsupported | Minor | Medium |
| F-01 | Measured and computed values not directly comparable | 1 | Supported | none | High |
| F-02 | Stabilizes order and improves transport | 2 | Partially Supported | Major | Medium |
| F-03 | Fully compensated | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Chen et al., arXiv:2107.00959 | full_text | confirmed |
| C-002 | T. Chen et al., doi:10.1038/s41467-020-20838-1 | full_text | confirmed |
| C-003 | J. Kübler and C. Felser, doi:10.1209/0295-5075/120/47002 | full_text | confirmed |
| C-004 | N. H. Sung et al., doi:10.1063/1.5021133 | full_text | confirmed |
| C-005 | R. Yano et al., doi:10.1021/acs.cgd.4c00104 | abstract | confirmed |
| C-006 | C. Singh et al., doi:10.1038/s41535-024-00657-z | full_text | confirmed |
| C-007 | J. M. Taylor et al., doi:10.1103/PhysRevB.101.094404 | full_text | confirmed |
| C-008 | L. Bellaiche and D. Vanderbilt, doi:10.1103/PhysRevB.61.7877 | abstract | confirmed |
| C-009 | S. S. Tsirkin, doi:10.1038/s41524-021-00498-5 | full_text | confirmed |
| C-010 | N. Nagaosa et al., doi:10.1103/RevModPhys.82.1539 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not obtained (no arXiv ancillary files; APS pages returned HTTP 403). The published version was not read and may differ from v1.
- Ref. 24 and the VCA benchmark were read as abstracts; other sources mostly as preprints.
- Composition estimates use nominal thicknesses and bulk densities; the XPS values come from the preprint. X-ray dispersion corrections used in the contrast estimate are recalled values.
- Background references with no identifier were not checked.
- No raw data or code were available; nothing was recalculated from first principles.
