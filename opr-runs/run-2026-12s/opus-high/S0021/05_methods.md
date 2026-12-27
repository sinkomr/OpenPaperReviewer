# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** Magnetron-sputtered films of four thicknesses (p. 4); SEM cross-sections (Fig. 1); qualitative SEM-EDS maps of the 199 nm film (Fig. 2).

**What standard practice requires.** Deposition conditions; phase (XRD or Raman) and texture for each film; quantitative composition; grain size; the substrate. For SnS, texture matters because transport is strongly anisotropic [C-003].

**Assessment.** Gap. The thickness measurement is sound and clearly shown. Phase, stoichiometry, texture, grain size and substrate are not given, and every bulk comparison and the MFP argument presuppose orthorhombic SnS (A-03). Grain size is also the obvious alternative variable behind the κ and S trends with thickness (D-04, B-06).

**Claims affected.** A-03, B-03, B-06, D-04, D-13, E-01, E-06.

**What would close it.** XRD (phase, texture, Scherrer or TEM grain size) and quantitative composition for each film; deposition parameters; substrate identity.

## Topic 2: Seebeck and electrical conductivity of films (ZEM-3)

**What the paper does.** ZEM-3 static-DC Seebeck and DC four-probe resistivity, 300–600 K, He atmosphere (p. 5). No sample geometry, substrate or uncertainty.

**What standard practice requires.** For a film on a substrate: an insulating substrate or a measured substrate contribution, the contact geometry and the thickness used for σ, an uncertainty (often from repeat runs or heating and cooling), and a check of stability at the highest temperature. No source on this practice was opened (P-29, unverified judgement).

**Assessment.** Gap. The measured σ of ~3 × 10⁴ S/m excludes an Al transducer on the films during the ZEM-3 runs (it would raise the apparent σ by about three orders of magnitude), so S and σ were measured on uncoated films or before the Al was deposited, and the paper does not say whether S, σ and κ come from the same films. The thickness-independent σ also argues against a substantial substrate shunt (A-05). The internal arithmetic is sound: PF recomputed from Figs. 3–4 matches Fig. 5 within the reading uncertainty (C-05).

**Claims affected.** A-05, D-13, and every PF and ZT value.

**What would close it.** Substrate, geometry and mounting; uncertainty from repeat or heating/cooling runs; statement of which films (with or without Al) were measured.

## Topic 3: Thermal conductivity (TDTR)

**What the paper does.** TDTR ratio data and fits for every film at 300–600 K (Fig. 6); κ with ±10 % error bars (Fig. 7); an error-propagation formula without numbers (Eq. 3).

**What standard practice requires.** Model inputs (Al thickness and conductivity, SnS heat capacity, interface conductances, substrate), modulation frequency, spot size, fitted parameters, and a sensitivity analysis; comparison of penetration depth with film thickness [C-005].

**Assessment.** Gap, with one sound element: the paper shows the raw ratio signals with the fits for every film and temperature, which few papers do. But no inputs or sensitivities are reported, so the ±10 % error bars cannot be traced (A-04). In Fig. 6(a) and (c) the 300, 400 and 500 K signals nearly overlap while the extracted κ changes by 30–43 % (A-06). With d_p ≈ 160–500 nm at 3–10 MHz (my estimate), the 82 and 199 nm results also depend on the unstated substrate and interface. TDTR gives cross-plane κ [C-005].

**Claims affected.** A-04, A-06, D-02, D-03, D-09, D-13, and every ZT value.

**What would close it.** The parameter table and sensitivity plot for each film and temperature; a second modulation frequency or spot size; the numbers in Eq. (3).

## Topic 4: Consistency between techniques (measurement direction)

**What the paper does.** Combines in-plane S and σ (ZEM-3) with cross-plane κ (TDTR) in ZT (p. 13).

**What standard practice requires.** For an anisotropic material, all three along the same direction, or evidence that the material is isotropic. SnS cross-plane κ_L is 40–60 % below in-plane; hole masses differ by a factor of ~4–6 between a and b/c [C-003].

**Assessment.** Gap. The reported ZT is a mixed-direction product (D-13). Sensitivity: ZT_in-plane = ZT_reported × κ_cross/κ_in-plane. For κ_in-plane/κ_cross = 1, 1.5 and 2.5, the 616 nm value at 550 K would be 1.01, 0.67 and 0.40 (my calculation). The direction of the He et al. crystal data is not stated either. Columnar grains (Fig. 1c–d) add a further, morphology-driven anisotropy.

**Claims affected.** D-11, D-12, D-13, E-01, E-02, E-03.

**What would close it.** In-plane κ of each film (beam-offset TDTR, 3ω or suspended-film methods) on the same films as S and σ; XRD texture.

## Topic 5: Choice of bulk benchmark

**What the paper does.** Uses one dataset, He et al. [32], called "undoped bulk SnS" (p. 6), as the bulk reference in Figs. 3–5, 7, 8.

**What standard practice requires.** A reference of known doping, measured in the same direction, ideally made by the same group with the same instruments (P-6, P-22).

**Assessment.** Gap. The source's abstract describes hole-doped SnS crystals with PF ~30 μW cm⁻¹ K⁻² at 300 K, matching the plotted 31 [C-001]. Against this doped crystal the films have a 2–3.5× lower hole concentration on a single-band reading (≈ 3.5× for 616 nm, ≈ 1.9× for 82 nm; B-02, C-02), which alone accounts for their higher S and lower σ. Against other bulk SnS κ data (polycrystalline ≈ 1.25, single crystal in-plane ≈ 1.7 W m⁻¹ K⁻¹ at ~300 K [C-003]) the films' κ is higher, not lower (D-02).

**Claims affected.** B-02, C-01, C-02, C-08, D-02, D-07, D-11, E-01, E-03.

**What would close it.** Identify the He et al. sample and direction; add an undoped bulk SnS reference, or a thick film made the same way.

## Topic 6: Carrier concentration and the interpretation framework

**What the paper does.** Interprets S, σ and their trends through energy filtering, quantum confinement, defect-induced carriers and grain-boundary mobility (p. 6–9), using the degenerate Pisarenko formula (Eq. 4).

**What standard practice requires.** Hall p and μ for each film, so that S can be placed on a Pisarenko plot and changes in σ split into n and μ (P-27); a comparison of confinement length with the de Broglie wavelength (P-28) [C-004].

**Assessment.** Gap, and the most consequential one for the headline. No carrier data exist, so none of the proposed mechanisms is tested, and the ordinary single-band reading of the paper's own S and σ (my derivation in `group_B.md`) explains the film–crystal differences without them (B-02, B-03, C-02, B-07). Eq. (4) is the degenerate formula; at S = 266–406 μV/K the films are nondegenerate. The confinement length scale is 3.7–9.4 nm against film thicknesses of 82–813 nm (B-04).

**Claims affected.** B-02, B-03, B-04, B-06, B-07, C-02, C-09, E-04, E-05.

**What would close it.** Temperature-dependent Hall measurements on each film.

## Topic 7: Uncertainty, replication and statistics

**What the paper does.** Error bars only on κ (Fig. 7); one film per thickness; one run per measurement implied.

**What standard practice requires.** Uncertainties on S, σ, PF and ZT, propagated (P-3, P-4); more than one film per condition, or repeat runs (P-20).

**Assessment.** Gap. With κ ±10 % and an assumed ±5 % each on S and σ, ZT carries about ±15 % (my calculation, D-11). Several conclusions turn on differences of that size: the 82 nm film vs the crystal (2–16 %, E-03), the 199 nm PF vs the crystal (C-08), and the single-point ZT maximum of 1.01 at 550 K (D-11). The scatter in the data looks consistent with measurement noise; nothing suggests over-smooth curves (P-23).

**Claims affected.** C-08, D-11, D-12, E-02, E-03.

**What would close it.** Uncertainties from repeat measurements and a second film of at least one thickness.

## Topic 8: Data availability

**What the paper does.** No statement.

**What standard practice requires.** Data behind Figs. 3–8 in a repository or table (P-1).

**Assessment.** Gap. Values had to be read off the plots (±1–3 % reading uncertainty here), which limits recomputation; no table of S, σ, κ, PF, ZT is given.

**Claims affected.** All quantity claims, mildly.

**What would close it.** A table or data file of every plotted point.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 4 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; A-05, B-05, D-11 |
| P-4 | Uncertainty propagated to PF, ZT | departs | Topic 7; D-11 |
| P-5 | Instrument calibration described | departs | Topics 2, 3; A-04, A-05 |
| P-6 | Control comparison | departs | Topic 5; E-01 |
| P-7 | Protection against expectation | not enough detail to tell | not stated in Sec. 2 |
| P-8 | Alternatives tested by measurement | departs | Topic 6; B-03, B-04, C-02, D-04 |
| P-9 | Processing steps described | departs | Topic 3; A-06 |
| P-10 | Unprocessed data shown | complies | Topic 3 (TDTR raw ratio, Fig. 6); ZEM-3 raw not shown |
| P-11 | Robustness to processing choices | departs | Topic 3; A-06 |
| P-12 | Evidence for tier-3 claims | departs | B-04, D-11, E-03, E-04 |
| P-13 | Independent lines of evidence | departs | E-01, E-03 |
| P-14 | Conclusions matched to results | departs | E-01, E-07, E-08, B-07 |
| P-15 | Values beyond established limits | departs | D-02 (film κ above other bulk SnS values); D-11 |
| P-16 | Same samples and values throughout | departs | C-06 ("800 nm"); C-04 complies |
| P-17 | Recomputable numbers | complies | C-05, D-01, D-11, D-13 |
| P-18 | Figures show what text says | departs | B-08, D-08 |
| P-19 | Separate measurements show different data | complies | Fig. 6 panels and Fig. 3–8 curves show independent noise |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes against uncertainty | departs | Topic 7; C-08, E-03 |
| P-22 | Analysis choices disclosed | departs | Topic 5 |
| P-23 | Scatter consistent with noise | complies | Topic 7 |
| P-24 | TDTR sensitivity and inputs reported | departs | Topic 3; A-04, A-06 |
| P-25 | Penetration depth vs thickness | departs | Topic 3; A-04 |
| P-26 | Same direction for S, σ, κ | departs | Topic 4; D-13 |
| P-27 | Carrier concentration measured | departs | Topic 6 |
| P-28 | Confinement length vs de Broglie wavelength | departs | Topic 6; B-04, E-04 |
| P-29 | Phase, stoichiometry, substrate (unverified judgement) | departs | Topics 1, 2; A-03, A-05 |

## Effect on verdicts

No verdict changed.
