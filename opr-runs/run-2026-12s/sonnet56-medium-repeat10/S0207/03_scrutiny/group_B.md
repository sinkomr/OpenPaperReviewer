# Group B: NiO magnetism and spin transport

### B-01: Zero-field magnon splitting

**Claim (verbatim).** "the presence of two distinct anisotropy axes lifts the degeneracy of the magnon modes even in the absence of an external magnetic field" (p. 5, Fig. 2(b))

**Internal evidence.** Fig. 2(b) is a calculated or schematic dispersion with modes near 1.07 and 0.14 THz at k = 0.

**Literature.** Satoh et al. measured 1.07 THz and 140 GHz [C-003]. Of the two references cited here, [32] is a CuMnAs switching paper that does not discuss NiO [C-001].

**Alternatives.** None needed.

**Standard practice.** Cite the NiO resonance or neutron work.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Two NiO modes at 1.07 THz and 140 GHz are established.

### B-02: Decay length attributed to Ref. [32]

**Claim (verbatim).** "As emphasized in Ref. [32], the spin current transmitted through NiO decays exponentially with increasing layer thickness, with a characteristic decay length given by the spin diffusion length, which is approximately 7 nm for NiO." (p. 5)

**Internal evidence.** None.

**Literature.** The full text of [32] does not contain "NiO"; it only remarks that spin diffusion lengths in antiferromagnets are typically nanometres [C-001]. Ref. [25] reports NiO decay lengths of about 9 to 11 nm [C-015].

**Alternatives.** The number may come from another source; the paper does not say which.

**Standard practice.** Cite the measurement that gave the value.

**Strongest reading.** NiO spin-current decay lengths of order 10 nm are reported elsewhere; Ref. [32] does not say so.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Replace [32] with the source of the 7 nm value.
- **Summary:** Ref. [32] is about electrical switching of CuMnAs and does not mention NiO.

### B-03: Py spin current negligible at the NiO surface

**Claim (verbatim).** "the spin current due to the optical pump generated in the Py underlayer and reaching the opposite surface of the NiO is reduced by a factor exp(−200/7), rendering it entirely negligible" (p. 5)

**Internal evidence.** Calculation: exp(-200/7) = 3.9e-13; with 11 nm, exp(-200/11) = 1.3e-8.

**Literature.** Decay lengths of about 9 to 11 nm in NiO [C-015].

**Alternatives.** Longer-range magnonic transport would change the estimate; not tested.

**Standard practice.** A thickness series would test it; optional for this estimate.

**Strongest reading.** Under diffusive decay, essentially no Py-generated spin current crosses 200 nm. This does not show that any spin current is involved in the optical signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-015
- **Summary:** With a 7 to 11 nm decay length, attenuation over 200 nm is 4e-13 to 1e-8.

### B-04: Magnon splitting energy

**Claim (verbatim).** "This results in an energy difference given by ΔE αβ = hΔfαβ = ΔEmagnons = 2.6 x 107 eV" (p. 5)

**Internal evidence.** The text prints 2.6 x 10^7 eV (the exponent is positive on the rendered page). Calculation: Δf = 1.07 - 0.14 = 0.93 THz; ΔE = hΔf = 4.136e-15 eV s x 9.3e11 /s = 3.85e-3 eV. The printed value is larger by a factor of about 7e9. The quoted h = 4.3e-15 eV s is also 4 % high.

**Literature.** Mode frequencies from [C-003] agree with Fig. 2(b).

**Alternatives.** A typographical slip could account for the exponent but not for the mantissa: 3.9 does not become 2.6.

**Standard practice.** Recomputable numbers (P-7).

**Strongest reading.** The zero-field splitting is about 4 meV. The statement that a finite magnon energy exists at zero field (Fig. 2(b); p. 11) holds with that value, so correcting the number is enough; the abstract's energy comparison is judged under E-01 and E-03.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 2(b); C-003
- **Would settle it:** Restate the value with units and the frequencies used.
- **Summary:** The paper's own Fig. 2(b) gives about 3.8 meV, not 2.6e7 eV.

### B-05: THz generation via magneto-optical interactions

**Claim (verbatim).** "NiO has been demonstrated to generate terahertz-frequency radiation in spin-torque nano-oscillators via magneto-optical interactions [44]" (p. 2)

**Internal evidence.** None.

**Literature.** Cheng, Xiao and Brataas calculate current-driven oscillations of insulating antiferromagnets in a spin Hall geometry [C-002].

**Alternatives.** None.

**Standard practice.** State theory as theory.

**Strongest reading.** NiO spin Hall nano-oscillators have been proposed theoretically.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Reword as a theoretical proposal driven by spin Hall torque.
- **Summary:** Ref. [44] is a theoretical spin Hall oscillator proposal with no magneto-optical mechanism and no demonstration.

### B-06: Surface spin current from NiO magnons

**Claim (verbatim).** "the spin current due to the optical pump present at the outer surface of the NiO layer originates predominantly from magnons generated within the well-textured NiO itself" (p. 5)

**Internal evidence.** Only the exponential estimate (B-03). No inverse spin Hall voltage or other spin-current detector is used.

**Literature.** None supports an optically pumped NiO spin current in this geometry.

**Alternatives.** There may be no net spin current at all; Raman scattering creates excitations locally and needs none.

**Standard practice.** A spin-current claim needs a detector (P-2).

**Strongest reading.** Any NiO excitation probed at the surface is generated in NiO.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; no spin-current measurement in Figs. 1-4
- **Would settle it:** A direct spin-current measurement, or remove the spin-current language.
- **Summary:** No spin current is detected anywhere; excluding one source does not show another exists.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04, B-06
- Registry changes made in this phase: none
