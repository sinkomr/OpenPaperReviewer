# Group C: THz emission observations

### C-01: Helicity-odd emission

**Claim (verbatim).** "Under 2200 nm excitation, RCP and LCP pump pulses yield almost purely 𝑝-polarized THz waveforms whose profiles are nearly equivalent in magnitude and absolute structure but opposite in polarity (Fig. 2b)." (Results, p. 4; Abstract (helicity-odd response))

**Internal evidence.** Fig. 2b peaks are about +1.6 and −1.6 a.u.; Figs. 2c,d show the reversal at every wavelength from 1600 to 5300 nm.

**Literature.** Helicity-dependent THz emission is reported for undoped RhSi [C-002, C-003].

**Alternatives.** Linear-polarization effects from an imperfect QWP could differ between the two settings; the QWP scan that should exclude this agrees only after its angle axis is corrected (C-02).

**Standard practice.** The s-polarized data that 'almost purely p-polarized' refers to are not shown (C-03).

**Strongest reading.** The plotted RCP and LCP traces are odd in helicity. Confidence is Medium because of C-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d
- **Summary:** Figs. 2b–d show waveforms of opposite polarity and similar size for the two helicities.

### C-02: QWP-angle dependence

**Claim (verbatim).** "The 𝑝-polarized response is dominated by the 𝐴% term, consistent with a helicitydependent photocurrent that originates from the CPGE (Extended Figs. 2a and 2b)." (Results, p. 4)

**Internal evidence.** As printed, ED Fig. 2a contradicts the sentence: it marks circular polarization at 45° and 135°, the field is zero there and it repeats every 90°, which is the sin 4φ (linear-polarization) form. A refit of the plotted solid curve with sin 4φ, sin 8φ, cos 8φ and a constant (rms 0.004 a.u.) gives +1.27, −0.18, +0.03, +0.08. Twice these is 2.54, −0.37, 0.05, 0.15, matching all four bars of ED Fig. 2b (A1, A2, A3, A0). So the curve and bars are Eq. (1) with φ equal to twice the plotted angle. On that reading circular polarization falls at the extrema (22.5°, 67.5° on the printed axis), as Fig. 2b's opposite traces require. The angle axis or its markers are therefore most likely wrong by a factor of two.

**Alternatives.** A correct axis with a doubled angle in the fit would make the signal a linear-polarization response, which is irreconcilable with the opposite RCP and LCP traces of Fig. 2b–d.

**Standard practice.** P-14 is the standard test. Supplementary Figure 1 was not supplied.

**Strongest reading.** With the axis corrected, the scan is dominated by the sin 2φ term as claimed. The printed panel does not show that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 2a, 2b; Eq. (1); Fig. 2b
- **Would settle it:** The raw QWP scan with the waveplate zero, angle range and handedness stated.
- **Summary:** ED Fig. 2a's angle axis appears wrong by a factor of two; with that corrected, its curve, panel b and Fig. 2b agree with a dominant CPGE term.

### C-03: s-polarized null

**Claim (verbatim).** "By contrast, the 𝑠-polarized THz emission remains below the experimental noise level, pointing to negligible contributions from helicity-even responses" (Results, p. 4)

**Internal evidence.** No s-polarized data appear in the figures. An s-polarized null also bounds only the helicity-even response radiating in that polarization; helicity-even currents radiating p-polarized (allowed in point group T, depending on crystal azimuth, which is not given) are tested only by the RCP + LCP sum, visibly small in Fig. 2b at 2200 nm.

**Literature.** The cited works concern other materials and were not opened.

**Strongest reading.** Helicity-even p-polarized signal is small at 2200 nm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results, p. 4; Fig. 2
- **Would settle it:** Show s- and p-polarized traces for both helicities with the crystal azimuth stated.
- **Summary:** No s-polarized trace or noise level is shown.

### C-04: Flat raw peak field

**Check.** The stacked traces of Fig. 2c,d are of similar height over this range, on an arbitrary scale with pump fluence and normalization unstated. A flat raw field is not by itself a flat β, which also depends on absorption and optical factors (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d
- **Summary:** Fig. 2c,d traces have similar peak height from 2000 to 5300 nm.

### C-05: Onset and cutoff window

**Claim (verbatim).** "This allows circularly polarized near- to mid-infrared pulses to drive a helicity-odd terahertz response that manifests three hallmarks of quantization: a sharp onset, … and an abrupt long-wavelength cutoff imposed by Pauli blocking." (Abstract)

**Internal evidence.** Fig. 3 rises from 0.37 (1600 nm) to 2.47 (2000 nm). The last signal is at 5300 nm and zero at 6000 nm, with nothing between, so the edge is bracketed to 207–234 meV; its shape is not resolved. Flat traces at 6000 and 6500 nm appear in Fig. 2c,d.

**Literature.** A sharp high-energy collapse of βτ was also seen in undoped RhSi, without quantization [C-002], so a sharp edge is not specific to quantization.

**Alternatives.** The onset could reflect other band edges; the calculation assigns it to R-point transitions. Loss of signal at long wavelength could include pump power or detection limits; pump fluence and noise floor per wavelength are not given, and no undoped control in the same setup is shown (P-4).

**Standard practice.** Points between 5300 and 6000 nm would show whether the cutoff is abrupt.

**Strongest reading.** A helicity-odd emission window from about 1600–2000 nm to between 5300 and 6000 nm, consistent with Pauli blocking at a node about 0.2 eV below E_F. That is not evidence of quantization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** Pump-fluence-normalized points between 5300 and 6000 nm, and the same scan on undoped RhSi.
- **Summary:** The data show a rise from 1600 to 2000 nm and a signal lost between 5300 and 6000 nm; these edges fit Pauli blocking but are not hallmarks of quantization by themselves.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
