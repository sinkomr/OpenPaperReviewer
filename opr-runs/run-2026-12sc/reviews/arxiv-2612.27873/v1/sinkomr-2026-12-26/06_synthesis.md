# Review of "Anomalous disappearance of the superconductivity under high pressure in an electron-doped cuprate superconductor Pr1.85Ce0.15CuO4"

| | |
|---|---|
| Paper | arXiv:2612.27873v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the superconducting transition of Pr1.85Ce0.15CuO4 (PCCO), measured by AC susceptibility to 20 GPa, moves down, recovers between 8 and 11 GPa, then collapses, unlike that of Nd1.85Ce0.15CuO4 (NCCO), and explains the difference through electronic correlations. The traces show this sequence for the midpoint of the transition in one PCCO specimen, and the contrast with NCCO is clear up to 16 GPa. Some statements go further than the figures: a diamagnetic signal of about a third of full size is present at 17 GPa, where the abstract says superconductivity has completely disappeared, and the recovery is about 2.5 K, not the 5 K quoted in the text. No second specimen or run is reported for the dome, the structural test is at room temperature only, and the explanation rests on applying a scaling law computed for hole-doped cuprates to electron-doped ones without a test.

**In plain language.** The researchers squeezed two similar superconductors and watched the temperature at which they superconduct. One changed little; the other fell, partly recovered and then lost superconductivity. The measurements support that broad picture for the samples studied, though some of the stated numbers do not match the graphs. Why it happens is still an open question.

## 2. What the paper establishes

- AC susceptibility traces of good quality to 20 GPa (PCCO) and 16 GPa (NCCO), both components (B-03, B-08).
- The NCCO midpoint falls by about 2 K up to 16 GPa (C-01).
- The PCCO midpoint Tc is rapidly suppressed, from 23.6 K at 1 GPa to 7.8 K at 16 GPa, in sharp contrast with NCCO (B-06, C-02). The onset falls more slowly up to 16 GPa.
- In the PCCO specimen the midpoint falls to about 19 K at 8 GPa, rises to about 21.7 K at 11 GPa and then falls quickly; no transition is seen above 5 K at 20 GPa (B-04, B-08, B-10).
- PCCO lattice constants contract by about 3.9 % and 7.1 % at 30 GPa at room temperature (A-03), with no change from the T′ structure in the refined parameters (A-08).
- A simple annealing procedure is stated (A-01). The departure of the data from the model curve is shown openly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Disappearance pressure disagrees with the colour map (B-07)

The abstract and conclusion put complete disappearance at 17 GPa. Fig. 1(c) has a column at 17 GPa that reaches about −85 to −95 µV at 5–6 K, against about −280 µV for a full transition; the 18 GPa column is at zero. The body's "undetectable above 17 GPa" agrees with the figure. The supported statement is that no transition is seen above 5 K at 18 and 20 GPa. The 17 GPa trace would settle it.

![Fig. 1(c), PCCO colour map](figures/fig1c_17GPa.png)

*What to look at: the column at 17 GPa, pale blue-green at the bottom, beside the flat columns at 18 and 20 GPa. From Fig. 1 of Murayama et al., arXiv:2612.27873v1; CC BY-NC-ND 4.0; cropped to panel (c).*

#### I-2: The dome is seen once, on one specimen (B-04)

From 8 to 11 GPa the midpoint rises 2.6 K, resolved by several pressure points (Figs. 1a,b, 3a), and the whole 11 GPa trace lies above the 8 GPa trace in temperature. But it comes from one multidomain piece with no stated repeat or decompression, so run-specific causes are not excluded for a feature this unusual. The size is also overstated in the body (about 5 K; see B-02 in Section 4). A second specimen, loaded independently, would settle it.

![Fig. 1(b), PCCO in-phase traces](figures/fig1b_pcco_vy.png)

*What to look at: compare where the 8, 11 and 14 GPa traces leave zero and where they cross the middle of the step. From Fig. 1 of Murayama et al., arXiv:2612.27873v1; CC BY-NC-ND 4.0; cropped to panel (b) and its legend.*

#### I-3: Structural and "electronic origin" statements go beyond room-temperature XRD (A-08, D-09)

Diffraction was done at room temperature on powder, in another cell and medium, with patterns not shown. It does not exclude a low-temperature change, and excluding a symmetry change would not by itself establish an electronic origin. Fig. 2 also has an unmentioned flat step in a and c at 8–10 GPa (A-04, Minor). Low-temperature diffraction would settle it.

#### I-4: The correlation explanation rests on an untested transfer (D-03, D-05, D-06, D-08)

Eq. (1) takes a scaling computed for hole-doped cuprates [C-003], assumes it holds for electron doping and divides its prefactor by four, a number drawn from a ratio involving superfluid density [C-004]. No electron-doped calculation is shown. Within that relation, u is read off the measured Tc, so a faster fall of u in PCCO restates the data. The extrapolated curve meets the end point near 17 GPa but lies up to about 8.6 K below the data in between, which the paper states and attributes to the dome (D-04, Minor). The gap between calculated u (8.6–9.3) and inferred u (below 8) may equally mean the relation does not transfer, so it does not single out 4f screening. Computing u and F_SC for both compounds under pressure, with 4f states, would settle it.

#### I-5: A Fermi-surface change is set aside without an adequate test (D-10)

The position of the highest empty bands does not decide whether the Fermi surface changes topology, and the stated GGA calculation is not shown to capture a correlation-driven reconstruction. PCCO films show transport evidence of a quantum phase transition with doping [C-012]. In the related compound Pr0.87LaCe0.13CuO4, a Hall sign change near 10 GPa and loss of superconductivity near 17.6 GPa have been reported [C-002]; the paper does not cite this. Hall data on PCCO under pressure would test it.

## 4. Minor and cosmetic points

- A-02: hydrostaticity rests on the cell type; anvil size and calibration are not given.
- A-04: flat step in a and c at 8–10 GPa.
- B-02: the recovery is about 2.5 K (midpoint) or 2 K (onset), not about 5 K; the text's own "recovers to ∼ 22 K" from about 19 K gives 3 K. The abstract and conclusion give no size.
- B-05: the shift from 8 to 11 GPa is not mere broadening, but that does not exclude run-specific causes.
- B-11: resistivity (Figs. S9, S10, not supplied) could not be checked; the trends above are judged on Figs. 1 and 3.
- B-06, C-02 (caveats to Supported claims): transitions above 12 GPa are very broad and onsets fall only to about 21.5 K (± 1.5 K) at 16 GPa; NCCO is a single crystal, PCCO a multidomain piece, and NCCO was measured only to 16 GPa.
- D-04: no fit-window test or uncertainty on the extrapolation.
- A-05: statistical error invoked for z_R but not shown.
- A-06, B-09, D-07, D-12: evidence only in the missing supplement.
- A-07: the cited study gives 2.72 GPa, not about 2, and its Tc(p) results are omitted [C-001].
- B-01: the fall by 8 GPa is about 4.5 K (midpoint), not 6 K.
- D-01: the scaling is a computed result for four hole-doped compounds [C-003].
- D-02: the factor four applies to total superfluid density [C-004].
- D-11: two scenarios offered; a third is set aside (I-5).
- E-01: the sources give 153 K at 15 and 22 GPa, the latter underdoped [C-005, C-006].
- E-02: prior PCCO and related results are not presented.
- Fig. 2 axis labels lack units ("a()", "c()"). The Fig. 3 caption's 1–6 GPa window does not describe the NCCO line in Fig. 3(c), which runs through data to 16 GPa.

## 6. References

[36] supports the reported structural conflict in part (2.72 GPa) and contains Tc results the paper does not mention. [24] supports the hole-doped scaling, not its transfer. [26] supports the factor four in part. [22] supports the cell type as hydrostatic, not the conditions of these runs. All 38 references with a DOI matched their records except for a name-order difference in [31]; [27]–[29] and [33]–[35], [37], [38] were checked as records only.

## 7. Methods

The susceptibility traces are clean and the NCCO run is a useful comparison. Gaps: midpoint-only Tc for very broad transitions; one specimen per compound, with different forms; pressure calibration and uncertainties not stated; diffraction only at room temperature; an inversion with no uncertainty or window test; no data statement and no accessible supplement.

## 8. What would settle the open questions

1. A second PCCO specimen, preferably a single crystal, loaded independently, with onset, midpoint and signal size on compression and decompression.
2. The supplement: the eighteen traces and the resistivity curves.
3. Hall effect of PCCO under pressure.
4. Low-temperature XRD across 6–18 GPa with patterns.
5. Calculated u(p) and F_SC for PCCO and NCCO with 4f states included.

There are no Critical findings. Item 1 addresses the dome, items 2 and 4 the disappearance pressure and structure, and items 3 and 5 the interpretation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: no structural transition accompanies either feature | established in part |
| B-04: dome-shaped enhancement between 8 and 11 GPa | established in part |
| B-06: rapid suppression of Tc | established |
| B-07: complete disappearance at 17 GPa | established in part |
| C-02: sharp contrast with NCCO | established |
| D-05: faster decrease of u explains the contrast | established in part |
| D-08: correlation strength may explain the contrast | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | annealing protocol | 1 | Supported | none | Medium |
| A-02 | hydrostaticity of the cell | 2 | Partially Supported | Minor | Medium |
| A-03 | lattice compression | 1 | Supported | none | High |
| A-04 | smooth lattice constants, T′ retained | 2 | Partially Supported | Minor | Medium |
| A-05 | lanthanide z coordinate | 1 | Partially Supported | Minor | High |
| A-06 | all peaks T′ to 30 GPa | 2 | Cannot Evaluate | Minor | High |
| A-07 | conflict with the earlier XRD report | 2 | Partially Supported | Minor | High |
| A-08 | no structural transition accompanies either feature | 2 | Partially Supported | Major | Medium |
| B-01 | Tc at ambient pressure and at 8 GPa | 1 | Contradicted | Minor | High |
| B-02 | size of the recovery | 3 | Contradicted | Minor | High |
| B-03 | onset at 11 GPa comparable to ambient | 2 | Supported | none | Medium |
| B-04 | dome-shaped enhancement between 8 and 11 GPa | 3 | Partially Supported | Major | Medium |
| B-05 | intrinsic, not transition broadening | 2 | Partially Supported | Minor | Medium |
| B-06 | rapid suppression of Tc | 2 | Supported | none | Medium |
| B-07 | complete disappearance at 17 GPa | 2 | Partially Supported | Major | High |
| B-08 | no signature at 20 GPa | 1 | Supported | none | High |
| B-09 | evolution of the Vx peak | 2 | Cannot Evaluate | Minor | High |
| B-10 | maximum at 11.5 GPa | 2 | Supported | none | Medium |
| B-11 | resistivity shows the same contrast | 2 | Cannot Evaluate | Minor | High |
| C-01 | weak, nearly linear decrease in NCCO | 1 | Supported | none | Medium |
| C-02 | sharp contrast with NCCO in the same pressure region | 2 | Supported | none | Medium |
| D-01 | scaling in hole-doped cuprates | 2 | Partially Supported | Minor | Medium |
| D-02 | Uemura slope four times smaller | 2 | Partially Supported | Minor | Medium |
| D-03 | transfer of the scaling to electron doping (Eq. 1) | 2 | Unsupported | Major | Medium |
| D-04 | linear extrapolation of u reproduces the disappearance | 2 | Partially Supported | Minor | High |
| D-05 | contrast understood by faster decrease of u | 2 | Partially Supported | Major | High |
| D-06 | mismatch implies extra 4f screening | 2 | Unsupported | Major | Medium |
| D-07 | bandwidth not the sole cause | 2 | Cannot Evaluate | Minor | High |
| D-08 | correlation strength may explain the contrast | 2 | Partially Supported | Major | Medium |
| D-09 | both features are of electronic origin | 2 | Partially Supported | Major | Medium |
| D-10 | GGA bands make a Lifshitz transition unlikely | 2 | Unsupported | Major | Medium |
| D-11 | two plausible scenarios | 2 | Partially Supported | Minor | Medium |
| D-12 | double dome disfavored | 2 | Cannot Evaluate | Minor | High |
| E-01 | Hg1223 from 130 to 153 K at 20 GPa | 1 | Partially Supported | Minor | Medium |
| E-02 | unexpected suppression under pressure | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rotundu et al., Phys. Rev. B 87, 024506 (2013), doi:10.1103/PhysRevB.87.024506; https://arxiv.org/pdf/1211.2871 | full_text | confirmed |
| C-002 | Zhao et al., Pressure-induced Lifshitz and quantum phase transitions in electron-doped cuprate superconductors, PNAS (2026), doi:10.1073/pnas.2622416123; arXiv version read: https://arxiv.org/pdf/2512.11439 | full_text (arXiv) | confirmed |
| C-003 | Schmid et al., Phys. Rev. X 13, 041036 (2023), doi:10.1103/PhysRevX.13.041036; https://arxiv.org/pdf/2303.06672 | full_text (passages) | confirmed |
| C-004 | Li et al., Sci. Adv. 5, eaap7349 (2019), doi:10.1126/sciadv.aap7349; https://arxiv.org/pdf/1810.04634 | full_text (passages) | confirmed |
| C-005 | Yamamoto et al., Nat. Commun. 6, 8990 (2015), doi:10.1038/ncomms9990; Europe PMC PMC4686855 | full_text | confirmed |
| C-006 | Takeshita et al., J. Phys. Soc. Jpn. 82, 023711 (2013), doi:10.7566/JPSJ.82.023711; abstract via api.openalex.org | abstract | confirmed |
| C-007 | Morée, Yamaji, Imada, Phys. Rev. Res. 6, 023163 (2024), doi:10.1103/PhysRevResearch.6.023163; https://arxiv.org/pdf/2312.16402 (v1) | full_text (passages) | confirmed |
| C-008 | Murayama et al., Nature 339, 293 (1989), doi:10.1038/339293a0 | metadata | unverified |
| C-009 | Beille et al., Solid State Commun. 77, 141 (1991), doi:10.1016/0038-1098(91)90874-U | metadata | unverified |
| C-010 | Klotz et al., J. Phys. D 42, 075413 (2009), doi:10.1088/0022-3727/42/7/075413; abstract via api.openalex.org | abstract | confirmed |
| C-011 | Markert et al., Phys. Rev. Lett. 64, 80 (1990), doi:10.1103/PhysRevLett.64.80; abstract via api.openalex.org | abstract | confirmed |
| C-012 | Dagan et al., Phys. Rev. Lett. 92, 167001 (2004), doi:10.1103/PhysRevLett.92.167001; https://arxiv.org/abs/cond-mat/0310475 (abstract read via api.openalex.org) | abstract | confirmed |
| C-015 | Schirber et al., Physica C 162-164, 745 (1989), doi:10.1016/0921-4534(89)91239-2 | metadata | unverified |
| C-016 | Morée and Amadon, Phys. Rev. B 98, 205101 (2018), doi:10.1103/PhysRevB.98.205101; abstract via api.openalex.org | abstract | corrected |
| C-017 | Coleman and Schofield, Nature 433, 226 (2005), doi:10.1038/nature03279 | metadata | unverified |
| C-018 | Broun, Nature Physics 4, 170 (2008), doi:10.1038/nphys909 | metadata | unverified |

## Citation verification

Citation verification: partial. Records of all listed sources were looked up. C-008, C-009, C-015, C-017 and C-018 were not opened beyond their records; no Critical or Major finding rests on them (C-01's agreement with earlier transport work on NCCO is the statement that stays unverified, with the characterisation of refs. [37], [38] in D-11).

The checklist cards' own benchmark sources are listed in the method's cards.

## Appendix C: Limits of this review

- The Supplemental Material [30] was not available (not in the PDF; arXiv ancillary files returned not found). No claim that depends only on it was judged.
- Values were read from the figures; numerical data were not available. Reading uncertainties are given where they matter.
- Refs. [27]–[29] were not read beyond their records, and [33]–[35] were not opened.
- Several full texts were searched for the relevant passages rather than read whole.
- The PNAS version of C-002 was not read; the arXiv version was.
- The literature search was brief and may have missed prior work.
- Citation verification is partial: five sources were checked as records only.
