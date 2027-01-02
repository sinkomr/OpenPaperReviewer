# Review of "Topological insulator single-electron transistors for charge sensing applications"

| | |
|---|---|
| Paper | arXiv:2603.24220v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single-electron transistors etched from BiSbTeSe2 nanowires, Coulomb-resonance jumps that move with an axial magnetic field, and a trap model for them. The central observations hold, and the deposited raw data reproduce them: Coulomb blockade, shifts near half a period, and a straight shift line that runs over the whole measured gate range. No finding is Critical. Two problems are Major: the Zeeman assignment has no independent test, and "sensitive charge detector" and "easily integrable" go beyond what is measured. Among the Minor findings, the lever arm of one trap is wrong by a factor of 18 through inverted arithmetic, and the evidence does not place the trap inside the wire.

**In plain language.** The authors built very small electronic switches that respond to single electrons and saw them react to a stray charge nearby, even in a magnetic field. That part is well supported. Some numbers computed from the data are wrong, and the explanation of what the stray charge is remains open. The devices have not yet been shown to work as sensors for anything chosen on purpose.

## 2. What the paper establishes

- Coulomb blockade with diamonds in four devices, with a single gate period in Device 1 (A-01, A-03, A-06), and side-gate action (A-08).
- In Device 1, resonance jumps of up to about half a period that move with axial field in both directions (B-01, B-02). The region-1 line is followed by the raw data from 0 to 290 mV (B-03). A second device read out over the same sweeps shows no jump along it, a control that strengthens the result.
- The jumps are consistent with charging of a nearby trap whose energy depends on field (C-01, C-02, C-06), with island coupling far above gate coupling (E-01).
- A master-equation model with a trap reproduces the main features qualitatively (D-01); the trap-2 lever arm follows from its slope under the stated assumptions (C-05).
- Blockade persists to 5.5-6 T in two devices, and the SET responds to a strongly coupled charge (F-01, F-03). Earlier cited TI devices were not studied in a field (F-05).
- Raw data, notebooks and simulation code are deposited, which made these checks possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Zeeman identification not independently tested (C-03)

The lever arm is obtained from the field slope by assuming g = 2, so any linear shift fits. The reference used for the method fixes the lever arm from the signature width first [C-001]. Orbital shifts in the wire are not discussed. The linear shift and its sign are solid; their cause is a plausible hypothesis, as the abstract's "consistent with" allows but Secs. II B-C state as fact. Resolve with α from bias spectroscopy of the trap lines (then g is an output) or with field-angle dependence.

#### I-2: Sensing and integration claims exceed the measurements (F-02, F-04)

The detected object is an accidental trap producing shifts up to half a period. No charge noise, sensitivity, bandwidth or deliberate target is reported, and no SET is combined with a TI-superconductor structure. What is shown: a field-tolerant SET that responds to a strongly coupled charge.

## 4. Minor and cosmetic points

- **Trap-1 lever arm is inverted (C-04, E-04).** Eq. 1 with g = 2 gives αt = (57.9 µV/T)(4.2 T/V) = 2.4×10⁻⁴. The paper prints 1.38×10⁻⁵, which is 57.9×10⁻⁶ divided by 4.2; the SI's formula S21 gives 2.4×10⁻⁴. The "4 µeV" for a 290 mV sweep is about 70 µeV: a factor of about 6 below the model trap energy of 0.40 meV, not two orders of magnitude. The slope agrees with the raw data, and the Discussion's conclusion that only part of the trap spectrum is accessed still holds.
- **Trap location is not determined (E-02).** A back gate 300 nm away couples weakly to any charge beside the island, so strong island-to-gate asymmetry does not favour the wire over the AlOx barrier; the fitted model (tunnel coupling to the source, Cc ≈ Cts) is what a trap between lead and island would give. The paper itself says the location cannot be determined unambiguously.
- **Occupation of trap 2 (C-07).** The two shifts move in opposite directions. Under Zeeman with g > 0 this means one trap receives its first electron and the other its second [C-001], not "single occupation" of both. The lever arms are unaffected.
- CΣ ≈ 243 aF and α ≈ 0.13 should be about 0.47-0.5 fF and 0.067 (A-04, A-05). Table S1's EC = 0.34 meV should be 0.17 meV; the code uses 0.153 meV (D-04).
- Gate periods of the four devices span 0.96-5.1 mV and yield is unstated (A-02). The 26.3 aF estimate lacks thickness and ε (A-07).
- Device 3 shows much weaker shifts than Device 1, not "the same" (B-04).
- Trap-1 shift: 2.3 mV in the text, about e/5 in the Fig. 2 caption, 0.9-2.2 mV from raw data (B-05).
- The two region-2 lines share one slope set by hand (B-06); parallel lines mean an offset jump, not a lever-arm change (B-07).
- "Accurately reproduces" is qualitative: at 5.4 T the simulated suppression sits about 5 mV below the measured one (D-02). "Confirms" the model is too strong (D-03).
- The 60 nm puddle size rests on a parallel-plate model that does not apply (E-03); two different traps do not show multiple occupancy (E-05).
- "Always" find trap-free regions, and side-gate "independent calibration", are not shown (F-06, F-07).
- Wording: "∼ 46.5 meV" for the trap degeneracy should be mV (p. 4); "in-plane" and "axial" field are used for the same direction; main text n ≤ 9 against n ≤ 10 in the SI; the SI says βt from region 1, Table S1 from trap 2; reference [13] is dated 2025 against a 2024 arXiv record.

## 6. References

[17] and [18] support the statement that those devices were not studied in a field. [29] supports ε ≈ 200 and [30] the 40-50 nm length scale. [23] supports the form of the analysis in part: its independent lever arm and its occupation-sign rule are not carried over. All five were read as arXiv versions.

## 7. Methods

The gate-period analysis, the repeated observation of the jumps and the data and code deposit are sound. Gaps: unclosed capacitance bookkeeping, hand-set slopes without uncertainties, no independent lever arm, agreement with simulation judged by eye, no sensitivity measurement (topics 1-7 of the methods file).

## 8. What would settle the open questions

Smallest set for the Major issues: (1) extract αt from bias spectroscopy of the trap lines, for both traps, then test g and occupation; (2) measure charge noise on a Coulomb flank and state the sensitivity, or reword the sensing claims; show or reword the integration claim.

Further: correct the trap-1 αt and the energies that follow; map trap lever arms to back gate, side gate and bias; field-angle dependence; up and down sweeps; the second channel shown as a control; fitted lines with uncertainties; a device table; a co-fabricated sensor-target device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Coulomb diamonds, single-electron transport | established |
| B-01: shifts up to about e/2 | established |
| B-02: field moves the shifts | established |
| C-01: consistent with a Zeeman shift | established |
| D-01: simulations reproduce observations | established |
| F-01: shifts reflect sensitivity to nearby charge | established |
| F-02: sensitive detectors, suited to integration | established in part |
| F-03: field-compatible charge sensing devices | established |
| F-04: easily integrable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coulomb diamonds | 1 | Supported | none | High |
| A-02 | Reproducibility | 2 | Partially Supported | Minor | High |
| A-03 | Single charging energy | 1 | Supported | none | High |
| A-04 | Total capacitance | 1 | Contradicted | Minor | High |
| A-05 | Back-gate lever arm | 1 | Contradicted | Minor | High |
| A-06 | Gate capacitance | 1 | Supported | none | High |
| A-07 | Geometric capacitance | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Side-gate action | 1 | Supported | none | High |
| B-01 | Shifts up to e/2 | 2 | Supported | none | High |
| B-02 | Field moves the shifts | 2 | Supported | none | High |
| B-03 | Traced to zero field | 2 | Supported | none | High |
| B-04 | Second device | 2 | Partially Supported | Minor | Medium |
| B-05 | Trap-1 shift size | 1 | Partially Supported | Minor | Medium |
| B-06 | One trap, two lines | 2 | Unsupported | Minor | Medium |
| B-07 | Lever-arm change | 2 | Contradicted | Minor | High |
| C-01 | Consistent with Zeeman | 2 | Supported | none | Medium |
| C-02 | Charging of a trap | 2 | Supported | none | High |
| C-03 | Zeeman identification | 2 | Partially Supported | Major | Medium |
| C-04 | Trap-1 lever arm | 1 | Contradicted | Minor | High |
| C-05 | Trap-2 lever arm | 1 | Supported | none | Medium |
| C-06 | Deterministic charging | 1 | Supported | none | Medium |
| C-07 | Opposite spin in region 2 | 2 | Partially Supported | Minor | Medium |
| D-01 | Simulations reproduce observations | 2 | Supported | none | Medium |
| D-02 | Accurate reproduction | 2 | Partially Supported | Minor | High |
| D-03 | Model confirmed | 2 | Partially Supported | Minor | Medium |
| D-04 | EC in Table S1 | 1 | Contradicted | Minor | High |
| E-01 | Coupling to island dominates | 1 | Supported | none | High |
| E-02 | Trap inside the wire | 2 | Unsupported | Minor | Medium |
| E-03 | Puddle size | 2 | Unsupported | Minor | Medium |
| E-04 | Accessed energy range | 1 | Contradicted | Minor | High |
| E-05 | Multiple electrons | 2 | Unsupported | Minor | Medium |
| F-01 | Shifts reflect proximity charges | 2 | Supported | none | High |
| F-02 | Sensitive charge detector | 2 | Partially Supported | Major | High |
| F-03 | Field-compatible sensor | 2 | Supported | none | High |
| F-04 | Easy integration | 2 | Partially Supported | Major | Medium |
| F-05 | No earlier field study | 1 | Supported | none | Medium |
| F-06 | Trap-free regions | 2 | Partially Supported | Minor | Medium |
| F-07 | Side-gate calibration | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hofheinz et al. 2006 | full_text | confirmed |
| C-002 | Cho et al. 2012 | full_text | confirmed |
| C-003 | Jing et al. 2019 | full_text | confirmed |
| C-004 | Borgwardt et al. 2016 | full_text | confirmed |
| C-005 | Knispel et al. 2017 | full_text | confirmed |
| C-006 | Zenodo data and code 10.5281/zenodo.19098398 | full_text | confirmed |
| C-007 | Schoelkopf et al. 1998 | abstract | confirmed |

## Appendix C: Limits of this review

- Journal versions of [17], [18], [23], [29], [30] were not opened; arXiv versions were read. Schoelkopf et al. was read as an abstract only.
- Other references of the paper were checked as records, not for content.
- Notebooks were read, not run; checks on raw data used this review's own scripts, which are not part of the review folder. Their numbers (jump positions, steps, peak periods, diamond heights) carry the choices of window and threshold stated in the claim blocks.
- Nanowire thickness is not given, so orbital-effect scales and the geometric capacitance are estimates.
- Sweep history and unpublished data could change C-03 and E-02.
