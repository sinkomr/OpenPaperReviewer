# Review of "Single-crystal structural phase diagram of stoichiometric bilayer nickelate La3Ni2O7 under hydrostatic pressure"

| | |
|---|---|
| Paper | arXiv:2607.27607, v1 |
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

The paper uses helium-loaded single-crystal X-ray diffraction on two La3Ni2O7 crystals to map the structure to 19.5 GPa. It shows clearly that the lattice goes from A-centred orthorhombic to metrically tetragonal, I-centred, with the room-temperature boundary between 7.6 and 10 GPa, and that a weak a-glide-violating reflection fades with pressure. The stronger statements go beyond the data: a "definitive" diagram, a direct transition with Amam absent everywhere, and coincidence with the onset of bulk superconductivity. The main reason is coverage: space group Am2m versus Amam is tested only at 300 K, there is no low-temperature structure between 7.0 and 13.7 GPa, and the cited transport data show only a resistive onset at 10 GPa.

**In plain language.** The study watches how a nickel oxide's crystal lattice changes when squeezed. It shows well that the lattice becomes more symmetric at around 100,000 atmospheres. It does not show that full superconductivity starts exactly there, and it did not look closely enough at low temperature to rule out other in-between structures.

## 2. What the paper establishes

- At 9 K the crystal is A-centred orthorhombic at 7.0 GPa, with reflections that exclude Fmmm there (B-05), and metrically tetragonal and I-centred at 13.7 and 17.7 GPa (C-04).
- At 300 K the orthorhombic splitting vanishes between 7.6 and 10 GPa (C-03); the 3 0 0 intensity falls almost linearly (C-05).
- Am2m at ambient pressure is supported by cited refinements, and the paper's 0.2 GPa reflections agree (B-01, B-02).
- The tetragonal phase persists far above Tc (D-04); its untilted octahedra follow from the assigned symmetry (C-08).
- That the structural transition alone is unlikely to be sufficient for superconductivity (D-05) holds: Fig. 1d plots zero resistance only from 16 GPa, inside a wider tetragonal range, and cited work agrees [C-001] [C-005]. The persistence above Tc that the paper also invokes adds nothing to this.
- Crystal 1 is documented as stoichiometric in the cited work (A-01), and helium loading is documented (A-02).
- Methodologically, single crystals in helium, empty forbidden positions as controls, and a second crystal oriented to reach h0l are good practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Onset of bulk superconductivity" near 10 GPa (D-01, D-03)

The superconducting points come from Ref. [40]. At 10 GPa it has a resistive onset near 22 K and finite resistance; zero resistance is plotted only from 16 GPa; it reports no susceptibility or Meissner data [C-001]. The paper also has no diffraction below 250 K between 7.0 and 13.7 GPa, so the structure where the onsets at 10-12 GPa occur is not measured. What stands: the structural change lies near the lowest pressure at which a resistive onset is reported. Volume-fraction data and 9-60 K diffraction at 10-12 GPa would settle it.

#### I-2: The direct transition is shown at 300 K, to the pressure step (C-01; C-02 Minor)

No point lies between 7.6 and 10 GPa, so a narrow intermediate phase is not excluded, and at low temperature directness is not tested. The 3 0 0 intensity and the orthorhombicity do fall together to zero or nearly zero by about 10 GPa. At 10.0 GPa a/b = 1.000 while the plotted intensity is about 0.025, above zero; the paper does not discuss this residual, which may be coexistence, a splitting below resolution or background. Steps of 0.5 GPa with h0l access would settle it.

![Fig. 4d,e crop: a/b reaches 1 at 10 GPa while the 3 0 0 intensity there is slightly above zero](figures/fig4de.png)

*Compare the 10 GPa points: ratio on the dashed line 1.000, intensity slightly above the dashed zero line. From Fig. 4d,e of Sasaki et al., arXiv:2607.27607; cropped, otherwise unchanged.*

#### I-3: Coverage does not support "definitive" or the exclusion of Amam (E-01, E-03; E-02 Minor)

All low-temperature points come from Crystal 1, whose geometry cannot distinguish Am2m from Amam (p. 6). The conclusion nevertheless says Amam is not observed from 9 to 300 K, and Fig. 1d's caption and shading call those points Am2m, although its legend says A-orthorhombic. The 9 K boundary is bracketed only to 7.0-13.7 GPa. Calling the low-temperature points A-centred orthorhombic and limiting the Amam statement to 300 K would match the data.

#### I-4: "Resolves" the structural controversy (E-04)

Cited results that disagree are not discussed one by one: no orthorhombic-to-tetragonal transition to 25.6 GPa in La3Ni2O6.93 in helium [C-005], a tetragonal phase only above 40 GPa in neon [C-004], and a Raman study that rules out I4/mmm to 19.45 GPa [C-003]. The paper's answer, that stoichiometric crystals in helium are needed and that other results reflect sample and conditions (pp. 3, 7), is not tested. The present data are strong new evidence for this batch of crystals.

## 4. Minor and cosmetic points

- A-04 (Minor): at 9 K, a and b of Crystal 1 are about 0.8 % below Crystal 2 and, in volume, 2.3 % below the same crystal's ambient refinement [C-001]; check the calibration.
- B-03 (Minor): disappearance above the transition does not exclude multiple scattering, because the tetragonal lattice forbids the reflections that could feed 3 0 0 as well. It does exclude harmonics.
- B-04 (Minor): the non-detection at low temperature needs a sensitivity limit.
- C-02 (Minor): the small 3 0 0 intensity at 10.0 GPa, where a/b is 1, should be discussed with its uncertainty (I-2).
- C-06 (Minor): nothing shown indicates first order; linear intensity and strain are what a mean-field continuous transition gives.
- C-07 (Minor): the link to superconductivity is a proximity in pressure, from different crystals and temperatures.
- D-02 (Minor): 68 K is the 20 GPa onset, not the value "above 10 GPa".
- E-02 (Minor): Am2m at low temperature under pressure is inferred, not determined; the Fig. 1d caption should say so.
- E-05 (Minor): the statement holds through other references, but the version of Ref. [5] current at posting concluded Fmmm, not I4/mmm [C-003].
- E-06 (Minor): the explanation for Fmmm reports is a hypothesis.
- A-03 (Cosmetic): the transformation should read at = (aₒ + bₒ)/2, bt = (bₒ − aₒ)/2.
- No data availability statement; no pressure uncertainties.

## 6. References

[33] supports its use. [40] supports the ambient structure and resistive onsets, not bulk superconductivity near 10 GPa. [5] as current contradicts its use. [3] supports a tetragonal phase only at much higher pressure. [1], [2], [4], [35], [44] support their uses. Preprint versions were read for the published works.

## 7. Methods

Sound: single crystals, helium, explicit centering controls, complementary orientation. Gaps: no refinement under pressure; h0l only at 300 K; sparse sampling near the boundary; no calibration, uncertainty or intensity procedure; bulk superconductivity imported without a volume probe; no data statement.

## 8. What would settle the open questions

1. Low-temperature diffraction with h0l access at 8-13 GPa (smallest set for I-1 to I-3, together with item 2).
2. Susceptibility or Meissner volume fraction on the same batch from 8 to 20 GPa.
3. 0.5 GPa steps through the transition on loading and unloading, with 3 0 0 noise floor.
4. Structure refinement above 10 GPa.
5. Energy or azimuth test of 3 0 0; lattice-constant calibration.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Am2m with charge order at ambient pressure | established |
| C-01: direct Am2m to I4/mmm transition | established in part |
| C-03: transition near 10 GPa | established |
| D-01: coincides with onset of bulk superconductivity | established in part |
| D-05: structure alone unlikely to be sufficient | established |
| E-01: Amam and Fmmm not observed in range | established in part |
| E-03: definitive P-T diagram | established in part |
| E-04: resolves the ambiguity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Identity and stoichiometry of the crystals | 1 | Supported |  | Medium |
| A-02 | Helium pressure medium | 1 | Supported |  | High |
| A-03 | Cell transformation | 1 | Contradicted | Cosmetic | High |
| A-04 | Lattice parameters at 9 K | 1 | Partially Supported | Minor | Medium |
| B-01 | Am2m with charge order at ambient pressure | 2 | Supported |  | Medium |
| B-02 | The 3 0 0 reflection shows Am2m at low pressure | 2 | Supported |  | Medium |
| B-03 | Disappearance excludes multiple scattering | 2 | Unsupported | Minor | High |
| B-04 | Resistivity anomalies are electronic or magnetic | 2 | Partially Supported | Minor | Medium |
| B-05 | A-centered at 7.0 GPa and 9 K | 2 | Supported |  | High |
| C-01 | Direct Am2m to I4/mmm transition | 2 | Partially Supported | Major | High |
| C-02 | Intensity and distortion vanish at the same pressure | 2 | Partially Supported | Minor | Medium |
| C-03 | Transition near 10 GPa | 2 | Supported |  | High |
| C-04 | Orthorhombic to I-centred tetragonal at 9 K | 2 | Supported |  | High |
| C-05 | Linear decrease of the 3 0 0 intensity | 1 | Supported |  | High |
| C-06 | First order rather than continuous | 2 | Unsupported | Minor | High |
| C-07 | Suppression of tilt and charge order accompanies superconductivity | 2 | Partially Supported | Minor | Medium |
| C-08 | I4/mmm has untilted octahedra | 1 | Supported |  | Medium |
| D-01 | Coincidence with the onset of bulk superconductivity | 2 | Partially Supported | Major | High |
| D-02 | Same batch as bulk superconducting crystals | 2 | Partially Supported | Minor | High |
| D-03 | Superconducting region coincides with the tetragonal region | 2 | Partially Supported | Major | High |
| D-04 | Tetragonal symmetry persists above Tc | 1 | Supported |  | High |
| D-05 | The structural transition alone is unlikely to be sufficient | 2 | Supported |  | Medium |
| E-01 | Amam and Fmmm not observed anywhere in range | 2 | Partially Supported | Major | High |
| E-02 | Am2m labels on the low-temperature points | 2 | Partially Supported | Minor | High |
| E-03 | A definitive phase diagram including the superconducting region | 2 | Partially Supported | Major | High |
| E-04 | The central ambiguity is resolved | 2 | Partially Supported | Major | Medium |
| E-05 | Refs. [2-5] suggest I4/mmm, consistent with these results | 1 | Partially Supported | Minor | High |
| E-06 | Why Fmmm was seen elsewhere | 2 | Unsupported | Minor | Medium |
| E-07 | First bulk nickelate superconductor | 1 | Supported |  | High |
| E-08 | Earlier diagrams associated superconductivity with Fmmm | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., arXiv:2607.26990v1 | full_text | confirmed |
| C-002 | Misawa et al., arXiv:2603.25119v2 | full_text | confirmed |
| C-003 | Zhang et al., arXiv:2511.15265v2 | full_text | confirmed |
| C-004 | Li et al., Natl Sci Rev (2025) | full_text | confirmed |
| C-005 | Shi et al., Nat Commun (2025) | full_text | confirmed |
| C-006 | Xu et al., arXiv:2410.18840v1 | full_text | confirmed |
| C-007 | Sun et al., Nature (2023) | full_text | confirmed |
| C-008 | Wang L. et al., JACS (2024) | abstract | confirmed |
| C-009 | Wang G. et al., npj Quantum Mater (2025) | abstract | confirmed |
| C-010 | Renninger, Z. Physik (1937); dropped, wrong identifier | metadata | removed |
| C-011 | JCGM 100:2008 | full_text | confirmed |
| C-012 | Wilkinson et al., Sci Data (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- Preprint versions were read for Refs. [1]-[4], [35] and [44]; published versions were not opened.
- For long sources, only the passages used were read.
- Refs. [36]-[39] (polymorphism, hydrostaticity) were not opened.
- No diffraction frames or numerical data are available; values were read from figures.
- Ref. [40] and Ref. [33] are preprints and are not independent of the paper under review in technique or material.
- No search was made for work posted after the paper other than v3 of Ref. [5].

