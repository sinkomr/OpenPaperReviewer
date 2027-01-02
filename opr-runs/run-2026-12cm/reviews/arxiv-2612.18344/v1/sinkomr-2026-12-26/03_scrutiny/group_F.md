# Phase 3: Group F, Millikelvin comparison

### F-01: Al2O3 versus ALD SiO2 at 1.5 K and 300 mK

**Claim (verbatim).** "At both 1.5 K and 300 mK, ALD Al2O3 exhibits lower carrier mobility and a stronger remote Coulomb scattering contribution than ALD SiO2." (Abstract)

**Internal evidence.** Fig. 6 caption and legend: the two millikelvin devices are A1 (HDP SiO2) and C (Al2O3). Wafer B (ALD SiO2) appears only in Fig. 5 at 1.5 K. The Results text says 'HDP SiO2' for the 300 mK comparison.

**Literature.** The HDP and ALD SiO2 stacks differ in cap (0 against < 2 nm) and deposition, so one does not stand for the other at 300 mK.

**Alternatives.** At 1.5 K B and A1 agree in mobility (not in mean np: 0.70 against 0.61e11), and B was not measured at 300 mK.

**Standard practice.** The device named in the claim is measured at both temperatures. (P-9, P-11, P-15)

**Strongest reading.** At 1.5 K, Al2O3 (C) has lower mobility than ALD SiO2 (B); at 300 mK, one Al2O3 device has lower mobility and a larger Dingle ratio than one HDP SiO2 device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6 caption; p. 12-13
- **Would settle it:** The 300 mK data for a wafer-B device, or a corrected abstract.
- **Summary:** At 300 mK no ALD SiO2 device is shown; the comparison there is with one HDP SiO2 device.

### F-02: np temperature independent for ALD SiO2

**Claim (verbatim).** "The percolation density remains temperature independent for ALD SiO2" (Abstract)

**Internal evidence.** Fig. 6d belongs to A1 per the caption ('two devices fabricated with HDP SiO2 and ALD Al2O3'). No other temperature series exists in the paper.

**Literature.** A temperature-independent np near 5.5e10 for this HDP stack agrees with ref 38 (preprint), which finds np essentially unchanged from 1.5 to 0.3 K [C-008].

**Alternatives.** None needed: the attribution is what differs.

**Standard practice.** Data for the named stack. (P-9, P-11)

**Strongest reading.** np is temperature independent within about 1e9 cm-2 for one HDP SiO2 device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6 caption, Fig. 6d; C-008
- **Would settle it:** np(T) on a wafer-B device, or correct 'ALD SiO2' to 'HDP SiO2'.
- **Summary:** Fig. 6d is the HDP SiO2 device A1; no temperature series for ALD SiO2 is shown.

### F-03: Al2O3 np falls to the SiO2 value

**Claim (verbatim).** "whereas it decreases markedly for ALD Al2O3, from a higher value at 1.5 K to one comparable to ALD SiO2 at 300 mK." (Abstract; p. 13, Fig. 6e)

**Internal evidence.** Fig. 6e: 6.14 to 5.00e10, a 19% fall. The comparison value (5.5e10) is from HDP A1. The same device's 1.5 K value lies at or below the lowest of the five wafer-C devices in Fig. 5d (0.617-0.827e11; mean 0.73). How it was chosen is not said. ALD SiO2 itself averages 0.70e11 at 1.5 K, against 0.73 for wafer C, so the 1.5 K gap between the two ALD dielectrics is much smaller than the A1 comparison suggests.

**Literature.** np decreasing on cooling with activated form is reported for Si MOSFETs [C-007] and [C-002].

**Alternatives.** Charge history, cryostat change or thermal cycling between temperatures could move np; the paper does not state the protocol, while ref 38 warms to room temperature between points [C-008].

**Standard practice.** Several devices, a representative choice, and a stated gate-history protocol (P-7, P-21). (P-7, P-15, P-17, P-21)

**Strongest reading.** One Al2O3 device's np falls from 6.1 to 5.0e10 between 1.5 and 0.3 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, 6d-e
- **Would settle it:** np(T) on two or more wafer-C devices with median-like 1.5 K values, plus wafer B.
- **Summary:** Shown for one Al2O3 device, the lowest-np end of its wafer, compared with an HDP and not an ALD SiO2 device.

### F-04: Dielectric difference in np shrinks

**Check.** Wafer C's 1.5 K spread (2.1e10) exceeds both the 1.1e10 fall and the 0.6e10 initial offset seen on one device; the other C devices were not cooled. The conclusion also speaks of 'the ALD devices' although ALD SiO2 was not cooled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, 6d-e; Conclusions
- **Would settle it:** The same devices as for F-03.
- **Summary:** One device of each dielectric cannot carry a statement about the dielectrics when 1.5 K spread on wafer C is larger than the change.

### F-05: Mobility rises on cooling everywhere

**Check.** Fig. 6a: A1 gain vanishes near 5.5-6e11 (the text says negligible there), so 'entire range' is slightly too strong. Low-density gain matches ref 38 [C-008].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** For A1 the two curves merge or cross near 6e11.

### F-06: Dingle ratios 35.5 and 17

**Claim (verbatim).** "the Al2 O3 device shows a substantially higher Dingle ratio (35.5) than the SiO2 device (17)." (p. 13, Fig. 6b-c)

**Internal evidence.** tau_t = mu m*/e = 43 ps at mu = 4.0e5 cm2/Vs, so the printed ratios follow from the printed tau_q. A least-squares slope of the digitised markers gives 2.14 ps (Fig. 6b; ratio about 20) and 1.31 ps (Fig. 6c; about 33). In 6b the inset's dashed envelope matches Eq. 1 with 2.62-2.65 ps, but the plotted points do not have that slope. The points' extrapolated intercepts are 3.6 and 6.6, where Eq. 1 requires ln 4 = 1.39, and their ordinates do not match the inset amplitudes (about 1.8 against 0.3 at 0.58 T in 6b).

**Literature.** Ref 39 notes that non-linear Dingle plots signal inhomogeneity [C-010]; these are linear.

**Alternatives.** A fit with prefactor fixed at 4 and a free-intercept fit give different tau_q; the paper does not say which it used.

**Standard practice.** State the fit constraint, show the fitted line through the points, give uncertainties (P-18). (P-3, P-12, P-18)

**Strongest reading.** The Al2O3 device's Dingle ratio is higher by roughly 1.6 to 2.1 times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b-c, Eq. 1, p. 13
- **Would settle it:** The extracted amplitudes, the fit constraint and tau_q with uncertainty.
- **Summary:** Al2O3 is higher, but the SiO2 Dingle points give tau_q = 2.14 ps and a ratio near 20, not 2.61 ps and 17.

### F-07: Activation energy 184 ueV

**Check.** Refit of np = n0 + A exp(-b/T) to the digitised points: 204 ueV; residual-based 68% range 191-219, 95% 150-280 ueV. The form is used in refs 40 and 41 [C-009] [C-007]. No uncertainty is printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e; C-009
- **Would settle it:** Fit uncertainty and more temperatures on more devices.
- **Summary:** Five points and three parameters; a refit of digitised points gives about 150-280 ueV at 95%.

### F-08: Charged-impurity scattering at low T

**Check.** Matches the screening account in ref 38 [C-008]. Electron temperature and gate history at 0.3 K are not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Temperature-dependent screening is the standard reading and the wording is cautious.

### F-09: Few shallow traps in SiO2 device

**Check.** Ref 41 links np(T) to shallow traps at Si/SiO2 in MOSFETs and has no Al2O3 data [C-007].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6d; C-007
- **Would settle it:** A source comparing shallow-trap densities under the two dielectrics.
- **Summary:** The inference is hedged, but ref 41 studies only Si/SiO2 and makes no comparison with Al2O3.

## Group F summary

- Verdicts: 1 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
