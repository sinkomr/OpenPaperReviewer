# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards whose "Applies when" line matches:

| Card | Path | Why it applies |
|---|---|---|
| CL-SUPERCONDUCTIVITY | `physics/condensed-matter/superconductivity.md` | SC claimed from a resistance drop, critical current and critical field |
| T-TRANSPORT | `physics/condensed-matter/transport.md` | Rxx, Rxy, I–V, Hall data |
| CL-PHASE-TRANSITIONS | `physics/condensed-matter/phase-transitions.md` | first-order transition from hysteresis; BKT transition |
| CL-EXOTIC-GROUND-STATES | `physics/condensed-matter/exotic-ground-states.md` | spin-polarized insulator, quarter metal, symmetry-broken Chern insulator at ν = 1/2 |
| T-QUANTUM-OSCILLATIONS | `physics/condensed-matter/quantum-oscillations.md` | degeneracy from oscillation periods |
| T-QUANTUM-TRANSPORT | `physics/condensed-matter/quantum-transport.md` | quantized Hall plateaus; Fraunhofer-like interference |
| CL-TOPOLOGICAL-INSULATORS | `physics/condensed-matter/topological-insulators.md` | QAH states, Chern number from calculation |
| T-VAN-DER-WAALS | `physics/condensed-matter/van-der-waals-materials.md` | twisted graphene moiré stacks; claims rest on stacking and twist angle |
| T-FIELD-EFFECT-DEVICES | `physics/condensed-matter/field-effect-devices.md` | density tuned by solid dual gates; gate-sweep hysteresis |
| T-CRYOGENICS-THERMOMETRY | `physics/methods/cryogenics-thermometry.md` | mK measurements; Tc, TBKT |
| T-MODEL-FITTING | `physics/methods/model-fitting.md` | GL linear fits, power-law BKT fit, Hall-slope fits |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `physics/methods/reproducibility-across-samples.md` | claims rest on one device (D1) with others in SM; twist-angle comparison across devices |

Techniques used without a card: BKT analysis of 2D superconductors, Pauli-limit estimates, Ginzburg–Landau coherence length from B⊥c(T), and Fraunhofer-type interference in moiré superconductors. Ad hoc items P-63 to P-66 cover them. Continuum-model band calculations are not DFT, so `first-principles-evidence.md` was not selected; P-45 covers the calculated Chern number.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all figures; data statement p. 6 |
| P-2 | Is analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Hall filling, GL fits, continuum model |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Tc, TBKT, ξGL, θ, D ranges |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | ξGL, νH |
| P-5 | Is calibration described (twist angle, field alignment, density)? | C-UNCERTAINTY 3 | θ, B//, n, D |
| P-6 | Is there a control comparison in which the effect should be absent? | C-CONTROLS 1 | D2 (2+ABA); SC normal state |
| P-7 | Were steps taken to stop expectations shaping data (blinding, pre-set analysis)? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | SC, spin polarization, ξ interpretation |
| P-9 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | tier-3 claims, if any |
| P-10 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | SC, CIs |
| P-11 | Does each abstract/conclusion statement match a result in the body, no stronger? | C-EVIDENCE 3 | abstract, conclusions |
| P-12 | Does any value lie beyond an established limit, and is it accounted for? | C-EVIDENCE 4 | Pauli limit |
| P-13 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | symmetrization, background subtraction, Hall fits |
| P-14 | Are unprocessed data shown or available for headline results? | C-PROCESSING 2 | Fig. 3(e), Fig. 4 |
| P-15 | Do features survive reasonable changes in processing parameters? | C-PROCESSING 3 | 0.45–0.55 RN thresholds; fit windows |
| P-16 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | D1–D5 |
| P-17 | Are analysis choices (representative traces, which ν/D) disclosed? | C-STATISTICS 3 | Fig. 2(e), 3(e) |
| P-18 | Does scatter match the measurement? | C-STATISTICS 4 | Fig. 2(c), 3(f) |
| P-19 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Tc, ξ, B⊥c |
| P-20 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | ξ from B⊥c; Streda C; Pauli limit |
| P-21 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2(e) "Fraunhofer-like"; Fig. 2(d) |
| P-22 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2–4 |
| P-23 | Does four-terminal resistance fall to zero within a stated resolution; residual given? | CL-SUPERCONDUCTIVITY 1 | Fig. 2(b) |
| P-24 | Is diamagnetic shielding/flux expulsion shown? | CL-SUPERCONDUCTIVITY 2 | SC claim |
| P-25 | Is there a bulk thermodynamic signature at Tc? | CL-SUPERCONDUCTIVITY 3 | SC claim |
| P-26 | Which criterion defines each Tc; do probes agree? | CL-SUPERCONDUCTIVITY 4 | Tc, TBKT |
| P-27 | Do field and current suppress the transition, with criteria stated? | CL-SUPERCONDUCTIVITY 5 | Fig. 2(e),(f); 3(f) |
| P-28 | Is the SC shown to come from the claimed phase (not contacts or gates)? | CL-SUPERCONDUCTIVITY 6 | SC pocket |
| P-29 | Which contacts carry current and sense voltage; are contacts ohmic? | T-TRANSPORT 1 | all transport |
| P-30 | How was R converted to ρ (geometry factor)? | T-TRANSPORT 2 | Fig. 4 ρxx, ρxy |
| P-31 | How was Hall signal separated from offsets? | T-TRANSPORT 3 | Fig. 3(h),(i), Fig. 4 |
| P-32 | Which model converts Hall data to carrier density; single-carrier assumption tested? | T-TRANSPORT 4 | νH − ν0 |
| P-33 | Is current flow uniform; do results depend on contact pairs? | T-TRANSPORT 5 | residual resistance; CIs |
| P-34 | What excitation was used and is the result independent of it? | T-TRANSPORT 6 | Tc, Ic |
| P-35 | Is the order parameter named and measured? | CL-PHASE-TRANSITIONS 1 | isospin polarization |
| P-36 | What fixes the order of the transition; is hysteresis shown to belong to the sample? | CL-PHASE-TRANSITIONS 4 | Fig. 3(b),(c) |
| P-37 | Is the transition width intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | SC transition |
| P-38 | Is disorder tested as the source of features attributed to an exotic state? | CL-EXOTIC-GROUND-STATES 4 | residual resistance; twist comparison |
| P-39 | For a claimed charge order, is the modulation shown? | CL-EXOTIC-GROUND-STATES 7 | "symmetry-breaking" CI at ν = 1/2 |
| P-40 | Are oscillations shown with background, field window and number of periods? | T-QUANTUM-OSCILLATIONS 1 | Fig. 3(e) |
| P-41 | Which degeneracies are assumed in deriving density/degeneracy from frequency? | T-QUANTUM-OSCILLATIONS 4 | g ≈ 1, g = 4 |
| P-42 | Is quantized Hall resistance shown with vanishing ρxx, several contact pairs, current and temperature stated? | T-QUANTUM-TRANSPORT 2 | Fig. 4 |
| P-43 | Does an interference period agree with an enclosed area, and are oscillations separated from fluctuations? | T-QUANTUM-TRANSPORT 3 | Fig. 2(e) |
| P-44 | Is QAH quantized at zero field with vanishing ρxx, linked to magnetization, with temperature, current and accuracy stated? | CL-TOPOLOGICAL-INSULATORS 8 | Fig. 4(e) |
| P-45 | What establishes the invariant; calculation method and stability? | CL-TOPOLOGICAL-INSULATORS 1 | continuum model, Chern numbers |
| P-46 | How was layer number determined? | T-VAN-DER-WAALS 1 | bilayer and trilayer |
| P-47 | How were twist angle and stacking order determined in the finished device? | T-VAN-DER-WAALS 2 | D1–D5 |
| P-48 | How homogeneous are twist angle and strain? | T-VAN-DER-WAALS 3 | D1 |
| P-49 | Are bubbles and wrinkles located relative to the channel? | T-VAN-DER-WAALS 4 | D1 |
| P-50 | Is the dielectric environment stated and the same where compared? | T-VAN-DER-WAALS 8 | D1 versus D5 |
| P-51 | Are forward/backward gate sweeps shown with sweep rate stated? | T-FIELD-EFFECT-DEVICES 3 | Fig. 3(b),(c) |
| P-52 | How was carrier density obtained, and do capacitance and Hall agree? | T-FIELD-EFFECT-DEVICES 5 | n, ν axes |
| P-53 | Is gate leakage small? | T-FIELD-EFFECT-DEVICES 4 | all gate maps |
| P-54 | Which thermometer and calibration give each temperature? | T-CRYOGENICS-THERMOMETRY 1 | 10 mK–1.5 K |
| P-55 | Is the electron temperature measured? | T-CRYOGENICS-THERMOMETRY 3 | Tc, TBKT, Ic |
| P-56 | Are lines filtered against RF heating? | T-CRYOGENICS-THERMOMETRY 5 | residual resistance, Ic |
| P-57 | Is thermometry corrected in magnetic field? | T-CRYOGENICS-THERMOMETRY 6 | B⊥c(T) at B// = 2 T |
| P-58 | Is the model form stated and justified? | T-MODEL-FITTING 1 | GL linear form; V ∝ I³ |
| P-59 | Which parameters/ranges were fixed (fit above 40 mK) and how do results change? | T-MODEL-FITTING 6 | ξ fits |
| P-60 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | ξ, νH |
| P-61 | How many devices were made, measured and showed the effect? | T-REPRODUCIBILITY 1 | SC (D1, D3), CIs (D1, D3–D5) |
| P-62 | Is variation between devices related to measured properties of each device? | T-REPRODUCIBILITY 3 | θ-dependence D1 versus D5 |
| P-63 | Is the Pauli limit computed with a stated formula, g-factor and Tc, and compared with the highest B// at which SC is seen? | ad hoc; benchmark: ref. [47] [C-002] states BP ≈ 1.25 kBTc/μB | D-01 |
| P-64 | Is TBKT obtained from the temperature at which the I–V exponent reaches 3, with the exponent shown versus T and an uncertainty, and is the analysis treated as tentative where the resistance does not vanish? | ad hoc; benchmark: ref. [41] [C-004] calls the V ∝ I³ fit "tentative" | B-06 |
| P-65 | Is a claimed Fraunhofer-like/phase-sensitive pattern shown as periodic side lobes in Ic(B⊥), with the period related to an area? | ad hoc; benchmarks: [C-004] (periodic Ic oscillations), [C-002] (diamond versus side lobes) | B-08 |
| P-66 | Is ξGL from B⊥c(T) interpreted with clean/dirty limit, Fermi-surface changes and B// orbital or misalignment effects considered before reading it as pair size or coupling strength? | ad hoc; benchmark: Tinkham, Introduction to Superconductivity [C-008] (unverified judgement: not opened) | D-04 |

Dropped card items (plainly do not apply): C-STATISTICS 2 (no significance tests); CL-PHASE-TRANSITIONS 2, 3, 5, 6 (no crossover/scaling/QCP claims; bulk thermodynamics is covered by P-25); CL-EXOTIC-GROUND-STATES 1, 2, 3, 5, 6, 8; T-QUANTUM-OSCILLATIONS 2, 3, 5–8; T-QUANTUM-TRANSPORT 1, 4–7; CL-TOPOLOGICAL-INSULATORS 2–7; T-VAN-DER-WAALS 5–7; T-FIELD-EFFECT-DEVICES 1, 2, 6–8 (no mobility/threshold extraction, no electrolyte gating); T-CRYOGENICS-THERMOMETRY 2, 4, 7; T-MODEL-FITTING 2–5, 8; T-REPRODUCIBILITY 2, 4–7.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 57 references that have a DOI (resolved through Crossref bibliographic search) or an arXiv identifier. Ref. [40] (a textbook) has neither. For the 11 arXiv references the script reports "mismatch" only on the year, because the paper's reference text gives no year; first author and title agree for all 11, so they are recorded as matches.

### References that claims lean on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [34] Dong et al., arXiv:2507.09908 | comparison/benchmark: C = 3 at ν = 1, C = −3 at ν = 3 at 1.3°–1.5°; source of "correlated insulators at ν = −2" | p. 2 (twice), p. 4 | matches | none found | high |
| [47] Waleffe et al., arXiv:2609.30202 | comparison: related study on the same system (Note added); bears on novelty claims | p. 5 | matches | none found | high |
| [24] Huo et al., arXiv:2609.12504 | one of several supports for Pauli-limit deviation in RMG; bears on novelty of SC + high-C coexistence | p. 1 | matches | none found | high |
| [41] Cao et al., Nature 556, 43 (2018) | basis of method (BKT from Vxx ∝ I³) | p. 3 | matches | none found | medium |
| [40] "T. Michael", Introduction to Superconductivity (Courier, 1996) | basis of method (BKT) | p. 3 | not checked by script (no identifier); the author of the book with this title and edition year is M. Tinkham (OpenAlex record of a 1997 book review, metadata only) | n/a | medium |
| [3] Zhou et al., Nature 598, 429 (2021) | one of two supports for "hysteresis ⇒ first-order"; quarter-metal concept | p. 1, p. 3 | matches | author correction (affiliations only), doi:10.1038/s41586-021-04181-z | medium |
| [42] Liu et al., PRX 13, 031015 (2023) | one of two supports for "hysteresis ⇒ first-order" | p. 3 | matches | none found | medium |
| [39] Dong et al., Chin. Phys. Lett. 43, 060716 (2026) | comparison: stacking dependence at larger angles | p. 2 | matches | none found | medium |
| [43] Xia et al., Nature 650, 585 (2026); [44] Guo et al., Nature 652, 622 (2026) | comparison: U/t competition in twisted WSe2 | p. 5 | matches | none found | medium |
| [45], [46] (cuprate reviews) | comparison/background for U/t | p. 5 | matches | none found | low |
| [33] Ledwith et al., PRL 128, 176404 (2022) | one of several supports (theory of high-C flat bands) | p. 2 | matches | none found | low |

### Background references (low priority)

[1], [2], [4]–[23], [25]–[32], [35]–[38], [45], [46], [48]–[58]: records match. Notices: [2] publisher correction (doi:10.1038/s41586-020-2237-5); [7] author correction (doi:10.1038/s41565-024-01604-6); [35] erratum (doi:10.1103/xyq4-kr2k, found by Crossref search); [52] erratum (doi:10.1063/1.4745859). None of these background references carries a claim the review depends on.

### Incomplete or placeholder citations

- [17] and [57] are the same work (Guo et al., arXiv:2511.17423), listed twice.
- [40] gives the author as "T. Michael"; the book with this title, publisher and year is by M. Tinkham (metadata only, unverified).
- [48]–[58] are not cited in the main text; presumably cited in the Supplementary Materials that were not supplied.
- arXiv references are given without year.

### Relevant work not cited

None identified beyond what the paper cites. The two closest works, [24] and [47], are cited, [47] only in the Note added.
