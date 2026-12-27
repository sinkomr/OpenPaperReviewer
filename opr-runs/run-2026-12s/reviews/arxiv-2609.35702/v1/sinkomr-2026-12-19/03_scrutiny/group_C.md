# Group C: Charge repump and ionization

### C-01: 905 nm repump recovers the charge state with 95 % efficiency

**Claim (verbatim).** "a 905 nm repump laser that recovers the vanadium charge state with 95 % efficiency" (Abstract; p.6)

**Internal evidence.** Fig. 3b shows efficiency against pulse length for four repump powers (1.7, 4.7, 18, 50 µW) and a single-exponential fit in total energy; the curves approach 94–95 % (read, ± 1 %). Fig. S9b shows the histograms of counts in the charge check for each condition, with a threshold and a quoted efficiency. The efficiency is defined as the fraction of post-repump charge checks above a fixed count threshold (SI p.12), after the emitter was driven dark by strong resonant light. Measurements are on SE1 in one device. The 5 % remainder is attributed to "back-conversion" without a test. The error bars in Fig. 3b are small for 18 and 50 µW and visible for 4.7 µW.

**Literature.** Earlier work on V⁴⁺ in SiC repumped with visible or UV light [15, 16]; none gives a comparable number for a fibre-delivered near-infrared repump.

**Alternatives.** A threshold-based efficiency includes the readout error of the charge check (misclassification of a dark emitter as bright or the reverse); the paper gives no misclassification rate. With one million probe cycles per check at 240 pW, the bright and dark histograms in Fig. S9b appear well separated, so the error should be small.

**Standard practice.** Replicates across emitters or devices are normally shown for a protocol efficiency; the claim in the abstract is general but the evidence is one emitter.

**Strongest reading.** For SE1 in this device, 95 % of charge checks after a saturating 905 nm pulse are bright, with a repump scaling with pulse energy. As an operational charge-recovery fidelity this is what is claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. S9
- **Summary:** Measured on one emitter with a threshold-based definition; the value follows from the histograms shown.

### C-02: Whole optical interface through one lensed fibre

**Check.** Fig. 2a and SI Fig. S4 show excitation, 905 nm injection through a WDM, collection through a circulator, and the filters all behind a single lensed fibre. Demonstrated for the experiments shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The setup diagrams and the data taken with it show single-fibre excitation, repump and collection.

### C-03: SE1 turns off without repump

**Check.** Fig. S8a shows SE1 bright for about 4 min and dark after about 4.7 min; the text says it "ionizes and does not return".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S8a shows the permanent loss of signal.

### C-04: Repump depends only on total energy

**Check.** The four curves of Fig. 3b are fitted by one exponential in energy over a 30-fold range of power (1.7 to 50 µW) and pulse lengths from about 0.04 s to 3 s. Points at 1.7 µW for 1 s (1.7 µJ), 4.7 µW for 0.3 s (1.4 µJ) and 18 µW for 0.1 s (1.8 µJ) lie at similar efficiency, 80–90 %, which is the collapse claimed. Error bars are small compared with the scatter between powers at the shortest pulses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Efficiencies at similar pulse energy but different power agree to within the plotted scatter.

### C-05: The dark state "may be V³⁺"

**Claim (verbatim).** "it does imply it may be V3+" (SI p.12)

**Internal evidence.** Energy-only scaling (C-04) is taken to imply a one-photon process. A 905 nm photon is 1239.84/905 = 1.37 eV. The acceptor level V³⁺/V⁴⁺ is at E_C − 1.11 eV (± 0.08) and the donor level V⁴⁺/V⁵⁺ at E_C − 1.57 eV (± 0.09) in 4H-SiC (abstract opened; C-007), so one photon can lift an electron from V³⁺ to the conduction band (1.37 > 1.19) but cannot drive V⁵⁺ → V⁴⁺ directly. The text keeps both possibilities ("does not definitively establish") and describes a donor-assisted route for V⁵⁺.

**Literature.** C-007 supports the levels used.

**Alternatives.** A background-defect-mediated route for V⁵⁺ is allowed by the paper itself; no experiment separates them.

**Strongest reading.** A single-photon route is simplest if the dark state is V³⁺; V⁵⁺ is not excluded. The claim is worded this way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p.12, Fig. 3b; C-007
- **Summary:** Hedged inference from the photon energy and the cited levels; the paper says it is not conclusive.

### C-06: Ionization rate scales with exponent 1.73 ± 0.08

**Check.** Fig. 3c (nine points, no error bars, 0.15–5.5 nW): the end points give a slope ln(600)/ln(37) ≈ 1.8, consistent with the fit. Local slopes between neighbouring points range from about 1.3 to 2.8 (for example 0.42 → 1.0 nW, 0.32 → 3.6 Hz), so the scatter about the line is larger than a ± 0.08 uncertainty on the exponent would suggest. A superlinear dependence is clear; the quoted precision is not obviously supported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** error bars on each rate and the fit's reduced χ².
- **Summary:** Exponent ≈ 1.7 with clear superlinearity; the ± 0.08 looks too small for the scatter.

### C-07: 905 nm reduces parasitic absorption and heating compared with visible or UV

**Claim (verbatim).** "This repump restored the desired charge state with high efficacy while significantly reducing the parasitic absorption and heating associated with conventional higher energy visible or ultraviolet repump wavelengths [15–17]." (p.3)

**Internal evidence.** No measurement in the paper compares the 905 nm repump with a visible or UV repump in these cavities: no cavity-resonance drift, no temperature reading, no absorption data. The text argues from the photon energy relative to the Si gap (1.17 eV, i.e. 1060 nm at 3 K, p.5). 905 nm is still above the Si gap, so the cavity material absorbs it. SI Fig. S11 shows a 140 MHz emitter shift after each 1 s, 4.7 µW pulse that takes about 180 ms to recover, a perturbation which the paper does not compare with other wavelengths. The cooling-power remark (p.6) is qualitative.

**Literature.** [15]–[17] used visible or UV repump in bulk SiC; they could not report parasitic absorption by a Si cavity that they did not have. They are cited for the conventional repump, which is a correct use.

**Alternatives.** That longer wavelengths reduce absorption in Si is a plausible expectation, but a "significant" reduction in this device is untested.

**Standard practice.** A comparative advantage claim would normally show a measurement under both wavelengths, for example the cavity resonance shift or the sample temperature at equal charge-recovery fidelity.

**Strongest reading.** A 905 nm repump through the fibre works at 95 % efficiency in these devices; its advantage over visible or UV light is an expectation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5, SI Fig. S11 (no comparison shown)
- **Would settle it:** cavity resonance shift and sample temperature under 905 nm and 532 nm repump at equal recovery fidelity.
- **Summary:** The advantage over visible or UV repump is argued, not measured; the working 905 nm repump itself is shown.

### C-08: Triggered repump reduces repump-induced spectral diffusion

**Check.** SI Fig. S11 and Table 2 show that each repump pulse shifts SE1 by 142 ± 1 MHz, which relaxes with a probe-time constant of 21.0 ± 0.4 ms (182 ms real time). A scheme with two repumps in 12 s scans therefore perturbs the emitter less often than a repump at every wavelength step, which is the stated rationale. The paper does not compare linewidths or drift between the two schemes. Fig. S8 (no repump) gives 675 ± 40 MHz, "slightly narrower" than with repump (SI p.11).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S11, Table 2, SI p.11
- **Would settle it:** PLE linewidth and drift with a repump at every step against the triggered scheme.
- **Summary:** The repump-induced shift is measured; the benefit of fewer repumps is inferred.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
