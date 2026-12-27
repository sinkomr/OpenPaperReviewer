# Phase 1: Checklist and reference triage

Run in the main agent (no sub-agent tool was available in this run). Standard review: no user concerns.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards (applies_when matched):

- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper claims superconductivity from diamagnetic shielding and critical fields.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): PPMS magnetization M(T), M(H).
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): phase identification, lattice parameter, Rietveld.
- `references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): melt-quenched polycrystal, claims of phase purity and homogeneity.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe ρ(T).
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): SEM-EDX maps used for homogeneity.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): every result rests on one (unstated) sample.
- `references/checklists/physics/methods/large-facilities.md` (T-LARGE-FACILITIES): synchrotron XRPD at Elettra.

Considered and not selected: `composition-analysis.md` (no ICP/EPMA etc. used; composition issues are covered by T-CRYSTAL-GROWTH 5 and T-ANALYTICAL-EM 3); `specific-heat.md` (no heat capacity measured; the gap is covered by CL-SUPERCONDUCTIVITY 3); `phase-transitions.md` (the transition is covered by the superconductivity card); `electron-microscopy.md` (SEM image is not used for a structural claim); `cryogenics-thermometry.md` (no data below 4 K are shown).

Techniques with no card: none relevant to the headline. The classification of the alloy as "high-entropy" is not a technique; one ad hoc item covers it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (Rietveld, Tc and Hc1 extraction) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 1, Figs. 3, 5 |
| P-3 | Does each reported quantity (a, Tc, Hc1, ρ) carry an uncertainty? | C-UNCERTAINTY 1 | Sec. 3, Conclusion |
| P-4 | Is calibration described (field at sample at low field, temperature, diffraction angle)? | C-UNCERTAINTY 3 | Figs. 1, 3–5 |
| P-5 | Is there a control measurement where the effect should be absent (empty holder, reference alloy without one constituent)? | C-CONTROLS 1 | Figs. 3–5 |
| P-6 | Is each ordinary alternative to intrinsic superconductivity tested by measurement? | C-CONTROLS 3 | Sec. 3, p. 9 |
| P-7 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | B, D, E claims |
| P-8 | Does more than one independent probe support the superconductivity claim? | C-EVIDENCE 2 | Figs. 3–6 |
| P-9 | Do abstract and conclusions match the results in scope? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-10 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Tc (Fig. 3 vs Fig. 4); ρ range (text vs Fig. 6) |
| P-11 | Can derived numbers be recomputed (wt% sum, V from a, 2θ from a and λ)? | C-CONSISTENCY 2 | Sec. 2, Fig. 1 |
| P-12 | Does each figure show what the text says, with complete captions and labels? | C-CONSISTENCY 3 | Figs. 2–6 captions |
| P-13 | Do curves presented as the same measurement (0.01 T in Figs. 3 and 4) agree, and are separate measurements distinct? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-14 | Are processing steps (background subtraction, normalization) described? | C-PROCESSING 1 | Figs. 3–5 |
| P-15 | How many independent samples, and which sample for each measurement? | C-STATISTICS 1 | whole paper |
| P-16 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Figs. 3–6 |
| P-17 | Does resistance reach zero, and if not, what is the resolution and residual? | CL-SUPERCONDUCTIVITY 1 | Fig. 6 |
| P-18 | Is ZFC shielding given as a volume fraction with volume and demagnetizing correction? | CL-SUPERCONDUCTIVITY 2 | Figs. 3, 4 |
| P-19 | Is there a thermodynamic (heat-capacity) signature consistent with the claimed fraction? | CL-SUPERCONDUCTIVITY 3 | absent |
| P-20 | Which criterion defines Tc, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Fig. 3, text p. 7 |
| P-21 | Does the transition move with field in every probe, and are critical-field criteria stated? | CL-SUPERCONDUCTIVITY 5 | Figs. 4, 5 |
| P-22 | Is it shown that the claimed phase, not an impurity or contaminant, carries the superconductivity, with comparison to known superconductors that could be present? | CL-SUPERCONDUCTIVITY 6 | Sec. 3, p. 9 |
| P-23 | Are sample dimensions, orientation and mounting stated? | T-MAGNETOMETRY 1 | Sec. 2 |
| P-24 | How large is the signal compared with holder/matrix background, and how was background removed? | T-MAGNETOMETRY 2, 4 | Figs. 3–5 |
| P-25 | Was magnetic or superconducting contamination from preparation and handling excluded? | T-MAGNETOMETRY 3 | Sec. 2 |
| P-26 | How was moment converted to emu/g (mass)? | T-MAGNETOMETRY 5 | Figs. 3–5 |
| P-27 | Was a demagnetizing correction applied where Hc1 or shielding fraction is quoted? | T-MAGNETOMETRY 6 | Hc1, Fig. 5 |
| P-28 | Is every observed peak assigned (including the "*")? | T-XRD 1 | Fig. 1 |
| P-29 | For "single phase", how much secondary phase could go undetected? | T-XRD 2 | Fig. 1, p. 5 |
| P-30 | Is the angular scale/wavelength consistent and calibrated for the lattice parameter? | T-XRD 4 | Fig. 1 |
| P-31 | Is the Rietveld fit and model plausibility shown (agreement factors, occupancies)? | T-XRD 6 | Fig. 1 |
| P-32 | Is the synthesis route complete (temperatures, times, crucible, losses)? | T-CRYSTAL-GROWTH 1 | Sec. 2 |
| P-33 | Could a residue or reaction product with its own transition produce the property claimed? | T-CRYSTAL-GROWTH 4 | Sec. 2–3 |
| P-34 | Was the composition measured, not only nominal? | T-CRYSTAL-GROWTH 5 | Sec. 2, Fig. 2 |
| P-35 | Is homogeneity shown across the sample? | T-CRYSTAL-GROWTH 6 | Fig. 2 |
| P-36 | Is it stated which specimen each measurement used? | T-CRYSTAL-GROWTH 8 | all figures |
| P-37 | How was resistance converted to resistivity (geometry)? | T-TRANSPORT 2 | Fig. 6 |
| P-38 | What excitation current was used, and is the result independent of it? | T-TRANSPORT 6 | Fig. 6 |
| P-39 | Are EDX line assignments checked against overlaps (e.g. Cu L / Zn L)? | T-ANALYTICAL-EM 2 | Fig. 2 |
| P-40 | Is EDX quantified, with uncertainty and detection limits? | T-ANALYTICAL-EM 3 | Fig. 2 |
| P-41 | How many samples were made and measured, and how many show the effect? | T-REPRODUCIBILITY 1 | whole paper |
| P-42 | Are replicate results from independent preparations? | T-REPRODUCIBILITY 2 | whole paper |
| P-43 | Is the beamline configuration (wavelength, detector, calibration) reported consistently? | T-LARGE-FACILITIES 7 | Sec. 2, Fig. 1 |
| P-44 | Does the composition satisfy the standard definitions of a high-entropy alloy (≥5 elements at 5–35 at% each, or ideal mixing entropy ≥ about 1.6R)? Benchmark: Sun and Cava review, cited by the paper as [2] [C-001]. | ad hoc | title, Introduction |

Dropped card items: C-STATISTICS 2 and 3 (no hypothesis tests or selection of data reported), C-CONTROLS 2 (blinding not normal practice for this kind of measurement), C-PROCESSING 2–3 (folded into P-14), T-MAGNETOMETRY 7 (no Curie–Weiss or blocking analysis), T-XRD 3, 5, 7, 8 (no intensity-based conclusion, no size/strain, no phase fractions, not a film), T-CRYSTAL-GROWTH 2, 3, 7 (melt-quenched, not solid-state; no single-crystal claim; phase relations folded into P-33), T-TRANSPORT 1, 3–5 (no Hall, no magnetoresistance; four-probe stated), T-ANALYTICAL-EM 1, 4–8 (no TEM/EELS), T-REPRODUCIBILITY 3–7, T-LARGE-FACILITIES 1–6.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 17 references with identifiers found via Crossref (all 17 "matches"; no correction, expression of concern or retraction reported).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Sun & Cava, PRM 3, 090301 (2019) | One of several supports for the HEA definition (Intro p. 2, "[1-5]"); support for HEA SC robustness under pressure; source of the standard classification the title's "high-entropy" label must meet | p. 2 | matches | none | high |
| [1] Koželj et al., PRL 113, 107001 (2014) | Comparison: discovery of HEA superconductivity in Ta–Nb–Hf–Zr–Ti; also listed for the HEA definition | p. 2 | matches | none | high |
| [4] Yeh et al., Adv. Eng. Mater. 6, 299 (2004) | One of several supports for the HEA definition | p. 2 | matches | none | medium |
| [5] Miracle & Senkov, Acta Mater. 122, 448 (2017) | One of several supports for the HEA definition | p. 2 | matches | none | medium |
| [3] Ye et al., Mater. Today 19, 349 (2016) | HEA definition and "cocktail effect"; listed for the Ta–Nb–Hf–Zr–Ti discovery | p. 2 | matches | none | low |
| [11] Strong & Cava, arXiv:2301.09678 (2023) | One of [6–22]: simple solid-solution phases; the only cited fcc HEA superconductor, the closest structural comparison | p. 2 | matches | none | medium |
| [6], [8], [29], [30] | VEC / lattice-distortion correlations with Tc | p. 2 | matches | none | low |
| [23], [31] | HEA superconductivity under pressure | p. 2 | matches | none | low |
| [32]–[34] | Cuprate background | p. 3 | [32], [33] match; [34] not checked (no identifier) | none | low |

Background, low priority (record checked where an identifier was found, otherwise not checked): [7], [9], [10], [12]–[22], [24]–[28], [34]. Of these, [16], [27], [28] were checked and match; [15] Crossref returned a supplementary-file record and was not matched further; the rest were not checked (no identifier given in the paper; background only). [24]–[26] are in the list but cited nowhere in the text that was found (the text cites "[6-22]", "[15,16,27-29]", "[6,8,29,30]", "[2, 23, 31]", "[32-34]" and "[1-5]"); this is an uncited-entry observation, not an error that affects a claim.

### Incomplete or placeholder citations

- None of the form "[ref]". The ICSD entry (collection code 7954) used as the Rietveld starting model is cited by number only, without a bibliographic reference.
- No reference is given for the beamline [35] in the text: "XPress beamline, Elettra Sincrotrone Trieste, Italy [35]" points to a reference number not present in the list (the list ends at [34]).

### Relevant work not cited

- The superconducting properties of elemental Pb, the best-known superconductor with Tc ≈ 7.2 K and a bulk thermodynamic critical field ≈ 0.08 T, which a reader would expect to be compared with the observed transition (CL-SUPERCONDUCTIVITY 6): N. Suresh and J. L. Tallon, Thermodynamic properties of Pb determined from pressure-dependent critical-field measurements, arXiv:0704.2077 [C-002]. This is named because the paper's own Tc(B) data lie close to Pb's critical-field curve (see D-claims).
- Standard guidance on demagnetizing corrections for shielding fractions, e.g. R. Prozorov and V. G. Kogan, Phys. Rev. Applied 10, 014030 (2018), arXiv:1712.06037 [C-004].

## Reading list for Phase 4 (provisional; fixed in Phase 2)

[2] Sun & Cava (high), [1] Koželj et al. (high), [11] Strong & Cava (medium, main comparison for an fcc HEA superconductor).
