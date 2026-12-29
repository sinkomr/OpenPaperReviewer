# Group C: relaxation-time analysis

The numbers below come from the marker positions in the vector graphics of Figs. 1–3 (method in Topic 3 of `05_methods.md`).

### C-01: Landau-Khalatnikov frequency dependence

**Claim (verbatim).** "The ultrasonic attenuation exhibited a Landau-Khalatnikov-type ultrasonic frequency dependence" (Abstract)

**Internal evidence.** The temperature-dependent part scales roughly as f^2: [α(1.7 K) − α(14 K)]/f^2 = 0.40, 0.49, 0.42, 0.53 dB/m/MHz^2 at 150, 121, 72, 40 MHz (about ±15 % around the mean; over the narrower intervals 1.7–5 K and 5–14 K the spread reaches about 30–40 %). The plotted absolute values do not: at 14.5 K, α/f^2 is 0.20 (150) and 0.047 (121).

**Literature.** Lupien et al. report ν^2 scaling of this attenuation and take it as the hydrodynamic electronic-viscosity regime [C-001].

**Alternatives.** Electronic viscosity, α = (2πf)^2 η/(ρv^3), gives the same f^2 law. For ωτ ≪ 1 (C-03) the two forms cannot be told apart by frequency dependence.

**Standard practice.** To show relaxation in the Debye sense one needs ωτ near 1, where α leaves f^2 (P-8).

**Strongest reading.** The temperature-dependent attenuation is proportional to f^2 within about 15 %, as both a relaxation and a viscosity description predict.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-001
- **Would settle it:** Data up to ωτ ~ 1 (about 1 GHz), or a stated background with the f^2 collapse shown for Δα.
- **Summary:** The f^2 scaling of the temperature-dependent part holds, but it does not distinguish relaxation from ordinary electronic viscosity.

### C-02: τ calculated from αT with Eq. (1)

**Claim (verbatim).** "Based on Eq. (1), we calculated the relaxation time τ for αT of Sr2 RuO4 in Fig. 3." (p. 3)

**Internal evidence.** Fig. 3 does not follow from Fig. 2(a) and Eq. (1) alone. A ratio check needs no constants: at 14.5 K, Fig. 2(a) gives τ150/τ121 = (4564/688)×(121/150)^2 = 4.3, while Fig. 3 plots 0.0344/0.0208 = 1.65. Inverting Eq. (1) with ρ, C∞ as stated and CT(T) from Fig. 2(d), the attenuation behind Fig. 3 equals Fig. 2(a) plus a temperature-independent constant: about 0 to +120 dB/m (150 MHz), +1100 to +1170 (121), +330 to +380 (72), −30 to −60 (40). At 121 MHz and 14 K the constant is larger than the plotted value itself. No such constants are mentioned in the main text; the Supplemental Material was not available. The Fig. 2 caption says "The ΔCT and ΔαT data sets are vertically offset for clarity"; if that covers panel (a), whose axis reads αT, the constants may be the removal of display offsets, but their values are stated nowhere, and the 150 MHz trace, which equals the offset trace of Fig. 1(a), enters Fig. 3 with almost no correction.

**Literature.** Only relative attenuation is usually measured [C-001], so a constant has to be chosen somehow.

**Alternatives.** The constants may be a background determination described in the supplement. If they were chosen to bring the frequencies together, the collapse in Fig. 3 carries no information.

**Standard practice.** State the background and its uncertainty, and show τ for reasonable variations (P-2, P-4, P-12).

**Strongest reading.** Fig. 3 is Eq. (1) applied to the Fig. 2(a) data after adding an unstated constant at each frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(a), 2(d), 3; Eq. (1)
- **Would settle it:** The constants, how they were fixed without reference to the collapse, and the raw echo data.
- **Summary:** Fig. 3 is reproduced only if an unstated constant, up to about 1,100 dB/m, is added to each frequency's data.

### C-03: ωτ ≪ 1

**Check.** With the paper's τ ≤ 0.14 ns and f = 150 MHz, ωτ = 0.13, so (ωτ)^2 = 0.017. The statement is consistent with the reported numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows arithmetically from the reported τ.

### C-04: τ is frequency independent

**Claim (verbatim).** "τ exhibits frequency-independent behavior." (p. 3)

**Internal evidence.** In Fig. 3 the four sets agree within about 15 % near 1.5 to 3 K but not at high T: at 14.5 K, τ = 0.0344, 0.0208, 0.036, 0.033 ns. The agreement that exists depends on the constants of C-02.

**Literature.** —

**Alternatives.** Agreement produced by the per-frequency constants.

**Standard practice.** The test must use a background fixed independently (P-12).

**Strongest reading.** Temperature differences of α scale about as f^2 (C-01). Independence of an absolute τ is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Figs. 2(a), 3
- **Would settle it:** τ computed with backgrounds determined independently of the frequency collapse.
- **Summary:** The collapse relies on unstated per-frequency constants and still differs by a factor of 1.65 at 14.5 K.

### C-05: C∞ taken as CT at 270 K

**Claim (verbatim).** "Thus, we assume C∞T = CT (T = 270 K) = 3.75 × 1010 J/m3 ." (p. 3)

**Internal evidence.** For ωτ ≪ 1, α determines only the product (C∞ − C0)τ. So τ is set entirely by this choice. C∞ − C0 = 0.30 ×10^10 J/m3 is the difference between two temperatures 270 K apart. The high-frequency limit of a relaxation at 1 K is a property at 1 K; nothing shows that it equals CT at 270 K. The softening from 270 to 35 K is taken as relaxation by the same degrees of freedom without argument, although the same paper later assigns the slowing down to an A2g multipole that does not couple to CT's B1g strain.

**Literature.** Independent measurements give (C11−C12)/2 of 57 to 63 GPa at 300 K, not 37.5 [C-003]; an earlier pulse-echo value of 37 GPa at 250 K, listed in the same table, agrees with the paper.

**Alternatives.** Any background, for example a phonon anharmonic one, gives a different ΔC and a proportionally different τ.

**Standard practice.** Justify the unrelaxed modulus and propagate its uncertainty (P-14, P-18).

**Strongest reading.** A working assumption that gives an order of magnitude only if the softening is the relaxation strength.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 2(d) inset; C-003
- **Would settle it:** An independent measurement of the relaxation strength, or data through ωτ ~ 1.
- **Summary:** The assumption fixes the absolute τ and has no independent support.

### C-06: Relaxation time about 10^-10 s

**Claim (verbatim).** "with a typical relaxation time of approximately 10−10 s." (Abstract)

**Internal evidence.** τ follows from α only through ΔC (C-05) and the constants (C-02). With ωτ ≪ 1 the data give η = ΔC τ ≈ 0.3 Pa s at 1.5 K (0.30×10^10 J/m3 × 1.1×10^-10 s), not ΔC and τ separately.

**Literature.** The viscosity of this mode is of that order (a few thousand millipoise for T110, Fig. 2 of [C-001]).

**Alternatives.** An electronic momentum-relaxation time of order 10^-11 s with a correspondingly larger modulus gives the same attenuation.

**Standard practice.** Quote what is measured (the viscosity) unless ΔC is independently known.

**Strongest reading.** If the relaxation strength were 0.3×10^10 J/m3, τ would be about 10^-10 s. The data do not fix the premise.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-05
- **Basis:** paper: Eq. (1), Sec. 3; C-001
- **Would settle it:** A frequency sweep through the Debye maximum or an independent ΔC.
- **Summary:** Only the product of relaxation strength and time is measured, so the time itself is assumed.

### C-07: Eq. (2) reproduces τ(T)

**Claim (verbatim).** "Equation (2) reproduces well the temperature dependence of the relaxation time above Tc , as shown in Fig. 3." (p. 4)

**Internal evidence.** The line follows the data from 1.5 to about 8 K. Above that the four traces separate: at 14.5 K the 150, 72 and 40 MHz points (0.033–0.036 ns) lie 30–45 % above the line (0.025 ns) and the 121 MHz points (0.021 ns) about 17 % below. No residuals, fit range, or errors are given.

**Literature.** —

**Alternatives.** Refitting the Fig. 2(a) data with a free constant B, B + P/(a + T^2) fits better than B + P/(a + T) at 150, 121 and 72 MHz (rms ratio 1.15 to 1.19; block bootstrap 5–95 % above 1.08), and on the 10 T trace, whose zero is arbitrary (rms 205 against 320 dB/m). This depends on B being free: on the Fig. 3 points, with the backgrounds implied there held fixed, the linear form fits better at 150, 72 and 40 MHz (rms 3.7, 4.2, 6.9 against 8.0, 7.9, 10.4 ps) and about equally at 121 MHz (4.1, 4.2 ps). The T^2 form is what a viscosity proportional to 1/(ρres + A T^2) gives; fitted a = 12 to 17 K^2 (150 to 72 MHz). From the unstrained curve of Fig. 3(a) of [C-006] (read by eye, A ≈ 4.4 nΩ cm/K^2) and its statement ρres < 100 nΩ cm, ρres/A is at most about 23 K^2, and about 5 to 18 K^2 for ρres of 20 to 80 nΩ cm.

**Standard practice.** Show residuals and compare with the obvious alternative form (P-19).

**Strongest reading.** A linear τ^-1(T) is a fair description below about 8 K. The data do not decide between T and T^2 forms without an independently fixed background.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-006
- **Would settle it:** Fit the zero-field and 10 T data with both forms, with the background fixed independently, against resistivity measured on the same crystal.
- **Summary:** The fit is fair below about 8 K, misses three traces by 30–45 % at 14.5 K, and a T^2 form competes once the background is free.

### C-08: Ising universality with zν = 1

**Claim (verbatim).** "This slowing down follows the Ising universality with a critical exponent product zν = 1 as expected from mean-field theory." (Sec. 5)

**Internal evidence.** The fit range has reduced temperature ε = (T + 1.7)/1.7 from 1.8 to about 10, far from any critical region. Letting zν and Tc0 float on the Fig. 3 points over 1.5–15 K gives zν = 0.6 to 1.4 depending on frequency (0.5 to 1.1 over 3–15 K, with some Tc0 at the search limit); over 1.5–6 K both run to large values (zν > 3) with no minimum inside the search range. No uncertainty is given and the paper does not say whether zν was fixed.

**Literature.** Ref. 45 uses zν = 1 as the mean-field value with z = 2 [C-005]. Mean-field exponents do not depend on the number of order-parameter components (textbook statement, not checked against a source in this run), so they cannot identify the Ising class.

**Alternatives.** Fermi-liquid scattering (C-07), with no critical behaviour.

**Standard practice.** A universality class needs a measured exponent inside a critical range that differs between classes (P-19).

**Strongest reading.** τ^-1 from the paper's procedure can be drawn as linear in T. That says nothing about a universality class.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Eq. (2), Fig. 3, Table II; C-005
- **Would settle it:** An exponent fitted with uncertainty close to an ordering temperature.
- **Summary:** The exponent is not determined, the range is not critical, and mean-field values cannot identify the Ising class.

### C-09: No ferro-type ordering because Tc0 = −1.7 K

**Claim (verbatim).** "Tc0 in the normal-state fit takes a negative value of −1.7 K, suggesting that a ferro-type ordering of the electronic degrees of freedom does not occur." (p. 4)

**Internal evidence.** With zν held at 1, Tc0 ranges from about 0 to −5 K between frequencies and fit windows; with zν free, from −15 to +1.3 K (my refits of Fig. 3).

**Literature.** —

**Alternatives.** No ordering instability at all.

**Standard practice.** Quote an uncertainty (P-14).

**Strongest reading.** No ordering is observed down to 0.3 K at 10 T (B-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 3
- **Would settle it:** Tc0 with an uncertainty from a justified fit.
- **Summary:** Tc0 is not constrained by the data.

### C-10: Rate of 7.1 GHz and 29 µeV

**Claim (verbatim).** "τ−1 reaches 7.1 GHz, and the corresponding energy scale is estimated to be hτ−1 ∼ 0.34 K ∼ 29 µeV" (p. 4)

**Internal evidence.** The arithmetic is right: h × 7.1×10^9 s^-1 = 29 µeV. (With ħ, the usual choice for a rate, it is 4.7 µeV.) The rate inherits C-06.

**Literature.** —

**Alternatives.** As C-06.

**Standard practice.** —

**Strongest reading.** A conversion of an assumed τ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Sec. 4
- **Would settle it:** As C-06.
- **Summary:** The conversion is correct but the rate rests on an assumed relaxation strength.

### C-11: Ising-type low-energy degrees of freedom matter at low T

**Claim (verbatim).** "the electronic degrees of freedom with low-energy dynamics that form an Ising-type Hamiltonian described by mean-field theory can play a crucial role at low temperatures." (p. 4)

**Internal evidence.** Rests on C-08 and C-10.

**Literature.** —

**Alternatives.** Ordinary quasiparticles.

**Standard practice.** —

**Strongest reading.** Speculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-08, C-10
- **Basis:** paper: Sec. 4
- **Would settle it:** Evidence for the degrees of freedom independent of the τ fit.
- **Summary:** Rests on an exponent and energy scale that are not established.

### C-12: Ba(Fe,Co)2As2 parameters in Table II

**Claim (verbatim).** "The parameters obtained from the fitting of τ in Ba(Fe,Co)2 As2 are summarized in Table II." (p. 4)

**Internal evidence.** Table II gives τ0 = 6.9×10^-12 and 6.7×10^-12 s.

**Literature.** The arXiv version of ref. 45 gives zν = 1 and 1/3 and Tc0 = 23.0 and 23.5 K as tabulated, but attempt times of 6.0×10^-11 and 5.8×10^-11 s, 8.7 times larger [C-005]. The published version was not opened and may differ.

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** Exponents and temperatures agree; τ0 cannot be confirmed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** The published Table of ref. 45.
- **Summary:** Tabulated τ0 differs from the preprint of ref. 45 by a factor of 8.7; the published version was not seen.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 7 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-08
- Registry changes made in this phase: none
