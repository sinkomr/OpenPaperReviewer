# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: broadband pump-probe (transient reflectivity and transmission) spectroscopy; spectroscopic ellipsometry with a Cody–Lorentz (CL) dielectric model; transfer-matrix (TMM) optics; an extended three-temperature model (eTTM) with 1-D diffusion; Drude–Smith (DS) free-carrier optics; thermo-optic band-gap shift. Ad hoc items were written for the five that carry a headline conclusion: pump-probe recombination analysis (P-24, P-25), eTTM (P-26, P-27), Drude–Smith (P-28), band-gap temperature coefficient (P-29), carrier diffusion (P-30). The CL/ellipsometry and TMM steps got one item (P-31). No concern was given by a user, so there are no `user` items.

### Core cards (all seven apply)

Availability (C-AVAILABILITY)
- P-1 Are the data behind the main results available, with an identifier or a stated reason? (source: C-AVAILABILITY 1; applies: p.10 Data availability)
- P-2 Is the analysis code available, or is the analysis described precisely enough to repeat (objective function, bounds, joint fits)? (C-AVAILABILITY 2; p.5–8, SM p.2–4)

Calibration and uncertainty (C-UNCERTAINTY)
- P-3 Does each headline quantity (B, C, dE_g/dT, C_S, D, L_D, CL parameters) carry an uncertainty, and is its derivation stated? (C-UNCERTAINTY 1; Tables I–II, p.8–9)
- P-4 Are uncertainties of fixed and assumed inputs (fluence, absorbed fraction, C_e, C_p, a, A, k_l, boundary conditions) carried into B, C, dE_g/dT and D(t)? (C-UNCERTAINTY 2; p.5–9, SM p.2–4)
- P-5 Is calibration described (fluence/energy meter, beam diameters, time zero, ellipsometer, film thickness)? (C-UNCERTAINTY 3; p.3–4)

Controls (C-CONTROLS)
- P-6 Is there a comparison in which the claimed effect should be absent (e.g. fits with C = 0 or B = 0, D = 0, no band-gap term)? (C-CONTROLS 1; p.6–9)
- P-7 Are steps taken against expectation (parameter choices fixed before fitting, fits to held-out fluences)? (C-CONTROLS 2; p.5–8)
- P-8 Is each ordinary alternative to the main interpretations tested by a measurement or fit, not only argued? (C-CONTROLS 3; p.6–9)

Data processing (C-PROCESSING)
- P-9 Is every step from raw ΔR/R, ΔT/T to ΔAbs and to model–data comparison described? (C-PROCESSING 1; Eq. 3, App. A p.10)
- P-10 Are raw data shown for the results that carry the headline (fluence series, sub-ps data)? (C-PROCESSING 2; p.4–8, SM)
- P-11 Do the features claimed survive reasonable changes of processing and fitting choices? (C-PROCESSING 3; p.7–9)

Evidence in proportion (C-EVIDENCE)
- P-12 Is the evidence for the tier-3 claim ("addresses long-standing uncertainties") stronger than for a routine result? (C-EVIDENCE 1; abstract, p.9)
- P-13 Does more than one independent kind of measurement support each headline claim? (C-EVIDENCE 2; whole paper)
- P-14 Is each statement in the abstract and conclusions traceable to a result, stated no more strongly? (C-EVIDENCE 3; abstract, p.9)
- P-15 Does any value lie beyond an established limit or far beyond others' values, and is it discussed (C ≈ 65× Scholz; dE_g/dT; C_e)? (C-EVIDENCE 4; Table II, p.8–9)

Internal consistency (C-CONSISTENCY)
- P-16 Are the same samples, conditions and values given everywhere (main text vs SM, abstract vs results)? (C-CONSISTENCY 1; p.2, 5–9, SM)
- P-17 Can the quoted numbers be recomputed (N*, ⟨N₀⟩, τ_c, spot areas, μ_e, the decay factors)? (C-CONSISTENCY 2; p.4–9)
- P-18 Does each figure show what the text says (Fig. 2a absorptance, Fig. 5e,f fits, Fig. 6)? (C-CONSISTENCY 3; p.4–9)
- P-19 Are panels presented as separate measurements different data? (C-CONSISTENCY 4; Figs. 3, 5, S2–S7)

Statistics (C-STATISTICS)
- P-20 Is the number of independent samples and measurements stated? (C-STATISTICS 1; p.2, 4)
- P-21 Are conclusions based on parameter sizes with uncertainties, and is fit quality quantified? (C-STATISTICS 2; Table II, p.7–8)
- P-22 Are analysis choices (which data fitted, which parameters floated, which examples shown) disclosed? (C-STATISTICS 3; p.5–8, SM p.3–4)
- P-23 Does the scatter of the data agree with the quoted uncertainties and the measurement noise? (C-STATISTICS 4; Figs. 5e,f, S3, S6)

Dropped: none.

### Ad hoc items (technique-specific)

- P-24 [pump-probe, recombination] Is the order of recombination identified from a fluence dependence spanning a wide density range (an order of magnitude or more), with the fitted model compared against single-order alternatives? Benchmark: C-001 (Esser et al. varied the pump power "by several orders of magnitude" to identify a quadratic process). Applies: p.5–6, 9, Table II.
- P-25 [pump-probe, density scale] Is the absolute carrier density N derived from a stated fluence definition and absorbed fraction with an uncertainty, given that N enters as N² and N³? Benchmark: none (standard practice; no source opened): unverified judgement. Applies: p.4, 9.
- P-26 [eTTM] Are the electron and phonon heat capacities and coupling constants appropriate to the material and carrier density, and do the resulting temperatures make physical sense? Benchmark: C-003 (the cited G_ep value is a simulation result; the abstract says the coupling constant depends on grain size and carrier concentration), C-009 (hot-carrier cooling time measured in a-Si). Applies: SM p.2, Figs. 4, 6a.
- P-27 [eTTM, thermal] Is the film/substrate thermal boundary treated consistently with the longest delay used to calibrate thermal terms? Benchmark: C-002 (in 25 nm a-Si:H films, heat is lost to the glass substrate on time scales > 10 ps). Applies: SM p.3, Fig. 5f, 6a.
- P-28 [Drude–Smith] Is the Smith parameter's time dependence fitted, physically justified and non-degenerate with N or m*? Benchmark: C-007 (c ranges −1 to 0; the DS form can arise from diffusion-limited confinement rather than backscattering). Applies: p.7, SM p.3–4.
- P-29 [thermo-optic] Is the extracted dE_g/dT compared with independent measurements and are the temperature scale (C_l, C_p, absorbed energy, heat loss) and the other thermo-optic contributions accounted for? Benchmark: C-006 (4–8×10⁻⁴ eV K⁻¹ reported for a-Si:H). Applies: p.8.
- P-30 [diffusion] Is the diffusion coefficient of an electron–hole plasma ambipolar (limited by the slower carrier), and is its effect on the profile tested against D = 0 and against a constrained alternative? Benchmark: C-011 (the abstract says the ratio of the electron to the hole drift mobility in a-Si:H was determined; its value is not in the abstract), C-008 (electron drift mobility ≈ 1 cm² V⁻¹ s⁻¹). Applies: p.6, 8–9, Fig. 6b,c.
- P-31 [ellipsometry/CL model, TMM] Are the film thicknesses, CL fit uncertainties and the identification of E_t with a mobility edge justified? Benchmark: C-012 (the CL model is a Kramers–Kronig consistent analytical expression with an Urbach tail, a near-gap and an above-gap region, fitted to ε₁, ε₂; its abstract does not say what the transition energy means, and the paper's own Eq. (1d) defines E_t as the energy where the two forms of ε₂ are joined). Applies: p.3, Table I.

Items marked unverified judgement: P-25 only.

## Part B: Reference triage

Record check: for all references with a journal DOI the record was looked up with `verify_citations.py` (Crossref) on 2026-12-19. Result of that run: 54 records match (first author, year, title) at the first pass; [55] returned HTTP 429 and matched on a second request; [56] was flagged on "first_author" only because the registry stores the given name with the surname ("Hiroshi Wada"): title, year and journal match; [63] matched on the first pass and failed with HTTP 429 on a later repeat. No notice (correction, expression of concern, retraction) was reported on any record. References without a DOI in the list, not checked: [9] (conference paper), [14] (a lookup did not return it; background), [35] (conference paper), [43] (book), [44] (SM, placeholder URL), [50] (PhD thesis), [62] (handbook).

### Priority references

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Esser et al. 1990 (and [31,32]) | comparison / benchmark for B and for the recombination mechanism | p.2, 9 | matches | none found | high |
| [24] Scholz et al. 2019 | comparison / benchmark for C; the paper's contrasting result | p.2, 9 | matches | none found | high |
| [47] Liu, Xiang, Zhou 2025 (SM[3]) | source of G_ep (a key number); thus of C_e | p.6 (via [19,23,44–58]), SM p.2 | matches | none found | high |
| [19] Atta-Fynn et al. 2017 (SM[4]), [46] Prokofiev et al. 2014 (SM[5]) | source of the optical-to-acoustic phonon lifetime τ_pl ≈ 10 ps | p.1, 6; SM p.2 | match | none found | high ([19]); medium ([46]) |
| [63] Lin et al. 2024 | sole support for "T_e remains elevated … slow decay of the optical phonon population" | p.9 | matches | none found | high |
| [36] Park & Han 1989 | comparison for dE_g/dT; basis of the thermal band-edge term | p.8 | matches | none found | high |
| [60] Cocker et al. 2017 | basis of the Drude–Smith parameter range | p.7 | matches | none found | medium |
| [59] Silver et al. 1987; [11] Le Comber & Spear 1970; [12] Wang et al. 2019 | source of μ_e > 5 and μ_d ≈ 0.1–1 cm² V⁻¹ s⁻¹ | p.6 | match | none found | medium |
| [23] White et al. 1998 | source of hot-carrier cooling time (τ_ep) | p.6, SM p.2 | matches | none found | medium |
| [25] Tanguy et al. 1988; [29] Fauchet & Hulin 1989; [22]; [31,32] | prior pump-probe analyses of a-Si:H; τ_D ∼ 0.5 fs | p.2, 5, 7 | match | none found | medium |
| [34,35,39] | diffusion lengths ≪ probe spot | p.6 | [34], [39] match; [35] not checked | none found | medium |
| [41] Ferlauto et al. 2002 | basis of the CL model | p.3 | matches | none found | medium |
| [26] Pettersson et al. 1999 | basis of the TMM field calculation | p.3 | matches | none found | low |

### Background references (low priority)

[1–10, 13–18, 20, 27–28, 30, 33, 37–38, 40, 42–43, 45, 48–58, 61–62] background, method citations or numerical inputs (densities, specific heats, thermal conductivities [48–58]); records match except as listed above ([56] name format only; [9], [14], [43], [50], [62] not checked). None carries a notice.

### Incomplete or placeholder citations

- Ref. [44] (Supplemental Material): "[URL will be inserted by publisher]" (p.10). The SM exists as the arXiv ancillary file.
- "…or photonic effects. However, these aspects have not been integrated into a unified model" (p.2): "photonic effects" has no citation.
- "Esser et al. … (6 ± 0.5) × 10⁻⁹ cm³ s⁻¹ [21, 31, 32]" (p.9) cites three papers for one number.
- Ref. [9] and [35] are conference papers cited without an identifier; [50] is a thesis.

### Relevant uncited work

None named: no specific source that a reader would expect was identified beyond those the paper already cites.
