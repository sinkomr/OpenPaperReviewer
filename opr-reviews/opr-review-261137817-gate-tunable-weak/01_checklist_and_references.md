# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run, so Part A was written in the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and method cards whose "applies when" line matches:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, Hall density and mobility, magnetoresistance.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): weak localization fits and coherence lengths.
- `references/checklists/physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): top-gate tuning of carrier density.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): hMBE film and ALD capping; properties attributed to the film.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): ILP/HLN fits, power-law fits, model preference.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film, one device per data set.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in detection, input impedance, out-of-phase signal.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements at 1.7 K; temperature dependence of L_phi.

Not selected: `condensed-matter/xrd.md` (XRD is shown only as characterization and no claim rests on it); `condensed-matter/magnetometry.md`, `spin-resonance.md` (no such measurement). Techniques used without a card: none of the headline techniques lack a card. The spin-orbit/DP inference from WL fits is covered by T-QUANTUM-TRANSPORT item 4 and T-MODEL-FITTING item 5, supplemented by ad hoc items below.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-5 available beyond "on request"? | C-AVAILABILITY 1 | Data availability |
| P-2 | Is the ILP implementation (u_j, v_j, numerics) available or described well enough to reimplement? | C-AVAILABILITY 2 | Eq. 4; Suppl. Note 2 (missing) |
| P-3 | Does each quantity have one value across text, figures and captions (L_phi, L_so, tau_so, captions of Figs. 4-5)? | C-CONSISTENCY 1 | Sec. III; Figs. 4-5 |
| P-4 | Can derived numbers be recomputed (tau_so vs L_so via Eq. 5; p from L_phi(T); sigma = e n mu)? | C-CONSISTENCY 2 | Eqs. 1, 5, 6, 8 |
| P-5 | Do the figures show what the text says (Fig. 4b axis vs caption; Fig. 5d line colour; Fig. 5 caption)? | C-CONSISTENCY 3 | Figs. 4-5 |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. in-plane field; ungated reference; bare-substrate or anneal-only control for ALD)? | C-CONTROLS 1 | Figs. 2, 4, 5 |
| P-7 | Are the ordinary alternatives to each interpretation tested by a measurement (freeze-out vs EEI Hall correction; modulation doping vs surface passivation or process-induced doping; DP vs EY; e-e vs other dephasing)? | C-CONTROLS 3 | A, B, D, E groups |
| P-8 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Headline claims |
| P-9 | Do the abstract and conclusions match the body in scope and strength? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-10 | Are all processing steps (symmetrization, zero-field reference at Ba = 0.1 T, fit windows) described and their effect shown? | C-PROCESSING 1, 3 | Sec. II; Eq. 3 |
| P-11 | Are raw (unsymmetrized) data shown or available? | C-PROCESSING 2 | Suppl. Note 1 (missing) |
| P-12 | How many independent devices underlie each result? | C-STATISTICS 1 | All groups |
| P-13 | Do uncertainties include more than fit standard errors (model choice, fit window, D)? | C-UNCERTAINTY 1, 2 | L_phi, L_so, tau, p |
| P-14 | Is the scatter of plotted points consistent with the stated error bars (e.g. L_phi(T) power law)? | C-STATISTICS 4 | Fig. 3(c), Fig. 5 |
| P-15 | Which contacts carry current and sense voltage; are the contacts ohmic at 1.7 K and under gating? | T-TRANSPORT 1 | Sec. II |
| P-16 | How was the Hall signal separated from offsets and longitudinal mixing; is raw R_xy shown? | T-TRANSPORT 3 | Sec. III; Suppl. Note 1 |
| P-17 | Is the single-carrier Hall model justified, given possible multiple subbands and quantum corrections to R_H at low T? | T-TRANSPORT 4 | Eq. 1; Fig. 2(b) |
| P-18 | Is the result independent of excitation current and frequency (heating at 100 nA, 5.777 Hz)? | T-TRANSPORT 6 | Sec. II |
| P-19 | Is the WL formula's regime shown to apply (2D vs 3D, diffusive kF l >> 1, field range below B_tr, field range covering B_phi and B_so), which parameters were free, and is the fitted prefactor reported? | T-QUANTUM-TRANSPORT 4 | Eqs. 3-5; Figs. 3, 5 |
| P-20 | Is the gate-induced density change measured (Hall or capacitance), and do they agree? | T-FIELD-EFFECT-DEVICES 5 | Fig. 5; Fig. S3 (missing) |
| P-21 | Is gate leakage shown to be small at all Vg used? | T-FIELD-EFFECT-DEVICES 4 | Fig. 5 |
| P-22 | Is gate hysteresis or bias-stress drift addressed? | T-FIELD-EFFECT-DEVICES 3 | Fig. 5 |
| P-23 | Are growth conditions complete (substrate temperature, rate) and is the thickness determination stated for the measured film? | T-THIN-FILM-GROWTH 1, 2 | Sec. II |
| P-24 | Is the change after ALD shown to come from the dielectric and not from the 200 C ALD process, precursor chemistry or surface passivation? | T-THIN-FILM-GROWTH 7 | Fig. 2 |
| P-25 | Is each fitted parameter (B_phi, B_so, A_ILP) determined by the data on its own; are correlations reported? | T-MODEL-FITTING 2 | Eqs. 3-4 |
| P-26 | Are residuals shown and goodness of fit compared quantitatively? | T-MODEL-FITTING 4 | Figs. 3(b), 5(a) |
| P-27 | When ILP is preferred over HLN, which criterion is used, and are the models' parameter counts comparable? | T-MODEL-FITTING 5 | Sec. III p. 6; Suppl. Note 2 |
| P-28 | Do results change with the fit window or reference field (0.1 T) and other fixed choices? | T-MODEL-FITTING 6 | Eq. 3 |
| P-29 | How were fit uncertainties obtained and are they rescaled? | T-MODEL-FITTING 7 | Figs. 3(c), 5(b) |
| P-30 | How many devices were made and measured; are the shown devices typical? | T-REPRODUCIBILITY 1 | All |
| P-31 | Is the spread between the Hall-bar device and the gated device related to measured properties? | T-REPRODUCIBILITY 3 | Fig. 3 vs Fig. 5 |
| P-32 | Are results compared with previous values in the same material (refs 12-14)? | T-REPRODUCIBILITY 6 | Sec. III |
| P-33 | Is the lock-in input impedance compared with the source impedance (stated 10 MOhm)? | T-LOW-NOISE 3 | Sec. III p. 5 |
| P-34 | Which lock-in output is plotted, and how large is the out-of-phase component? | T-LOW-NOISE 5 | Sec. II-III |
| P-35 | Is the sample temperature at 1.7 K known and independent of field (thermometer magnetoresistance; heating)? | T-CRYOGENICS 2, 6 | Figs. 3-5 |
| P-36 | Does the DP-vs-EY discrimination use a test whose outcome differs between them (tau_so vs tau_tr scaling; MC minimum), and is the Rashba strength extracted in a way independent of D and tau_tr? | ad hoc (benchmark: Knap et al., PRB 53, 3912 (1996), C-005) | Eq. 9; Fig. 5; Fig. S5 |
| P-37 | Is the AAK expression applied within its validity (sigma >> e^2/h) and does the observed sigma-dependence of L_phi and tau_phi match its functional form? | ad hoc (benchmark: Shi et al., 2D Mater. 3, 034003 (2016), C-003) | Eq. 8; Fig. 5(d) |
| P-38 | Is the relation between L_so and L_phi consistent with the observed sign of the low-field MC (WL vs WAL)? | ad hoc (benchmark: Niu et al., PRB 101, 205414 (2020), C-004; Knap et al. 1996, C-005) | Figs. 3, 5 |

Dropped card items that plainly do not apply: T-TRANSPORT 2 and 5 are kept within P-15 to P-18 only in part (geometry conversion is standard Hall bar; current homogeneity in a 125 x 25 um bar at mu about 40 cm^2/Vs is not a concern); T-QUANTUM-TRANSPORT 1-3, 5-7 (plateaus, AB, nonlocal, Coulomb blockade, shot noise); T-FIELD-EFFECT-DEVICES 1, 2, 6, 7, 8 (no field-effect mobility, threshold or electrolyte gating claims); T-THIN-FILM-GROWTH 3-6, 8 (no RHEED, stoichiometry, strain, interface or ALD-growth claims); T-MODEL-FITTING 1, 3, 8 are covered by P-19/P-25 or do not apply (no instrument response); T-REPRODUCIBILITY 2, 4, 5, 7; T-LOW-NOISE 1, 2, 4, 6-8; T-CRYOGENICS 1, 3, 4, 5, 7; C-CONTROLS 2 (blinding is not customary here; noted only); C-CONSISTENCY 4 (no panels presented as duplicates; checked in passing); C-STATISTICS 2, 3; C-EVIDENCE 1, 4 (no tier-3 claim; no value beyond established limits); C-UNCERTAINTY 3.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 25 references with DOIs (refs 1-14, 16-26); all 25 records match. Ref. 15 has no DOI: an OpenAlex record for "Weak localization in quantum wells with spin-orbit interaction", JETP Lett. 60 (1994) gives first page 199, against 206 as cited (English and Russian editions may paginate differently); marked not checked. Ref. 9 carries a correction (doi:10.1038/s42005-022-00868-5), opened: it corrects equation notation and typesetting, and nothing the present paper uses.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Truttmann et al., APL 115, 152103 (2019) | Source of a number (70 cm^2/Vs at 1e20 in 12 nm films) | Intro p. 3 | matches | none found | medium |
| [9] Truttmann et al., Commun. Phys. 4, 241 (2021) | One of several supports (screening raises mobility); background | Intro p. 3; Sec. III p. 5 | matches | correction (notation only) | medium |
| [13] Yue et al., APL 115, 082102 (2019) | Prior WL report in La:SSO; directly relevant to the low-T Hall density drop and p | Intro p. 3 | matches | none found | high (bears on A-04, B-07 and the novelty claim) |
| [14] Thoutam et al., ACS AMI 11, 7666 (2019) | Prior WL/gating report in La:SSO | Intro p. 3 | matches | none found | medium (novelty claim F-03) |
| [12] Wang et al., PRMaterials 1, 061601 (2017) | Prior WL report; 2D-3D crossover | Intro p. 3 | matches | none found | low |
| [17] Hikami, Larkin, Nagaoka, PTP 63, 707 (1980) | Basis of method (HLN) | Sec. III p. 6 | matches | none found | medium |
| [18] Takagi et al., IEEE TED 41, 2357 (1994) | Sole support for "surface roughness" assignment | Sec. III p. 5 | matches | none found | medium |
| [19] Chaganti et al., APL 118, 142104 (2021) | Sole support for "previous reports of dielectric-induced modulation doping" | Sec. III p. 5 | matches | none found | high (headline A-09) |
| [20] Knap et al., PRB 53, 3912 (1996) | Theoretical basis (linear ILP, Eq. 9) | Sec. III pp. 6, 8 | matches | none found | high |
| [21] Dyakonov, Perel, PLA 35, 459 (1971) | Background for DP | Sec. III p. 6 | matches | none found | low |
| [22] Takasuna et al., PRB 96, 161303 (2017) | One of several supports (ILP describes DP) | Sec. III p. 6 | matches | none found | low |
| [23] Papadopoulos et al., PRB 99, 115414 (2019) | Comparison (gate-dependent coherence, e-e) | Sec. III p. 8 | matches | none found | medium |
| [24] Niu et al., PRB 101, 205414 (2020) | Comparison and method template (AAK vs sigma, DP from tau_so vs tau_tr) | Sec. III p. 8 | matches | none found | high |
| [25] Altshuler, Aronov, Khmelnitsky, J. Phys. C 15, 7367 (1982) | Theoretical basis (AAK) | Sec. III p. 8 | matches | none found | medium (read via ref. 26, which states the AAK result) |
| [26] Shi et al., 2D Mater. 3, 034003 (2016) | Source of Eq. (8) | Sec. III p. 8 | matches | none found | high |
| [7] Koo et al., IEEE EDL 47, 1133 (2026) | Source of a number (FE mobility > 65) | Intro p. 3 | matches | none found | low |
| [8] Jung et al., AFM 36, e77854 (2026) | Source of a number (on/off > 1e11) | Intro p. 3 | matches | none found | low |

Background, low priority, records matching: [1], [2], [3], [4], [5], [10], [11], [16]. [15] not checked (no DOI; see above).

### Incomplete or placeholder citations

- None in the reference list. In the text, "New Figure 5.3" appears as a page heading above Fig. 5 (a leftover label, Q-12).
- Ref. [16] (Punnoose) is cited in the introduction together with ILP and HLN but not where the ILP closed form is used.

### Relevant work not cited

- Marinescu, D. C., Weigele, P. J., Zumbühl, D. M., Egues, J. C., "Closed-form weak localization magnetoconductivity in quantum wells with arbitrary Rashba and Dresselhaus spin-orbit interactions", Phys. Rev. Lett. 122, 156601 (2019), doi:10.1103/PhysRevLett.122.156601 (arXiv:1811.04488). It derives a closed-form WL expression built from three independent modes. A reader would expect it as the source, or a comparison, for Eq. (4), which the paper describes as a closed form with "three values of v_j" that "describe the different modes". Entered as C-009.
