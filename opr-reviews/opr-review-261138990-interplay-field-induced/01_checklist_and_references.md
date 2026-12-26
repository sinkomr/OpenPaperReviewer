# Phase 1: Checklist and reference triage

Run note: this run had no tool for spawning sub-agents, so Part A was done in the main agent (cards opened by their question lines, as listed below).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "applies when" line matches:

- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): Bi self-flux growth; claims rest on single-crystal, phase-pure samples.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): transition temperatures, first-order character, a critical-scaling fit.
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claims of a new low-temperature order, slow spin dynamics and spin textures.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, MR, Hall, carrier-type statements.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): Cp, entropy, γ, field-dependent anomalies.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID dc magnetization and ac susceptibility.
- `physics/condensed-matter/xrd.md` (T-XRD): (00l) XRD used to claim single-crystal nature.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): power-law, critical-slowing-down, Debye–Einstein, AHE and Kohler fits.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): ZFC/FC protocols, field and thermal hysteresis.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one main crystal plus one replicate in SM; comparison with other laboratories.
- `physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): only item 5 (in-phase/quadrature), since χ″ is a lock-in quadrature signal.

Cards considered and not selected: analytical-electron-microscopy (EDX is used only for a two-spot composition check in the SM, not for a claim; covered by T-CRYSTAL-GROWTH item 5), cryogenics-thermometry (no claim rests on temperatures below 2 K or on absolute thermometry beyond what T-SAMPLE-ENVIRONMENT covers).

Techniques used without a card: **ac susceptibility dynamics** (frequency-dependent peak shifts and dynamic-scaling fits). Ad hoc items P-41 to P-44 cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis described well enough to repeat (fits, decomposition, derivatives)? | C-AVAILABILITY 2 | Fig. 4(e), Fig. 6(b)(ii), Fig. 5(a) |
| P-3 | Does each quantity (transition fields and temperatures, MR values) agree across text, figures and SM? | C-CONSISTENCY 1 | Secs. 3.1–3.5 |
| P-4 | Can derived numbers be recomputed (τ0, zν, R0, Dulong–Petit, anisotropy ratio, AHE magnitude)? | C-CONSISTENCY 2 | Figs. 1, 4, 5, 6 |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | All figures |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 4(d) vs Fig. 2(d) |
| P-7 | Is there a comparison in which the claimed effect should be absent, shown absent? | C-CONTROLS 1 | First MMT and PM→1/3 peak as nulls for frequency dependence |
| P-8 | Is each ordinary alternative to a headline interpretation tested by measurement? | C-CONTROLS 3 | Slow dynamics; domain-wall AHE |
| P-9 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H2–H6 |
| P-10 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-11 | Does any value lie beyond established limits or typical ranges, and is that addressed? | C-EVIDENCE 4 | τ0, zν |
| P-12 | Is every processing step described, and do features survive reasonable changes (fit ranges, α, β, Tg)? | C-PROCESSING 1, 3 | Figs. 4(d), 4(e), 5(a), 6(b) |
| P-13 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Hall, χ |
| P-14 | Is the number of samples stated, with what counts as one? | C-STATISTICS 1 | All |
| P-15 | Are effects given with sizes and uncertainties, not only presence/absence? | C-STATISTICS 2 | Frequency shifts, Hall peak |
| P-16 | Are choices of representative data disclosed? | C-STATISTICS 3 | Fields chosen for Fig. 4 |
| P-17 | Is the scatter/uncertainty consistent with the measurement (e.g. 5.41(4) from 5 points)? | C-STATISTICS 4 | Fig. 4(e) |
| P-18 | Does each reported quantity carry an uncertainty, and is it propagated? | C-UNCERTAINTY 1, 2 | TN, ratio 0.86, R0, γ, α, β |
| P-19 | Is calibration described (field, temperature, between instruments)? | C-UNCERTAINTY 3 | MPMS vs PPMS comparisons |
| P-20 | Is the growth route fully reported? | T-CRYSTAL-GROWTH 1 | Sec. 2 |
| P-21 | Which competing phases can crystallise (Tb2−xTi6+xBi9 per [12]), and were they and flux residues checked for? | T-CRYSTAL-GROWTH 3, 4 | Sec. 2 |
| P-22 | Was the composition measured and homogeneous across crystals used? | T-CRYSTAL-GROWTH 5, 6 | Fig. S2 |
| P-23 | Is each specimen shown to be a single grain? | T-CRYSTAL-GROWTH 7; T-XRD 8 | Fig. 1(b), S1 |
| P-24 | Which crystal and batch was used for each data set? | T-CRYSTAL-GROWTH 8 | All |
| P-25 | Is a measurement that couples to the order parameter shown for each claimed phase? | CL-PHASE-TRANSITIONS 1 | 1/3, 2/3 phases; <7 K order |
| P-26 | Is each transition seen in a bulk thermodynamic quantity? | CL-PHASE-TRANSITIONS 3 | Cp vs M, χ |
| P-27 | What fixes the order of each transition, and is hysteresis shown to be intrinsic? | CL-PHASE-TRANSITIONS 4 | Secs. 3.1, 3.4 |
| P-28 | For a scaling fit, is the reduced-temperature range stated and the critical point fixed robustly? | CL-PHASE-TRANSITIONS 5 | Fig. 4(e) |
| P-29 | Is the claimed slow dynamics/order static and bulk, or freezing on the probe timescale? | CL-EXOTIC-GROUND-STATES 1 | Sec. 3.3 |
| P-30 | Does the signal come from the main phase and not a secondary phase or disorder? | CL-EXOTIC-GROUND-STATES 2, 4 | <7 K upturn; ac features |
| P-31 | Are contact configurations stated, including the Hall contacts along [001]? | T-TRANSPORT 1 | Sec. 2, Fig. 6 |
| P-32 | How were resistance-to-resistivity conversions done, with what geometric uncertainty? | T-TRANSPORT 2, 5 | Fig. 1(d), ratio 0.86 |
| P-33 | How was the Hall signal separated from offsets (antisymmetrization)? | T-TRANSPORT 3 | Fig. 6 |
| P-34 | Which model converts Hall data to carrier information, and are its assumptions tested? | T-TRANSPORT 4 | R0, multiband statements |
| P-35 | Are excitation level and frequency stated and shown not to matter? | T-TRANSPORT 6 | Sec. 2 |
| P-36 | Are sample mass, addenda and the method near sharp first-order peaks reported? | T-SPECIFIC-HEAT 1, 2, 4 | Fig. 5 |
| P-37 | How was the lattice background determined, and how much do Cmag and Smag depend on that choice; does the entropy balance hold? | T-SPECIFIC-HEAT 7, 8 | Fig. 5(a), (b) |
| P-38 | How was moment converted to magnetization/susceptibility, and was demagnetization considered when comparing transition fields? | T-MAGNETOMETRY 1, 5, 6 | Figs. 2–4, 6 |
| P-39 | For quantities derived from M(T), are protocol and definitions stated? | T-MAGNETOMETRY 7; T-SAMPLE-ENVIRONMENT 2, 3 | Figs. 2(c,d), 3, 4 |
| P-40 | For fits: is the model justified, are parameters determined independently, are residuals shown, how were uncertainties obtained, and were alternatives compared? | T-MODEL-FITTING 1, 2, 4, 5, 6, 7 | Figs. 1(d), 4(e), 5(a), 6(b), 7(c) |
| P-41 | Is the Mydosh parameter Ω reported and compared with established ranges? | ad hoc; benchmark C-005 | Sec. 3.3 |
| P-42 | Are τ0 and zν compared with typical ranges for spin-glass/cluster-glass fits, and is a large τ0 explained? | ad hoc; benchmark C-005 | Fig. 4(e) |
| P-43 | Was an Arrhenius or Vogel–Fulcher description compared with the power law, given that three-parameter fits are not unique? | ad hoc; benchmark C-005 | Fig. 4(e) |
| P-44 | Was the ac-amplitude dependence checked, given that domain-wall-driven χ″ is often non-linear in drive amplitude? | ad hoc; benchmark C-008 (unverified judgement) | Figs. 3, 4 |
| P-45 | Which lock-in component is plotted as χ″, and how was the phase set (χ″ goes negative in Figs. 3(c), 4(a), 4(c))? | T-LOW-NOISE-ELECTRONICS 5 | Figs. 3, 4 |
| P-46 | Is the field at the sample consistent between MPMS and PPMS data that are compared or combined? | T-SAMPLE-ENVIRONMENT 1 | Fig. 5 vs Fig. 2; Fig. 6(b)(ii) |
| P-47 | How many samples were measured, and are replicates independent preparations? | T-REPRODUCIBILITY 1, 2 | Fig. S4 |
| P-48 | Where results are compared with other laboratories, are differences discussed? | T-REPRODUCIBILITY 6 | [11–15]; AHC; second transition temperature |

Card items dropped as plainly not applicable: C-CONTROLS 2 (blinding; not practised for this kind of measurement); C-EVIDENCE 1 (no tier-3 claim); T-CRYSTAL-GROWTH 2 (no solid-state reaction); CL-PHASE-TRANSITIONS 2, 6, 7 (no crossover, quantum-critical or broadening claims beyond those covered by P-26/P-27); CL-EXOTIC-GROUND-STATES 3, 5–8 (no spin liquid, ferroelectric, density-wave or nematic claims by this paper); T-SPECIFIC-HEAT 5, 6 (no ac calorimetry or DSC); T-MAGNETOMETRY 2–4 (moments are large, no substrate); T-XRD 2–7 (no phase quantification or refinement); T-SAMPLE-ENVIRONMENT 4, 5; T-REPRODUCIBILITY 3–5, 7; T-LOW-NOISE-ELECTRONICS 1–4, 6–8 (commercial MPMS ac option; no claim on the electronics themselves).

## Part B: Reference triage

Records were checked by running `scripts/verify_citations.py` on 58 references with a DOI or arXiv identifier (DOIs found through Crossref and OpenAlex searches; identifiers built from volume and page for older APS papers). Books without identifiers ([1], [26], [27], [45], [53], [54], [59]) and [18] were not checked. Crossref records were inspected for update or retraction relations where retrieved; none found.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Guo et al., PRB 110, 064416 (2024) | One of several supports for "previous reports" of MMTs, plateaus, TN; comparison for "agree with earlier reports" | Intro; Sec. 3.1 | matches (doi:10.1103/physrevb.110.064416) | none found | high (comparison behind headline H1, entropy comparison) |
| [12] Ortiz et al., Chem. Mater. 36, 8002 (2024) | One of several supports for prior phase diagram; source of growth background | Intro; Sec. 3.1 | matches (doi:10.1021/acs.chemmater.4c01449) | none found | high (comparison behind H1; phase-competition issue for P-21; prior ac work relevant to novelty) |
| [13] Cheng et al., Nat. Mater. 25, 602 (2026) | Prior report of "very large anomalous Hall response"; prior MMT sequence | Intro; Sec. 3.1 | matches (doi:10.1038/s41563-025-02414-4; Crossref year 2025/2026) | none found | high (prior Hall data on the same compound, bears on H5–H6 and novelty) |
| [15] Zhang et al., PRX 15, 031012 (2025) | Prior report of MMT sequence, SDW | Intro; Sec. 3.1 | matches (doi:10.1103/c3tg-1lxl) | none found | medium |
| [14] Kushnirenko et al., PRB 112, 155119 (2025) | Prior band folding report | Intro; Sec. 3.1 | matches (doi:10.1103/8wmy-45m7) | none found | low |
| [48] Roy-Chowdhury et al., AIP Adv. 13, 115020 (2023) | Basis of the method for the critical-slowing-down fit | Sec. 3.3 | matches (doi:10.1063/5.0169800) | none found | high (method behind headline number τ0) |
| [45] Mydosh, Spin Glasses (2014); [46], [47] | Source of the critical-slowing-down law | Sec. 3.3 | [45] book, not checked; [46] matches; [47] matches | none found | medium |
| [56] Shang et al., PRB 103, L020405 (2021); [57] Liu et al., Sci. Rep. 7, 515 (2017) | Basis of the AHE model ρA = (αρ + βρ²)M | Sec. 3.5 | both match | none found | high (model behind headline H6) |
| [58] Cheng et al., arXiv:2409.01365 (2024) | Sole outside support for the domain-wall attribution of Hall peaks | Sec. 3.5 | matches (arXiv) | none found | high (sole support for H6 interpretation) |
| [39], [40] Bałanda (2013); Chen et al. (1996) | Support for χ″ arising from domain-wall processes | Sec. 3.2 | [39] matches (Crossref gives "Bałanda"; paper prints "Balanda": diacritic only); [40] matches | none found | medium |
| [41]–[44], [49]–[52] | Support for possible origins of slow dynamics | Sec. 3.3 | [41], [43], [44], [49], [51], [52] match; [42] matches (doi:10.1103/PhysRevB.90.224412); [50] **mismatch** (see below) | none found | medium |
| [59]–[63] | Kohler and extended Kohler rule; violation causes | Sec. 3.5 | [59] book not checked; [60], [61], [62], [63] match | none found | medium ([62] basis of method) |
| [64] Fang et al., Sci. China Mater. (2023) | m = 2 for compensated two-band | Sec. 3.5 | matches | none found | low |
| [16]–[27] | Values of the resistivity exponent n for scattering mechanisms | Sec. 3.1 | [16], [17], [19]–[25] match; [18], [26], [27] not checked | none found | medium (justify a tier-1 interpretation) |
| [32]–[38] | Possible origins of ZFC/FC bifurcation | Sec. 3.1 | [32]–[34], [36]–[38] match; [35] matches (doi:10.1103/PhysRevB.65.214427, Levin, Gschneidner, Pecharsky 2002) | none found | low |
| [53]–[55] | Debye/Einstein formalism; broadening of Cp above 3 T | Sec. 3.4 | [53], [54] books not checked; [55] matches | none found | low |

Background, low priority, records checked: [2]–[10], [28]–[31]: all match (where an identifier was found). Not checked (books or no identifier): [1], [18], [26], [27], [45], [53], [54], [59].

**Record problems.**
- [50] "Levatić I, Živković I, Pajić D, Berger H, Magrez A, Forró L and Dulčić A 2016 Phys. Rev. B 94 064418": the record at Phys. Rev. B 94, 064418 (doi:10.1103/physrevb.94.064418) is Qian, Wilhelm, Aqeel, Palstra, Lefering, Brück, Pappas, "Phase diagram and magnetic relaxation phenomena in Cu2OSeO3" (2016). No record with the cited authors at that volume and page was found. Mismatch in authors; the intended source could not be identified. Low priority (one of four supports for a list of possible mechanisms).
- [39]: diacritic difference only (Balanda vs Bałanda). Cosmetic.
- [13]: cited as Nat. Mater. 2026; Crossref gives online 2025, issue 2026. Not an error.

### Incomplete or placeholder citations

- Journal header fields are template placeholders ("Journal vv (yyyy) aaaaaa", "RECEIVED dd Month yyyy", "Author et al"). Cosmetic; no effect on content.
- None in the reference list; every bracketed citation has an entry.

### Relevant work not cited

- Cheng et al. [13] (cited, but not for this point) already reported Hall spikes at the MMTs of TbTi3Bi4 and attributed them "likely ... to domain wall effects". The paper cites [58] (GdTi3Bi4) for the domain-wall attribution and does not mention that [13] made it for the same compound. To be confirmed in Phase 4 (C-003).
- [13] also reports an anomalous Hall conductivity of order 10⁵ Ω⁻¹ cm⁻¹ in TbTi3Bi4 (6.7×10⁴–1.5×10⁵), roughly 30–65 times the SM's σA ≈ 2300 Ω⁻¹ cm⁻¹; the discrepancy is not discussed.

### Reading list for Phase 4 (provisional; fixed in Phase 2)

[11], [12], [13], [48], [56]/[57], [58].
