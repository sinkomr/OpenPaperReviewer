# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review, so no `user` items. Techniques the paper uses: powder XRD with Rietveld refinement; SEM with BSE imaging; EDX for fluorine; Raman spectroscopy; bulk density from mass and geometry; four-probe resistivity (Tc onset, offset, RRR); magnetotransport with Hc2/Hirr criteria and a thermally activated flux-flow (TAFF) Arrhenius analysis; ZFC/FC magnetization; Bean-model Jc from M-H loops. Ad hoc items were written for the five techniques the headline depends on most: Rietveld lattice parameters, EDX fluorine, Bean Jc, TAFF/Hc2 and bulk density. No ad hoc items for SEM or Raman, which carry no headline quantity.

Core card items dropped: C-EVIDENCE item 1 (tier-3 claims), because the registry will hold no tier-3 claim. All other core items are kept.

### From the core cards

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind Figs. 1-9 available, and where? | Data availability, p. 30 |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to redo it: Rietveld, EDX quantification, Bean Jc, U0 fits, Tc criteria? | Methods pp. 5-9; Supp. B |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity (Tc onset, Delta T, a, V, x_act, density, Jc, U0, Hc2 slopes) carry an uncertainty with its origin stated? | Figs. 1, 2, 5-9 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (relative density, Jc, slopes, eta)? | Figs. 1, 6-8 |
| P-5 | C-UNCERTAINTY 3 | Is calibration described: EDX light-element standards, XRD zero shift, VSM, thermometry? | Methods pp. 7-9 |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the claimed pressure effect should be absent (a replicate series, a no-pressing or very low-pressure baseline, a repeat of the same pressure)? | Design, p. 6 |
| P-7 | C-CONTROLS 2 | Were the pressing/annealing order randomized or the analysis blind, or is that stated as not done? | Design, p. 6 |
| P-8 | C-CONTROLS 3 | Are the ordinary alternatives to "pressure causes the changes" (run-to-run variation, density, porosity, secondary phase, F loss) tested by measurement? | Sec. III, Discussion |
| P-9 | C-PROCESSING 1 | Is each processing step described: Rietveld model, Tc and Delta T definitions, 60 K background subtraction, Raman fits, U0 fit window? | pp. 7-9, 16-20 |
| P-10 | C-PROCESSING 2 | Are unprocessed data (raw M-H loops, EDX spectra, raw rho(T)) shown or available? | Figs. 2f, 5, 8; Supp. Z12 |
| P-11 | C-PROCESSING 3 | Do Hc2 slopes, U0, eta and Tc onset survive reasonable changes of criterion or fit window? | Figs. 5-7 |
| P-12 | C-EVIDENCE 2 | Does more than one independent measurement support each headline claim (F incorporation; connectivity; optimum pressure)? | Abstract; Discussion |
| P-13 | C-EVIDENCE 3 | Does each abstract and conclusion statement match a specific result, at the same strength? | Abstract; Conclusion |
| P-14 | C-EVIDENCE 4 | Do quoted values lie beyond established limits or beyond the group's own earlier values (Tc 44 K; Hc2 slopes; Jc)? | Figs. 5, 6, 8 |
| P-15 | C-CONSISTENCY 1 | Is each quantity the same in abstract, text, captions and figures (Tc 44.2 K; ~900 vs 870 MPa; Tc,mag offset; "order of magnitude" Jc)? | Abstract; pp. 15-24; Figs. 5, 8, 9 |
| P-16 | C-CONSISTENCY 2 | Can derived numbers be recomputed (RRR, Delta T, ratios of Jc, relative density)? | Figs. 1, 5, 8 |
| P-17 | C-CONSISTENCY 3 | Do the figures show what the text says (single-step transitions; Hc2 criterion; guide-to-eye curves)? | Figs. 2, 6, 8 |
| P-18 | C-CONSISTENCY 4 | Do separate panels show separate data (Fig. 2c-e against Fig. 9a; Fig. 5c-e against Fig. 9b)? | Figs. 2, 5, 9 |
| P-19 | C-STATISTICS 1 | How many independent samples sit behind each pressure, and what is the unit of replication? | p. 6 |
| P-20 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties (5 K in Tc, 0.002 A in a) and not only on rank order? | Sec. III; Conclusion |
| P-21 | C-STATISTICS 3 | Are analysis choices disclosed: which samples get magnetotransport (S5, S6), which images are shown (S1, S5, S7)? | pp. 12, 18 |
| P-22 | C-STATISTICS 4 | Does the scatter (non-monotonic S3-S4 dips) fit the expected sample-to-sample variation? | Figs. 2, 5, 9 |

### Ad hoc (technique-specific)

| Item | Technique | Question | Benchmark | Status |
|---|---|---|---|---|
| P-23 | Rietveld lattice parameters | Are the refined a, c, V reported with uncertainties that include systematic sources (sample displacement, zero shift, fitted profile), and is a change of 0.002-0.003 A in a resolvable by a laboratory Cu Ka pattern? | McCusker et al., J. Appl. Cryst. 32, 36 (1999) (C-013) | unverified judgement (metadata only) |
| P-24 | Lattice parameter against F content | Is the size of the lattice change consistent with the F change claimed, using a published a(x), c(x) calibration for PrFeAsO1-xFx? | Ref. [6] (C-001), full text opened | checkable |
| P-25 | EDX fluorine | Is F quantified with a method adequate for a light element in a porous sample, and checked against a second method (WDS, XPS, or a nominal-versus-actual calibration)? | Rotundu et al., PRB 80, 144517 (C-002), full text opened; Kaciulis, Mezzi et al., Surf. Interface Anal. 42, 692 (C-010), metadata only | partly unverified judgement |
| P-26 | EDX fluorine | Is the F trend independent of the sample's porosity and surface state, which vary across the series? | same as P-25 | partly unverified judgement |
| P-27 | Bean Jc from M-H loops | Is the Bean Jc quoted as an intergranular or intragranular value with the sample volume and field range stated, and are the Jc differences between samples larger than the background-subtraction uncertainty? | Bean, Rev. Mod. Phys. 36, 31 (1964) (C-011), metadata only; Iida et al., SUST 33, 043001 (C-012), opened in Phase 7 but it does not address Bean-model Jc of porous pellets | unverified judgement |
| P-28 | TAFF analysis | Is U0 taken from the linear Arrhenius region at low rho/rho_N, with the fit window and its uncertainty given? | Palstra et al. (C-006), records only | unverified judgement |
| P-29 | Hc2/Hirr criteria | Are the 90% and 10% criteria applied as stated, and is the near-Tc slope compared with others only under the same criterion? | Ref. [6] (C-001), full text opened | checkable |
| P-30 | Bulk density | Is relative density defined against a theoretical density that accounts for secondary phases, and does it carry an uncertainty? | none needed: a matter of logic | judgement |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 39 references for which a DOI was given or found by a Crossref title search. Search-derived identifiers were compared with the reference text. Notices: none of the records returned a correction, expression of concern or retraction.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Singh et al., J. Alloys Compd. 1072, 188942 (2026) | Theoretical basis and benchmark: electronic phase diagram, optimal doped region, Tc, a(x), Hc2 and Hirr slopes, Jc, TAFF values compared in Sec. III; same synthesis schedule | Intro p. 3; Experimental p. 6; pp. 9-11, 19, 23, 27 | matches | none | high |
| [7] Rotundu et al., PRB 80, 144517 (2009) | Comparison and benchmark: Tc against x, actual versus nominal F; cited for lattice contraction trend | Intro; pp. 9, 11, 27 | matches | none | high |
| [41] Meena et al., J. Supercond. Nov. Magn. 27, 687 (2014) | Comparison: "comparable to previously reported values" for Jc | p. 23-24 | matches (published online 2013) | none | medium |
| [27] Bean, Rev. Mod. Phys. 36, 31 (1964) | Basis of the Jc method | p. 8, 23 | matches | none | medium |
| [28] Palstra et al. | Basis of the Arrhenius/TAFF method | p. 9, 20, 28 | mismatch: the title given belongs to Appl. Phys. Lett. 54, 763 (1989), while venue, volume, pages and year (Phys. Rev. Lett. 61, 1662, 1988) belong to a paper titled "Thermally activated dissipation in Bi2.2Sr2Ca0.8Cu2O8+delta" | none | medium |
| [36] WHH, Phys. Rev. 147, 295 (1966) | Basis of the Hc2(0) formula (no value used) | p. 18 | matches | none | low |
| [31] Bhoi et al., Physica C 468, 2275 (2008) and [8] Zhao et al., PRB 78, 132504 (2008) | Cited together for "final density and associated intergrain connectivity may contribute" | p. 12 | match | none | medium |
| [38] Maki, Phys. Rev. 148, 362 (1966) | Cited for "microstructural heterogeneity may also disrupt current paths through a porous polycrystalline network" | p. 21 | matches | none | medium |
| [21] Dong et al., Natl. Sci. Rev. 11, nwae122 (2024) and [22] Marconi et al., J. Alloys Compd. 579, 355 (2013) | Cited for the pelletization-only approach (novelty framing) | p. 4 | match | none | medium |
| [30] "Mezzi et al.", Surf. Interface Anal. 42, 692 (2010) | Precedent for EDX composition of F-doped 1111 | p. 10 | mismatch: first author in the record is Kaciulis (Mezzi is second); other fields match | none | medium |
| [9] Iida et al., SUST 33, 043001 (2020) | Background on weak links | pp. 3, 12-13, 21 | matches | none | low |

### Background, low priority

[1] [2] [3] [5] [10] [11] [12] [13] [14] [15] [16] [17] [18] [19] [20] [23] [24] [25] [26] [29] [32] [33] [34] [35] [37] [39] [40] [42]: records match where checked. Differences noted: [4] the record is dated 2021 (online December 2021) against 2020 in the paper; [15] the page "214" is the start of article number 214509; [26] the page "680" is the start of 6806-6820. [2] and [14] (book chapter) and [23] (Cryogenics 147, 104028) were not checked against a record.

### Incomplete or placeholder citations

None found in the text. Reference [15] gives an incomplete page ("p. 214"), [26] a truncated page ("p. 680") and [28] a title that does not belong with its volume and page.

### Relevant uncited work

None named. Limiting case, not a missing citation: the paper's own previous x = 0.3 sample [6] (same nominal composition, same heat schedule, pellets pressed at about 200 bar) is cited but its Tc onset (48.3 K) is not compared with the present series.
