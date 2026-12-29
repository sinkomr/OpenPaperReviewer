# Scrutiny, group B: Instrument, field nulling and calibration

### B-01: residual field below 0.25 mOe

**Claim (verbatim).** "which was compensated by the magnetic field applied from a Helmholtz coil to yield a near zero magnetic field of less than ~0.25 mOe." (Sec. II, p.3)

**Internal evidence.** No measurement of the residual field, of its uniformity or of its stability is shown. p.3 says a Helmholtz coil; p.18 says a coil wound in the sample stage. 0.25 mOe is 25 nT. In the deposited maps [C-009] a fitted plane changes corner to corner by about 3000 nT (30 mOe equivalent) over 300 x 300 um2 in Fig. 4(b), about 3600 nT in Fig. 4(a), and 340-390 nT in Figs. 5(a) and 6(a). The 40 K map of Fig. 5(b) changes by 57 nT. The smoothed backgrounds of Figs. 4(a) and 4(b) correlate at r = 0.93.

**Literature.** Zero-field fluxoid experiments check for a residual field through the balance of the two polarities [C-003] and measure the response to an applied field [C-001].

**Alternatives.** The background could be instrumental (a position-dependent SQUID offset) and not a field at the sample. Nothing in the paper or deposit separates the two. Most of the slope cannot be a field that acted during cooling: in Fig. 4(a) the background means of the two halves differ by about 1500 nT around an applied 500 nT, which would put antivortices on the low side, and none are seen there. A smaller real gradient remains possible: field-cooled maxima are about twice as dense on the high side (20 against 9, which if set by the local field means about 900 against 400 nT), and in Fig. 4(b) positive features sit on the high side and negative ones on the low side. Sample or pinning inhomogeneity could also contribute to that asymmetry.

**Standard practice.** A measured field map at the sample position, or a field sweep through zero showing where trapped-flux density and polarity balance (P-24). (checklist P-23, P-24)

**Strongest reading.** The field was nulled at some point or on average to an unknown accuracy; the value +-0.25 mOe over each scanned area is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), 6(a); C-009; C-003; C-001
- **Would settle it:** Cool the same 300 x 300 um2 area in a series of fields through zero with both signs, map the background at T > Tc and T < Tc, and publish the compensation procedure.
- **Summary:** No field calibration is shown, and the deposited maps carry an unexplained slope far above 25 nT.

### B-02: one quantum per field-cooled vortex

**Check.** Counts in Fig. 3 roughly follow H times area. A refit of five isolated Fig. 3 vortices with free flux gives 0.90-1.05 flux quanta [C-009]. The printed Phi_a/Phi0 values use a flux quantum near 2.0e-15 Wb and are 3-4 % high.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-009
- **Summary:** Counts follow the applied flux and isolated Fig. 3 vortices fit one flux quantum.

### B-03: standoff from field-induced vortices

**Check.** The six values in Fig. S5 average 6.63 um (standard deviation 0.22 um). A refit of five Fig. 3 vortices gives 7.0 +- 0.35 um [C-009]. The calibration holds for the Fig. 3 scan; its transfer to other scans is B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5; C-009
- **Summary:** Six values average 6.63 um, and a refit of Fig. 3 agrees.

### B-04: standoff uncertainty is harmless

**Claim (verbatim).** "However, this uncertainty is small enough not to change the outcome of this work." (Sec. II, p.3)

**Internal evidence.** Roughness below 1 um is shown (Fig. S4). Refitting ten field-induced vortices of the deposited Fig. 4(a) map with lambda held near zero and one flux quantum gives z = 5.3 +- 0.6 um (standard deviation); with z = 6.6 um several of them need 1.3-1.9 quanta. With z and flux both free, z is poorly fixed (5-9 um). So, if each holds one quantum (the map integral of isolated ones is near one), the standoff differs between scans by more than the quoted 0.3 um (chip tilt 10 degrees, p.18).

**Literature.** None needed: in the paper's Eq. (1) the profile depends only on z + lambda, and in the London refits a change of z moves lambda by nearly as much.

**Alternatives.** The background gradient of B-01 could bias the Fig. 4(a) refit; the fit includes a local plane.

**Standard practice.** z calibrated from field-cooled vortices in the same area and cool-down session as each analysed image (P-25). (checklist P-22, P-25)

**Strongest reading.** The error in z cannot produce the broadest features (lambda 5-9 um), but it is as large as the fitted lambda of the narrow ones (about 1-2 um).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II p.3, Appendix A p.10; C-009
- **Would settle it:** Field-cool each analysed area without moving the sensor and fit z there.
- **Summary:** Field-cooled vortices in the 300 um scan need z near 5.3 um, not 6.6 um.

### B-05: 2.5 um resolution

**Claim (verbatim).** "The resulting spatial resolution of this SSM system is ~2.5 µm [47]." (Sec. III A, p.5)

**Internal evidence.** The pickup loop is 10 um across and z is 6.6 um; the field-induced vortex of Fig. 3(d), a near point source, has a width of about 12 um.

**Literature.** The abstract of [47] describes a 10 um one-turn coil and states no resolution [C-008]; full text not reached. A review of the technique puts resolution at about the sensor size when z is much less than it [C-011].

**Alternatives.** 2.5 um may be a positioning or deconvolved figure; the paper shows no deconvolution.

**Standard practice.** Resolution quoted for the geometry used (P-26). (checklist P-26)

**Strongest reading.** Features are sampled at 2-5 um steps with a response roughly 10 um wide.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-011
- **Would settle it:** The measured width of a known small source, or the passage in [47].
- **Summary:** A 10 um loop about 6 um away cannot resolve 2.5 um; the source abstract gives no such figure.

### B-06: tear-drop shape from the sensor

**Check.** All field-cooled vortices of both signs have tails in one direction, as a sensor lead or loop asymmetry would give. The cited papers were not opened; the explanation is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a,b), S5
- **Summary:** Common orientation of the tails points to the sensor.

### B-07: current ring of a field vortex

**Check.** The inversion of an isolated high-signal vortex gives a ring with the expected sense. The size of the hole is set by the instrument response, not by the vortex core.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e)
- **Summary:** The high-signal inversion shows the expected ring.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04
- Registry changes made in this phase: none
