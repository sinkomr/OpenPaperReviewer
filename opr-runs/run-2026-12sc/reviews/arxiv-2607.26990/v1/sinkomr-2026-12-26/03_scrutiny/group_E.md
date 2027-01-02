# Group E: T-linear resistivity and Planckian analysis

### E-01: T-linear resistivity above Tc

**Claim (verbatim).** "above Tc, the resistivity exhibits a temperature-linear dependence over a wide temperature range" (Abstract; Figs. 2c, 4f; ED Fig. 1i,j)

**Internal evidence.** 2#-a is linear from about 70-80 to 300 K at 18 and 20 GPa, with a flat dρ/dT. 2#-e and 2#-d at the same pressures are non-monotonic with a maximum and upturn. The polycrystal of Ref. 27 is also roughly linear at 20 GPa, at a far larger slope (E-10).

**Literature.** T-linear resistance in La3Ni2O7 single crystals under pressure was reported before [C-008, C-009], which supports that it can occur.

**Alternatives.** Electron-phonon scattering (E-06); a different current path in 2#-a.

**Standard practice.** Reproduction in a second crystal, with geometry stated (P-13, P-16).

**Strongest reading.** Crystal 2#-a has T-linear in-plane resistivity at 18-20 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f; Fig. 3b; ED Fig. 6b; C-001
- **Would settle it:** A second crystal showing linearity with a matching slope.
- **Summary:** Shown in one single crystal; the other two show no T-linear normal state at any pressure.

### E-02: 13 µΩ cm and minimal disorder

**Claim (verbatim).** "the ρab value just above Tc is as low as ~13 μΩ cm, highlighting the minimal disorder in the single-crystalline compound La3Ni2O7 sample" (p. 10; Fig. 4f)

**Internal evidence.** The 20 GPa fit (0.287 µΩ cm/K, zero crossing near 25 K) gives about 12 µΩ cm at 68 K, matching. 2#-e and 2#-d show about 730 and 3000 µΩ cm just above their onsets.

**Alternatives.** A partial short or unaccounted geometry factor in 2#-a would also give a very low value; contact geometry for 2#-a is not described.

**Standard practice.** State contact geometry and uncertainty (P-5).

**Strongest reading.** Crystal 2#-a, as measured, has a low normal-state resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f, Fig. 3b, ED Fig. 6b
- **Would settle it:** Geometry and a repeat crystal.
- **Summary:** The value is that of 2#-a; it is about 55 to 230 times below the other crystals just above Tc.

### E-03: Linear 80-300 K, small intercept

**Check.** Fits are good over the stated range. The extrapolated intercepts are about +8 µΩ cm (18 GPa) and -7 µΩ cm (20 GPa), each about 10 % of ρ(300 K); the negative one means linearity must end below the fit range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f, ED Fig. 1i,j
- **Summary:** For 2#-a the data and fits show this.

### E-04: alpha = 1.6 ± 0.4

**Claim (verbatim).** "We determine α = 1.6 ± 0.4 for 20 GPa data" (p. 10; Supp. pp. 33-34)

**Internal evidence.** With A = 0.28 µΩ cm/K, d = 10.26 Å, ΣkF·vF = (0.29×2.6 + 0.77×1.2)×10^15 s^-1 and the factor 1.2: α = 1.63 (1.36 without the factor). The quoted ±0.4 reflects the ARPES spread; no resistivity-geometry uncertainty is included.

**Literature.** The ARPES data are at ambient pressure in the orthorhombic, density-wave state, where the dz2 band lies below EF [C-002]; calculations put it across EF at 29.5 GPa [C-008], which would add a sheet omitted from the sum. The 20 % scaling is cited to calculations; one of them gives about 22 % at 29.5 GPa, not 20 GPa [C-011]. The kF and vF numbers were not found in the ARPES preprint. Within the paper, the 290 K points of Fig. 2d are about 2.4 times below the curves of Figs. 2c and 4f (B-05); the latter agree with each other, but a scale error of that size would move α to about 0.7.

**Alternatives.** The slope is the dominant unknown: it would change by the same factor as any geometry error in 2#-a.

**Standard practice.** m*, n or kF, vF from the same pressure and phase, or a stated systematic uncertainty (P-4, P-16).

**Strongest reading.** For crystal 2#-a and ambient-pressure band parameters, α is of order 1-2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. pp. 33-34; C-002; C-011; C-008
- **Would settle it:** Quantum oscillations or Hall and specific heat under pressure; a second slope measurement.
- **Summary:** The arithmetic reproduces; the inputs are from another pressure and phase and the slope from one crystal.

### E-05: Scattering rate in the Planckian regime

**Claim (verbatim).** "the scattering rate falls within a regime of the Planckian limit" (Abstract; p. 10; Fig. 4c)

**Internal evidence.** The point lies near the α = 1 line of Fig. 4c. It inherits E-04's assumptions and E-01's single crystal.

**Literature.** α of order 1 occurs for many mechanisms, including phonons [C-010].

**Alternatives.** See E-06.

**Standard practice.** Reproduced slope and same-pressure band parameters (P-16).

**Strongest reading.** Crystal 2#-a's slope implies α near 1-2 with these inputs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; D-02
- **Would settle it:** As for E-04.
- **Summary:** Holds as an estimate for one crystal under assumed band parameters.

### E-06: Strange metal near quantum criticality

**Claim (verbatim).** "placing La3Ni2O7 in the same strong-scattering regime as well-established strange metals, possibly in the vicinity of a quantum critical point" (p. 10; Fig. 4c)

**Internal evidence.** Fig. 4c itself puts Cu, Ag, Au, Al, Pb and Nb near the same line. The linearity extends only down to about 70-80 K. A Bloch-Grüneisen calculation (this review) with an assumed Debye temperature of 200-400 K is linear to within 2 % of its mean over 80-300 K and extrapolates to zero at 23-59 K, much as the 20 GPa fit does (about 25 K). α = 2πλ for phonons above the Debye scale, so α = 1.6 needs only λ ≈ 0.26.

**Literature.** Hartnoll and Mackenzie: phonon scattering gives Planckian T-linear transport above a characteristic temperature but cannot explain linearity down to zero temperature [C-010].

**Alternatives.** Electron-phonon scattering: not excluded.

**Standard practice.** Linearity to low temperature (by suppressing Tc with field) or a measured phonon estimate (P-16).

**Strongest reading.** The slope is compatible with strange-metal and with phonon-limited transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. 4f; C-010
- **Would settle it:** ρ(T) below Tc in high field; an estimate of λ for the high-pressure phase.
- **Summary:** Ordinary phonon scattering gives the same linearity and α, and nothing excludes it.

### E-07: Planckian as the largest rate

**Claim (verbatim).** "The Planckian dissipation indicates the largest allowed scattering rate from various thermal excitations [33]" (p. 10)

**Internal evidence.** Ref. 33 is a short commentary that was not opened. The α = 1.6 of this paper itself exceeds 1.

**Literature.** Hartnoll and Mackenzie treat the bound as a proposal for inelastic scattering and note elastic scattering can exceed it [C-010].

**Strongest reading.** Planckian-scale rates are common in T-linear metals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** Word as a proposed bound.
- **Summary:** The bound is a conjecture with known exceptions, not an established limit.

### E-08: Strong scattering where DW suppressed

**Claim (verbatim).** "charge carriers still suffer from strong scattering even at high Ps where the DW orders are fully suppressed" (p. 10)

**Internal evidence.** A rate of about kBT/ħ corresponds to a modest phonon coupling (E-06), and the same crystal has a very low resistivity. Full suppression of the density waves is itself in question (B-11).

**Strongest reading.** 2#-a's resistivity rises linearly, so inelastic scattering is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; C-010
- **Would settle it:** As E-06.
- **Summary:** There is finite T-linear scattering in 2#-a; strong is not established.

### E-09: SC emerges from the T-linear state

**Claim (verbatim).** "Superconductivity with zero-resistance state emerges out of this T-linear resistivity state with Planckian dissipation." (p. 10)

**Internal evidence.** At 16 GPa 2#-a reaches zero resistance from dρ/dT < 0. 2#-e and 2#-d superconduct at 20 GPa from upturned states.

**Strongest reading.** At 18-20 GPa in 2#-a the sequence holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,e; ED Fig. 1h; ED Fig. 6b
- **Would settle it:** Restrict to that crystal and pressures.
- **Summary:** True of 2#-a at 18-20 GPa; zero resistance already occurs at 16 GPa from a non-metallic state.

### E-10: Polycrystal T-linear as support

**Claim (verbatim).** "a similar T-linear resistivity has also been reported for polycrystalline La3Ni2O7 (Ref. 27), although the absolute value of the slope differs from that observed in our single crystals, further supporting the intrinsic nature" (p. 11)

**Internal evidence.** The statement is used as support for the intrinsic nature of the single-crystal result. The paper itself says the slopes differ.

**Literature.** The arXiv v1 of Ref. 27 does not discuss T-linear resistivity. Its Fig. S6j (20 GPa) is nevertheless roughly linear from about 70 to 290 K, slightly flatter above 220 K, rising from about 1.7 to 4.3 mΩ cm: a slope near 12 µΩ cm/K against 0.29 here [C-001].

**Alternatives.** Grain-boundary resistance can inflate a polycrystal's slope; then it supports the shape only, not the slope or α.

**Standard practice.** A supporting measurement should agree in the quantity used (P-10).

**Strongest reading.** Polycrystalline data show a roughly linear normal state at 20 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State the slope ratio and limit the support to the shape.
- **Summary:** Ref. 27's data are roughly linear at 20 GPa, though not reported as such; its slope, about 40 times larger, supports neither the magnitude nor α.

### E-11: Derived n, kF, vF

**Check.** n = (kFα² + kFβ²)/(2πd) = 1.05×10^28 m^-3, kF = 0.823 Å^-1, vF = 2.46×10^5 m/s. The combination 7.0×10^-6 uses the rounded n (6.7×10^-6 with 1.05); it changes nothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. p. 34
- **Summary:** They recompute from the quoted kF and vF.

## Group E summary

- Verdicts: 2 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-06
- Registry changes made in this phase: none
