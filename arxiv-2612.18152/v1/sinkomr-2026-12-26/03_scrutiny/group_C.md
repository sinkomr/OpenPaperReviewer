# Scrutiny, group C: GHz response and magnetic resonance

### C-01: GHz structure

**Claim (verbatim).** "In the frequency regime above ≈ 1 GHz, the microoptics exhibit resonances in the deflection amplitude" (Sec. II B; Fig. 2(b))

**Internal evidence.** Minima near 1.0, 1.75 and 3.0 GHz; maxima near 1.5, 2.75 and 3.25 GHz. The variations (tens to more than 100 urad) are far larger than the marker size. The sweep is coarse, one device, no repeat shown.

**Literature.** Not needed.

**Alternatives.** Electrical resonances of the drive line would also give such structure; the claim as worded only reports the structure in the response of the assembled device.

**Standard practice.** Repeat sweeps and a second device would strengthen it.

**Strongest reading.** The assembled deflector's response is non-monotonic with peaks and dips between 1 and 4 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** The measured response has clear minima and maxima between 1 and 4 GHz; their origin is judged separately.

### C-02: GHz deflection comparable to low frequency

**Claim (verbatim).** "At specific frequencies (e.g., 2.75 GHz), the deflection power becomes comparable to that at low frequencies" (Sec. II B; Fig. 2(b); Abstract ('several GHz'))

**Internal evidence.** Fig. 2(b): about 230 urad (2.75 GHz) and 236 urad (3.25 GHz), 75-80% of the low-frequency value, at the same nominal 125 mA. At 3.0 GHz it is only about 161 urad and above 3.5 GHz it falls below 100 urad. 'Comparable' holds in this sense; nothing shows stronger-than-low-frequency switching.

**Literature.** Not needed.

**Alternatives.** Current peaking in the drive line could produce the maxima; this changes the explanation, not the measured angle.

**Standard practice.** Replicate and give uncertainties (P-9).

**Strongest reading.** Deflection of roughly three quarters of the low-frequency value at two GHz frequencies, in one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** 230 urad at 2.75 GHz and 236 urad at 3.25 GHz against 300 urad at 10 MHz.

### C-03: perpendicular deflection

**Claim (verbatim).** "the dipolar deflector, which nominally deflects the electron beam only along one dimension, also deflects the beam in the perpendicular direction at these resonance frequencies" (Sec. II B; Fig. 2(b) insets)

**Internal evidence.** The insets show open ellipses at 1.0, 3.0 and 3.25 GHz, a nearly closed trace at 2.75 GHz and a line at 0.75 and 1.25 GHz. 1.0 GHz is a minimum, not a maximum. Appendix S1: at 1 MHz the trajectory is 'slightly elliptical'. The perpendicular motion is therefore not specific to the resonances.

**Literature.** None.

**Alternatives.** A phase-shifted second field component from the yoke or strip geometry, or from a residual lens field.

**Standard practice.** Tabulate ellipticity against frequency (P-10).

**Strongest reading.** The trace becomes clearly elliptical at some GHz frequencies, including 3 and 3.25 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) insets; Appendix S1
- **Would settle it:** Minor-to-major axis ratio and phase at every frequency of the sweep.
- **Summary:** Ellipses appear at 3 and 3.25 GHz but also at the 1 GHz minimum, and Appendix S1 reports slight ellipticity at 1 MHz.

### C-04: low-field FMR branches

**Claim (verbatim).** "At lower magnetic fields (µ0 Hstat ⪅ 15 mT), however, additional sharp resonances are visible for both in-plane (IP) and out-of-plane (OOP) orientations" (Sec. II B; Fig. 2(c); Extended Data Fig. 2)

**Internal evidence.** Extended Data Fig. 2 shows extra branches in all six maps (OOP features extend to about 100 mT, since the 15 mT figure applies to IP). A field-independent band near 6 GHz in the maps is not discussed. At 30 mT the saturated mode is near 5 GHz; Kittel estimate f = 28 GHz/T*sqrt(B(B+1.0 T)) = 4.9 GHz, in agreement.

**Literature.** Not needed.

**Alternatives.** Setup resonances are field independent and do not explain dispersing branches.

**Standard practice.** Show line cuts and the background subtraction (P-11).

**Strongest reading.** The claim as written for the in-plane case; the OOP field range is wider.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), Extended Data Fig. 2
- **Summary:** Additional branches below the saturated-state resonance are visible in the maps for three heights and two orientations.

### C-05: stripe origin

**Claim (verbatim).** "This indicates that the observed resonances result from the interaction of stripe domains with microwave radiation." (Sec. II B)

**Internal evidence.** The branches appear inside the region (ii)/(iii) field range taken from the Kerr loop and change with film height. This is a correlation on different samples of nominally the same geometry; no micromagnetic mode calculation is given.

**Literature.** Ref. [22] is cited for similar stripe-domain resonances; only its bibliographic record could be confirmed [C-013].

**Alternatives.** Edge or yoke-domain modes of an unsaturated structure would also appear only at low field.

**Standard practice.** Mode simulation or a saturated-versus-striped comparison (P-11).

**Strongest reading.** The claim as written, at the level of 'indicates'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), 2(c); C-013 unverified
- **Summary:** The extra branches lie in the stripe-domain field range, which is a reasonable assignment for thick permalloy.

### C-06: FMR and ED frequencies match

**Claim (verbatim).** "the observed FMR resonances occur at similar frequencies as those in the ED measurements (corresponding to µ0 Hstat = 0 mT)" (Sec. II B; Fig. 2(b), 2(c))

**Internal evidence.** The paper gives no FMR frequencies. In Fig. 2(c) the sharp branches fall from about 2 GHz at -5 to -10 mT to below 1 GHz near zero field; at zero field the map shows broad weight between roughly 2 and 4.5 GHz without resolved lines at 2.75 or 3.25 GHz (reading uncertainty about +/-0.3 GHz). The deflection maxima are at 1.5, 2.75, 3.25 GHz. The paper notes remaining differences and attributes them to sample-to-sample variation or drive nonlinearity, neither tested.

**Literature.** None.

**Alternatives.** With enough broad features and a wide tolerance, some overlap between two spectra in the 1-5 GHz band is expected by chance.

**Standard practice.** Compare on one frequency axis, same device (P-12).

**Strongest reading.** The FMR spectra show absorption in the same few-GHz band as the deflection maxima.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 2(c); Extended Data Fig. 2(f)
- **Would settle it:** The zero-field FMR line cut over 0.5-5 GHz plotted over the deflection sweep for the same chip, with a list of peak frequencies.
- **Summary:** Both span a few GHz, but no zero-field spectrum or frequency list is given, and the ED peaks cannot be matched to FMR lines.

### C-07: FMR causes the enhancement

**Claim (verbatim).** "suggesting that these are the same phenomenon and that ferromagnetic resonance is responsible for the enhanced deflection at GHz frequencies" (Sec. II B; Sec. III; title)

**Internal evidence.** Evidence: FMR maps show GHz modes in pole pieces of the same geometry (different samples, different excitation: coplanar waveguide in cryostat), and the deflection sweep is non-monotonic. The conclusion states the frequencies 'were identified as' magnonic resonances. No device-level test connects a deflection peak to a mode. The dashed 'band limit' curve in Fig. 2(b) has no stated model, fit or measurement, so the excess above it cannot be judged; if it were a calibrated circuit response it would be strong evidence.

**Literature.** Ref. [22] concerns films, not beam deflection, and was not readable [C-013]. An RF-biased TEM study reports having to suppress standing waves on its line [C-002].

**Alternatives.** (1) Impedance mismatch, bond-wire inductance and cable standing waves change the current with frequency and produce both peaks and dips; not excluded. (2) Electric-field deflection from voltage on the strips at GHz could add a phase-shifted perpendicular component; not excluded. (3) Magnetic resonance of the pole pieces; consistent with the data.

**Standard practice.** A mechanism claim needs a measurement whose outcome differs between it and the circuit explanation (P-6, P-13).

**Strongest reading.** The pole pieces have stripe-domain resonances in the GHz band, and these are a plausible contributor to the deflection peaks seen there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II A-B, Figs. 2(b), 2(c); no electrical characterization; C-002
- **Would settle it:** Deflection versus frequency per measured strip current, plus a control: the same line and chip with no pole pieces, or with the pole pieces saturated by a static field, which should remove magnon peaks and keep circuit ones.
- **Summary:** Stripe-domain resonances exist in the pole pieces, but electrical resonances of the drive line are not excluded as the cause of the deflection peaks.

### C-08: precession causes perpendicular deflection

**Claim (verbatim).** "it is likely responsible for the additional perpendicular deflection of the electron beam seen in Fig. 2 (b)" (Sec. II B)

**Internal evidence.** The argument is qualitative: precession has an in-plane circular projection. Elliptical traces at the 1 GHz minimum and at 1 MHz (Appendix S1) show that other sources of a second component exist.

**Literature.** None.

**Alternatives.** Geometric field components, electric deflection, residual fields.

**Standard practice.** Measure phase and axis ratio (P-10).

**Strongest reading.** Precession is one possible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) insets; Appendix S1
- **Would settle it:** Ellipticity and rotation sense versus frequency with a static saturating field on and off.
- **Summary:** Ellipticity also appears off the maxima and at 1 MHz, where no precession is expected, and no test is made.

### C-09: tunability

**Claim (verbatim).** "These frequencies were identified as magnonic resonances mediated by magnetic stripe domains in the pole pieces of the deflectors which can be tuned by changing the pole piece material or geometry." (Sec. III)

**Internal evidence.** Extended Data Fig. 2 shows the FMR branch pattern changing between 300, 500 and 800 nm. There is one material and one deflection sweep. 'Identified' inherits the limit of C-07.

**Literature.** [22] not readable beyond its record [C-013].

**Alternatives.** Deflection peaks set by the circuit would not move with height.

**Standard practice.** Vary the parameter and watch the claimed observable (P-13).

**Strongest reading.** The magnetic resonance spectrum of the pole pieces depends on their height.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 2; Fig. 2(b)
- **Would settle it:** Deflection sweeps on devices of 300, 500 and 800 nm height, normalized to measured current, showing peaks that move with the FMR branches.
- **Summary:** FMR branches change with height, but no other material was tried and no deflection peak was shown to move with geometry.

### C-10: sub-ns switching

**Claim (verbatim).** "that are switchable on sub-nanosecond timescales" (Sec. III; also Sec. I)

**Internal evidence.** The GHz data are time-averaged patterns under continuous sine drive. A sinusoid at 3 GHz moves the beam on a 100 ps scale, but a resonant enhancement is narrow-band and does not give arbitrary sub-ns switching. The only time-resolved deflection measurement is at 1 MHz with about 40 ns resolution (Appendix S1).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show rise time or a GHz time-resolved trace (P-14).

**Strongest reading.** The deflectors can be driven sinusoidally with substantial amplitude at periods of about 300 ps, in steady state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** A time-resolved measurement of the beam position under a burst or step drive, or under GHz sine drive.
- **Summary:** Steady sinusoidal deflection at up to 3.25 GHz is shown; no step or gated switching, rise time or ring-up is measured.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-10
- Registry changes made in this phase: none
