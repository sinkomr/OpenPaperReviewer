# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: resonant X-ray diffraction (RXD) with critical-scaling fits of integrated intensity and rocking-curve width; high-energy powder diffraction with Rietveld refinement (reported as "total scattering"); extraction of a magnetoelastic strain from lattice parameters; X-ray photon correlation spectroscopy (XPCS) with double-stretched-exponential fits; Landau and linear-response theory. Ad hoc items were written for critical scaling, Rietveld refinement and XPCS (the techniques the headline rests on) and one for the theory. Core card C-CONTROLS item 2 (randomised allocation and blinding) was dropped: the data come from instruments on one crystal and a powder, and the question does not apply in that form. No other core item was dropped.

### From the core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, with a stated location? | C-AVAILABILITY 1 | All figures; SM |
| P-2 | Is the analysis described well enough to repeat (Eq. 3 fit range, Rietveld model, XPCS normalisation)? | C-AVAILABILITY 2 | Sec. IV A, IV B, IV C; SM I |
| P-3 | Does each headline quantity (exponents, TN, T3D, tau, gamma, rotation angle, bond lengths) carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Tables I, II; Figs. 2-4 |
| P-4 | Are uncertainties carried into derived quantities (rotation angle, alpha, Delta c, tau, gamma)? | C-UNCERTAINTY 2 | Fig. 3; Fig. 4 |
| P-5 | Is calibration described (energy, angle, temperature, detector, lattice)? | C-UNCERTAINTY 3 | Methods; SM Figs. 2-3 |
| P-6 | Is there a control in which the claimed effect should be absent (static reference for XPCS; structural Bragg peak; non-magnetic baseline)? | C-CONTROLS 1 | Figs. 3c, 4 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Sec. IV A, IV C; Sec. V |
| P-8 | Is each step from raw data to plotted result described (background subtraction at the highest T; Savitzky-Golay filter; ROI percentile; g_inf)? | C-PROCESSING 1 | p. 4, 7; SM I |
| P-9 | Are unprocessed data shown or available alongside processed data? | C-PROCESSING 2 | Fig. 2a; Fig. 4; SM Figs. 4, 9 |
| P-10 | Do the features survive reasonable changes in processing (baseline choice, fit window, ROI, g_inf)? | C-PROCESSING 3 | Eq. 3; Fig. 3c; Fig. 4 |
| P-11 | For tier-3 claims (critical slowing down; mechanism; dynamic imprint on lattice), is evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; p. 9 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-13 | Does each conclusion in the abstract and the final section correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. VI |
| P-14 | Does any value lie beyond established limits or literature values without comment (exponents; rotation angle; speckle contrast)? | C-EVIDENCE 4 | Tables I, II; Fig. 3a |
| P-15 | Does each quantity have the same value wherever it appears (TN, T3D, T2D-3D, beta)? | C-CONSISTENCY 1 | Text; Tables; Fig. 3 caption |
| P-16 | Can derived numbers be recomputed from stated inputs (Delta theta; mean gamma; nu; correlation lengths)? | C-CONSISTENCY 2 | Fig. 2b; Fig. 3; Fig. 4 |
| P-17 | Does each figure show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Fig. 3c (units); Fig. 2b; Fig. 4 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 4e-g; SM Figs. 6-9, 11 vs Fig. 4h |
| P-19 | Is the number of independent samples stated, with what counts as one? | C-STATISTICS 1 | Whole paper (crystals, number not stated; one powder) |
| P-20 | Are conclusions based on effect sizes with uncertainties and not thresholds? | C-STATISTICS 2 | Tables I, II |
| P-21 | Are analysis choices disclosed (fit windows, which ROIs and temperatures shown, exclusions)? | C-STATISTICS 3 | Figs. 2-4 |
| P-22 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Figs. 2a, 3, 4e-g, 4h |

### Ad hoc items

Each names a benchmark; all go through verification in Phase 7. A benchmark marked "(read in Phase 3/4)" was opened during this run; the others are listed with their identifier and are not yet opened.

| Item | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-23 | Critical scaling: is the transition temperature fitted independently of background subtraction, and do the fit window and the number of points in the critical region allow the exponent to be distinguished between universality classes? | ad hoc | Eq. 3; Tables I, II; Figs. 2a, 3a, 3c | A. Pelissetto and E. Vicari, Critical phenomena and renormalization-group theory, Phys. Rep. 368, 549 (2002), doi:10.1016/S0370-1573(02)00219-3 (3D XY beta = 0.3485; read in Phase 3) |
| P-24 | Are the compared theoretical exponents the accepted ones (3D XY 0.349; 2D XY 0.23; 2D XY with fourfold anisotropy, a window 0.125-0.23)? | ad hoc | p. 4, 6 | A. Taroni, S. T. Bramwell and P. C. W. Holdsworth, Universal window for two-dimensional critical exponents, J. Phys.: Condens. Matter 20, 275233 (2008), doi:10.1088/0953-8984/20/27/275233 (read in Phase 3) |
| P-25 | Rietveld refinement: are the esd, goodness of fit and constraints given, so the oxygen-derived rotation angle and bond lengths carry error bars, and do they agree with neutron-determined values? | ad hoc | Fig. 3a,b; SM Table I | L. B. McCusker et al., Rietveld refinement guidelines, J. Appl. Crystallogr. 32, 36 (1999), doi:10.1107/S0021889898009856 (not yet opened); F. Ye et al., Phys. Rev. B 87, 140406(R) (2013) (neutron structure: rotation 11.8 deg at 4 K; read in Phase 3) |
| P-26 | Magnetoelastic strain: is the non-magnetic baseline justified over a window where the lattice is non-magnetic and the extrapolation is small? | ad hoc | Fig. 3c | unverified judgement: no benchmark source verified |
| P-27 | XPCS: is stability of beam, sample and cryostat shown over the acquisition time (static reference, constant contrast, speckle-shift analysis)? | ad hoc | Fig. 4; SM | O. G. Shpyrko et al., Nature 447, 68 (2007), doi:10.1038/nature05776 (stability shown over 5 h; read in Phase 4); O. G. Shpyrko, J. Synchrotron Rad. 21, 1057 (2014), doi:10.1107/S1600577514018232 (not yet opened) |
| P-28 | XPCS: is g2 normalisation defined, the baseline g_inf fitted and not assumed, and the contrast stated? | ad hoc | p. 7; SM I; SM Fig. 9 | Shpyrko 2014 (as above); A. Madsen, R. L. Leheny et al., New J. Phys. 12, 055001 (2010), doi:10.1088/1367-2630/12/5/055001 (not yet opened) |
| P-29 | XPCS: are the lags used in fits limited to a fraction of the window, with enough independent pixels and times for the quoted errors? | ad hoc | Fig. 4e-g; Fig. 4i,j | Madsen et al. 2010 (as above) |
| P-30 | XPCS: is a compressed exponent tested against steady drift (q dependence of tau; peak-position drift) before an internal-stress interpretation is drawn? | ad hoc | pp. 8-9 | R. Bandyopadhyay et al., Phys. Rev. Lett. 93, 228302 (2004), doi:10.1103/PhysRevLett.93.228302 (tau proportional to 1/q for ballistic; read in Phase 4) |
| P-31 | Critical slowing down: does tau(T) show a divergence fitted against reduced temperature with enough points and an exponent? | ad hoc | Fig. 4h,i | P. C. Hohenberg and B. I. Halperin, Rev. Mod. Phys. 49, 435 (1977), doi:10.1103/RevModPhys.49.435 (not yet opened) |
| P-32 | Theory: does the Landau or linear-response derivation predict the quantity measured (non-mean-field exponents; the exponent gamma), or only a generic coupling? | ad hoc | Sec. III; Sec. V; SM II, III | J.-P. Bouchaud and E. Pitard, Eur. Phys. J. E 6, 231 (2001), doi:10.1007/s101890170005 (read in Phase 4) |

## Part B: Reference triage

Record check was run with `scripts/verify_citations.py` on 59 references with DOIs that I found by searching Crossref by journal, volume and page (the paper gives no DOIs or titles, so the title check is "not found in the reference text" for all; first author and year were compared). Result: 57 matches, 2 mismatches ([62], [63]). The books [28], [30], [57] have no identifier and were not checked. [7] (Nature 625, 264) was not found in Crossref or OpenAlex by volume and page: "not found". Output of the script is not kept in the folder; the table in Phase 7 will carry the identifiers.

### Reading list candidates (not background)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Vale et al., PRB 92, 020406(R) (2015) | one of several supports for the 2D/3D decomposition, the XY anisotropy statement, the beta = 0.186 comparison and the extrinsic narrow component | p. 1, p. 4-5, p. 6 | matches | none found | high |
| [24] Fujiyama et al., PRL 108, 247212 (2012) | one of several supports for persistence of 2D correlations, the 240 K scale, XY anisotropy and the crossover | p. 1, p. 3-4, p. 9 | matches | none found | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | sole support for the 2D-fast/3D-slow assignment | p. 8, p. 9 | matches | none found | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | basis of the fit model and of gamma > 1 interpretation | p. 7-9 | matches | none found | high |
| [47] S.-W. Chen et al., PRL 110, 217201 (2013) | basis of "jamming" interpretation; cited with [48], [49] | p. 7-9 | matches | none found | high |
| [51] Bandyopadhyay et al., PRL 93, 228302 (2004) | basis of internal-stress, ballistic interpretation | p. 8 | matches | none found | high |
| [59]-[63] Cipelletti; Ramos; Bouchaud and Pitard; Falcao; El Shawish | theoretical basis of "Cipelletti-Bouchaud model forces gamma about 1.5" | p. 9 | [59], [60], [61] match; [62] mismatch (first author: the record at that volume and page is by Gotze and Sperl); [63] mismatch (same volume and page as [49]: the record is Kukreja et al.) | none found | high ([61] read; others medium) |
| [27] Chikara et al., J. Appl. Phys. 107, 09D910 (2010) | sole support (with [30], a textbook) for "magnetostriction highly anisotropic" and one of four for static coupling | p. 2, p. 3, p. 5 | matches (record is "Giant magnetoelectric effect in the Jeff = 1/2 Mott insulator Sr2IrO4") | none found | medium |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | basis of the baseline-subtraction method | p. 6 | matches (record concerns charge stripes in a nickelate) | none found | medium |
| [38] Zafar et al., Phys. Rev. Research 8, L032024 (2026) | support for the c-axis anomaly and "collective coupled response" | p. 5, p. 9 | matches | none found | medium |
| [39] Crawford et al., PRB 49, 9198 (1994) | support for c-axis anomaly at TN | p. 5 | matches | none found | medium |
| [29], [41], [42] Sharma 2021; Wilson 2009; Sharma 2022 | support for Delta theta proportional to M squared from Landau minimisation | p. 3, p. 6 | match | none found | medium |
| [13] = [40] Liu et al., PRB 92, 054428 (2015) | source of the phase diagram (Fig. 1e) and locking | p. 2, p. 6 | matches; [13] and [40] are the same paper | none found | medium |
| [18], [31] Ye 2013; Zhou 2017 | support for (1 2 0) in-plane and (3 2 -4bar) 3D sensitivity | p. 3 | match | none found | medium |
| [33] Kosterlitz, J. Phys. C 7, 1046 (1974) and [30] Goldenfeld (book) | source of the 2D XY exponent 0.26 | p. 4 | [33] matches; [30] no identifier | none found | medium |
| [9] Heo et al., Commun. Phys. 8, 470 (2025) | basis of crystal growth method | p. 2 | matches | none found | low |
| [43] Parschke et al., npj Quantum Mater. 7, 90 (2022) | orbital-overlap argument with [44], [45] | p. 6 | matches | a Publisher Correction exists (doi:10.1038/s41535-022-00510-1); its stated reason was not read | low |
| [36] Singh et al., Nat. Commun. 10, 1988 (2019) | one of six supports for "scale-invariant critical disorder" | p. 4 | matches | a Publisher Correction exists (doi:10.1038/s41467-019-10314-w); reason not read | low |

### Background, low priority (one line)

[1]-[8], [10]-[12], [14]-[17], [19]-[23], [26], [28], [32], [34], [35], [44]-[46], [49], [52]-[58], [64]: background or general method references; records match except as noted above. [7] was not found by volume and page (not checked). [19] Bramwell et al. is a paper on universal fluctuation distributions, cited in a group for power-law critical disorder: use not checked. [28], [30], [57] are books with no identifier (not checked). [56] Kubo (1966) and [58] Palmer et al. (1984) match.

### Incomplete or placeholder citations in the text

- SM Fig. 9 caption: "as in Fig. ??" (broken cross-reference).
- Duplicate entries: [13] and [40] are the same paper. [49] and [63] carry the same volume and page.
- [62] and [63] do not match their records as cited.
- Citation list ends at [64] and the text uses every number from 1 to 64; none is missing.
- Fig. 3 caption names the two minima of alpha as "T3D approx 210 K and TN approx 240 K" while the text uses T3D = 225 K and T2D-3D = 210 K.

### Relevant work not cited

- Neutron and X-ray studies that report the magnetic order-parameter exponent of Sr2IrO4 are cited ([24], [25]) but their values are not compared: Vale et al. (arXiv:1506.07720, read in this run) report beta = 0.195(4) with TN = 226.8 K, and Ye et al., PRB 87, 140406(R) (2013) (arXiv:1302.2890, read in this run) report beta = 0.18(1) with TN = 224(2) K. A reader would expect them in the comparison with beta2 = 0.334-0.36 (Table I). [18] is Ye et al.; it is cited only for the reflection assignment.
- No other specific source is named as omitted.
