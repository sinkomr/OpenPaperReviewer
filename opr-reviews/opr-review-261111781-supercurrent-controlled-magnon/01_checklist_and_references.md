# Phase 1: Checklist and reference triage

No sub-agent was used for this phase: the tool session that ran this review had no sub-agent tool, so the whole method was run in one agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core cards (all used): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards selected (paths relative to `references/checklists/`):

- `physics/condensed-matter/spin-resonance.md` (T-SPIN-RESONANCE): FMR damping (Appendix A) and inverse spin Hall voltages (Fig. 2b).
- `physics/condensed-matter/transport.md` (T-TRANSPORT): Nb resistance and critical current (Figs. 2a, 9), current densities.
- `physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in 1omega/2omega detection of nV signals.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): cos-alpha fits, Ic(T) fit, Eq. (3) comparison.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the claim rests on one device of each kind, compared across devices.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements at 2-5 K; sample heating estimate (Appendix E).

Cards considered and not selected: `physics/condensed-matter/superconductivity.md` (the paper does not claim new superconductivity; it uses Nb as a known superconductor); `physics/condensed-matter/thermal-transport.md` (no thermal conductivity or Seebeck coefficient is measured); `physics/condensed-matter/thin-film-growth.md` (no claim rests on film structure beyond the YIG damping).

Techniques without a card: nonlocal magnon transport (injector/detector) and supercurrent-induced gap suppression modelling. Ad hoc items P-31 to P-33 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3 and 4 available? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis (fit of A2w, Eq. (3) evaluation, B correction) described well enough to repeat? | C-AVAILABILITY 2 | Secs. II, V; App. D |
| P-3 | Does each reported quantity carry an uncertainty and its source (A2w error bars, heating, Ic, B)? | C-UNCERTAINTY 1 | Figs. 3, 4, 9; App. D, E |
| P-4 | Are uncertainties propagated into M(Is), including the B correction and heating estimate? | C-UNCERTAINTY 2 | Eq. (1), Fig. 4b |
| P-5 | Is there a control in which the effect should be absent, and is it absent? | C-CONTROLS 1 | YIG/AlOx/Nb sample, Fig. 3 |
| P-6 | Were steps taken against expectation bias (blinding, pre-set analysis)? | C-CONTROLS 2 | whole paper |
| P-7 | Is each ordinary alternative (heating, Oersted field, vortex motion, Tc/Ic differences) tested by measurement? | C-CONTROLS 3 | Sec. IV, App. C |
| P-8 | Is each processing step (cos fit, normalization, B correction) described? | C-PROCESSING 1 | Secs. II, V; App. D |
| P-9 | Are unprocessed data (raw angle sweeps at each supercurrent) shown for the headline result? | C-PROCESSING 2 | Fig. 3 |
| P-10 | Does the result survive reasonable changes of processing (B choice, fit form)? | C-PROCESSING 3 | Fig. 4b |
| P-11 | Is the evidence for the tier-3 mechanism claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract mechanism claim |
| P-12 | Does more than one independent measurement support the mechanism? | C-EVIDENCE 2 | Figs. 2b, 3, 4b |
| P-13 | Do abstract and summary statements match the scope of the results (temperatures, size of effect)? | C-EVIDENCE 3 | Abstract, Sec. VI |
| P-14 | Does any quantity exceed an established limit (gap suppression at a given I/Ic)? | C-EVIDENCE 4 | Eq. (2) |
| P-15 | Is each quantity given the same value throughout (Tc, field ratios, current densities)? | C-CONSISTENCY 1 | Secs. III, IV; App. C, E |
| P-16 | Can derived numbers be recomputed (current densities, correction factor, heating)? | C-CONSISTENCY 2 | Secs. II, IV; App. B-E |
| P-17 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1-9 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 4b |
| P-19 | Is the number of independent devices stated? | C-STATISTICS 1 | whole paper |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Fig. 3 |
| P-21 | Are data-selection choices disclosed (only superconducting-state data shown; current ranges)? | C-STATISTICS 3 | Fig. 3 caption |
| P-22 | Is the scatter consistent with the error bars? | C-STATISTICS 4 | Figs. 3, 4b |
| P-23 | Is the FMR damping taken from a broad frequency range with inhomogeneous broadening separated? | T-SPIN-RESONANCE 6 | App. A, Fig. 5 |
| P-24 | How is the inverse spin Hall voltage in Nb separated from thermoelectric and other voltages? | T-SPIN-RESONANCE 8 | Fig. 2b |
| P-25 | Are current and voltage terminals stated, and contacts characterized? | T-TRANSPORT 1 | Fig. 1b, Sec. IV |
| P-26 | Is the current distribution in the 10 um Nb strip uniform, as assumed for Oersted field and gap suppression? | T-TRANSPORT 5 | App. C, Eq. (2) |
| P-27 | Is it shown that the result does not depend on excitation level (injector current)? | T-TRANSPORT 6 | Sec. II |
| P-28 | Which lock-in output and phase is plotted, with what time constant, and is the 2omega signal shown to be free of pickup? | T-LOW-NOISE-ELECTRONICS 5, 6, 7 | Figs. 1c, 3 |
| P-29 | Are model choices, fixed parameters and residuals of the Eq. (3) comparison and Eq. (E1) fit reported? | T-MODEL-FITTING 1, 4, 6 | Fig. 4b, Fig. 9 |
| P-30 | Is the result shown on more than one device, from independent fabrication? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | whole paper |
| P-31 | Is the sample temperature under the injector current known, and how? | T-CRYOGENICS-THERMOMETRY 2 | App. E |
| P-32 | In nonlocal magnon devices, is the comparison of absolute signals between separate devices corrected for injector and detector efficiencies? (benchmark proposed: Cornelissen et al., Nat. Phys. 11, 1022 (2015), paper ref. [5]; on opening it, it does not address device-to-device correction, so this item is unverified judgement, see C-011) | ad hoc | App. D |
| P-33 | Is the gap-versus-supercurrent relation used consistent with depairing theory for the geometry used, and is the measured Ic the depairing current? (benchmark: Clem and Kogan, PRB 86, 174521 (2012), C-007; Anthore et al., PRL 90, 127001 (2003), C-004) | ad hoc | Eq. (2), Eq. (E1) |
| P-34 | Is the model of magnon-to-quasiparticle conversion consistent with the spin Seebeck formula of the theory it extends? (benchmark: Kato et al., PRB 99, 144411 (2019), C-003) | ad hoc | Eq. (3) |

Card items dropped as not applicable: T-SPIN-RESONANCE 1-3 (no g-factor or spin counting), 7 (no spin-mixing conductance derived); T-TRANSPORT 2-4 (no resistivity or Hall analysis); T-LOW-NOISE-ELECTRONICS 1-4 and 8 are folded into P-28 as far as they apply; T-MODEL-FITTING 2, 3, 5, 7, 8 folded into P-29; T-REPRODUCIBILITY 3-7 (no batch comparison or interlaboratory claims); T-CRYOGENICS 1, 3-7 except as folded into P-31.

No user concerns (standard review).

The proposed benchmark for P-32 (paper ref. [5]) was opened (arXiv version) and does not discuss device-to-device correction; P-32 stays on the list as unverified judgement and the source is recorded as removed (C-011). The benchmarks for P-33 and P-34 were opened (C-003, C-004, C-007).

## Part B: Reference triage

Record check: all 41 references with DOIs were checked with `scripts/verify_citations.py` (input built from the reference list; DOIs found through Crossref searches). Result: 40 matches, 1 flagged mismatch. The flagged one, [31] Mühlschlegel, is a character-encoding artefact of the umlaut in the record; author, title, venue, volume and year match by hand. [19] was flagged for title not found because the extracted text hyphenates "magnet-superconductor"; it matches by hand. [22] (Sov. J. Low Temp. Phys.) has a DOI, 10.1063/10.0030039, and matches.

Notices found on records: [13] Han et al., APL 125, 020501: publisher's note (doi:10.1063/5.0231577); [16] Jeon et al., PRX 10, 031020: a correction relation on the record; [39] Serha et al., npj Spintronics 2, 29: correction (doi:10.1038/s44306-025-00073-4). None of these references carries a claim of this paper on its own beyond background or a single attribution ([39]); no notice is a retraction.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [29] Bardeen, RMP 34, 667 (1962) | Theoretical basis: source of Eq. (2) (gap vs current) and Eq. (E1) | Sec. V; App. E | matches | none | high |
| [20] Jeon et al., ACS Nano 14, 15874 (2020) | Main support: magnons excite quasiparticles in Nb on YIG; ISHE origin of Fig. 2b; model extended | Secs. I, III, V, VI | matches | none | high |
| [33] Kato et al., PRB 99, 144411 (2019) | Theoretical basis: coherence factor and form of Eq. (3) | Sec. V | matches | none | high |
| [23] Anthore et al., PRL 90, 127001 (2003) | Support: supercurrent suppresses the gap | Sec. I | matches | none | high |
| [22] Kupriyanov and Lukichev, Sov. J. LTP 6, 210 (1980) | Support: supercurrent suppresses the gap (pair-breaking current) | Sec. I | matches | none | high |
| [21] Jeon et al., ACS Nano 15, 16819 (2021) | One of several supports for magnon-induced quasiparticles | Secs. I, III | matches | none | medium |
| [34] Cornelissen et al., PRB 94, 014412 (2016) | Source of a number: delta-mu ~1-10 ueV | Sec. V | matches | none | medium |
| [35] Shan et al., PRB 94, 174437 (2016) | Source of a number: delta-mu range | Sec. V | matches | none | medium |
| [24] Goennenwein et al., APL 107, 172405 (2015) | Support: 1omega signal absent at low T; fit form | Sec. II | matches | none | medium |
| [25] Cornelissen et al., PRB 94, 180402 (2016) | Support: low-T reduction of interface spin conductance | Sec. II | matches | none | medium |
| [28] Xiao and Chien, PRL 76, 1727 (1996) | Support for a hedged interpretation (exchange field lowers Tc) | Sec. III | matches | none | medium |
| [26] Minhaj et al., PRB 49, 15235 (1994); [27] Il'in et al., Physica C 470, 953 (2010) | Comparison: Tc of thin Nb | Sec. III | matches | none | medium |
| [19] Bobkova et al.; [32] Inoue et al. | Theoretical basis (one of several) for Eq. (3) | Sec. V | matches | none | medium |
| [30] BCS; [31] Mühlschlegel | Source of Delta0(T) interpolation | Sec. V | matches | none | low |
| [39] Serha et al., npj Spintronics 2, 29 (2024) | Support: GGG raises low-T damping | App. A | matches | correction | low |
| [41] Chumakov et al., PRB 71, 014410 (2005) | Method: Oersted field calculation | App. C | matches | none | low |
| [36]-[38], [40] | Methods (FMR lineshape, Kittel, damping, SSE) | App. A, B | matches | none | low |

Background, low priority, record checked and matching: [1]-[18] (with notices on [13] and [16] as noted above).

### Incomplete or placeholder citations

None. Every bracketed citation has an entry. The Fig. 7 caption contains overlapping text in the extracted layer ("3.75 x 10^9" under "7.5 x 10^9 A/m^2"); the rendered caption reads 7.5 x 10^9 A/m^2, which is correct for 1.5 mA (Q-14).

### Relevant work not cited

- J. R. Clem and V. G. Kogan, "Kinetic impedance and depairing in thin and narrow superconducting films", PRB 86, 174521 (2012) (C-007). A reader would expect a treatment of how the gap depends on current up to the depairing current, and of when a film carries a uniform current; this work gives both for dirty thin films and shows that in Ginzburg-Landau theory the reduced order parameter stays at or above √(2/3) ≈ 0.82 of its zero-current value up to the depairing current, unlike Eq. (2).

### Reading list for Phase 4 (provisional; fixed in Phase 2)

[29], [20], [33], [23], [22], plus [34] (source of the delta-mu range used to argue insensitivity).
