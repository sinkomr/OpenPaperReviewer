# Phase 5: Methods deep-dive

## Topic 1: Gain reference and noise check
**What the paper does.** Gain is S21(pump on) minus S21(pump off) (p. 7-8). NVR is shown at one operating point (Fig. 6a).
**What standard practice requires.** A reference that is flat across the band, such as the amplifier detuned or bypassed, or a demonstration that the pump-off response is flat; NVR with gain as in Ref. [4] [C-003].
**Assessment.** Gap. Fig. 4 shows pump-off absorption features of order 1-3 dB and fringes; no pump-off trace is shown for Fig. 6.
**Claims affected.** C-01, C-02, D-01.
**What would close it.** Pump-off and pump-on raw traces against a flux-detuned reference.

## Topic 2: Controls
**What the paper does.** Compares with single-SNAIL devices described in one sentence (p. 8).
**What standard practice requires.** A device that differs only in the feature under test; measured coupling rate κ, as tabulated in Ref. [30] [C-002].
**Assessment.** Gap: no identical-array control, no κ, no baseline data.
**Claims affected.** C-04, C-06, D-01, D-02, D-05, E-01.
**What would close it.** An R = 1 array with the same resonator and coupling, κ for every device.

## Topic 3: Microwave environment
**What the paper does.** Does not discuss line ripples, although Fig. 4 shows horizontal fringes.
**What standard practice requires.** Consider impedance ripple, which changes κ and the gain profile (Ref. [30]) [C-002].
**Assessment.** Gap. Fringe spacing read from a 600 dpi rendering of Fig. 4a: about 100-130 MHz (±20 MHz). For a cable with phase velocity 2×10^8 m/s this is an electrical length v/(2Δf) of 0.8-1.0 m.
**Claims affected.** D-01, D-03.
**What would close it.** Repeat with a different cable length or an attenuator at the amplifier port; structure from the line moves, structure from the chip does not.

## Topic 4: Spectroscopy fit
**What the paper does.** Tunes CJPA, α, β, R to the measured resonance curves (Sec. III A).
**What standard practice requires.** Report all fitted values with uncertainties.
**Assessment.** Sound as a fit to the data shown: the curves follow a demanding non-periodic pattern. CJPA, L, Ic and uncertainties are missing.
**Claims affected.** A-06, B-02, B-03.
**What would close it.** A parameter table.

## Topic 5: Gain model
**What the paper does.** Eqs. 7-10 with an assumed series-LC environment and a weighting Larray/LJ.
**What standard practice requires.** Elements derived from the device circuit; formulae consistent with the source, Ref. [36] [C-001].
**Assessment.** Gap: Eq. 9c has an extra factor 4; Eq. 8 and LM, CM, Cp, Zopt are not derived. The reproduction with numerator 1 matches the shapes of Fig. 3 approximately (flat-top width 123 MHz against about 140 MHz plotted), which indicates the curves were not computed with the printed factor.
**Claims affected.** A-02, A-03, A-04, A-05, D-03, D-04.
**What would close it.** Code, a derivation of Eq. 8 and a circuit extraction.

## Topic 6: Availability and sample accounting
**What the paper does.** No data or code statement; number of devices not stated.
**What standard practice requires.** Deposited data and code; devices identified per figure.
**Assessment.** Gap.
**Claims affected.** none beyond those above.
**What would close it.** A repository with traces and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or full description | departs | Topics 5, 6 |
| P-3 | Same values everywhere | departs | C-01, C-03 |
| P-4 | Derived numbers recompute | departs | A-04, A-05, C-01 |
| P-5 | Figures match text | departs | C-01, B-03 |
| P-6 | Separate data | complies | Fig. 6a repeats the 180 MHz curve of 6c, same operating point |
| P-7 | Identical-array control | departs | Topic 2 |
| P-8 | Alternatives tested | departs | D-01 |
| P-9 | Processing described | not enough detail to tell | Topic 1 |
| P-10 | Raw traces | departs | Topic 1 |
| P-11 | Evidence for tier 3 | departs | D-01 |
| P-12 | Abstract matches results | departs | C-01, C-02 |
| P-13 | Device count | departs | Topic 6 |
| P-14 | Uncertainties | departs | Topic 4 |
| P-15 | Gain reference justified | departs | Topic 1 |
| P-16 | κ reported | departs | Topic 2 |
| P-17 | Line ripple excluded | departs | Topic 3 |
| P-18 | Model elements derived | departs | Topic 5 |
| P-19 | NVR with gain | complies | C-07 (one point only, C-08) |

## Effect on verdicts

No verdict changed. Phase 7 lowered the severity of A-03 to Minor and raised that of A-05 to Minor.
