# Group C: Critical temperature and superfluid density

Re-read: p. 7, Fig. 2, Fig. 4a and inset (300 dpi).

### C-01: zero-stress Tc ~380 mK

**Check.** Fig. 4a (yellow) shows a resolvable zero-stress signal at 380 mK (≈ −1.2 Φ0/A in the inset) and none at 405 mK, so the onset lies between 380 and 405 mK; "~380 mK" is consistent within the temperature grid. The Tc criterion is not defined (P-24), and the value is within the range reported for Nb:SrTiO3 at this doping [24] (record checked, not opened).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Tc suppressed to ~250 mK at low stress

**Claim (verbatim).** "Under a small amount of compressive stress (blue line in Fig. 4a), the critical temperature is suppressed to ~250 mK." (p. 7)

**Internal evidence.** The blue points (local minimum of the amplitude after contact) in Fig. 4a are: 13 mK −12; 48 mK −13; 153 mK −30; 247 mK ≈ +2; 282 mK ≈ +3; 328 mK ≈ +1; 356 mK ≈ −2; 380 mK ≈ −0.2 (inset); 405 mK ≈ 0. The "~250 mK" appears to be where the blue points first reach zero. But:
1. The values at 247–328 mK are positive, which a superconductor cannot produce; the zero reference is uncertain by a few Φ0/A at contact (B-04).
2. Within that offset, the blue values at 356 and 380 mK are non-zero and negative, i.e. not obviously different from the yellow values there (−5 and −1.2). With an offset of ±3 Φ0/A the low-stress data cannot place a transition anywhere between ~200 and ~380 mK.
3. The blue curve is non-monotonic in temperature (−12 at 13 mK, −30 at 153 mK), which a simple shift of Tc would not produce; the "local minimum" is taken in the region the paper itself calls unstable (B-08).
4. No Tc criterion is defined, there is one sweep per temperature, and the minimum depends on the noisy excursions (P-15, P-17, P-24).

**Literature.** Not applicable.

**Alternatives.** A contact-induced background change or heating (B-04) would also make the minimum reach zero first near the zero-stress Tc.

**Standard practice.** A Tc at fixed stress would normally come from a temperature sweep at constant load, or from a defined criterion applied to data with uncertainties.

**Strongest reading.** In the low-stress region the diamagnetic signal is reduced, and at 247–328 mK it is not resolved from zero given the offset; a Tc value cannot be extracted from these data.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a (blue points at 247–380 mK, positive values); Fig. 2
- **Would settle it:** Temperature sweeps at fixed low load with a stated Tc criterion and a measured zero reference.

### C-03: Tc enhanced to >405 mK under high stress

**Claim (verbatim).** "Under high compressive stress (red line in Fig. 4a), the critical temperature is enhanced to >405 mK." (p. 7)

**Internal evidence.** The 405 mK panel of Fig. 2 (x200) shows a step from the noisy baseline to about −70 display units (≈ −0.35 Φ0/A) at the end of the sweep, against a noise of roughly ±15 display units (≈ ±0.08 Φ0/A): a resolved feature at several times the noise. The Fig. 4a inset plots ≈ −0.6 Φ0/A at 405 mK for the red point, larger than the ≈ −0.35 Φ0/A read from Fig. 2 (both readings uncertain). At 424 mK there is no signal at any stress. So a diamagnetic signal exists at 405 mK only under high stress. Two limits: (i) the zero-stress signal at 380 mK is −1.2 and the high-stress one −2.2 (a factor 1.8); if the high-stress state simply multiplies whatever is sensed by ~2–4 (B-06), a zero-stress signal below the noise at 405 mK (|χ| < 0.08) would become resolvable without any change in Tc; (ii) the sample temperature during contact is not measured (A-06, P-34). The temperature resolution is the 25 mK grid between 380 and 405 mK.

**Literature.** Not applicable.

**Alternatives.** Multiplication of a sub-noise residual signal (not excluded); temperature offset of the pillar during contact (not excluded).

**Standard practice.** A Tc shift is usually shown with a temperature sweep at fixed stress and a stated criterion (P-24).

**Strongest reading.** At 405 mK a diamagnetic signal is resolved under ~0.1 GPa but not at zero stress; the onset temperature under stress is at least 405 mK by the paper's thermometry. Whether this is a shift of Tc, rather than amplification of a residual signal, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (405 and 424 mK panels); Fig. 4a inset
- **Would settle it:** Temperature sweeps from 350 to 450 mK at fixed high load and at zero load, with a stated criterion.

### C-04: superfluid density reduced and enhanced

**Claim (verbatim).** "not only is the superconducting strength (i.e., superfluid density) reduced at low stress and enhanced at high stress, but also the critical temperature is suppressed and enhanced in the same way." (p. 7)

**Internal evidence.** No conversion from susceptibility to superfluid density is made: no field-coil current, no coupling model, no penetration depth. The estimate in B-06 (screening of a 3 μm-radius pillar with λ ≈ 0.9–1.6 μm [C-010]) shows that a 3–4-fold signal rise at 13 mK would require the pillar's screening to approach or exceed its geometric limit; a superfluid-density change of that size from ≲0.1% strain is not supported by anything in the paper. The Tc part rests on C-02 (Unsupported) and C-03 (Partially Supported).

**Alternatives.** As for B-04 and B-06.

**Standard practice.** A susceptibility-to-λ model for the pillar geometry.

**Strongest reading.** The diamagnetic signal changes in the stated directions; neither a superfluid-density change nor a Tc change of the stated kind is established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 4a; C-010
- **Would settle it:** A mutual-inductance model of the pillar converting the measured signal into λ at each stress.

### C-05: Fig. 4a extrema taken from Fig. 2

**Claim (verbatim).** "The susceptibilities at key extrema from Fig. 2 are plotted here against temperature." (p. 8, Fig. 4a caption)

**Internal evidence.** Checked by reading Fig. 2 panels against Fig. 4a (300 dpi; scale factor applied). Agreement within reading error at 13, 48, 153, 328, 356 and 380 mK (for example 328 mK, x6: −190/6 ≈ −32 vs −35 plotted; 356 mK, x16: −185/16 ≈ −11.6 vs −12). At 247 mK the Fig. 2 end point is ≈ −183 vs ≈ −155 in Fig. 4a; at 282 mK (x2) the Fig. 2 end point is ≈ −90 vs ≈ −117 in Fig. 4a, and the yellow point ≈ −19 vs ≈ −29. These differences are larger than plot-reading error. Possibly a different scale factor or extraction rule was used at these temperatures; the paper does not describe the extraction (P-2).

**Strongest reading.** Fig. 4a reproduces Fig. 2 at most temperatures; at 247 and 282 mK the plotted extrema do not match the Fig. 2 traces as drawn.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (247, 282 mK panels); Fig. 4a
- **Would settle it:** The numerical extrema and the scale factors used, or the raw sweeps.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
