# Group B: Open-aperture Z-scan and nonlinear absorption

### B-01: Beam waist and Rayleigh length

**Claim (verbatim).** "The diameter of the beam waist is 31 µm, and the Rayleigh length (Z0 ) is calculated to be 3 mm, larger than the thickness of the (BA)2 PbI4" (p. 7)

**Internal evidence.** Z0 = π w0²/λ with λ = 1.03 µm. If 31 µm is the 1/e² radius, Z0 = 2.93 mm. If it is the diameter (w0 = 15.5 µm), Z0 = 0.73 mm. The Methods (p. 18–19) call 31 µm the "spot size". The closed-aperture traces show a peak–valley separation near 5 mm (Fig. 3a; the text gives ΔZp−v = 4.9), which for a local third-order response is about 1.7 Z0 and so supports Z0 ≈ 3 mm, that is, a radius of 31 µm. Either way Z0 is thousands of times the film thickness (0.18 µm), so the thin-sample condition holds.

**Standard practice.** A beam-profile measurement or knife-edge scan; none shown (P-5). The wording matters because I0 is computed from the beam area: a waist of 15.5 µm instead of 31 µm would raise every I0 by a factor of four for the same pulse energy.

**Strongest reading.** The beam is focused to a waist of about 31 µm (radius, from Z0), and the film is thin compared with Z0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; p. 18–19; Fig. 3a
- **Would settle it:** state the waist as radius or diameter and give the pulse energy used to obtain each I0.
- **Summary:** "diameter" of 31 µm gives Z0 ≈ 0.7 mm, not 3 mm; the thin-film condition holds either way.

### B-02: Critical intensity from Fig. 1d

**Claim (verbatim).** "we identify a critical intensity, IP ≈ 90 GW/cm2 , across which the variation of transmittance with the incident intensity almost doubles." (p. 6)

**Internal evidence.** Fig. 1d plots "Peak trans. intensity (arb. u.)" against incident intensity: six points from 18 to 90 GW/cm² on a line S1, and three points at 95, 100 and 108 GW/cm² on a line S2. Read from the crop: S1 rises from about 8.5 to 28.5, a slope of 0.28 per GW/cm²; S2 from about 24.5 to 31, a slope of 0.50; ratio 1.8 ± 0.4 (reading ±1 on the y axis). The point at 95 GW/cm² lies below the point at 90 GW/cm² (24.5 against 28.5). The text says that the "transmittance" doubles, the caption that the "transmitted peak intensity" doubles; the quantity plotted is a transmitted signal, not a transmittance. How "peak" is defined, the origin of the error bars and any fit statistics are not given. The break is placed by eye with three points above it.

**Alternatives.** A change of slope of transmitted signal against input is a change of differential transmittance; a larger slope above I_P means more light gets through, which is the opposite of the reverse saturable absorption the paper associates with I_P. A step down between 90 and 95 GW/cm² is a discontinuity, not a change of slope.

**Strongest reading.** The transmitted signal shows a change of slope, from 0.28 to about 0.5, between 90 and 95 GW/cm², on nine points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** the transmittance (output divided by input energy) measured on a denser intensity grid at fixed focus, with repeats and a piecewise fit that reports the break point and its uncertainty.
- **Summary:** nine points show a slope change near 90–95 GW/cm²; the break is chosen by eye and the drop at 95 is unexplained.

### B-03: Saturable absorption at low intensity

**Claim (verbatim).** "for I0 < IP , the normalized OA transmittance gradually increases as the sample approaches the focal point (i.e., Z = 0), indicating that saturable absorption (SA) is the dominating phenomenon" (p. 7)

**Internal evidence.** In Fig. 2a (crop at 300 dpi) the traces at 18, 36 and 54 GW/cm² each show a single maximum at Z = 0 with a width of roughly 5–10 mm, falling to a flat baseline at |Z| ≳ 10 mm. The panel has no y scale (each trace carries an offset), so the amplitudes cannot be read. Each intensity is shown once; no repeat, and no scan taken in the reverse direction, is shown.

**Literature.** Saturable absorption at 1030 nm from a film with no linear absorption there is unusual (see B-05). Liang et al. [C-002] report a saturable-to-reverse-saturable change across the band edge as the wavelength is tuned, which is a different control variable.

**Alternatives.** Any process that increases transmission with intensity produces the same trace: saturation of a linear loss (defect or tail states, scattering), bleaching, or a thermal change of the film's transmission. The claim as worded describes the trace and states "indicating SA", which is the standard name for the observation.

**Standard practice.** A bare-substrate scan at the highest intensity, a reference sample and repeat scans (P-6, P-24). None shown.

**Strongest reading.** At 18 to 54 GW/cm² the open-aperture transmittance has a maximum at the focus, relative to the wings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows a transmittance maximum at the focus for 18–54 GW/cm²; single unscaled scans.

### B-04: Only RSA above I_P

**Claim (verbatim).** "For I0 > IP , the SA effect completely disappears, and only the RSA effect dominates the nonlinear optical response of the (BA)2 PbI4 film." (p. 7)

**Internal evidence.** Fig. 2a shows the 100 and 125 GW/cm² traces as a single dip at Z = 0; the 100 GW/cm² trace has no lobes. The 125 GW/cm² trace has a small bump near Z ≈ −6 mm on the left and none on the right. The 90 GW/cm² trace has two lobes at Z ≈ ±2.5 mm and a dip at the focus.

**Alternatives.** If the response were a function of the local intensity I(Z) = I0/(1 + Z²/Z0²), as the paper's own model and Fig. 2b–c assume, a scan with I0 = 100 or 125 GW/cm² passes through 36–73 GW/cm² on the way in (at |Z| = 2.5 to 4 mm with Z0 = 3 mm: 100 GW/cm² gives 59 to 36; 125 GW/cm² gives 74 to 45), where scans taken at those peak intensities show saturable lobes. No such lobes appear at 100 GW/cm², and a single one-sided bump at 125 GW/cm². Coefficients that vary with I0 in SI Table 1 (β from 69.8 to 628.8 × 10⁴ cm/GW, γ from 12.3 to 23.8 × 10⁴ cm³/GW²) point the same way. The observation therefore depends on I0, or on the history of the spot, and not on the local intensity alone. That bears on B-05 and E-03; as a description of what the traces show, the claim holds.

**Strongest reading.** At 100 and 125 GW/cm² the open-aperture trace is a dip at the focus with no clear saturable shoulders.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows a pure dip at 100 and 125 GW/cm²; the absence of wings is itself unexpected for a local-intensity response (B-05).

### B-05: SA from saturated 2PA, RSA from 3PA

**Claim (verbatim).** "We thus conclude that in the low-intensity regime, saturation of two-photon absorption leads to an SA-type response. In the high-intensity regime, however, the three-photon absorption causes a strong RSA-type response." (p. 8)

**Internal evidence.** The evidence is the slope of ln|1 − T_OA| against ln I: about 1.1 at 54 GW/cm² (Fig. 2b) and about 2.2 at 125 GW/cm² (Fig. 2c), read as 2PA (slope 1) and 3PA (slope 2) by SI Eq. 5–6, plus fits of Eq. 8–9 (SI Table 1). No slope has an uncertainty. Four points weigh against the conclusion:

1. *Direction of the effect.* Two-photon absorption removes light and lowers T below the linear value; saturating it can at most bring T back to that value. Normalized T_OA above 1 (SA) at 1030 nm, where Fig. 1b shows no linear absorption (the spectrum covers 400–800 nm only), needs a saturable loss at 1030 nm. The film's linear absorption α0 at 1030 nm, needed for L_eff and for this argument, is never given. The paper elsewhere asserts "efficient carrier generation via two-photon absorption" for I0 < I_P (p. 8), which is at odds with T > 1.
2. *Slope as a discriminator.* Eq. 5–6 describe T < 1 in the weak-signal limit. In Fig. 2b ln|1 − T_OA| is taken for T_OA > 1 (SA). A slope of 1 is also what first-order saturation of a linear loss gives, and a slope of 2 is also what 2PA followed by free-carrier absorption gives (absorption ∝ carrier density ∝ I²); the paper itself invokes free-carrier absorption (p. 9).
3. *Coefficients that depend on I0.* SI Table 1 lists β and γ per scan, with β rising 9-fold (6.98 × 10⁵ to 6.29 × 10⁶ cm/GW) from 18 to 90 GW/cm² and then falling at 95 GW/cm², and γ doubling from 90 to 125 GW/cm². A material coefficient does not depend on the peak intensity of the scan; a single set of parameters fitted to all scans, with Is, is not shown.
4. *Wings.* See B-04.

**Literature.** The slope method is cited to [38] (a nanostructure paper by overlapping authors; record matches, not opened). The saturating-2PA model is from SI ref. 7 (Gaur et al.; not opened) (C-011, unverified).

**Alternatives.** Saturation of a linear sub-gap loss, 2PA followed by free-carrier absorption, thermal or damage effects. Nothing in the paper separates these.

**Standard practice.** Linear transmission at the laser wavelength, a global fit of all scans with intensity-independent parameters and stated Is, and uncertainties (P-3, P-11, P-27).

**Strongest reading.** The open-aperture trace changes from a transmission maximum to a minimum at the focus between about 81 and 100 GW/cm², and in the high-intensity regime ln|1 − T| scales roughly as I² (slope 2.2, no uncertainty). The identification of the processes involved (saturated 2PA against 3PA) is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 2b–c; SI Eq. 5–9, Table 1; p. 8
- **Would settle it:** the film's linear transmission at 1030 nm, then OA scans on one spot at fixed I0 with different focal conditions and pulse lengths, fitted globally with intensity-independent parameters.
- **Summary:** the SA and RSA labels rest on a slope analysis that cannot separate the candidate processes, and the fit parameters vary with I0.

### B-06: β = −6.29 × 10⁶ cm/GW

**Claim (verbatim).** "the (BA)2 PbI4 film shows an exceptionally high two-photon absorption coefficient reaching values of −6.29 × 106 cm/GW at I0 = 90 GW/cm2" (p. 8)

**Internal evidence.** The value is the entry for 90 GW/cm² in SI Table 1 (628.8 × 10⁴ cm/GW) in the fit of Eq. 8–9. Checks against the paper's own numbers:

- The coefficient is negative, so it is a saturable-absorption strength and not a two-photon absorption coefficient; a positive β would be required for the quantity compared with literature values in SI Table 3.
- The table gives no uncertainty and no saturation intensity Is, which enters Eq. 9 and is degenerate with β. The value of β alone cannot be compared with anything.
- With L = 0.18 µm and I0 given, |β|·I0·L = 2.3 × 10² at 18 GW/cm² (|β| = 6.98 × 10⁵ cm/GW), 1.5 × 10³ at 54 GW/cm² and 1.0 × 10⁴ at 90 GW/cm². A pure two-photon term of that size would give T far from 1 (for a positive β of that size, T ≈ ln(1 + q)/q ≈ 0.02 at q = 226), whereas the only two traces with a quantitative scale, Fig. 2b (54 GW/cm², |β|·I0·L = 1.5 × 10³) and Fig. 2c (125 GW/cm²), show |1 − T_OA| ≤ about 0.55 (Fig. 2a has no y scale). The numbers are reconcilable only if the saturating term nearly cancels the first, which makes β depend on Is.
- The sequence 69.8, 110.1, 157.2, 196.0, 280.2, 628.8, 388.7 (× 10⁴ cm/GW) for 18 to 95 GW/cm² is not constant, and the largest entry, at 90 GW/cm², is 62% above the one at 95 GW/cm², with none for 100–125 GW/cm². The headline value is the largest of a non-monotonic series at the point where the model changes.

**Literature.** Liang et al. [C-002] give an abstract saying 2D (BA)2PbI4 has nonlinear absorption "much smaller than those of bulk counterparts"; the number −2.4 × 10⁵ cm/GW could not be checked. Kumar et al. [C-004] report β with Is and the separately measured α.

**Standard practice.** β quoted with Is and α0, a global fit, uncertainties, and a reference sample (P-3, P-15, P-24, P-27).

**Strongest reading.** The fits give a large, intensity-dependent effective saturable-absorption strength at 1030 nm; its size as a two-photon absorption coefficient is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: SI Table 1; SI Eq. 8–9; Fig. 2b–c; C-002; C-004
- **Would settle it:** a global fit of all OA scans with intensity-independent β, γ and Is, with uncertainties, and a Z-scan of a reference material under the same conditions.
- **Summary:** β is negative, has no uncertainty or Is, varies with I0, and is inconsistent in size with the measured |1 − T|.

### B-07: Comparison with graphene, TMDCs and perovskites

**Claim (verbatim).** "we obtain a two-photon absorption coefficient of ≈ −6.29 × 106 cm/GW, which is higher than that of several 2D materials, such as graphene, TMDCs, and other perovskites." (p. 5)

**Internal evidence.** SI Table 3 lists fourteen rows (thirteen literature values and this work) with wavelengths from 500 to 1064 nm and pulse widths from 40 to 370 fs; one of them (violet phosphorus at 2.18 × 10⁷ cm/GW) exceeds this work's value, and the paper's own SI text (S8) says "among the largest values reported for related perovskite systems". S8 also states that the table was restricted to literature "reporting saturable absorption under excitation conditions similar to those used in the present work" and the table prints |β|, λ and τ, so the kind of coefficient compared is declared (this is the authors' strongest reply, added in Phase 7). The listed quantities are not the same: this work's is a saturable fit parameter with no Is; the graphene entry is a saturable value from a colloid, defined through a concentration-weighted path length (C-004); the (BA)2PbI4 entry from [24] is for 500 nm. Several of the table's references do not match the records at the cited location (SI refs 9, 12, 13, 14, 15, 16; Phase 1).

**Strongest reading.** Taken at face value, the number in SI Table 1 is numerically larger than the numbers in SI Table 3 except for one. Whether the coefficients are comparable is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: SI Table 3; SI S8; C-004; C-002
- **Would settle it:** measure β of a standard sample (for example a bulk semiconductor or CS2) in the same setup and compare under defined conditions.
- **Summary:** numerically larger than all but one SI Table 3 row; comparability (Is, wavelength, pulse width, colloid path length) is not shown; rests on B-06.

### B-08: Two-photon resonance with the 1s exciton

**Claim (verbatim).** "the 1030 nm pump is resonant with the two-photon excitonic transition in (BA)2 PbI4 , resulting in an efficient carrier generation via two-photon absorption in the low-pump-intensity regime" (p. 8)

**Internal evidence.** The energy matching is shown: 2 × 1.204 eV = 2.407 eV, the position of the absorption peak in Fig. 1b. No two-photon excitation spectrum is shown. Efficient carrier generation is not quantified, and the observed T_OA > 1 at low intensity (B-05) shows no net 2PA losses there.

**Literature.** Hansen et al. [C-008], Sec. 5.2: "one-photon transitions can only excite exciton states with even parity, such as the s-state Rydberg series, while two-photon transitions can reach exciton states with odd parity, such as the p-state Rydberg series", with 2P-PLE done with 2E_photon between E1s and Eg. The paper does not discuss whether 2PA to the 1s state is allowed in this film.

**Strongest reading.** The pump's two-photon energy coincides with the 1s absorption peak; two-photon access to the 1s state itself is not established, and carrier generation is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-008
- **Would settle it:** a two-photon excitation spectrum (for example 2P-PLE) of the film across 2hν = 2.3–2.7 eV.
- **Summary:** energy coincidence shown; two-photon coupling to the 1s state and carrier generation are not.

### B-09: Earlier SA→RSA report in (BA)2PbI4

**Check.** Liang et al. [C-002], abstract: "Across the band-edge, two-dimensional (BA)2PbI4 exhibits a transition from saturable absorption (SA) to reverse-SA". The paper cites it for wavelength-dependent switching in the visible, which is what the abstract describes. Only the abstract was read; the number quoted alongside it (−2.4 × 10⁵ cm/GW) is judged in B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** the cited abstract reports SA→RSA across the band edge in 2D (BA)2PbI4; abstract only.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (E-03, E-06); B-05, B-06 (E-02, F-01)
- Registry changes made in this phase: none
