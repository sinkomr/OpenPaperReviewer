# Review of "Multiple Superconducting Phases under Pressure for Different Field Directions in UTe2"

| | |
|---|---|
| Paper | arXiv:2610.19406v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper assembles pressure–field–temperature superconducting phase diagrams of UTe2 for fields along a, b and c, mostly from AC calorimetry. The main qualitative result holds: the multiple phases respond very differently to the three field directions, and the measured points show the upturn and decoupling for H ∥ a (replotted from earlier work) and the shrinking low-temperature phase for H ∥ b and c. The main weakness is that the attribution of this behaviour to fluctuations is not tested. The coloured regions also reach well beyond the plotted points, above all for H ∥ b above 15 T, without being labelled as extrapolated; this calls for a caveat rather than changing a conclusion.

**In plain language.** UTe2 has more than one superconducting state, and squeezing it changes how each reacts to a magnetic field. The measurements show clearly that the direction of the field matters a great deal. Parts of the coloured diagrams are not backed by data points in this paper, and the explanation offered is a likely idea rather than a demonstrated one.

## 2. What the paper establishes

- Phase diagrams for all three field directions, with calorimetry points up to the stated 15 T (B-01, F-01).
- For H ∥ a, a low-temperature upturn of the critical field that meets an internal phase line, and decoupling of the high-field region at higher pressure (C-01 to C-04; data published earlier).
- For H ∥ b, a low-temperature phase that shrinks with pressure and a loss of S-shaped reentrance in the measured range (D-06, D-07).
- For H ∥ c, a contracting low-temperature phase and a steepening boundary of the high-temperature phase, which other work also reports (E-01, E-02), with a boundary that very probably passes 15 T on cooling (E-04, an extrapolation).
- Metamagnetic-field lines that agree with the cited work to within about 2 T (D-04).
- A strongly direction-dependent response overall (F-02).
- AC calorimetry is a good choice: it sees transitions inside the superconducting state that resistivity cannot.
- The background statements drawn from the literature that could be checked are borne out (A-02 to A-08, D-01, D-02, E-05, F-04, F-08).

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: Fluctuation origin asserted, not tested (F-03)

The abstract attributes the phenomena to "complex fluctuations". No fluctuation quantity is measured or modelled for these diagrams, and the text itself also names changes of electronic states. Earlier work reads the ambient-pressure angular dependence this way [C-010], which makes the idea plausible but does not test it under pressure. The observation stands; the cause is a hypothesis. It would be tested by direction-resolved fluctuation measurements (NMR relaxation or neutrons) under pressure and field, linked to a model of the boundaries. It would be falsified if the fluctuations did not change with field direction in the way the boundaries require.

## 4. Minor and cosmetic points

- D-03: in Fig. 3(a–d) the highest points are near 14.7 T, while shading runs to Hm at 26–34.5 T; in Fig. 4 it is carried to T = 0 from points that at 1.19 GPa stop near 1.95 K. The paper states the 15 T limit (p. 2), sources Hm and calls lines guides (Fig. 3 caption) and cites high-field work (p. 3), so conclusions stand, but the shaded regions should be labelled. Published calorimetry covers H ∥ b to about 30 T at 0.38 GPa [C-008]. In Fig. 3(e), red points at about 13 T at 2.5 and 3.0 K lie outside the superconducting region (3.0 K is above the zero-field Tc of about 2.89 K); they are probably metamagnetic anomalies, which the paper does not say.
- D-05: the cause of the cut-off at Hm is proposed, not tested.
- F-06: reentrance is seen near b and not along c, so "along hard-magnetization axes" is too general.
- F-09: the summary states no specific constraint.
- A-01: a spin-triplet character of all phases is debated; Ref. [12] suggests a possible high-field singlet state [C-009].
- B-04: no source is given for the Fig. 1(a) points.
- B-05: that the 1.6 K behaviour carries over to 2.1 K crystals under pressure is not shown.
- F-05 (cosmetic, no verdict penalty): the calorimetric initial-slope fit is from Ref. [19]; the sentence cites only [20].
- Not tied to a claim verdict: zero-field Tc differs between the a-axis run and the b, c runs at nearly equal pressure (2.1 K at 0.40 GPa against 2.36–2.47 K at 0.36 GPa). Fig. 1(a) peaks near 3.3 K against "∼3 K" in the text.
- Ref. [16] reports that the c-axis critical field overtakes the b-axis one above about 1.2 GPa [C-004]; this bears on the "hard axis" discussion, which is framed at ambient pressure.

![Fig. 3 of the paper](figures/fig3_hb.png)

*What to look at: shading far above the highest points in (a–d), and red points to 3 K at 13 T in (e). From Fig. 3 of Aoki et al., arXiv:2610.19406v2; cropped.*

## 6. References

References [4]–[15], [17], [19], [22] and [23] support their use, read as preprints. [16] supports the pressure trend of Hm; drawn values agree to within about 2 T. [20] supports the Fermi-surface half of its sentence. [21] could not be read.

## 7. Methods

Bulk thermodynamic detection is sound, the a-axis replot is declared, and ambient-pressure panels serve as a comparison for b and c. Gaps: no transition criterion or raw curves, no uncertainties, no per-panel crystal and cell information, unmarked extrapolations, and no data statement.

## 8. What would settle the open questions

1. Test the fluctuation origin (resolves I-1).
2. Mark measured, extrapolated and literature regions in Figs. 3 and 4, and identify the 13 T points (D-03).
3. Show example C_ac curves and the transition criterion.
4. Tabulate crystal, cell, pressure, zero-field Tc and initial slopes per panel.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: diagrams determined by AC calorimetry | established |
| F-02: highly anisotropic pressure evolution | established |
| F-03: phenomena arising from complex fluctuations | established in part |
| C-03: upturn due to multiple phases | established |
| C-04: decoupling at higher pressure | established |
| D-06: weaker reentrance, larger slope (H ∥ b) | established |
| D-07: SC1 shrinks, convex boundary | established |
| E-01: SC1 contracts (H ∥ c) | established |
| E-02: larger SC2 initial slope | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Multiplicity and spin-triplet framing | 1 | Partially Supported | Minor | Medium |
| A-02 | Field robustness and ferromagnetic analogy | 1 | Supported | none | High |
| A-03 | Antiferromagnetic fluctuations | 1 | Supported | none | High |
| A-04 | Antiferromagnetic order above Pc | 1 | Supported | none | High |
| A-05 | Zero-field splitting | 1 | Supported | none | High |
| A-06 | Extra boundary from ultrasound | 1 | Supported | none | Medium |
| A-07 | Field-induced superconductivity above Pc | 1 | Supported | none | High |
| A-08 | Link between high-field and SC2 phases | 1 | Supported | none | High |
| B-01 | Maximum field of the measurements | 1 | Supported | none | High |
| B-02 | Crystal growth | 1 | Supported | none | High |
| B-03 | Calorimetry setup | 1 | Supported | none | Medium |
| B-04 | Origin of the Fig. 1(a) data | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Carry-over from 1.6 K to 2.1 K samples | 2 | Unsupported | Minor | Medium |
| C-01 | Upturn in Hc2 | 1 | Supported | none | High |
| C-02 | Vertical internal boundary | 1 | Supported | none | High |
| C-03 | Origin of the upturn | 2 | Supported | none | Medium |
| C-04 | Decoupling at higher pressure | 2 | Supported | none | High |
| D-01 | Reentrance at ambient pressure | 1 | Supported | none | High |
| D-02 | Hm falls with pressure | 1 | Supported | none | High |
| D-03 | Extent of the b-axis diagrams | 2 | Partially Supported | Minor | High |
| D-04 | Source of the Hm lines | 1 | Supported | none | Medium |
| D-05 | Why superconductivity ends at Hm | 2 | Partially Supported | Minor | Medium |
| D-06 | Reentrance and initial slope | 2 | Supported | none | Medium |
| D-07 | SC1 shrinks | 2 | Supported | none | High |
| D-08 | Identity of reentrant and SC2 phases | 2 | Supported | none | Medium |
| E-01 | SC1 contracts for H ∥ c | 2 | Supported | none | High |
| E-02 | SC2 initial slope grows | 2 | Supported | none | High |
| E-03 | No metamagnetic transition for H ∥ c | 1 | Supported | none | Medium |
| E-04 | SC2 above 15 T | 1 | Supported | none | Medium |
| E-05 | Near-Pc behaviour | 1 | Supported | none | High |
| F-01 | What the diagrams are | 1 | Supported | none | Medium |
| F-02 | Anisotropy of the pressure evolution | 2 | Supported | none | High |
| F-03 | Fluctuations as the origin | 2 | Partially Supported | Major | Medium |
| F-04 | Angular Hc2 and effective mass | 1 | Supported | none | High |
| F-05 | Initial slope and effective mass | 1 | Supported | none | High |
| F-06 | Reentrance along hard axes | 2 | Partially Supported | Minor | High |
| F-07 | URhGe comparison | 1 | Supported | none | Medium |
| F-08 | Tilt from b to c | 1 | Supported | none | High |
| F-09 | Constraints | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Knebel et al., doi:10.7566/JPSJ.88.063707 | full_text | confirmed |
| C-002 | Duan et al., doi:10.1103/PhysRevLett.125.237003 | full_text | confirmed |
| C-003 | Knafo et al., doi:10.1103/PhysRevB.104.L100409 | full_text | confirmed |
| C-004 | Knebel et al., doi:10.7566/JPSJ.89.053707 | full_text | confirmed |
| C-005 | Li et al., doi:10.7566/JPSJ.90.073703 | full_text | confirmed |
| C-006 | Knafo et al., doi:10.1103/PhysRevX.15.021075 | full_text | confirmed |
| C-007 | Aoki et al., doi:10.7566/JPSJ.89.053705 | full_text | confirmed |
| C-008 | Vasina et al., doi:10.1103/PhysRevLett.134.096501 | full_text | confirmed |
| C-009 | Rosuel et al., doi:10.1103/PhysRevX.13.011022 | full_text | confirmed |
| C-010 | Aoki et al., doi:10.7566/JPSJ.93.123702 | full_text | confirmed |
| C-011 | Aoki et al., doi:10.7566/JPSJ.92.065002 | full_text | confirmed |
| C-012 | Aoki et al., doi:10.7566/JPSJ.90.074705 | full_text | confirmed |
| C-013 | Braithwaite et al., doi:10.1038/s42005-019-0248-z | full_text | confirmed |
| C-014 | D. Aoki, doi:10.7566/JPSJ.93.043703 | full_text | confirmed |
| C-015 | Kamat et al., arXiv:2603.17905 | full_text | confirmed |
| C-016 | Lévy, doi:10.1038/nphys608 | metadata | unverified |
| C-017 | V. P. Mineev, arXiv:1605.07319 | full_text | confirmed |
| C-018 | Lin et al., doi:10.1038/s41535-020-00270-w | full_text | confirmed |
| C-019 | Ran et al., doi:10.1038/s41567-019-0670-x | full_text | confirmed |
| C-020 | Wu et al., doi:10.1073/pnas.2403067121 | full_text | confirmed |

## Appendix C: Limits of this review

- Phase 7 corrected an axis misreading of Fig. 4(c–e) (0–30 T, not 0–35 T); see the verification log.
- All sources were read as arXiv versions; published versions were not opened. Most were searched for the relevant passages, not read end to end.
- Ref. [21] was not reached.
- Figure values were read from the PDF graphics; no numerical data are available.
- The origin of the Fig. 3 and 4 points could not be traced to an earlier publication among the sources read; that is not proof they are new.
