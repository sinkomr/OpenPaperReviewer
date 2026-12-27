# 01 Checklist and reference triage

Mode: standard review (no user concerns). Part A and Part B were both written by the main agent: this run had no sub-agent tool (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards whose `applies_when` matches:

- T-QUANTUM-TRANSPORT, `references/checklists/physics/condensed-matter/quantum-transport.md` (conductance quantization in a QPC).
- T-TRANSPORT, `references/checklists/physics/condensed-matter/transport.md` (current–voltage characteristics, differential conductance/resistance).
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md` (three-mode CPR fits, BCS fits, adiabatic fits; claims rest on fitted τ_n and on the number of modes).
- T-CRYOGENICS-THERMOMETRY, `references/checklists/physics/methods/cryogenics-thermometry.md` (dilution-refrigerator measurements; temperature dependences of MAR and CPR).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (three devices, several cooldowns).
- T-LOW-NOISE-ELECTRONICS, `references/checklists/physics/methods/low-noise-electronics.md` (lock-in detection; nA-level switching-current differences).

Cards considered and not selected: CL-SUPERCONDUCTIVITY (`physics/condensed-matter/superconductivity.md`): the paper does not claim that a material superconducts or report a new T_c; PtSiGe superconductivity is taken from earlier work, so the card's items (zero resistance, shielding, bulk signature, phase purity) do not apply. T-FIELD-EFFECT-DEVICES: the gates define a QPC; no transistor metrics are extracted. CL-MAJORANA-MODES, T-CIRCUIT-QED: not applicable.

Techniques with no card: Josephson current–phase-relation measurement in an asymmetric SQUID; switching-current measurements and their relation to the critical current; induced-gap extraction from tunnelling and MAR spectroscopy; Shapiro steps and microwave-driven Josephson junctions. Ad hoc items AH-1 to AH-5 cover them.

### Items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–5 and S1–S10 available, and where? | C-AVAILABILITY 1 | whole paper (no availability statement) |
| P-2 | Is the analysis (CPR fits, ΔI*_SW extraction, adiabatic fits) described well enough to reimplement, or is code available? | C-AVAILABILITY 2 | Sec. II.B, II.C |
| P-3 | Do the headline quantities (τ_n, Δ*, T_c, ΔE, step height ≈ 5 nA) carry uncertainties, and how were they obtained? | C-UNCERTAINTY 1 | pp. 2–5 |
| P-4 | Are uncertainties carried into derived numbers (18 nA estimate, 55 % ratio, transmissions as lower bounds)? | C-UNCERTAINTY 2 | p. 4 |
| P-5 | How were the current scale of ΔI_SW, the flux-to-phase conversion and the microwave power at the sample calibrated? | C-UNCERTAINTY 3 | Figs. 3, 5; Methods |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. SQPC depleted, reference junction alone, microwave off)? | C-CONTROLS 1 | Figs. 3, 4, 5 |
| P-7 | Were analysis choices (which gate voltages shown, number of modes, fit ranges) fixed before seeing the data or disclosed? | C-CONTROLS 2 / C-STATISTICS 3 | Fig. 3, S6–S8 |
| P-8 | For each headline interpretation, are ordinary alternatives tested by measurement: finite junction length, gate-dependent gap, loop inductance, reference-junction switching dynamics, heating, reference-junction response to the drive? | C-CONTROLS 3 | Secs. II.B, II.C |
| P-9 | No tier-3 claim was identified; is any claim stated at a strength that would make it exceptional? | C-EVIDENCE 1 | whole paper |
| P-10 | Does more than one independent measurement support each headline claim (e.g. conductance vs switching current for the mode count; skewness vs amplitude for τ)? | C-EVIDENCE 2 | Figs. 1, 3 |
| P-11 | Do the abstract and conclusions match the body in scope ("establish", "direct evidence", "determined")? | C-EVIDENCE 3 | Abstract, Sec. III |
| P-12 | Does any value lie beyond an established limit (e.g. steps vs eΔ/ħ, gap vs BCS ratio)? | C-EVIDENCE 4 | p. 4 |
| P-13 | Is each processing step described: reference subtraction, averaging, half peak-to-dip amplitude, mode sorting, vertical offsets? | C-PROCESSING 1 | Figs. 3, 5 |
| P-14 | Are unprocessed data (raw SQUID I_SW before subtraction) shown for the key results? | C-PROCESSING 2 | Fig. 3 |
| P-15 | Do the steps and τ values survive reasonable changes in processing (choice of baseline gate voltage, number of modes, averaging)? | C-PROCESSING 3 | Fig. 3 |
| P-16 | Does each quantity have one value throughout (Δ*, T_c, ΔI*_SW on the third plateau, reference I_SW)? | C-CONSISTENCY 1 | Figs. 2, 3, S5, S9 |
| P-17 | Can the derived numbers (18 nA, 55 %, BCS ratio) be recomputed from the stated inputs? | C-CONSISTENCY 2 | pp. 3–4 |
| P-18 | Do the figures show what the text says (axes, units, colour-bar labels, offsets, captions naming the cooldown)? | C-CONSISTENCY 3 | Figs. 2(c), 3(e,f), 5 |
| P-19 | Do panels presented as separate measurements show different data (e.g. Fig. 4 vs Fig. S10)? | C-CONSISTENCY 4 | Figs. 4, S10 |
| P-20 | How many independent devices and cooldowns support each result, and what counts as one? | C-STATISTICS 1 / T-REPRO 1, 2 | Figs. 3, S6–S8 |
| P-21 | Is the scatter in the CPR traces and fitted τ consistent with the averaging (16–128 ramps) and the SPD width (σ ≈ 10 nA)? | C-STATISTICS 4 | Figs. 3, S9 |
| P-22 | Is series or contact resistance subtracted from the conductance before comparing plateaus with 2e²/h, and how was it determined? | T-QUANTUM-TRANSPORT 1 | Fig. 1(d), S1–S4 |
| P-23 | Which terminals carry current and sense voltage, and is V_SD the voltage across the QPC itself? | T-TRANSPORT 1 | Figs. 1, 2, 4 |
| P-24 | Do excitation levels (5 µV, 5 nA AC; ramp rates 133–373 Hz) affect the results? | T-TRANSPORT 6 / T-LOW-NOISE 6 | Methods |
| P-25 | Is the model (three short-junction channels, gate-independent scale factor) justified, and can the data resolve the number of free parameters? | T-MODEL-FITTING 1 | Fig. 3(b,d) |
| P-26 | Are τ_n and the scaling factor determined separately, or correlated (amplitude vs skewness)? | T-MODEL-FITTING 2 | Fig. 3(d) |
| P-27 | Are residuals shown, and is the fit quality judged? | T-MODEL-FITTING 4 | Figs. 3(b), 5 |
| P-28 | Which parameters were fixed or bounded (Δ, number of modes, α per trace) and how do the results change if they are varied? | T-MODEL-FITTING 6 | Figs. 3, 5 |
| P-29 | How were uncertainties of fitted parameters obtained? | T-MODEL-FITTING 7 | Figs. 2(d), 3(d) |
| P-30 | Which thermometer gives the quoted temperatures, and is it calibrated down to ~10 mK? | T-CRYO 1 | Figs. 2(c,d), 3(e,f), S9 |
| P-31 | Is the electron temperature measured or assumed equal to the mixing-chamber temperature? | T-CRYO 3 | Figs. 3(f), S9 |
| P-32 | Are lines filtered and is microwave heating of the electrons assessed? | T-CRYO 5 | Figs. 4, 5 |
| P-33 | Were the results reproduced on independently fabricated devices, and are B and C from separate fabrication runs? | T-REPRO 2 | SI S1–S3 |
| P-34 | Do results change with thermal cycling (gate shifts noted in S1)? | T-REPRO 5 | SI S1 |
| P-35 | Is the absolute current scale of ΔI_SW (oscilloscope + amplifier gain chain) calibrated? | T-LOW-NOISE 8 | Fig. 3 |
| AH-1 | Is the asymmetric-SQUID method valid here: asymmetry ratio, loop inductance, the reference junction's own CPR and switching phase? | ad hoc; benchmark: Della Rocca et al., PRL 99, 127005 (2007) [paper ref 23]; Golubov, Kupriyanov, Il'ichev, Rev. Mod. Phys. 76, 411 (2004), doi:10.1103/RevModPhys.76.411 | Sec. II.B, Fig. 3 |
| AH-2 | Is the short-junction limit (L ≪ ξ) shown to apply to a 400–500 nm QPC, given that finite length reduces I_c per mode and changes the CPR shape? | ad hoc; benchmark: Beenakker & van Houten, PRL 66, 3056 (1991) [ref 2]; Golubov et al. RMP 76, 411 (2004) | Eq. (1), Fig. 3 |
| AH-3 | Is the switching current related to the critical current (premature switching, phase diffusion), and are the consequences for amplitude and CPR shape stated? | ad hoc; benchmark: Della Rocca et al. (2007) [ref 23]; Haxell et al., PRL 130, 087002 (2023) [ref 74] | Fig. 3, S9 |
| AH-4 | For microwave-driven CPRs, is the coupling α calibrated against power (α ∝ 10^(P/20)) rather than fitted freely, and is the adiabatic condition (hf ≪ Andreev gap) checked? | ad hoc; benchmark: Bergeret et al., PRB 84, 054504 (2011) [ref 48] | Fig. 5 |
| AH-5 | In S–QPC–S tunnelling, are gap-edge peaks identified at eV = ±2Δ* and MAR features at 2Δ*/n, with the induced gap extracted accordingly? | ad hoc; benchmark: Octavio, Tinkham, Blonder, Klapwijk, PRB 27, 6739 (1983), doi:10.1103/PhysRevB.27.6739 | Fig. 2(a,b), S5(a,b) |

Card items dropped as not applicable: C-STATISTICS 2 (no significance tests are used); T-QUANTUM-TRANSPORT 2–7 (no Hall, interference, weak localization, nonlocal, Coulomb-blockade or shot-noise claims); T-TRANSPORT 2–5 (no resistivity, Hall or homogeneity claims); T-MODEL-FITTING 3, 5, 8 (no weighted fits reported, no formal model comparison, no resolution-limited widths); T-CRYOGENICS 2, 4, 6, 7 (folded into P-31 or not applicable: no magnetic field); T-REPRODUCIBILITY 3, 4, 6, 7 (no inter-laboratory comparison or sample-property correlation claimed; preparation details are given); T-LOW-NOISE 1–5, 7 (grounding, pickup, phase and harmonic detection do not carry any claim).

## Part B: Reference triage

Record checks: the DOI of every journal reference was looked up through Crossref by bibliographic query and all DOIs and arXiv identifiers were run once through `scripts/verify_citations.py` (77 identifiers: 76 match, 1 mismatch). Books and the 1964 JETP article [1], [29], [65], [79] have no identifier and were not checked.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Beenakker & van Houten, PRL 66, 3056 (1991) | theoretical basis (Eq. 1, short-junction CPR used for every τ fit) | p. 3, Eq. (1) | matches (doi:10.1103/physrevlett.66.3056) | none | high |
| [48] Bergeret et al., PRB 84, 054504 (2011) | theoretical basis of the adiabatic model of Fig. 5 | p. 6 | matches | none | high |
| [76] Carrad et al., Nano Lett. 22, 6262 (2022) | main outside support for reading Fig. 4(d,e) as photon-assisted MAR (modified Tien–Gordon) | p. 6 | matches | none | high |
| [75] Ueda et al., PRR 2, 033435 (2020) | sole support for "half-integer steps → high transparency" | p. 6 | matches | none | medium |
| [68] Bauch et al., PRB 71, 174502 (2005) | comparison: correlated quantization of supercurrent and conductance in an SQPC; also one of the reports of reduced step size | p. 4 | matches | none | medium |
| [25] Takayanagi et al., PRL 75, 3533 (1995) | comparison (reduced steps) | p. 4 | matches | none | medium |
| [27] Irie et al., PRB 89, 165415 (2014) | comparison (reduced steps) | p. 4 | matches | none | medium |
| [31] Hendrickx et al., PRB 99, 075435 (2019) | comparison (Ge supercurrent discretization) | p. 4 | matches | none | medium |
| [69], [70] Abay 2013; Mikheev 2023 | comparison (reduced steps) | p. 4 | match | none | medium |
| [26] Takayanagi & Akazaki, PRB 52, R8633 (1995) | cited for nonlinear τ dependence | p. 4 | matches | none | low (the dependence follows from Eq. 1 directly) |
| [29] Beenakker & van Houten (1992) book chapter | thermal suppression of supercurrent | p. 4 | not checked (no identifier) | — | medium |
| [33] Tosato 2023; [36] Hinderling 2024 | comparison values for PtSiGe gap; [36] also fabrication procedure | p. 3, p. 7 | match ([36] title holds MathML, compared by hand: agrees) | none | medium |
| [66] van Loo 2023; [67] Kjaergaard 2016 | support for induced gap rising with density | p. 3 | match | none | medium |
| [46] Fuechsle 2009; [47] Virtanen 2010 | support for non-equilibrium ABS occupation under microwaves | p. 6 | match | none | medium |
| [49] Haxell 2023; [77] Dou 2021 | adiabatic-phase-modulation description | p. 6 | match | none | medium |
| [65] Waldram (book) | BCS interpolation formula | p. 3 | not checked (no identifier) | — | low |
| [71]–[74], [79]–[81] | switching-statistics models | p. 4, SI S4 | match ([79] book, not checked) | none | medium |
| [78] Massai 2024 | heterostructure growth | p. 7 | matches | none | low |

### Background references (low priority)

[1], [3]–[24], [28], [30], [32], [34], [35], [37]–[45], [50]–[64]: background. Records match except: [42] Scappucci et al., Nat. Rev. Mater. 6, 926 — Crossref year 2020 (online date) vs 2021 in the paper (volume 6 is the 2021 volume; a benign difference); [1] not checked (no identifier). Notices: [24] Bretheau et al., Nature 499, 312 (2013) has an erratum (doi:10.1038/nature12934); [34] Sagi et al., Nat. Commun. 15, 6400 (2024) has a correction (doi:10.1038/s41467-024-53910-1). Neither reference supports a claim this review judges, so neither notice affects the review.

### Incomplete or placeholder citations

None found. All in-text numbers [1]–[81] have entries. [38] contains a typo in its title ("Low-noisemquantum dots").

### Relevant work not cited

- The asymmetric-SQUID technique for measuring a CPR is used without a citation for the method itself; Della Rocca et al. [23] is cited only for switching models. A reader would expect the method to be attributed (e.g. [23]) and its conditions (asymmetry, inductance) discussed. No new outside source is introduced here.
- Finite-length effects in Ge junctions are discussed in [37] (cited only in the introduction). It is not used where the short-junction model is justified.
