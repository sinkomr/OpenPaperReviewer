# Group A scrutiny: Device: voltage standard and filter

### A-01: JVS plasma frequency

**Claim (verbatim).** "With a plasma frequency of approximately 1.5 GHz, this junction facilitates quantized voltage spikes across the 4 µV to 50 µV range required for biasing the ICTA." (p. 2; S2 A)

**Internal evidence.** S2 A writes fp = sqrt(2e Ic/(ħC)) with Ic ≈ 3 µA and C ≈ 40 pF. That expression is an angular frequency: 2eIc/(ħC) = (9.61e-25 A·C)/(4.22e-45 J·s·F) = 2.28e20 s⁻², ω = 1.51e10 rad/s, so fp = ω/2π = 2.4 GHz. With the Table S1 value CJ = 30 pF it is 2.8 GHz; with 30 + 40 pF, 1.8 GHz. None gives 1.5 GHz.

**Literature.** None needed: textbook RCSJ expression.

**Alternatives.** A different capacitance or critical current in the integrated device; about 100 pF would be needed and none is stated.

**Standard practice.** Quoted design values follow from the quoted parameters (P-11). The conclusion that fJVS = 12 GHz is well above fp is unaffected.

**Strongest reading.** The junction is driven well above its plasma frequency (FR ≈ 5).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; S2 A
- **Would settle it:** A statement of the capacitance actually shunting the integrated junction.
- **Summary:** The stated Ic and capacitance give 2.4 GHz, not 1.5 GHz.

### A-02: RF power window of the first step

**Claim (verbatim).** "we find the first spike (n = 1) remains robust for RF powers between −65 dBm and −40 dBm, yielding a maximal critical current of 1.5 µA." (p. 2)

**Internal evidence.** Fig. S1(b) shows n = ±1 steps. Near −65 to −60 dBm the step current is close to zero on the 0–3 µA colour scale; it is clear over roughly −57 to −43 dBm, with a maximum of order 1.5 µA. The figure is for the standalone device with a λ/4 transformer (30 Ω), not the integrated one (50 Ω), as S2 A says.

**Literature.** None cited.

**Alternatives.** The low-power step exists but is below the colour-scale resolution.

**Standard practice.** A step-height-versus-power line cut for the device used, with resolution (P-3).

**Strongest reading.** A first step exists over a broad power range in the standalone device, with up to about 1.5 µA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(b)
- **Would settle it:** Step height versus RF power for the integrated JVS, or a line cut of Fig. S1(b) with a current resolution.
- **Summary:** The step is clear from about −57 to −43 dBm; near −65 dBm it is barely visible, and the data are from a standalone device.

### A-03: Stop-band rejection of the filter

**Claim (verbatim).** "The filter exhibits approximately 50 dB stop-band rejection, except for a sharp parasitic resonance near 10 GHz" (p. 2)

**Internal evidence.** Fig. S2(e) averages roughly 45–50 dB over 4–12.5 GHz. It has a sharp peak near 9.6 GHz (about −30 dB) and also a broad region near −35 to −40 dB from about 10 to 11.5 GHz. The sharp resonance near 10 GHz is stated for the simulation (Fig. S2(d)).

**Literature.** None.

**Alternatives.** Package modes, which S2 B itself suggests.

**Standard practice.** S2 B states the line-imbalance uncertainty (< 5 dB), which is good practice.

**Strongest reading.** About 45–50 dB average isolation, with frequency-dependent excursions of about ±15 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(e)
- **Would settle it:** A calibrated transmission measurement through the JVS line.
- **Summary:** The average is near 50 dB, but the measured trace also stays near 35–40 dB over roughly 10–11.5 GHz.

### A-04: Isolation at 12 GHz

**Claim (verbatim).** "Experimentally, the filter provides an average isolation of ∼ 50 dB, reaching ∼ 65 dB at 12 GHz" (S2 B; Fig. S2 caption)

**Internal evidence.** Read from Fig. S2(e) at 450 dpi: transmission at 12.0 GHz is about −46 ± 3 dB. The nearby minimum, about −62 dB, is at 11.8 GHz. No value on the trace reaches −65 dB.

**Literature.** None.

**Alternatives.** The plotted trace differs from the data used for the quoted number (not stated).

**Standard practice.** Quoted values match plotted ones (P-10).

**Strongest reading.** Isolation at the pump frequency is about 46 dB, ±5 dB for the line imbalance the paper states. At PJVS = −65 dBm this puts leakage near −111 dBm if PJVS is the power at the chip, close to the −110 dBm that Fig. S5(b) shows as a weak modulation (see C-09).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2(e)
- **Would settle it:** The measured S21 value at 12.000 GHz.
- **Summary:** The plotted trace reads about 46 dB at 12.0 GHz; the deep minimum of about 62 dB lies near 11.8 GHz.

### A-05: Power broadens the locking range

**Check.** The locked window is about 100 MHz at −65 dBm, a few hundred MHz at −55 dBm and over 1 GHz at −43 dBm (Figs. 2(b), 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The locked window visibly widens from Fig. 2(b) to Figs. 4(a) and 4(b).

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
