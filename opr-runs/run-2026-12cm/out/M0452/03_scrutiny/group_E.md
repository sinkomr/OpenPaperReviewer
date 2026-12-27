# Group E: Voltage control

### E-01: voltage control of the hybrid spectrum

**Claim (verbatim).** "Demonstrating effective voltage-control of the hybrid mode spectrum at cryogenic temperatures" (abstract)

**Internal evidence.** The gate changes the maps reversibly in sign between settings (Figs. 6d-f, S19, S20) and the off-resonance cavity ripple changes with it. This review digitized the columns of Fig. 6e: the ripple spacing is about 1.50 GHz at 0 V, 1.55 at ± 10, 1.69 at ± 20, 1.79 at ± 30 and 1.85 at ± 40 V (± 0.05), even in V. The ratio 1.23 implies eps(40 V)/eps(0) = 0.66; the paper's Vendik-Zubko parameters give 0.69 (Eqs. 6-8 with the temperature term restored). This is strong support that the field acts through the permittivity.

**Alternatives.** Drift or heating would not give a spacing that grows symmetrically with |V|. Leakage is at most 0.8 nA.

**Standard practice.** No repeat or return-to-zero sweep is reported (P-8); wanted, not needed for the effect to exist.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6e,f, S19-S21
- **Summary:** Mode spacing grows symmetrically with bias by about the amount the permittivity model predicts.

### E-02: response at fixed frequency and field

**Check.** Fig. 6c shows the two branch intensities at 14 GHz changing by 30-40% and in antiphase with gate voltage. The smooth curves through the points are guides; one sweep is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c
- **Summary:** Antiphase intensity changes with gate voltage are shown.

### E-03: tuning rate of nearly 100 MHz/V

**Claim (verbatim).** "which can be electrically shifted by nearly ∆V G ≈ 100 MHz/V." (p. 12)

**Internal evidence.** The black line in Fig. 6e joins the dip nearest 13.5 GHz at each voltage and zigzags by about 0.8 GHz at every step. A field effect even in V and monotonic in |V| cannot move one mode that way, so the line jumps between modes. Following the dip that starts at 13.0 GHz with a fixed mode number gives about 13.0, 13.7, 14.6, 15.5 and 16.3 GHz at 0-40 V (+40 V side, ± 0.15): 70-100 MHz/V per step, about 80 on average. The assignment rests on the upward shift expected from the permittivity, because the 10 V step (about 0.7 GHz) is close to half the spacing (P-14). The paper's model parameters give about 25 MHz/V for the first step and about 100 MHz/V for the last.

**Alternatives.** Other mode assignments give other shifts.

**Strongest reading.** Of order 100 MHz/V for this assignment; a field effect even in V cannot be linear through zero bias, so it is not a tuning coefficient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e, Figs. 2d, S10
- **Would settle it:** 1 V steps so that each mode can be followed continuously.
- **Summary:** Order of magnitude holds; the shown tracking jumps between modes and the assignment of a mode is indirect.

### E-04: model reproduces the gate trend

**Claim (verbatim).** "Nevertheless, the model reproduces the experimental trend of the gate voltage evolution of the STO cavity modes" (p. 12)

**Internal evidence.** The comparison is between two zigzags (black data, red model) formed by taking the nearest dip, which alternates from mode to mode (E-03), so their similarity says little about how modes move. The model mode spacing, half-wave modes with the bare-STO permittivity (Fig. S19 caption), is c/(2L sqrt(eps)) = 2.2 GHz at 0 V; the measured spacing in this sample is 1.50 GHz (Figs. 6e, S21). The simulated maps in Fig. S19 show correspondingly wider spacing than the data.

The paper notes underestimated shifts at ± 10 V and half-wave-only modes (p. 12), not the spacing mismatch.

**Alternatives.** Agreement of zigzag patterns can arise from aliasing of two ladders with different spacing.

**Standard practice.** Compare each mode's f(V) after assigning mode numbers (P-11, P-14).

**Strongest reading.** Model and data agree that the permittivity falls and the spacing grows with bias; they do not agree in mode frequencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6e, S19, S21, Eq. 1
- **Would settle it:** a permittivity and thickness model fitted to the gated sample, compared mode by mode.
- **Summary:** Direction and fractional spacing growth agree; mode frequencies do not: traces jump between modes and model spacing is 1.5 times measured.

### E-05: model captures voltage control

**Claim (verbatim).** "...we successfully captured the control of cavity- and hybrid modes by means of voltage application." (p. 13)

**Internal evidence.** As E-04 and Fig. S19: the simulated difference maps show the same kind of alternating features but at different frequencies and spacing. The fractional spacing change with bias is predicted well (E-01, review calculation; the paper does not make this comparison).

**Alternatives.** As E-04.

**Strongest reading.** The model captures the direction and rough size of the tuning, not the measured mode frequencies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6e, S19, S21
- **Would settle it:** as E-04.
- **Summary:** Captures the direction of tuning, not the mode frequencies of the gated sample.

### E-06: origin in the STO permittivity

**Claim (verbatim).** "...the gate-tunability of the magnon-photon modes originates from the electric field-dependence of the STO dielectric permittivity." (p. 13)

**Internal evidence.** The hybrid-mode intensity pattern (Fig. 6f) follows the cavity pattern (6e) column by column (review check: correlation +0.63 for matching voltages, -0.46 when offset by one step). The correlation alone does not identify the permittivity, since both come from the same sweeps; the symmetric spacing growth (E-01) does. "Unambiguously proves" is stronger than the one argument given.

**Alternatives.** Magnetoelectric strain on the Fe film would not move cavity modes off resonance.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6e,f, Fig. 2d
- **Summary:** Hybrid features follow cavity modes whose spacing tracks the expected permittivity change.

### E-07: electrical control of the coupling

**Claim (verbatim).** "...we demonstrated electrical control of the magnon-photon coupling for the open cavity configuration." (p. 13)

**Internal evidence.** The gate moves cavity frequencies and hence where hybridization occurs. No g or gamma is extracted against voltage, and the model keeps the off-diagonal terms constant (p. 11). The STO-side (coherent) configuration was not gated. The introduction's "coupling is strongly tunable by ... crystal orientation and gate voltage" is likewise not backed by a coupling-against-orientation measurement.

**Alternatives.** Not applicable.

**Strongest reading.** Electrical control of the frequencies of the cavity modes and of the hybrid-mode spectrum, not of the coupling strength.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: sec. 5, sec. 6
- **Would settle it:** g and gamma fitted against gate voltage.
- **Summary:** Mode frequencies are gate-tuned; no change in coupling strength is measured.

### E-08: Fig. S21 as the source of the gate heatmaps

**Claim (verbatim).** "The STO resonance modes, used for the plotting of the heatmap, shown in Supplementary Figure S20a, are shown in Supplementary Figure S21a,b" (p. 29)

**Internal evidence.** The traces labelled -20 V and -30 V in Fig. S21a are the same curve, noise included: pixel traces of the embedded image agree to 0.4 px rms at zero horizontal offset (correlation 1.000; the 0 V trace, repeated on purpose in both panels, gives the same). The corresponding columns of Figs. 6e/S20a differ (correlation -0.87) and the -20 V trace matches the -20 V column (0.98). The trace labelled -40 V matches the -30 V column (0.98), not the -40 V one (about -0.7). So in S21a the -30 V data appear under "-40 V", the -20 V data appear twice, and the -40 V data are absent.

**Alternatives.** A plotting index error. The heatmaps contain distinct data, so the main result does not rest on the wrong panel.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S21a, Fig. 6e, Fig. S20a
- **Would settle it:** the corrected panel and the trace files.
- **Summary:** Two differently labelled traces are identical and another is mislabelled, contradicting the heatmap columns.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
