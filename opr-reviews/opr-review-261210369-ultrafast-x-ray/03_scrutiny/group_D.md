# Group D: Electro-optic response

Re-read: pp. 11–12, Fig. 4 (p. 27), Suppl. Notes 6–8 (pp. 37–39), Figs. S4–S5 (pp. 51–52), Methods pp. 16–17.

### D-01: ΔT/T follows E(t), linear in field, reverses with polarity

**Check.** Figs. 4b and 4e show ΔT/T tracking E_THz(t) over the first picosecond; Fig. 4c (800 nm) is linear up to ~0.45 MV/cm with ten points; Fig. 4f (400 nm) has seven points with visible scatter around the line; Fig. S4 shows the sign reversing with field polarity at 800 nm. The observation holds. No noise level, repetition of scans or probe-power check is given (P-23, P-26).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: ΔT/T = −3%, −3.5% correspond to Δn/n0 ≈ −4.05%, −4.34%

**Claim (verbatim).** "The observed ∆T/T0 of −3% at 800 nm and −3.5% at 400 nm corresponds to relative refractive-index changes ∆n/n0 of approximately −4.05% and −4.34%, respectively (Supplementary Note 6)." (p. 11)

**Internal evidence.** Suppl. Note 6 uses T0 = 16n²/(1+n)⁴ (two-surface Fresnel transmission) and ΔT/T0 = −2(n−1)/(n+1)·Δn/n. Recomputed: the prefactor is 0.740 at n = 2.1755 and 0.800 at n = 2.3321, giving |Δn/n| = 4.05% and 4.38% (the paper has 4.34%). The sign is wrong: with the stated formula a negative ΔT/T requires a positive Δn/n. The absolute index change implied is Δn ≈ 0.088 at 800 nm and 0.10 at 400 nm. The conversion is valid only if the transmitted intensity changes solely through the Fresnel losses at the two faces (D-03).

**Literature.** For comparison, the Pockels change expected from the static r33 ≈ 30 pm/V (the paper's Fig. S5b value at 633 nm) at 0.4 MV/cm is Δn = ½n³r33E ≈ 6.3 × 10⁻³, i.e. Δn/n ≈ 0.29% and a Fresnel ΔT/T ≈ 0.22%. The observed 3% is 14 times larger.

**Alternatives.** See D-03.

**Standard practice.** An index change is normally measured as a phase (interferometry, or polarization rotation with crossed polarizers or balanced detection, as in Dastrup et al. [30], C-008), not inferred from an intensity change through Fresnel coefficients (P-35).

**Strongest reading.** If and only if the 3% transmission change were due entirely to Fresnel-loss changes at the crystal faces, it would require |Δn/n| ≈ 4%, of the opposite sign to the one printed.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Suppl. Note 6 (formula and values); Fig. S5b; Fig. 4b,c
- **Would settle it:** A direct measurement of the THz-induced phase of the 800-nm probe (interferometric or polarization-resolved with balanced detection) on the same crystal and field.

### D-03: ΔT/T attributed primarily to refractive-index change

**Claim (verbatim).** "Because both probe wavelengths lie within the transparent region of LiNbO3, we attribute the observed ∆T/T0 primarily to terahertz-induced refractive-index changes ∆n/n0." (Suppl. Note 6, p. 37)

**Internal evidence.** The only support is transparency and polarity reversal (Fig. S4). Polarity reversal shows the signal is odd in E, which many mechanisms share. Suppl. Note 6 neglects multiple reflections and absorption. Two features of the data are hard to square with a bulk index change read through Fresnel losses: (1) the magnitude, which needs Δn ≈ 0.09, 14 times the static Pockels change (D-02); (2) the time profile: the THz pulse travels inside LiNbO3 much more slowly than the optical probe (THz index ≈ 4.2 from the paper's own dispersion, optical group index ≈ 2.2–2.3), so over 0.5 mm the probe slips by roughly 0.5 mm × 2/c ≈ 3–4 ps relative to the THz field. A bulk-integrated effect would be smeared over several cycles, yet ΔT/T follows E(t) within ~0.1 ps. The Fresnel mechanism is local to the faces, which would explain the time profile, but at the faces the needed Δn is the same 0.09. The paper does not discuss either point.

**Literature.** Velocity mismatch between optical pulses and THz waves in LiNbO3 is well known: "since the laser pulses travel faster than the THz waves in LN, velocity mismatch emerges in the conventional setup" [C-005, Lu et al. [34]]. Dastrup et al. [30] measure the THz-driven response of a 0.5-mm x-cut LiNbO3 by polarization-resolved balanced detection [C-008].

**Alternatives.** Each could give an intensity change odd in E and following E(t): (a) THz-induced beam steering or lensing of the probe from transverse gradients of the field (spot 1.9 mm, probe size not given), which changes collection on the detector; (b) a probe spectral shift from cross-phase modulation passed through the band-pass filters; (c) a polarization change by the Pockels effect, if any polarization-selective element lies before the detector (none is listed); (d) a field-induced change of SHG or other conversion inside the 0.5-mm crystal removing probe energy. None is tested; no control (e.g. detector without filter, iris scan, probe polarized along a) is shown.

**Standard practice.** P-6, P-8, P-33, P-35: show the signal comes from the claimed mechanism, with controls where it should vanish.

**Strongest reading.** The probe transmission changes by a few per cent, odd and linear in E and following its waveform. Its origin is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Suppl. Note 6; Fig. 4b,e; Fig. S4; Suppl. Note 5 (k at 1.7 THz); C-005
- **Would settle it:** The same measurement with a direct phase readout (D-02), plus controls for beam deflection (iris or position-sensitive detector) and spectral shift (spectrally resolved detection).

### D-04: Effective r33 ≈ 374 and 483 pm/V

**Claim (verbatim).** "we obtain effective electro-optic coefficients with magnitudes of approximately 374 pm/V and 483 pm/V at 800 nm and 400 nm, respectively." (p. 11)

**Internal evidence.** Using r33 = 2|Δn/n|/(n²E) with the Δn/n of D-02 and the fields stated in Suppl. Note 6 (0.4 MV/cm at 800 nm, 0.3 MV/cm at 400 nm), the values are about 428 and 537 pm/V; 374 and 483 pm/V correspond to fields of about 0.46 and 0.33 MV/cm. The fields actually used are not stated (Q-8). The field is the free-space incident field (P-37); for the x-cut sample at normal incidence, the internal field is reduced by the Fresnel factor 2/(1+n_THz) ≈ 0.32–0.38, which would raise r33 by about three times. No uncertainty is given (P-3, P-4). The value inherits D-02 and D-03.

**Literature.** Not applicable beyond D-02.

**Alternatives.** As D-03.

**Standard practice.** P-32, P-37.

**Strongest reading.** Defining an effective r33 through the Fresnel conversion and the incident field gives a few hundred pm/V, with the stated inputs reproducing the quoted numbers only to within ~15%.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 11; Suppl. Note 6
- **Would settle it:** The phase measurement of D-02, with the internal field stated.

### D-05: Effective r33 exceeds static and sub-THz values by >10× (headline)

**Claim (verbatim).** "Remarkably, these values exceed by more than an order of magnitude those reported in the static and sub-terahertz frequency regimes (Supplementary Note 8 and Supplementary Fig. S5)." (p. 11; Abstract)

**Internal evidence.** Given D-04's numbers, the comparison in Fig. S5b is arithmetically correct (≈ 400 vs ≈ 30 pm/V). But the ratio of 12–16 is essentially the ratio already found in D-02 between the observed ΔT/T and the Fresnel change expected from the static Pockels effect (14×). The enhancement is therefore not an independent finding: it restates that the transmission change is 14 times larger than a Pockels-Fresnel mechanism predicts, and attributes the whole excess to Δn. With an unverified mechanism (D-03), any other cause of ΔT counts as "enhancement". The value is also far beyond established EO coefficients of LiNbO3 (P-15), which the paper notes but does not test.

**Literature.** Yonekura et al. [S13] report r33 of congruent LiNbO3 from 409 to 3390 nm under constant stress [C-014, abstract], the basis of the static curve in Fig. S5b. Kaminow and Johnston [43] show that r33 is dominated by the lowest A1 mode and the electronic part is below 10% [C-003]; with that mode at 7.6 THz [C-007], the lattice contribution at 1.7 THz should be within a few per cent of its low-frequency value (see D-07).

**Alternatives.** As D-03: a transmission change from a mechanism other than Δn.

**Standard practice.** A tier-3 claim exceeding established values by over ten times needs the alternative mechanisms excluded by measurement (P-8, P-12, P-15).

**Strongest reading.** The THz-induced probe-transmission change is about 14 times larger than a Fresnel-loss change from the static Pockels effect would give. That the electro-optic coefficient at THz frequencies exceeds its static value by more than an order of magnitude is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03, D-04
- **Basis:** paper: Suppl. Notes 6, 8; Fig. S5b; Fig. 4b,c; C-003; C-007
- **Would settle it:** A phase-resolved EO measurement (D-02) at the same THz field; if it gives ~30 pm/V, the enhancement is not electro-optic.

### D-06: Suggests a contribution beyond the nonresonant EO response

**Check.** This follows only if D-05 holds. The sentence is hedged ("suggest"), but it has no evidence beyond D-05.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 11
- **Would settle it:** As for D-05.

### D-07: Spectral overlap with the 1.7 THz polariton resonance contributes (headline)

**Claim (verbatim).** "The spectral overlap between the incident terahertz pulse and the phonon-polariton resonance at 1.7 THz may therefore contribute to the large effective electro-optic coefficients observed here." (p. 12; Abstract: "suggesting a substantial contribution from the teraherz-driven phonon-polariton")

**Internal evidence.** The argument (p. 12) writes the lattice contribution as r33 ∝ 1/(ω_pp² − Ω² − iγΩ) and puts the resonance ω_pp at 1.7 THz. No calculation of the size of the effect is given; there is no estimate of ∂n/∂Q_PP or of how much enhancement is predicted. The resonance at 1.7 THz is the C-09/C-10 premise. The THz-induced ΔT/T shows no oscillation after the pulse (Fig. 4b,e), unlike what a resonantly excited 1.6-ps mode contributing to Δn would produce, although the optical window is only ~1.5 ps.

**Literature.** The lattice contribution to r33 in LiNbO3 comes mostly from the lowest A1 mode [C-003], which is at 254 cm⁻¹ = 7.6 THz [C-007]. A Lorentzian resonance at 7.6 THz raises its response at 1.7 THz above the static value by 1/(1 − (1.7/7.6)²) ≈ 1.05 (reviewer's calculation), i.e. by about 5%, not by ten times. There is no A1 resonance at 1.7 THz in [C-007]. The static r33 already contains this lattice contribution.

**Alternatives.** The enhancement itself is in question (D-05).

**Standard practice.** A mechanism proposed for a tier-3 effect needs a quantitative estimate compared with the observation (P-12, P-13).

**Strongest reading.** Phonon-polaritons (the THz field in LiNbO3) carry the lattice part of the EO response, as is known; a resonant enhancement at 1.7 THz is not shown and is not expected from the measured A1 spectrum.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-10, D-05
- **Basis:** paper: p. 12; Fig. S3; Table S1; C-003; C-007
- **Would settle it:** A quantitative calculation of the polariton contribution to r33 at 1.7 THz from the measured dielectric function and Raman efficiency, compared with a phase-resolved EO measurement.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07
- Registry changes made in this phase: none
