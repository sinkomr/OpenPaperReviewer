# Review of "Distinct Superconducting Transitions up to 272 K in Coexisting La–Sc–H Phases"

| | |
|---|---|
| Paper | arXiv:2612.33320v1 |
| Notices on the paper | none: arXiv landing page opened in Phase 7, v1 only, no withdrawal notice |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a hydrogenated La–Sc alloy at 267 GPa holds two hydride phases and shows resistance steps with onsets at 272 and 264 K, the upper one stable over eight months and the lower one falling to 246 K. The upper transition is well supported: zero resistance, suppression by field, and cooling–warming averages of 272–273 K on four dates. The hexagonal LaSc2H24 assignment of the metal sublattice is also supported. Three headline points are weaker than written: the composition of the cubic phase rests on a small volume excess (B-06), the link between each resistance step and each phase is not established (E-01), and the 264 K value of the lower step depends on which 14-day trace is used, 264 K or 253.5 K (C-03). No finding is Critical.

**In plain language.** The sample does appear to lose electrical resistance just below the freezing point of water, at extremely high pressure. It also shows a second, smaller step at a slightly lower temperature. Which material in the sample causes that second step, and what it is made of, has not been pinned down.

## 2. What the paper establishes

- A two-step resistive superconducting transition in one La–Sc–H sample, with zero resistance and field suppression (C-01, C-04).
- An upper onset near 272 K that stays within a few kelvin for 265 days (C-02, C-09).
- A lower step that moves down over that time, to about 246 K (C-10).
- Two coexisting phases, hexagonal and face-centred cubic metal sublattices, distributed unevenly (B-01, B-09); the hexagonal one matches ordered LaSc2H24, including its ordering reflection (B-02).
- Both steps lie above the paper's own binary La–H onsets near the same pressure (E-05). The binary control at 203–293 GPa is a useful part of the work.
- Reporting cooling and warming at two sweep rates lets the thermal lag be seen and averaged (C-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two resistance steps are not tied to the two phases (E-01, E-02)

Both phases and both steps are present, but the connection rests on maps and two contact "paths" whose current and voltage leads are not defined. The lower step is a much larger share of the drop on Path 2 (about 30 %) than on Path 1 (about 5 %), which favours the paper's reading. But Path 2, described as sampling the cubic-rich region, still drops mostly at the upper step (by eye about 345 → 100 mΩ in Fig. 1b), and step heights also depend on contact geometry. The region between Pt1 and Pt3 is weak in both maps (Fig. 3b), and Fig. S5c numbers the electrodes differently from Figs. 1a and 3a. A step can also arise from inhomogeneity, as reported for LaH10 [C-003]. Only one cell was studied. The upper link is plausible given independent reports of superconductivity above 270 K for this hexagonal phase [C-001]; the lower one is open. Samples with different phase fractions, with defined contacts, would settle it.

#### I-2: Sc content of the cubic phase is inferred, not measured (B-06)

The only evidence is a cell volume above binary LaH10. Against the paper's own binary data the excess is 0.5–2 % (B-05). La hydrides are known to vary in hydrogen content [C-008], so Sc is not required to explain it. The paper's own estimate (11.2–12.4 H per metal) also sits above the "10–12" label at its upper end. The paper says composition cannot be determined and calls the assignment tentative, but the abstract says only "assigned to", without "tentatively". Spatially resolved La/Sc analysis of the cubic regions would settle it.

#### I-3: The lower onset of 264 K is less certain than the abstract states (C-03)

264 K comes from one warming run at 1.3 K/min. The 14-day average in Fig. S6a also gives 264 K, but the 14-day zero-field cooling trace of Fig. S7a and Table S1 gives 253.5 K, and the spacing between the two onsets differs between these traces (about 17 K against 9–10 K), so a uniform thermometer lag does not explain it. The supported statement is a lower step with onset between about 254 and 264 K early on. Raw traces with one onset rule and stated sweep rates would resolve it.

## 4. Minor and cosmetic points

- The quoted 23.4–24.6 H per formula unit does not follow from the stated inputs, which give 23.85–24.16 (B-03).
- The EDS fields in Fig. S3 are about 64 and 43 µm wide, not 150 × 150 µm² (A-03). Their data bars read 29 November 2026, later than the synthesis; the paper should say which batch was imaged (A-02).
- Reference [25] reports an unusually large cell for its cubic (La,Sc)H12, against the statement that it showed no pronounced volume difference (B-08).
- The GL value of 111 T does not exceed the 95–136 T reported for LaH10 (C-08). Hc2 is extrapolated from 8 T (C-07).
- The lower step is followed only to 2 T, not 8 T (C-06).
- The 251 K point at 170 GPa is not an own measurement shown here (D-01). The 293 GPa binary trace does not reach zero, and the 203 GPa panel has unexplained traces.
- The arc-melted product is not identified as LaH10 (A-04). The cause of the lower-step decay is untested although XRD was taken over time (C-11).
- No computational methods are given (D-03).
- Table S2 reports GOF 0.18 and reduced χ² 0.03, which carry no information on fit quality (B-01).
- Cosmetic: the Fig. S6a caption says warming only but the panel shows cooling and warming; Fig. 2a dated 14 days in the text and 32 in the caption; Fig. S6a axis in ohm rather than mΩ; lower-step values given as 263 → 244 K and 264 → 246 K; several figure cross-references are off (XRD of precursor cited as Fig. S1, EDS as S2, pressure as S12, LaH10 volumes as S10 or S8); La3H34 for La3H32 in Table S4; Pt pressures 258–264 against 262–268 GPa; (La,Sc)H10 in the Fig. 2b legend against H12 elsewhere.

## 6. References

Deep-dives: [23], [21], [26], [35] support their use. [42] and [29] support it in part. [9] supports the Tc statements but not the Hc2 comparison for the GL value. [25] supports the Tc statements and contradicts the volume statement. A journal version of [23] appeared in Nature on 16 December 2026, after this PDF [C-010]. References [36]–[39] were checked for their records at most, not read.

## 7. Methods

Sound: transport with zero resistance and field suppression, two sweep rates, binary controls, diffraction mapping with a 1.3 µm beam. Gaps: one ternary cell; undefined contact roles; no onset uncertainties; no composition measurement of the cubic phase; no pressure readings after synthesis; uninformative refinement statistics; no computational methods; data only on request.

## 8. What would settle the open questions

Smallest set for the Major findings (there are no Critical ones): 1–3.

1. Additional cells with different hexagonal/cubic fractions, each with transport and mapping (I-1).
2. Element-resolved La/Sc composition of the cubic regions (I-2).
3. Raw cooling and warming traces for all runs, with one onset rule, rates and uncertainties (I-3).
4. Pressure at each transport date and cubic cell volume against time.
5. A magnetic or isotope test of the upper transition.
6. Computational details and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: two-step superconducting transition | established |
| C-02: upper onset 272 K | established |
| C-03: lower onset 264 K | established in part |
| B-01: two coexisting phases | established |
| B-02: hexagonal phase is LaSc2H24 | established |
| B-06: cubic phase is La1-xScxH10-12 | established in part |
| E-01: each step belongs to one phase | established in part |
| E-05: onsets above binary La–H | established |
| C-09: upper transition stable | established |
| C-10: lower transition falls to 246 K | established |
| E-06: potential of ternary superhydrides | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-phase quenched precursor | 1 | Supported | none | High |
| A-02 | No segregation seen by EDS | 1 | Supported | none | Medium |
| A-03 | EDS area 150 × 150 µm² | 1 | Contradicted | Minor | High |
| A-04 | Arc-melted precursor gives LaH10-like transitions | 1 | Partially Supported | Minor | Medium |
| A-05 | Co-deposition not essential | 2 | Supported | none | Medium |
| A-06 | Synthesis at about 267 GPa | 1 | Supported | none | Medium |
| B-01 | Coexisting P6/mmm and Fm-3m phases | 2 | Supported | none | High |
| B-02 | Hexagonal phase is LaSc2H24 | 2 | Supported | none | Medium |
| B-03 | 23.4–24.6 H per formula unit | 1 | Partially Supported | Minor | High |
| B-04 | Volumes comparable to literature | 1 | Supported | none | High |
| B-05 | Cubic cell about 2 % above LaH10 | 2 | Partially Supported | Minor | Medium |
| B-06 | Cubic phase is La1-xScxH10-12 | 2 | Partially Supported | Major | Medium |
| B-07 | No Tc enhancement in earlier solid solutions | 1 | Supported | none | Medium |
| B-08 | No volume difference in earlier work | 1 | Contradicted | Minor | Medium |
| B-09 | Hexagonal phase along Path 1 | 2 | Supported | none | Medium |
| B-10 | Cubic phase between Pt1 and Pt3 | 2 | Partially Supported | Minor | Medium |
| C-01 | Two-step superconducting transition | 3 | Supported | none | Medium |
| C-02 | Upper onset 272 K | 3 | Supported | none | High |
| C-03 | Lower onset 264 K | 3 | Partially Supported | Major | Medium |
| C-04 | Zero resistance; Path 2 residual | 2 | Supported | none | High |
| C-05 | Hysteresis is thermal lag | 1 | Supported | none | Medium |
| C-06 | Both steps followed to 8 T | 2 | Partially Supported | Minor | High |
| C-07 | Hc2 156 and 111 T | 2 | Partially Supported | Minor | High |
| C-08 | Hc2 above binary La–H | 2 | Contradicted | Minor | High |
| C-09 | Upper transition stable | 2 | Supported | none | High |
| C-10 | Lower transition falls to 246 K | 2 | Supported | none | Medium |
| C-11 | Fall suggests H or structure change | 2 | Unsupported | Minor | Medium |
| D-01 | Binary LaH10 Tc falls with pressure | 2 | Partially Supported | Minor | High |
| D-02 | Calculations agree with trend | 1 | Supported | none | Low |
| D-03 | Distorted La–H models | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Simulated patterns resemble cubic | 1 | Supported | none | Medium |
| E-01 | Each step belongs to one phase | 2 | Partially Supported | Major | Medium |
| E-02 | Maps explain the two paths | 2 | Partially Supported | Major | Medium |
| E-03 | 272 K tentatively LaSc2H24 | 2 | Supported | none | Medium |
| E-04 | Lower step tentatively cubic | 2 | Partially Supported | Minor | Medium |
| E-05 | Onsets above binary La–H | 3 | Supported | none | Medium |
| E-06 | Potential of ternary superhydrides | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Song et al., arXiv:2510.01273 (2025), https://arxiv.org/pdf/2510.01273 | full_text | corrected |
| C-002 | Semenok et al., arXiv:2408.07477 (Adv. Funct. Mater. 35, 2504748), https://arxiv.org/pdf/2408.07477 | full_text | confirmed |
| C-003 | Drozdov et al., arXiv:1812.01561 (Nature 569, 528), https://arxiv.org/pdf/1812.01561 | full_text | confirmed |
| C-004 | Sun et al., arXiv:2010.00160 (Nat. Commun. 12, 6863), https://arxiv.org/pdf/2010.00160 | full_text | corrected |
| C-005 | He et al., PNAS 121, e2401840121 (2024), doi:10.1073/pnas.2401840121, https://pmc.ncbi.nlm.nih.gov/articles/PMC11214075 | full_text | corrected |
| C-006 | Semenok et al., arXiv:2605.29985 (2026), https://arxiv.org/pdf/2605.29985 | full_text | confirmed |
| C-007 | Minkov et al., arXiv:2507.08009 (Nat. Commun. 17, 8171), https://arxiv.org/pdf/2507.08009 | full_text | confirmed |
| C-008 | Laniel et al., arXiv:2208.10418 (Nat. Commun. 13, 6987), https://arxiv.org/pdf/2208.10418 | full_text | confirmed |
| C-009 | Wang et al., J. Am. Chem. Soc. 148, 29932 (2026), doi:10.1021/jacs.6c05374 (abstract via Europe PMC) | abstract | confirmed |
| C-010 | Song et al., Nature (2026), doi:10.1038/s41586-026-11438-y (abstract via Europe PMC) | abstract | confirmed |
| C-011 | Toby, Powder Diffraction 21, 67 (2006), doi:10.1154/1.2179804 (abstract via OpenAlex) | abstract | confirmed |
| C-012 | Somayazulu et al., arXiv:1808.07695 (Phys. Rev. Lett. 122, 027001), https://arxiv.org/pdf/1808.07695 | full_text | confirmed |
| C-013 | Minkov et al., Nat. Commun. 13, 3194 (2022), doi:10.1038/s41467-022-30782-x (benchmark for P-15; the record carries a correction and an addendum, not opened; no verdict rests on it) | abstract | confirmed |

## Appendix C: Limits of this review

- Phase 7 verification was done by a separate agent; see the verification log.
- Journal versions of [9], [25], [29], [35], [42] were not read; arXiv versions were. Some long sources were read in the relevant passages only.
- Nature, Springer and Cambridge pages could not be opened; [C-009], [C-010], [C-011] and [C-013] rest on abstracts.
- References [36]–[39] and most background references were not read.
- Values read from plots carry about ±1 K or ±0.5 Å³. Raw data were not available.
- Core checklist card sources are not relied on in any verdict and are not listed.
