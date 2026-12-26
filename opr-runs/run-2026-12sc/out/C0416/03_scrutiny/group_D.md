# Phase 3: group D, Frequency-domain measurements

### D-01: Correction explains S11 above 0 dB

**Claim (verbatim).** "a post-processing correction was applied using the linear transformation described in Appendix A, which accounts for the appearance of S11 values exceeding 0 dB." (Sec. V, App. A)

**Internal evidence.** Curves taken from the vector drawing of Fig. 5: S11 is above 0 dB on 8 % of 1-13.5 GHz (maximum +1.4 dB); S21 reaches +0.1 dB at 11.99 GHz; |S11|^2 + |S21|^2 exceeds 1 on 14 % of the band, up to 1.76. A passive device cannot do this; the excess is concentrated near 2.4-3.1 and 11.6-12.1 GHz, where transmission features are strong. App. A gives a one-port reflection correction; it cannot correct transmission, and no transmission (through) standard is described. The temperature and plane at which the standards were measured are not stated.

**Literature.** Not needed.

**Alternatives.** An active element is absent, so the excess is calibration error (stale error terms, wrong reference plane, or the algebra of D-02).

**Standard practice.** Cryogenic two-port calibration or a measured through reference (P-8).

**Strongest reading.** The curves show the frequency structure of the whole measurement chain; their absolute levels, and possibly their shapes, are not those of the device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: App. A
- **Would settle it:** Two-port calibration at base temperature, or a through line in the same cooldown; publish raw and corrected data.
- **Summary:** The corrected data are not passive, so the correction does not yield calibrated S-parameters.

### D-02: Eq. A2 follows from Eq. A1

**Claim (verbatim).** "Applying this to the short (ΓS = −1), open (ΓO = 1), and load (ΓL = 0) standards yields the 3x3 linear system shown in Eq. A2" (App. A)

**Internal evidence.** Eq. A1 reads e00 + Gi GMi e11 - Gi De = GMi, with De = e00 e11 - e10 e01. The rows are therefore [1, Gi GMi, -Gi] acting on [e00, e11, De]. Eq. A2 has [1, -GMi Gi, Gi] acting on [e00, e11, e10e01]: the e11 sign is flipped and the unknown changed without the e00 e11 term. Eqs. A1 and A3 are correct.

**Literature.** Not needed.

**Alternatives.** A typesetting slip, with correct code; the paper gives no way to tell.

**Standard practice.** Code or raw data.

**Strongest reading.** The model named is the standard one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. A1; paper: Eq. A2
- **Would settle it:** Release the correction code.
- **Summary:** Eq. A2 does not follow from Eq. A1.

### D-03: Dips and maxima confirm SAW

**Claim (verbatim).** "The reflection response exhibits a dip consistent with electromechanical transduction, while the transmission response shows a corresponding local maximum, together confirming that a SAW mode is launched and received across the delay line." (Sec. V, Fig. 5)

**Internal evidence.** From the curves in Fig. 5: the S11 dips at 2.05, 5.26 and 9.09 GHz (-18, -23, -22 dB) fall at S21 = -31, -44 and -33 dB, below the local median (-21, -26, -22 dB). The dip at 7.56 GHz also sits below the median. Only the dips near 3.33 GHz (S21 = -6 dB) and 12.65 GHz sit at raised transmission, and at 12.65 the level is about the median.

**Literature.** Not needed.

**Authors' reply considered.** The sentence speaks of one dip, and the next sentence of Sec. V names a first resonance near 3 GHz; there a dip (3.33 GHz) does lie within a broad transmission maximum (Fig. 5b,c). The coincidence is therefore present, but it does not confirm a SAW.

**Alternatives.** The 3 GHz feature alone could be a SAW passband, or an electrical resonance of tapers, bonds and cables; a dip in reflection with low transmission indicates absorption or loss elsewhere.

**Standard practice.** The same spectra from a control without transducer periodicity or piezoelectric (P-3).

**Strongest reading.** Near 3.3 GHz a reflection dip coincides with a broad transmission maximum. That alone does not show an acoustic wave.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** Gate the acoustic arrival and show its spectrum; compare with a control device.
- **Summary:** One dip near 3.3 GHz meets a broad transmission maximum, which does not confirm a SAW; other deep dips sit at transmission minima.

### D-04: 3 GHz periodic harmonic series

**Claim (verbatim).** "The first resonance appears near 3 GHz, with subsequent peaks occurring at approximately 3 GHz periodic intervals, consistent with the excitation of higher-order acoustic modes as predicted by simulation." (Sec. V)

**Internal evidence.** S11 dips deeper than 6 dB: 2.05, 3.33, 5.26, 6.57, 7.56, 9.09, 10.33, 10.93, 12.65 GHz (spacings 0.6-1.9 GHz). Main S21 maxima: 3.14, 5.56, 8.13, 10.66 GHz (spacings 2.4-2.6 GHz) and 11.99 GHz (1.3 GHz further). Fig. 7 has peaks at 3.2, 5.6, 8.0, 12, 15, 18 GHz (spacings 2.4-4 GHz). So transmission shows a rough comb; reflection does not. The simulation reports one acoustic frequency, 3.91 GHz, for both drives (Fig. 3), so it predicts no series.

**Literature.** Not needed.

**Alternatives.** Cable, package and taper standing waves give irregular structure.

**Standard practice.** Pitch-derived mode frequencies compared one by one.

**Strongest reading.** Several transmission maxima recur at intervals of roughly 2.5 to 3 GHz; they are not shown to be acoustic mode orders.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: Sec. III
- **Would settle it:** Predicted mode frequencies from the device pitch, matched to gated acoustic data.
- **Summary:** Transmission maxima recur only roughly, and nothing ties them to acoustic orders; the simulation predicts no such series.

### D-05: Broadband characterization 0.5-20 GHz

**Claim (verbatim).** "with broadband transduction characterized across 0.5-20 GHz at 0.9 K" (Abstract)

**Internal evidence.** S-parameters are shown for 1-13.5 GHz (Fig. 5). The pseudo-S21 sweep drives 1-20 GHz in 0.2 GHz steps; 0.5-20 GHz is only the analyser span (App. B), and Fig. 7 shows smoothed peak scores, not transmission. No insertion loss, bandwidth or coupling coefficient of an acoustic path is given.

**Literature.** Not needed.

**Alternatives.** The features may be electrical (D-03, F-01).

**Standard practice.** Calibrated, gated acoustic transmission with loss versus frequency.

**Strongest reading.** The assembled device's electrical response was recorded at 0.9 K over 1-13.5 GHz, with CW drives to 20 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: App. B
- **Would settle it:** Calibrated time-gated spectra of the acoustic path with insertion loss.
- **Summary:** Electrical spectra were recorded over part of that range; broadband transduction is not characterized.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
