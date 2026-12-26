# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Ad hoc items were written for XRD texture analysis, magnetometry of ribbons, Lorentz TEM, and powder-neutron refinement.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available or their location stated? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | refinement, grain statistics |
| P-3 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Mr/Ms, grain size, moments |
| P-4 | Is there a comparison in which the effect should be absent (powder or isotropic reference)? | C-CONTROLS | XRD, loops, LTEM |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | anisotropy, domains, mechanism |
| P-6 | Is every processing step stated? | C-PROCESSING | loops, XRD, refinement |
| P-7 | Does each headline claim have independent support and match the results? | C-EVIDENCE | abstract, conclusions |
| P-8 | Does any value lie beyond established limits? | C-EVIDENCE | moments, Mr/Ms |
| P-9 | Same samples and values everywhere; derived numbers recomputable; figures show what the text says? | C-CONSISTENCY | whole paper |
| P-10 | Are sample sizes and the unit of replication stated? | C-STATISTICS | histograms, loops |
| P-11 | Are loops corrected for demagnetization and Ms obtained consistently? Benchmark: Osborn 1945 (C-002) | ad hoc, magnetometry | Fig. 2 |
| P-12 | Is texture quantified against a random-powder reference (ratios, pole figure, Lotgering/March)? Benchmark: powder-pattern calculation (unverified judgement, reviewer calculation) | ad hoc, XRD | Fig. 1a |
| P-13 | Are magnetic contrasts separated from diffraction and Fresnel-fringe contrast, with no magnetic contrast in focus? Benchmark: Reeve et al. (C-001) | ad hoc, LTEM | Figs. 4, 5 |
| P-14 | Are neutron wavelength, instrument, magnetic model and magnetic R-factor reported? (unverified judgement) | ad hoc, neutron | Fig. 3 |

No card was dropped.

## Part B: Reference triage

Record checks by verify_citations.py and Crossref. No notices were returned.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 7 | support for fine-grain pinning | p. 6 | matches | high |
| 9 | support for c-axis-in-plane ribbons; pinning | pp. 3, 6 | matches | high |
| 10 | support for c-axis-in-plane ribbons | p. 3 | matches | high |
| 14 | texture literature; domain behaviour | pp. 3, 4, 7, 10 | volume matches; page cited as e312, record e132–e135 | medium |
| 15 | texture from rapid quenching | pp. 3, 4 | matches | high |
| 16 | Ce moment; grain-refinement pinning | pp. 7 | matches | high |
| 19 | lattice parameters; domain evolution | pp. 6, 9 | matches | high |
| 20 | Ce electronic structure and moment | p. 9 | matches | high |
| 22, 23, 24 | "recent studies" of gradient structure in CeCo5 ribbons | p. 9 | match | high |
| 17, 18 | rapidly quenched RECo5 texture | p. 4 | match | medium |
| 5, 6, 8 | background values | pp. 2, 3 | match | medium |
| 1–4, 11–13, 21 | background | pp. 2, 3, 9 | match (21 checked on Crossref) | low |

**Placeholder or uncited statements:** "recent density functional theory calculations combined with dynamical mean-field theory for related Ce-based compounds" (p. 7) has no citation. The cooling rate of about 10^6 K/s has no citation.

**Relevant work not cited:** H. W. Chang et al., "Improvement of Magnetic Property for Melt Spun CeCo5 Ribbons Due to Fe and C-Doping", IEEE Trans. Magn. 59(11) (2023), doi:10.1109/TMAG.2023.3282294 (C-012): binary CeCo5 ribbons spun at 40 m/s with measured Br, Hc and (BH)max.
