# Group D: Terahertz-driven transmission change and the effective electro-optic coefficient

### D-01: ΔT/T0 follows E_THz(t) and is linear in the field

**Check.** Fig. 4b,e and S4 show ΔT/T0 resembling E_THz(t); read from the plots, the peak ΔT/T0 at 800 nm is ≈ −0.028 (± 0.002) and at 400 nm ≈ −0.035. The match is not exact: in Fig. S4 the first positive hump of the data precedes that of the measured field by roughly 0.1 ps (± 0.05 ps) and the later cycles are smaller than the field. Fig. 4c is linear through 12 points up to 0.42 MV/cm, with |ΔT/T0| ≈ 0.033 (± 0.002) at the top; Fig. 4f has six points with scatter of ± 25% about the line. "Closely follows … linear" is a fair description at this level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A field-following, field-linear transmission change is evident; small shape and timing differences from E(t) exist.

### D-02: Polarity reversal of ΔT/T0

**Check.** Fig. S4 shows the reversed-polarity trace with sign-reversed features and similar size; the two traces are different measurements (the blue data are not a replot of the pink ones).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ΔT/T0 response reverses sign with the field in Fig. S4.

### D-03: Conversion to Δn/n0 of −4.05% and −4.34%

**Check.** With T = 16n²/(1+n)⁴, ΔT/T = −2 (n−1)/(n+1) Δn/n; n = 2.1755 gives Δn/n = 0.03/0.7404 = 4.05% (recomputed, agrees); n = 2.3321 gives 0.035/0.7996 = 4.38%, against the stated 4.34% (a 1% difference, immaterial). The conversion assumes that a uniform bulk index change produces the whole transmission change through the two Fresnel interfaces, with no absorption or other effect (Supp. Note 6). The indices come from [S10], whose erratum affects the doped crystal's column headings only (C-012). Sign: with the paper's relation a negative ΔT/T0 at negative field corresponds to an index increase (Δn/n0 > 0); the paper quotes −4.05% and −4.34%, which does not change the magnitudes used. For scale, the static Pockels estimate with r33 ≈ 30.8 pm/V at 0.4 MV/cm would give Δn/n = 0.29% and ΔT/T = −0.22%, which is 14 times smaller than the −3% observed (this is the paper's own formula with the paper's static value read from Fig. S5b).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 6; p. 11
- **Would settle it:** a measurement with a polarizer/analyser or interferometer that separates refractive index from loss and beam steering.
- **Summary:** The arithmetic holds to 1%; it assumes the whole ΔT/T0 is a uniform index change.

### D-04: r33 ≈ 374 pm/V (800 nm) and 483 pm/V (400 nm)

**Check.** With the paper's relation r33 = 2 |Δn/n0| / (n² E): at 800 nm, Δn/n0 = 0.0405, n² = 4.733 and E = 0.4 MV/cm (Supp. Note 6) it is 428 pm/V; 374 pm/V requires E = 0.458 MV/cm. At 400 nm, 0.0434 and n² = 5.439 at 0.3 MV/cm give 532 pm/V (537 with the recomputed 4.38%); 483 pm/V requires 0.33 MV/cm. So both stated values are 9–13% below what the stated inputs give, with the field used not specified (Q-9). Both use the free-space field, not the field in the crystal (D-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11; Supp. Note 6; Supp. Note 8
- **Would settle it:** the field values used for each point stated.
- **Summary:** The relation is applied with inputs that reproduce the quoted values only to 9–13%; the field used is not stated.

### D-05: Effective electro-optic coefficients more than an order of magnitude above static values

**Claim (verbatim).** "Remarkably, these values exceed by more than an order of magnitude those reported in the static and sub-terahertz frequency regimes" (p. 11; Abstract)

**Internal evidence.** Against the static r33 read from Fig. S5b (≈ 30 pm/V; reading ± 5), 374 and 483 pm/V are factors 12 and 14–16. What is established is the observation: a field-odd, field-linear transmission change of 3% at ≈ 0.4 MV/cm, about 14 times what the paper's own Pockels formula with the static r33 gives (D-03). What is not established is that it is an electro-optic response of the bulk. (i) *Propagation.* The crystal is 0.5 mm thick; the THz index from the paper's own numbers (ε33 ≈ 30, n ≈ 5.3) against a probe group index of about 2.3 (estimated from the slope of the index curve in Fig. S5a, ± 0.1) gives a walk-off of about 5 ps (± 0.4) between the THz pulse and the probe over the thickness, against a THz period of 0.6 ps. A uniform bulk response would then be averaged over many cycles of the waveform; the observed ΔT/T0 follows E(t) with a shape and timing close to the single-point waveform (Fig. 4b,e and S4), which a thickness-integrated Pockels response would not be expected to do. (ii) *Absorption.* In the paper's own dielectric model (Table S1) the THz field would decay in ≈ 54 µm at 1.7 THz, far inside the sample (C-05), contradicting the uniform-index assumption. (iii) *Field.* The x-cut field inside is t = 2/(1 + n) ≈ 0.31 of the free-space amplitude, so r33 referred to the field in the crystal would be about 3 times larger still (the discrepancy with a Pockels estimate then grows to ~45 times). (iv) *Other mechanisms.* Intensity changes could come from THz-induced scattering, beam steering, absorption or surface effects. No control is shown (a non-polar or known-Pockels reference crystal measured identically, an analyser, a thickness series) (P-6, P-25).

**Literature.** The static r33 values are from [S11], [S13] (not opened: C-010, C-011). The paper quotes a thin-film value at 0.27 THz [S12] (not looked up). No source opened here reports a large THz r33 in bulk LiNbO3.

**Alternatives.** As (i)–(iv) above; the paper excludes none by measurement.

**Standard practice.** Index changes from a THz Pockels effect in LiNbO3 are normally measured with an analyser (EO sampling) and with the propagation and phase matching accounted for; here intensity transmission is used and propagation is not (P-25).

**Strongest reading.** A THz-field-linear, field-odd intensity-transmission change of ≈ 3% at 0.4 MV/cm (free-space amplitude), roughly an order of magnitude larger than a static-Pockels estimate with the paper's own formula, is observed in an x-cut crystal at 800 and 400 nm. That it is a bulk electro-optic coefficient exceeding static values is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–f; Supp. Note 6; Supp. Fig. S5b; Table S1; Supp. Note 9 (ε33 = 30)
- **Would settle it:** an analyser-based (polarization) measurement on thinner samples or with phase-matched geometry, with a reference crystal.
- **Summary:** An anomalously large linear transmission change is seen; the conversion to a bulk r33 ignores propagation, absorption and the field in the crystal.

### D-06: An additional contribution beyond the conventional response

**Check.** "Suggest" is hedged. The observed ΔT/T0 is indeed far above the static-r33 estimate (D-03), so "something beyond" the simple estimate is implied; whether that is an additional physical contribution or a failure of the conversion (D-05) is not settled by the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; Fig. S5b
- **Would settle it:** as for D-05.
- **Summary:** The result exceeds the simple Pockels estimate, which is all that "suggests" can carry.

### D-07: The phonon-polariton as the origin of the enhanced response

**Claim (verbatim).** "The coherent phonon-polariton directly observed by X-ray diffraction provides a possible microscopic origin for this enhanced electro-optic response [43]." (p. 11; Abstract: "suggesting a substantial contribution")

**Internal evidence.** The step rests on (a) C-04, itself only partly supported, and (b) the formula r33 ∝ 1/(ω_pp² − Ω² − iγΩ) with ω_pp = 1.7 THz (p. 12). No number is attached: no estimate of the enhancement the formula gives, no comparison with the observed factor 12–16, no estimate of ∂n/∂Q. The lattice resonances in the paper's own Table S1 sit at ≥ 5.63 THz, and the factor 1/(1 − (Ω/ω_TO)²) at Ω = 1.7 THz is 1.10 for 5.63 THz and 1.06 for 7.4 THz (recomputed), a few to ten percent, not an order of magnitude. A factor of 12 would need a resonance within a few percent of the drive frequency; there is none in the dielectric function (ε1 ≈ 28 at 1.7 THz, Table S1) except through the borrowed oscillators of C-05, whose total strength is 3.6 of 21.6. The paper's formula is, however, written for ω_pp = 1.7 THz, the oscillation it fits (decay time 1.6 ps, so γ between 1/τ and 2/τ = 0.6–1.25 ps⁻¹): exactly on resonance it gives an enhancement ω_pp/γ ≈ 9–17 (recomputed), the right order of magnitude. That factor falls to ≈ 2–3 (magnitude) or ≈ 1.1–1.2 (coherent sum) when averaged over a drive spectrum ≈ 1.5 THz wide (Fig. 3c; Gaussian of that width assumed), and it presupposes a lattice resonance at 1.7 THz (the C-04 question; the measured dielectric data start at ≈ 5 THz) and a ∂n/∂Q large enough for the polariton term to exceed the static response, for which the paper gives no estimate.

**Literature.** [43] could not be opened (C-008), so what it says about the lattice contribution is not used.

**Alternatives.** The ordinary alternatives are those of D-05: propagation, absorption, field referencing and non-EO mechanisms, none excluded.

**Strongest reading.** A polariton contribution is not excluded by the data; the paper's formula reaches the observed order of magnitude only exactly on a 1.7 THz resonance whose existence is the open question (C-04), and it is not evaluated for the broadband drive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11–12; Table S1; Fig. 3c,d
- **Would settle it:** a calculation of the enhancement from the paper's dielectric function, and a measurement of the EO response versus THz centre frequency.
- **Summary:** A hedged hypothesis with no estimate; the paper's Table S1 gives ≈ 10% at 1.7 THz, and its fitted 1.7 THz resonance gives ≈ 9–17 only on resonance and ≈ 1.1–3 over the drive spectrum.

### D-08: Spectral overlap with the 1.7 THz resonance "may contribute"

**Check.** "May therefore contribute" is hedged and carries no estimate in the paper. From the paper's own fitted resonance (1.7 THz, 1.6-ps decay) its formula gives ≈ 9–17 exactly on resonance and ≈ 1.1–3 averaged over the drive spectrum (D-07), so a contribution of the stated kind is not excluded, and is of a size that could matter only if the resonance exists (C-04). With the Table S1 lattice resonances (≥ 5.6 THz) the factor at 1.7 THz is 1.06–1.10. What holds is the weaker statement that the drive spectrum overlaps the fitted 1.7 THz oscillation (Fig. 3c); the 1.7 THz resonance itself exists only as a borrowed oscillator in the dielectric model (C-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 12; Table S1; Fig. 3c
- **Would settle it:** an evaluated enhancement factor from measured dielectric data, and the measured r33 at several THz centre frequencies.
- **Summary:** A hedged "may contribute"; the overlap with the fitted resonance holds, the size of any contribution rests on C-04.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07 (F-01)
- Registry changes made in this phase: none
