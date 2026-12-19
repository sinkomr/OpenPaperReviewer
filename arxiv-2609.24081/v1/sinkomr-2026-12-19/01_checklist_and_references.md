# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: plasma-assisted MBE growth; high-resolution XRD (2θ-ω, rocking curves, RSM); time-domain thermoreflectance (TDTR) with Monte Carlo uncertainty; Debye-Callaway virtual-crystal (VCA) modelling; diffuse mismatch modelling (DMM) of interface conductance. Ad hoc items were written for TDTR, XRD, VCA and DMM, because the headline claims rest on them. MBE growth got no ad hoc items: its conditions are in the Supporting Information and the growth claims are judged through the XRD and thermal evidence.

Dropped: C-CONTROLS item 2 (randomization and blinding), which does not apply to a materials measurement of this kind. No other core item was dropped.

### From the core cards

| Id | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | No statement; Figs. 3-5, S4 |
| P-2 | Is the analysis described in enough detail to repeat (TDTR fit, MC, VCA, DMM)? | C-AVAILABILITY 2 | pp. 6-10, S2-S4 |
| P-3 | Does each reported quantity (κ, G, x, strain, thickness) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Figs. 4, 5, Table S1, p. 5 |
| P-4 | Are uncertainties carried through (assumed Cv, κ_r, G2, Al κ, substrate κ, x)? | C-UNCERTAINTY 2 | Fig. S4, Table S2 |
| P-5 | Is calibration described (laser spot, lock-in phase, Al κ, thicknesses, XRD alignment)? | C-UNCERTAINTY 3 | pp. 4-6, S2 |
| P-6 | Is there a comparison in which the effect should be absent (In-free film, bulk control, x = 0 interface)? | C-CONTROLS 1 | Figs. 4a, 5 |
| P-7 | Is each headline interpretation tested by a measurement rather than argued (no extra defects; no In; mass disorder; DMM stiffening)? | C-CONTROLS 3 | Abstract, pp. 5-10 |
| P-8 | Is every step from raw TDTR data to κ and G described and repeatable? | C-PROCESSING 1 | pp. 6-7, S2 |
| P-9 | Are unprocessed data (raw TDTR traces, fit residuals) shown or available? | C-PROCESSING 2 | Fig. 3 |
| P-10 | Do the features survive reasonable changes to the fitting assumptions? | C-PROCESSING 3 | pp. 6-7 |
| P-11 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract claim 1 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Whole paper |
| P-13 | Does each abstract and conclusion statement trace to a result, at the same strength? | C-EVIDENCE 3 | Abstract, p. 10 |
| P-14 | Does any value lie beyond established limits or far above previous bests? | C-EVIDENCE 4 | Fig. 4a (x = 0.011 nominal 27 vs bulk 21-27); "2X" |
| P-15 | Are the same samples and values named consistently everywhere? | C-CONSISTENCY 1 | Abstract, pp. 3, 5-7, Table S1, Figs. 3-5 |
| P-16 | Can derived numbers be recomputed (ratios, "2X", growth rates, G ranges)? | C-CONSISTENCY 2 | pp. 4, 7, 10 |
| P-17 | Do figures show what the text says (colours, labels, axes, captions)? | C-CONSISTENCY 3 | Figs. 1-5 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1, 3, S2, S3 |
| P-19 | Is the number of independent samples and measurements stated per result? | C-STATISTICS 1 | One film per x; no repeats stated |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 4, 5 |
| P-21 | Are analysis choices (data shown, fit window, assumed inputs) disclosed? | C-STATISTICS 3 | pp. 6-7, S3, S4 |
| P-22 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Figs. 3-5 |

### Ad hoc items

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-23 | TDTR: does the measurement have enough contrast between film and substrate at each x to resolve κ(film), and is it reported as a bound where it does not? | Yang, Ziade, Schmidt, Rev. Sci. Instrum. 87, 014901 (2016), doi:10.1063/1.4939671 (verified abstract only) | Figs. 4, S2, S3 |
| P-24 | TDTR: are κ(film) and G(Al/film) separable from the data (sensitivity curves, number of modulation frequencies or spot sizes, parameter correlation)? | same | Figs. S2-S4 |
| P-25 | TDTR: does the uncertainty budget include every assumed input to which the fit is sensitive (Al thickness and κ, film thickness, film Cv, film κ_r, G2)? | same | Fig. S4, Table S2 |
| P-26 | XRD: is the Al content determined with an uncertainty from a peak that is resolved from the substrate, by a method suited to coherent (010) films? | Oshima et al., Appl. Phys. Express 9, 061102 (2016), doi:10.7567/APEX.9.061102 (verified abstract only) | p. 4, Fig. 1a, Table S1 |
| P-27 | XRD: do rocking-curve widths and survey scans support a statement about dislocation density, or phase purity, at the level that matters for thermal transport, and is the detection limit stated? | Chang et al., APL Mater. 9, 051119 (2021), doi:10.1063/5.0038861 (γ-phase inclusions found by atomic-resolution STEM; verified abstract only) | pp. 4-5, Fig. S1 |
| P-28 | VCA: is the scatterer volume consistent with the definition of the mass-disorder parameter Γ (per atom against per primitive cell)? | Gurunathan et al., Phys. Rev. Applied 13, 034011 (2020), arXiv:1910.03654 (full text opened) | Eqs. 3, 4, p. 8 |
| P-29 | VCA: how sensitive is the comparison to the assumed sound speeds and to omitted scattering terms (strain, force constant), and are the assumed inputs verified in their sources? | same; Sharma et al., J. Appl. Phys. 137, 195701 (2025), doi:10.1063/5.0252366 (verified abstract only) | pp. 8-9 |
| P-30 | DMM: is the contribution of optical modes and the role of the stiffening assumption tested, rather than argued? | Beechem et al., Appl. Phys. Lett. 97, 061907 (2010), doi:10.1063/1.3478844 (verified abstract) | p. 10 |

## Part B: Reference triage

Record check was run with `verify_citations.py` on the references that have a DOI or arXiv id found through Crossref or arXiv (the paper prints none). Result: 15 records match; ref [44] is the arXiv version (2019) of a 2020 journal paper, which the script flags on year only. The paper's reference list has no identifiers, so each lookup used the printed authors and title.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Chatterjee et al., APL 117, 153501 (2020) | Comparison and benchmark for the "2X" claim; source of the γ-phase argument ("supplementary XRD ref [30]") | pp. 3, 7; Fig. 4a | matches (printed with no volume, pages or DOI; "A. Et." as author) | none found | high |
| [28] Xiao et al., Mater. Today Phys. 60, 101994 (2026) | Benchmark for composition-independent (-201) κ and orientation argument | pp. 3, 7; Fig. 4a | matches | none found | high |
| [29] Song et al., ACS Appl. Mater. Interfaces (2021) | Benchmark for composition-independent κ ≈ 4 ± 1 up to 50% | p. 3 | not found: no title match in Crossref or OpenAlex; printed with "A. Et." and no volume or pages | not checked | high |
| [32] Vogt et al., Appl. Phys. Express 11, 115503 (2018) | Sole support for "without incorporating indium into the film" and for the catalytic mechanism | pp. 3, 5 | matches | none found | high |
| [34] Kaun et al., JVST A 33, 041508 (2015) | Sole support for "(Al0.2Ga0.8)2O3 grown by MBE without indium are poor quality with secondary phases" | p. 5 | matches | none found | high |
| [44] Gurunathan et al., Phys. Rev. Applied 13, 034011 (2020) | Theoretical basis of the Klemens term (Eq. 3) | p. 8 | matches (arXiv 2019 version opened) | none found | high |
| [45] Sharma, Datta, Singisetti, J. Appl. Phys. 137, 195701 (2025) | Source of the transverse sound-speed numbers entering both the VCA and the DMM | pp. 8-10 | matches | none found | high |
| [39] Guo et al., APL 106, 111909 (2015) | Bulk κ(T) to which Umklapp and bulk-defect terms are fitted; in-plane κ 10.9 | pp. 6, 8 | matches | none found | high |
| [48] Beechem et al., APL 97, 061907 (2010) | Cited for the contribution of optical phonons to TBC; a premise of the argument that the DMM trend is unaffected | p. 10 | matches | none found | high |
| [26] Chang et al., APL Mater. 9, 051119 (2021) | Cited for "phase separation was seen to occur above x = 0.2" for (010) | p. 3 | matches | none found | medium |
| [38] Jiang et al., APL 113, 232105 (2018) | Source of Cv = 2.9 MJ m⁻³ K⁻¹; (010) Sn-doped bulk point in Fig. 4a | pp. 6, 7 | matches | an erratum exists (doi:10.1063/1.5088513, Crossref type "correction", 2019); its content was not read | medium |
| [40] Yang, Ziade, Schmidt, RSI 87, 014901 (2016) | Basis of the uncertainty method; also cited for standard atomic masses | pp. 6, 8 | matches; the atomic-mass attribution does not fit the record's subject (see below) | none found | medium |
| [33] Oshima et al., Appl. Phys. Express 9, 061102 (2016) | Basis of the Al-content determination | p. 4 | matches | none found | medium |
| [37] Cahill, RSI 75, 5119 (2004) | Basis of the TDTR heat-equation model | p. 6 | not looked up | not checked | medium |
| [31] Swartz and Pohl, Rev. Mod. Phys. 61, 605 (1989) | Basis of the DMM | p. 3 | not looked up | not checked | medium |
| [42] Wang and Mingo, APL 97, 101903 (2010); [43] Klemens, Proc. Phys. Soc. A 68, 1113 (1955) | Basis of the effective-velocity average and the Rayleigh term | p. 8 | [42] matches; [43] not looked up | none found | medium |
| [13] Slomski et al., J. Appl. Phys. 121, 235104 (2017) | Literature (010) κ against which the 22 ± 2 substrate value is called "slightly lower" | p. 6 | matches | none found | low |
| [27] Jain et al., APL 128, 022105 (2026) | Cited for hot-spot formation in a sub-10 nm 2DEG | p. 3 | matches | none found | low |

Background, low priority: refs [1]-[12], [14]-[25], [35]-[36], [41], [46]-[47]. Of these, [25] and [41] have records that match; the others were not checked, except as follows. Records that need attention: [14], [22] ("A. Et." as author, no volume or pages), [18] ("33. Field-Effect Transistor 3, (n.d.)", with no author names, probably a book chapter, Springer Series in Materials Science, 2020, found in Crossref), [35] and [36] (cited but absent from the list). Refs [19] (ultrathin high-k MOSFET mobility) and [21] (Si MOSFET surface mobility) are silicon-device papers cited for the performance of Ga2O3 MODFETs; they stay background because no claim of this paper leans on them.

Incomplete or placeholder citations in the text:

- "TDTR technique.35,36" (p. 5): refs 35 and 36 have no entry in the reference list.
- "supplementary XRD ref [30]" (p. 7): a supplement of a paper this review could not open.
- "Ref [40]" cited for standard atomic masses (p. 8): [40] is a thermoreflectance uncertainty paper.
- Refs 14, 18, 22, 29, 30 are incomplete as listed.

Uncited work a reader would expect: the paper cites no TEM, SIMS or AFM study of its own films, so no uncited source is named as missing. A relevant source this review found for the γ-phase argument is Abdullaev et al., 2024, doi:10.1063/5.0213985, which reports κ of γ-Ga2O3 of 1.84-2.11 W m⁻¹ K⁻¹ (abstract opened through OpenAlex); it bears on the plausibility that γ-phase regions lower κ, and goes through verification as C-016.
