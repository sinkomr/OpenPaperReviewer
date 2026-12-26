# Review of "Fabrication of NbTiN Thin Films by DC Magnetron Sputtering: Influence of Deposition Pressure on Microstructure, Defects, and Superconductivity"

| | |
|---|---|
| Paper | arXiv:2612.05270, v1 (3 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper deposits six NbTiN films by reactive DC magnetron sputtering at total pressures from 5 × 10⁻³ to 1.8 × 10⁻² mbar. It reports that higher pressure gives more columnar, faceted films, switches the texture from (200) to (111), lowers the out-of-plane lattice parameter, raises the positron average lifetime and S-parameter, and lowers Tc from ~14.4 K to ~11.8 K. From this it concludes that an inverse relationship between vacancy-type defects and superconducting performance is "confirmed", and that the relation is "reproducible across different sputtering processes". The measurements hold up: the morphology, texture, positron and Tc trends are clearly shown and internally consistent (B-02, C-01, D-01, D-02, D-07, E-01, E-02). The interpretive headline claims hold only in narrower form (E-03, F-01, C-04, D-08). The most important reason is that pressure changes many things at once in this single series: texture, lattice parameter, peak width, morphology and, because the N₂ fraction is fixed, the N₂ partial pressure. Film composition is never measured, so the co-variation of defects and Tc cannot be attributed to the defects.

**In plain language.** The authors made superconducting NbTiN films at six gas pressures and found that higher pressure gives more open, column-like films with more empty space at the atomic scale (seen with positron beams) and a lower superconducting transition temperature. Those measurements are convincing. But many other film properties change together with pressure, including probably the nitrogen content, and the paper does not measure them. So it shows that defects and lower Tc go together, not that the defects cause the lower Tc.

## 2. What the paper establishes

- **Morphology and texture.** Plan-view and cross-sectional SEM and AFM show the change from fine, rounded grains to faceted, pyramidal, more distinctly columnar growth (B-01, B-02, B-05, B-06), in line with the standard structure-zone picture of sputtered films [C-006] (B-04). The θ–2θ scans of all six films show a clear, monotonic switch from (200) to (111) preferred orientation (C-01) in the cubic δ-NbTiN phase (A-02).
- **Lattice parameter.** The peak shift and the lattice parameter falling from ~4.40 to ~4.34 Å recompute correctly from Fig. 3 (C-02, C-03).
- **Positron results.** τav and S rise monotonically and well beyond their error bars, measured on two separate positron beamlines, at a depth (6 keV, ~95 nm) safely inside the 0.8–0.9 µm films (A-05, D-01, D-02). The intensity of the long-lifetime component roughly quadruples (D-05). Together these establish that open-volume defects become larger and/or more numerous with pressure, as the abstract states in its hedged form (D-07). The τav values recompute from the fitted components.
- **Tc.** Tc falls monotonically from ~14.4 K to ~11.8 K, within the range reported for comparable films [C-013] (E-01). It co-varies inversely with τav, S and I2 across the series (E-02).
- **Novelty.** No earlier positron study of DCMS NbTiN was found (F-03), and the summary of the authors' HiPIMS study agrees with its abstract (F-05).
- **Sound practice.** Six evenly spread pressures with the other set points fixed; depth-resolved positron profiles, not single-energy values; a stated Tc criterion; the honest statement that τ2 is non-monotonic.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright: each interpretive headline claim stands in a narrower form.

### 3.2 Major

**M1. The defect–Tc relationship is a correlation within one confounded series, not a confirmed effect of defects (E-03; F-02).** The abstract says the data are "confirming an inverse relationship between vacancy-type defects and superconducting performance". In this series a single control variable moves morphology, texture (C-01), lattice parameter (C-03), peak width (C-05), the positron parameters and Tc together, with one film per pressure (Fig. 5; §2). The N₂ fraction is fixed at 9%, so the N₂ partial pressure rises ~3.6-fold (A-01), and composition is never measured (§2; Fig. 1(g) shows only presence). The paper's own Introduction cites ref. [24], which reports that off-stoichiometric N "results in a decrease in critical temperature T c" [C-003]. The authors' HiPIMS study associates higher Tc with "a preferred (200) orientation" [C-001], and this texture is lost along the same series. "Superconducting performance" is represented by Tc alone. What stands is that open volume and Tc vary inversely in this series. *Would resolve:* quantitative N/(Nb+Ti), Ti/Nb and O for all films, plus a control (e.g. a post-anneal of one high-pressure film) that changes the positron signals at fixed composition and texture.

**M2. "Reproducible across different sputtering processes" rests on two studies with no combined analysis and unmentioned exceptions (F-01).** There are no replicate films here and no plot combining the HiPIMS and DCMS data. The abstract of [12], read in this run, reports "cases where T c improved even in the presence of higher defect concentrations" [C-001]. What stands: the same sign of τav–Tc co-variation in both processes. *Would resolve:* a combined τav–Tc analysis of both data sets, including the exceptions and replicate films.

**M3. Stress is inferred, not measured (C-04).** "Reduced compressive stress" (Conclusion) rests only on the shift of symmetric-scan peaks. No sin²ψ or curvature measurement is reported, although the Introduction promises a direct evaluation of residual stress. A change in N or Ti content, trapped Ar or point defects would shift the lattice parameter too [C-003]. The interpretation is consistent with the sputtered-film stress literature [C-004, C-005], but it is not shown for these films. *Would resolve:* sin²ψ measurements with measured composition.

**M4. The Conclusion states defect concentration (and, one sentence later, average size) where the data give size and/or concentration (D-08, E-05).** The paper's own definition of τav is "defect size convoluted with defect concentration" (p. 3), and no trapping-model analysis is shown. D-08 is graded Major only because it is a headline sentence. Its narrower form ("larger and/or more numerous", D-07) is established. *Would resolve:* a trapping-model analysis giving trapping rates.

## 4. Minor and cosmetic points

- A-01: the "isolate the effect of pressure" design does not hold the N₂ partial pressure or the target state fixed; the discharge voltage and deposition time are not given.
- A-03: the 0.4 keV EDX peak is labelled "N / Ti"; N Kα and Ti L overlap, so EDX does not confirm N on its own (XRD does).
- A-04: O and C are attributed to the surface without depth profiling.
- A-06: transition widths are "evaluated" but never reported; no transition curves; Tc error bars undefined.
- B-03: no deposition times, so the "lower effective deposition rate" cannot be checked; the thickness is non-monotonic (835 → 930 → 863 nm).
- C-05: crystallite sizes recompute to the right order (~21 and ~42 nm from read-off widths), but size and microstrain are not separated, instrumental broadening is not mentioned, and different reflections are compared.
- D-03: the "no major change in local defect chemistry" conclusion lacks the S–W linearity test that its own citation [41] uses [C-002]; the paper's two-population PALS result argues against assuming one defect type.
- D-04: the τ1 size assignments (V1 → V5) depend on a bulk lifetime, a trapping model and thresholds that are deferred to [12] and could not be checked.
- D-06 / E-04: the grain-boundary location of the defects, and the "reduced connectivity" mechanism, are not measured; the doubling of crystallite size with pressure (C-05) sits uneasily with "increased grain-boundary volume". No resistivity or RRR data are given.
- F-04: refs [26]–[29] concern irradiated cuprates, correlated superconductors and Jc; the abstracts read say nothing about electron–phonon coupling in nitrides [C-008, C-009, C-010].
- Cosmetic: AFM scan area 2.5 × 2.5 µm² in the text vs 0–2 µm image axes (B-05); depth labels differ between Fig. 4(a) and 4(b) at the same energies (A-05); incomplete references [15], [33], [40], [9]; [18] year (1990 in the record vs 1989 in the paper); bias polarity not stated.
- Relevant work not cited: Thornton's structure-zone model [C-006], on which the morphology argument rests.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [12] (the authors' HiPIMS study): only the abstract could be read. The publisher, its API and the repository copy were not reachable from this environment. The abstract supports the general association the paper summarises but reports exceptions, which bears on F-01. Its citation verdict is Supports in part [C-001].
- [41] (Wang et al., ZnO): full text read. It supports S–W analysis, but its criterion for an unchanged defect type is a linear S–W trajectory, which the paper does not apply. Supports in part [C-002].
- [24] (Zhang et al.): abstract read. It is cited accurately (Supports), and it documents the stoichiometry–Tc sensitivity behind the main alternative explanation [C-003].
- [39] (Windischmann): abstract read. It supports the general peening/stress association for which it is cited (Supports) [C-004].
- Not opened beyond the bibliographic record: [26] [C-011] and [37] [C-012].

## 7. Methods

- Deposition design: a systematic, clean one-parameter series, but the reactive conditions (N₂ partial pressure) co-vary with pressure, and composition, deposition time and discharge voltage are missing (Topic 1).
- Positron analysis: robust for the main trends (two beamlines, depth profiles, plateaus well inside the film). The fit details, bulk lifetime, trapping model and S–W plot are deferred to [12] or absent (Topic 2).
- XRD: texture and lattice parameter are sound; stress and size are not separated from composition and microstrain (Topic 3).
- Tc: a standard inductive midpoint, but no widths or curves, and no transport data (Topic 4).
- Replication and statistics: one film per pressure; error bars undefined; the trends are large compared with plausible error (Topic 5).
- Availability: data "on request" only (Topic 6).

## 8. What would settle the open questions

1. **Quantitative composition** (N/(Nb+Ti), Ti/Nb, O) of all six films, by RBS/ERDA, calibrated WDX or XPS depth profiles. This is the most decisive single addition: it tests the main alternative for E-03 and C-04.
2. **A control series** in which the positron signals change at fixed composition and texture, e.g. post-annealing a high-pressure film and remeasuring PAS and Tc (E-03, F-02).
3. **A combined τav–Tc analysis** of the HiPIMS and DCMS films, with at least one replicate deposition per process (F-01).
4. **A direct stress measurement** (sin²ψ or wafer curvature) (C-04).
5. **PAS analysis disclosure**: bulk lifetime, trapping model, fit statistics and correlations, an S–W plot with a bulk reference (D-03, D-04, D-08).
6. **Tc transition curves and widths, normal-state resistivity and RRR** (A-06, E-04).
7. **Williamson–Hall analysis** from the full 20–95° patterns (C-05).

No Critical findings. Items 1–2 are the smallest set that would resolve M1 and M3; items 1–3 would resolve M1–M3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: compact columns → more pronounced columnar structure | established |
| C-01: texture transition (200) → (111) | established |
| C-04: reduced compressive stress | established in part |
| D-01: τav increases with pressure | established |
| D-02: S increases with pressure | established |
| D-07: larger or possibly more concentrated vacancy-type defects | established |
| D-08: higher open-volume defect concentration (Conclusion) | established in part |
| E-01: Tc decreases with pressure | established |
| E-02: defect evolution correlates with the Tc decrease | established |
| E-03: confirming an inverse relationship between vacancy-type defects and superconducting performance | established in part |
| F-01: defect–Tc correlation reproducible across sputtering processes | established in part |
| F-02: importance of defect control for applications | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Other parameters constant to isolate pressure | 1 | Partially Supported | Minor | High |
| A-02 | Cubic δ-NbTiN phase | 1 | Supported | none | High |
| A-03 | EDX confirms Nb, Ti, N | 1 | Partially Supported | Minor | High |
| A-04 | O/C signals are surface contamination | 1 | Unsupported | Minor | Medium |
| A-05 | PAS at 6 keV probes the film | 1 | Supported | none | High |
| A-06 | Tc midpoint; widths evaluated | 1 | Partially Supported | Minor | High |
| B-01 | Compact columns at low pressure | 1 | Supported | none | Medium |
| B-02 | More pronounced columnar structure with pressure | 1 | Supported | none | Medium |
| B-03 | Thinner film from lower effective rate | 1 | Unsupported | Minor | High |
| B-04 | Mechanism: gas scattering, adatom mobility | 1 | Supported | none | Medium |
| B-05 | Sq values | 1 | Supported | none | Medium |
| B-06 | Lower Sq means more uniform heights | 1 | Supported | none | High |
| C-01 | Texture (200) → (111) | 1 | Supported | none | High |
| C-02 | Peak shift with pressure | 1 | Supported | none | High |
| C-03 | Lattice parameter 4.40 → 4.34 Å | 1 | Supported | none | High |
| C-04 | Compressive stress relaxing towards tensile | 2 | Partially Supported | Major | Medium |
| C-05 | Crystallite size 18 → 36 nm | 1 | Partially Supported | Minor | Medium |
| D-01 | τav increases | 1 | Supported | none | High |
| D-02 | S increases | 1 | Supported | none | High |
| D-03 | No major change in defect chemistry (S–W) | 2 | Unsupported | Minor | Medium |
| D-04 | τ1 monovacancy → larger | 2 | Partially Supported | Minor | Low |
| D-05 | I2 rises strongly, τ2 high | 1 | Supported | none | High |
| D-06 | Large defects at grain boundaries | 2 | Unsupported | Minor | Medium |
| D-07 | Larger or more concentrated vacancy defects | 2 | Supported | none | Medium |
| D-08 | Higher open-volume defect concentration | 2 | Partially Supported | Major | Medium |
| E-01 | Tc decreases | 1 | Supported | none | High |
| E-02 | Defects correlate with Tc decrease | 1 | Supported | none | High |
| E-03 | Confirming inverse defect–performance relationship | 2 | Partially Supported | Major | High |
| E-04 | Mechanism via grain boundaries and connectivity | 2 | Unsupported | Minor | Medium |
| E-05 | Inverse correlation with average defect size | 2 | Partially Supported | Minor | Medium |
| F-01 | Reproducible across sputtering processes | 2 | Partially Supported | Major | Medium |
| F-02 | Importance of defect control | 1 | Partially Supported | Major | Medium |
| F-03 | Not previously established for DCMS | 1 | Supported | none | Medium |
| F-04 | Defects weaken electron–phonon coupling [26–29] | 1 | Partially Supported | Minor | Medium |
| F-05 | Summary of HiPIMS study [12] | 1 | Supported | none | Medium |

Totals: 18 Supported, 12 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lakki Reddy Venkata et al., Mater. Des. 268, 116504 (2026) [12] | abstract | confirmed |
| C-002 | Wang et al., Sci. Rep. 9, 3534 (2019) [41] | full_text | confirmed |
| C-003 | Zhang et al., Supercond. Sci. Technol. 37, 095010 (2024) [24] | abstract | confirmed |
| C-004 | Windischmann, Crit. Rev. Solid State Mater. Sci. 17, 547 (1992) [39] | abstract | confirmed |
| C-005 | Hoffman, J. Vac. Sci. Technol. A 12, 953 (1994) [40] | abstract | confirmed |
| C-006 | Thornton, J. Vac. Sci. Technol. 11, 666 (1974) (not cited by the paper) | abstract | confirmed |
| C-007 | Tuomisto and Makkonen, Rev. Mod. Phys. 85, 1583 (2013) (ad hoc benchmark) | abstract | confirmed |
| C-008 | Chudy et al., Supercond. Sci. Technol. 25, 075017 (2012) [28] | abstract | confirmed |
| C-009 | Alloul et al., Rev. Mod. Phys. 81, 45 (2009) [27] | abstract | confirmed |
| C-010 | Obaidat et al., Cryst. Res. Technol. 43, 837 (2008) [29] | abstract | confirmed |
| C-011 | Quéré and Rullier, J. Nucl. Mater. 169, 19 (1989) [26] | metadata | unverified |
| C-012 | Fonnesu et al., SRF2021, SUPFDV018 (JACoW) [37] | metadata | unverified |
| C-013 | Yu et al., IEEE Trans. Appl. Supercond. 15, 44 (2005) [21] | abstract | confirmed |

## Appendix C: Limits of this review

- **[12] read at abstract level only.** The full text of the authors' HiPIMS paper, which holds the positron analysis details and the defect-size thresholds, could not be reached (publisher 403; the publisher API and the repository were blocked by this environment's network rules). D-04 therefore has Low confidence, and F-01 and F-05 Medium.
- Most outside sources were read at abstract level (paywalled). Only [41] was read in full.
- [26] and [37] were not reached beyond their records.
- No supplementary material exists. No raw data (lifetime spectra, XRD patterns, Tc curves) are available ("on request"), so all values used in recomputation were read from the figures, to the precision of the plots.
- Background references in the Introduction ([18]–[23], [25]) were checked only as records, except [21] and [24].
- One agent ran every phase; no sub-agent was available in this tool configuration (see 07_verification.md).
