# Group C: Magnetoresistance, weak antilocalization and the Rashba parameter

Re-read for this group: pp. 6-8, Fig. 4, Fig. 5 (rendered and viewed), Fig. S8, PDF p. 8 at higher resolution (to confirm "α (∼ 10⁶)").

Recomputed scales used below:
- Quantum conductance scale in Eq. 2: e²/(πh) = 1.233×10⁻⁵ S. With α ≈ 10⁶ the prefactor is α e²/(πh) ≈ 12 S.
- Measured zero-field sheet conductance at 2 K of the 22.3-nm film: 1/Rs = 1/0.040 Ω ≈ 25 S (Table S1 ρ0 / t; Group B table).
- Fig. 5(a) at 2 K, 5 T: Δσ ≈ −5×10² S/µm; times t = 0.0223 µm gives ≈ −11 S per square, about 45 % of the total sheet conductance.
- lφ,so = (ħ/4eB)^½: Bφ = 0.15 T gives 33 nm; 1.8 T gives 9.6 nm; BSO = 1.2 T gives 11.7 nm.
- ħ²/(2m₀) = 3.81×10⁻²⁰ eV m². αR = 1.2×10⁻¹² eV m needs lso = 31.7 nm if m = m₀, or 11.3 nm if m = 2.8 m₀.

### C-01: MR ≈ 1200 % at 2 K, 9 T

**Claim (verbatim).** "the thinnest 11.4-nm STA film [Fig. 4(a)] displays an enormous, order-of-magnitude enhancement in MR—reaching up to 1200% at 2 K under a maximum applied field of 9 T." (p. 7)

**Internal evidence.** Fig. 4(a) shows MR ≈ 1200 % at ±9 T, 2 K, symmetric in field. The value is a property of the measured stack (B-08), one film (P-55, P-56).

**Literature.** Large MR is reported for STA/STO (≈1000 % at 1-2 T and "nearly 40,000%" at 9 T) [C-002] and SrNbO3/STO (150,000 %) [C-007].

**Alternatives.** Not relevant to the value itself; relevant to the attribution "in the coherently strained films" in the abstract, since the MR of a multi-channel stack is set largely by its highest-mobility channel (C-002, C-004).

**Standard practice.** Current homogeneity and contact geometry for high-mobility MR (P-27) not described; optional for the stated value.

**Strongest reading.** The 11.4-nm STA/STO sample shows MR ≈ 1200 % at 2 K, 9 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)

### C-02: Tenfold enhancement over thicker films

**Check.** Fig. 4 at 2 K, 9 T: 11.4 nm ≈ 1200 %, 22.3 nm ≈ 175 %, 32.5 nm ≈ 185 %, 41.2 nm ≈ 340 %. Ratios 6.9, 6.5 and 3.5, not ten; the thickness dependence is not monotonic.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a-d)
- **Would settle it:** stating the ratios (3.5-7) and the non-monotonic trend.

### C-03: MR consistent with STA and SrNbO3 reports [43]

**Check.** [43]'s abstract reports MR up to 150,000 % in SrNbO3/SrTiO3 and attributes it to mobility [C-007]; it is not a report on STA. [37] reports far larger MR for STA/STO (≈40,000 % at 9 T) [C-002]. "Consistent" holds only in the loose sense that all are large; the cited source covers SrNbO3 only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-002
- **Would settle it:** citing an STA source and giving the comparison numerically.

### C-04: Parabolic MR above 50 K, Kohler

**Check.** Fig. 4 stops at 50 K; no MR above 50 K is shown. The 50 K curves are near-parabolic. No Kohler plot (MR against B/ρ0) is shown, so Kohler scaling is asserted, not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** MR at 100-300 K and a Kohler plot.

### C-05: Low-field cusp

**Check.** Fig. 4(a-d) show a V-shaped, near-linear low-field MR at 2-10 K that rounds off at higher temperature. The observation stands; its interpretation is C-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: The cusp is weak antilocalization

**Claim (verbatim).** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract; also Fig. 4 caption)

**Internal evidence.** The only evidence is the cusp shape and the HLN fit (Fig. 5(a), S8). Weak antilocalization is a quantum correction of order e²/h per coherent layer. The fitted amplitude is α ≈ 10⁶ times that (C-07), i.e. ≈12 S per square, and the fitted Δσ at 2 K, 5 T is ≈ −11 S per square against a total sheet conductance of ≈25 S (22.3 nm film). A correction that removes ~45 % of the conductance of a good metal is not a quantum interference correction; it is the classical magnetoresistance of the stack. The cusp is also present at the same fields where MR reaches hundreds of percent (Fig. 4).

**Literature.** HLN [45] is the standard 2D theory (record only; not opened) [C-009]. [30] observed WAL in STA films on insulating LSAT and reported Δσ in units of e²/πh, i.e. corrections of order the quantum scale [C-001]. [37] attributes the low-field MR of STA/STO to classical orbital MR of a high-mobility channel ("the MR rises to 1000% at around 1-2 T, which is consistent with mobilities on the order of 5,000-10,000 cm2V-1s-1") [C-002].

**Alternatives.** (1) Classical multi-carrier MR: with channels of different mobility, ρxx(B) is quasi-linear at low field and changes slope when µB ~ 1, producing a cusp; the paper's own Hall data imply a channel with mobility ≥10⁵ cm²/Vs at 2 K (D-10), for which µB = 1 at ~0.1 T. (2) Current-path inhomogeneity in high-mobility samples (P-27). Nothing in the paper excludes either: no angle dependence (perpendicular vs parallel field), no comparison with a classical two-channel MR calculation using the Hall parameters, no film on an insulating substrate.

**Standard practice.** P-29: the regime of the formula (dimensionality, a correction small compared with the Drude conductance) must be shown to hold; P-52: the WAL model must be compared with the classical alternative; P-7, P-35.

**Strongest reading.** The stack shows a sharp low-field positive MR at low temperature; whether any part of it is weak antilocalization is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: p. 8 (α ∼ 10⁶); paper: Fig. 5(a); paper: Table S1; C-002
- **Would settle it:** magnetoconductance of a film on an insulating substrate, or a fit in which α is held to the quantum scale after subtracting a classical multi-carrier MR computed from the Hall parameters; field-angle dependence.

### C-07: α ≈ 10⁶ is normal for multi-channel 3D conductors

**Claim (verbatim).** "We estimated α (∼ 10⁶) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (p. 8)

**Internal evidence.** No source or argument is given for "commonly observed". The paper defines α as "the contribution per conduction channel" (p. 7-8), so α ≈ 10⁶ would mean ~10⁶ independent phase-coherent channels. A 22-nm film with lφ ≈ 33 nm at 2 K (Fig. 5(e)) is at most one coherent layer thick; a 3D treatment replaces the per-layer prefactor with thickness/lφ, which is of order 1 here. Neither gives 10⁶. The value instead matches the ratio of the classical conductance change to e²/πh (≈11 S / 1.2×10⁻⁵ S ≈ 10⁶), which is what a free amplitude does when it absorbs a classical effect.

**Literature.** HLN [45] record confirmed, text not opened [C-009]. [30] fits STA WAL data in units of e²/πh without an enlarged prefactor [C-001].

**Alternatives.** As C-06.

**Standard practice.** P-29, P-49: report α with uncertainty and its correlation with D and Bφ.

**Strongest reading.** The HLN expression with a free amplitude of 10⁶ and a B² term reproduces the curves; the fitted parameters do not have their WAL meaning.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 8; paper: Fig. 5(a,e); paper: Table S1
- **Would settle it:** a reference or derivation for a 10⁶ prefactor, or a refit with the prefactor fixed at its physical value.

### C-08: HLN expression fits all curves below 50 K

**Check.** Fig. 5(a) and S8 show the fitted curves overlying the data for all temperatures. No residuals or parameter uncertainties are shown (P-51, P-54), and four free parameters (α, Bφ, BSO, D) fit smooth curves. As a statement about fit quality it stands; the physical meaning of the parameters is C-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: BSO and Bφ comparable to LAO/STO

**Check.** The plotted ranges agree with the text (BSO ≈ 1.2-10 T, Bφ ≈ 0.15-3.7 T). The LAO/STO ranges attributed to [55-57] were not verified. Because the fields come from a fit whose amplitude is not physical (C-07), the comparison of characteristic fields is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 5(b,c), p. 8
- **Would settle it:** as C-07.

### C-10: Spin-orbit scattering dominates below 50 K

**Check.** BSO > Bφ at 2-30 K in Fig. 5(b,c) (at 50 K Bφ ≈ 1.8-3.7 T exceeds or equals BSO ≈ 1.5-2.7 T). The interpretation as spin-orbit scattering rests on the fit meaning what WAL would mean.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 5(b,c)
- **Would settle it:** as C-07.

### C-11: lφ ≈ 35 nm at 10 K, ≈ 10 nm at 50 K

**Check.** The conversion is correct (Bφ = 0.15 T gives 33 nm; 1.8 T gives 9.6 nm). The quantity is a phase-coherence length only if the fit is a WAL fit (C-07).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 5(b,e)
- **Would settle it:** as C-07.

### C-12: lφ > thickness shows exceptional quality

**Check.** Besides depending on C-11, lφ is set by inelastic scattering and is not a measure of structural quality; lφ of tens of nm at a few kelvin is unremarkable for a metal film. No argument links the two.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-11
- **Basis:** paper: p. 8
- **Would settle it:** not needed for any conclusion; could be dropped.

### C-13: lφ ∝ T^−1/2 implies e-e dephasing

**Check.** Fig. 5(e) fits T^−0.5 above 10 K. Besides C-07, the exponent's meaning depends on dimensionality: the paper's own lφ falls below the film thickness above ~15 K (lφ ≈ 25 nm at 20 K for 22.3 nm; ≈ 10 nm at 50 K), so the system is not 2D for dephasing in most of the fitted range, and the 2D e-e prediction it implies is not the relevant one. [58] is cited but was not opened [C-010].

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 5(e)
- **Would settle it:** as C-07, plus a fit using the expression for the appropriate dimensionality.

### C-14: BSO roughly temperature-independent

**Check.** Fig. 5(c): flat (≈1.2-2.7 T) for 22.3 and 41.2 nm, but 11.4 nm rises to ≈10 T and 32.5 nm to ≈5 T near 7-15 K, a four- to eight-fold change, not a small anomaly.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(c)
- **Would settle it:** fit uncertainties for BSO, which would show whether the peak is resolved.

### C-15: Interfacial Rashba αR ≈ 1.2×10⁻¹² eV m

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract)

**Internal evidence.** αR = ħ²/(2m lSO) (p. 8). Neither m nor the lSO used (thickness, temperature) is stated, and no uncertainty is given. From Fig. 5(f) at 2 K, lso ≈ 11-12 nm; with m = m₀ this gives ≈3.2-3.4×10⁻¹² eV m, and 1.2×10⁻¹² requires m ≈ 2.8 m₀, the SrNbO3 mass used by [30] (C-001). The number therefore depends on an unstated, borrowed mass. More fundamentally, lso is a parameter of a fit whose amplitude shows it is not a WAL fit (C-06, C-07).

**Literature.** [30] (STA on insulating LSAT, no interface conduction) reports αR = 8.8×10⁻¹³-1.7×10⁻¹² eV m with m = 2.8 m₀, i.e. a comparable value attributed to the STA film itself [C-001]. Establishing a Rashba (D'yakonov-Perel) origin normally includes τso ∝ 1/τ across samples or gate voltage, as in LAO/STO [C-003] and SrNbO3 [C-005].

**Alternatives.** (1) The cusp is classical (C-06). (2) If a WAL component exists, Elliott-Yafet spin-orbit scattering in a heavy-element 5d metal gives short lso without inversion asymmetry; nothing tests DP vs EY (P-61). (3) The signal comes from the STA film or the reduced STO bulk rather than the interface; [30]'s comparable value on LSAT points to the film, and no measurement localizes it at the interface (P-34, P-35).

**Standard practice.** P-9 (tier 3 needs ordinary explanations excluded), P-21 (uncertainty in m and lso carried into αR), P-29, P-61.

**Strongest reading.** If one accepted the fit, a spin-orbit length of ~10 nm would give αR ~10⁻¹² eV m for an assumed mass of 2.8 m₀; neither the WAL origin, nor the Rashba mechanism, nor the interfacial location is shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: p. 8, Fig. 5(f); C-001; C-003
- **Would settle it:** WAL in units of e²/πh on a film on an insulating substrate (or with substrate conduction excluded), with τso vs τ across thickness or gate to identify DP relaxation, and the mass and lso stated.

### C-16: Among the highest αR for oxide heterointerfaces

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces." (Abstract; p. 8 "one of the largest αR values observed among oxide interfaces to date")

**Internal evidence.** The paper's own Fig. 5(d) places STA/STO (≈1.2×10⁻³ eV nm) below LaAlO3/STO (≈2×10⁻³), AlOx/KTO (≈7×10⁻³), EuO/KTO (≈8×10⁻³) and CaZrO3/STO (≈1×10⁻²), and above only SrNbO3/STO and SrIrO3/STO: fifth of seven oxide systems plotted.

**Literature.** Caviglia et al. report α for LAO/STO from ~1 to ~5×10⁻¹² eV m [C-003]; Okuma et al. give oxide-heterointerface values "on the order of 10-12 -10-11 eVm" [C-005]. A value of 1.2×10⁻¹² is at the low end of both.

**Alternatives.** Not applicable.

**Standard practice.** P-5, P-60.

**Strongest reading.** If αR stood, it would be comparable to the lower end of LAO/STO values and to SrNbO3 and STA films.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(d); C-003; C-005
- **Would settle it:** a corrected statement of the ranking.

### C-17: Comparable to SrNbO3 αR [30, 59]

**Check.** [59] reports SrNbO3 values "on the order of 1×10-12 eVm" [C-005], supporting the comparison. [30] is an SrTaO3 paper reporting 8.8×10⁻¹³-1.7×10⁻¹² eV m for STA [C-001]; citing it for SrNbO3 is a citation error, and it omits that the prior STA value matches the present one.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001; C-005
- **Would settle it:** citing [30] for its STA value.

### C-18: αR exceeds other metallic oxide films

**Claim (verbatim).** "The estimated Rashba parameter (αR ∼ 1.2 × 10−12 eV · m) exceeds values reported in other metallic oxide thin films" (Introduction)

**Internal evidence.** Fig. 5(d) omits the earlier STA film value.

**Literature.** [30] reports αR up to 1.7×10⁻¹² eV m for metallic STA films on LSAT and states that "SOC in the SrTaO3 thin films was the largest among the metallic oxide films reported so far" [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-60.

**Strongest reading.** The value is comparable to, not larger than, prior metallic oxide film values (STA, SrNbO3).

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** including [30]'s STA values in Fig. 5(d) and the text.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 8 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07, C-15 (E-01, E-02)
- Registry changes made in this phase: none
