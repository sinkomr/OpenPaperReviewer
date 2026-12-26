# Phase 3: Group C — Quantitative analysis

Passages re-read: p. 5 (magnon splitting, spin-current argument), Fig. 2b at 300 dpi, p. 7 (ΔE_M-O expression and constants), p. 8 (comparison with magnon scale). Exponents re-checked on 300 dpi crops of p. 1, 5 and 7: "10^7" is printed with no minus sign, while "10-15" in h carries one.

Constants used (CODATA 2022 [C-001]): h = 4.135 667 696 × 10⁻¹⁵ eV Hz⁻¹ (exact); γ_e/2π = 28 024.951 MHz T⁻¹ = 2802.5 MHz kOe⁻¹ (1 T = 10 kOe); μ_B = 5.788 381 8 × 10⁻⁵ eV T⁻¹.

### C-01: two anisotropy axes lift the magnon degeneracy at zero field

**Check.** Satoh et al. [C-002] (the paper's [39], full text) report zero-field antiferromagnetic spin oscillations in NiO at "1.07 THz and 140 GHz", assigned to "the out-of-plane and in-plane modes of antiferromagnetic magnons", modelled with a biaxial anisotropy; this is the stated non-degeneracy. Fig. 2b shows the same two zone-centre frequencies (≈1.07 and ≈0.13 THz). The sources actually cited are weaker: [32] (Wadley et al., [C-004], full text) is about CuMnAs and does not treat NiO magnons; [33] was not read. The claim stands on established work; the citation is misplaced (a references-section point, not a verdict change).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** NiO's two zero-field magnon modes (1.07 THz, 0.14 THz) are established [C-002], though the cited Ref. [32] does not address NiO.

### C-02: ΔE_αβ = hΔf_αβ = 2.6 × 10^7 eV

**Claim (verbatim).** "This results in an energy difference given by ΔE αβ = hΔfαβ = ΔEmagnons = 2.6 x 10^7 eV, where h is Planck's constant, h = 4.3 x 10-15 eVs." (p. 5)

**Internal evidence.** The paper's own Fig. 2b gives f_α(0) ≈ 1.07 ± 0.03 THz and f_β(0) ≈ 0.13 ± 0.03 THz, so Δf_αβ ≈ 0.94 ± 0.05 THz. Then ΔE_αβ = hΔf = 4.1357 × 10⁻¹⁵ eV s × 0.94 × 10¹² s⁻¹ = 3.9 × 10⁻³ eV (3.7–4.1 meV). As printed, 2.6 × 10⁷ eV is 26 MeV, larger by 6.7 × 10⁹. Read with a negative exponent, 2.6 × 10⁻⁷ eV corresponds to Δf = 2.6 × 10⁻⁷ eV / 4.3 × 10⁻¹⁵ eV s = 6.0 × 10⁷ Hz = 60 MHz, smaller than Fig. 2b by a factor ≈1.5 × 10⁴. Neither reading follows from the paper's own figure. No calculation leading to 2.6 is shown.

**Literature.** Satoh et al. [C-002]: 1.07 THz and 140 GHz, Δf = 0.93 THz, ΔE = 3.85 meV, agreeing with Fig. 2b and not with 2.6 × 10^±7 eV. The cited [22] has the record title "Unraveling intricate properties of exchange-coupled bilayers by means of broadband ferromagnetic resonance …" (metadata only, [C-008]); its content was not read.

**Alternatives.** A typographical exponent error alone does not rescue the value: no exponent turns 2.6 into 3.9.

**Standard practice.** A quoted value with its inputs and units, checkable against the figure it is taken from (P-17, P-25).

**Strongest reading.** The zone-centre splitting shown in Fig. 2b, ≈0.94 THz ≈ 3.9 meV, is consistent with literature; the number quoted for it is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2b and p. 5; C-002; C-001
- **Would settle it:** the calculation that produced 2.6 × 10^7 eV, with Δf_αβ in hertz.
- **Summary:** The paper's own Fig. 2b gives hΔf ≈ 3.9 meV; 2.6 × 10^7 eV (or 10⁻⁷ eV) disagrees by 10⁴ to 10¹⁰.

### C-03: γ = 2π × 2.8 MHz/kOe

**Claim (verbatim).** "In this expression, γ = 2π x 2.8 MHz/kOe is the gyromagnetic factor [21-30]" (p. 7)

**Internal evidence.** No derivation; cited to a range of spintronics papers.

**Literature.** CODATA 2022 [C-001]: γ_e/2π = 28 024.95 MHz T⁻¹, i.e. 2.80 GHz/kOe (2.8 MHz/Oe). The paper's value is smaller by a factor of 1000; it equals the electron value per oersted written per kilo-oersted.

**Alternatives.** A unit slip (Oe for kOe). That is the likely origin but changes nothing: the value is used as written in C-05.

**Standard practice.** Constants with their source and units (P-27).

**Strongest reading.** The intended constant is the free-electron gyromagnetic ratio; the value written is 10³ too small.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-001; paper: p. 7
- **Would settle it:** a corrected constant with units, propagated into ΔE_M-O.
- **Summary:** γ/2π for the electron is 2.80 GHz/kOe [C-001]; the stated 2.8 MHz/kOe is 1000 times too small and sets the headline energy.

### C-04: h = 4.3 × 10⁻¹⁵ eV s

**Check.** CODATA 2022 [C-001]: h = 4.135 667 696 × 10⁻¹⁵ eV Hz⁻¹ (exact). The paper's value is 4.0% high. Used on p. 5 and p. 7. It shifts each derived energy by 4%, which affects no conclusion given the larger errors in C-02, C-03 and C-05.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 5, p. 7
- **Would settle it:** use of the exact value.
- **Summary:** Planck's constant is 4.1357 × 10⁻¹⁵ eV s [C-001]; the paper uses 4.3 × 10⁻¹⁵, a 4% error with no effect on conclusions.

### C-05: ΔE_M-O = γhΔλΔH/λ_Laser = 1.1 × 10^7 eV, "which yields" 1.6 × 10^7 eV

**Claim (verbatim).** "The magneto-optical energy variation can be expressed as ΔEM-O = γhΔλΔH/λLaser = 1.1 x 10^7 eV [41-50], which yields ΔEM-O = 1.6 x 10^7 eV." (p. 7)

**Internal evidence.** (1) Two different values are given for one expression in one sentence (P-16). (2) Recomputed with the stated inputs: γ = 2π × 2.8 × 10⁶ s⁻¹ kOe⁻¹ = 1.759 × 10⁷ s⁻¹ kOe⁻¹; γ h ΔH (Δλ/λ_Laser) = 1.759 × 10⁷ s⁻¹ kOe⁻¹ × 4.3 × 10⁻¹⁵ eV s × 5.2 kOe × (400 nm / 532 nm) = 7.56 × 10⁻⁸ eV kOe⁻¹ × 5.2 kOe × 0.752 = 2.96 × 10⁻⁷ eV. That is neither 1.1 nor 1.6, and the sign of the exponent is printed positive (P-17). (3) With the correct γ (C-03), the same expression gives 2.96 × 10⁻⁴ eV. (4) The expression is 2π times the electron Zeeman energy h(γ/2π)ΔH, scaled by Δλ/λ_Laser, where Δλ was measured near 7.1 µm and λ_Laser = 532 nm is a different wavelength; with λ ≈ 7.14 µm instead, the ratio is 0.056 and the value 2.2 × 10⁻⁸ eV. No derivation is given, and the cited range [41–50] includes works on other subjects (B-05). (5) It depends on B-03, whose 400 nm is not established as an optical wavelength shift. No uncertainty is propagated (P-4).

**Literature.** C-001 for constants; [41–50] not read beyond [44], [47] (unrelated, B-05).

**Alternatives.** An exponent typographical error does not reconcile 1.1 or 1.6 with 2.96.

**Standard practice.** A derived quantity with its derivation, inputs and propagated uncertainty (P-2, P-4).

**Strongest reading.** None of the stated values follows from the stated inputs; the expression itself is not justified.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7; C-001
- **Would settle it:** a derivation of the expression from a stated physical model, evaluated with correct constants and the measured Δλ and λ, with uncertainty.
- **Summary:** The stated inputs give 2.96 × 10⁻⁷ eV, not 1.1 or 1.6 × 10^7 eV; γ is 10³ too small and the expression is underived.

### C-06: magneto-optical energy "comparable in magnitude to the magnon energy scale"

**Claim (verbatim).** "The observed energy shift demonstrates that the magneto-optical energy variation is comparable in magnitude to the magnon energy scale, enabling the optical detection and manipulation of antiferromagnetic magnon modes [39, 50, 52]." (p. 8)

**Internal evidence.** The comparison is between C-05 (1.1–1.6 × 10^7 eV) and C-02 (2.6 × 10^7 eV). Both numbers fail against the paper's own inputs. On the paper's own data: magnon scale from Fig. 2b ≈ 3.9 meV; C-05 recomputed as stated ≈ 3.0 × 10⁻⁷ eV, smaller by 1.3 × 10⁴; with corrected γ ≈ 0.30 meV, smaller by ≈13. The agreement claimed exists only between two values that are each wrong. The strongest reply for the authors is that, with both exponents read as negative, the stated inputs give 2.96 × 10⁻⁷ eV (C-05), close to the 2.6 × 10⁻⁷ eV quoted for ΔE_αβ. That agreement needs both γ 10³ too small (C-03) and a ΔE_αβ that disagrees with the paper's own Fig. 2b by ≈1.5 × 10⁴ (C-02); correcting either removes it. "Enabling the optical detection and manipulation" is not tested by any measurement.

**Literature.** [C-002] confirms the magnon scale of ≈4 meV.

**Alternatives.** None needed.

**Standard practice.** A comparison of two quantities with their uncertainties (P-21).

**Strongest reading.** Neither recomputation of the paper's expression gives an energy comparable to the 3.9 meV magnon splitting the paper shows.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-05
- **Basis:** paper: Fig. 2b; p. 5; p. 7; C-002; C-001
- **Would settle it:** both energies recomputed from stated inputs with uncertainties, and a model that says why they should be compared.
- **Summary:** The 'comparable' energies are both miscalculated; recomputed from the paper's inputs they differ by a factor 13 to 10⁴.

### C-07: NiO spin decay length ≈7 nm "As emphasized in Ref. [32]"

**Claim (verbatim).** "As emphasized in Ref. [32], the spin current transmitted through NiO decays exponentially with increasing layer thickness, with a characteristic decay length given by the spin diffusion length, which is approximately 7 nm for NiO." (p. 5)

**Internal evidence.** Citation only.

**Literature.** Ref. [32] (Wadley et al., [C-004], full text) concerns CuMnAs and says only that the spin diffusion length "in AFMs is typically on the nanometer scale"; it gives no NiO value. Wang et al. [C-003] (the paper's [25], full text) measured exponential decay in YIG/NiO/Pt with λ = 8.8, 9.4 and 11 nm for 1–50 nm NiO, and report that "the decay of VISHE slows at tNiO > 50 nm".

**Alternatives.** Not applicable.

**Standard practice.** A number taken from a measurement in the same material and thickness range (P-28).

**Strongest reading.** Spin current in NiO decays exponentially with a length of ≈9–11 nm for NiO thinner than 50 nm [C-003]; the cited source does not give that number.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-003
- **Would settle it:** a citation to a measurement of spin transport through NiO of comparable thickness and microstructure.
- **Summary:** Ref. [32] gives no NiO decay length; a measured NiO value (≈9–11 nm below 50 nm) exists elsewhere [C-003].

### C-08: Py-injected spin current through 200 nm NiO reduced by exp(−200/7)

**Claim (verbatim).** "Consequently, for a NiO thickness of 200 nm, the spin current due to the optical pump generated in the Py underlayer and reaching the opposite surface of the NiO is reduced by a factor exp(−200/7), rendering it entirely negligible." (p. 5)

**Internal evidence.** Arithmetic: exp(−200/7) = 3.9 × 10⁻¹³; with λ = 11 nm, exp(−200/11) = 1.3 × 10⁻⁸. The premise that the 5 mW, 532 nm beam pumps a spin current in Py is not shown, and no spin current is measured anywhere in the paper.

**Literature.** Wang et al. [C-003] find the decay slows above 50 nm and suggest "longer decay length in ordered AF", with clear spin-pumping signals at 100 nm NiO. A single exponential with 7 nm extrapolated to 200 nm is therefore not supported by the measurement the review could find.

**Alternatives.** Slower decay in thick, ordered NiO [C-003]; transport by a mechanism other than diffusion.

**Standard practice.** A thickness series, or a sample in which the Py is absent or decoupled, tests the claim directly (P-8).

**Strongest reading.** If spin current in this NiO decays with a length near 10 nm over the full thickness, transmission through 200 nm is negligible; that premise is assumed, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003
- **Would settle it:** the same measurements on NiO thickness series, or on NiO without Py.
- **Summary:** The arithmetic is right, but exponential decay to 200 nm is assumed; measurements show slower decay in thick NiO [C-003].

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06 (E-02), C-08 (E-01)
- Registry changes made in this phase: none
