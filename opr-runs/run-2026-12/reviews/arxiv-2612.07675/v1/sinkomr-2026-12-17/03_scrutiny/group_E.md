# Group E: Optical response

### E-01: Temperature-dependent plasma edge and Drude response consistent with transport

**Internal evidence.** The plasma edge is present (Fig. 4(a): R falls from ≈ 0.78 at 135 cm⁻¹ to ≈ 0.38 at 300 cm⁻¹) and shifts with temperature (E-02). I recomputed Eq. (3) from Fig. 5(b): ω_p = 180 meV and γ = 260 cm⁻¹ at 5 K give σdc = 135 S cm⁻¹, as plotted (133). Fig. 5(a), read ± 3: σdc(optical) = 133 (5 K), 129 (35 K), 162 (295 K) S cm⁻¹ against transport 149, 119, 220 S cm⁻¹, i.e. 11% lower at 5 K, 8% higher at 35 K and 26% lower at 295 K (Phase 7 correction: the first draft said "lower" at all three). The optical σdc varies by 25% between 35 and 295 K, the transport by 85%, and the transport upturn below 35 K (119 to 149) is nearly absent in the optics (129 to 133). The paper says the trend is "more pronounced in the transport data" yet that ω_p and γ "account for" it; Fig. 5(a) supports only the first. The Drude fit rests on the region near the lowest measured frequency: the edge sits at 230-280 cm⁻¹ and γ ≈ 260 cm⁻¹ is comparable, the data start at 130 cm⁻¹ with phonons at 135 and 155 cm⁻¹, the Kramers-Kronig extrapolation is not stated (the GdPtBi study, C-003, measured to 20 cm⁻¹ and fitted Lorentzians to extrapolate), no fit-parameter table or uncertainty is given, and a single Drude term is used although the Hall data indicate several carrier types (as the paper notes). Resistivity geometry factors are not given (P-5).

**Strongest reading.** A Drude term with temperature-dependent ω_p and γ reproduces the magnitude of the dc conductivity within about 10-25% at all temperatures and its sign of variation, with a much weaker temperature dependence than in transport.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 5(a),(b), Eq. (3); C-003
- **Would settle it:** a fit-parameter table with uncertainties and reflectivity to below 50 cm⁻¹.
- **Summary:** The Drude σdc matches transport in magnitude within 8-26%, but varies by 25% against 85% in transport.

### E-02: ω_p^scr from 230 cm⁻¹ at 295 K to 278 cm⁻¹ at 5 K

**Check.** The loss-function maximum in the inset of Fig. 4(a) is at ≈ 230 ± 5 cm⁻¹ (295 K) and ≈ 278 ± 5 cm⁻¹ (5 K); Fig. 5(b) gives 29 and 34.5 meV, equal to 234 and 278 cm⁻¹. The numbers are the positions of the loss maxima. For a Drude term the maximum of −Im(1/ε) lies below the screened plasma frequency when γ is comparable to it: with ω_p^scr = 277 cm⁻¹ and γ = 260 cm⁻¹ (5 K values) I find a maximum at 247 cm⁻¹, about 11% lower, and at 295 K (γ ≈ 150, ω_p^scr ≈ 230) about 5% lower, so the true screened plasma frequencies and the size of the change may differ somewhat; the direction of the change does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The loss-function maximum moves from 230 to 278 cm⁻¹ as stated; it is a lower bound on the screened plasma frequency when γ ≈ ω_p^scr.

### E-03: Plasma frequencies against GdPtBi

**Internal evidence and literature.** Fig. 5(b): ω_p = 150-180 meV (1200-1450 cm⁻¹) and ω_p^scr = 29-34.5 meV (234-278 cm⁻¹). The GdPtBi paper (full text read, C-003) gives the unscreened plasma frequency as ν_pl ≈ 300 cm⁻¹ (≈ 37 meV) at 10 K and ε∞ ≈ 70-100, so ν_pl^scr ≈ 30-36 cm⁻¹, and states that the Drude mode "narrows and loses its spectral weight" on cooling. DyPtSb's ω_p is therefore 4-5 times larger (the spectral weight 16-23 times) and ω_p^scr 7-9 times larger than in GdPtBi, which is more than "slightly larger", and "same order" holds only to within a factor of five. The trend does differ, in the direction the paper says. Because GdPtBi has only "marginal traces of the free-carrier contribution" in σ1 above 50 cm⁻¹ at low T, while DyPtSb has σ1 ≈ 0.12 × 10³ Ω⁻¹ cm⁻¹ from a Drude term at 130 cm⁻¹, the two samples differ strongly in carrier weight.

**Strongest reading.** DyPtSb's plasma frequencies are several times those of GdPtBi, with the opposite temperature trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-003
- **Would settle it:** a table of ω_p, ε∞ and γ for both compounds at the same temperatures.
- **Summary:** DyPtSb's ω_p is about five times GdPtBi's (not slightly larger), with the opposite temperature trend.

### E-04: No clear linear-in-frequency σ1 at low energy

**Internal evidence.** Fig. 4(b) inset (5 K): σ1 is a Drude tail (≈ 0.12 × 10³ Ω⁻¹ cm⁻¹ at 130-200 cm⁻¹, falling to ≈ 0.04 by 1000 cm⁻¹) plus a broad L1 band centred near 1000 cm⁻¹, giving a nearly flat σ1 ≈ 0.17 × 10³ between 600 and 1000 cm⁻¹, then a steep rise above 2000 cm⁻¹. It is not linear in 130-800 cm⁻¹. The statement is an observation about what was seen ("does not exhibit clear linear-in-frequency behavior"), and it is correct as such. The accessible window is narrower than GdPtBi's (130 against 20-50 cm⁻¹ lowest) and the Drude contribution (γ = 260 cm⁻¹) occupies the lower half of it, but the GdPtBi linear term is large: in the GdPtBi paper (C-003, Fig. 3(b)) σ1 at 10 K rises linearly to ≈ 200 Ω⁻¹ cm⁻¹ at 300 cm⁻¹ and ≈ 650 at 800 cm⁻¹, more than the whole DyPtSb σ1 (≈ 170 at 600-1000 cm⁻¹). A linear term of that size is therefore absent in DyPtSb; a much weaker one is not excluded, because no fit with an added linear component is shown (P-31, P-32).

**Strongest reading.** In 130-2000 cm⁻¹ the 5-295 K σ1 shows a Drude tail and a broad band and no linear regime of the GdPtBi kind; a much weaker linear term is not excluded.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) and inset
- **Summary:** σ1 shows a Drude tail and a flat band and no linear range in the measured window.

### E-05: The absence of linear σ1 suggests that DyPtSb lacks triple points

**Internal evidence and literature.** The GdPtBi study (C-003) states that a linear σ1 is expected only "if the chemical potential µ is situated at the node", that 2µ "should be below the measurement frequency window", and that with µ moved by ±30 meV the calculated σ1 "either develops huge peaks … or does not extrapolate to 0". Interband transitions below 2µ are Pauli-blocked. DyPtSb has ω_p ≈ 1450 cm⁻¹ and carrier densities of order 10¹⁸ cm⁻³ (C-06), far more free-carrier weight than GdPtBi; the paper estimates neither E_F nor v_F. If µ exceeds about 50 meV from a node (2µ above the top of the 130-800 cm⁻¹ window, 100 meV), no linear σ1 is expected there whether or not triple points exist. The paper's own calculations do not exclude such crossings: GGA gives an inverted, zero-gap structure at equilibrium (Fig. S7(a)) and the FM MBJ case keeps partly inverted bands (Fig. 6(c)); the trivial NM result (F-01) changes with a 1% lattice change (Fig. 6(b), F-02). The paper adds elsewhere that the comparison "should not be overinterpreted" and that Dirac contributions "cannot be excluded", but also that the data indicate "fundamental differences in its low-energy electronic structure".

**Alternatives.** E_F far from any node; Drude background; limited window.

**Strongest reading.** No optical evidence for a linear conductivity was found; that is not evidence that the crossings are absent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 6, Fig. S7; C-003
- **Would settle it:** the Fermi level and velocity (from Hall and ω_p, or ARPES) compared with the window, and a fit adding a linear term.
- **Summary:** A missing linear σ1 does not show missing crossings when E_F is unknown and the Drude weight is large.

### E-06: Drude weight ∝ T² in Dirac and Weyl semimetals, as observed in Cd₃As₂ and TaAs

**Literature (full texts read).** [56] Liu et al. (C-005): "the total carrier density goes as n(T) + p(T) ∼ T³" for a 3D Dirac system at T > T_F: supported. [57] Ashby and Carbotte (C-006): the spectral weight is "(1/12π)(µ² + π²T²/3)" (Eq. 22): T² only when T ≳ µ; at finite doping the weight is dominated by µ² and varies little with T. [58] Tabert and Carbotte (C-007): spectral weight "T² (µ²) in the WSM phase": supported with the same µ-or-T caveat. [51] Chorsi et al. (C-008): Cd₃As₂ films, 80-400 K, "The Drude weight exhibits a quadratic temperature dependence": supported (Fermi level 109-126 meV in their fit). [52] Xu et al. (C-004): it reports that "Ωp decreases slowly as the temperature is lowered" and that the Drude width 1/τ "clearly follow[s] a T² temperature dependence"; the T² law is for the scattering rate, and the plasma frequency is not shown to follow it. So the TaAs support is for a different quantity. The sentence is therefore correct for Cd₃As₂ and for the theory near neutrality, not for TaAs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005; C-006; C-007; C-008
- **Would settle it:** citing Cd₃As₂ [51] for the Drude weight and TaAs [52] for the scattering rate.
- **Summary:** The T² weight is supported for Cd₃As₂ and the theory; the TaAs paper reports T² for the scattering rate.

### E-07: ω_p decreases on warming

**Check.** Fig. 5(b): ω_p = 180 meV (5 K), 170 (100 K), 161 (200 K), 150.5 meV (295 K): a decrease on warming by 17%, with small error bars, and ω_p/ω_p^scr ≈ 5.2 at both ends (ε∞ ≈ 27), so the trend is the same for both. It is the opposite of the Dirac/Weyl neutrality scaling (E-06). It is also not what thermally activated carriers in a narrow-gap semiconductor (an increase on warming) would give, which the paper does not remark on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ω_p falls by 17% between 5 and 295 K, the opposite of the Dirac/Weyl scaling.

### E-08: The evidence argues against a dominant massless-Dirac contribution

**Check.** The three observations exist: no linear σ1 (E-04), a decreasing ω_p (E-07) and a nonlinear Hall response (C-02, partly). Each has a limit stated in E-05, C-02 and E-06: for E_F ≫ k_BT a Dirac system's weight is set by µ² and is nearly temperature independent (C-006 Eq. 22), so the ω_p trend does not discriminate unless E_F and v_F are given; the Hall evidence does not separate multiple carriers from an anomalous term. The paper words the conclusion as "argue against" and states beforehand that Dirac-like contributions "cannot be excluded", and the final summary keeps to a "close to the boundary" description, so the claim is hedged.

**Strongest reading.** Three observations are inconsistent with the textbook intrinsic Dirac-semimetal signatures; they do not exclude a doped Dirac-like band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b); C-006
- **Would settle it:** E_F and v_F from quantum oscillations or ARPES.
- **Summary:** The three observations are real but none of them excludes a doped Dirac-like band.

### E-09: The Hall data give a consistent picture of the dc transport

**Check.** The Hall carrier densities are of order 10¹⁸ cm⁻³ and the optical n/m* is consistent with that for m* ≈ 0.14 m_e (C-06). Beyond order of magnitude the picture is not consistent: the 2 K Hall mobilities are 691-4571 cm² V⁻¹ s⁻¹, while the optical Drude term (γ = 260 cm⁻¹, τ = 20 fs) with m* ≈ 0.14 m_e gives µ ≈ 250 cm² V⁻¹ s⁻¹, 3 to 18 times smaller; and the 2 K Hall parameters give σ(0) ≈ 1.5 × 10³ S cm⁻¹ against ≈ 230 (transport) and 133 (optical) (C-03). A single optical Drude term is an average over carriers, so some difference is expected, but the paper does not make the comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, Fig. 5, Fig. 2(a)
- **Summary:** Hall and optical densities agree in order of magnitude; mobilities and the dc conductivity differ by factors of 3-18 and about 7.

### E-10: The 2.4 eV band as the energy gap

**Internal evidence.** Fig. S6: σ1(5 K) peaks at ≈ 19500 cm⁻¹ (2.4 eV), a broad band; the caption calls its centre an estimate of E_gap and its inset an arrow of "≈ 2.5 eV". The spectrum of Fig. 4(b) (and its inset) shows σ1 already above 0.4 × 10³ Ω⁻¹ cm⁻¹ at ≈ 5000 cm⁻¹ (0.6 eV) and rising from ≈ 2000 cm⁻¹ (0.25 eV), so the absorption edge lies far below 2.4 eV; the peak of a band is not a gap. The 2.4 eV position is also above the highest measured frequency (18000 cm⁻¹, 2.23 eV), so it is set by the Kramers-Kronig extrapolation or the oscillator model. Sec. IV calculates a gap of 27 meV, and the main text describes a narrow-gap semiconductor, so "E_gap ≈ 2.5 eV" contradicts the paper's own picture.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6, Fig. 4(b), Sec. IV, Sec. II.A
- **Would settle it:** labelling the band as an interband absorption maximum.
- **Summary:** The 2.4 eV band is an absorption maximum above the measured range, not a gap, and σ1 is large well below it.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04 (for E-05, E-08, F-05), E-07 (for E-08), E-01 (for E-09)
- Registry changes made in this phase: none
