# Phase 3: Group B

### B-01: Sign retention

**Check.** The three scan maps each have one sign. Their colour ranges (about ±11, ±4, ±1 mV) exceed the largest values in Fig. 2B (6.2, 1.35, 0.29 mV) and the middle map is negative while Fig. 2B is positive; frequency, gate voltage and sign convention are not given. Taken at face value the map ranges put #1 and #2 at about 11 and 4 times #3, well below the 30–40 and about 10 of the spectra near 160 GHz; with the conditions unstated no conclusion follows. This does not affect sign retention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Each map is single-signed; map conditions are not stated.

### B-02: Internal asymmetry

**Check.** A single-signed response under beam scanning, with visibly asymmetric contacts, indicates a fixed-polarity rectifying asymmetry. It does not identify where it sits; for #1, with broken oxide, a junction outside the channel is not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fixed polarity implies some built-in asymmetry.

### B-03: Up to 50 times the bow-tie photovoltage

**Claim (verbatim).** "Under identical measurement conditions, the frequency-resolved photovoltage of the slot-coupled structure is up to 50 times that of the bow-tie-coupled structure." (Abstract; p. 3, Fig. 2C)

**Internal evidence.** Fig. 2B and 2C. Digitized band medians of #1/#3 are 26–40 from 140 to 200 GHz; narrow spikes reach about 80 at 142 GHz. #2/#3 is about 10 near 160 GHz and 3 at 220–250 GHz. Fig. 2C agrees with the ratio of the Fig. 2B traces. The scan maps, at unstated conditions, give smaller ratios (B-01).

**Literature.** No outside source needed.

**Alternatives.** Differences of rectifier geometry, resistance, gate voltage and the broken oxide of #1 can contribute; they bear on attribution (D-02), not on the measured ratio.

**Standard practice.** One device per configuration, no repeat sweep or uncertainty shown (P-3, P-12). Gate voltages of #2 and #3 were tuned separately and #1 cannot be tuned, so "identical conditions" refers to the optics.

**Strongest reading.** Device #1 gave about 30–40 times, with spikes higher, the photovoltage of device #3 in this setup; device #2 about 10 times at best.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B, 2C
- **Summary:** The plotted ratio of #1 to #3 reaches and at places exceeds 50; #2 reaches about 10.

### B-04: Largest enhancement near 160 GHz

**Claim (verbatim).** "with the largest enhancement near the resonant frequency of 160 GHz" (p. 1)

**Internal evidence.** Fig. 2C, digitized and median-smoothed over ±2.5 to ±10 GHz: #1/#3 has a broad, shallow maximum at 157–163 GHz (about 38–43, against about 30–35 elsewhere from 145 to 200 GHz), and #2/#3 one at about 147–157 GHz (10–11). The tallest narrow spikes are at 142 and 195 GHz. So the location of the enhancement is borne out; the name "resonant frequency" is not. The "resonant frequency" is given as 160 GHz here, 170 GHz in the model, about 175 GHz for the measured peak, and the simulated reactance crosses zero at 182 GHz.

**Literature.** No outside source needed.

**Alternatives.** Ripple makes single-point maxima unreliable.

**Standard practice.** A smoothed ratio with stated window would locate a maximum (P-11).

**Strongest reading.** Both slot devices have their largest smoothed enhancement broadly around 145–165 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C; p. 3–4
- **Would settle it:** One definition of the resonance, used throughout.
- **Summary:** The broad maximum is near 160 GHz, but the paper's model and peaks place the resonance at 170–182 GHz.

### B-05: Bow-tie spectrum flatness

**Check.** Digitized: medians 0.05–0.2 mV from 150 to 250 GHz, spikes to 0.29 mV; it rises about fourfold across the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values agree with the plot apart from spikes.

### B-06: Peaks at 175 and 250 GHz

**Check.** Smoothed traces of #1 and #2 peak at 173–180 GHz, dip near 225 GHz and rise again toward 250 GHz; for #1 the values near 252 GHz equal or exceed those near 175 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2B.

### B-07: Reproducibility of the ripple

**Claim (verbatim).** "The irregular structure of the spectra is reproducible." (p. 3)

**Internal evidence.** No second sweep is shown or quantified.

**Literature.** Not applicable.

**Alternatives.** Noise would not repeat; standing waves and source structure would.

**Standard practice.** Overlaid repeat sweeps (P-12).

**Strongest reading.** None beyond the statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B shows one trace per device
- **Would settle it:** Two independent sweeps overlaid.
- **Summary:** No repeat data are shown.

### B-08: Origin of ripple in BWO power

**Claim (verbatim).** "It arises from strong variations in BWO output power as the drive current is swept." (p. 3)

**Internal evidence.** The Golay record is not shown. Digitized relative ripple is 0.16–0.17 in the slot traces and 0.07 in #1/#2, so much of it is common; it is 0.13 in #1/#3. The three traces share a component of about 5 GHz period.

**Literature.** [C-003] reports 5 GHz ripples that it ascribes potentially to an uncoated Si lens. For a lens of this size, c/(2nL) with n = 3.42 and L ≈ 7–9 mm is 5–6 GHz.

**Alternatives.** Standing waves in the lens and substrate or in the free-space path would give the same common ripple, with constant source power.

**Standard practice.** Show the reference spectrum and whether the ripple survives division by it (P-4).

**Strongest reading.** A large part of the ripple is common to the devices, as source or optical-path effects would give.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, 2C; C-003
- **Would settle it:** The Golay power spectrum plotted beside the traces, and a sweep with the lens-to-source distance changed.
- **Summary:** Ripple is largely common-mode, but source power is not shown to be its cause.

### B-09: Responsivity spectra

**Claim (verbatim).** "The responsivity spectra RV(f) = Vph(f)/P(f) can be determined for all three devices using the power spectrum P(f) recorded with the Golay cell" (p. 3)

**Internal evidence.** No responsivity is shown; the power spectrum is said to be in Supplementary Sec. I, which was not supplied.

**Literature.** The earlier study [C-001] gives 5 V/W at 130 GHz for a similar layout.

**Alternatives.** Not applicable.

**Standard practice.** Responsivity with a stated power definition is standard [C-008] (P-14).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; no supplementary file
- **Would settle it:** The supplementary section or the RV(f) curves.
- **Summary:** The supplementary section is not available.

### B-10: Slot above bow-tie over most of the band

**Check.** Fig. 2C: ratio exceeds 1 above about 103 GHz (#1) and 115 GHz (#2), up to 260 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 2C for these three devices.

### B-11: Detector #2 about ten times #3

**Check.** Ratio 10 at 160 GHz and 8.8 at 170 GHz; 3–4 above 220 GHz. "Responsivity" here is a photovoltage ratio at equal power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds near 160–170 GHz.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-07
- Registry changes made in this phase: none
