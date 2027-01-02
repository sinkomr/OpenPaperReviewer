# Review of "Momentum-Resolved Kondo Hybridization of Nonsymmorphic Dirac-Derived Bands in CeAgBi2"

| | |
|---|---|
| Paper | arXiv:2611.10417v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES, Ce 4d–4f resonant photoemission and DFT on CeAgBi2, and says they show directly that Bi square-net Dirac-derived bands take part in Kondo hybridization. The electronic-structure part largely holds: steep near-linear branches are observed, they match the calculated Bi 6p bands, and Ce 4f resonant features are present. The central hybridization claim is not established. It rests on broad, uneven 4f intensity near the Fermi level in which no band can be traced, no bending, gap or temperature evolution is shown, matrix-element effects are not tested, the two cleaves differ, and the model used for comparison treats symmetry-equivalent bands differently.

**In plain language.** The material has fast-moving electrons in a bismuth layer and nearly stationary ones on cerium atoms. The measurements show each kind. They do not yet show the two kinds mixing, which is the paper's main point. The mixing may well happen.

## 2. What the paper establishes

- The calculated band structure has symmetry-required crossings and nodal lines, and the relevant bands are mainly Bi2 6p (A-01, A-02, A-04, A-05).
- Steep, near-linear branches are seen along X̄–Γ̄–X̄, with Fermi momenta close to the calculated ones (B-03, B-08). The inner-branch (D2) crossing near −0.37 eV agrees with the calculation (B-06).
- The branches depend little on photon energy, supporting a quasi-two-dimensional assignment (B-09, B-11).
- Ce 4f resonant enhancement and the three standard 4f features are clear (C-01, C-02).
- The cited precedents say what they are cited for (E-01, E-02, E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Participation of the Dirac branches in hybridization is not shown (D-03, D-04, E-05, D-02, E-06)

**Observation.** In Fig. 4a the near-E_F 4f intensity is non-uniform. No Dirac branch can be traced into the f level in either panel: S1 has faint near-vertical streaks at |k| ≈ 0.4–0.6 Å⁻¹ that may be the steep bands, but they are not fitted, and the branch positions are marked by arrows. No dispersion bending, hybridization gap or temperature dependence is presented. S1 shows weak maxima near |k| ≈ 0.4–0.55 Å⁻¹; S2 shows broad patches from about 0.4 to 0.85 Å⁻¹ that cover the arrows of D1, D2 and the Γ-centred electron band. The text assigns the S1 effect to D1 and the S2 effect to D2. Intensity near D1 does recur in S2, but in a patch too broad to separate the branches.

**Further points.** The D2 arrows in Fig. 4a2 (|k| ≈ 0.70–0.74 Å⁻¹) do not sit at a Fermi crossing of Fig. 2c (0.63 and 0.81 Å⁻¹). Matrix elements, which weight all photoemission intensity [C-014] and strongly shape 4f intensity at this resonance [C-012], are not tested.

**Estimate (calculation, with assumptions).** For v ≈ 3.8 eV·Å and the paper's V = 30 meV, quoted for the other cut, a flat band has more than about 10% conduction character only within |Δk| ≈ 3V/v ≈ 0.02 Å⁻¹ of a crossing, a full window of about 0.05 Å⁻¹. The observed patches are 3 to 10 times wider. Neighbouring crossings, the unstated momentum resolution and the position of ε_f could account for part of this, so the estimate is indicative only.

**Consequence.** "Direct spectroscopic evidence" (D-03), "establish" (D-04), the abstract's closing statement (E-05) and the link to theory proposals (E-06) do not follow. What remains is that 4f intensity depends on momentum.

**Would resolve it.** Temperature-dependent, high-resolution resonant ARPES on this cut with a second polarization, resolving the D1 and D2 dispersions as they approach the f level.

### 3.2 Major

#### I-2: The model comparison does not support the assignment (D-05, D-06)

![Fig. 4b of the paper: coupled and dashed uncoupled bands about X̄](figures/fig4b_model.png)

*What to look at: about each X̄, a solid (coupled) line on one side has its mirror image drawn dashed (uncoupled). From Fig. 4b of Luo et al., arXiv:2611.10417v1; cropped.*

Coupled bands sit at |k| ≈ 0.38, 0.52 and 0.76 Å⁻¹, dashed ones at 0.63 and 0.88. With X̄ at 0.70, 0.52 and 0.88 are mirror partners, as are 0.63 and 0.76. Crystal periodicity and E(k) = E(−k) make partners equivalent, and the figure itself colours each pair as one branch, so they should couple alike. ε_f, bare bands and V for this cut are not given, and the comparison with data is by eye. The statement that the model ties the enhanced weight to mixed Dirac–f states therefore reflects how the model was built. A symmetric model fitted to extracted peak positions would resolve this.

#### I-3: Hybridization along Γ̄–M̄ is not demonstrated (C-04, C-05, C-06, C-07)

Figs. 3c and 3d show a flat band of uneven intensity. No dispersive band is visible that could bend, and the conduction-band intersections are not located independently. The two arrows near Γ̄ (about −0.09 and +0.15 Å⁻¹) are not symmetric. The model of Fig. 3e shows steep bands that the data do not, so there is no observed reconstruction for it to capture. Off-resonance band positions on the same cut, and EDC and MDC fits, would resolve it.

#### I-4: "Heavy quasiparticle" states are asserted, not shown (C-03)

A 4f¹5/2 peak at E_F is expected for a Kondo-type Ce ion with or without coherent heavy bands. No temperature, mass, linewidth or dispersion is given. Transport work puts the coherence scale near 10 K, with a stated ambiguity against crystal-field effects, and T_N at 6.4 K [C-002]; Ce 3d–4f resonant ARPES on CeAgSb2 found largely localized 4f electrons [C-013]. Temperature-dependent spectra would settle it.

#### I-5: Preserved connectivity under renormalization is not tested (E-04)

Nonsymmorphic symmetry already requires this degeneracy in a paramagnetic band structure [C-001], and we infer that symmetry-preserving interactions would not lift it. The crossing observed, as a broad EDC feature, lies near −0.4 eV, more than ten times V below E_F, where hybridization at E_F would hardly act. The narrower statement that holds: the data are consistent with the symmetry-required crossing there. A crossing close to E_F, followed through the coherence temperature, would test the claim.

## 4. Minor and cosmetic points

- B-05: the "extrapolated crossing energy" of −0.69 eV for D1 is the lowest fitted data point, at |k| ≈ 0.79 Å⁻¹, not on X̄. A straight extension of the D1 line to X̄ would give about −1.07 eV (−0.9 to −1.1 eV), though the band appears to turn upward first.

![Fig. 2e of the paper: MDC dispersions with labelled energies](figures/fig2e_fits.png)

*What to look at: each labelled energy is where that branch's data stop. From Fig. 2e of Luo et al., arXiv:2611.10417v1; cropped.*

- B-07: the EDC feature at X̄ is too broad to bound a gap; resolution is not stated.
- D-01: flat 4f intensity appears in both cleaves and faint steep streaks are clearer in S1; heavy-quasiparticle character is not shown (C-03).
- B-04: slopes have no uncertainties.
- A-03, A-06, B-10: evidence is only in the Supplemental Material, which is not available.
- Temperature, energy and momentum resolution, polarization and inner potential are not in the main text.
- Saitoh et al. [C-013], the nearest resonant-ARPES comparison, is not cited.
- Reference [17] carries a published correction; no claim depends on it.

## 6. References

Deep-dives on 12 references: [26], [29], [32], [33], [34], [36], [37], [44], [51], [53] support their use. [49] and [50] support it in part: they identify hybridization from intensity ratios or temperature dependence. All 51 references with DOIs match their records. [34] and [37] were read as abstracts only. [35] was not opened and nothing here relies on it.

## 7. Methods

Sound: band mapping and its match with DFT; photon-energy maps over about two kz periods; use of the Ce 4d–4f resonance; showing a second cleave. Gaps: no matrix-element control, temperature dependence or quantitative analysis of the resonant data; model parameters incomplete and symmetry not respected; no uncertainties on slopes; supplement and data not posted.

## 8. What would settle the open questions

1. (Resolves the Critical issue.) Temperature-dependent, high-resolution resonant ARPES along X̄–Γ̄–X̄, showing D1 and D2 dispersing into the f level, with gap or mass renormalization.
2. (Also needed for the Critical issue.) The same cut at a second polarization or geometry, and integrated 4f intensity against momentum on several cleaves.
3. A symmetry-respecting hybridization model with fitted, listed parameters.
4. Off-resonance band positions overlaid on the resonant maps for both cuts.
5. Posting the Supplemental Material with resolution, temperature and DFT parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: steep linear branches resolved | established |
| B-08: Dirac-derived states identified | established |
| B-11: quasi-2D Dirac manifold, consistent with nodal lines | established |
| C-03: Kondo heavy-quasiparticle states identified | established in part |
| D-03: direct evidence for participation in c–f hybridization | not established |
| D-04: two cleaves establish the contribution | not established |
| E-04: connectivity preserved under Kondo renormalization | established in part |
| E-05: Dirac states become constituents of heavy quasiparticles | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dirac crossings at X(R) and M(A) | 1 | Supported | none | High |
| A-02 | Nodal lines along X–R and M–A | 1 | Supported | none | High |
| A-03 | Crossings survive other 4f treatments | 1 | Cannot Evaluate | Minor | High |
| A-04 | Bi2 6p character | 1 | Supported | none | High |
| A-05 | Ce 5d character of the Γ electron band | 1 | Supported | none | High |
| A-06 | Itinerant-4f weight on conduction bands | 1 | Cannot Evaluate | Minor | High |
| B-01 | Diamond-shaped Fermi contour | 1 | Supported | none | Medium |
| B-02 | Agreement with the calculated Fermi surface | 1 | Supported | none | Medium |
| B-03 | Steep linear branches | 1 | Supported | none | High |
| B-04 | Band slopes | 1 | Supported | none | Medium |
| B-05 | D1 crossing energy −0.69 eV | 1 | Contradicted | Minor | Medium |
| B-06 | D2 crossing energy −0.37 eV | 1 | Supported | none | High |
| B-07 | EDCs resolve the crossing | 1 | Partially Supported | Minor | Medium |
| B-08 | Identification of the Dirac-derived states | 2 | Supported | none | Medium |
| B-09 | Weak photon-energy dependence | 1 | Supported | none | Medium |
| B-10 | Spectra at 81, 90, 96 eV | 1 | Cannot Evaluate | Minor | High |
| B-11 | Quasi-two-dimensional Dirac manifold | 2 | Supported | none | Medium |
| C-01 | Resonant enhancement at 121 eV | 1 | Supported | none | High |
| C-02 | Three 4f features | 1 | Supported | none | High |
| C-03 | Heavy-quasiparticle states | 2 | Partially Supported | Major | Medium |
| C-04 | Band bending along Γ–M | 2 | Unsupported | Major | Medium |
| C-05 | Momentum-dependent 4f weight at intersections | 2 | Partially Supported | Major | Medium |
| C-06 | Coupling established | 2 | Unsupported | Major | Medium |
| C-07 | Model captures the Γ–M reconstruction | 2 | Unsupported | Major | Medium |
| D-01 | Flat 4f band in both cleaves | 1 | Partially Supported | Minor | Medium |
| D-02 | Branch-resolved enhancement in S1 and S2 | 2 | Partially Supported | Major | Medium |
| D-03 | Direct evidence for participation in c–f hybridization | 2 | Unsupported | Critical | Medium |
| D-04 | Two cleaves establish the contribution | 2 | Unsupported | Critical | Medium |
| D-05 | Model map captures the X–Γ–X data | 2 | Unsupported | Major | Medium |
| D-06 | Enhanced weight has Dirac and f character | 2 | Unsupported | Major | Medium |
| E-01 | Established Kondo behaviour | 1 | Supported | none | High |
| E-02 | CeAgSb2 precedent | 1 | Supported | none | High |
| E-03 | EuRh2Si2 precedent | 1 | Supported | none | High |
| E-04 | Preserved Dirac connectivity under Kondo renormalization | 2 | Partially Supported | Major | Medium |
| E-05 | Dirac states become constituents of heavy quasiparticles | 2 | Unsupported | Critical | Medium |
| E-06 | Experimental counterpart to theory proposals | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Young & Kane 2015 | full_text | corrected |
| C-002 | Thomas et al. 2016 | full_text | confirmed |
| C-003 | Datta et al. 2024 | full_text | confirmed |
| C-004 | Chen et al. 2017 | full_text | confirmed |
| C-005 | Hoppner et al. 2013 | full_text | confirmed |
| C-006 | Ma et al. 2023 | full_text | confirmed |
| C-007 | Guo & Li 2025 | abstract | confirmed |
| C-008 | An et al. 2025 | abstract | confirmed |
| C-009 | Li et al. 2021 | full_text | confirmed |
| C-010 | Song et al. 2021 | full_text | confirmed |
| C-011 | Zhao et al. 2024 | full_text | confirmed |
| C-012 | Kurleto et al. 2021 | full_text | confirmed |
| C-013 | Saitoh et al. 2016 | full_text | confirmed |
| C-014 | Damascelli et al. 2003 | full_text | confirmed |
| C-015 | Song et al. 2024 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (methods, Figs. S2–S8) was not available. It may contain resolution, temperature, EDC/MDC analysis or model parameters that would change findings in I-1 to I-3.
- Momenta, energies and visibility of features were judged from the figures in the PDF (±0.02 Å⁻¹); no raw data.
- Most sources were read as arXiv preprints; [34] and [37] as abstracts; [35] not opened.
- No expert in the field has checked this review.
