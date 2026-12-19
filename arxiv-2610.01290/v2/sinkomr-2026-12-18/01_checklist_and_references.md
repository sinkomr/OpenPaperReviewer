# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: synchrotron powder XRD with Rietveld refinement and equation-of-state (EOS) fits in a diamond anvil cell (DAC); pressure calibration and pressure-transmitting medium (PTM); Raman spectroscopy (mode frequencies, Grüneisen parameters, linewidths); photoluminescence (PL); UV-Vis transmission and Tauc analysis; the interpretation of an isosymmetric transition. Ad hoc items were written for all of these. Dropped core item: C-CONTROLS 2 (randomization, blinding), because the work is a deterministic pressure series on one powder with no allocation of subjects; the one relevant part, analysis windows chosen after seeing the data, is covered by P-22.

### Core cards

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis described well enough to rerun it (Rietveld model, Tauc window, EOS windows, Grüneisen fits)? | C-AVAILABILITY 2 | Sec. II-III |
| P-3 | Does each headline quantity carry an uncertainty, and how was it obtained (band gaps, phase fractions, γ, B0, B', transition pressures)? | C-UNCERTAINTY 1 | Figs. 2c, 3, 9, 10; p. 8-12 |
| P-4 | Are uncertainties carried into derived quantities (γ from B0 and dω/dP; τ from FWHM; distortion index from refined coordinates)? | C-UNCERTAINTY 2 | p. 10-13 |
| P-5 | Is each calibration described (Ag EOS, ruby scale, CeO2, Raman and PL spectrometers, absorption reference)? | C-UNCERTAINTY 3 | p. 5-6 |
| P-6 | Is there a control comparison for each main result (e.g. a reference spectrum through the PTM for absorption; PL excitation conditions)? | C-CONTROLS 1 | p. 13-16 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | H3-H8 |
| P-8 | Is each processing step described (Lorentzian fits, background in Rietveld, Tauc range, conversion of transmission to absorption)? | C-PROCESSING 1 | p. 5-6, 13 |
| P-9 | Is unprocessed data shown alongside the processed data for the key results? | C-PROCESSING 2 | Figs. 8-9 |
| P-10 | Do the features that claims rest on survive reasonable changes to windows and parameters (EOS regions, Tauc range, Grüneisen window)? | C-PROCESSING 3 | Fig. 3, 9; p. 9, 12 |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | none registered as tier 3 (see close-out) |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H1-H8 |
| P-13 | Does each conclusion in the abstract and conclusions trace to a result, stated no more strongly than the result? | C-EVIDENCE 3 | abstract, p. 17-18 |
| P-14 | Does any plotted or quoted value lie beyond an established limit or typical range (ΔV/V ≈ 9-10% at the transition; dEg/dP ≈ +0.2 eV/GPa; B' = 2.0)? | C-EVIDENCE 4 | Fig. 3, 9 |
| P-15 | Are the same values and conditions stated everywhere (coexistence window 1.0-4.4 vs 1.0-5.2 GPa; transition pressures 20.8/21-23/23.1/17/22 GPa; samples)? | C-CONSISTENCY 1 | abstract, text, Table III, captions |
| P-16 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | γ values, Stokes shift, volume change |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | all figures |
| P-18 | Where figures show separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 8-10, 5-7 |
| P-19 | Is the number of independent samples/loadings per technique stated? | C-STATISTICS 1 | p. 5-6 |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | B', γ, band-gap changes |
| P-21 | Are choices that affect results (windows, regions, which modes) fixed in advance or disclosed? | C-STATISTICS 3 | p. 9, 12 |
| P-22 | Is the scatter consistent with the stated measurement (band-gap and volume scatter; phase fractions)? | C-STATISTICS 4 | Figs. 2c, 3, 9 |

(P-21 doubles as the post-hoc-analysis item that replaces the dropped C-CONTROLS 2.)

### Ad hoc items (benchmark sources are verified in Phase 7)

| Item | Technique | Question | Benchmark |
|---|---|---|---|
| P-23 | Powder XRD / symmetry | Does the paper show data that discriminate C2 from C2/m (and other candidate models) at 5.2 GPa, given that a powder pattern cannot reveal inversion symmetry directly? What distinguishes the refined C2 positions from a pseudo-C2/m structure? | unverified judgement (standard crystallographic practice) |
| P-24 | EOS fits | Are the EOS regions, fixed B' and V0 values justified and compared with a normalized-stress/Eulerian-strain analysis; are uncertainties realistic for the number of points per region? | Angel 2000 (X3) |
| P-25 | Pressure medium | Is the claimed hydrostaticity consistent with the hydrostatic limit of 4:1 methanol-ethanol over the pressure range studied? | Klotz et al. 2009 (X2) |
| P-26 | Pressure scale | Are the ruby and Ag scales referenced, and are pressures comparable between the XRD, Raman, PL and absorption runs? | Mao et al. 1986 (X4) |
| P-27 | Raman | For γ and lifetimes: is the B0 and w0 specified, the mode tracking through the transition justified, the instrument width removed and uncertainties given? | unverified judgement (standard practice) |
| P-28 | Absorption / Tauc | Is a reference spectrum used to form transmittance, is the thickness known, is the fit window stated, and is the direct vs indirect choice tested? | Makuła et al. 2018 (X5); the paper's own [51], [52] |
| P-29 | PL | Are effects of changing sample absorption, excitation penetration, reabsorption and reference lines separated from an intrinsic change in radiative efficiency? | unverified judgement (standard practice) |
| P-30 | Isosymmetric transition | Does the evidence match what an isosymmetric (type-0) transition or a crossover implies: a first-order discontinuity, or a minimum in a second derivative of the free energy with an order parameter? | Christy 1995 (X1) |

## Part B: Reference triage

Record check by `verify_citations.py` on every reference with an identifier I could find (the paper prints no DOIs; I located DOIs by title search in Crossref): 19 records match; two "mismatches" ([24], X5) are accent folding of the first author's surname (Mocała, Makuła) and are not real. No correction, retraction or expression of concern was found on any record checked. References without a found identifier are marked not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Tang et al., Sci. Rep. 6 (2016), MgV2O6 under pressure | basis of the MgV2O6 comparison (H8); source for the Mg coordination change and transition pressures | p. 4, 15-16 | matches (doi:10.1038/srep38566) | none found | high |
| [31] Jin et al., Inorg. Chem. 61, 17623 (2022) | source of Raman assignments, indirect gap, O-2p/V-3d band edges, PL defect origin | p. 11, 13-15 | matches | none found | high |
| [30] Yu et al., RSC Adv. 2015 | source of starting atomic positions (Table I), indirect gap 2.52 eV, PL | p. 4, 7, 13 | matches (doi:10.1039/c5ra10465c); the paper's entry gives no journal | none found | high |
| [39] Ghosh et al., Electron. Struct. 3 (2021) | cited with [40] for "isostructural phase transition" near 21-23 GPa | p. 9 | matches | none found | high |
| [40] Clarke et al., J. Phys. Chem. B 124 (2020) | same | p. 9 | matches | none found | high |
| [26] Tang et al., J. Phys. Chem. C 118 (2014), ZnV2O6 | ionic-radius correlation | p. 4 | matches (doi:10.1021/jp411283m) | none found | medium |
| [53] Zhao et al., Appl. Phys. Lett. 124 (2024), LiVO3 | analogy for gap change at coordination change | p. 15 | matches | none found | medium |
| [52] Garg et al., J. Phys. Chem. Lett. 14 (2023) | cited for Urbach-tail explanation of gap differences | p. 14 | matches | none found | medium |
| [51] Zhong et al., J. Phys. Chem. Lett. 14 (2023) | Tauc method | p. 13 | matches | none found | medium |
| [38] Ahmad and Alkammash, JAAUBAS 12 (2012) | cited for the Birch-Murnaghan EOS | p. 8 | matches | none found | low |
| [37] Islam et al., J. Alloys Compd. 829 (2020) | ambient lattice parameters and gap range | p. 7, 13 | matches | none found | low |
| [21], [22], [23], [24], [27], [28], [29] | background on metavanadates | p. 3-4 | [21], [24], [27], [29] match; [22], [23], [28] not checked | none found | low |
| [32]-[36], [41]-[50], [54], [1]-[20] | software, background, methods literature | throughout | [54] matches; others not checked (no identifier) | none known | low |

Incomplete or odd citations: [25] is printed with the venue in the authors' style ("sci rep 6 (1): 1-9, 2016"); [30] has no journal; [33] is garbled; [34]-[36] lack journal names. No reference is given for the Ag equation of state, the ruby scale, the hydrostatic range of the 4:1 methanol-ethanol medium, or the Stokes shift value; [38] is cited as the source of the Birch-Murnaghan equation.

Relevant work not cited, with the reason a reader would expect it:
- Klotz et al., J. Phys. D 42, 075413 (2009), doi:10.1088/0022-3727/42/7/075413: the standard source for the hydrostatic limits of pressure media; the paper studies to 31 GPa in 4:1 methanol-ethanol (X2).
- Christy, Acta Cryst. B 51, 753 (1995), doi:10.1107/S0108768195001728: the phenomenology of isosymmetric transitions and crossovers, relevant to H6 (X1).
- Angel, Rev. Mineral. Geochem. 41, 35 (2000), doi:10.2138/rmg.2000.41.2: EOS fitting and the normalized-stress analysis (X3).
- Mao et al., J. Geophys. Res. 91, 4673 (1986), doi:10.1029/JB091iB05p04673: the ruby scale used (X4).
- Makuła et al., J. Phys. Chem. Lett. 9, 6814 (2018), doi:10.1021/acs.jpclett.8b02892: how Tauc analysis should be applied to UV-Vis data (X5).

Reading list for Phase 4 (high priority): [25], [31], [30], [39], [40]. Also [52] and [53] (medium) because a statement in the discussion leans on each, and the uncited X1 and X2 because the review brings them in.
