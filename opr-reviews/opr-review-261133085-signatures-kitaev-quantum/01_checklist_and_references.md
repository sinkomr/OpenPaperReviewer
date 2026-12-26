# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was written by the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/quantum-information/defect-qubits.md` (T-DEFECT-QUBITS): NV-centre relaxation times are the measured quantity.
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): the title claims signatures of a quantum spin liquid.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): T1 anomalies are assigned to AFM transitions (7/14 K) and to the ~160 K structural transition.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): bulk SQUID susceptibility in Fig. 4b.
- `references/checklists/physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): exfoliated flakes, thickness dependence.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): stretched vs double-exponential fits; the bi-exponential claim rests on the number of components.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one flake per thickness.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): temperature dependence is the main variable; sample temperature under laser illumination.

Considered and not selected: `condensed-matter/magnetic-imaging.md` (the paper does not image fields; it measures point relaxation), `condensed-matter/nmr-musr.md` (NMR is cited only as theory), `quantum-information/quantum-sensing.md` (no beyond-SQL claim), `condensed-matter/spin-resonance.md` (no ESR/FMR).

Techniques without a card: NV T1 noise relaxometry as a spectroscopy of a magnetic material (partly covered by T-DEFECT-QUBITS); two ad hoc items are added below.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–4 available beyond "upon reasonable request"? | C-AVAILABILITY 1 | Data statement p.10 |
| P-2 | Is the analysis (fit code, weights, model choice) described well enough to repeat? | C-AVAILABILITY 2 | Methods Eqs. 5–6 |
| P-3 | Are field values, thicknesses and T1 values the same in text, figures and SI? | C-CONSISTENCY 1 | 27.86/27.66/22.66 mT; Fig. 3c vs S7 |
| P-4 | Can derived numbers (JK/kB, T_H = 0.375|K|, NV spacing from dose) be recomputed? | C-CONSISTENCY 2 | pp.4, 6 |
| P-5 | Do figures show what the text says (dips at 7/14 K; "sharp" drop; bifurcation at 100 K)? | C-CONSISTENCY 3 | Figs. 2, 4, S4, S5 |
| P-6 | Is there a control in which the effect should be absent (off-flake at each field; a non-Kitaev reference material; flake-free NVs near each flake)? | C-CONTROLS 1 | Fig. 2a, S6 |
| P-7 | Were analysis choices (temperature of model switch, η free) fixed in advance or disclosed? | C-CONTROLS 2; C-STATISTICS 3 | Eqs. 5–6; S7, S9, S11 |
| P-8 | Is each ordinary alternative (conventional short-range correlations, structural change, laser heating, partial coverage, charge dynamics, standoff heterogeneity) tested by a measurement? | C-CONTROLS 3 | pp.4, 6, 8 |
| P-9 | Is the evidence for tier-3 claims (Kitaev fractionalization) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Title, abstract, p.4, p.9 |
| P-10 | Is there an independent line of evidence on the same flakes? | C-EVIDENCE 2 | Fig. 4b (bulk SQUID) |
| P-11 | Do abstract and conclusion statements match the body's results in scope? | C-EVIDENCE 3 | Abstract, p.9 |
| P-12 | Is every processing step (reference subtraction, normalization, fit model) described? | C-PROCESSING 1 | Methods p.10 |
| P-13 | Are raw curves shown for the headline results? | C-PROCESSING 2 | Figs. S4–S11 |
| P-14 | Do features survive alternative processing (e.g., excess-rate subtraction, fixed η, different model switch temperature)? | C-PROCESSING 3 | Figs. 2a, 3c |
| P-15 | How many independent samples/cooldowns stand behind each result? | C-STATISTICS 1; T-REPRODUCIBILITY-ACROSS-SAMPLES 1–2 | All |
| P-16 | Are effect sizes with uncertainties given for the anomalies claimed (dips, bifurcations)? | C-STATISTICS 2 | Fig. 2 inset, Fig. 2b |
| P-17 | Is the point-to-point scatter consistent with the quoted fit errors? | C-STATISTICS 4 | Fig. 2a, S4 |
| P-18 | Do T1 values carry uncertainties and is their origin stated? | C-UNCERTAINTY 1 | Figs. S4–S11 |
| P-19 | Are field magnitudes, alignment and temperature calibrated and described? | C-UNCERTAINTY 3; T-CRYOGENICS-THERMOMETRY 1 | Methods |
| P-20 | Is charge-state conversion during illumination or in the dark excluded as a source of the decay components? | T-DEFECT-QUBITS 2 | p.6 |
| P-21 | Is the T1 fit function, with its stretching exponent, given, and how does η behave? | T-DEFECT-QUBITS 4 | Eq. 5; Fig. 3d |
| P-22 | For a claimed QSL, what positive evidence beyond the absence of order supports the specific state, and how far below the interaction scale do the data reach? | CL-EXOTIC-GROUND-STATES 3 | Title; pp.4, 9 |
| P-23 | Is disorder (stacking faults, flake inhomogeneity) tested as the source of the features? | CL-EXOTIC-GROUND-STATES 4 | Bi-exponential; 14 K transition |
| P-24 | Is each T1 feature shown to be a transition and not a smooth crossover or scatter? | CL-PHASE-TRANSITIONS 2 | Dips at 7/14 K; ~160 K |
| P-25 | Is the hysteretic structural transition's cooling protocol and width considered? | CL-PHASE-TRANSITIONS 4, 7 | ~160 K, Fig. 4 |
| P-26 | For χ(T) derived quantities, are the Curie–Weiss fit range, field and protocol stated, and which sample was measured? | T-MAGNETOMETRY 7 | Fig. 4b |
| P-27 | Is flake thickness determined reliably and is the probed spot a clean region (bubbles, wrinkles, coverage)? | T-VAN-DER-WAALS 1, 4 | Figs. S1–S3 |
| P-28 | Is the processing history (PDMS, VGE varnish, air exposure) stated and its effect on the flake considered? | T-VAN-DER-WAALS 7 | Methods; Note S1 |
| P-29 | Is the number of decay components justified physically and by the data? | T-MODEL-FITTING 1 | Eq. 6 |
| P-30 | Are fitted parameters (T1_f, amplitudes) determined by the data, or correlated/poorly constrained? | T-MODEL-FITTING 2 | Figs. S7, S9, S11 |
| P-31 | Are residuals shown, and is a model-comparison criterion used for single vs double exponential? | T-MODEL-FITTING 4, 5 | Figs. S7, S9, S11 |
| P-32 | Is T1_f much longer than the shortest sampled τ (instrument resolution)? | T-MODEL-FITTING 8 | Figs. S7, S9, S11 |
| P-33 | Is the sample at the thermometer temperature under laser illumination (38 mW)? | T-CRYOGENICS-THERMOMETRY 2 | Methods |
| P-34 | Is the time to reach equilibrium at each temperature stated? | T-CRYOGENICS-THERMOMETRY 7 | Methods |
| P-35 | Is the sample-induced relaxation rate isolated by subtracting the intrinsic rate (Γ_sample = 1/T1 − 1/T1,0) before interpreting its temperature dependence? | ad hoc; benchmark: none needed beyond the paper's own Eq. 3, in which the intrinsic rate (1/T1)_i and the sample term add; this is a matter of logic | Fig. 2a |
| P-36 | Is the measured relaxation rate compared quantitatively with the rate expected from the claimed spin-noise source (spectral density at the NV frequency, standoff, flake thickness)? | ad hoc; benchmark: Chatterjee, Rodriguez-Nieva & Demler, Phys. Rev. B 99, 104425 (2019), doi:10.1103/PhysRevB.99.104425 [C-009] | pp.4, 9 |

Dropped card items (plainly not applicable): CL-EXOTIC-GROUND-STATES 1, 2, 5–8 (no static order, ferroelectric, density wave or nematic claim; 2 partly folded into P-23); CL-PHASE-TRANSITIONS 1, 3, 5, 6; T-DEFECT-QUBITS 1, 3, 5–7; T-MAGNETOMETRY 1–6 (bulk χ only used for a temperature scale; 2–6 do not affect that use); T-VAN-DER-WAALS 2, 3, 5, 6, 8; T-MODEL-FITTING 3, 6, 7 (folded into P-30); T-REPRODUCIBILITY 3–7; T-CRYOGENICS 3–6.

## Part B: Reference triage

The reference list (69 entries, all with DOIs or an arXiv identifier) was run through `scripts/verify_citations.py` on 2026-12-12: 69 of 69 records match (first author, year, title); several titles containing "α" or MathML were compared by hand and agree. No correction, expression of concern or retraction was reported on any record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [23] Do et al., Nat. Phys. 13, 1079 (2017) | Main support: linear magnetic C between 100 and 50 K, broad C maximum below 50 K, short-range correlations, Majorana dynamics | pp.4, 6, 8, 9 | matches | none | high |
| [27] Sandilands et al., PRL 114, 147201 (2015) | Main support: Raman continuum up to ~100 K and the JK ~ 8 meV value | pp.2, 4 | matches | none | high |
| [7] Banerjee et al., Science 356, 1055 (2017) | Neutron continuum persisting to ~120 K | pp.2, 4, 9 | matches | none | high |
| [63] Sandilands et al., PRB 94, 195156 (2016) | Source of T_H ~ 0.375|K| and optical spectral-weight redistribution | p.6 | matches | none | high |
| [65] Nasu, Udagawa & Motome, PRB 92, 115122 (2015) | Theoretical basis: thermal fractionalization scale | p.6 | matches | none | high |
| [64] Yoshitake, Nasu & Motome, PRL 117, 157203 (2016) | Theory: NMR 1/T1 enhancement below T_H | p.7 | matches | none | medium |
| [57] Yang et al., PRB 108, L041406 (2023); [58] Koitzsch et al., npj QM 11, 77 (2026) | Cited for "intermediate-temperature fractionalized regime … thermally excited Z2 fluxes" | p.4 | matches | none | high (sole support for that statement; titles suggest different topics) |
| [13] Kubota et al., PRB 91, 094422 (2015); [14] Widmann et al., PRB 99, 094415 (2019) | Structural transition near ~160 K | pp.2, 4 | matches | none | medium |
| [43] Kumar et al., Nano Lett. 24, 4793 (2024) | Prior field and thickness dependence of NV T1 near α-RuCl3; crystal growth | pp.4, 5, 6 | matches | none | medium |
| [52] Jarmola et al., PRL 108, 197601 (2012) | Background NV relaxation | p.4 | matches | none | medium |
| [53] Wu et al., Nano Lett. 25, 1473 (2025) | Enhanced noise at magnetic transitions | pp.4, 6 | matches | none | medium |
| [60]–[62] Steinert 2013; Li 2025; Nie 2021 | Basis for double-exponential model and heterogeneity/cross-relaxation reasoning | p.6, Methods | matches | none | medium |
| [44]–[47] Chatterjee 2019; Khoo 2022; Lee 2023; Xiao 2026 | Theoretical proposals for NV noise probes of QSLs | pp.2, 3 | matches | none | medium |
| [6] Ojeda-Aristizabal et al., JPCM 38, 263001 (2026) | Review; cited for enhanced low-energy fluctuations below 100 K | pp.1, 8, 9 | matches | none | medium |
| [10]–[12] Sears 2015; Majumder 2015; Cao 2016 | AFM transitions at 8 and 14 K | pp.2, 4 | matches | none | medium |
| [54]–[56] Baldini 2011; Fano 1961; Hartinger 2004 | Fano line shapes and "metallicity in phase-separated systems" | p.4 | matches | none | low |

Background, low priority (records checked, all match, no notices): [1]–[5], [8], [9], [15]–[22], [24]–[26], [28]–[42], [48]–[51], [59], [66]–[69].

### Incomplete or placeholder citations

- "Figure S14" (Note S1) does not exist; the profile is Fig. S1d.
- "Ref. 43" is given as the source of crystal-growth details; whether it contains them is checked in Phase 4 only if needed (not a claim the review relies on).
- Ref. 23 is attached to the authors' own observation "flake 3 exhibits a pronounced decrease in T1 below ~100 K23" (p.8) — a misplaced citation.
- Duplicate citation "7,18,21,21,27,50" (p.2).

### Relevant work not cited

- Nasu, Knolle, Kovrizhin, Motome & Moessner, "Fermionic response from fractionalization in an insulating two-dimensional magnet", Nat. Phys. 12, 912 (2016), doi:10.1038/nphys3809. It analyses the temperature dependence of the α-RuCl3 Raman continuum that the paper leans on; a reader would expect it when the Raman temperature scale is used as evidence of fractionalization. Record to be checked in Phase 7.
