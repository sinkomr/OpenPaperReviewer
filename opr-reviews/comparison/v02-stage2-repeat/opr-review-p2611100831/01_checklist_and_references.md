# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (ids C-...), tagged by card and item number; `ad hoc` items for the techniques that carry the headline. There are no user concerns (standard review). Pages are PDF pages.

Techniques the paper uses: cold pelletization and two-step solid-state synthesis; powder XRD with Rietveld refinement; SEM/EDX; Raman; four-probe resistivity and magnetotransport with Arrhenius (TAFF) analysis and WHH-type Hc2 slopes; VSM magnetization (ZFC/FC) and Bean-model Jc; density by geometry. Ad hoc items were written for EDX fluorine quantification, Rietveld lattice parameters, the Bean Jc of porous polycrystals, TAFF analysis, and the design of a one-parameter processing study. Raman, SEM, WHH Hc2 and density by geometry got no ad hoc items: the core cards cover what matters for them here, since the paper treats Raman, SEM and Hc2 as qualitative or comparative and the density question is a core uncertainty question.

Dropped core items: C-CONTROLS item 2 (randomised allocation and blinding), which is framed for experiments on subjects and does not apply to a synthesis series; it is replaced by ad hoc item P-29 on batch variation.

### Core items

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | p. 30; Supplement |
| P-2 | Is the analysis (Rietveld model, EDX quantification, Tc definitions, TAFF fitting, Jc) described well enough to repeat? | C-AVAILABILITY 2 | pp. 5-9; Supplement Sec. A, B, Fig. Z7 |
| P-3 | Does each headline quantity carry an uncertainty and a stated basis (Tc, dT, RRR, density, xact, a, V, U0, Jc, Hc2/Hirr slopes)? | C-UNCERTAINTY 1 | Figs 1, 2, 5-9 |
| P-4 | Are uncertainties carried into derived quantities (relative density, xact trends, activation energy, Jc)? | C-UNCERTAINTY 2 | pp. 7, 10, 19-23 |
| P-5 | Is the calibration of instruments and of the EDX/density/Jc procedures described? | C-UNCERTAINTY 3 | pp. 7-9 |
| P-6 | Is there a control or reference condition in which the claimed pressure effect should be absent, and is it shown? | C-CONTROLS 1 | whole series; p. 6 |
| P-7 | Is every ordinary alternative to the headline interpretation (pressure effect vs density, porosity, phase assemblage, fluorine loss, batch variation) tested by a measurement and not only argued? | C-CONTROLS 3 | pp. 11, 15-17, 25-28 |
| P-8 | Is each processing step between raw data and plotted result described (background subtraction of M-H, onset/offset, fitting ranges, guide curves)? | C-PROCESSING 1 | pp. 8, 16, 20, 23 |
| P-9 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. Z12; p. 30 |
| P-10 | Do the features claimed survive reasonable changes in processing choices (Tc criterion, TAFF fit window, Bean background, guide curves through scattered points)? | C-PROCESSING 3 | pp. 16, 20, 23 |
| P-11 | For the exceptional or high-tier claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | pp. 2, 28-29 |
| P-12 | Does more than one independent kind of measurement support each headline claim, and does the paper say where it rests on one? | C-EVIDENCE 2 | pp. 10-11, 14, 22 |
| P-13 | Is every abstract and conclusion statement traceable to a specific result and stated no more strongly? | C-EVIDENCE 3 | pp. 2, 29-30 |
| P-14 | Does any value lie beyond a limit or far beyond the best reported values (Tc, Hc2 slope, Jc) without comment? | C-EVIDENCE 4 | pp. 15, 18-19, 24 |
| P-15 | Does each quantity keep the same value, units and wording across abstract, text, figures and captions? | C-CONSISTENCY 1 | Tc gain; density; xact; transition widths |
| P-16 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | RRR, Tc gain, TAFF slopes |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs 1, 2, 5-9 |
| P-18 | Are separate measurements really separate data (no repeated traces under different labels)? | C-CONSISTENCY 4 | Figs 5, 6, 8 |
| P-19 | Is the number of independent samples per condition stated, and what counts as one? | C-STATISTICS 1 | pp. 5-6 |
| P-20 | Are conclusions based on effect sizes with uncertainties and not only on rank order? | C-STATISTICS 2 | pp. 15-17, 22-25 |
| P-21 | Are analysis choices that affect the result disclosed (which sample parts, which fit range, which curve shown as representative)? | C-STATISTICS 3 | Figs 3, 4, 7 |
| P-22 | Is the scatter in the data what the stated measurement should give (guide curves through scattered points; error bars)? | C-STATISTICS 4 | Figs 2, 5, 9 |

### Ad hoc items

| Id | Question | Source (benchmark) | Applies at |
|---|---|---|---|
| P-23 | EDX of fluorine: are the standards, the F K-alpha peak handling (overlap with Fe L and Pr M lines), matrix and porosity corrections and the number of analysed areas described, and is the quantified F content checked by an independent method? | ad hoc; benchmark: D. E. Newbury and N. W. M. Ritchie, Scanning 35, 141 (2013), doi:10.1002/sca.21041 (unverified judgement until opened) | pp. 7, 10-11, Fig. 2f |
| P-24 | Fluorine content in the Pr1111 system: how does the paper's xact compare with an actual-content determination in the literature, and what Tc and lattice parameter does that source give at similar xact? | ad hoc; benchmark: Rotundu et al., Phys. Rev. B 80, 144517 (2009) (Ref. [7], WDS-determined x) | pp. 10-11, 26-27; Fig. 2f |
| P-25 | Rietveld lattice parameters: are the esd values realistic and is a change of 0.0016 A in a larger than them, with secondary phases and the instrument zero error included in the model? | ad hoc; benchmark: L. B. McCusker et al., J. Appl. Cryst. 32, 36 (1999), doi:10.1107/S0021889898009856 (unverified judgement until opened) | p. 9; Fig. 2c-e |
| P-26 | Bean Jc of porous polycrystals: do the Bean assumptions (full penetration, field-independent Jc over the loop, sample geometry) hold, is the background subtraction sound at 5 K for a Pr-containing sample, and is the volume the true or the geometric one? | ad hoc; benchmark: C. P. Bean, Rev. Mod. Phys. 36, 31 (1964) (Ref. [27]) and K. Iida et al., Supercond. Sci. Technol. 33, 043001 (2020) (Ref. [9]) | pp. 8, 23-25; Fig. 8b |
| P-27 | TAFF analysis: is the Arrhenius fit made in the thermally activated regime (resistivity far below its normal-state value, linear over a clear range) and with stated uncertainty? | ad hoc; benchmark: T. T. M. Palstra et al., Phys. Rev. Lett. 61, 1662 (1988), doi:10.1103/PhysRevLett.61.1662 | pp. 19-21; Fig. 7 |
| P-28 | ZFC/FC magnetization: is the transition compared at a defined criterion, and are the shielding and Meissner fractions considered when ranking samples? | ad hoc; benchmark: none verifiable; marked unverified judgement | p. 21; Fig. 8a |
| P-29 | One-parameter processing study: is the effect of the varied parameter separated from batch-to-batch variation by replicate pellets, repeated syntheses or a reference condition, and do the other quantities that change with pressure (green density, sealed surface area, fluorine loss in the tube) get measured? | ad hoc; benchmark for the group's own baseline: Ref. [6] (Singh et al. 2026); otherwise unverified judgement | pp. 5-6, 15, 28 |
| P-30 | Comparison with earlier values: do the values quoted from earlier work (Tc, Hc2 slope, Jc) match what those works report? | ad hoc; benchmark: Refs [6], [7] as opened | pp. 3, 18-19, 24 |

## Part B: Reference triage

Record checks were made in two ways. A script lookup (`scripts/verify_citations.py`) on the 42 references with a DOI, which I found by Crossref bibliographic search (the paper's list carries a DOI only for Ref. [14]); results in `/work/2611.10083v1/verify_out.txt` are summarised here. For [10] the script lookup failed with HTTP 429, but an earlier Crossref search returned the same DOI with matching authors, title, volume and year. Records were compared by hand where the script could not match a title. The record check is on bibliographic records only. "Notices": no correction or retraction was visible in the Crossref records returned; this was not checked on publisher pages.

Priority rule applied: high when a headline claim leans on the reference as main support or key number; medium when it supports a tier-2 claim or justifies a method choice; low otherwise.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Singh et al., J. Alloys Compd. 1072, 188942 (2026) | benchmark and source of numbers (optimal region, Tc, lattice trend, nominal vs actual F), basis of method | pp. 3, 6, 10-11, 19, 26-27, 29 | matches (arXiv 2602.07481 also found) | none found | high |
| [7] Rotundu et al., PRB 80, 144517 (2009) | benchmark for xact, lattice and Tc trends; lattice contraction with F | pp. 9, 10-11, 26-27 | matches | none found | high |
| [28] Palstra et al., "PRL 61, 1662 (1988)" | basis of the TAFF method | pp. 9, 20, 28 | mismatch: the title and authors given are those of Appl. Phys. Lett. 54, 763 (1989); PRL 61, 1662 (1988) is "Thermally activated dissipation in Bi2.2Sr2Ca0.8Cu2O8+d" with four authors | none found | medium (read for the record, Phase 4) |
| [38] Maki, Phys. Rev. 148, 362 (1966) | cited for porous-network current paths | p. 21 | matches as a record; content looks unrelated to the sentence | none found | medium (read, Phase 4) |
| [31] Bhoi et al., Physica C 468, 2275 (2008); [8] Zhao et al., PRB 78, 132504 (2008) | cited together for density and intergrain connectivity affecting the superconducting response | p. 12 | match | none found | medium |
| [16] Azam et al., Ceram. Int. 51, 13734 (2025) | "a similar result" (fluorine and secondary phase under high-pressure growth) | p. 11 | matches (arXiv 2412.20837) | none found | medium |
| [22] Marconi et al., J. Alloys Compd. 579, 355 (2013); [21] Dong et al., Natl. Sci. Rev. 11, nwae122 (2024) | precedent for pelletization-pressure studies | p. 4 | match | none found | medium |
| [29] Bhoi et al., Physica C 471, 258 (2011); [30] "Mezzi et al.", Surf. Interface Anal. 42, 692 (2010) | EDX precedents for fluorine-doped 1111 | p. 10 | [29] matches; [30] mismatch: first author on the record is Kaciulis (Mezzi is a co-author) | none found | medium |
| [37] Fujioka et al., APL 105, 102602 (2014) | comparison of steep Hc2 slopes | p. 19 | matches | none found | medium |
| [41] Meena et al., J. Supercond. Nov. Magn. 27, 687 (2014) | comparison of Jc with earlier PrFeAsO0.8F0.2 | pp. 23-24 | matches | none found | medium |
| [27] Bean (1964); [36] Werthamer et al. (1966) | basis of Jc and Hc2 methods (WHH not applied to give a number) | pp. 8, 18, 23 | match | none found | medium |
| [9] Iida et al. (2020); [39] Singh et al. (2013); [40] Singh et al. (2014) | weak links and two-step magnetic transitions | pp. 12-13, 21, 26 | match | none found | medium |
| [24], [32], [17] (same group) | basis of Tc/Raman/TAFF methods | pp. 6, 13, 20 | match | none found | low |
| [1]-[3], [5], [10]-[15], [18]-[20], [23], [25], [26], [33]-[35], [42] | background | Introduction; Raman assignments | match (record differences below) | none found | low |

Background references whose record differs from the printed citation (all cosmetic): [4] printed 2020, record gives 2021 (online; volume 12 is 2022); [15] page "214" is incomplete (article 214509); [26] page "680" is truncated (6806-6820); [34] page "6701" is truncated (67013); [28] and [30] as above. [14] is a book chapter with a DOI printed.

References the headline claims lean on most: [6] and [7] (benchmarks for the Tc and fluorine-content comparison), then the method bases [28], [27]. No reference carries a retraction or expression of concern.

### Incomplete or placeholder citations

None found ("[ref]" style placeholders and citations without an entry were not seen). The Supplementary Information is cited throughout (Figs Z1-Z14, Tables ZT1-ZT3) but not supplied.

### Relevant work not cited

None named: a search of OpenAlex for studies of compaction or pelletization pressure on iron-based superconductors returned no specific source that I can name and justify.
