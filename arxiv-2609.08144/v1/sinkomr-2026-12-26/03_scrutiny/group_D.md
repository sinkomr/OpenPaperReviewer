# Group D: receiver and operation

### D-01: minimum T_sys 280 mK at 3.88 GHz

**Check.** Fig. 3b reading gives a minimum of about 0.27–0.28 K near 3.875–3.89 GHz; 0.28 K is 1.50 × hν/k at 3.88 GHz. The frequency is above the search band (3.700–3.833 GHz), where the minimum is about 0.37 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plot and the quanta conversion; the point lies outside the search band.

### D-02: well below 400 mK across most of the search band

**Claim (verbatim).** "and remains well below 400 mK (≲ 2.1 quanta) across most of the search band." (p. 3)

**Internal evidence.** Pixel reading of Fig. 3b (±10 mK): in 3.700–3.833 GHz the median is 0.39 K, no point is below 0.36 K, about 60% lie below 0.40 K, and the values exceed 0.45 K below 3.71 GHz and reach above 1.1 K near 3.77 GHz. Over 3.7–4.0 GHz (also called the search band on p. 3) more of the range is below 0.4 K.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote the in-band median (P-13).

**Strongest reading.** In the search band T_sys is typically 0.39 K (about 2.2 quanta), with a spike near 3.77 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** The tabulated in-band T_sys.
- **Summary:** In-band values sit at about 0.39 K, around rather than well below 400 mK.

### D-03: origin of T_sys spikes

**Claim (verbatim).** "Localized Tsys spikes observed around 3.77 and 3.94 GHz stem from mode hybridization between the primary JPA resonance and stray parasitic modes localized on the JPA's internal superconducting island" (pp. 3–4)

**Internal evidence.** Fig. 3b shows gain dips at both spikes. No spectroscopy or simulation of the parasitic mode is shown.

**Literature.** None cited.

**Alternatives.** Parasitic resonances in packaging, cabling or circulators would also dip the gain.

**Standard practice.** A flux map showing the avoided crossing (P-8).

**Strongest reading.** The spikes coincide with loss of JPA gain.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** JPA flux-frequency map around the two frequencies.
- **Summary:** Gain dips are shown; the location and nature of the parasitic mode are not.

### D-04: Y-factor calibration

**Check.** Standard method with a cryogenic noise source (Fig. 3a); the value 2.5–3.0 K is typical of a HEMT chain. No Y-factor data are shown (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard calibration, described briefly.

### D-05: field cycling accelerates flux creep

**Claim (verbatim).** "transiently ramping the field down to 7.7 T (or 7.4 T) accelerates flux creep via the induced d|Bext |/dt, rapidly decaying M and relieving the torque." (p. 4)

**Internal evidence.** The run proceeded, so the procedure let the rod move. Magnetization, torque and time constants are not shown.

**Literature.** None cited.

**Alternatives.** Partial reversal of the critical-state current profile on ramping down would also reduce M, without creep.

**Standard practice.** Data for the mechanism (P-8).

**Strongest reading.** A small field reduction freed the rotator.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Rotator motion or torque versus field history and time.
- **Summary:** No data on the mechanism are shown.

### D-06: gain locked at 15–18 dB

**Claim (verbatim).** "Pump power is subsequently adjusted to lock the gain at 15–18 dB" (p. 4)

**Internal evidence.** Fig. 3b shows ≈13–16 dB over 3.70–3.765 GHz, 5–12 dB near 3.77 GHz, and up to 22 dB above 3.9 GHz.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** Gain was typically 13–18 dB in the search band except near 3.77 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Stating the achieved in-band gain range.
- **Summary:** Plotted gain extends well below and above the stated window.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
