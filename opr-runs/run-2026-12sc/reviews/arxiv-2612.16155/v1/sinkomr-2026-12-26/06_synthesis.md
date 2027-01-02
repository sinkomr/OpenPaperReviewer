# Review of "Enhanced superconductivity at KTaO3 interfaces with manganite buffer layers"

| | |
|---|---|
| Paper | arXiv:2612.16155v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a thin manganite layer between amorphous LaAlO3 and KTaO3 raises the superconducting transition temperature on all three principal orientations: to 3.85 K (best sample) on (111), 3.0 K on (110) and 0.18 K on (001). The transport data establish this. The proposed explanation, an electric double layer that sharpens the potential well, is not established: no measurement detects it, and planar electrostatics says that moving charge between layers above KTaO3 at fixed carrier density does not change the field inside KTaO3. The Mn reduction seen by electron spectroscopy shows the buffer is reduced, but not that electrons were transferred as charge, and the reduction does not grow with Sr content in the paper's own plot. The Methods section the text refers to and all 16 supplementary figures are absent.

**In plain language.** Adding a very thin manganese-oxide layer makes these interfaces superconduct at higher temperatures, and the measurements showing that look sound. Why it happens is not yet shown. The paper also does not say how the samples were made or measured.

## 2. What the paper establishes

- Buffered interfaces have higher Tc than the LAO/KTO controls on all three orientations (B-01), with zero-resistance transitions; 3.85 K (B-02) and 3.0 K (B-03) are reached, (001) becomes superconducting (B-04), and no higher value for (111) or (110) was found (B-05). These reach pumped helium-4 temperatures (B-08).
- Tc depends on SMO thickness (C-01), rises with x on two orientations (C-03) and with oxygen pressure (C-05). Adding N2 or Ar instead of O2 does not reproduce the oxygen effect (C-06), a well-chosen control.
- Across 2-nm buffer compositions ns stays within about ±10 % with no trend (D-03).
- The buffer Mn is reduced relative to its nominal valence (D-01); Ta enters the buffer and no Mn is seen in KTaO3 (A-03, A-04).
- A Ginzburg-Landau effective thickness of about 1.3 nm follows from the fit shown for one (111) sample (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The double-layer mechanism is not shown (F-04, F-05)

No measurement in the paper is sensitive to a charge dipole or to the shape of the potential well; Fig. 5 is a schematic with no magnitudes. For a laterally uniform stack with no field deep in KTaO3, Gauss's law fixes the field just inside KTaO3 by the charge in KTaO3 alone, E = e·ns/ε. Redistributing charge between LaAlO3 and the buffer cannot change it at constant ns, and a net negative sheet above KTaO3 would push its electrons away, not draw them in. Fig. 5b labels the positive charges in KTaO3 as induced screening charges, but the charges it draws give no net field that would induce them, and a dipole above the surface would at most shift the potential step there. A deeper, sharper well would need fixed positive charge inside KTaO3 or a changed permittivity; either would be a different or additional mechanism that needs its own evidence. This rests on planar symmetry and on ns counting the electrons in KTaO3. It does not touch the measured Tc increase. A depth-resolved potential measurement or a Poisson-Schrödinger calculation with stated charges would settle it.

### 3.2 Major

#### I-2: Charge transfer and valence-governed capacity (D-02, F-03, F-06)

The Mn L3/L2 ratios show reduction. They do not show that electrons moved from LaAlO3 as charge: oxygen vacancies created in the manganite during the reducing LaAlO3 deposition give the same spectra and no net charge, and Ta5+ in the buffer would also donate electrons. A change of 0.5–1 electron per Mn in 2 nm is 1.8–3.6×10^15 cm^-2, 20–40 times ns, far too much to sit as an unscreened sheet (estimate under D-02). In Fig. 3d the buffer and reference guide lines are parallel, so no increase of the transfer with x is shown; the one matched film pair gives 0.32 ratio units against about 0.9 at the literature-referenced ends. The bulk band alignment in the cited study on SrTiO3 [C-055] would favour more transfer at larger x in principle, but that study found ns independent of x and named reduction of the manganite during deposition as one possible reason.

![Mn L3/L2 ratios of buffers, films and references](figures/fig3d_mn_l3l2.png)

*The two dashed guides are parallel: the buffer-to-reference offset does not grow with x. From Fig. 3d of Yang et al., arXiv:2612.16155v1; cropped.*

#### I-3: The carrier-density control is missing from the headline statement (D-04)

"Decoupled from the sheet carrier density" refers to the enhancement, but Fig. 4a holds only buffered samples. Literature densities for unbuffered LAO/KTaO3 [C-005, C-006] are 10–30 % lower than here, which makes density an unlikely cause of the whole gain, but the same-campaign values are needed. The text also says ns and Tc fall together for thick buffers.

#### I-4: Contraction of the thickness and the role of confinement (E-02, F-07)

The unbuffered 4 and 8 nm stars match earlier papers [C-006, C-005] and are not identified as new controls. In [C-006], gating at nearly fixed ns moves the thickness from above 6 nm to below 2 nm while Tc stays near or below 2 K, so a small thickness alone does not give 3 K (disorder also rises there, so a role for confinement is not excluded). The correlation in four buffered samples is real as plotted; causation is open. Gating buffered devices while tracking Tc and thickness would test it.

#### I-5: No methods (C-09)

The text says "see Methods"; the PDF has none. Growth conditions, the standard oxygen pressure, the Rn and critical-field criteria, sample counts and the EELS procedure cannot be checked.

## 4. Minor and cosmetic points

- Rn is undefined; the 3.85 K midpoint and 6.1 K onset need it (B-02, B-07). The Fig. 2b curve gives about 3.73 K if Rn is taken at 6 K.
- The text's 3.3 K and 2.8 K at x = 1 are fit-line values; points are 3.42 and 2.94 K (C-04).
- SMO is not above all other compositions once the Fig. 3a sample (2.87 K) is included (B-06).
- Mn-valence origin of the pressure effect is inferred, not measured (C-07).
- Bulk magnetism argument rests on a source covering 0.48 ≤ x ≤ 0.90 (F-02).
- Not evaluable without the supplement: A-05, B-07, C-02, D-05, D-06, E-03, E-04, E-05, E-06, F-01; no data shown for the SMO/KTO control (C-08).
- A LaMnO3/KTaO3(111) superconductivity study is not cited [C-063].

## 6. References

References 4, 5, 6, 23, 24, 25, 39, 40, 45 and 51 support their use. Reference 30 supports interfacial intermixing only in part. Reference 48 covers only part of the x range it is cited for [C-048]. Reference 55 gives the band alignment but saw no x dependence of the carrier density and did not measure the transfer [C-055]. Record lookups on 60 of the 62 references (two lookups failed) found no retraction; reference 49 lacks authors in the list. Of the sources of the plotted standard values, reference 40 was read, reference 41 was not opened, and reference 42 was reached only at abstract level, so it remains unverified [C-042].

## 7. Methods

Sound: full zero-resistance transitions with controls in Fig. 2; inert-gas and thickness series; spatial EELS with a matched film. Gaps: no Methods section; Rn undefined; one sample per series point and an unexplained spread in Fig. 2c; control ns and critical fields not shown; in-plane critical-field data confined to about 30 mK below Tc; no uncertainties; literature EELS standards from other instruments; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1 and 2.

1. A depth-resolved potential or charge measurement, or a self-consistent Poisson-Schrödinger calculation with stated charges at fixed ns.
2. Oxygen and Mn quantification in the buffer with and without the LaAlO3 cap, at several x.
3. ns, mobility and Hc2(T) of the unbuffered controls, same growth campaign.
4. Methods, supplement, and a sample table with Tc spread per condition.
5. Gate tuning of buffered devices with Tc and thickness tracked together.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tc enhancement on all orientations | established |
| B-02: record 3.85 K on (111) | established |
| B-03: tripled to 3.0 K on (110) | established |
| B-04: superconductivity induced on (001) LAO/KTO | established |
| B-05: highest reported (111), (110) | established |
| B-08: helium-4 window | established |
| D-03: ns stable across compositions | established |
| D-04: enhancement decoupled from ns | established in part |
| E-01: thickness about 1.3 nm on SMO (111) | established |
| E-02: thickness reduced from 4–8 to below 2 nm | established in part |
| F-03: valence-governed charge sink | established in part |
| F-04: extrinsic double layer | not established |
| F-05: screening charge deepens the well | not established |
| F-07: important role of confinement | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial buffer | 1 | Supported |  | Medium |
| A-02 | Amorphous cap | 1 | Supported |  | High |
| A-03 | No Mn in KTO | 1 | Supported |  | Medium |
| A-04 | Ta in buffer, (111) | 1 | Supported |  | High |
| A-05 | No trend with x | 1 | Cannot Evaluate | Minor | High |
| B-01 | Enhancement on all orientations | 2 | Supported |  | High |
| B-02 | Record 3.85 K | 3 | Supported |  | Medium |
| B-03 | (110) tripled | 2 | Supported |  | High |
| B-04 | (001) superconducts | 2 | Supported |  | High |
| B-05 | Highest (111), (110) | 3 | Supported |  | Medium |
| B-06 | SMO is best | 1 | Partially Supported | Minor | Medium |
| B-07 | Onset 6.1 K | 2 | Cannot Evaluate | Minor | High |
| B-08 | He-4 window | 1 | Supported |  | High |
| C-01 | Thickness dome | 2 | Supported |  | Medium |
| C-02 | Epitaxial limit | 2 | Cannot Evaluate | Minor | High |
| C-03 | Tc rises with x | 2 | Supported |  | Medium |
| C-04 | Values 2.3→3.3 K | 1 | Partially Supported | Cosmetic | High |
| C-05 | Rise with p(O2) | 2 | Supported |  | High |
| C-06 | Not total pressure | 2 | Supported |  | High |
| C-07 | Stoichiometry and Mn valence | 2 | Partially Supported | Minor | Medium |
| C-08 | LAO as source | 2 | Cannot Evaluate | Minor | High |
| C-09 | Controlled series | 1 | Cannot Evaluate | Major | High |
| D-01 | Mn reduced | 2 | Supported |  | Medium |
| D-02 | Transfer from LAO | 2 | Partially Supported | Major | Medium |
| D-03 | ns stable across x | 2 | Supported |  | Medium |
| D-04 | Decoupled from ns vs control | 2 | Partially Supported | Major | Medium |
| D-05 | Thick buffers block transfer | 2 | Cannot Evaluate | Minor | High |
| D-06 | Gating | 2 | Cannot Evaluate | Minor | High |
| E-01 | 1.3 nm thickness | 2 | Supported |  | Medium |
| E-02 | Contraction from 4–8 nm | 2 | Partially Supported | Major | Medium |
| E-03 | 2D in all samples | 1 | Cannot Evaluate | Minor | High |
| E-04 | (001) 30 nm | 2 | Cannot Evaluate | Minor | High |
| E-05 | Lower mobility | 1 | Cannot Evaluate | Minor | Medium |
| E-06 | Magnetoresistance thickness | 2 | Cannot Evaluate | Minor | High |
| F-01 | Not strain | 2 | Cannot Evaluate | Minor | High |
| F-02 | Not magnetism | 2 | Partially Supported | Minor | Medium |
| F-03 | Valence-governed sink | 2 | Partially Supported | Major | Medium |
| F-04 | Extrinsic double layer | 3 | Unsupported | Critical | Medium |
| F-05 | Screening charge deepens well | 3 | Unsupported | Critical | Medium |
| F-06 | x favours transfer | 2 | Partially Supported | Major | Medium |
| F-07 | Confinement matters | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-004 | C. Liu et al. (doi:10.1126/science.aba5511) | full_text | corrected |
| C-005 | Z. Chen et al. (doi:10.1103/PhysRevLett.126.026802) | full_text | confirmed |
| C-006 | Z. Chen et al. (doi:10.1126/science.abb3848) | full_text | corrected |
| C-023 | L. Chen et al. (arXiv:2507.01392) | full_text | confirmed |
| C-024 | C. Liu et al. (doi:10.1038/s41467-023-36309-2) | full_text | corrected |
| C-025 | J. Kim et al. (arXiv:2511.12904) | full_text | corrected |
| C-030 | E. G. Arnault et al. (doi:10.1126/sciadv.adf1414) | full_text | confirmed |
| C-039 | Y. Sun et al. (doi:10.1103/PhysRevLett.127.086804) | abstract | confirmed |
| C-040 | S. Kobayashi et al. (doi:10.1063/1.3520655) | full_text | confirmed |
| C-042 | M. Varela et al. (doi:10.1103/physrevb.79.085117) | abstract | unverified |
| C-045 | I. Silber et al. (doi:10.1103/PhysRevMaterials.8.084803) | abstract | confirmed |
| C-048 | H. Fujishiro et al. (doi:10.1143/JPSJ.67.2582) | abstract | confirmed |
| C-051 | M. Zhang et al. (doi:10.1038/s41467-025-66903-5) | abstract | confirmed |
| C-055 | Y. Z. Chen et al. (doi:10.1063/1.4977694) | full_text | corrected |
| C-063 | A. H. Al-Tawhid et al. (arXiv:2304.14426) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures 1–16 and the Methods section were not available.
- Plot values were read from figure images; no raw data.
- The literature search for higher Tc values was a few web searches, not exhaustive. Not every source in Fig. 2c was opened.
- References 39, 42, 45, 48 and 51 are recorded at abstract level only; other references not listed in Appendix B were checked for their records only.
- The electrostatic argument is this review's derivation and assumes a laterally uniform stack.
