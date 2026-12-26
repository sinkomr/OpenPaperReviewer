### C-01: Plateau onset bias

**Check.** In Fig. 2 the fit reaches the plateau near 9.3 µA; 9.31/13.9 = 0.67. The onset depends on the chosen 98% criterion, which is stated. The error-function form is that of the Fano-fluctuation model [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-009
- **Summary:** Recomputed and visible in the data.

### C-02: Saturated internal detection efficiency

**Claim (verbatim).** "the photon count rate reaches a plateau at 0.67 times the switching current, indicating saturated internal detection efficiency"

**Internal evidence.** Fig. 2: PCR − DCR is flat at 5.0×10⁵ /s (±1%) from about 0.69 to 0.975 of Ic.

**Literature.** A sigmoid approaching a plateau is the usual signature of saturated internal efficiency [C-009]; NbTiN devices show it [C-012].

**Alternatives.** A counting-threshold effect could shape the turn-on, because pulse height grows with bias (about 107 mV at 8 µA, Fig. 4b) and the counting level for Fig. 2 is not stated. A flat top over 30% of Ic is hard to produce that way. Source saturation is excluded at 5×10⁵ /s.

**Standard practice.** State the counting threshold and source mode (P-12); show count rate linear in power (P-11). Both are optional for this claim.

**Strongest reading.** The count rate saturates against bias over a wide range, which indicates saturated internal efficiency at 532 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-009
- **Summary:** Wide flat plateau after dark-count subtraction.

### C-03: Dark count rate up to 0.81 Ic

**Claim (verbatim).** "the dark count rate is at most 1 count/s up to 0.81 times the switching current"

**Internal evidence.** Fig. 2: at each bias from 0.68 to 0.806 of Ic the 1 s count is 0 (not plotted) or 1; the next points are about 4 /s at 0.82 and 11 /s at 0.835. The paper states the 1 s integration and 1 count/s resolution.

**Literature.** Very low dark rates are expected for waveguide NbTiN detectors [C-008].

**Alternatives.** Counting statistics (derivation): one count in 1 s is compatible with rates up to about 4.7 /s (one-sided 95%); seven single counts in the ten points of the range give a mean near 0.7 /s with a 95% upper value near 1.3 /s. The exponential rise above the range suggests about 1.5 /s at 0.806 Ic.

**Standard practice.** Longer integration near the top of the range (P-2, P-10). A better bound would sharpen the number but not change the conclusion that the rate is of order 1 /s or below.

**Strongest reading.** No more than one dark count was recorded in any 1 s interval up to 0.81 Ic, which at the stated resolution supports the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: p. 3
- **Summary:** Holds at the stated 1 count/s resolution; not a tighter statistical bound.

### C-04: System detection efficiency

**Claim (verbatim).** "The system detection efficiency, the plateau count rate divided by this photon flux, is 2.4 × 10−4."

**Internal evidence.** Derivation: 0.78 nW at 532 nm is 0.78×10⁻⁹ W / 3.73×10⁻¹⁹ J = 2.09×10⁹ photons/s; 5.0×10⁵ / 2.09×10⁹ = 2.39×10⁻⁴.

**Literature.** No outside source needed.

**Alternatives.** Power-meter error and drift scale the value directly; no meter, calibration or uncertainty is given, and no count rate against power is shown. Whether the source was continuous or pulsed is not stated.

**Standard practice.** Uncertainty budget and linearity check (P-2, P-3, P-11). At this precision (two figures) the value stands as an order-of-magnitude statement of system efficiency.

**Strongest reading.** The plateau rate divided by the stated incident flux is 2.4×10⁻⁴.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Fig. 2
- **Summary:** Arithmetic confirmed; no uncertainty given.

### C-05: Cause of the low system efficiency

**Claim (verbatim).** "The system detection efficiency is 2.4 × 10−4, limited mainly by the free-space coupling into the grating."

**Internal evidence.** No loss element is measured. The argument is that the grating was designed for 585 nm and accepts only a narrow angle out of the 0.82 NA cone.

**Literature.** Separating coupler loss from detector efficiency needs a calibration port [C-008].

**Alternatives.** Waveguide and taper propagation loss at 532 nm, window loss, spot misalignment, polarization, and absorption short of the simulation all lower the efficiency. The total loss is 36 dB; neither the grating efficiency nor the angular overlap is estimated, so the text does not show that coupling accounts for most of it.

**The paper's best reply.** By elimination: simulated absorption above 99.9%, saturated internal efficiency and a short guide leave the input as the place for the loss (p. 3). This is a reasonable expectation, but the simulation is in the missing supplement, and the paper itself says on p. 3 that separating on-chip efficiency from coupling loss needs reference structures the device does not have. The abstract states the attribution without that proviso.

**Standard practice.** A transmission measurement on a grating–waveguide–grating reference (P-13, P-5).

**Strongest reading.** Coupling into the mistuned grating is a likely large loss; how much of the 36 dB it accounts for is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-008
- **Would settle it:** Measured or simulated coupling efficiency at 532 nm for the actual illumination.
- **Summary:** Loss is attributed to coupling without any loss measurement or estimate.

### C-06: High on-chip detection efficiency

**Claim (verbatim).** "The simulated absorption of more than 99.9% of the fundamental TE mode and the saturated internal detection efficiency indicate that the on-chip detection efficiency is high"

**Internal evidence.** Rests on a simulated absorption (not supplied) and the plateau. The paper says reference structures are lacking and ends with that proviso.

**Literature.** On-chip efficiency is established with calibrated on-chip power [C-008].

**Alternatives.** Absorption below the simulation (film properties, gap, geometry) or loss at the waveguide–wire transition would lower it.

**Standard practice.** Calibration couplers (P-13).

**Strongest reading.** If the simulation is right, on-chip efficiency could be high. It has not been measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** An on-chip efficiency measurement with a reference port.
- **Summary:** An expectation from simulation; the paper itself says it cannot be separated.

### C-07: Behaviour at 4.5 K

**Check.** The data are in supplementary Fig. S5, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Supplementary Fig. S5.
- **Summary:** Only in the missing supplement.

### C-08: Dark-corrected plateau

**Check.** Fig. 2 open circles stay at 5.0×10⁵ /s up to 0.975; at the last point 6.8×10⁵ − 1.8×10⁵ = 5.0×10⁵.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Visible in the data.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
