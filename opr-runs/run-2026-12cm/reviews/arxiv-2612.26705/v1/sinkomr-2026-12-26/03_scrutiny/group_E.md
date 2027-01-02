# Group E: Calculations and diffusion

### E-01: classical barrier

**Check.** Fig. 8 shows a CI-NEB profile with its maximum at 0.62 eV between equivalent sites. No supercell-size or k-point convergence or charged-cell correction is reported; a barrier between equivalent positions is only weakly sensitive to the last.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The calculated profile gives 0.62 eV; convergence is not documented.

### E-02: zero-point-corrected barriers

**Check.** From Table I: ΔZPE(H) = ½[(1606+1350) − (3202+1190+909)] = −1172.5 cm−1 = −0.145 eV; ΔZPE(D) = ½[(1149+983) − (2332+864+687)] = −875.5 cm−1 = −0.109 eV. Barriers 0.47 and 0.51 eV follow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Table I.

### E-03: 2332 cm−1 agrees with D2

**Claim (verbatim).** "The calculated O–D stretching frequency of 2332 cm−1 agrees well with the experimentally observed D2 feature near 2300 cm−1" (p. 8)

**Internal evidence.** The values differ by 32 cm−1. The same value differs by 4 cm−1 from the 2336 line, by 27 from 2359 and by 56 from 2388. The H counterpart, 3202 cm−1, coincides with H1 (3199), which the paper assigns to a different centre.

**Literature.** The calculation is harmonic PBE. O–H anharmonicity is large: the paper's own measured isotope ratios are 2.5–3 % below harmonic (C-02). Agreement within a few per cent is therefore expected for any of the lines (unverified judgement on the accuracy of PBE stretch frequencies; P-13).

**Alternatives.** Not applicable.

**Reply from the paper.** The two "key arguments" for the assignment on p. 7 are annealing and frequency ordering, not this value, and p. 8 asks for further theory and experiment. The sentence needs the caveat that the agreement does not select D2; the weakness of the assignment itself is rated at D-09.

**Strongest reading.** The calculated Di frequency lies in the observed O–D range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2, p. 8
- **Would settle it:** Anharmonic frequencies for Di and for candidate complexes.
- **Summary:** 2332 is closer to the 2336 line than to D2 and cannot select D2.

### E-04: diffusion distances

**Check.** With d = c/2 = 1.45 Å, D = d²/(2τ) and ℓ = √(2Dt): 5.1 and 2.1 µm in 1 h at 300 K, 142 and 76 µm at 473 K; all reproduce. These are one-dimensional, along c, with a bending frequency as prefactor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The estimates reproduce from the stated barriers and prefactors.

### E-05: H migrates at room temperature, D needs more

**Claim (verbatim).** "The calculations, however, qualitatively support the conclusions that H migrates efficiently at room temperature while D needs slightly elevated temperatures" (p. 8)

**Internal evidence.** The same page gives, at 300 K, hop times of 2.9 µs (H) and 17.9 µs (D): about 3×10^5 and 6×10^4 hops per second. The rate ratio is 6, the diffusion-length ratio 2.5. D needs no elevated temperature on these numbers.

**Literature.** In TiO2, measured barriers are 0.53 eV (H) and 0.58 eV (D) [C-007], and both Hi and Di are observed (abstract of [C-007]; [C-014]) (P-12).

**Strongest reading.** Both isotopes are mobile at room temperature, H about six times faster.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; C-007
- **Would settle it:** Measured decay rates of D2 at several temperatures.
- **Summary:** The paper's own numbers make D mobile at room temperature too.

### E-06: trapping rather than out-diffusion

**Check.** Consistent with the estimated micrometre-scale lengths against 0.5 mm plates; worded as "likely". It contradicts the out-diffusion statement on p. 4 (D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the paper's diffusion lengths, as a hedged reading.

### E-07: isotope effect explains the missing Hi

**Claim (verbatim).** "The absence of its hydrogen counterpart, Hi, is explained by an isotope effect on the migration barrier, driving rapid room-temperature out-diffusion or trapping of the defect." (Abstract)

**Internal evidence.** The calculated barriers differ by 0.04 eV, which gives H six times the hop rate of D. If both are trapped at the same traps after the same delay, first-order capture gives f(H) = f(D)^6: f(D) = 0.8 leaves f(H) = 0.25; f(D) = 0.5 leaves 0.013; f(D) = 0.3 leaves 6×10^−4. So an absent H line with a surviving D2 is possible only inside a time window that depends on the delay between quench and measurement, which is not given (P-14). With the calculated hop times and trap densities near 10^17–10^18 cm−3, both would be captured within about a second (a rough estimate that depends on assumed trap densities and capture radius; donors in SnO2 reported stable at room temperature for weeks [C-006] warn that real capture can be much slower). The verdict rests on the f(H) = f(D)^6 relation and the missing delay, not on this estimate.

**Literature.** TiO2 has a similar measured isotope difference (0.05 eV) and both isotopes are seen [C-007]. SnO2 Hi is seen with a barrier near 0.57 eV [C-004], above GeO2's corrected 0.47 eV, so a lower GeO2 barrier could matter for both isotopes, not specifically for H.

**Alternatives.** A broadened O–H partner (C-05); D2 being a complex whose H form is less bound (zero-point effect on binding); different trap occupation in H2 and D2 runs, although the H2:D2 run argues against a simple sample difference.

**Standard practice.** A kinetic explanation is normally tested by measuring decay rates or by measuring the H line after a short delay or low-temperature introduction (P-12, P-14).

**Strongest reading.** H hops about six times faster than D in the model, which could contribute to losing the H line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, p. 8; C-007; C-006
- **Would settle it:** D2 (and any 3070 cm−1 line) measured against delay and storage temperature after quench.
- **Summary:** A factor of six in hop rate does not by itself explain a total absence.

### E-08: barrier comparison

**Check.** Reference 38's abstract quotes about 0.57 eV for SnO2 [C-004], the paper 0.59; reference 45 gives measured 0.53 eV for TiO2 [C-007]. "Comparable" and "slightly larger" hold for the classical 0.62 eV. The comparison does not say whether zero-point corrections are matched.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited barriers are close to those quoted.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
