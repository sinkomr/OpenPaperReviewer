# Phase 5: Methods

## Topic 1: Establishing the magnetic states

**What the paper does.** Infers parallel, antiparallel and domain states from field history and the resonance itself (pp. 4-6).

**What standard practice requires.** An independent magnetic measurement; on similar Nb/Co stacks, M(H) and reversal-curve analysis were used [C-001].

**Assessment.** Gap: no magnetometry of these films. The label "AP" is applied to a 30 mT remanent state that the paper also describes as a domain state.

**Claims affected.** A-01, A-02, C-04, C-05, C-07, C-09, A-05.

**What would close it.** M(H) with minor loops on co-deposited films; MFM or neutron reflectometry.

## Topic 2: Field-history protocols

**What the paper does.** Saturate, apply B*, read at zero field (Figs. 4, 7); alternating pulses of growing size (Fig. 5).

**What standard practice requires.** Protocols that isolate the variable claimed, with repeats.

**Assessment.** Sound in design: zero-field readout, both polarities, and the alternating-pulse run is a real test of the interpretation. Gap: its outcome (little polarity dependence) is not carried into the abstract, and no toggling between two fixed fields is shown.

**Claims affected.** A-02, C-09.

**What would close it.** Repeated ±B toggling at 3-5 mT.

## Topic 3: Microwave measurement and fitting

**What the paper does.** VNA transmission, 6.3 K background subtracted, asymmetric Lorentzian fit [41, 42]. Supplement: "2 mW" applied, -20 dB of attenuators.

**What standard practice requires.** A stated power at the device and a check that fres does not depend on it; kinetic inductance is nonlinear in drive [C-005].

**Assessment.** Fits follow the data (Figs. 2a, S1a). Gap: about -17 dBm at the chip if only the 20 dB applies, a high level for thin-film resonators, with no power sweep. A background taken at 6.3 K is below the Nb reference's transition, so it is not a resonance-free background for that sample if used there. Power dependence is unlikely to create the history effect but could bias small differences.

**Claims affected.** A-03 (caveat).

**What would close it.** Power sweep; background description per sample.

## Topic 4: Uncertainty, stability and replication

**What the paper does.** No uncertainty, repeatability or temperature stability is given. One resonator per type is shown, two for Al-capped.

**What standard practice requires.** Repeated readings and several devices for comparative and reproducibility statements.

**Assessment.** Gap. From Fig. 6a, fres moves about 28 MHz/K near 2.5 K, so 0.5 MHz is about 18 mK. The Nb control, nearly temperature-independent there, would not reveal temperature drift.

**Claims affected.** A-04, C-09, D-04 to D-07, D-09.

**What would close it.** Repeated-reading scatter, thermometer log, several resonators per stack.

## Topic 5: Controls

**What the paper does.** A Nb resonator and an Al-free multilayer.

**Assessment.** Sound: both controls are informative and were run with the same protocol. Gap: Nb does not test ferromagnet-induced vortices or thickness effects; the Al-free set is a single device with erratic response.

**Claims affected.** B-02, D-10, A-04.

**What would close it.** Matched-thickness nonmagnetic film; more Al-free devices.

## Topic 6: Modelling

**What the paper does.** Usadel equations, kinetic inductance and LC formula, all written out (Suppl.).

**Assessment.** The model is stated clearly. Gap: fitting procedure, fixed versus free parameters and uncertainties are not given; splitting disagrees near 4 K; γB differs from the Tc fit.

**Claims affected.** A-05, D-01, D-08.

**What would close it.** Code or a parameter table; splitting plotted against T.

## Topic 7: Availability

**Assessment.** Gap: no data or code statement. Supplement is supplied and complete for what the text cites.

**Claims affected.** None directly.

**What would close it.** Deposit of S21 traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Procedure detail | departs | Topics 3, 6 |
| P-3 | Uncertainties | departs | Topic 4 |
| P-4 | Calibration and stability | not enough detail to tell | Topic 4 |
| P-5 | Control with effect absent | complies | Topic 5; D-02 |
| P-6 | Alternatives tested | departs | D-10, C-07 |
| P-7 | Background subtraction | not enough detail to tell | Topic 3 |
| P-8 | Evidence proportionate | departs | A-06, A-05 |
| P-9 | Conclusions match results | departs | A-02, A-04 |
| P-10 | Values beyond limits | departs | C-03 |
| P-11 | Consistency of numbers | departs | C-02, C-05, C-09, D-04 |
| P-12 | Derived numbers recompute | departs | B-03, A-03 recompute; B-04, D-05 do not |
| P-13 | Figures match text | departs | C-08, C-10, D-04 |
| P-14 | Separate data distinct | complies | by eye, Figs. 3-7, S2, S3 |
| P-15 | Sample numbers and repeats | departs | Topic 4 |
| P-16 | Effects against scatter | departs | A-04, D-05 |
| P-17 | Drive-power independence | not enough detail to tell | Topic 3 |
| P-18 | Magnetic states established | departs | Topic 1 |
| P-19 | Orientation versus demagnetization | departs | Topic 2; A-02 |
| P-20 | γ and Meff consistent | departs | C-03 |
| P-21 | Model predicts splitting | departs | Topic 6; A-05 |

## Effect on verdicts

No verdict changed.
