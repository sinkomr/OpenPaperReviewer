# Review of "Chalcogen Doping Effect on the Insulator-to-Metal Transition in GdPS"

| | |
|---|---|
| Paper | arXiv:2603.24762v1 (published as J. Alloys Compd. 1061, 187404; published text not opened) |
| Notices on the paper | none found (arXiv abstract page; Crossref record of the published version) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper substitutes Se for S in GdPS and reports that the field-induced insulator-to-metal transition is suppressed and that magnetic anisotropy grows slightly. The transport curves do show that the metallic behaviour seen up to 9 T weakens with Se and is absent in the x = 0.35 crystal. The explanations are not established. No band gap or carrier density is measured, and the resistivity is not ordered by Se content. The anisotropy is mostly no larger than crystal shape alone could produce. The main reason is that one crystal per composition is shown, with no control for the factors that vary between crystals.

**In plain language.** The authors swapped some sulfur for selenium in a magnetic crystal. The modified crystals conduct less well in a magnetic field, and that is visible in the data. Why this happens, and whether selenium also makes the magnetism more direction-dependent, is not yet shown.

## 2. What the paper establishes

- Up to 9 T, the field-induced metallic temperature dependence weakens from x = 0.1 to 0.25 and is absent at x = 0.35 (C-02), with large negative MR in all crystals (C-05, C-06).
- All crystals are non-metallic at zero field (B-01), and ρ(2 K)/ρ(300 K) rises steeply with x (B-04).
- The tabulated structures give P chains at x = 0.1 and dimer-like P pairs in the Se-rich cells (A-05).
- The compounds order antiferromagnetically (D-01). Reduced magnetization is not what suppresses the metallic state (D-06).
- The x = 0.25 and 0.35 crystals show clear orientation dependence of ρ (E-04, E-06), and the measured M(θ) ratio differs between crystals (E-01).
- Showing raw ρ(T) and ρ(H) curves to 31 T makes these points checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: The enlarged band gap is not shown (C-04, B-05, C-07)

No gap, Hall density or band structure is reported for any Se-substituted crystal. The x = 0.25 crystal is more resistive than the x = 0.35 crystal from 2 to 300 K (Figs. 2c,d, 4c,d), and its apparent 50-300 K activation slope is larger (about 25 against 20 meV; an estimate from plotted values, not a gap). Yet it reaches over 99% MR at 9 T while x = 0.35 reaches 54%. The parent-compound study ties conduction and the emergence of a Fermi surface to P-vacancy doping [C-001], so carrier density and disorder are live alternatives. The paper words this as "likely"; a larger gap remains possible. Would resolve it: Hall effect and a gap measurement or calculation for each x.

### 3.2 Major

#### I-2: The trends rest on single crystals with no control of crystal-to-crystal spread (A-03, B-02)

No replicate data are shown. Zero-field ρ of x = 0.1 differs by about a factor of two between Figs. 2a, 4a and 5a, and reported GdPS crystals span 31-208 mΩ cm at 2 K [C-001]. Resistivity is not monotonic in x. Would resolve it: several crystals per x, including x = 0.

#### I-3: "Suppressed transition" is shown only to 9 T (C-03)

At high field the x = 0.25 resistivity falls from about 7500 to 0.018 Ω cm (Fig. 5c), below its 300 K zero-field value. A shift of the transition to higher field would still be suppression, but the paper goes further: even full exchange splitting cannot close the gap enough (p. 16). No ρ(T) above 9 T is shown and x = 0.35 has no high-field data. The supported statement is that the metallic behaviour is weakened or absent at 9 T. Would resolve it: ρ(T) at 20-30 T.

#### I-4: Anisotropy is not separated from crystal shape (E-02, E-05, E-11)

For a thin plate, shape demagnetization alone allows M_ab/M_c up to about 1.09-1.14 at these susceptibilities (the measured values at 3 T are 1.08, 1.16, 1.13; only x = 0.25 exceeds its own bound, 1.12) and up to 1.3 T difference in saturation field (reported: 0.7, 1.4, 2.6 T). These are upper bounds; the real factors depend on unreported crystal dimensions. The parent-compound paper states that for Gd3+ the anisotropy is mainly shape anisotropy [C-001], and its own GdPS polarization fields differ by about 0.8 T. An excess beyond the bound may exist at x = 0.25, in M(θ) and in saturation field (2.6 T quoted). The claimed correlation with MR anisotropy compares three crystals at one field. Would resolve it: dimensions, demagnetization correction, and M and ρ on the same crystals.

#### I-5: Low-x isotropy is not as clear as stated (E-03)

The x = 0.1 and 0.2 curves overlap on the linear axes of Fig. 4a,b, but the log-scale Fig. 5a,b shows orientation differences in ρ of up to about 2.5 and 1.5 times. These are the baseline for the claimed growth of transport anisotropy with Se. Would resolve it: ρ_ab/ρ_c versus field for the same crystals.

#### I-6: The space-group assignment lacks refinement evidence (A-04)

Table 1 gives Imma coordinates but no R factors or occupancies, and one row is labelled GdPS0.35Se0.65 although the study stops at x = 0.35. Would resolve it: CIF files and refinement statistics.

## 4. Minor and cosmetic points

- A-02, A-06: EDS and powder XRD evidence is in supplementary figures not available.
- B-03: the "only slightly rises" sentence is right for its two endpoints, GdPS and x = 0.35, but x = 0.25 is about 120 mΩ cm at 300 K (Fig. 2c).
- C-01: the 9 T resistivity maximum of x = 0.1 is near 70 K, not 40 K.
- C-08: a zero-field resistivity dip in a crystal at about 5000 Ω cm is not a natural case for weak anti-localization [C-011].
- C-09: the EuMnSb2 source says spin-flop has no significant effect on its MR [C-003].
- D-02: zero-field-cooled and field-cooled curves are not shown.
- D-05: magnetization is not "largely unchanged": M at 7 T is about 85 emu/g for x = 0.1 and 128 emu/g for x = 0.2 (Fig. 3b), which the paper's own data contradict; the conclusion that magnetism is not the cause survives.
- D-03, D-04: the TN trend is small and without uncertainties; direct exchange is speculative.
- E-07: the anisotropy index uses normalised MR, which saturates.
- E-09: arrows in Fig. 5 are separated by about 1.4, 2.2 and 2.8 T.
- E-10: a lower in-plane saturation field has the sign demagnetization predicts; an easy axis in the ab plane is not shown.
- F-04, F-05: BaMnSb2 has zig-zag chains [C-002]; the CeSbTe-family source does not report the proposed gap modulation [C-005].
- F-06: design guidance awaits the mechanism.

## 6. References

[54], [56], [61], [63], [9], [11] support the uses made of them; [16] in part. [57] and [64] support in part. [60] contradicts the spin-flop attribution for EuMnSb2. [52], [58] and [59] could not be read. All reference records resolve.

## 7. Methods

Sound: raw transport curves shown; wide field range; structural difference visible in the coordinates; air sensitivity disclosed. Gaps: no replicate spread or same-batch control; no refinement statistics; no gap or Hall measurement; no demagnetization treatment; normalised quantities that hide high-field anisotropy; few uncertainties; no data statement.

## 8. What would settle the open questions

1. (Resolves the Critical finding.) Hall carrier density and a gap measurement or DFT calculation for each x.
2. Several crystals per x with an x = 0 control from the same growths.
3. ρ(T) at 20-30 T, including x = 0.35.
4. Crystal dimensions and demagnetization-corrected M(θ), on the crystals used for ρ(θ).
5. CIF files, R factors and EDS values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Imma structure for x ≥ 0.25 | established in part |
| B-02: more insulating with Se | established in part |
| C-02: field-induced metallicity suppressed (to 9 T) | established |
| C-03: Se suppresses the transition | established in part |
| C-04: due to an enlarged band gap | not established |
| E-02: Se slightly enhances magnetic anisotropy | established in part |
| E-04: clear MR anisotropy at x = 0.25, 0.35 | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth method | 1 | Supported | none | Medium |
| A-02 | EDS compositions | 1 | Cannot Evaluate | Minor | High |
| A-03 | Reproducibility across crystals | 2 | Unsupported | Major | High |
| A-04 | Space-group change | 2 | Partially Supported | Major | Medium |
| A-05 | Chain to dimer | 2 | Supported | none | Medium |
| A-06 | Powder XRD | 1 | Cannot Evaluate | Minor | High |
| B-01 | Zero-field behaviour | 1 | Supported | none | High |
| B-02 | Insulating trend with x | 2 | Partially Supported | Major | High |
| B-03 | Room-temperature resistivity | 1 | Partially Supported | Minor | High |
| B-04 | Resistivity ratio | 2 | Supported | none | Medium |
| B-05 | Gap increase | 2 | Unsupported | Major | High |
| B-06 | SOC sensitivity | 1 | Supported | none | Medium |
| C-01 | x = 0.1 at 9 T | 1 | Partially Supported | Minor | High |
| C-02 | Suppression up to 9 T | 2 | Supported | none | High |
| C-03 | Suppression, without the field limit | 2 | Partially Supported | Major | Medium |
| C-04 | Enlarged gap blocks the transition | 2 | Unsupported | Critical | Medium |
| C-05 | Negative MR | 1 | Supported | none | High |
| C-06 | MR at 2 K | 1 | Supported | none | High |
| C-07 | Reduced MR from a wider gap | 2 | Unsupported | Major | High |
| C-08 | Zero-field dip and anti-localization | 2 | Unsupported | Minor | High |
| C-09 | Mechanism in Eu compounds | 1 | Partially Supported | Minor | High |
| D-01 | Antiferromagnetism | 1 | Supported | none | High |
| D-02 | ZFC/FC | 1 | Unsupported | Minor | High |
| D-03 | TN trend | 2 | Partially Supported | Minor | High |
| D-04 | Direct exchange | 2 | Unsupported | Minor | Medium |
| D-05 | Magnetization versus x | 2 | Contradicted | Minor | Medium |
| D-06 | Magnetism not the cause | 2 | Supported | none | Medium |
| E-01 | Polar plot | 1 | Supported | none | High |
| E-02 | Se-induced magnetic anisotropy | 2 | Partially Supported | Major | Medium |
| E-03 | Isotropy at low x | 2 | Partially Supported | Major | High |
| E-04 | Anisotropy in x = 0.25 and 0.35 | 2 | Supported | none | High |
| E-05 | Correlation of M and MR anisotropy | 2 | Unsupported | Major | Medium |
| E-06 | 8 T anisotropy | 1 | Supported | none | High |
| E-07 | Anisotropy index | 2 | Partially Supported | Minor | Medium |
| E-08 | Saturation field | 1 | Supported | none | Medium |
| E-09 | Field differences | 2 | Partially Supported | Minor | Medium |
| E-10 | Easy direction in the ab plane | 2 | Unsupported | Minor | Medium |
| E-11 | SOC as the cause | 2 | Unsupported | Major | Medium |
| F-01 | Parent compound at 9 T | 1 | Supported | none | High |
| F-02 | Parent-compound facts | 1 | Supported | none | High |
| F-03 | K dosing | 1 | Supported | none | Medium |
| F-04 | BaMnSb2 analogy | 1 | Partially Supported | Minor | High |
| F-05 | Related materials | 1 | Partially Supported | Minor | Medium |
| F-06 | Design guidance | 2 | Partially Supported | Minor | Medium |
| F-07 | Background | 1 | Supported | none | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Acharya et al. (doi:10.1002/adma.202410655) | full_text | confirmed |
| C-002 | Liu et al. (doi:10.1038/s41467-021-24369-1) | full_text | confirmed |
| C-003 | Sun et al. (doi:10.1038/s41535-021-00397-4) | full_text | confirmed |
| C-004 | Yin et al. (doi:10.1103/PhysRevMaterials.4.013405) | full_text | confirmed |
| C-005 | Singha et al. (doi:10.1126/sciadv.adh0145) | full_text | confirmed |
| C-006 | Basnet et al. (doi:10.1103/PhysRevResearch.4.023256) | full_text | confirmed |
| C-007 | Yang et al. (doi:10.1103/spbv-1xg6) | full_text | confirmed |
| C-008 | Xu et al. (doi:10.1103/PhysRevB.92.205310) | full_text | confirmed |
| C-009 | Hu et al. (doi:10.1103/PhysRevB.95.205134) | full_text | confirmed |
| C-010 | Schoop et al. (doi:10.1038/ncomms11696) | full_text | confirmed |
| C-011 | Lu and Shen (doi:10.1117/12.2063426) | full_text | confirmed |
| C-012 | Osborn (doi:10.1103/PhysRev.67.351) | metadata | unverified |
| C-013 | Bergmann (doi:10.1016/0370-1573(84)90103-0) | metadata | unverified |
| C-014 | Karki Chhetri et al. (doi:10.1103/lh2y-nws6) | metadata | unverified |
| C-015 | Lin and Bird (doi:10.1088/0953-8984/14/18/201) | metadata | unverified |
| C-016 | JCGM (doi:10.59161/JCGM100-2008E) | metadata | unverified |
| C-017 | Wilkinson et al. (doi:10.1038/sdata.2016.18) | metadata | unverified |
## Appendix C: Limits of this review

- Supplementary Figs. S1-S4 were not available; the published version was not opened.
- Refs. [52], [58], [59] and the demagnetizing-factor source were not read.
- Sources were read as arXiv versions; published versions were not opened.
- Values read from plots carry the stated reading uncertainty. Demagnetization estimates are bounds for an ideal thin plate.
- No data files were available.
