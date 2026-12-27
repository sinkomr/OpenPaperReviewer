# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected:** the seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics). **No technique cards installed (ablation).** No user concerns were given, so there are no `user` items.

**Techniques used in the paper (none has a card):** (1) resonant X-ray diffraction at the Ir L3 edge with rocking-curve decomposition; (2) critical-scaling power-law fits of an order-parameter intensity and of structural quantities; (3) powder X-ray diffraction with Rietveld refinement (the abstract also says "total scattering", but no pair-distribution analysis is shown); (4) Landau mean-field magnetoelastic modelling; (5) X-ray photon correlation spectroscopy with g2 and intermediate-scattering-function fitting by stretched and compressed exponentials; (6) a linear-response and fluctuation-dissipation derivation of a spin-lattice cross-correlation. Techniques (2), (3) and (5) carry the headline claims and get `ad hoc` items below. (1) is covered with (2). (4) and (6) are judged by the logic items (P-8, P-12, P-13).

**Card items dropped, and why.** C-CONTROLS item 2 (randomization and blinding): not applicable to a single-crystal instrument series; the part that does apply, whether analysis choices were fixed in advance, is kept under P-20. C-EVIDENCE item 1 (tier-3 claims): no claim in this paper is rated tier 3, so the item has nothing to test; evidence in proportion to claim size is judged claim by claim under the tier-2 definition. All other card items are kept.

Each item is a question for Phase 3 and Phase 5. "Source" gives the card id and item number, or `ad hoc`.

### Core-card items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (rocking curves, Rietveld outputs, g2 stacks) available, and does the paper say where? | C-AVAILABILITY 1 | Whole paper; no availability statement; Figs. 2-4 |
| P-2 | Is the analysis code available or the analysis described precisely enough to repeat (Rietveld model, composite fit, ROI selection, background subtraction, fitting bounds)? | C-AVAILABILITY 2 | Eq. 3 fit; XPCS workflow (SM Sec. I); Rietveld; ISF fits |
| P-3 | Does each reported quantity carry an uncertainty, and is it said how it was obtained (exponents, TN, T3D, nu, tau, gamma, lattice parameters, bond length, rotation angle)? | C-UNCERTAINTY 1 | Tables I-II; Figs. 2(b-d), 3, 4(i, j); nu = 0.69 |
| P-4 | Are uncertainties carried into derived quantities (xi from FWHM, Delta c_mag, alpha_Ir-O1, rotation from O positions, ISF from g2)? | C-UNCERTAINTY 2 | Fig. 2(b) insets; Fig. 3(b, c); |F|^2 from g2 |
| P-5 | Is the calibration of each instrument and of temperature described (sample temperature in two cryostats, monochromator energy, angular scale, detector normalization)? | C-UNCERTAINTY 3 | Sec. II; SM Figs. 2-3 energy shift; temperature scales |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown to be absent (static reference for XPCS, off-resonance or charge reflection, above-TN data, a nonmagnetic structural quantity)? | C-CONTROLS 1 | Sec. IV.C; Fig. 4; SM Figs. 6-11 |
| P-7 | Are the ordinary alternatives to each headline interpretation tested by measurement and not only argued: defect-related narrow component, drift or beam damage in XPCS, ordinary thermal contraction for lattice anomalies, ballistic or drift motion for gamma of about 2? | C-CONTROLS 3 | IV.A.1 (narrow peak); IV.B; IV.C; V.2 |
| P-8 | Is every step from raw data to plotted or quoted value described: subtraction of the highest-T intensity, Eq. 3 background, FWHM deconvolution, c-axis linear baseline, g2 background subtraction and baseline choice? | C-PROCESSING 1 | IV.A.1; IV.B.2; IV.C; SM Sec. I |
| P-9 | Are unprocessed data shown next to processed ones for the headline results (raw rocking curves, raw g2 with baseline, refinement fits)? | C-PROCESSING 2 | SM Figs. 4, 6-9, 11; no Rietveld fits shown |
| P-10 | Do the features the claims rest on survive reasonable changes in processing (fit window, background subtraction, baseline range, ROI choice, g_inf choice)? | C-PROCESSING 3 | Table I; Table II; Fig. 4(i, j) |
| P-11 | Is more than one independent kind of measurement behind each headline claim, or is it stated that one method carries it? | C-EVIDENCE 2 | Magnetic criticality (RXD only); dynamics (XPCS only); coupling (XPD plus RXD, different samples and cryostats) |
| P-12 | Does each concluding statement in the abstract, discussion and Conclusions correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; Title; Sec. V; Sec. VI |
| P-13 | Does any quoted value lie beyond established limits or far from published values for the same compound (exponents, TN, octahedral rotation, bond length, thermal parameters), and is this acknowledged? | C-EVIDENCE 4 | Tables I-II; Fig. 3(a, b); SM Table I |
| P-14 | Does each quantity have the same value and units wherever it appears (TN, T3D, T2D-3D, photon energy, beta, Fig. 3 versus SM Table I)? | C-CONSISTENCY 1 | Text, Tables I-II, Figs. 2-3, SM Table I, SM captions |
| P-15 | Can the derived numbers be recomputed from the inputs (rotation angle and bond length from O1 position, xi from FWHM, contrast and baseline from g2(1) and g2(inf), exponent agreement statements)? | C-CONSISTENCY 2 | Fig. 3(a, b) versus SM Table I; SM Fig. 9; Tables I-II |
| P-16 | Does each figure show what the text says, with labelled axes and units (Fig. 3(c) ordinate, Fig. 2(b) squares or circles, SM Fig. 6 versus "SM Fig. S6", "Fig. ??")? | C-CONSISTENCY 3 | Figs. 2-4; SM captions |
| P-17 | Where panels are presented as separate measurements, do they show different data (Fig. 4(e-g) versus SM Figs. 7-8; Fig. 4(h) versus SM Fig. 11; Fig. 2(a) versus SM Fig. 4)? | C-CONSISTENCY 4 | Figs. 2, 4; SM Figs. 4, 7-11 |
| P-18 | Is the number of independent samples stated, with what counts as one (one crystal, one temperature sweep, ROI pixels versus independent speckles)? | C-STATISTICS 1 | Sec. II; Figs. 2-4 |
| P-19 | Are conclusions based on effect sizes with uncertainties (exponent differences against the candidate classes) and not only on "consistent with"? | C-STATISTICS 2 | Tables I-II; IV.A.1; IV.B.2 |
| P-20 | Were the analysis choices that affect the result (fit window, which temperature points are included, ROI percentiles, which ROI or temperature is shown, background and baseline choices) fixed in advance or all disclosed? | C-STATISTICS 3 (and the applicable part of C-CONTROLS 2) | Eq. 3 fit; Fig. 4 selection (100 K for (1 2 0), 170-220 K for (3 2 -4)); SM Sec. I |
| P-21 | Is the scatter in the data what the stated measurement should give (single-point dips in alpha_Ir-O1, Fig. 3(c) points, SM Table I parameters, g2 noise against fitted curves)? | C-STATISTICS 4 | Fig. 3; SM Table I; SM Figs. 6-11 |

### Ad hoc items for headline techniques

Benchmarks marked "opened" were read in full or in the relevant part in this run and go through verification in Phase 7. Items whose benchmark could not be opened are marked as unverified judgement.

**Technique 2: critical-scaling fits (Eq. 3; Tables I-II)**

| Id | Question | Benchmark source | Where |
|---|---|---|---|
| P-22 | Is each exponent extracted from a window that is shown to be asymptotic, with the transition temperature free and corrections to scaling or window sensitivity tested, and is the discriminating power against the candidate classes stated? | Pelissetto and Vicari, Phys. Rep. 368, 549 (2002), Sec. 1.5.7 and a footnote that reads "it is essential to consider corrections to scaling in the analysis of the experimental data" (opened) | Eq. 3; Table I; Table II; Fig. 2(a); Fig. 3(a, c) |
| P-23 | Are exponents compared with established values for the competing classes and with published values for the same compound, with uncertainties? | Campostrini et al., PRB 74, 144506 (2006) and PRB 65, 144520 (2002); Taroni, Bramwell and Holdsworth, J. Phys.: Condens. Matter 20, 275233 (2008); Vale et al., PRB 92, 020406(R) (2015) [25]; Ye et al. [18]; Dhital et al. [17] (all opened) | Tables I-II; IV.A.1; IV.B.2 |
| P-24 | Where a lattice quantity is said to scale as the square of the order parameter, is the relation tested directly against the independently measured intensity, and is the singular behaviour expected for that coupling stated (for an energy-like coupling, a |t|^(1-alpha) form)? | Pelissetto and Vicari, Eq. (1.46): thermodynamic quantities of an antiferromagnet contain |t|^(1-alpha) (opened). The extension to strain is my reasoning, not stated in the source: unverified judgement | IV.B.2; Fig. 3; Eq. 1 |
| P-25 | For the two-component (1 2 0) decomposition, is the narrow component shown to be intrinsic, given that the closest prior study attributes a sharp component to defects? | Vale et al. [25] (opened) | Fig. 1(g); Fig. 2(a, b); IV.A.1 |

**Technique 3: Rietveld refinement of powder data (Figs. 2(c, d), 3; SM Table I)**

| Id | Question | Benchmark source | Where |
|---|---|---|---|
| P-26 | Is the refinement protocol reported (software, profile and background model, constraints, definition of GOF and Rwp) and do the refined displacement parameters make physical sense? | McCusker et al., J. Appl. Cryst. 32, 36 (1999), Rietveld refinement guidelines. Not opened: unverified judgement | IV.B; SM Table I |
| P-27 | Are changes of about 1 degree in rotation and 0.002 A in bond length larger than the refinement uncertainty, given the weak sensitivity of X-ray powder data to oxygen positions next to heavy Ir? | Ye et al. [18] give oxygen-derived values with uncertainties from neutron data (opened). The sensitivity statement is my judgement: unverified | Fig. 3(a, b); SM Table I |
| P-28 | Are the refined values compared with diffraction results for the same compound? | Ye et al. [18] (octahedral rotation 11.8(1) degrees at 4 K, opened) | Fig. 3(a, b) |

**Technique 5: XPCS (Fig. 4; SM Figs. 6-11)**

| Id | Question | Benchmark source | Where |
|---|---|---|---|
| P-29 | Is a static reference measured to show that beam, optics, cryostat and sample are stable over the acquisition? | Shpyrko et al. [48]: lattice Bragg speckle static over 5 h used as the reference; Chen et al. [53]: specular reflection used as a static reference (both opened) | Sec. IV.C; SM Sec. I |
| P-30 | Are contrast and baseline established, and is it shown that background subtraction and the choice of g_inf do not change tau and gamma? | Chen et al. [53]: g2 computed from the full intensity because "unreliable results can occur with background-subtracted intensities" at low signal; Shpyrko [48] (both opened) | SM Sec. I; SM Fig. 9; Sec. IV.C |
| P-31 | Is the fitted compressed exponent compared with the stated predictions of the model invoked, including the wavevector scaling and the regimes where 3/2 applies? | Bouchaud and Pitard [61]: (q tau)^(3/2) only at early times, (q tau)^(5/4) at intermediate times, a pure exponential asymptotically; Ramos and Cipelletti [60]: p of about 1.5 with a 1/q relaxation time (both opened) | IV.C; V.2 |
| P-32 | Is a temperature dependence called critical slowing down fitted with explicit models over a range with data on both sides of the transition? | Shpyrko [48] fits tau(T) with thermal-activation and tunnelling models (opened). A critical-dynamics benchmark was not opened: unverified judgement | IV.C.2; Fig. 4(i) |
| P-33 | Are the parameter uncertainties of the ISF fits stated and realistic given the number of free parameters, the contrast, and parameters sitting at bounds? | Shpyrko [48] (20 percent uncertainty on tau from counting statistics); Chen [53] (statistical uncertainty on the contrast) (both opened) | Fig. 4(i, j); SM Figs. 6, 11 |

**Techniques 4 and 6 (Landau model; linear-response derivation).** P-34 (logic, no benchmark needed; derivation relies on Kubo [56] and Coleman [57], not opened): does the model give a quantity that is compared with a measurement (a predicted gamma, tau or temperature dependence), or only a general statement about coupling?

## Part B: Reference triage

The reference list has 64 entries. Records were checked on Crossref (DOIs) with `verify_citations.py` (62 entries with a DOI; the skill's script was run with a generic client name) and by hand search for entries that failed to match. Two entries have no DOI-style record I could check ([28] and [30], books); both are marked not checked. Every checked record was also screened for notices.

**Result of the record check:** 60 matches, 2 mismatches ([62], [63]), 2 not checked (books [28], [30]); [13] and [40] are the same paper and both match. Notices attached to records: [36] and [43] each have a Crossref-listed "Publisher Correction" (the notice texts were not opened and no claim here depends on what they correct). No retraction or expression of concern was found.

### References that a claim, number, method or argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Vale et al., PRB 92, 020406(R) (2015) | Comparison and benchmark; basis of the two-component idea | I; IV.A.1 (TN, 2D/3D decomposition, narrow component); IV.B.2 (h4 class, quadratic coupling) | matches | none | high |
| [24] Fujiyama et al., PRL 108, 247212 (2012) | One of several supports for persistent 2D order near 240 K, 2D XY exponent, h4, crossover | I; IV.A.1; IV.B.2; V | matches | none | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | Basis of the double-stretched-exponential method; support for compressed exponents | IV.C; IV.C.1-2; V.2 | matches | none | high |
| [61] Bouchaud and Pitard, EPJE 6, 231 (2001) | Theoretical basis of the gamma-about-1.5 argument | V.2 | matches | none | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | Sole independent support for assigning fast and slow channels to 2D and 3D correlations | IV.C.1; V.2 | matches | none | high |
| [38] Zafar et al., PRR 8, L032024 (2026) | Support for the c-axis anomaly at TN and for the "coupled response" statement | IV.B.1; VI | matches (record only; full text not reached) | none | high |
| [30] Goldenfeld, Lectures on phase transitions and the RG | Source for the 2D XY and 3D exponents, anisotropic magnetostriction, scale-invariant disorder | III; IV.A.1; IV.B.1 | not checked (book) | not checked | high |
| [33] Kosterlitz, J. Phys. C 7, 1046 (1974) | Source of the 2D XY exponent used; h4 | IV.A.1; IV.B.2 | matches (1974 paper, full text not reachable) | none | high |
| [18] Ye et al., PRB 87, 140406(R) (2013) | Support for what (1 2 0) probes; structure; benchmark values | IV.A; I | matches | none | medium |
| [17] Dhital et al., PRB 87, 144405 (2013) | Structural and magnetic background; benchmark exponent | I | matches | none | medium |
| [31] Zhou et al., PRX 7, 041018 (2017) | Support for what (1 2 0) probes | IV.A | matches | none | medium |
| [14] Jackeli and Khaliullin, PRL 102, 017205 (2009) | Theory behind canting-rotation locking; support for persistence to 240 K and the 2D-3D crossover | I; IV.A.1; IV.B.2 | matches | none | medium |
| [20] Porras et al., PRB 99, 085125 (2019) | Support for pseudospin-lattice locking | I; IV.B.2 | matches | none | medium |
| [21] Boseggia et al., PRL 110, 117207 (2013) | Support for lack of interlayer coupling above T3D | I; V | matches | none | medium |
| [13] and [40] Liu et al., PRB 92, 054428 (2015) (same paper listed twice) | Source of the phase diagram in Fig. 1(e); locking | Fig. 1(e); IV.B.2 | matches (both entries) | none | medium |
| [19] Bramwell et al., PRL 84, 3744 (2000) | One of several supports for "scale-invariant critical disorder" from FWHM scaling | IV.A.1 | matches | none | medium |
| [35] Garst et al., PRB 78, 235118 (2008) | Same group of supports | IV.A.1 | matches | none | low |
| [36] Singh et al., Nat. Commun. 10, 1988 (2019) | Same group of supports (authors overlap with the reviewed paper) | IV.A.1 | matches | Publisher Correction (Crossref) | low |
| [34] Stanley, RMP 71, S358 (1999) | Background on scaling; Ehrenfest | IV.A.1; IV.B.1 | matches | none | low |
| [32] Vale et al., J. Phys.: Condens. Matter 31, 185803 (2019) | Support for 3D exponent classes (record title is about Sr3Ir2O7, a different compound) | IV.A.1 | matches | none | medium |
| [39] Crawford et al., PRB 49, 9198 (1994) | Support for the c-axis anomaly at TN | IV.B.1 | matches | none | medium |
| [16] Bhatti et al., J. Phys.: Condens. Matter 27, 016005 (2015) | Support for magnetic structure and the Ehrenfest-related anomaly | I; IV.B.1 | matches | none | medium |
| [27] Chikara et al., J. Appl. Phys. 107, 09D910 (2010) | Support for anisotropic magnetostriction and spin-lattice coupling | I; III; IV.B.1 | matches | none | medium |
| [28] Landau and Lifshitz, Statistical Physics | Theoretical basis of the free energy | III | not checked (book) | not checked | medium |
| [29] Sharma et al., Phys. Rev. Mater. 5, 064409 (2021) | Basis of the strain-minimization method (record is a magnetostriction study of a different material) | III | matches | none | medium |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | Basis of the high-temperature linear baseline (record is a study of a nickelate) | IV.B.2; Fig. 3 | matches | none | medium |
| [41] Wilson et al., PRB 79, 184519 (2009) | Support for "quadratic coupling" in GL theory (record concerns BaFe2As2) | IV.B.2 | matches | none | medium |
| [42] Sharma et al., J. Phys.: Condens. Matter 34, 435402 (2022) | Same | IV.B.2 | matches | none | low |
| [43] Parschke et al., npj Quantum Mater. 7, 90 (2022) | Support for the mechanism of a-axis contraction and orbital overlap | IV.B.2 | matches | Publisher Correction (Crossref) | low |
| [44] Cao and Schlottmann, Rep. Prog. Phys. 81, 042502 (2018) | Same | IV.B.2 | matches | none | low |
| [45] Liu and Khaliullin, PRL 122, 057203 (2019) | Same | IV.B.2 | matches | none | low |
| [46] Fluerasu et al., PRE 76, 010401(R) (2007) | Basis of the g2-ISF relation | IV.C | matches | none | medium |
| [47] Chen et al., PRL 110, 217201 (2013) | Closest magnetic analogue for compressed exponents and jamming; ISF relation | IV.C; IV.C.1; V | matches (full text not found open) | none | medium |
| [49] Kukreja et al., PRL 121, 177601 (2018) | Meaning of gamma; jamming; "universal signature" | IV.C; IV.C.1 | matches | none | medium |
| [51] Bandyopadhyay et al., PRL 93, 228302 (2004) | Jamming support | IV.C.1; V.2 | matches | none | low |
| [52] Fluerasu et al., New J. Phys. 12, 035023 (2010) | One of several supports for "universal signature" | IV.C.1 | matches | none | low |
| [53] Chen et al., PRL 117, 167001 (2016) | One of several supports for "universal signature of such collective relaxation" | IV.C.1 | matches | none | medium (opened: it reports a static result) |
| [54] Frey et al., Nat. Commun. 16, 4429 (2025) | One of several supports for gamma of 1.7-2.1 | IV.C.1-2 | matches | none | low |
| [55] Song et al., PRL 122, 107802 (2019) | Same | IV.C.2 | matches | none | low |
| [56] Kubo, Rep. Prog. Phys. 29, 255 (1966) | Theoretical basis of the FDT; cited for the gamma = 1 Debye limit | V.1 | matches | none | medium |
| [57] Coleman, Introduction to Many-Body Physics (2015) | Theoretical basis of the cross-susceptibility product | V.1 | matches (book record) | none | low |
| [58] Palmer et al., PRL 53, 958 (1984) | Cited for stretched exponents from independent parallel pathways | V.1 | matches | none | low |
| [59] Cipelletti et al., PRL 84, 2275 (2000) | Part of the "canonical Cipelletti-Bouchaud model" | V.2 | matches | none | medium |
| [60] Ramos and Cipelletti, PRL 87, 245503 (2001) | Same | V.2 | matches | none | medium |
| [62] Falcao et al., PRE 66, 011405 (2002) | Part of the same group (V.2) | V.2 | mismatch (see below) | none found | low |
| [63] El Shawish et al., PRL 121, 177601 (2018) | Part of the same group (V.2) | V.2 | mismatch (see below) | none found | low |
| [64] Afanasiev et al., PRX 9, 021020 (2019) | One of several supports for the multicomponent dynamics comparison (photoexcited, ps scale) | V.2 | matches | none | low |
| [9] Heo et al., Commun. Phys. 8, 470 (2025) | Basis of the growth method | II | matches | none | medium |
| [23] Li et al., J. Phys.: Condens. Matter 31, 255801 (2019) | One of several supports for intertwined spin-lattice dynamics and for the time-resolved comparison | I; V.2 | matches | none | low |
| [10] Tumbleson et al., Sci. Adv. 11, eadt5680 (2025) | One of several supports for the statement on exotic magnetism and nematicity in Sr2IrO4 (record title concerns magnetic helices) | I | matches | none | low |

**Record problems.**
- [62] "A. N. Falcão, F. Biscarini, V. Degiorgio, and R. Piazza, Physical Review E 66, 011405 (2002)": the journal, volume and article number resolve to a different paper (Gotze and Sperl, "Logarithmic relaxation in glass-forming systems"). Searches of Crossref, OpenAlex and arXiv by these author names and the venue found no matching paper. Status: mismatch, not found.
- [63] "S. El Shawish, M. A. van der Veen, F. M. F. de Groot, G. E. Santoro, D. Carbone, and D. Arčon, Physical Review Letters 121, 177601 (2018)": the journal, volume and article number are those of [49] (Kukreja et al., "Orbital domain dynamics in magnetite below the Verwey transition"). No paper by the named authors was found at this location. Status: mismatch.
- [13] and [40] are the same paper.
- Whether a source supports the statement it is cited for is judged in Phase 4. Several record titles already show a different subject from the statement: [32] is about Sr3Ir2O7, [37] about a nickelate, [29] about AlFe2B2, [10] about magnetic helices; and [53] was opened because its title suggests a null result.

### Background references (low priority, record matches except where noted)

[1], [2], [3], [4], [5], [6], [7], [8], [11], [12], [15], [22], [26] (introductory and background citations on iridates and spin-orbit physics; [26] is also one of the supports for "static pseudospin-lattice coupling is well documented"; records match; none has a notice).

### Incomplete or placeholder citations in the text

- None of the form "[ref]" or a citation with no entry.
- SM Fig. 9's caption reads "as in Fig. ??"; the main text cites "SM Fig. S6" for a 100 K static (1 2 0) profile that SM Fig. 6 does not show.
- Reference [30] (a book) and [28] have no page or chapter given even though specific exponents are attributed to [30].

### Relevant work not cited, where a specific source can be named

- Taroni, Bramwell and Holdsworth, J. Phys.: Condens. Matter 20, 275233 (2008) (arXiv:0802.0480), the source of the 2D XY and XY-h4 exponent window (0.23 and 1/8 to 0.23) that [25] relies on; it is also the source the reader would expect for the "2D XY" exponent. Opened.
- Campostrini et al., PRB 74, 144506 (2006) (arXiv:cond-mat/0605083) and PRB 65, 144520 (2002) (arXiv:cond-mat/0110336), the standard 3D XY and 3D Heisenberg exponents. Opened.
- Dhital et al. [17] is cited only for structure, though it also reports an exponent for Sr2IrO4 (beta = 0.18 +- 0.02) that a comparison with Table I and Table II would need. Opened.
- Pelissetto and Vicari, Phys. Rep. 368, 549 (2002) (arXiv:cond-mat/0012164), for corrections to scaling when extracting exponents. Opened.
