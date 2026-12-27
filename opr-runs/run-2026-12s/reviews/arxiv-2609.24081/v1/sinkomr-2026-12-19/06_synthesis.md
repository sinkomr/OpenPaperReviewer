# Review of "Enhanced thermal conductivity of (010) (AlxGa1-x)2O3 epitaxial films utilizing indium-catalyzed molecular beam epitaxy"

| | |
|---|---|
| Paper | arXiv:2609.24081, version v1 (submitted 21 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page fetched 2026-12-19: no correction, retraction, journal reference or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: 14 of 17 outside sources were opened to at least the abstract (one in full text); the content of three (C-002, C-003, C-004) could not be reached, and statements that rest on them are marked unverified below.

## 1. Summary

The paper reports time-domain thermoreflectance (TDTR) measurements of the cross-plane thermal conductivity κ of four indium-catalysed MBE (010) (AlxGa1-x)2O3 films (x = 0.011, 0.035, 0.137, 0.206; 82-130 nm) on Fe-doped β-Ga2O3, and of the Al/film thermal boundary conductance G, with XRD characterisation and two simple models (a Debye-Callaway virtual-crystal model for κ, a diffuse mismatch model for G). The measurements hold up where the paper's own bounds allow it: κ is resolved at x = 0.137 (≈ 11, 8 to 14 W m⁻¹ K⁻¹) and x = 0.206 (≈ 6.5, 4.7 to 8.2), is 1.8 to 3 times the one earlier (010) value (3.1-3.6 at x = 0.18), and is lower there than at x ≤ 0.035; G falls from about 57 to 27 MW m⁻² K⁻¹ across the series; and the films are coherent and single-phase to XRD sensitivity. What does not hold as written is the causal and mechanistic reading: that indium catalysis suppresses dislocations and eliminates phase separation and is the cause of the higher κ; that κ is limited by alloy scattering "without observable adverse scattering by additional defects" and that a VCA model validates mass-difference scattering; and that G falls because of acoustic-mode stiffening. These rest on XRD alone, one film per composition and no In-free or thickness control, and in the VCA case on a scatterer-volume choice that the cited source describes as an over-prediction. The single most important reason is that no measurement beyond XRD tests the defect and mechanism statements that the headline claims depend on.

**In plain language.** The authors grew thin films of an aluminium-gallium oxide and measured how well they conduct heat. They found that these films conduct heat better than a previous report, and that heat conduction drops as more aluminium is added, which is expected. They credit a growth trick using indium, and say the films have no other flaws, but they never made comparison films without the trick or looked at the crystal defects directly, so that explanation is a plausible guess, not a result. The numbers themselves are useful, but two of the four films could only be given a lower limit.

## 2. What the paper establishes

- **Growth and structure** (A-01, A-02, A-05): the growth method is fully specified (S1); film thicknesses and growth rates agree with the growth times; no γ-phase peak appears in the survey scans, at a detection limit the paper does not state. Narrower forms of A-03, A-06, A-07, A-09 and A-13 stand: Al content by the standard XRD method, narrow rocking curves (71-350″), coherence of the x = 0.206 film from one reciprocal space map.
- **Thermal conductivity** (B-01 to B-03, B-06, B-08, and the narrower forms of B-04, B-07): the substrate value (22 ± 2) is consistent with literature for doped crystals; the assumptions on heat capacity and film/substrate conductance have negligible sensitivity in the paper's plots; the loss of sensitivity at low x is real (a resistance estimate in this review agrees: the film is 9% of the stack at x = 0.011 and 17-19% at x = 0.137 and 0.206); κ at x = 0.206 is lower than at x ≤ 0.035.
- **Comparison with earlier work** (narrower forms of D-02, D-03, D-07): at x ≈ 0.2 κ is about 1.8 times (1.3-2.3) the single earlier (010) value; the values are higher than the three cited earlier reports.
- **Interface conductance** (E-01): G falls monotonically with x, with a well-constrained fit (G varies by about ± 5% in the Monte Carlo).
- **Model** (C-01, and the narrower form of C-04): the VCA is fully specified and reproducible; the strong fall of κ with x (to 45% and 27% of the x = 0 value) is of the size that point-defect scattering of the printed strength gives.
- **Methods done well:** sensitivity plots for both compositions; honest one-sided bounds where the upper limit is unbounded; the Monte Carlo allows for asymmetric distributions; full equations and fitted parameters for the model; a control measurement on the substrate.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The attribution of higher κ to indium-catalysed growth, and the statements about suppressed dislocations and eliminated phase separation, are untested (A-09, A-10, A-11, A-13, D-05)

All four films were grown with indium; no In-free film, no film at another growth temperature and no defect measurement is presented. The evidence is XRD: single-phase to a detection limit that is not stated and differs between samples (Fig. S1), narrow rocking curves, and one reciprocal space map. These establish coherent, laterally uniform films; they do not give a dislocation density or exclude small γ inclusions (the defects of ref [26] were found by atomic-resolution STEM, C-010). The comparison used for the role of In is with In-free growth at 600 °C and x ≈ 0.18 (C-005), 100-150 °C cooler than this work (700-750 °C, S1), and ref [26] reports γ-phase formation correlating with growth temperature, so temperature is an ordinary alternative. Words such as "eliminates", "suppress" and "dramatically improving" (pp. 1, 3, 10) have no measured reference; the paper's one In-free comparison is with the literature (p. 4, [34]), by whose abstract XRD quality at x ≈ 0.18 and 600 °C was poor, so the narrower statement that these films are better by XRD than those stands (A-13). The indium-related statements that rest on ref [32] (no In in the film) are unverified: only its record was confirmed (C-004). What does stand: films grown with In at 700-750 °C are single-phase by XRD to x = 0.206 and have κ above one earlier report. Would resolve it: cross-sectional TEM of the x = 0.137 and 0.206 films; a film grown without In or at another temperature at one composition; SIMS for In.

#### I-2: The "2X" improvement is a comparison with one earlier film that differs in composition, thickness and technique (D-02)

The earlier (010) data point is a single film at x = 0.18, 330 nm, by FDTR; its abstract gives 3.1-3.6 W m⁻¹ K⁻¹ and the paper plots 3.6 (C-001). From Fig. 4a (± 0.3) the ratios are 1.8 (1.3-2.3, using the 95% bounds) at x = 0.206 and 3.1 (2.2-3.9) at x = 0.137; a composition-matched value is not available at x = 0.137. Technique and thickness differ, and the TDTR films give κ with a 17-19% share of the stack resistance (B-04). The claim that "this growth process improved" κ is the causal claim of I-1. Would resolve it: the same TDTR set-up on an In-free film or on a film from the earlier work.

#### I-3: The VCA does not validate mass-difference scattering, and "no additional defects" is not shown (C-02, C-04, D-01)

The model (Eqs. 1-4) was reproduced here (23.7 and 8.4 W m⁻¹ K⁻¹ at x = 0 and 0.206, against about 24.5 and 8.5 read from Fig. 4b). Its alloy term combines a cation-only mass-variance Γ with the primitive-cell volume (104.4 Å3, ten atoms) as scatterer volume. The cited source (C-006, Sec. 2.3) states that the scatterer volume must go with the Γ definition and that using V_uc with a per-atom Γ over-predicts the κ reduction in proportion to the number of atoms. With the unit-cell Γ and V_uc (about 7.8 times weaker), the model gives 14.9 and 13.2 at x = 0.137 and 0.206, against measured nominal 11 (8 to 14) and 6.5 (4.7 to 8.2); with a per-cation volume it gives 13.7 and 12.0. The agreement the paper reports therefore depends on a pairing the source calls inconsistent, or on strain and force-constant scattering that the model does not include; either way the data cannot separate mass disorder from other scattering that grows with x (including extended defects, size effects with the thinnest film at the highest x, and a fit bias), and the sound-speed inputs, which are stiffened by 51% and 83% between x = 0 and 0.2, could not be checked against their cited source (C-03; the abstract of C-007 gives no values). The abstract's tier-3 statement that κ is "limited by alloy scattering without observable adverse scattering by additional defects" rests on XRD, which is a weak probe of point defects and small inclusions, and on this model. What stands: κ falls by the amount that strong alloy-type point-defect scattering gives. Would resolve it: a VCA with Γ and V in one formalism, strain and force-constant terms and a verified velocity table; TEM; a thickness series at one composition.

#### I-4: The DMM mechanism for the fall of G is not isolated from interface variability (E-02, E-05)

G falls from 57 to 27 MW m⁻² K⁻¹ across x = 0.011-0.206 (Fig. 5, read at 300 dpi) and a DMM with transverse-mode stiffening falls by a similar fraction (44% against 52%), but lies 18-40% above the data. Between the Al/Ga2O3 control (x = 0, 78; a bulk crystal, not an MBE film) and the x = 0.011 film (57) G falls by 27% where the DMM falls by about 4% and a 1.1% change in Al cannot alter the phonon spectra; the step is a sample-type or interface-preparation effect of the same order as the composition effect attributed to stiffening, although the four films themselves fall smoothly with x (57, 49, 39, 27). There are no repeat samples; G and κ are fitted together from one frequency; the stiffening inputs are unverified (C-007); and the argument that optical modes cannot change the trend is the assumption that ref [48] (C-009) tests for magnitudes. The abstract says "posit" and the Fig. 5 caption "suggest" but the conclusion says "found ... due to" (E-05, Major); the stronger wording is not supported. Would resolve it: repeat G at x = 0, 0.011 and 0.2, and a DMM with listed inputs run with and without stiffening.

## 4. Minor and cosmetic points

- A-03: x has no uncertainty and three-decimal precision at x = 0.011 and 0.035, where the epilayer peak is not separated from the substrate peak (Table S1).
- A-04: the absence of In in the film and the improved morphology are cited from [32], not measured (unverified).
- A-06: "(420) FWHM all < 350″" while Table S1 gives 350″; no value for x = 0.011.
- A-07, A-08: one RSM (x = 0.206) supports "pseudomorphic" for all films; the [001] strain value (0.6%) cannot come from a (420) map.
- A-12, F-02: [34] and [26] abstracts do not state "x = 0.2" or "secondary phases"; growth temperature is the variable they report.
- B-04, B-06, B-07: κ is only bounded below at x = 0.011 and 0.035, and neighbouring steps are not resolved; the abstract states "0.01 < x < 0.20" for all.
- B-05: the Monte Carlo covers three inputs; the bars are 90% two-sided intervals described as 95% bounds; film in-plane κ is assumed equal to cross-plane (Table S2).
- C-01: the fit to [39] is not shown; the model is about 12% below the source's 27 W m⁻¹ K⁻¹ at 300 K.
- C-03: the transverse velocities cannot be checked (C-007); the stiffening looks large (a recollection-based estimate, low confidence).
- D-03, D-04, D-06, D-07: ratio against [30] is 1.8 at x = 0.206 and 3.1 at x = 0.137; the γ-phase argument uses a supplement not available; flat κ in the (-201) films has an ordinary explanation in extrinsic limits; "to date" is not surveyed.
- E-03, E-04: DMM exceeds data by 18-40%; the optical-phonon argument is the assumption [48] tests.
- F-01, F-02: the content of [28] and [29] could not be reached; [29] could not be found by title; F-03: [27] is a GaAs 2DEG at 1.8-5 K; F-04: atomic masses cited to a thermoreflectance uncertainty paper [40]; F-05: "important step" is a judgement.
- Cosmetic: "Tabel S2", "leakge"; Fig. 3 caption colour names; refs 35 and 36 cited but absent from the list; ref 18 "33. Field-Effect Transistor 3, (n.d.)"; refs 14, 22, 29, 30 with "A. Et." as author and no volume or pages; the substrate κ is 22 ± 2, 21.8 and ± 1.7 in three places; the reference to the "(Al0.2Ga0.8)2O3" for the x = 0.206 film.

## 5. Concerns raised at intake

Not applicable: this was a standard review with no concerns given.

## 6. References

Opened in full: Gurunathan et al. [44] (C-006): its Sec. 2.3 contradicts the pairing the paper uses (see I-3). Abstracts read: [30] supports in part (3.1-3.6 at x = 0.18 by FDTR); [34] supports in part; [39], [33] support; [48] contradicts, for the magnitude of G, the assumption used for optical modes (see I-4); [40] supports the uncertainty method but not the atomic masses; [27] supports in part (GaAs at 1.8-5 K); [13], [38], [45], [26] could not settle the statements they were read for (no velocities, no x-threshold, no Cv value in the abstracts). Not reached: [28], [32] (records only); [29] (not found by title). An outside source (C-016: γ-Ga2O3 has κ of 1.8-2.1 W m⁻¹ K⁻¹) makes the γ-phase argument plausible; the abstract of [42] (C-017) was read for the VCA background. Refs [31], [37], [43], [46], [47] and background references [1]-[25] were not read.

## 7. Methods

TDTR: the sensitivity analysis and the honest handling of the unbounded limit are sound; one modulation frequency, no repeats and an incomplete uncertainty budget are the gaps (Topics 1, 2 in `05_methods.md`). Samples: one film per composition, with thickness, O2 flow and time varying with x at the top of the range (Topic 3). XRD: sound for coherence and tilt, not for defect density (Topic 4). The VCA is transparent and reproducible but mixes formalisms (Topic 5); the DMM inputs are not listed (Topic 6). Figures and text agree on the values that can be cross-read (Topic 7). No data or code statement (Topic 8). Checklist: 30 items closed out; 20 depart from standard practice in whole or in part, 3 lack the detail to tell.

## 8. What would settle the open questions

Smallest set for I-1 to I-3 (no Critical issue stands): (1) cross-sectional TEM of the x = 0.137 and 0.206 films, and a film at one composition grown without In or at a different temperature (I-1, I-3); (2) a thickness series at one composition (I-3); (3) the VCA with Γ and V in one formalism, strain and force-constant terms, and a verified velocity table (I-3). Then: (4) the same TDTR set-up on an In-free film or a film from the earlier work (I-2); (5) repeat samples and a second modulation frequency for κ and G, with the expanded uncertainty budget (I-4, B-05); (6) a DMM with listed inputs run with and without stiffening, and repeat G at x = 0, 0.011 and 0.2 (I-4); (7) SIMS for In (A-04); (8) RSMs for all films with an [001]-sensitive reflection (A-07, A-08); (9) lower-frequency or thicker-film TDTR to bound κ at x ≤ 0.035 (B-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-10: In-catalysed growth suppresses dislocations and phase separation, giving single-phase pseudomorphic films | established in part |
| C-04: VCA agreement shows the κ decline is driven by mass differences | established in part |
| D-01: κ limited by alloy scattering without observable adverse scattering by additional defects | established in part |
| D-02: the growth process improved κ by 2X over previous values | established in part |
| D-05: the increase in κ is attributed to In-catalysed MBE which eliminates phase separation and reduces defects | established in part |
| E-02: G falls with x, posited to be due to acoustic-mode stiffening (DMM) | established in part |
| E-05: G found to fall with x due to an acoustic phonon DOS mismatch | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (Al,Ga)2O3 thin films were grown on (010) Fe:doped 𝛽-Ga2O3 substrat… | 1 | Supported | none | High |
| A-02 | The fringes give thicknesses ranging from 82 – 130 nm (see Table S1… | 1 | Supported | none | Medium |
| A-03 | The aluminum content was obtained by the position of the XRD peak a… | 1 | Partially Supported | Minor | Medium |
| A-04 | Indium was used as a catalyst to increase growth rate at high tempe… | 2 | Partially Supported | Minor | Low |
| A-05 | Survey scans (Figure S1.) demonstrate only β-phase monoclinic peaks. | 1 | Supported | none | Medium |
| A-06 | and the FWHM are all < 350” (largest for the x = 0.206 film) indica… | 1 | Partially Supported | Cosmetic | High |
| A-07 | Vertical alignment along the in-plane Qx reciprocal lattice vector… | 1 | Partially Supported | Minor | Medium |
| A-08 | For the highest aluminum content at x = 0.206, the film is 0.7% str… | 1 | Unsupported | Minor | Medium |
| A-09 | Overall, the XRD analysis of the (AlxGa1-x)2O3 epilayers indicate h… | 2 | Partially Supported | Major | Medium |
| A-10 | leveraging indium-catalyzed growth to suppress dislocation formatio… | 2 | Partially Supported | Major | Medium |
| A-11 | The use of indium as a catalyst for growth was critical to achievin… | 2 | Unsupported | Major | Medium |
| A-12 | Previous reports of (Al0.2Ga0.8)2O3 grown by MBE without indium are… | 1 | Partially Supported | Minor | Medium |
| A-13 | Indium-catalyzed growth is used to suppress phase separation and ex… | 2 | Partially Supported | Major | Medium |
| B-01 | The cross-plane thermal conductivity of the (010) 𝛽-Ga2O3 substrate… | 1 | Supported | none | Medium |
| B-02 | A literature value of 2.9 MJ m-3 K-1 was assumed for the volumetric… | 1 | Supported | none | Medium |
| B-03 | The thermal boundary conductance (G2) of the (AlxGa1-x)2O3/𝛽-Ga2O3… | 1 | Supported | none | Medium |
| B-04 | the thermal conductivity of (010) oriented (AlxGa1-x)2O3 thin films… | 2 | Partially Supported | Minor | High |
| B-05 | Measurement uncertainties were determined using Monte Carlo simulat… | 1 | Partially Supported | Minor | Medium |
| B-06 | For x = 0.011 and 0.035, the calculated upper limit in the fit unce… | 1 | Supported | none | High |
| B-07 | For increasing Al composition (x), we observe a steady decline in (… | 2 | Partially Supported | Minor | High |
| B-08 | A reduction in -Vin/Vout magnitude is observed with increase in Al… | 1 | Supported | none | High |
| C-01 | A nonlinear least-squares fit of the data yields | 1 | Partially Supported | Minor | Medium |
| C-02 | We apply an effective scatterer volume of V = 104.425 Å | 2 | Unsupported | Major | Medium |
| C-03 | the two transverse velocities were treated as varying with the Al f… | 2 | Cannot Evaluate | Minor | Low |
| C-04 | Despite the simplicity of the model, we find reasonable agreement w… | 2 | Partially Supported | Major | Medium |
| D-01 | is limited by alloy scattering without observable adverse scatterin… | 3 | Partially Supported | Major | Medium |
| D-02 | This growth process improved the thermal conductivity of (AlxGa1-x)… | 2 | Partially Supported | Major | Medium |
| D-03 | The thermal conductivity from ref [30] is roughly two times lower t… | 2 | Partially Supported | Minor | Medium |
| D-04 | This suggests that the domains and dislocations associated with γ-p… | 2 | Partially Supported | Minor | Medium |
| D-05 | This increase in 𝜅 is attributed to indium-catalyzed MBE growth whi… | 2 | Partially Supported | Major | Medium |
| D-06 | This discrepancy likely indicates that alloy scattering dominates h… | 2 | Unsupported | Minor | Medium |
| D-07 | yields the highest thermal conductivity values reported to date for… | 2 | Partially Supported | Minor | Medium |
| E-01 | There is a monotonic decline in thermal boundary conductance as Al… | 1 | Supported | none | Medium |
| E-02 | We also show that the thermal boundary conductance across the Al/(A… | 2 | Partially Supported | Major | Medium |
| E-03 | we also note that our model achieves acceptable quantitative agreement | 1 | Partially Supported | Minor | Medium |
| E-04 | Thus, even if optical phonon modes in the (AlxGa1-x)2O3 are stiffen… | 2 | Unsupported | Minor | Medium |
| E-05 | We further examined the thermal boundary conductance across Al/(Alx… | 2 | Partially Supported | Major | Medium |
| F-01 | reported a nearly composition-independent thermal conductivity of ~… | 1 | Cannot Evaluate | Minor | Low |
| F-02 | for (010) orientation, phase separation was seen to occur above x=0… | 1 | Cannot Evaluate | Minor | Low |
| F-03 | high current densities within the sub-10 nm 2DEG channel induce loc… | 1 | Partially Supported | Minor | Medium |
| F-04 | The standard atomic masses MGa = 69.723 u and MAl = 26.9815385 u we… | 1 | Partially Supported | Cosmetic | Medium |
| F-05 | These findings are an important step towards the design, fabricatio… | 1 | Partially Supported | Minor | Medium |
| F-06 | (AlxGa1-x)2O3/𝛽-Ga2O3 transistors are an emerging candidate for hig… | 1 | Supported | none | Low |

Totals: 10 Supported, 25 Partially Supported, 5 Unsupported, 0 Contradicted, 3 Cannot Evaluate. Severity: 0 Critical, 11 Major, 20 Minor, 2 Cosmetic.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chatterjee et al., Appl. Phys. Lett. 117, 153501 (2020) | abstract | confirmed |
| C-002 | Xiao et al., Mater. Today Phys. 60, 101994 (2026) | metadata | unverified |
| C-003 | Song et al., ACS Appl. Mater. Interfaces (2021), as printed | none | unverified |
| C-004 | Vogt et al., Appl. Phys. Express 11, 115503 (2018) | metadata | unverified |
| C-005 | Kaun, Wu, Speck, J. Vac. Sci. Technol. A 33, 041508 (2015) | abstract | confirmed |
| C-006 | Gurunathan et al., Phys. Rev. Applied 13, 034011 (2020) (arXiv:1910.03654) | full_text | confirmed |
| C-007 | Sharma, Datta, Singisetti, J. Appl. Phys. 137, 195701 (2025) | abstract | confirmed |
| C-008 | Guo et al., Appl. Phys. Lett. 106, 111909 (2015) | abstract | confirmed |
| C-009 | Beechem, Duda, Hopkins, Norris, Appl. Phys. Lett. 97, 061907 (2010) | abstract | confirmed |
| C-010 | Chang et al., APL Mater. 9, 051119 (2021) | abstract | confirmed |
| C-011 | Jiang, Qian, Li, Yang, Appl. Phys. Lett. 113, 232105 (2018) | abstract | confirmed |
| C-012 | Yang, Ziade, Schmidt, Rev. Sci. Instrum. 87, 014901 (2016) | abstract | confirmed |
| C-013 | Oshima et al., Appl. Phys. Express 9, 061102 (2016) | abstract | confirmed |
| C-014 | Jain et al., Appl. Phys. Lett. 128, 022105 (2026) | abstract | confirmed |
| C-015 | Slomski et al., J. Appl. Phys. 121, 235104 (2017) | abstract | confirmed |
| C-016 | Abdullaev et al., Thermal conductivity of double polymorph Ga2O3 structures, APL Mater. 12, 081108 (2024) | abstract | confirmed |
| C-017 | Wang, Mingo, Appl. Phys. Lett. 97, 101903 (2010) | abstract | confirmed |

## Appendix C: Limits of this review

- The content of refs [28] and [32] was not reached (records only), and [29] could not be found from its printed details; statements resting on them are marked unverified (F-01, A-04, A-10, A-11).
- Most sources were read to the abstract only; one (C-006) in full. A verdict of Does not support or Contradicts rests on full text or on an abstract that settles the point (C-006, C-009).
- The supplement of ref [30] (the XRD that the paper cites for the γ-phase peak) and the erratum to ref [38] were not available.
- Values from Figs. 3-5 and S2-S4 were read from the PDF at 300 dpi (± 0.3 W m⁻¹ K⁻¹ on Fig. 4a, ± 1 MW m⁻² K⁻¹ on Fig. 5); no raw TDTR data were supplied.
- The VCA calculation is this review's re-implementation of the printed equations (Python, trapezoid integration); it reproduces the printed curve to within the reading uncertainty, but the DMM could not be reproduced (inputs not given).
- The plausibility estimate in C-03 uses recollection of elastic moduli, not an opened source (low confidence).
- Three claim texts (F-03, F-04, F-06) contain line-break hyphens or mathematical symbols that defeat a plain text match and were compared by hand; B-03 differs by a symbol only.
- The cell content used in C-02 (two formula units, 4 cations and 6 oxygen, per primitive cell) is standard crystallography checked only by a density estimate (5.96 g cm⁻³ against a recalled 5.9-6.0 g cm⁻³ for β-Ga2O3), not by an opened source.
