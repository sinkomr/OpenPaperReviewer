# Group C: YBCO resonator performance

### C-01: Resonances narrow markedly below Tc

**Claim (verbatim).** "Below Tc = 89 K, the transmission resonances narrow markedly." (Abstract)

**Internal evidence.** Fig. 4a,b: broad peaks at 90 K, sharp ones at 70 K and 5 K. Fig. 7c: FWHM of the 7-cm-1 mode falls from ≈ 1 cm-1 near Tc to ≈ 0.045 cm-1 at 5 K (more than 20×), of the 32-cm-1 mode from ≈ 1 to ≈ 0.2 cm-1. The normal-state spectra serve as the built-in comparison (P-7), and the same device and spectrometers are used above and below Tc. The narrowing sets in at the temperature where ε′ turns negative (Fig. 3a), tying it to superconductivity.

**Literature.** Same behaviour reported for MoRe [C-001] and earlier YBCO etalons (not checked).

**Alternatives.** Instrumental narrowing can be excluded: TDS and BWO agree at 90 K (C-05), and the BWO resolves the narrow lines (A-04). Substrate loss falling on cooling could narrow lines slightly, but the bare sapphire was measured separately and the change is concentrated at Tc.

**Standard practice.** Adequate; no uncertainties on FWHM, but the effect is an order of magnitude.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: 5-K figures of merit

**Claim (verbatim).** "At 5 K, selected resonances exhibit linewidths down to 0.043 cm−1, quality factors Q = 150–300, and peak power transmittances of 0.47–7.3%." (Abstract)

**Internal evidence.** Table I lists four resonances. Recomputed Q = νpeak/FWHM: 7.2/0.043 = 167; 18.05/0.06 = 301; 28.9/0.11 = 263; 32.4/0.21 = 154; all match the table (P-4). The range 150–300 and Trpeak 0.47–7.3 % match Table I and Fig. 5. The 28.9-cm-1 peak of ≈ 7.5 % is visible in Fig. 4b. The Fig. 4 inset quotes FWHM ≈ 0.045 cm-1 and the text "≈ 1.3 GHz" for the same line, versus 0.043 in Table I; these agree within the evident precision. Two caveats: (i) "selected resonances": only four of the roughly seven BWO peaks between 7 and 33 cm-1 are tabulated, and Fig. 4b shows peak heights between about 3 % and 7.5 % at neighbouring modes, so the table is not the full set (P-19); (ii) no uncertainty is given for any entry, and how FWHM and Trpeak were extracted from BWO scans (lineshape fit or direct reading, frequency step, absolute normalization) is not described (P-14, P-21, P-23, P-40). With FWHM down to 1.3 GHz, a coarse BWO step would underestimate Trpeak and overestimate FWHM; that would make the numbers conservative rather than inflated.

**Literature.** Not applicable (new device).

**Alternatives.** Standing waves between the device and cryostat windows could modulate Trpeak by tens of percent of its value; the irregular heights in Fig. 4b may reflect this or real differences. Not addressed.

**Standard practice.** Device papers normally give fitted linewidths with uncertainties and the lineshape used (P-31, P-33). Their absence lowers confidence but not the verdict: the values are internally consistent and shown in the spectra.

**Strongest reading.** At 5 K, the four tabulated resonances have FWHM 0.043–0.21 cm-1, Q ≈ 150–300 and Trpeak 0.5–7 %, without stated uncertainties.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Finesse up to 84

**Check.** With FSR ≈ 3.58 cm-1 (n = 3.1, d = 0.45 mm; App. B gives "approximate 3.6 cm−1 mode spacing"), F = 3.58/0.043 = 83, 3.58/0.06 = 60, 3.58/0.11 = 33, 3.58/0.21 = 17, matching Table I (84, 61, 32, 17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Q of order 100 near 50 K

**Claim (verbatim).** "Quality factors of order 100 persist near 50 K." (Abstract)

**Internal evidence.** Fig. 7d (log scale): at ≈ 50 K the 7-cm-1 mode has Q ≈ 130 and the 32-cm-1 mode Q ≈ 105; at ≈ 60 K about 130 and 65. Fig. 7c gives consistent FWHMs (≈ 0.05 and ≈ 0.3 cm-1 near 50 K). The data are TDS or BWO points from the same device. No uncertainties, but "of order 100" is a coarse statement.

**Literature.** Not applicable.

**Alternatives.** Temperature offset between sensor and sample in a He-flow cryostat could shift the temperature axis by a few kelvin; it does not change "near 50 K" materially. Thermometry is not described (P-23).

**Standard practice.** Adequate for an order-of-magnitude statement.

**Strongest reading.** As written, for the two modes measured (≈ 7 and ≈ 32 cm-1).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: TDS and BWO agree in the normal state

**Check.** Fig. 4b shows the 90-K TDS (open) and BWO (full) spectra overlapping across the BWO range. Supports the use of both instruments together.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Opposite cooling trends of Trpeak

**Check.** Fig. 7a: 32-cm-1 mode from ≈ 1.8 % at 90 K to ≈ 5.3 % at 5 K; 7-cm-1 mode from ≈ 1.2–1.6 % at 90 K to ≈ 0.45 % at 5 K. Text values (1.9→5 %, 1.6→0.4 %) agree with the plot within reading precision and with Table I (0.47 %, 5.3 %).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Trends correlate with dissipative conductivity

**Claim (verbatim).** "These trends correlate with the dissipative conductivity [Figs. 2(a) and 6(a)], which is suppressed at high frequencies but enhanced at low frequencies on cooling." (Sec. III.B)

**Internal evidence.** Fig. 3b: σ at 7.2 cm-1 rises from ≈ 6 × 10^3 S/cm at Tc to ≈ 12.5 × 10^3 at 5 K; at 50 cm-1 it falls from ≈ 5 to ≈ 2 × 10^3. The opposite trends match C-06. The paper says correlation and adds that changing mirror reflectivity also enters, which is a fair statement of what is shown. No calculation of Trpeak from the extracted ε′, σ is presented to show that the film parameters reproduce the measured Trpeak(T), although the authors' Fresnel model could do so.

**Literature.** Not needed.

**Alternatives.** Substrate loss changes with temperature, standing waves: not quantified, but neither would give opposite trends at the two frequencies.

**Standard practice.** A model curve of Trpeak(T) from the measured film parameters would turn the correlation into a quantitative account (optional).

**Strongest reading.** As written: a correlation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Negative ε′ gives reflectivity, σ1 limits Trpeak

**Claim (verbatim).** "The large negative dielectric permittivity associated with superconducting screening supports strong mirror reflectivity, whereas finite dissipative conductivity ... limits the peak transmittance." (Abstract)

**Internal evidence.** Eq. B2: Trmax = |t12 t23|^2 e^(−2k0κ2d2)/(1 − a)^2; for lossless films and substrate this equals 1, so any shortfall comes from absorption in the films or the substrate. The sapphire loss was measured separately (Sec. II.B) and is small at low temperature, leaving the films' dissipative σ as the main loss. Fig. 6 shows the large negative ε′ and finite σ at 5 K. The paper does not show a calculation with σ set to zero, nor the split between film and substrate absorption, but the statement follows from the FP formula and the measured parameters.

**Literature.** Standard Fabry–Pérot physics; MoRe case in [C-001].

**Alternatives.** Additional loss from non-parallelism, beam divergence or finite aperture in a quasi-optical setup also lowers Trpeak and broadens lines; not discussed (P-39). For a monolithic plate these are usually small at 0.45-mm thickness, but beam walk-off at finesse ≈ 80 could matter at the lowest frequency.

**Standard practice.** Splitting loss channels with the Fresnel model would be good practice (optional).

**Strongest reading.** As written, with the caveat that optical (geometric) losses are not quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Trpeak limited by nodal quasiparticle absorption

**Claim (verbatim).** "However, the peak transmittance is limited to approximately 0.5–7% by residual sub-gap quasiparticle absorption consistent with the nodal structure of the d-wave order parameter." (Conclusion)

**Internal evidence.** The residual σ at 5 K (B-07) and its link to Trpeak (C-07, C-08) are shown. The assignment to nodal quasiparticles rests on B-05 (Partially Supported) and on the frequency dependence of σ. The paper itself states elsewhere that "imperfections in the films" may contribute (Sec. III.A), that "absorption due to film imperfections" limits transmittance (Sec. III.B), and that "the extrinsic part of this absorption may be reduced" (Conclusion). The fraction of σ1 that is intrinsic is not estimated. The 5-K low-frequency σ ≈ 12 × 10^3 S/cm and λ(0) ≈ 0.30 µm (close to a lower-quality film in [26]) point toward a sizeable extrinsic share, but this is not measured either.

**Literature.** Residual nodal absorption in YBCO is established in reviews [14] (abstract only, [C-009]); [26] and [25] associate thin-film defects with T^2 behaviour and added scattering [C-005, C-006].

**Alternatives.** (i) Disorder and grain-boundary or oxygen-deficiency losses in the 30-nm films; (ii) a degraded first film (A-02); (iii) CeO2 buffer or interface losses; (iv) quasi-optical losses (C-08). None is tested by a measurement (P-9).

**Standard practice.** Separating intrinsic and extrinsic contributions usually takes films of different quality or thickness, or a fit of σ1(ν,T) to a dirty d-wave model.

**Strongest reading.** At 5 K the peak transmittance is limited to 0.5–7 % mainly by residual sub-gap absorption in the YBCO films; that this absorption is nodal-quasiparticle in origin rather than extrinsic is consistent with but not distinguished from the alternatives, and the paper's own wording elsewhere allows both.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A p. 4; Sec. III.B p. 8; Conclusion; Fig. 3d; C-005
- **Would settle it:** σ1(ν,T) of films of different quality or thickness, or a dirty d-wave fit giving the intrinsic and extrinsic shares of the residual conductivity.

### C-10: Peak shift near Tc from internal reflection phase

**Claim (verbatim).** "These shifts in the frequency positions of the peaks are determined by the non-monotonic temperature dependence of the phase of the THz radiation reflection coefficient when the radiation is incident on the film from within the substrate, as illustrated in Appendix B." (Sec. III.B)

**Internal evidence.** App. B gives the phase sum 6.458 rad at 5 K and 6.968 rad at 80 K. From Φ = 2k0n2d2 + φ21 + φ23 = 2πm, a phase increase δφ shifts the peak by δν = −δφ/(4πn2d2) = −0.510/(4π × 3.1 × 0.045 cm) ≈ −0.29 cm-1. Fig. 7b shows the 7-cm-1 peak moving from ≈ 7.21 cm-1 at 5 K to ≈ 6.93 cm-1 near 80–85 K, a shift of ≈ −0.28 cm-1. The calculation thus reproduces sign and size, more than the "qualitative explanation" the appendix claims. The calculation uses a temperature-independent n2 = 3.1, so substrate index changes are excluded by construction; they are small in sapphire.

**Literature.** Not needed.

**Alternatives.** Thermal expansion and dn/dT of sapphire would shift peaks monotonically and by much less; they cannot give a dip at Tc.

**Standard practice.** Adequate.

**Strongest reading.** As written, for the 7-cm-1 YBCO mode; the MoRe analogue is not calculated here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-11: Weak temperature dependence at 5 K for YBCO

**Check.** Fig. 7a,c,d: YBCO Q, FWHM and Trpeak are nearly flat from 5 to ≈ 40 K, while the MoRe 6-cm-1 mode changes Q from ≈ 800 at 2.5 K to ≈ 200 at 5 K and collapses near 7.7 K. The abstract of [12] gives Tc = 7.7 K for the 30-nm MoRe film [C-001], so the paper's "Tc ≈ 7 K" is a rounding (minor). The comparison is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (D-01, D-05, E-01, E-03), C-04 (E-01, E-03)
- Registry changes made in this phase: none
