# Phase 3: Group A, Materials, devices and setup

### A-01: The "core-shell ZIF-8@ZIF-67" coating

**Claim (verbatim).** "We investigate this coupling using 128° YX lithium niobate devices coated with ZIF-8 or core–shell ZIF-8@ZIF-67 metal–organic frameworks." (Abstract; title)

**Internal evidence.** Synthesis is described by masses and volumes (Sec. II.A, p. 2); the product is "light-purple" against the white ZIF-8 seed, which indicates that Co is in the product. Fig. 1c (p. 2) shows XRD of both materials: the peak positions agree (strongest line near 2θ = 7.5°, then about 10.5°, 12.8°, 18°, read from the plot, ±0.3°); only the relative intensity of the first line differs. Fig. 1a and 1b are SEM images at different magnifications (2 µm and 500 nm bars). Fig. 1a shows irregular aggregates, Fig. 1b separate near-spherical particles. Nothing in the paper measures where Zn and Co sit: no EDS or other elemental map, no TEM, no XPS, no Zn:Co ratio. The reagent amounts show that the Co source is in large excess over the seed: 10 mmol Co against 0.25 g ZIF-8 (1.10 mmol Zn, M = 227.6 g/mol), so Co:Zn is about 9:1, and complete conversion of Co into ZIF-67 (M = 221.1 g/mol) would give up to 2.21 g, about 8.8 times the seed mass. That is an upper bound; yield is not reported. So the final solid could be mostly ZIF-67 around a small ZIF-8 core (shell far thicker than the core), a Zn/Co mixture, a mixture of ZIF-8 and separately nucleated ZIF-67, or a core-shell particle, and the paper's data do not distinguish them.

**Literature.** Tang et al. [C-011] (abstract opened) report core-shell ZIF-8@ZIF-67 by seed-mediated growth, so the route can in principle give a shell. The paper cites no source for its own route.

**Alternatives.** Physical mixture; solid solution (metal exchange); separately nucleated ZIF-67 on ZIF-8; thick shell. Nothing in the paper rules any of them out, because the two frameworks are isostructural and diffract at the same angles.

**Standard practice.** A claim of core-shell architecture is normally backed by a spatially resolved composition measurement (P-27, an unverified judgement), plus yield and Zn:Co ratio (P-28). Neither is given.

**Strongest reading.** A crystalline sodalite-type ZIF that contains Co, grown in the presence of ZIF-8 seeds, was coated on the device and differs from ZIF-8 in the gas response. The shell architecture itself is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a-c, Sec. II.A; C-011
- **Would settle it:** EDS mapping or a TEM cross-section of individual particles, plus bulk Zn:Co ratio (ICP or XPS) and yield.
- **Summary:** XRD and SEM cannot show a shell on isostructural ZIFs; only a Co-containing ZIF grown from ZIF-8 seeds is established.

### A-02: Apparent k²_eff and Q of the uncoated device

**Claim (verbatim).** "Analysis of uncoated-device RF measurements yielded an apparent effective electromechanical coupling coefficient … of 6.52 ± 0.46% and a conductance-linewidth Q-factor of 42.1 ± 2.1." (Sec. II.D, p. 2)

**Internal evidence.** Only S21 is shown (Fig. 2b). The conductance spectrum from which a linewidth Q would be taken is not shown, the extraction of k²_eff is not described, and the source of the ± (repeat fits, several devices, fit error) is not stated. Both values come with an uncertainty, which is the right form, but the reader cannot check any of it. Nothing in the paper depends on the numbers.

**Standard practice.** An extraction from conductance with the fit shown (P-3, P-25). Missing detail here is a gap, not an error.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D, Fig. 2b
- **Would settle it:** the conductance spectrum with the fit and a definition of the uncertainty.
- **Summary:** values stated without the conductance data, method or source of uncertainty; no conclusion depends on them.

### A-03: RF features retained after coating

**Claim (verbatim).** "The comparable apparent Q values indicate that well-defined RF features are retained following coating" (Sec. II.D, p. 3)

**Internal evidence.** Fig. 2b: the coated trace keeps a dip of about 1.1 dB depth near 300.7 MHz, so a broad feature is retained. The Q values (42.1 ± 2.1 and about 40 ± 1.5) come from conductance data that are not shown, and the paper itself adds that "their different conductance characteristics preclude a direct comparison of intrinsic acoustic damping." The two traces also differ in baseline (the coated trace is about 0.4 to 0.5 dB higher, ±0.05 dB) and in fine structure (several narrow dips between 292 and 299 MHz are absent after coating), so a like-for-like before/after comparison is not what Fig. 2b shows, or the device changed in a way the text does not describe (Q-8).

**Strongest reading.** A broad S21 dip survives coating; Q is not a valid basis for saying so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Sec. II.D
- **Would settle it:** before/after S21 of the same device, and the conductance data behind Q.
- **Summary:** a dip persists after coating, but the Q comparison rests on unshown data the paper says cannot be compared directly.

### A-04: VOC concentrations of 0.5 to 20 ppm

**Claim (verbatim).** "VOC concentrations ranged from 0.5 to 20 ppm." (Sec. II.C, p. 2)

**Internal evidence.** A syringe pump feeds liquid into a vapour-generation line that is mixed with N2 through two mass-flow controllers at 100 sccm total (Fig. 2a). No dilution scheme, syringe size, pump rate or calibration is given and no independent measurement (PID, FTIR, GC) is reported. A calculation shows why this matters: at 100 sccm and 25 °C (24.5 L/mol), 0.5 ppm acetone needs 2.0e-9 mol/min, i.e. 0.15 nL/min of liquid; 20 ppm needs 6.0 nL/min; methanol needs 0.08 and 3.3 nL/min. These are very low rates for direct infusion (I did not look up the pump's specified range), so a second dilution stage is probable ("dilution flows" are mentioned), and the accuracy of the lowest point is unknown. A constant fractional error in concentration does not change beta; an error that varies with concentration, such as wall adsorption of methanol at 0.5 ppm, does.

**Strongest reading.** The set points are nominal values 0.5 to 20 ppm; they are uncalibrated and carry no uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C, Fig. 2a
- **Would settle it:** an independent concentration measurement at 0.5, 5 and 20 ppm and a stated uncertainty.
- **Summary:** nominal ppm set points are stated; no calibration, verification or uncertainty, and the required liquid rates are nanolitres per minute.

### A-05: Operating point near the S21 minimum

**Claim (verbatim).** "Rather than tracking resonance-frequency shifts, we monitor the transmission parameter S₂₁ at 301 MHz, near a pronounced antiresonance-associated transmission minimum." (Introduction, p. 1)

**Check.** Fig. 2b: the core-shell device has its minimum at 300.66 MHz (text); 301 MHz is 0.34 MHz off the minimum, well inside a dip of about 10 MHz width. For the ZIF-8 device no spectrum is shown (Q-8), so "near a minimum" is shown for one of the two coated devices only. "Antiresonance-associated" is the authors' reading of a two-terminal single-IDT transmission dip and is not tested. As a description of what was done, the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the readout frequency lies close to the dip of the core-shell device; the ZIF-8 device spectrum is not shown.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (B-03, C-03, E-03), A-04 (B-01)
- Registry changes made in this phase: none
