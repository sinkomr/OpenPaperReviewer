# Review of "Orbital Selective Dirac-like States in EuAgAs Revealed by Polarization Dependent ARPES and DFT"

| | |
|---|---|
| Paper | arXiv:2605.23836v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on EuAgAs at 9–32 eV with two light polarizations and at two temperatures, with DFT. The measurements show two rings of steep hole-like bands around Γ, a strong interchange of their intensity pattern between s and p light, and no resolved change between 9 and 30 K. Those results stand. The topological and orbital readings go further than the evidence. The main reason: after the paper's own 0.5 eV chemical-potential shift, the Dirac point of its calculation lies about 0.5 eV above the Fermi level, so the observed bands do not show a Dirac crossing. The van Hove singularity is calculated but not tested by the data, its higher-order character is not shown, and the orbital assignments rest on single-orbital plots without values or on unavailable supplementary material.

**In plain language.** The authors shone polarized light on a magnetic crystal and mapped how its electrons move. The maps change clearly with the light's polarization and hardly at all when the crystal is warmed past its magnetic transition. The special "Dirac" crossing discussed in the paper sits, by the paper's own calculation, at an energy the experiment cannot see.

## 2. What the paper establishes

- Concentric contours around Γ that grow with binding energy, from steep hole-like bands (B-01), with an intensity pattern set by matrix elements (B-03).
- A clear interchange of that pattern between s and p light (E-01), and four intensity maxima at 21 eV (E-07, E-10).
- No resolved change of the near-E_F bands between 9 and 30 K (D-01), consistent with a weak effect of magnetic order (D-02, D-03); ref. [42] finds the same with 85 eV light [C-002].
- Calculations: a Dirac crossing in the non-magnetic bands at the unshifted level (part of A-03), little change of the steep bands in the AFM state (A-05, D-05), and a saddle point near Γ (C-03).
- Methods done well: both polarizations and both sides of TN were measured; the AFM bands were unfolded for a direct comparison; the chemical-potential shift is disclosed; the azimuthal pattern of the 9 eV maps matches the As-p_x/p_y weights (E-04).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The Dirac character rests on a node that is not observed and lies above E_F (A-03, B-02)

Fig. 1b puts the calculated Dirac point at about 0.0 eV and the shifted Fermi level at about −0.5 eV, so the node is at E − E_F ≈ +0.5 eV (calculation from the figure: 0.0 − (−0.5)). The data (Figs. 2, 4) show steep hole bands and contours that grow with binding energy, which any hole band does. No fit, velocity or crossing is given. Ref. [42] states that the Weyl nodes it predicts for its helical phase lie above the measured E_F [C-002]. The established narrower statement: steep, nearly linear hole-like bands cross E_F around Γ.

#### I-2: Robust topology against magnetic order is not shown (A-06)

Similar-looking AFM and NM bands are no invariant. Moments along a break the C3 axis invoked for protection, and ref. [29], the source of the magnetic structure, finds the Γ–A crossing gapped by 1.05 meV in this state [C-001].

#### I-3: The van Hove singularity is not tested by the data (C-02, C-04)

Three photon energies in mixed polarization (9 and 32 eV p, 21 eV s), shown as 3D blocks, with no inner potential, k_z values or apex energies, cannot show a saddle. With an assumed work function of 4.3 eV and V0 = 10–20 eV, the k_z of each of the three energies moves by half to three quarters of a zone period (calculation in the C-02 block). The calculation itself does have the saddle (C-03).

#### I-4: "Higher-order" van Hove singularity has no quantitative support (C-07)

A higher-order point needs a vanishing Hessian determinant and, in 2D, a power-law DOS [C-008]; in 3D an ordinary saddle gives no DOS divergence [C-010]. The main text shows only a rendered surface; the SI is missing. The point is also about 0.5 eV below E_F.

#### I-5: Orbital assignments exceed what is plotted (E-05, E-06, E-09, E-11)

Fig. 5a plots As-p_x and As-p_y only, on a Min–Max scale without values, so the "dominant" As-p_x contribution to the p-polarized intensity is not shown against other orbitals. (Over a whole ring, threefold symmetry makes the p_x and p_y weights equal.) No matrix element is calculated, and the calculated Fermi radii (0.057, 0.177 Å⁻¹) differ from the measured ones (0.10 ± 0.01, 0.20 ± 0.02 Å⁻¹). The Eu-d_yz assignment is only in the missing SI. The Eu-d_xy statement rests on a one-orbital calculation with no band-by-band comparison with data (Fig. 5b shows only broad features along the same directions), although the text cites agreement with experiment. The established narrower statement: the 9 eV angular pattern is consistent with in-plane As-p character, radial-like on one ring and tangential-like on the other.

#### I-6: Photon energy "selecting orbital character" is an interpretation (E-08)

The intensity changes with photon energy. Cross-sections, final states and k_z all change with it, and they are not separated.

## 4. Minor and cosmetic points

- E-02 (cosmetic): the outer-pocket description is swapped: Fig. 5a shows it strong at top/bottom under p and left/right under s.
- E-03: the parity rule applies only in the mirror plane [C-009].
- A-01: the ↑↑↓↓ structure is disputed by the helix reported in ref. [42] [C-002].
- C-01, C-06: "small k_z dependence" covers only |k_z| ≤ 0.15 Å⁻¹, while Fig. 1c pockets close along k_z; no k_z dispersion is extracted from data.
- C-05: ref. [39] is about ZrAs2 and predicts nothing for EuAgAs [C-004].
- C-08, D-04, F-05: correlation enhancement, "As and Ag sp" and "promising platform in correlated materials" are unsupported.
- The Note added omits that ref. [42] also reports ARPES on EuAgAs with overlapping results.
- Fig. 1d has an undiscussed feature near 9–10 K.
- The cited titles of refs. [19] and [20] read EuCd2P2; the records are on EuCd2As2 [C-012, C-013].
- Ref. [38] has a placeholder URL; no crystal growth or data statement is given.

## 6. References

Refs. [26], [27], [29], [40], [42] support their use; [9] supports in part (a different compound); [39] does not support its use. Ref. [36] was not read. Refs. [29] and [42] were read as arXiv preprints.

## 7. Methods

Resolution, polarization control and a temperature comparison across TN are sound. Missing: sample characterization, k_z determination, fitted dispersions with uncertainties, orbital weights on an absolute scale, matrix-element simulation, data and SI.

## 8. What would settle the open questions

1. State E_DP − E_F and, if a Dirac claim is wanted, reach the node (K dosing or pump–probe ARPES). 
2. A single-polarization photon-energy scan with V0 fit and apex energy versus k_z.
3. Curvature coefficients and DOS at the saddle.
4. Absolute orbital weights and one-step simulations for both polarizations.
5. Magnetic-space-group analysis of the Γ–A crossing in the AFM state.
6. The SI, MDC fits and the spectra.

Items 1, 2 and 4 are the smallest set for the headline findings. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: nearly linear Dirac-like dispersion | established in part |
| C-02: ARPES hints at the DFT vHS | established in part |
| C-07: higher-order vHS | established in part |
| D-01: no change 9–30 K | established |
| D-02: magnetic order has little influence | established |
| E-01: polarization-dependent intensity | established |
| E-06: DFT reproduces the modulations | established in part |
| E-08: photon energy selects orbital character | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Magnetic ground state | 1 | Partially Supported | Minor | High |
| A-02 | Transition near 12 K | 1 | Supported | none | High |
| A-03 | Dirac point from the C3 axis | 2 | Partially Supported | Major | High |
| A-04 | Chemical-potential shift | 1 | Supported | none | High |
| A-05 | Dirac-like bands preserved in AFM calculation | 2 | Supported | none | Medium |
| A-06 | Robust topology against magnetism | 2 | Unsupported | Major | High |
| A-07 | Localized Eu 4f bands | 1 | Supported | none | High |
| B-01 | Ring-like contours growing with binding energy | 1 | Supported | none | High |
| B-02 | Nearly linear Dirac-like dispersion | 2 | Partially Supported | Major | Medium |
| B-03 | Anisotropy is a matrix-element effect | 1 | Supported | none | High |
| B-04 | Qualitative agreement with DFT | 1 | Supported | none | Medium |
| C-01 | Weak k_z dependence of the FS | 2 | Partially Supported | Minor | Medium |
| C-02 | ARPES hints at the DFT vHS | 2 | Partially Supported | Major | Medium |
| C-03 | Calculated saddle point at Γ | 2 | Supported | none | Medium |
| C-04 | ARPES shows the same upward evolution | 2 | Partially Supported | Major | Medium |
| C-05 | Consistency with a predicted vHS evolution | 1 | Unsupported | Minor | High |
| C-06 | Three-dimensional bands | 2 | Partially Supported | Minor | Medium |
| C-07 | Higher-order vHS | 3 | Partially Supported | Major | High |
| C-08 | vHS would enhance correlations | 2 | Unsupported | Minor | Medium |
| D-01 | No change between 9 and 30 K | 2 | Supported | none | High |
| D-02 | Magnetic order has little influence | 2 | Supported | none | Medium |
| D-03 | Localized 4f moments couple weakly | 2 | Supported | none | Medium |
| D-04 | States are As and Ag sp | 2 | Unsupported | Minor | High |
| D-05 | AFM and NM bands nearly equal near E_F | 2 | Supported | none | Medium |
| E-01 | Polarization changes the intensity | 2 | Supported | none | High |
| E-02 | Which segments are strong | 1 | Contradicted | Cosmetic | Medium |
| E-03 | Even and odd selection rule | 1 | Partially Supported | Minor | High |
| E-04 | DFT projections match the patterns | 2 | Supported | none | Medium |
| E-05 | As-px is the dominant orbital | 2 | Partially Supported | Major | Medium |
| E-06 | DFT reproduces the matrix-element modulations | 2 | Partially Supported | Major | High |
| E-07 | 21 eV weight at four corners | 1 | Supported | none | High |
| E-08 | Photon energy selects orbital character | 2 | Partially Supported | Major | High |
| E-09 | 21 eV states are Eu-dyz | 2 | Cannot Evaluate | Major | High |
| E-10 | Different intensity on equivalent cuts | 1 | Supported | none | Medium |
| E-11 | Higher-binding-energy bands are Eu-dxy | 2 | Unsupported | Major | Medium |
| F-01 | Proposed AFM Dirac semimetal | 1 | Supported | none | High |
| F-02 | Magnetism-tuned topological phases | 1 | Supported | none | High |
| F-03 | Polarization-dependent ARPES was lacking | 1 | Supported | none | Medium |
| F-04 | Note added on the helical-order preprint | 1 | Supported | none | High |
| F-05 | Promising platform | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gazzah et al. (arXiv:2605.16242) | full_text | confirmed |
| C-002 | Soh et al. (arXiv:2605.19347) | full_text | confirmed |
| C-003 | Jin et al. (doi:10.1103/PhysRevB.104.165424) | full_text | corrected |
| C-004 | Hossain et al. (doi:10.1038/s41467-025-58024-w) | full_text | corrected |
| C-005 | Hu et al. (doi:10.1038/s41467-022-29828-x) | full_text | confirmed |
| C-006 | Laha et al. (doi:10.1103/PhysRevB.103.L241112) | full_text | confirmed |
| C-007 | Sprague et al. (doi:10.1103/PhysRevMaterials.8.054411) | full_text | confirmed |
| C-008 | Yuan (doi:10.1038/s41467-019-13670-9) | full_text | confirmed |
| C-009 | Damascelli (doi:10.1103/RevModPhys.75.473) | full_text | confirmed |
| C-010 | Van Hove (doi:10.1103/PhysRev.89.1189) | abstract | confirmed |
| C-011 | Louat et al. (doi:10.1103/PhysRevB.100.205135) | full_text | confirmed |
| C-012 | Roychowdhury et al. (doi:10.1002/advs.202207121) | abstract | confirmed |
| C-013 | Xu et al. (doi:10.1103/PhysRevLett.126.076602) | abstract | confirmed |
| C-014 | Liu et al. (doi:10.1103/PhysRevB.111.L121113) | abstract | confirmed |
| C-015 | Yang (doi:10.1103/PhysRevB.92.165120) | abstract | confirmed |
| C-016 | Moser (doi:10.1016/j.elspec.2016.11.007) | metadata | unverified |
| C-017 | Zhang et al. (doi:10.1038/s43586-022-00133-7) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary information was not supplied and could not be requested (automated run).
- Refs. [9], [26], [27], [39], [40] were read as arXiv versions, not the published ones; [29], [42] are preprints.
- Van Hove (1953) and refs. [19], [20], [28], [35] were read as abstracts only; ref. [36] only as a record.
- Values read from figures (radii, Dirac-point energy, MDC peaks) carry the stated reading uncertainties; Fig. 3a band positions could not be read reliably.
- No raw data were available. No person has checked this review.
