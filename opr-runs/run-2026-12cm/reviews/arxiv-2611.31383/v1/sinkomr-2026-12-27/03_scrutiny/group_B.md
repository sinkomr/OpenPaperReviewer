# Group B: Excluding other origins

### B-01: Reflected MIR spectrum and propagation model exclude phase modulation

**Claim (verbatim).** "However, the reflected MIR spectra show no appreciable shift over the deployed excitation condition (Fig. S16), thereby precluding this mechanism." (p.2)

**Internal evidence.** The "mechanism" is plasma and Kerr self-phase modulation of the penetrated field. Two things are offered. (i) Fig. S16: peak-normalized reflected spectra, field-to-field spread roughly ±0.05 µm (read at 300 dpi), about ±1 meV. The reflected wave and the transmitted wave acquire different phases from the same index change, and the reflected spectrum averages over the whole pulse, so this bounds but does not measure the internal shift that is multiplied by the harmonic order. (ii) A propagation model (Eqs. S4–S10) giving |ΔE| < 2.8 meV. Its dielectric function has only Lorentz oscillators at 1.65–2.37 eV, fitted over the visible probe window and extrapolated to 0.164 eV. It has no free-carrier (Drude) term, although SI Sec. 11 says the lost spectral weight moves to low energy in an insulator–metal transition, and the same transfer to a Drude response is established for this compound [C-001].

**Order of magnitude (this review's estimate, assumptions stated).** ε(ω) = 6.85 − ωp²/[ω(ω + iγ)], ω = 0.164 eV, 6.85 from R = 0.2. ħωp = 1.0–2.0 eV (nc ≈ 0.11 per Cu with m* 0.5–2 me gives 0.9–1.9 eV; also from moving 10–30% of the Fig. S12 oscillator weight into a Drude peak), γ = 0.1–1 eV. The transmitted-field phase then changes by −0.3 to −1.2 rad. Spread over 50–150 fs, ħ|dφ/dt| = 1.3–16 meV per order of the harmonic, positive (blue), i.e. about 25–300 meV at HH19. The observed values are about 3 meV per order at HH5 and 14 at HH19. The same parameters change the reflected phase by about +0.2 to +0.4 rad, a reflected-fundamental shift of order 1–4 meV (red) if spread over 50–150 fs: at or somewhat above the Fig. S16 bound, so the bound limits but does not remove the term.

**Alternatives.** This term alone predicts a shift proportional to order; the observed shift per order rises several-fold, and Fig. S16 limits its size. So it is not shown to be the cause; it is not shown to be negligible either.

**Literature.** Plasma-induced blueshift is a known effect [C-004], including in harmonic generation in a semiconductor [C-003].

**Standard practice.** The optical model must be valid at the drive frequency (P-19, P-17).

**Strongest reading.** Visible-resonance index changes cause only meV shifts, and the reflected fundamental moves by little.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S4, SI 11–12, Fig. S16; C-001; C-003; C-004
- **Would settle it:** Repeat Eqs. S4–S10 with a Drude term fixed by the measured carrier density, and measure the transmitted or time-resolved reflected fundamental phase.
- **Summary:** The propagation model omits the free-carrier response, which could give shifts of the observed order.

### B-02: Blueshift is not extrinsic

**Claim (verbatim).** "The blueshift in Sr2CuO3 is inconsistent with the documented extrinsic origins of frequency shifts in solid-state HHG." (p.2)

**Internal evidence.** Three origins are addressed. CEP: the drive is not phase stable and each spectrum averages >10^4 pulses, which is adequate. Cross-phase modulation: argued away by the short interaction depth; accumulation over distance is indeed limited in reflection, but a phase change imprinted on the drive at the surface needs no distance. The text says "nanometer-scale skin depth" (p.2) while SI 12.2 uses a MIR attenuation depth of 8.4–41.6 µm; the parameters of B-01 give a field depth of about 0.06–1 µm for a metallized surface. Plasma and Kerr modulation: see B-01.

**Alternatives.** Free-carrier phase modulation of the drive (B-01). The semiconductor controls (B-03) argue against a generic carrier effect, but their carrier densities and low-frequency conductivities are not measured, so they are not matched controls.

**Standard practice.** P-7: each alternative tested by measurement.

**Strongest reading.** CEP and bulk propagation accumulation are not the origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: p.2, SI 12; C-001
- **Would settle it:** As for B-01.
- **Summary:** CEP and propagation length are handled; surface free-carrier phase modulation is not excluded.

### B-03: Semiconductor controls

**Check.** Fig. S5 shows GaAs, InP and Ge peaks remaining near the odd-integer lines at 6885 nm up to 30–36 MV/cm, with band-edge luminescence in GaAs and InP showing carriers. Peak positions are not extracted numerically, only 6885 nm is used, and carrier densities are not quantified (P-6), so this shows that carriers can be generated without a visible shift, not at what density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Summary:** Control spectra show no visible shift, though shifts and carrier densities are not quantified.

### B-04: Temperature

**Claim (verbatim).** "the emission energies do not change with temperature (Supplementary Information section 9), ruling out a thermal origin" (p.3)

**Internal evidence.** Fig. S10 shows a few meV scatter from 80 to 320 K. This excludes an effect of lattice temperature of that range. It does not probe transient electronic heating or carrier effects. The text and caption say 7700 nm and "identical to Figs. 1", but Fig. 1 used 7550 nm (P-13).

**Strongest reading.** The shift does not depend on the starting lattice temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10
- **Would settle it:** A statement of the drive wavelength used and of what "thermal" covers.
- **Summary:** Excludes base lattice temperature only.

### B-05: Second cuprate

**Claim (verbatim).** "we also observed similar blueshifted non-integer HHG under the same experimental conditions in a quasi-two-dimensional Mott-insulating cuprate Sr2CuO2Cl2" (p.3)

**Internal evidence.** Fig. S6 shows blueshifts from about 0.006 eV (HH9) to 0.095 eV (HH17) at 44.8 MV/cm, onset near 30 MV/cm. The drive was 7700 nm, not 7550 nm, and the shifts are about a third of those in Sr2CuO3 with a higher onset.

**Strongest reading.** A qualitatively similar, smaller blueshift in a second cuprate under closely comparable conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Would settle it:** Both compounds at one wavelength and matched internal field.
- **Summary:** Blueshift reproduced qualitatively, but conditions are not the same and the effect is smaller.

### B-06: Multiphoton resonance excluded

**Claim (verbatim).** "A multiphoton resonant excitation condition is excluded through Floquet analysis of a three-level model incorporating the excitonic states" (p.4)

**Internal evidence.** SI 13 computes level shifts and finds them small (≤38 meV). It also finds that the dressed gap crosses an 11-photon resonance near 22–24 MV/cm internal field, which is the top of the experimental range, and does not analyse resonant population. So what is excluded is a large level shift, not the presence of a resonance.

**Strongest reading.** Within three levels, dressing of the excitons cannot shift harmonics by the observed amount.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 13, Figs. S17, S18
- **Would settle it:** Rewording, or a population calculation at the crossing.
- **Summary:** Level shifts are excluded; a resonance crossing actually appears in the calculation.

### B-07: Optical Bloch equations give no shift

**Check.** Fig. S19 shows a comb staying on odd integers up to 25 MV/cm in the three-level model with constant dephasing, as expected for a model with no field-induced change of dephasing or level structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S19
- **Summary:** The three-level simulation shows no harmonic drift.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
