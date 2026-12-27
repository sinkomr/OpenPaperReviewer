# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: MBE growth of single-layer FeSe/SrTiO3; scanning tunnelling microscopy and spectroscopy (STM/S, lock-in dI/dV); field-dependent STS (Zeeman test of defect magnetism); real-space conductance mapping and FFT quasiparticle-interference (QPI); defect-bound-state phase-referenced QPI (DBS-QPI); density functional theory (identification of the defect, Supplementary Fig. S4); ARPES (cited from earlier work, ref. 28, for T_c and Fermi surface).

Ad hoc items were written for: bound-state spectroscopy with a field test (P-24 to P-26), spatial electron-hole asymmetry as a pairing signature (P-27), DBS-QPI (P-28, P-29) and the DFT assignment of the defect (P-30). None for MBE growth (not the basis of a headline claim) or ARPES (taken from earlier work).

Core-card items dropped: C-CONTROLS item 2 (randomization and blinding) does not apply to a single-instrument spectroscopy study; the lack of any pre-set analysis plan is covered by C-STATISTICS item 3 (P-19). Core items on statistical tests (C-STATISTICS item 2) are kept because Fig. 3g and the histogram make quantitative statements.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, maps, field series) available, and is the place stated? | C-AVAILABILITY 1 | p. 11 data statement; all figures |
| P-2 | Is the analysis described well enough to rewrite (FFT, phase referencing, background subtraction)? | C-AVAILABILITY 2 | Eqs. 1-3, Figs. 4-5 |
| P-3 | Does each headline quantity (bound-state energies, Δ1, Δ2, T_c, defect densities, g_pr peak values) carry an uncertainty, with its source stated? | C-UNCERTAINTY 1 | pp. 4-9; Figs. 1-5 |
| P-4 | Is uncertainty carried into derived quantities (the correlation in Fig. 3g, the integrated g_pr)? | C-UNCERTAINTY 2 | Fig. 3g, Fig. 5i |
| P-5 | Is the calibration described (energy resolution from Pb, bias offset, lock-in modulation, tip state)? | C-UNCERTAINTY 3 | p. 5; S5 (missing) |
| P-6 | Is there a control in which the claimed effect should be absent, and is it shown absent? | C-CONTROLS 1 | Fig. 5; p. 6 (77 K, S9) |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not just argued against? | C-CONTROLS 3 | pp. 3-10 |
| P-8 | Is each step between raw data and the plotted result described (Fig. 4 symmetrization and Gaussian subtraction; Fig. 5 maps; peak-position extraction)? | C-PROCESSING 1 | pp. 7-9, 11; Figs. 4-5 |
| P-9 | Is the unprocessed data shown next to the processed data for the key results? | C-PROCESSING 2 | Figs. 4-5 |
| P-10 | Do the features the claims rest on survive reasonable changes in the processing parameters (annulus, origin, window)? | C-PROCESSING 3 | p. 9; S15 (missing) |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H5, H6, H7 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1, H6 |
| P-13 | Does each conclusion in the abstract and the conclusion section correspond to a result, stated no more strongly than it? | C-EVIDENCE 3 | p. 1, p. 10 |
| P-14 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | e.g. "three times stronger than the normal state conductance", Fig. 1 |
| P-15 | Are the same samples and the same values given everywhere (abstract, text, captions, arXiv listing)? | C-CONSISTENCY 1 | Q-1, Q-11, Q-20 in 00_extraction.md |
| P-16 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | defect densities, annulus in Å⁻¹, T_c |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 2, 3g, 5 |
| P-18 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 1e-f vs Fig. 3d (same defects?), Fig. 2e vs 5c |
| P-19 | Is the number of independent samples/defects stated for each result, and how were the examples shown chosen? | C-STATISTICS 1, 3 | Figs. 1-5 |
| P-20 | Are conclusions based on effect sizes with uncertainties (the Fig. 3g correlation)? | C-STATISTICS 2 | Fig. 3g |
| P-21 | Are the analysis choices disclosed (selection of defects shown, annulus, exclusion of defects)? | C-STATISTICS 3 | pp. 7-9 |
| P-22 | Is scatter consistent with the stated measurement (histogram, g_pr noise, Fig. 3g)? | C-STATISTICS 4 | Figs. 3, 5 |
| P-23 | Do the supplementary items that carry the evidence for H3 and H6 exist and are they available? | C-AVAILABILITY 1 | S4, S6, S9, S15-S17 |
| P-24 | *(ad hoc)* Is the nonmagnetic nature of the defect established independently of the field test (calculated local moment, spin-polarized measurement, or an established defect identity), and what in a spin-1/2 or screened-moment impurity would the field test miss? Benchmark: Balatsky, Vekhter, Zhu, Rev. Mod. Phys. 78, 373 (2006) (ref. 1 of the paper; arXiv:cond-mat/0411318). | ad hoc | pp. 4-5; Fig. 1e-f; S6 |
| P-25 | *(ad hoc)* Is the Zeeman test quantitative: expected splitting g μ_B B at 9 T (about 1.0 meV for g = 2), measured peak width and position uncertainty, the fitted slope of peak position against B with an interval, and the same test on a known magnetic case? Benchmark: Li et al., Nat. Phys. 8, 126 (2012) (ref. 31; arXiv:1108.0069). | ad hoc | p. 5; Fig. 1e-f; S6 |
| P-26 | *(ad hoc)* Can a sign-preserving s-wave state give in-gap states from a nonmagnetic defect in this system (local gap suppression by a vacancy, multiband effects, incipient bands), and does the paper exclude each by measurement? Benchmark: Balatsky et al. (ref. 1) and Chen et al., Phys. Rev. B 94, 054524 (2016) (ref. 23). | ad hoc | pp. 3, 9-10 |
| P-27 | *(ad hoc)* Does spatial electron-hole asymmetry of the bound-state conductance distinguish sign-changing from sign-preserving gaps, or does it also occur for sign-preserving cases (for example magnetic-impurity Shiba states)? Is a prediction for this lattice and defect given? Benchmark: Balatsky et al. (ref. 1); Choubey et al., Phys. Rev. B 90, 134520 (2014) (ref. 30). | ad hoc | pp. 6-7; Fig. 2 |
| P-28 | *(ad hoc)* Does the DBS-QPI sign test apply when g(q,E) at the bound-state energy is dominated by the Fourier transform of the localized bound state itself, and does the cited method give the predicted g_pr(q,−E) sign for each candidate pairing (s++, s±, nodeless d) in this Fermi-surface geometry? Benchmark: Chi et al., arXiv:1710.09088 and arXiv:1710.09089 (refs. 24-25). | ad hoc | pp. 8-9, 11; Fig. 5 |
| P-29 | *(ad hoc)* Is the DBS-QPI result validated by a control (a defect or energy where no sign change is expected; an analysis of a mock map) and shown to be robust to the choice of defect centre, annulus, windowing and symmetrization? Benchmark: Gu et al., Phys. Rev. B 98, 134503 (2018) (ref. 26) and Chen et al., Phys. Rev. B 99, 014507 (2019) (ref. 27; arXiv:1810.06414). | ad hoc | p. 9; Fig. 5i; S15-S17 |
| P-30 | *(ad hoc)* Is the assignment of type A to an Fe vacancy supported by a calculation that reproduces the measured topography and is it consistent with the other assignments proposed for the dumbbell defect? Benchmark: Huang et al., Nano Lett. 16, 4224 (2016) (ref. 29; arXiv:1606.07057) and Liu et al., Phys. Rev. B 97, 024502 (2018) (ref. 21; arXiv:1712.06724). | ad hoc | p. 4; S4 (missing) |

## Part B: Reference triage

The paper's reference list has 37 entries, none with a DOI or arXiv identifier printed. The record check below used Crossref (by DOI found from the reference text) and the arXiv API, with `verify_citations.py` on all 37, run on 2026-12-18. Record check result: 36 match; ref. 5 flagged (year: the paper gives 2016, the Crossref record gives 2015 online, 2016 in print issue, which is a difference of print versus online date, not of the work). Titles of several records contain MathML, which the script could not compare with the reference text, so those were compared by hand as matching.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 1 Balatsky et al. 2006 | theoretical basis: conventional vs unconventional impurity states; e-h asymmetry in cuprates | p. 2, p. 6 | matches (doi:10.1103/RevModPhys.78.373) | none found | high |
| 13 Fan et al. 2015 | comparison/benchmark: the opposing "plain s-wave" result; described on pp. 3, 10 | pp. 3, 5, 10 | matches (doi:10.1038/nphys3450) | none found | high |
| 20 Huang & Hoffman 2017 | theoretical basis for "three possible pairing symmetries" (p. 10) and the debate (p. 2) | pp. 2, 10 | matches (doi:10.1146/annurev-conmatphys-031016-025242) | none found | high |
| 21 Liu et al. 2018 | one of several supports (K adatom bound states; defect assignment); cited for nature of dumbbell defects | pp. 3, 4, 10 | matches (doi:10.1103/PhysRevB.97.024502) | none found | high |
| 24 Chi et al. arXiv 2017 | basis of the DBS-QPI method | pp. 3, 8, 11 | matches (arXiv:1710.09089) | none seen on the arXiv record | high |
| 25 Chi et al. arXiv 2017 | basis of the DBS-QPI method | pp. 3, 8, 11 | matches (arXiv:1710.09088) | none seen on the arXiv record | high |
| 31 Li et al. 2012 | source of a number: "1 meV Zeeman splitting that's typical", and the magnetic-vacancy comparison | p. 5 | matches (doi:10.1038/nphys2155; Crossref year 2011 online, 2012 print) | none found | high |
| 22 Liu et al. 2019 | one of several supports (Pb adatom bound states) | pp. 3, 10 | matches (doi:10.1103/PhysRevLett.123.036801) | none found | medium |
| 23 Chen et al. 2016 | theoretical basis: weak scattering puts bound states near the gap edge | p. 3 | matches (doi:10.1103/PhysRevB.94.054524) | none found | medium |
| 26 Gu et al. 2018 | basis of a method; analogous result in another material; integration annulus | pp. 3, 8-9 | matches (doi:10.1103/PhysRevB.98.134503) | none found | medium |
| 27 Chen et al. 2019 | basis of the method; analogous result in another material | p. 3 | matches (doi:10.1103/PhysRevB.99.014507) | none found | medium |
| 29 Huang et al. 2016 | one of several supports: dumbbell defect assignment | pp. 4 | matches (doi:10.1021/acs.nanolett.6b01163) | none found | medium |
| 30 Choubey et al. 2014 | one of several supports: defect appearance | p. 4 | matches (doi:10.1103/PhysRevB.90.134520) | none found | medium |
| 35 Du et al. 2018 | comparison: integration range borrowed | p. 9 | matches (doi:10.1038/nphys4299; Crossref 2018 print, 2017 online) | none found | medium |
| 10 He et al. 2013 | source of a number (T_c of 65 K) and the Fermi surface | pp. 2, 4 | matches (doi:10.1038/nmat3648) | none found | medium |
| 9 Liu et al. 2012 | source of the Fermi surface (electron pockets only) | p. 2 | matches (doi:10.1038/ncomms1946) | none found | medium |

Background, low priority (record matches, no notice found unless stated): 2, 3, 4, 6, 7, 8, 11, 12, 14, 15, 16, 17, 18, 19, 28 (source of T_c = 60 K from the authors' ARPES), 32, 33, 34, 36, 37. Ref. 5 (Hirschfeld review): record matches the work; Crossref lists a related erratum/corrigendum (doi:10.1016/j.crhy.2016.06.001), not opened; ref. 5 is background only (p. 2) and no claim leans on it. Ref. 12: the first Crossref search returned an erratum record for it, but the original (doi:10.1103/PhysRevLett.101.087004) matches the reference; the erratum, if any, was not examined; background only.

**Incomplete or placeholder citations.** None found; every in-text number has an entry. Refs. 24 and 25 are cited as preprints ("Preprint at ArXiv: 171009089 Cond-Mat (2017)", arXiv id given without a dot), and the paper states for ref. 24-25 no published version. Ref. 28 has no volume/page ("10, 1–7 (2019)"). Ref. 6 lists the author as "Qing-Yan, W." (family and given names transposed).

**Relevant work not cited.** None that I can name with a source I have opened; the Phase 4 and 7 steps will add any that they find.
