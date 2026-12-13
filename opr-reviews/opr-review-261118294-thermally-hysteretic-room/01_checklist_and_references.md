# Phase 1: Checklist and reference triage

No sub-agent was used for this phase (no sub-agent tool was available in this run; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

| Card | Path | Why it applies |
|---|---|---|
| T-TRANSPORT | `references/checklists/physics/condensed-matter/transport.md` | resistivity, contact resistance and transverse voltages are the data |
| T-LOW-NOISE-ELECTRONICS | `references/checklists/physics/methods/low-noise-electronics.md` | microvolt second-harmonic lock-in signals |
| T-MODEL-FITTING | `references/checklists/physics/methods/model-fitting.md` | quadratic fits and the linear scaling fit carry the mechanism claim |
| T-SAMPLE-ENVIRONMENT | `references/checklists/physics/methods/sample-environment.md` | the headline rests on hysteresis between temperature sweep directions |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | one device per current direction, both cut from one crystal |
| CL-TOPOLOGICAL-SEMIMETALS | `references/checklists/physics/condensed-matter/topological-semimetals.md` | item 6 (nonlinear Hall effect) and item 5 (scaling to separate intrinsic and extrinsic terms) |
| T-CRYSTAL-GROWTH | `references/checklists/physics/condensed-matter/crystal-growth.md` | flux-grown single crystals |
| T-XRD | `references/checklists/physics/condensed-matter/xrd.md` | XRD is used to claim orientation and "high quality" |

Considered and not selected: CL-PHASE-TRANSITIONS (the paper does not claim a new transition; it relies on the known CDW of EuTe4 and its hysteresis, which is covered under T-SAMPLE-ENVIRONMENT); CL-EXOTIC-GROUND-STATES (the polar CDW is imported from Refs. [35, 36], not claimed anew); T-THERMAL-TRANSPORT (no thermal transport is measured; Joule-heating artifacts are covered by T-TRANSPORT 6 and T-LOW-NOISE-ELECTRONICS 7).

Techniques without a card: second-harmonic (nonlinear) transport as such has no dedicated card; CL-TOPOLOGICAL-SEMIMETALS item 6 and T-LOW-NOISE-ELECTRONICS item 7 cover its standard checks, so no ad hoc items were added.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-4 and Table S1 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (chi extraction, scaling fit, responsivity, literature extraction) described well enough to repeat, including sample dimensions? | C-AVAILABILITY 2 | SI Notes 2, 9, 10 |
| P-3 | Do the headline quantities (ratio 4.7 and 4.9, responsivities, chi, xi, eta) carry uncertainties, and how were they obtained? | C-UNCERTAINTY 1 | p. 3, p. 4, Table S1 |
| P-4 | Are uncertainties of w, d, l, rho and the rho_a = rho_b assumption carried into chi and the responsivity? | C-UNCERTAINTY 2 | SI Note 2 |
| P-5 | Is there a control comparison in which the nonlinear Hall signal should be absent (e.g. a centrosymmetric reference, a symmetry-forbidden configuration, contact swapping)? | C-CONTROLS 1 | Figs. 2-3 |
| P-6 | Are the ordinary alternatives (Joule-heating thermoelectric 2w voltages, contact rectification, capacitive coupling, misalignment pickup of longitudinal signals) excluded by measurement, not argument? | C-CONTROLS 3 | p. 3, SI Notes 4, 6 |
| P-7 | Does more than one kind of measurement support the link between NLHE and the polar CDW? | C-EVIDENCE 2 | p. 3 |
| P-8 | Do the abstract and summary state conclusions no stronger than the body results? | C-EVIDENCE 3 | abstract, p. 5 |
| P-9 | Are values far beyond literature values acknowledged and checked (responsivity comparisons)? | C-EVIDENCE 4 | Fig. 4(c), Table S1 |
| P-10 | Is each processing step (quadratic fit, chi from Eq. S12/S13, scaling fit window) described, and is raw data shown? | C-PROCESSING 1-2 | Figs. 2-4, S6 |
| P-11 | Do the mechanism conclusions survive other choices of fit window for the scaling law? | C-PROCESSING 3 | Fig. 4(b), Fig. S6 |
| P-12 | Does each quantity have the same value across figures, text and SI? | C-CONSISTENCY 1 | Figs. 2-3, S1; p. 4 text |
| P-13 | Can derived numbers (ratios, responsivity, fit consequences) be recomputed from the values given? | C-CONSISTENCY 2 | p. 3, p. 4, Table S1 |
| P-14 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-15 | How many independent samples underlie each result, and what is the unit of replication? | C-STATISTICS 1; T-REPRODUCIBILITY 1-2 | SI Note 3 |
| P-16 | Is the scatter in V2w(T) and in the scaling plot consistent with stated uncertainties? (no error bars are shown) | C-STATISTICS 4 | Figs. 3, 4 |
| P-17 | Are contacts shown to be ohmic, and is the contact configuration named for each data set? | T-TRANSPORT 1 | SI Note 6 |
| P-18 | How were resistance and V2w converted to resistivity, field and chi; are dimensions measured and stated? | T-TRANSPORT 2 | SI Note 2, Fig. 1(d) |
| P-19 | What excitation frequency and current were used, and is the result shown independent of them? Is heating excluded? | T-TRANSPORT 6; T-LOW-NOISE 7 | Fig. S1, Figs. 2-3 |
| P-20 | Is pickup at 2w measured with the sample's response removed, and is the phase (X/Y) of the 2w signal reported? | T-LOW-NOISE 2, 5 | SI Note 3 |
| P-21 | Are lock-in time constant, wait time and sweep rate stated? | T-LOW-NOISE 6; T-SAMPLE-ENVIRONMENT 3 | Fig. 3 |
| P-22 | Is the full thermal history stated for each data set (which cycle, from which temperature), and are Figs. 2 and 3 from the same run? | T-SAMPLE-ENVIRONMENT 2 | Figs. 2, 3, S4 |
| P-23 | Does the hysteresis depend on sweep rate or dwell time? | T-SAMPLE-ENVIRONMENT 3 | Fig. 3 |
| P-24 | Is the functional form of the scaling law justified for this system, and are xi and eta determined independently? | T-MODEL-FITTING 1-2 | Fig. 4(b), S6 |
| P-25 | Are residuals shown, and how were fit uncertainties obtained? | T-MODEL-FITTING 4, 7 | Fig. S6, p. 4 |
| P-26 | Does the NLHE follow the current-direction dependence allowed by symmetry, and is it separated from disorder contributions? (quadratic in I, frequency-independent) | CL-TOPOLOGICAL-SEMIMETALS 6 | Figs. 2, 3, S1 |
| P-27 | Is the scaling used to separate intrinsic from extrinsic contributions applied under its assumptions? | CL-TOPOLOGICAL-SEMIMETALS 5 | p. 4 |
| P-28 | Are growth conditions reported; is composition measured; is a flux (Te) residue excluded? | T-CRYSTAL-GROWTH 1, 4, 5 | SI Note 3 |
| P-29 | Is the measured specimen a single grain, and which specimen does each data set come from? | T-CRYSTAL-GROWTH 7, 8 | Fig. 1, SI Note 3 |
| P-30 | Does the XRD pattern support "high quality" and in-plane axis determination? | T-XRD 1, 8 | Fig. 1(c) |

Dropped card items: T-TRANSPORT 3-5 (Hall offsets in field, Hall carrier density, magnetoresistance current jetting: no magnetic field data); T-LOW-NOISE 1, 3, 4, 8 kept only implicitly under P-20 (not separately listed: the paper gives no electronics detail at all, so one item records it); T-MODEL-FITTING 5, 6, 8 (no model comparison, fixed parameters or instrument response); T-SAMPLE-ENVIRONMENT 1, 4, 5 (no field, strain cell or atmosphere claim; measurements in vacuum); T-REPRODUCIBILITY 3-7 (one crystal; no ageing or round-robin claims; 6 is folded into P-9); CL-TOPOLOGICAL-SEMIMETALS 1-4, 7 (no node, arc, chiral-anomaly or Berry-phase claims); T-CRYSTAL-GROWTH 2, 3, 6; T-XRD 2-7; C-CONTROLS 2 (blinding is not customary in this field; noted, not used to lower verdicts).

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 19 references with identifiers found through Crossref and the arXiv API (the paper prints no DOIs). All 19 matched in first author and year; no correction, expression of concern or retraction was reported on any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [36] Liu et al., Nat. Commun. 15, 8937 (2024), doi:10.1038/s41467-024-53323-0 | sole support for inversion-symmetry-broken polar CDW (SHG) and "up to 64 distinct polarization configurations" | p. 1 | matches | none | high |
| [12] Du et al., Nat. Commun. 10, 3047 (2019), doi:10.1038/s41467-019-10941-3 | theoretical basis of the scaling law and its interpretation | p. 1, p. 4 | matches | none | high |
| [37] Lv et al., Phys. Rev. Lett. 128, 036401 (2022), doi:10.1103/physrevlett.128.036401 | source of the 196 meV gap used to argue BCD is negligible; residual CDW at 400 K; CDW above room temperature | pp. 1, 2, 4 | matches | none | high |
| [16] Kumar et al., Nat. Nanotech. 16, 421 (2021), doi:10.1038/s41565-020-00839-3 | main room-temperature comparison (TaIrTe4) in the significance claim | pp. 1, 4, Table S1 | matches | none | high |
| [11] Kang et al., Nat. Mater. 18, 324 (2019), doi:10.1038/s41563-019-0294-7 | scaling form; few-layer WTe2 comparison | pp. 1, 4 | matches | none | medium |
| [35] Wu et al., Phys. Rev. Mater. 3, 024002 (2019), doi:10.1103/physrevmaterials.3.024002 | crystal structure, space group P21cn, CDW | pp. 1, SI Note 1 | matches | none | medium |
| [39] Lv et al., Nat. Commun. 17, 7123 (2026), doi:10.1038/s41467-026-73482-6 | support for interlayer CDW stacking evolution and thermal memory | pp. 1, 3 | matches | none | medium |
| [40] Lv et al., Nat. Mater. 25, 420 (2026), doi:10.1038/s41563-025-02360-1 | support for interlayer CDW stacking | pp. 1, 3 | matches | none | medium |
| [41] Zhang et al., Phys. Rev. B 107, 115141 (2023), doi:10.1103/physrevb.107.115141 | consistency of rho(T) hysteresis; residual CDW at 400 K | p. 2 | matches | none | medium |
| [42] Dong et al., arXiv:2602.09855 | theory of thermally driven redistribution among polar CDW configurations | p. 3 | matches (arXiv API: title and authors agree; the first script run hit HTTP 429, the arXiv API lookup succeeded) | none | medium |
| [10] Ma et al., Nature 565, 337 (2019), doi:10.1038/s41586-018-0807-6 | first BCD NLHE; WTe2 comparison | pp. 1, 4 | matches | none | medium |
| [46] Qin et al., Chin. Phys. Lett. 38, 017301 (2021), doi:10.1088/0256-307x/38/1/017301 | strained WSe2 comparison | p. 4 | matches | none | medium |
| [21] Cheng et al., Nat. Commun. 15, 5513 (2024); [23] Lee et al., Adv. Mater. 38, e14217 (2026); [30] Min et al., Nat. Commun. 14, 364 (2023) | room-temperature literature values in Table S1 (Te, CdGeAs2, BaMnSb2) | Fig. 4(c), Table S1 | matches | none | medium |
| [9] Sodemann and Fu, PRL 115, 216806 (2015); [13] Gao et al., Science 381, 181 (2023); [14] Wang et al., Nature 621, 487 (2023); [38] Venturini et al., Nat. Commun. 17, 8360 (2026) | background (theory, quantum metric, CDW memory) | p. 1 | matches | none | low |

Background, low priority, not checked (no DOI or arXiv identifier printed; not leaned on by any claim): [1]-[8], [15], [17]-[20], [22], [24]-[29], [31]-[34], [43]-[45], [47]-[63]. Table S1 literature values come from these; Table S1 marks which were read from figures or computed from estimated dimensions.

### Incomplete or placeholder citations

None found. The supplemental references [1]-[36] repeat main-text references.

### Relevant work not cited

None named. (The use of temperature as the variable in the scaling analysis is discussed against Ref. [12] itself in Phase 3, which needs no further source.)
