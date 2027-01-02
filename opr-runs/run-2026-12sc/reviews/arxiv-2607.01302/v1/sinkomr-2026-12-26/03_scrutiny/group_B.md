# Group B scrutiny

### B-01: Tc onset and zero

**Claim (verbatim).** "Sr-Cl intercalation reduces the critical temperature to Tc-onset = 1.54 K and Tc-zero = 0.88 K" (p.7; Fig. 2a)

**Internal evidence.** Fig. 2a (and S8a, S10a) give R/RN about 0.8 at 1.4 K. At zero field and 1.4 K, Fig. 2c gives about 0.38 and Figs. 2b and 3c about 0.18; the zero-field midpoint is about 1.2 K in Fig. 2a and 1.52 K in Fig. 3c (reading uncertainty about 0.05 K and 0.03 in R/RN). No explanation is given.

**Literature.** None needed.

**Alternatives.** Different crystals, currents, thermometry or contact pairs; none is stated.

**Standard practice.** P-7, P-10.

**Strongest reading.** One measurement (Fig. 2a) gives these values; the other figures, possibly other crystals or conditions, give different ones. No conclusion of the paper depends on the exact values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c, Fig. 3c, Fig. S10a
- **Would settle it:** Identify the crystal, contacts and current for every curve; report Tc for each.
- **Summary:** Fig. 2a gives these values, but Figs. 2b, 2c and 3c give very different zero-field resistance at the same temperatures.

### B-02: AA stacking rather than spacing drives superconductivity

**Claim (verbatim).** "implying that the AA stacking sequence, rather than the mere expansion of interlayer spacing, plays a dominant role in generating the superconductivity" (p.7)

**Internal evidence.** The comparison is one Ba sample with Nb:S = 1:1.73 against Sr with 1:2.25. The SM (p.28) says the Ba suppression "can likely be attributed to the higher concentration of S-site vacancies", which the main-text inference (p.7) ignores.

**Literature.** Ba0.75ClNbS2 with S close to 2.00 is reported as a bulk superconductor, Tc about 1 K, by susceptibility and resistivity [C-002]. That is comparable to the Sr compound. The preprint read does not state its stacking sequence, so it may not be the same polytype.

**Alternatives.** Vacancy disorder, doping differences.

**Standard practice.** P-4.

**Strongest reading.** The particular Ba crystals measured here superconduct less than the Sr crystals. The Conclusion does not use the comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p.28; C-002
- **Would settle it:** Compare Sr and Ba crystals of matched S content.
- **Summary:** One sulfur-deficient Ba sample cannot isolate stacking; the SM itself blames vacancies, and another Ba study reports superconductivity near 1 K.

### B-03: Linear resistivity as non-Fermi-liquid signature

**Claim (verbatim).** "exhibits an approximately linear relationship at high temperatures, a common signature of non-Fermi-liquid behavior" (SM p.28; S8a)

**Internal evidence.** Fig. S8a,b: linear above about 100 K, flat below about 50 K, the form of electron-phonon (Bloch-Grueneisen) transport.

**Literature.** Ref. [39], read as an abstract, proposes a marginal Fermi liquid for cuprate normal states [C-011]; the abstract does not say that high-temperature linearity alone is diagnostic.

**Alternatives.** Electron-phonon scattering: not excluded.

**Standard practice.** P-4.

**Strongest reading.** Metallic resistivity, linear at high temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8a,b
- **Would settle it:** Low-temperature power-law analysis in the normal state down to the lowest T with superconductivity suppressed.
- **Summary:** Linear resistivity at high temperature with saturation below 50 K is ordinary phonon scattering.

### B-04: Mobility 5.67e5 cm2/Vs

**Claim (verbatim).** "the extracted effective mobility at 0.2 K reaches a remarkably high value of μ = 5.67 × 10⁵ cm² V⁻¹ s⁻¹ for Sr0.75ClNbS2" (SM p.29; S8c)

**Internal evidence.** Fig. S8c ordinate is MR in percent. At B = 0.50 T, MR = 0.42 % = 0.0042. From MR = (mu B)^2: mu = sqrt(0.0042)/0.50 T = 0.13 m2/Vs = 1.3e3 cm2/Vs, about 440 times below the printed value. The same reading for Ba (about 0.72 % rise at 0.90 T) gives 9e2 against 8.78e5. Drude check: rho(2 K) = 0.028 mOhm cm; 0.5 holes per Nb (charge count) over area 9.72 A2 and c = 11.4 A gives n = 4.5e21 cm-3; mu = 1/(n e rho) = 50 cm2/Vs. Text (5.67e5) and figure (5.69e5) also differ. The fit also excludes the superconducting region, at 0.2 K.

**Literature.** Hall data on Ba0.75ClNbS2 give mu = 23 cm2/Vs and n = 2.5e21 cm-3 [C-002], consistent with the Drude estimate.

**Alternatives.** Unit error (percent or mT) in the fit. Multiband MR makes MR-derived mobility only indicative, but cannot bridge these factors.

**Standard practice.** P-8, P-9, P-14.

**Strongest reading.** The normal-state mobility is of order 10 to 1000 cm2/Vs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S8a,c; SM p.29; C-002
- **Would settle it:** Antisymmetrized Hall data giving n and mobility on the same crystal.
- **Summary:** The plotted magnetoresistance gives about 1.3e3, and the plotted resistivity about 50, cm2/Vs.

### B-05: Clean-limit superconductivity

**Claim (verbatim).** "clean-limit superconductivity indicative of high crystalline quality" (Abstract p.1; Conclusion p.14)

**Internal evidence.** The only support is B-04. From rho(2 K) = 0.028 mOhm cm and c = 11.4 A the sheet resistance per layer is 246 ohm. The 2D Drude relation G = (e2/h) * sum(kF l) over spin-degenerate pockets gives sum(kF l) = 105. With sum kF between 0.6 and 1.5 A-1 (Fig. 4 pocket radii about 0.3 to 0.4 A-1), l = 7 to 18 nm. The GL coherence length is 41 nm (paper) or 60 nm (recomputed, C-03), so l/xi is about 0.1 to 0.4.

**Literature.** The clean-limit superlattice usually cited reports l = 1.21 micrometres with quantum oscillations [C-005]; no oscillations are reported here. The Ba analogue has mu = 23 cm2/Vs [C-002].

**Alternatives.** A geometric-factor error in rho would have to exceed a factor of about 4 to 10 to restore l > xi.

**Standard practice.** P-14.

**Strongest reading.** A metallic superconductor with mean free path comparable to or below the coherence length.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S8a, p.9; C-002
- **Would settle it:** Mean free path from Hall and resistivity, or quantum oscillations, compared with the BCS coherence length.
- **Summary:** The mean free path implied by the paper own resistivity is about 10 nm, several times shorter than the coherence length.

### B-06: Bulk Ising superconductivity (caption)

**Claim (verbatim).** "providing strong evidence for bulk Ising superconductivity in Sr0.75ClNbS2" (Fig. 2g caption p.9)

**Internal evidence.** All superconducting data are four-wire resistance. The ~0.04 RN shoulder in R(T) and R(B) (Figs. 2b, 3c, S10c) indicates more than one transition.

**Literature.** For the Ba analogue, susceptibility with near-full shielding was used to show bulk superconductivity [C-002].

**Alternatives.** Filamentary or minority-phase paths: not excluded.

**Standard practice.** P-6.

**Strongest reading.** Zero resistance in the measured crystal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; SM pp.27-31
- **Would settle it:** Magnetic susceptibility (shielding fraction) or specific heat below Tc.
- **Summary:** Only resistance is measured; no thermodynamic evidence shows bulk superconductivity.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
