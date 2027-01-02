# Checklist and reference triage

## A. Checklist

Techniques: laser ARPES with sample bias and 2D momentum mapping; electron-trajectory simulation in a coil field; angle-correction post-processing; circular-dichroism ARPES. Ad hoc items were written for the first, second/third and fourth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Secs. III, IV |
| P-3 | Do headline quantities carry uncertainties, with their origin? | C-UNCERTAINTY | Fig. 5, Sec. IV |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Fig. 5(b,h,f,l) |
| P-5 | Are calibrations described (field, resolution, angle scale)? | C-UNCERTAINTY | Sec. II, IV |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 6, Fig. 7 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. IV |
| P-8 | Is every processing step described? | C-PROCESSING | Sec. IV |
| P-9 | Are raw data shown beside processed data? | C-PROCESSING | Fig. 5(c,i) vs (d,j) |
| P-10 | Do features survive changes in processing choices? | C-PROCESSING | Fig. 5(d-f, j-l) |
| P-11 | Do independent measurements support headline claims? | C-EVIDENCE | whole paper |
| P-12 | Are conclusions matched to results? | C-EVIDENCE | abstract, Sec. VI |
| P-13 | Is any value beyond established limits? | C-EVIDENCE | Sec. II, IV |
| P-14 | Same values everywhere? | C-CONSISTENCY | Figs. 2-5 |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Secs. II-IV |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 5, 6, 7 |
| P-17 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 5-7 |
| P-18 | Number of samples and repeats? | C-STATISTICS | Sec. IV |
| P-19 | Are effect sizes given with uncertainties? | C-STATISTICS | Fig. 5 |
| P-20 | Are selection choices disclosed? | C-STATISTICS | Sec. IV |
| P-21 | Is scatter in keeping with the method? | C-STATISTICS | Fig. 5(a,g) |
| P-22 | Does the bias-ARPES model include the sample-analyzer work-function difference in the accelerating voltage and refer kinetic energy to the sample surface? | ad hoc; benchmark Gauthier et al., arXiv:2601.17099 | Sec. III |
| P-23 | Are magnetic-field artefacts (rotation, contraction, broadening) separated from intrinsic changes, e.g. by convolving zero-field data? | ad hoc; benchmark Huang et al., Rev. Sci. Instrum. 94, 093902 | Sec. IV, Fig. 6 |
| P-24 | Is the expected field effect on the bands compared in size with the energy resolution? | ad hoc; benchmark Fu et al., Nat. Commun. 7, 10829 (g factor) | Sec. IV-V |
| P-25 | Is CD separated from final-state and geometry effects before it is read as spin or orbital information? | ad hoc; benchmark Scholz et al., Phys. Rev. Lett. 110, 216801 | Sec. V |
| P-26 | Is the trajectory model tested away from the point where it is normalised, over the parameters used for correction? | ad hoc, unverified judgement | Fig. 5(a,g) |

Dropped: C-CONTROLS "protection against expectation" (randomisation and blinding do not apply to an instrument demonstration).

## B. Reference triage

Record check: all 32 references were looked up with `verify_citations.py`; all 32 match (some titles compared by hand where the record carries markup). No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 16 Huang et al. 2023 | prior magneto-ARPES: aberrations, spurious gap; basis of the gap argument | Secs. I, III, IV | matches | high |
| 28 Gauthier et al. 2026 | basis for scaling simulations (angle and position) | Sec. IV | matches | high |
| 31 Wang et al. 2011 | CD reads the warped spin/OAM texture | Sec. V | matches | high |
| 30, 32 | OAM texture | Sec. V | matches | medium |
| 29 Pfau et al. 2020 | imaging improves with larger bias | Sec. IV | matches | medium |
| 18, 19 | other magneto-ARPES approaches | Secs. I, VI | matches | medium |
| 20, 21 | bias ARPES angle compression | Secs. II, IV | matches | medium |
| 23-26 | Bi2Se3 band structure | Sec. IV | matches | low |
| 1-15, 17, 22, 27 | background and method tools | throughout | matches | low |

Incomplete or placeholder citations: none.

Relevant work not cited, with the reason a reader would expect it:
- Fu et al., Nat. Commun. 7, 10829 (2016): measured surface-state g factor of Bi2Se3, which sets the size of the Zeeman gap discussed in Sec. IV.
- Scholz et al., Phys. Rev. Lett. 110, 216801 (2013): photon-energy-dependent sign reversals of CD in a topological insulator, which bears on Sec. V.
