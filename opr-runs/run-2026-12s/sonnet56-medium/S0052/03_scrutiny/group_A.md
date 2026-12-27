# Scrutiny: Group A, Device, measurement and processing

### A-01: SAW drives Co magnetization

**Claim (verbatim).** "Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling." (Abstract)

**Internal evidence.** The only evidence is a field-dependent increase in S21 at one harmonic. The excitation is never isolated: θ is unstated, no angular dependence is shown, and no absorption or phase shift is reported. The 145 ns gate does not contain the SAW (A-05).

**Literature.** SAW-driven FMR in ferromagnet/LiNbO3 devices is established: it appears as resonant attenuation with a fourfold dependence on field angle [C-002, C-003]. The paper shows neither signature.

**Alternatives.** Electromagnetic feedthrough modified by the Co film's microwave permeability near FMR (the film is 4 × 4 mm² and metallic), a field-dependent change in the reference or calibration, or a processing effect. Nothing shown excludes these.

**Standard practice.** P-25: the angle dependence is the usual fingerprint. P-24: the gate fails.

**Strongest reading.** A field-dependent feature near 220 Oe at about 3.52 GHz is plotted for the Co device and not for the bare one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.3 time gate and delay length; paper: Figs. 3-4; C-002; C-003
- **Would settle it:** S21 magnitude and phase against field for several θ (including 0° and 90°), with a gate at the measured SAW arrival time.
- **Summary:** No absorption, no angle dependence, and a gate that cannot contain the SAW: excitation by the SAW is not demonstrated.

### A-02: Hot deposition narrows linewidth

**Claim (verbatim).** "These improvements result in narrower ferromagnetic resonance linewidths and more reproducible magnetization dynamics" (p.3, Device description)

**Internal evidence.** No comparison film, structural data or repeat measurements are shown.

**Literature.** No source cited.

**Alternatives.** Linewidth could be set by other factors.

**Standard practice.** A comparison sample or a citation would be expected.

**Strongest reading.** The one film shows a single resonance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3; paper: Fig. 2a
- **Would settle it:** FMR linewidths of films grown at room temperature and at 600 K.
- **Summary:** No film grown at another temperature, no linewidth value and no reproducibility data are given.

### A-03: 16 µm wavelength

**Claim (verbatim).** "resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)" (p.3)

**Internal evidence.** 2(4+4) = 16 µm follows from the design. The plotted harmonics give f1 = 3.52/11 = 0.320 GHz, so v = f1 λ = 0.320e9 Hz × 16e-6 m = 5.12 km/s. With v = 3.98 km/s the fundamental would be 3978/16e-6 = 249 MHz and the 11th harmonic 2.73 GHz; 0.32 GHz corresponds to λ = 3978/0.320e9 = 12.4 µm.

**Literature.** The free-surface velocity of 128° YX LiNbO3 is quoted as 3978.2 m/s [C-004]; a measured Ni/LiNbO3 device of the same cut gives 3912 m/s [C-001]. Metallization lowers the velocity.

**Alternatives.** A different acoustic mode (for example a leaky or longitudinal one) could be faster, but the paper states Rayleigh waves. A mistyped electrode width or frequency axis would explain it.

**Standard practice.** Fundamental frequency and velocity are normally quoted and agree.

**Strongest reading.** The design values give 16 µm if they are correct; the measured frequencies then do not belong to the stated Rayleigh mode.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; paper: p.3; C-004
- **Would settle it:** The IDT pitch measured from a micrograph and the raw S21 with a frequency axis.
- **Summary:** 16 µm and the plotted 0.32 GHz spacing imply about 5.1 km/s, far above the 3.98 km/s Rayleigh velocity of this cut.

### A-04: Delay-line geometry

**Claim (verbatim).** "lateral dimensions of 4 × 4 mm2 [...] separated from the nearest IDTs by approximately 1 mm" (p.3)

**Internal evidence.** The paper gives a 4.2 mm delay line, a 4 × 4 mm² film at its centre and about 1 mm to each IDT. 1 + 4 + 1 = 6 mm > 4.2 mm. Fig. 1a shows the film nearly filling the gap, consistent with about 0.1 mm clearance.

**Alternatives.** '1 mm' may be a slip for 0.1 mm, or 4 × 4 mm² may be wrong.

**Standard practice.** Device dimensions should be consistent because transit time and attenuation depend on them.

**Strongest reading.** The film covers most of a gap of a few mm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 dimensions; paper: Fig. 1a
- **Would settle it:** Corrected dimensions from the mask layout.
- **Summary:** A 4 mm film with 1 mm clearance on each side needs about 6 mm, not the stated 4.2 mm.

### A-05: Time gate isolates SAW

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p.3)

**Internal evidence.** Gate: 145 ± 22.5 ns, i.e. 122.5 to 167.5 ns. Transit over 4.2 mm at 3978 m/s: 4.2e-3 m / 3978 m/s = 1.06 µs. Over only the film's 4 mm: 1.0 µs. To arrive at 145 ns the wave would need 4.2e-3/145e-9 = 29 km/s; in 145 ns a 3978 m/s wave travels 0.58 mm. Even at 5.1 km/s (the speed implied by A-03) the transit is 0.82 µs.

**Literature.** Time gating is standard for SAW-FMR [C-002, C-003]. The same 145 ns, 45 ns values appear in [12] for a 438 µm delay line [C-001], where the transit time, 438 µm / 3912 m/s ≈ 112 ns, is of the order of the gate (though just below its 122.5 ns start).

**Alternatives.** The delay line may be much shorter than stated, or the gate may be misreported. Either would mean the description is wrong; if the gate is as stated, what was measured is not the SAW.

**Standard practice.** P-24: state the measured time-domain response and show the SAW arrival inside the gate.

**Strongest reading.** The description of the gate and of the device cannot both be right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.3 gate, delay length and velocity class; C-004; C-001
- **Would settle it:** The time-domain transform of S21 showing crosstalk, SAW arrival and the gate window, with the true IDT separation.
- **Summary:** A SAW crossing at least 4 mm arrives near 1 µs; a 122 to 168 ns window cannot contain it.

### A-06: Odd harmonics in S21

**Claim (verbatim).** "The spectrum exhibits well-defined odd-order acoustic harmonics corresponding to the resonant modes supported by the IDTs." (p.3, Fig. 1b)

**Internal evidence.** Six peaks at odd multiples of 0.32 GHz are shown. |S21| is plotted from 0 to +16 dB (and +12 dB in Fig. 3); a passive delay line cannot have |S21| above 0 dB, so the scale must be offset or normalized and the paper does not say how. The 3rd, 7th and 11th are as strong as their neighbours.

**Literature.** For a metallization ratio of 0.5 a SAW-FMR study reports the 1st, 5th, 9th and 13th as the strongest harmonics [C-002]; another reports several odd harmonics with weak 9th and 13th [C-001]. Fabricated electrodes deviate from nominal, so this is a flag only.

**Alternatives.** Offset or normalized amplitude; time-domain artefacts.

**Standard practice.** Insertion loss in dB with its calibration plane.

**Strongest reading.** The plot shows a periodic series of passbands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-002
- **Would settle it:** Raw calibrated |S21| with the reference stated.
- **Summary:** Peaks at odd multiples are plotted, but the dB scale is positive for a passive line and unexplained.

### A-07: Geometry maximizes coupling

**Claim (verbatim).** "This geometry maximizes the dynamic magnetoelastic interaction responsible for exciting ferromagnetic resonance through the strain" (p.3)

**Internal evidence.** Text and Fig. 1a define θ but give no value, neither here nor in any figure.

**Literature.** For longitudinal SAW strain the in-plane driving field scales as sin θ cos θ and vanishes at 0° and 90° [C-002, C-003]; uniaxial anisotropy and shear strain shift the details.

**Alternatives.** Another θ could give a weaker or null coupling.

**Standard practice.** P-25: state θ and show the dependence.

**Strongest reading.** A geometry with an in-plane field at some angle to kSAW was used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3, Fig. 1a; C-002; C-003
- **Would settle it:** The value of θ and a θ sweep.
- **Summary:** The angle θ is never given, and the coupling depends strongly on it, vanishing at 0° and 90°.

### A-08: Linear-unit subtraction

**Claim (verbatim).** "the measured transmission coefficients were first converted from logarithmic (dB) units into linear transmission coefficients before calculating the differential transmission." (p.6; Fig. 3 caption)

**Internal evidence.** Off resonance, a linear difference of equal signals is 0, whose dB value is minus infinity, but Fig. 4 is 0 dB there. From Fig. 3a (≈ 12 dB) and 3b (≈ 8 dB), read to ± 1 dB: linear difference 10^1.2 - 10^0.8 = 15.8 - 6.3 = 9.5, i.e. 9.8 dB; dB difference 4 dB. Fig. 4 shows 3.8 dB, which matches a dB difference (equivalently a ratio). Fig. 3c shows an essentially flat surface at 0 rather than a 3.8 dB or a 9.8 dB feature.

**Alternatives.** 'Differential' may mean the ratio of linear values, which equals the dB difference; then only the wording is wrong. Either way the excess is visible directly in Fig. 3a against 3b and no conclusion quotes its size, so the finding is Minor. The Fig. 3c mismatch is judged under C-04.

**Standard practice.** P-9: give the formula.

**Strongest reading.** The dB excess of the bilayer over the reference near 220 Oe is about 4 dB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; paper: Figs. 3a-c, 4
- **Would settle it:** The formula used and the arrays behind Figs. 3 and 4.
- **Summary:** Fig. 4 reads 0 dB off resonance and Fig. 3 peaks differ by about 4 dB, as for a dB difference, not a linear one.

### A-09: 11th harmonic choice

**Claim (verbatim).** "because its frequency coincides with the ferromagnetic resonance condition of the Co layer, thereby maximizing the efficiency of the magnetoelastic coupling" (p.3-4)

**Internal evidence.** From f = 2.8 sqrt(H(H+6.9)) (GHz, kOe): 1.61, 2.25, 2.89 and 3.52 GHz resonate at 48, 92, 151 and 222 Oe. All are reachable fields. No measurement supports 'maximizing'.

**Alternatives.** Selection may follow from where the signal was seen.

**Standard practice.** P-22: state the selection rule.

**Strongest reading.** At 3.52 GHz the Kittel fit predicts resonance near 222 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4; paper: p.5 Kittel equation
- **Would settle it:** Coupling measured at each harmonic over a field range covering its resonance.
- **Summary:** 3.52 GHz resonates near 220 Oe, but every harmonic has a resonance field, so this does not single out the 11th.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
