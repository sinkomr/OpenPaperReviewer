# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns were given (standard review), so there are no `user` items.

**Techniques the paper uses:** SQUID magnetometry and Curie-Weiss analysis; relaxation-method heat capacity; four-probe AC resistivity, magnetoresistance and Hall effect with multiband Drude fitting; weak-antilocalization (HLN) fitting; angular magnetoresistance with harmonic fitting; infrared reflectivity with Kramers-Kronig analysis and Drude-Lorentz fitting; SEM-EDS and Laue diffraction; DFT (VASP, GGA, MBJGGA, +U). Ad hoc items were written for the four that carry the headline claims: multiband Hall analysis, angular magnetoresistance, infrared reflectivity and Drude analysis, and the band-structure calculations. No ad hoc items were written for magnetometry, heat capacity, EDS or Laue (they support routine claims only).

**Core-card items dropped as plainly not applicable:** C-CONTROLS item 2 (randomised allocation and blinding of subjects or ordering: not meaningful for measurements on a single crystal); C-EVIDENCE item 1 (no tier-3 claim in this paper, see Phase 2; the tier-2 claims are covered by items P-12 to P-14).

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (M, C, ρ, Hall, AMR, R(ω), calculations) available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Are the fits and analyses (Hall, HLN, AMR harmonics, Drude-Lorentz, KK) described well enough to repeat? | C-AVAILABILITY 2 | S2, S3, Eq. 2, Sec. III.D |
| P-3 | Does each headline quantity (µeff, θP, T_N, carrier densities and mobilities, ω_p, γ, band gaps, C₂, C₄) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Secs. III-IV, S2-S4 |
| P-4 | Are uncertainties carried into derived quantities (σdc from Eq. 3, carrier densities, ε∞)? | C-UNCERTAINTY 2 | Fig. 5, S3 |
| P-5 | Is the calibration of each instrument, the sample geometry (resistivity), the reflectivity reference and the mounting angle of the rotator described? | C-UNCERTAINTY 3 | Sec. II.A |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. AMR and MR above T_N and above the AFM-suppression field; a second crystal; the paramagnetic state)? | C-CONTROLS 1 | Secs. III.B-C |
| P-7 | For each headline interpretation (multiband Hall, field-induced Fermi-surface change, absence of Dirac states), is each ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | Secs. III.B, III.C, III.D, V |
| P-8 | Is every processing step described (symmetrisation, antisymmetrisation, KK extrapolations, smoothing, fit ranges, background removal)? | C-PROCESSING 1 | Sec. II.A, S2-S4 |
| P-9 | Are unprocessed data shown or available alongside the processed data for the key results (raw ρxx, ρxy before (anti)symmetrisation; raw R(ω))? | C-PROCESSING 2 | Figs. 2, 4 |
| P-10 | Do the features a claim rests on (4 T scale, C₄ sign change, 3 vs 2 bands) survive reasonable changes of fit model, fit range and field grid? | C-PROCESSING 3 | Fig. S3, S4 |
| P-11 | Are the abstract and conclusion statements each traceable to a specific result with the same scope? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-12 | Does more than one independent kind of measurement support each headline claim (multiband; 4 T field-induced change; absence of Dirac states)? | C-EVIDENCE 2 | whole paper |
| P-13 | Does any quoted or plotted value lie beyond a limit of established theory or far beyond values for related compounds (µeff against the Dy³⁺ free-ion value, Dulong-Petit, the two-band/three-band mobilities, σ1 magnitude)? | C-EVIDENCE 4 | Fig. 1, S3, Fig. 5 |
| P-14 | Do tier-2 claims (new results within an established framework) have the evidence a careful paper in the field would show? | C-EVIDENCE 1 (adapted: no tier-3 claim) | Secs. III-V |
| P-15 | Does each quantity have one value wherever it appears (T_N, T_m, field scales, resistivity maximum, plasma frequencies, µeff)? | C-CONSISTENCY 1 | text, captions, supplement |
| P-16 | Can derived numbers be recomputed from the inputs given (µeff from Fig. 1b, σdc from ω_p and γ, σxx(0) and σxy from the Hall parameters)? | C-CONSISTENCY 2 | Figs. 1b, 5, S3 |
| P-17 | Does each figure show what the text says (axes, labels, geometry, panel names, sign changes)? | C-CONSISTENCY 3 | Figs. 3, S4, S5, S6 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2b/c, 3, S4, S5 |
| P-19 | Is the number of independent samples stated, with what counts as one sample (crystals, contact sets, rotator runs)? | C-STATISTICS 1 | Sec. II.A, all transport |
| P-20 | Are conclusions based on effect sizes with uncertainties (C₂, C₄ values; fitted parameters) and not on visual features alone? | C-STATISTICS 2 | Fig. S4, S3 |
| P-21 | Were choices that affect the result (fit model, which fields and temperatures to show, 2 vs 3 bands) fixed in advance or disclosed? | C-STATISTICS 3 | S3, S4 |
| P-22 | Is the scatter in the data what the measurement should give (smooth curves, number of points in Hall and AMR fits, 4-point HLN fits)? | C-STATISTICS 4 | Figs. S2, S3 |

### Ad hoc items (technique-specific)

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-23 | Do the multiband parameters fitted to σxy also reproduce σxx(0)/ρxx(0) and the measured MR, as in a consistent two-carrier treatment? | ad hoc; benchmark C-005 (Liu et al. 2017, opened) and the semiclassical expression the paper gives (S, Eq. 2) | Sec. III.B, S3 |
| P-24 | Is a magnetisation-dependent Hall contribution (anomalous or topological Hall) excluded before nonlinearity is assigned to multiple carriers, given the metamagnetic transition and the large moment? | ad hoc; benchmark refs. 21 and 25 of the paper (abstracts opened, C-001, C-002), which report anomalous Hall effects in DyPtBi that persist above T_N | Fig. 2d, S3 |
| P-25 | Are the number of fit parameters, goodness of fit and parameter uncertainties given, and is the choice of 2 vs 3 bands justified by more than a failed 2-band fit? | ad hoc; benchmark JCGM 100:2008 (unverified judgement: not opened) | S3 |
| P-26 | For the HLN analysis: is the formula appropriate for a bulk sample (units and meaning of α), is the sign of the correction that of weak antilocalization, and is the field range below any magnetic transition? | ad hoc; benchmark HLN 1980 (record only, unverified judgement) | Sec. III.B, S2 |
| P-27 | Is the alignment of the crystal on the rotator and any misalignment (wobble, offset angle) quantified, and are the geometry labels of Fig. 3, S4, S5 consistent? | ad hoc; no outside benchmark needed (logic) | Sec. III.C |
| P-28 | Do the harmonic fits include enough terms for the data (C₆, C₈), report uncertainties on C₂ and C₄, and distinguish a change of phase from a change of sign? | ad hoc; no outside benchmark needed (logic) | Eq. 2, S4 |
| P-29 | Is the AMR/MR change near 4 T compared with the field at which the AFM state is suppressed (heat capacity, M(B)), and with temperatures above T_N, and with the cubic crystal-field anisotropy of Dy³⁺, before it is assigned to a band-structure change? | ad hoc; no outside benchmark needed (logic) | Secs. III.C, V |
| P-30 | Is the lowest measured frequency low enough relative to ω_p^scr and γ, and are the low-frequency KK extrapolation and its sensitivity stated? | ad hoc; benchmark C-003 (Hütt et al. 2018, opened: R to 20 cm⁻¹, Lorentzian low-frequency extrapolation) | Sec. II.A, Fig. 4 |
| P-31 | Are the Drude-Lorentz parameters (table), their uncertainties and the Drude/L1 trade-off given, and is the screened plasma frequency taken from the loss function with damping accounted for? | ad hoc; benchmark C-003 and C-004 (Xu et al. 2016, opened) | Figs. 4b, 5 |
| P-32 | Does the null result for linear-in-frequency σ1 take account of the Drude background, the lowest accessible frequency and the Fermi-level position (Pauli blocking at 2µ)? | ad hoc; benchmark C-003 (opened) and C-007 (Tabert and Carbotte 2016, opened) | Sec. III.D |
| P-33 | Is the ω_p² ∝ T² argument applied within its range of validity (Fermi level at or near the node), with E_F and v_F estimated for this sample? | ad hoc; benchmark C-006 (Ashby and Carbotte 2014, opened, Eq. 22) | Sec. III.D |
| P-34 | Are the band-structure results shown at the experimental lattice parameter, and is their sensitivity to functional and lattice parameter treated as a limit on conclusions about band order and gap? | ad hoc; benchmark C-011 (Al-Sawai et al. 2010, abstract opened) and C-012 (Feng et al. 2010, abstract opened) | Sec. IV, Fig. 6, S7 |
| P-35 | Do the calculations model the magnetic state that is measured (AFM at 2 K, field-polarised at 4-9 T, paramagnetic at 4-300 K), and is the Dy 4f treatment stated for each run? | ad hoc; no outside benchmark needed (logic) | Sec. IV |
| P-36 | Is a calculated quantity (gap, band anisotropy) compared quantitatively with a measured one (optical gap, Hall n, AMR amplitude) before it is said to explain it? | ad hoc; no outside benchmark needed (logic) | Secs. III.C, III.D, IV |

## Part B: Reference triage

The reference list (64 entries) was checked with `scripts/verify_citations.py` on the 41 entries for which a DOI could be given (the paper prints none; DOIs were located for the journal, volume, page and year printed, and the script compared first author, year and title with the Crossref record). 38 records match; 3 could not be checked by the script (ref. 4 and ref. 63: registry rate limit; ref. 49: the DOI tried returned no record). Refs. 4 and 49 were then confirmed by title through the OpenAlex index (record exists, metadata only; ref. 49 is indexed under the 2018 online date, the paper prints PNAS 116, 1168 (2019)); ref. 63 was not checked. Where the script reported "title not found in the reference text" (refs. 22, 33, 43, 44, 50, 51, 56), the record title was compared by hand and differs from the printed title only in chemical-formula markup and capitalisation. No correction, retraction or expression-of-concern notice was returned for any checked record. Entries without a DOI (refs. 9-11, 13, 19, 20, 24, 27, 28, 30-32, 34, 38-41, 45, 47, 54, 55, 61) were not checked by the script; ref. 54 was found through OpenAlex (DOI 10.1039/d5ra04779j; metadata and abstract only). Books and the placeholder [35] are not checkable.

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 46 Hütt et al., PRL 121, 176601 (2018) | comparison and benchmark (linear σ1, plasma frequency and its temperature trend in GdPtBi); basis of the "no triple points" inference | pp. 6-7 (σ1 comparison, ω_p values), p. 8, p. 9 | matches | none returned | high |
| 16 Al-Sawai et al., PRB 82, 125208 (2010) | theoretical basis (SOC and band inversion in Sb vs Bi; "trivial band order … similarly to … LuPtSb"; functional dependence) | pp. 1-2, p. 8 | matches | none returned | high |
| 56 Liu et al., PRB 96, 235412 (2017) | theoretical basis (n(T) ∝ T³ near neutrality) | p. 8 | matches (markup only) | none returned | high |
| 57 Ashby and Carbotte, PRB 89, 245121 (2014); 58 Tabert and Carbotte, PRB 93, 085442 (2016); 59 Tabert et al., PRB 93, 085426 (2016) | theoretical basis (Drude weight ∝ T²) | p. 8 | match | none returned | high (57), medium (58, 59) |
| 51 Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020); 52 Xu et al., PRB 93, 121110(R) (2016) | "as experimentally observed" support for Drude weight ∝ T² (Cd₃As₂, TaAs) | p. 8 | match (51 markup only) | none returned | high |
| 53 Joshi et al., Heliyon 5, e01155 (2019); 54 Mansur et al., RSC Adv. 15, 38562 (2025) | sole support for "comparable optical responses … predicted for related narrow-gap half-Heusler compounds" | pp. 6-7, p. 8 | 53 matches; 54 found (OpenAlex) | none returned | high |
| 43 Dhital et al., PRB 107, 224414 (2023); 44 Malick et al., PRB 110, 165149 (2024) | sole support for "modification of Fermi surface in the AFM state … as previously discussed" | p. 5 | match (markup only) | none returned | medium (support for a tier-2 claim) |
| 62 Feng et al., PRB 82, 235121 (2010); 42 Tran and Blaha, PRL 102, 226401 (2009) | basis of method (MBJ) and of "strongly dependent on the exchange-correlation functional" | pp. 2, 8 | match | none returned | medium |
| 36 Tanner, PRB 91, 035123 (2015); 37 Kuzmenko, Rev. Sci. Instrum. 76, 083108 (2005) | basis of method (KK, RefFIT) | p. 2 | match | none returned | medium |
| 60 Rodionov and Syzranov, PRB 91, 195107 (2015) | support for "may renormalize the apparent Drude weight" | p. 8 | matches | none returned | medium |
| 6 Pavlosiuk et al., Sci. Rep. 6, 18797 (2016); 29 Dan et al., Adv. Funct. Mater. 34, 2402415 (2024) | precedent for HLN fits and for the Schottky anomaly; HoPdBi σdc trend | pp. 3, 4, 7, S2 | match | none returned | medium |
| 21 Chen et al., Adv. Funct. Mater. 32, 2107526 (2021); 25 Zhang et al., PRB 102, 094424 (2020); 33 Ueda et al., PRB 111, 035140 (2025); 64 Suzuki et al., Nat. Phys. 12, 1119 (2016) | precedent for field-induced changes (discussion) | pp. 1, 9, 10 | match | none returned | medium (21, 25 used as benchmarks in P-24) |

**Background, low priority (record matches, no notices):** refs. 1, 2, 3, 5, 7, 8, 12, 14, 15, 17, 18, 22, 23, 26, 48, 50, 64. **Background, record not checked by the script:** refs. 4 and 49 (found by title, OpenAlex), 63 (not checked), 9-11, 13, 19, 20, 24, 27, 28, 30-32, 34, 38-41, 45, 47, 55, 61 (no DOI located or a book). No background reference has a record that does not match.

**Incomplete or placeholder citations in the text:** ref. 35 (Supplemental Material) reads "[URL will be inserted by publisher]"; the supplement is nevertheless included in the PDF. Ref. 16 is described as "recent findings for LuPtSb" although the record is from 2010. Several printed references have lost diacritics in the text layer (for example "Wrocaw", "Winiewski"); that is a rendering matter of this PDF, not judged. Refs. 47 and 45 (phonon modes) were not examined. In the text of Sec. III.B, "temperatures ranging from 450 K" is a typographical error for the 4-50 K range of Fig. S3.

**Relevant work not cited (specific sources):** Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. 2020, doi:10.1016/j.jallcom.2020.154467 (found through OpenAlex, record only; it concerns the isostructural Ho analogue of the compound under study, and the introduction states that antimonides have received much less attention). The paper cites no previous measurement on DyPtSb of any kind; an earlier structural report exists (Crystal structure of DyNiSb, DyPtSb and related compounds, 1974, found through OpenAlex, record only), and it would give the experimental lattice parameter that the calculations need (see P-34).

## Reading list for Phase 4 (fixed at the end of Phase 2)

High priority in Part B plus the main outside support for headline or tier-2 claims: refs. 46, 16, 56, 57, 58, 51, 52, 53, 54, 43, 44. Refs. 62, 59, 60 and the DyPtBi papers (21, 25) are used only at abstract level where cited in this review and are not given deep-dives.
