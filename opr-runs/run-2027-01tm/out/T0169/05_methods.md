# 05 Methods

## Topic 1: Current-pulse switching protocol and symmetry

**What the paper does.** 5 ms pulses, 20 s wait, 1 uA readout, in-plane field; loops at several Hx including zero and both signs (p.6-8, Figs. 2, 3).

**What standard practice requires.** Bipolar, field-odd switching with no switching at zero field; Joule and magnetothermal effects considered [C-009].

**Assessment.** Sound for establishing SOT switching. Heating is treated only in the SI, with a pulse temperature of about 20 K taken from earlier work and compared with a Curie temperature of about 35 K that the SI's own loops do not show (hysteresis is gone by about 14 K, Figs. S4-S7). A 20 K excursion would then pass above the temperature range with remanence, so the switching is likely thermally assisted and set on cooling; this leaves the symmetry argument intact.

**Claims affected.** B-07.

**What would close it.** Curie temperature for each stack; pulse-width dependence.

## Topic 2: Reference state and normalization

**What the paper does.** Divides the switched Hall resistance by rho_yx(0) measured after pulsing (p.6-7).

**What standard practice requires.** A stated, reproducible reference state, ideally field-trained after pulsing [C-001].

**Assessment.** Gap. The history of that state is partly described; it changes with charging (rho_yx(0) 22.9 to 1.8 kOhm, Fig. S1), and Fig. 2 and Fig. 4i give different (340) ratios at nearly equal rho_yx(0). No Delta rho_yx in ohms is tabulated per state.

**Claims affected.** B-02, C-12.

**What would close it.** State the training step; report rho_yx(0), Delta rho_yx and gate voltage for every loop.

## Topic 3: Controls and comparisons for the mechanism

**What the paper does.** InP control for charging (Fig. S3); (043)/(340) inversion pair; gate sweeps (Fig. 4).

**What standard practice requires.** A control matched in everything but the claimed cause, and independent tuning of that cause [C-008].

**Assessment.** The inversion pair and the inclusion of an InP control are good design. The InP control differs in gate geometry, pulse range and field, and its switching is not analysed. No measurement tunes the top-bottom asymmetry independently.

**Claims affected.** C-05, C-08, C-09, E-01, E-02.

**What would close it.** Matched InP control; dual-gate devices.

## Topic 4: Replication and uncertainty

**What the paper does.** One device per stack on STO, one on InP; no uncertainties, no repeats.

**What standard practice requires.** Number of devices and spread, above all for differences of a few percentage points.

**Assessment.** Gap. Large contrasts (70 % against 16 %) survive it; the 4-12 point trends of Fig. 4f-i may not. The paper's own Fig. 2 against Fig. 4i difference for (340) is about 4 points.

**Claims affected.** C-12, E-04.

**What would close it.** Repeat loops and second devices with spread.

## Topic 5: Data and supplementary availability

**What the paper does.** Zenodo deposit [C-011]; SI with the published version [C-010].

**What standard practice requires.** Data behind main results, openly, with identifier.

**Assessment.** Sound: the deposit exists and is open (Maintext.zip, SI.zip). Origin .opju files need proprietary software or a third-party reader; they were not opened in this review. The arXiv version carries no SI.

**Claims affected.** none.

**What would close it.** Plain-text copies of the plotted data; SI attached to the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Same samples and values | departs | C-03, C-12; (340) ratios |
| P-2 | Derived numbers recompute | departs | A-05 (one angle); others agree |
| P-3 | Figures match text | departs | C-07, C-08 |
| P-4 | Separate panels differ | complies | no duplicated traces seen in Figs. 1-4, S1-S7 |
| P-5 | Independent lines of evidence | departs | E-02, D-01 |
| P-6 | Conclusions match results | departs | E-01 to E-04 |
| P-7 | Values beyond limits | complies | Hall values stay at or below h/e2 |
| P-8 | Control with effect absent | departs | E-01; Topic 3 |
| P-9 | Alternatives tested | departs | E-02, C-08, D-02 |
| P-10 | Processing and raw data | not enough detail to tell | symmetrization of pulse data not stated; Topic 5 |
| P-11 | Number of devices | departs | Topic 4 |
| P-12 | Uncertainty and scatter | departs | C-12 |
| P-13 | Selection choices disclosed | not enough detail to tell | C-12 |
| P-14 | Uncertainties stated | departs | Topic 4 |
| P-15 | Data in repository | complies | Topic 5 |
| P-16 | SOT symmetry and heating | complies | B-07; Topic 1 |
| P-17 | Current density or efficiency | departs | E-06 |
| P-18 | Defined reference state | departs | Topic 2 |
| P-19 | Gate dependence with gate stated | departs | E-03 |

## Effect on verdicts

No verdict changed.
