# Group D: SQUID modulation and noise

### D-01: maximum modulation depth

**Check.** Vector data of Fig. 4a: four-period peak-to-peak values at 55 µA are 36.19–36.24 µV, median 36.23. Periods differ slightly, as separate cycles of a measurement would. One device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read back from the plotted curves.

### D-02: modulation at all bias currents

**Check.** All seven curves are periodic; peak-to-peak runs from 6.6 to 36.2 µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4a.

### D-03: 41.5 fT/√Hz median noise

**Claim (verbatim).** "a median noise level of 41.5 fT Hz−1/2 from 100 to 1000 Hz." (Abstract)

**Internal evidence.** The plotted spectrum has a 100–1000 Hz median of 7.05 µΦ0/√Hz; with Aeff = 0.35 mm², 7.02 µΦ0/√Hz is 41.5 fT/√Hz. Aeff's origin is not given. The bias scheme, shielding, readout and averaging are not given. The curve is much smoother than a raw spectrum and no smoothing is described.

The plotted curve matches, bin by bin from 10 to 1500 Hz (median ratios 0.96–1.01), the trace for SQUID S1 **under ac bias** in Fig. 4d of Ref. 26 [C-001], including the fall from about 115 µΦ0/√Hz at 10 Hz and the small features above 30 Hz; it looks like a smoothed version of that trace (figures/noise_overlay.png). The agreement is not only in the flat level: from 30 to 1500 Hz, with the broad trend removed, the fine structure of the two curves correlates at r ≈ 0.6–0.8 (depending on smoothing), highest at zero frequency offset and well above shifted-curve controls (at most 0.36). This paper cites Ref. 26 for the fabrication process only, and does not say the spectrum appears there or that ac bias was used. In Fig. 4c of Ref. 26 the same device under dc bias has a 100–1000 Hz median of about 14 µΦ0/√Hz (about 80 fT/√Hz by the same conversion).

**Literature.** Bias reversal is a normal part of low-noise HTS SQUID operation and is usually stated with the noise figure [C-002, C-004].

**Alternatives.** Both papers could report one measurement made in this Dewar; neither text says so for Ref. 26, which does not mention a Dewar. The authors overlap, so reuse of their own data is an ordinary explanation; the finding is about the missing statement and conditions. The authors could also say that ac bias is the usual way to quote such a figure; that makes the number ordinary, but the paper still has to state it, since the same device is about a factor of two noisier under dc bias.

**Standard practice.** Bias scheme (P-14), shielding (P-15), processing (P-6), provenance (P-9).

**Strongest reading.** One SQUID (S1 of Ref. 26), ac-biased at LN2 temperature, shows about 41.5 fT/√Hz over 100–1000 Hz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: Sec. 2.6; C-001
- **Would settle it:** the measurement record: date, Dewar, bias mode, shield, averaging.
- **Summary:** The figure holds for ac-biased operation, which is unstated; the spectrum matches one already in Ref. 26.

### D-04: within the state-of-the-art range

**Check.** Opened sources give 32 fT/√Hz white (Beyer et al., abstract) [C-002], 56 fT/√Hz (Lam et al., abstract) [C-003], 44 fT/√Hz (Ruffieux et al., preprint) [C-004] and about 100 fT/√Hz (Trabaldo et al., preprint) [C-005]. 41.5 lies inside this span. Refs. 31 and 32 were not read. Devices with flux transformers that reach lower values are not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 41.5 fT/√Hz is within the values of the cited works that were opened.

### D-05: low noise retained in the Dewar

**Claim (verbatim).** "this low-noise behavior is retained when the SQUID is operated in the developed nonmagnetic G10 Dewar" (Sec. 3.4)

**Internal evidence.** "Retained" compares two situations. The paper shows one spectrum and no measurement of the same SQUID in another cryostat, and no magnetic test of the Dewar material. The same spectrum appears in Ref. 26 [C-001], so it cannot by itself show a comparison between Dewar and non-Dewar operation.

**Literature.** None needed.

**Alternatives.** The spectrum was taken in this Dewar (the paper says operation was in it) but no reference value exists; or it was taken in another setup. The paper's figure cannot distinguish them.

**Standard practice.** Same sensor, same electronics, in and out of the new cryostat (P-4).

**Strongest reading.** On the paper's statement, a SQUID operated in the Dewar reaches the quoted noise; nothing is shown about retention.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.6, 3.4; C-001
- **Would settle it:** paired spectra of one SQUID in the G10 Dewar and in a reference cryostat, same shield and bias.
- **Summary:** No before-and-after comparison supports "retained".

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
