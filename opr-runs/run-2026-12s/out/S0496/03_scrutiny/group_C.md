# Group C: Transport and MFM

### C-01: Resistance peaks

**Check.** Fig. 3b shows peaks near ±128 mT, on the branch after the field crosses zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Peaks of about 0.08 Ω on 23.1 Ω are plain in the data.

### C-02: Scattering mechanism from absent AHE

**Claim (verbatim).** "The absence of an Anomalous Hall contribution RAHE ∝ Mz in Rxy (H), combined with sizeable longitudinal response, implies a dominant contribution of spin-dependent scattering at the Fe/Ag interface" (Sec. 2.3, p.7-8)

**Internal evidence.** The longitudinal peak is about 0.4 % of Rxx. The Rxy axis of Fig. 11b reads µΩ; a normal Hall signal of a few-nm metal film at 0.3 T would be milliohms, so the unit appears wrong (estimate: |R_H| about 1e-10 m³/C over 7 nm gives about 4 mΩ).

**Literature.** The cited works concern interface spin scattering in multilayers; they were not opened.

**Alternatives.** Anisotropic MR of the Fe, domain-wall MR, and dilution of the Fe Hall voltage by the Ag shunt.

**Standard practice.** Field-angle dependence of Rxx and a thickness or cap control (P-4, P-17).

**Strongest reading.** Rxx has a field-dependent part that tracks reversal; its origin is open. The paper says the gate observation holds 'Irrespective of the detailed spin-dependent scattering contributions' (p.8), and no conclusion in Sec. 3 rests on the Fe/Ag interface mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 11b
- **Would settle it:** Angle-dependent MR with field in the three principal planes.
- **Summary:** A 0.8 nm Fe layer shunted by 4 nm Ag would show little anomalous Hall signal anyway; AMR and other sources of MR are not tested.

### C-03: Gate shifts Hp with polarity

**Claim (verbatim).** "For positive voltages, the Hp -value shifts to lower absolute values, while for negative voltages it increases" (Sec. 2.3, p.8; Fig. 3b,c)

**Internal evidence.** ΔHp runs from +3.1 % at -7.5 V to -6.3 % at +7.5 V with ±1 % bars: about -12 mT end to end.

**Literature.** Not needed for the observation.

**Alternatives.** Drift or training between sweeps could mimic a monotonic trend if voltages were taken in order; sweep order and repeats are not stated.

**Standard practice.** Randomised or repeated voltage order (P-11); optional for the existence of a shift, needed for its size. The observation says nothing about its cause (see D-07).

**Strongest reading.** As written, for the one device shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Summary:** Five gate voltages give a monotonic, polarity-dependent peak shift of about -6 to +3 %, larger than the error bars.

### C-04: Gate changes peak height

**Claim (verbatim).** "the longitudinal magnetoresistance peak Rp shifts to higher values for increasing positive voltages." (Sec. 2.3, p.8; Fig. 3c)

**Internal evidence.** Calculation: ΔR at the peak is about 0.083 Ω, so 3 % is 2.5 mΩ. The stated leakage bound of 100 nA against 500 µA is 2e-4, or up to 4.6 mΩ on 23.1 Ω, with a sign that follows the gate. Overlap of the curves at zero field in Fig. 3b suggests the actual leakage is smaller.

**Literature.** None.

**Alternatives.** Gate leakage current adding to the bias current.

**Standard practice.** Report leakage versus voltage, or reverse the bias current (P-4).

**Strongest reading.** A small monotonic change in peak resistance with gate voltage is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, Fig. 3c
- **Would settle it:** Leakage current at each gate voltage and current-reversal data.
- **Summary:** The trend is plotted, but the millihm-scale change is not larger than the allowed gate-leakage contribution.

### C-05: MFM variance reproduces Rxx

**Claim (verbatim).** "The result qualitatively reproduces the Rxx (H)-dependence (with slightly higher Hp -values)." (Sec. 2.3, p.8; Fig. 3d)

**Internal evidence.** Maxima read from Fig. 3d: about +100 mT and -250 mT (±20 mT), against Rxx peaks at ±128 mT, so not 'slightly higher' on the positive branch. Each appears after the field crosses zero, as in Rxx. Section S4.1 computes variance over the three RGB channels, while the Fig. 11d caption speaks of phase values; per-image colour scaling is not stated.

**Literature.** None.

**Alternatives.** Changing colour scale, scan offsets or tip state would change RGB variance.

**Standard practice.** Variance of the raw phase in degrees, with fixed processing, on the transport device (P-5).

**Strongest reading.** Image variance is larger at intermediate fields, with hysteresis like Rxx. The paper calls it an approximate, qualitative estimate (p.8), and Sec. 3 uses MFM for inhomogeneity (C-06), which stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Sec. S4.1
- **Would settle it:** Recompute from raw phase data with a stated background subtraction and error bars.
- **Summary:** Variance rises and falls with field, but its maxima sit near +100 and -250 mT, and it is computed from RGB pixel values of a different sample.

### C-06: Inhomogeneous magnetic state

**Check.** Fig. 14 shows granular contrast; the images are of "a similar sample" (p.8), and no non-magnetic tip or topography comparison is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14
- **Summary:** Images of a sibling sample show fine-scale contrast at all fields.

### C-07: MFM gate effect at remanence

**Claim (verbatim).** "The larger phase contrast for -10 V at 0 mT indicates a stronger out-of-plane component" (S6, p.27; Fig. 15)

**Internal evidence.** The +10 V image at 0 mT also has large contrast, partly a slope across the frame.

**Literature.** None.

**Alternatives.** Gate voltage changes the electrostatic force on the tip, which changes the phase signal without any magnetic change; polarity of the MFM bias is also described ambiguously (p.15).

**Standard practice.** Kelvin compensation and a numerical contrast measure. (P-5)

**Strongest reading.** No gate effect is resolved by MFM.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 15
- **Would settle it:** Phase standard deviation versus voltage with electrostatic compensation.
- **Summary:** No contrast statistic is given and the rows at 0 mT do not differ clearly by eye; the paper calls the gate effect hard to distinguish.

### C-08: Leakage bound

**Check.** Stated bound; no I-V curve is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Summary:** A plain instrument statement; its consequence for Rp is treated in C-04.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
