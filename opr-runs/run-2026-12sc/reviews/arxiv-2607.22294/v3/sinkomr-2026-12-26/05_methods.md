# Phase 5: Methods deep-dive

## Topic 1: Resonator loss fitting

**What the paper does.** Circle fits (§II.C), then Eq. (1) fitted to Qi(n); dashed curves in Fig. 2; QTLS,0 and nc quoted (§III.B).

**What standard practice requires.** TLS loss with its thermal factor and saturation law, a separate power-independent term, stated filling factor and uncertainties [C-001].

**Assessment.** Gap in reporting. Eq. (1) lacks the residual term, and its square-root law does not reproduce the plotted curves even with all parameters free; they behave like a saturation law with exponent about 0.15 (B-05). Refitting that way recovers the quoted QTLS,0 approximately and the contrast in nc (B-06, B-07). No uncertainties.

**Claims affected.** B-05, B-06, B-07, D-03, D-04.

**What would close it.** State the fitted function; report β, residual loss, nc, F·δ with uncertainties and correlations, per resonator.

## Topic 2: Replication and statistics

**What the paper does.** Twelve resonators designed per chip (§II.C); Fig. 2 pools points; no count of chips or resonators, no spread.

**What standard practice requires.** Numbers of chips and resonators and the spread between them [C-001].

**Assessment.** Gap. The fourfold separation is large compared with point scatter and is likely to survive, but chip-to-chip variation is untested.

**Claims affected.** B-01, B-02, B-03 (caveat only), D-01.

**What would close it.** Per-resonator single-photon Qi with mean and interval; a second chip of each stack.

## Topic 3: Attribution of loss to an interface

**What the paper does.** Compares three stacks (§III.B).

**What standard practice requires.** Participation-ratio modelling or a geometry series to separate interfaces [C-002] [C-001].

**Assessment.** Gap, partly offset by a sound design element: the buffer changes the lower side of the stack while keeping the 200 nm Ta top surface of TaN/Ta. It also changes the TaN growth surface and the etched sidewall.

**Claims affected.** D-01, D-02, D-04, D-05.

**What would close it.** CPW width/gap series; surface treatment of substrate–air and metal–air; nitrogen and non-nitrogen interface controls.

## Topic 4: Microscopy

**What the paper does.** One cross-section each of TaN/Ta and Ta/TaN/Ta; HRTEM and qualitative EELS (Fig. 3).

**What standard practice requires.** Matched imaging conditions, more than one field, quantitative strain or composition (unverified judgement, P-11, P-12).

**Assessment.** Sound for layer sequence and for where nitrogen sits. Gap for defect identification, matched conditions, the missing TaN-only sample and the overview scale bars.

**Claims affected.** C-01, C-03, C-05, C-06, D-05.

**What would close it.** Corrected scale bars, matched-zone-axis images, geometric phase analysis, EELS line profiles, TaN-only lamella.

## Topic 5: Films and transport

**What the paper does.** AFM, GI-XRD, four-point R(T) with two sweep directions (§II.B, Fig. 1).

**What standard practice requires.** Consistency between quoted resistivities and measured resistance.

**Assessment.** Mostly sound: phases and Tc are clearly shown and thermal lag was checked. Gap: the Ta resistivity does not follow from Fig. 1(d); the offset below Tc is unexplained; the phase of the 10 nm buffer is not measured.

**Claims affected.** A-06.

**What would close it.** Room-temperature resistances and bar dimensions; XRD or diffraction on a 10 nm Ta film on Si.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results, or a reason (C-AVAILABILITY).

**Assessment.** Gap. Fig. 2 points and fit code would settle Topic 1 directly.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Deposit per-resonator S21 fits and the fitting script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 2 |
| P-3 | Controls and alternatives | departs | Topic 3; D-01, D-05 |
| P-4 | Fit repeatable | departs | Topic 1; B-05 |
| P-5 | Evidence proportionate, independent | departs | C-06, D-05 |
| P-6 | Values and scale bars agree | departs | A-06, C-01 |
| P-7 | Chips, resonators, spread | not enough detail to tell | Topic 2 |
| P-8 | Full loss model reported | departs | Topic 1 |
| P-9 | Participation or geometry series | departs | Topic 3 |
| P-10 | Qi with Qc and spread | departs | B-01, B-08, Topic 2 |
| P-11 | Matched HRTEM conditions | departs | C-03, C-05 |
| P-12 | Nitrogen separated from disorder | departs | D-05 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 changes are logged in 07_verification.md).
