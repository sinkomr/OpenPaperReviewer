# Group C: Noise spectroscopy

### C-01: Flat noise spectrum outside the excursion

**Check.** Fig. 3d (light grey) is flat near 0.8 to 1 kHz from about 2 kHz to 100 kHz; above that it scatters with dips.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flat over two decades in the plotted spectrum.

### C-06: Roll-off at the resonator linewidth, thermal photons

**Claim (verbatim).** "with a roll-off corresponding to the readout resonator bandwidth, indicating that noise is dominated by thermal photons in the readout resonator" (Sec. III)

**Internal evidence.** Fig. 3d has no fit to the outside spectrum, no marked linewidth, and the linewidth of this qubit (qubit 1, dataset 2) is not stated; the only kappa given, 326 kHz, is in App. E4 for dataset 6. Above 100 kHz the points dip and scatter, so a corner is hard to see. In Fig. S9e (dataset 3, same qubit) the outside spectrum does not show a clean roll-off either.

**Literature.** Bland et al. fitted a thermal-photon model to a Ta-on-Si qubit (kappa/2pi = 288 kHz, fitted 299 +/- 8 kHz) [C-001]. That is a different measurement and supports the mechanism being common on the platform, not this spectrum.

**Alternatives.** Any white noise with a high cut-off would look the same over the clean part of the range.

**Standard practice.** A fit with the measured kappa of the same qubit (P-9).

**Strongest reading.** A flat background consistent with what was earlier attributed to thermal photons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, App. E4; C-001
- **Would settle it:** a Lorentzian fit of the outside spectrum against that qubit's measured kappa.
- **Summary:** No fit or linewidth is shown for this qubit.

### C-02: Excess noise in the excursion, corner 365 kHz

**Check.** Fig. 3d,e shows the plateau rising about four-fold, and the difference follows a Lorentzian with scatter growing above 500 kHz. The +/- 18 kHz is presumably a fit error; its origin is not stated (P-2). The extraction assumes Gaussian stationary noise, which App. F says can fail in excursions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The rise and the fitted corner are visible for this excursion.

### C-03: Variable correlation times

**Claim (verbatim).** "Other excursions exhibit excess noise different roll-off frequencies (Appendix E 4), indicating that they arise from a noise source with variable correlation times." (Sec. III)

**Internal evidence.** Fig. S9c: 454 +/- 36 kHz (dataset 6, qubit 4), with a fit that misses the data between 0.3 and 2 MHz. Fig. S9f: no roll-off (dataset 3). Fig. S10: unphysical discontinuities. The 365 and 454 kHz values differ by 89 kHz, 2.2 times their combined quoted error, and come from different qubits.

**Alternatives.** Different resonator linewidths on different qubits, or different sources.

**Strongest reading.** Excess-noise spectra differ in shape between excursions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, S9, S10
- **Would settle it:** corners from several excursions on one qubit with its kappa stated.
- **Summary:** Shapes differ; one source with a variable correlation time is not shown.

### C-04: Non-Gaussian noise implies a few individual fluctuators

**Claim (verbatim).** "we observe non-Gaussian or non-stationary effects in the qubit noise environment [26] (Appendix F). This suggests that the added noise during an excursion is caused by a small number of individual fluctuators" (Sec. III)

**Internal evidence.** Stretched exponent n near 0.75 during the dataset 3 excursion (Fig. S11); upward-sloping spectra (Fig. S10). The authors' own simulation of one stationary telegraph fluctuator gives n from about 0.97 to 2.9 (Fig. S12b), so it does not reproduce this. n < 1 appears only when the rate or strength is redrawn shot to shot (Fig. S12c,d), with a minimum of 0.80 and no physical model for the redrawing.

**Literature.** Müller et al. model a near-resonant TLS shifted by thermal fluctuators, mainly for relaxation [C-004]; Schlör et al. use it for dephasing [C-002].

**Alternatives.** Any source whose dephasing rate changes during the averaging window gives a sum of exponentials, hence n < 1; this does not count fluctuators.

**Standard practice.** A noise test that distinguishes few from many sources, such as telegraph switching resolved in time or a measured distribution of qubit frequency (P-8, P-11).

**Strongest reading.** The noise in that excursion is not stationary Gaussian noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S10-S12, App. F
- **Would settle it:** single-shot frequency tracking during an excursion showing discrete levels.
- **Summary:** The authors' one-fluctuator model does not give n < 1 without an added unexplained variation.

### C-05: Other mechanisms ruled out

**Claim (verbatim).** "Correlating noise spectroscopy measurements with lifetime and coherence measurements allows us to rule out other possible physical mechanisms that may be responsible for T1 and T2E excursions." (Sec. III)

**Internal evidence.** The 1/f argument applies to the Fig. 3 excursion. Quasiparticle bursts are excluded by timescale, not slow changes of quasiparticle density. Photon shot noise is rejected because it cannot cause relaxation. That argues against photons as the whole cause, not as the cause of the excess dephasing, and the excess corner (365 +/- 18 kHz) is near the only stated linewidth, 326 kHz (2.2 quoted errors; given for another qubit). App. E4 does answer for two other excursions: one corner (454 +/- 36 kHz) differs from that qubit's 326 kHz, and another shows no roll-off, neither as expected for resonator photons. No such comparison is possible for Fig. 3 without its kappa.

**Literature.** Residual resonator photons give pure dephasing only [C-008]; Bland et al. found it a significant source on this platform, with a corner at kappa [C-001].

**Alternatives.** A rise in resonator photon population, or a common disturbance that raises both rates. Fig. 4b shows that during the dataset 7 excursion loss also rises far from resonance (D-02), so not all of that event is a narrow resonance.

**Standard practice.** Measure photon population (Stark shift or injected-noise control) inside and outside excursions, and log temperatures (P-3, P-9).

**Strongest reading.** Millisecond quasiparticle bursts and 1/f noise do not explain the excess noise of the Fig. 3 excursion; photons alone do not explain the T1 rise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Figs. 3e, 4b, App. E4; C-001; C-008
- **Would settle it:** photon population and qubit kappa measured during an excursion.
- **Summary:** Resonator photons are not excluded for the Fig. 3 excursion, and common disturbances are not tested.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: C-01 split into C-01 and C-06
