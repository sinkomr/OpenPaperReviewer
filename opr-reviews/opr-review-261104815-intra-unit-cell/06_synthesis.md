# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2Pb0.8Sr2CaCu2O8+δ"

| | |
|---|---|
| Paper | arXiv:2611.04815, v1 (3 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses a superconducting Pb tip on Pb-doped Bi2212 at 1.6 K and reports (i) a narrow zero-bias conductance peak whose height scales close to 1/R_J², read as phase-diffusive Josephson tunnelling, and (ii) atomic-scale maps in which this peak is strong near O sites and weak at Cu sites and along the Cu–Cu diagonals, which a bilayer d-wave model with Wannier-function tunnelling reproduces through cancellation of opposite-sign pair amplitudes. The observations are shown clearly and match both the pattern predicted for an s-wave tip on d-wave Bi2212 [38] and an independent report on pristine Bi2212 [46]; 26 of 30 claims are Supported. The main limitation is the strength of the concluding claim (E-01): all map data come from a single ~4 × 4 unit-cell field at one setpoint; the pair-tunnelling origin rests on one resistance series; the model is compared only visually, for the d-wave state alone; and an asymmetry between the two O sublattices is left unexplained. The result is a credible real-space illustration consistent with d-wave pairing rather than a demonstration that, on its own, discriminates the sign change.

**In plain language.** Cuprate superconductors pair electrons in a "d-wave" state whose sign flips between perpendicular directions. The authors used a lead tip to pass electron pairs into a cuprate crystal and mapped, atom by atom, where the pair current is strong. It is strong over oxygen positions and vanishes over copper positions and along diagonals, as a calculation of the sign-changing state predicts. The pattern is convincing in the one small area shown, but more areas, settings and comparison calculations would be needed before it counts as independent proof of the sign change.

## 2. What the paper establishes

- **A zero-bias Josephson-like feature with a Pb tip** (B-01, B-03, B-04). Fig. 1(c,d): the peak emerges inside the hard Pb gap and grows with junction conductance; the dependence on 1/R_J² is close to linear (a power law fitted to values read from the figure gives an exponent of about 1.8 in 1/R_J). This is consistent with phase-diffusive pair tunnelling as described in [31] and Randeria et al. The Pb gap edge stays at ±1.4 mV through the series, which argues against tip heating.
- **A clear intra-unit-cell modulation** (C-01, C-09). In Fig. 2(b,c) g0 varies by a factor 3–5 within the unit cell, well above the noise, and the same modulation appears in independently recorded line spectra (Fig. 3(c–g)).
- **O-site maxima, Cu-site and diagonal minima** (C-02, C-03, C-04, C-05, C-07, C-08). The four Cu-site spectra lack the zero-bias peak present at the O sites, and g0 is low at plaquette centres and along the diagonals. The pattern does not simply follow topography: it is low at both topographic maxima (Cu, under Bi) and minima (plaquette centres).
- **The contrast sits in the narrow pair peak** (C-10). Wide-bias spectra along the same path are nearly uniform (Fig. 3(e)), so the contrast is not in the quasiparticle background.
- **A sound model** (D-01 to D-06). The model uses established ingredients [44], [45] and the formalism of [38]. Its symmetry argument for diagonal zeros is correct for an ideal junction, and it reproduces the principal features. The d-wave interference reading is consistent, and [38] argues that Cu-site and diagonal zeros are generic signatures of dx2−y2 symmetry.
- **Accurate citation of context** (A-02, E-02, E-03, E-04). The cited works support the statements they are attached to. The concurrent independent study [46] is acknowledged in the Note added and supports the same qualitative pattern.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The concluding claim (E-01) is stated more strongly than one field of view and a visual model comparison support.** The abstract says the results "reveal how the sign-changing d-wave superconducting order parameter manifests itself" and provide "complementary evidence". The strongest reading supported is that, in one field of Pb-doped Bi2212, the zero-bias Josephson pattern matches the dx2−y2 prediction. Four gaps keep it from being a discriminating test on its own:
1. *Replication.* All maps and site spectra come from one ~1.6 nm × 1.4 nm field (Fig. 1(b) box); the number of fields, tips and crystals is not stated, and doping and Tc are not given (Topic 4).
2. *Pair-tunnelling origin.* This rests on one R_J series at one point (Fig. 1). B-05 calls it "established", but no µV-scale I(V), temperature or field dependence, or Ic estimate is shown (Topic 1; [31] and Randeria et al. used such tests).
3. *Setpoint and model conditions.* Maps are at a single constant-current setpoint (30 mV, 85 nA) while the model is at fixed height and plots |Ic| rather than the measured ∝ Ic² (Topic 2, Topic 5). The independent observation in [46] at a different setpoint makes a pure setpoint artefact less likely.
4. *Model comparison.* Only the d-wave state is computed and the comparison is visual. The C4-symmetric model gives equal response on both O sublattices. The data show the bond-direction O sites along path A about 1.5 times stronger than those along B (Fig. 2(c): 5.6–10 nS vs ~3.6–6.4 nS), and the map in Fig. 2(b) is dominated by one sublattice. The paper notes only that "detailed peak amplitudes vary between the two paths" (p4 L). Tip anisotropy, intra-unit-cell nematicity of the kind reported for Bi2212 in quasiparticle STM (Lawler et al.), or an s admixture to the gap could each cause this. An s admixture would itself carry phase information, so the asymmetry deserves analysis rather than a passing mention (D-05).

Resolution: maps from several fields, at least two setpoints and two tips, with site-averaged Cu, Ox, Oy and plaquette-centre values; and Ic² maps for d, s and d+s states under the experiment's conditions, overlaid on measured line cuts.

## 4. Minor and cosmetic points

- B-05 (Minor): "Having established the Josephson tunneling response" overstates Fig. 1. "Consistent with" (the paper's own wording elsewhere) is what is shown.
- C-06 (Minor): the "strong directional dependence" between bond and diagonal profiles follows partly from geometry. The diagonals through Cu never pass through O sites (O lies 1.35 Å from them), so any O-localized signal gives the same contrast. A profile parallel to the diagonal through O sites, or a spot-shape comparison with Fig. 4(b), would test nodal lines directly.
- A-03 (Minor): g0 includes the quasiparticle background (≈2 nS at Cu and on the diagonals; ≈15–20 nS at ±0.3 mV at the highest conductance in Fig. 1(c)), which is neither subtracted nor mapped. The modulation amplitude for Figs. 2–3 is not stated.
- Fig. 1(d) (Cosmetic): the y-axis reads "g0 (µS)"; the values match the nS inset of Fig. 1(c) and the nS maps, so the unit should be nS (B-03).
- Fig. 2(a,b) (Cosmetic/Minor): the 2 Å scale bars imply a Cu–Cu spacing of about 3.2 Å for the overlaid lattice, against 3.83 Å (Fig. 4) and ~0.37 nm (Fig. 2(c)). The overlaid lattice is non-orthogonal, and no drift correction or registration procedure is described (Topic 3).
- C-07: the O-site zero-bias peak is clear at O-2 and weak at O-1 (Fig. 3(a)). "Pronounced" fits only some of the four sites; the selection rule for "representative" sites is not given.
- Peak heights along path A vary by a factor ~1.8 (5.6–10 nS) without comment (C-09).
- The model's doping row from [44] and numerical parameters (k-mesh, Matsubara cut-off) are not stated (D-01, Topic 7).
- No data or code availability statement (Topic 7).
- Fig. 4 overlaps substantially with the single-layer prediction of [38] Fig. 1. The new theoretical element is the bilayer model, which could be stated more plainly.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [38] Choubey & Hirschfeld (2024), read in full: **Supports**. It predicts O-site maxima, zeros above Cu and along diagonals, LDOS maxima near Cu, and a unit-cell-averaged Ic of zero. The paper's model and interpretation follow it closely. It also predicts equal magnitude on both O sublattices.
- [31] Naaman et al. (2001), read in full: **Supports** g0 ∝ Ic² in the phase-diffusive regime. It also shows that more tests than R_N scaling were used to establish pair tunnelling in STM.
- [45] Choubey et al. (2017), read in full: **Supports** use of its Cu dx2−y2 Wannier functions.
- [46] Wei et al. (2026), read in full: **Supports** the Note added. It independently reports O-site maxima and diagonal zero lines in pristine Bi2212 at 50 mK with a different setpoint, and uniform maps on Pb.
- Also opened: [42] abstract (Pb suppresses supermodulation, nearly gone at x = 0.8); [44] (bilayer TB parameters for several dopings); [32] abstract; [34] (IJRN normalization in JSTM); Randeria et al. (2016) and Lawler et al. (2010), not cited by the paper, used as benchmarks.
- Bibliographic records: all 39 references with identifiers match as cited; [9], [17], [18], [39] match on Crossref. [35] was not returned by Crossref, and [7] and [43] have no identifier; these were not checked. No correction or retraction notices.

## 7. Methods

- Topic 1 (Josephson junction): sound for "consistent with"; a second, independent pair-tunnelling test is lacking.
- Topic 2 (mapping and setpoint): the constant-current setpoint gives a reasonable normalization, and the contrast is not topographic. Only one setpoint is used, and the model condition differs.
- Topic 3 (registration and calibration): the procedure is not described, the scale bars are inconsistent with a0, and the overlay is non-orthogonal. The qualitative site assignment is credible.
- Topic 4 (replication): one field; tips and crystals not counted; unexplained amplitude variations.
- Topic 5 (model): the physics is sound and matches [38]. Only d-wave is computed, the comparison is visual, and |Ic| is plotted rather than Ic².
- Topic 6 (units): Fig. 1(d) unit label. Topic 7 (availability): no statement.

## 8. What would settle the open questions

There is no Critical finding. Items 1–3 would resolve the Major finding.
1. g0 maps from several fields of view and at least two tips and two setpoints, reporting mean and spread of g0 at Cu, Ox, Oy and plaquette centres (E-01, C-02, Topic 2, Topic 4).
2. Ic² maps computed for d-wave, s-wave and d+s states at the experiment's setpoint condition, overlaid quantitatively on the measured line cuts (D-05, D-06, E-01).
3. An independent Josephson test at the mapped location: µV-scale I(V) fitted to the phase-diffusion form, or the peak's disappearance above the Pb Tc (B-05).
4. A g0 profile parallel to a diagonal through O sites, or a spot-shape analysis, to separate diagonal nodal lines from O-site localization (C-06).
5. A map of the background conductance at ±0.3–0.5 mV in the same field (A-03, C-05).
6. Corrected Fig. 1(d) unit and Fig. 2 scale bars; the registration procedure; the crystal doping and Tc; and data and code availability.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: zero-bias enhancement grows with junction conductance | established |
| B-03: g0 approximately linear in 1/R_J² | established |
| B-04: consistent with phase-diffusive Josephson tunnelling | established |
| C-01: pronounced intra-unit-cell modulation | established |
| C-02: maxima near O sites | established |
| C-03: suppression near Cu sites | established |
| C-04: weaker response along diagonals | established |
| C-07: site spectra, peak at O, suppressed at Cu | established |
| D-05: model reproduces principal spatial features | established |
| D-06: d-wave interference interpretation | established |
| E-01: reveals manifestation of sign-changing d-wave order; complementary evidence | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pb tip, 1.4 meV gap, Josephson junction | 1 | Supported | | High |
| A-02 | Pb suppresses supermodulation [39–42] | 1 | Supported | | Medium |
| A-03 | g0(r) recorded as local Josephson response | 2 | Partially Supported | Minor | Medium |
| A-04 | Coherence peaks at ±20 meV | 1 | Supported | | High |
| A-05 | Superconducting region, not pseudogap | 1 | Supported | | Medium |
| B-01 | Zero-bias enhancement grows with 1/R_J | 2 | Supported | | High |
| B-02 | g0 ∝ Ic² in phase-diffusive regime [31, 43] | 1 | Supported | | High |
| B-03 | g0 approximately linear in 1/R_J² | 2 | Supported | | High |
| B-04 | Consistent with phase-diffusive Josephson tunnelling | 2 | Supported | | Medium |
| B-05 | Josephson response "established" | 2 | Partially Supported | Minor | Medium |
| C-01 | Pronounced intra-unit-cell modulation | 2 | Supported | | High |
| C-02 | Maxima near O sites | 2 | Supported | | Medium |
| C-03 | Suppression near Cu sites | 2 | Supported | | Medium |
| C-04 | Weaker response along diagonals | 2 | Supported | | Medium |
| C-05 | Diagonal residual from quasiparticle background | 1 | Supported | | Medium |
| C-06 | Strong directional dependence | 2 | Partially Supported | Minor | Medium |
| C-07 | Site spectra: peak at O, suppressed at Cu | 2 | Supported | | Medium |
| C-08 | Line-scan maxima coincide with O | 2 | Supported | | Medium |
| C-09 | Reproducible across lattice periods | 1 | Supported | | High |
| C-10 | Site-dependent Josephson contribution | 2 | Supported | | Medium |
| D-01 | Bilayer TB [44] and Wannier functions [45] | 1 | Supported | | Medium |
| D-02 | Eq. (1) pair-transfer amplitude [38] | 1 | Supported | | High |
| D-03 | LDOS max at Cu; Ic max near O | 2 | Supported | | High |
| D-04 | J(y,x) = −J(x,y), diagonal cancellation | 1 | Supported | | High |
| D-05 | Model reproduces principal features | 2 | Supported | | Medium |
| D-06 | d-wave interference interpretation | 2 | Supported | | Medium |
| E-01 | Reveals d-wave manifestation; complementary evidence | 2 | Partially Supported | Major | Medium |
| E-02 | JSTM of cuprate d-wave "relatively unexplored" | 1 | Supported | | Medium |
| E-03 | JSTM on FeSe revealed nodeless d-wave [32] | 1 | Supported | | Medium |
| E-04 | Independent study, similar observations [46] | 1 | Supported | | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choubey & Hirschfeld, PRB 110, 184519 (2024) [38] | full_text | confirmed |
| C-002 | Naaman, Teizer & Dynes, PRL 87, 097004 (2001) [31] | full_text | confirmed |
| C-003 | Choubey et al., PRB 96, 174523 (2017) [45] | full_text | confirmed |
| C-004 | Wei et al., arXiv:2610.38421 (2026) [46] | full_text | confirmed |
| C-005 | Liu et al., Chin. Phys. B 28, 077403 (2019) [42] | abstract | confirmed |
| C-006 | Randeria et al., PRB 93, 161115 (2016) | full_text | confirmed |
| C-007 | Lawler et al., Nature 466, 347 (2010) | full_text | confirmed |
| C-008 | Hamidian et al., Nature 532, 343 (2016) [34] | full_text | confirmed |
| C-009 | Drozdov et al., Nat. Commun. 9, 5210 (2018) [44] | full_text | confirmed |
| C-010 | Li et al., arXiv:2610.34382 (2026) [32] | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists for the paper, and the arXiv page lists no ancillary files. No raw data were available, so all values were read from the figures by eye (Fig. 1(d) points, Fig. 2(c,d) profiles, Fig. 3(a,b) zero-bias values) and carry roughly ±0.3 nS or ±5% reading uncertainty.
- The supplementary materials of [38] (analytical proof) and [46] (its Bi2212 figure S11) were not read.
- References [7], [35] and [43] had their records not checked. Other cited background works were checked as records only and were not read.
- The full texts of [31], [34], [38], [45] and Lawler et al. were read as arXiv versions, not the published versions.
- [32] and [46] are unrefereed preprints; [32] shares authors with the paper.
- The run was automated and no human checked it. Phase 7 was not done in a fresh context because no sub-agent tool was available (see 07_verification.md).
