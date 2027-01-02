# Phase 3: Group C

### C-01: diode effect at zero field

**Claim (verbatim).** "the diode response remains finite at zero applied magnetic field" (Results, p. 4; Fig. 3b; Abstract)

**Internal evidence.** Fig. 3b: ΔIsw ≈ +1.05 µA (η ≈ 3 %) at B = 0. Fig. 3f, magnet removed: ΔIsw ≈ 1.2 µA at 0.1, 0.8 and 1.4 K, many distribution widths apart. Fig. 3e shows 17.1 against 15.8 µA. The zero-field currents differ between panels (23.35, 19.1 and 17.1 µA in Figs. 3f, 3a, 3e) with temperatures stated only for 3f; the sign and rough size of ΔIsw agree.

**Literature.** Ref. [6] reports a zero-field diode of similar size in TaS2/NbSe2 junctions [C-001].

**Alternatives.** Instrumental offset or heating: the reversed junction, read with the same method, gives no difference (Fig. 4b), and reversing sweep order is reported to change nothing. Residual field is treated under D-04.

**Standard practice.** Histograms of 1000 sweeps meet practice (P-12). State temperature for Figs. 3a, 3e.

**Strongest reading.** As written: a difference between switching currents at zero applied field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3e, 3f
- **Summary:** Well-separated switching distributions at zero applied field.

### C-02: maxima near B⋆ and linear dependence

**Check.** Fig. 3a puts the maximum of Isw+ at about −0.6 mT and of |Isw−| at about +1.2 mT, not near ±2 mT; the orange lines, at about ±1.7 mT, coincide on the positive side with an abrupt drop. Between those lines Isw+ is not monotonic and neither branch is linear throughout; opposite, roughly linear slopes are seen only within about ±1 mT. The reading uncertainty is about 0.1 mT and the field step 0.3 mT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** A corrected statement of where the maxima and jumps are.
- **Summary:** Fig. 3a places the maxima at −0.6 and +1.2 mT.

### C-03: suppression and sign reversal above B⋆

**Check.** Fig. 3a shows both currents dropping beyond about ±1.6 mT and Fig. 3b shows ΔIsw changing sign near ±3 mT, which is above B⋆ as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in Fig. 3a,b.

### C-04: B⋆ compared with lower critical field

**Claim (verbatim).** "The characteristic field B ⋆ , of the same order as the thermodynamic lower critical field reported for related TMD superconductors" (Results, p. 4)

**Internal evidence.** B⋆ is an in-plane field on a thin-flake junction. No Hc1 value is quoted and no estimate for this geometry is made.

**Literature.** The cited values are for bulk crystals; [40] measures with the field along c, under pressure [C-009]; [2] is bulk NbSe2 and NbS2 (abstract) [C-010].

**Alternatives.** B⋆ could be set by junction geometry (first Josephson vortex), by a pinned vortex or by edge barriers.

**Standard practice.** Quote the two numbers and correct for demagnetization and field direction.

**Strongest reading.** No quantitative agreement is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-009; C-010
- **Would settle it:** An estimate of the in-plane first-penetration field for these flakes.
- **Summary:** Compares fields of different direction and geometry, with no numbers.

### C-05: even-in-B component

**Claim (verbatim).** "In contrast, a finite even-in-B component emerges at low fields and remains finite at nominal zero field, revealing a spontaneous contribution to the nonreciprocal response." (Results, p. 4–5; Fig. 3d)

**Internal evidence.** At B = 0 Fig. 3b gives ΔIsw ≈ +1.05 µA. The even part [ΔIsw(B) + ΔIsw(−B)]/2 is not constant: about +0.9 µA at |B| = 0.6 mT, about −0.5 µA at 1.5 mT, near zero at 2.4 mT. ΔIsw crosses zero at +0.5 mT with slope about −1.9 µA/mT, so a rigid field offset of +0.5 mT would give the same central region. Fig. 3d shows jumps at unequal fields on the two sides.

**Literature.** None needed.

**Alternatives.** A field offset (magnet remanence or a trapped vortex) reproduces the low-field data of Fig. 3b. The magnet-removed data of Fig. 3f argue against remanence as the whole cause.

**Standard practice.** A field-offset calibration, e.g. symmetrizing the Fraunhofer pattern, and sweeps in both directions (P-11).

**Strongest reading.** ΔIsw is non-zero at nominal zero field; the field sweep alone does not separate an even component from a shifted odd one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3d
- **Would settle it:** The offset-corrected even part with its uncertainty, from up and down field sweeps.
- **Summary:** Field data alone cannot separate an even part from an offset; Fig. 3f carries the zero-field result.

### C-06: model of the polarity reversal

**Claim (verbatim).** "The observed polarity reversal is reproduced only when both a non-sinusoidal current-phase relation and an asymmetric phase distribution are included" (Results, p. 4; Fig. 3c; ED Fig. 3; Methods)

**Internal evidence.** Methods writes I = Σn ∫ In sin(nφ(x) + φ0) dx, maximized over φ0. This equals Im[e^{iφ0} Σn In∫e^{inφ}], whose maximum and minimum over φ0 are equal and opposite for any In and φ(x): the formula as written gives η = 0 identically. A numerical check by the reviewer confirms this, and gives η ≠ 0 with I2 = 0.4 I1 when the phase term is sin(n(φ + φ0)), with η = 0 at I2 = 0. So Fig. 3c and ED Fig. 3 must have used something other than the printed formula. With the corrected form, the need for I2 ≠ 0 follows analytically. The low-field part is a free linear term Ic∓aB, not derived.

**Literature.** The screening-current picture of [20] is for out-of-plane field on film strips [C-005].

**Alternatives.** Other phase textures or non-uniform Jc with I2 may also reverse the sign; only one vortex ansatz is explored, so "only when" holds within this model family.

**Standard practice.** Print the equation used, parameter values (Leff, a, γv) and code (P-6).

**Strongest reading.** Within the intended model, a second harmonic and an asymmetric phase are both needed for a high-field diode effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods equations; Fig. 3c; ED Fig. 3
- **Would settle it:** The corrected current expression and parameter values.
- **Summary:** The printed formula cannot produce any diode effect; the figures need the corrected form.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
