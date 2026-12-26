# Phase 5: Methods deep-dive

## Topic 1: What counts as operation at high field

**What the paper does.** Dark counts to 14 T in a PPMS; photon counts at 500 nm below about 0.5 T, perpendicular, in an OptiCool (p. 1–2).

**What standard practice requires.** Photon count rate against bias in the target field, showing efficiency or a plateau [C-003, C-004].

**Assessment.** Gap. The high-field data show a superconducting current scale, not photon detection.

**Claims affected.** C-03, F-03.

**What would close it.** Illuminated sweeps at the claimed fields and angles.

## Topic 2: Consistency between the two cryostats

**What the paper does.** Takes a photon onset from the OptiCool and compares it with dark-count currents from the PPMS (p. 2; dashed line in Fig. 2a).

**What standard practice requires.** A shared reference measurement, such as the zero-field dark-count curve at one temperature in both set-ups [C-014].

**Assessment.** Gap. At 5 K, I_DCR,200 is 19.0 µA in Fig. 4c and about 16 µA in Fig. 1b near zero field (the set-up of Fig. 4c is not stated; its 4 K value, 25.8 µA, is near the PPMS 27.4 µA of Fig. 2a). The inset and main panel of Fig. 1c also differ by 0.55 µA for the onset at 5 K. Offsets of this size are comparable with the 2–3 µA margin.

**Claims affected.** C-03.

**What would close it.** Zero-field I_DCR(T) in both set-ups and their thermometry.

## Topic 3: Threshold detection and the ends of the traces

**What the paper does.** A 100 mV discriminator for all events (p. 2).

**What standard practice requires.** A check that pulses stay above the discriminator over the mapped range; low-bias events are otherwise lost [C-012].

**Assessment.** Gap, not shown either way. All 4 K traces except 2.0° stop between 4.5 and 5.0 µA. The field-series fit of E-04 gives about 0.14 V at 5 µA and 0.1 V at 4.5 µA, so the trace ends may be set by the threshold (a hypothesis of this review: it assumes the peak amplitude is what the counter discriminates and that the Fig. 4b line extrapolates). Nothing in the paper says why the traces end.

**Claims affected.** C-02, C-05 (usable range near the low-current end).

**What would close it.** State the stopping rule; show amplitude at the lowest currents, or repeat with a lower threshold.

## Topic 4: Field angle

**What the paper does.** Defines θ and quotes angles to 0.1°; notes that 0.1° is 63 mT of B_eff at 14 T (p. 2–3).

**What standard practice requires.** How θ = 0 was found, its uncertainty, the in-plane direction relative to the wires and the field sign (unverified judgement; ref. 14 states both [C-004]).

**Assessment.** Gap. Fig. 2a labels a trace 4.7° and Fig. 3 labels it 4.95°; the maps of Fig. 2b, c start near 1.3° although the lowest trace is labelled 2.0°. Near parallel this matters.

**Claims affected.** D-01, D-03, C-03.

**What would close it.** A rocking scan through parallel at fixed field, with the fitted zero and its uncertainty.

## Topic 5: Data processing: scaling fit and interpolated maps

**What the paper does.** One fitted α; normalisation to zero field; interpolated maps (p. 3).

**What standard practice requires.** The fit procedure and uncertainty, a comparison with α = 0, and maps that mark measured points [C-014].

**Assessment.** Gap. Recomputation from Fig. 2a reproduces Fig. 3a for four angles to within 0.012 but not for 2.01°; no comparison with α = 0 is shown; the maps colour unmeasured area, at currents below about 5–6 µA (D-01, C-05).

**Claims affected.** D-01, D-03, C-05, E-07.

**What would close it.** Release of the traces, angles and analysis code.

## Topic 6: Replication and uncertainty

**What the paper does.** One device; no error bars on threshold currents; error bars in Fig. 4b, c are not defined.

**What standard practice requires.** Stated uncertainties and the number of sweeps [C-014].

**Assessment.** Gap, mostly of small consequence because the anisotropy is large. It matters for the margin and the near-parallel data.

**Claims affected.** C-03, D-01.

**What would close it.** Repeat sweeps, a second device, defined error bars.

## Topic 7: Availability

**What the paper does.** Says data "will be posted" (p. 4). The supplement it cites is not attached to the arXiv record.

**What standard practice requires.** Data and analysis available with an identifier [C-015].

**Assessment.** Gap. An OSTI dataset record with the paper's title and authors gives DOI 10.13139/ORNLNCCS/17427342 [C-017]; on 2026-12-26 that DOI did not resolve, so no data were obtained.

**Claims affected.** C-08, C-09, E-03.

**What would close it.** Activate the dataset and attach the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 7 |
| P-2 | Uncertainties stated and carried | departs | Topic 6 |
| P-3 | Thermometry, angle, gain calibration | not enough detail to tell | Topics 2, 4 |
| P-4 | Controls and alternatives | not enough detail to tell | claims C-07, D-09, E-04 |
| P-5 | Processing described and robust | departs | Topic 5 |
| P-6 | More than one measurement behind headlines | departs | claim C-03 |
| P-7 | Abstract no stronger than results | departs | claims C-03, F-03 |
| P-8 | Values agree across the paper | departs | Topic 2; B-04, D-01 |
| P-9 | Derived numbers recompute | departs | D-01 departs; D-05, D-10 comply |
| P-10 | Number of devices and sweeps | departs | Topic 6 |
| P-11 | Scatter and analysis choices | not enough detail to tell | Topic 6 |
| P-12 | Photons counted where operation claimed | departs | Topic 1 |
| P-13 | Plateau at intended wavelength | departs | claim F-03 |
| P-14 | Threshold below pulse amplitude | not enough detail to tell | Topic 3 |
| P-15 | Bias current of pulse data | departs | claim E-04 |
| P-16 | Angle zero and uncertainty | departs | Topic 4 |
| P-17 | In-plane direction and polarity | departs | Topic 4 |
| P-18 | Interpolated area marked | departs | claim C-05 |

## Effect on verdicts

Phase 5 itself changed no verdict.
