# Scrutiny, group B: Bulk measurements

### B-01: Ordering temperature

**Claim (verbatim).** "EuAgAs orders antiferromagnetically below 12 K, as evidenced by the susceptibility data" (Sec. II, p. 3)

**Check.** The χ peak at 12 K in both directions and the neutron onset at 11.8(3) K agree; specific-heat data elsewhere agree [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2e
- **Summary:** Susceptibility peak at 12 K and magnetic Bragg peaks below 11.8 K.


### B-02: Forced ferromagnetic state

**Claim (verbatim).** "A forced ferromagnetic state is achieved with a modest magnetic field (B) of 3 T at 1.8 K, as shown in Fig. 2 (b)" (Sec. II, p. 3)

**Check.** M(B) bends into saturation at about 2.1 T ([120]) and 3.1 T ([001]). The absolute moment scale is treated in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** M(B) saturates by about 3 T in both directions.


### B-03: Easy-plane anisotropy

**Claim (verbatim).** "which also shows an easy-plane magnetic anisotropy" (Sec. II, p. 3)

**Internal evidence.** Saturation fields differ by about 1.0 T. Moments in the plane are independently indicated by the (00l) magnetic peaks (C-03).

**Literature.** Demagnetizing factors depend on shape [C-011].

**Alternatives.** Shape. Calculation: Eu density 2 / 164.26 Å³ = 1.22×10²⁸ m⁻³; M = n × 7 µB = 7.9×10⁵ A/m; µ0M = 0.99 T. A thin c-normal plate (N ≈ 1 out of plane, ≈ 0 in plane) would show up to about 1 T difference with no crystalline anisotropy. The magnetometry crystal's dimensions are not given; for a 3 × 2 × 1 mm³ block the difference would be a few tenths of a tesla.

**Standard practice.** Report shape and correct for it (P-21).

**Strongest reading.** Moments prefer the plane (from neutrons); the size of the anisotropy from M(B) is undetermined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-011
- **Would settle it:** M(B) on a sample of measured shape (or a sphere or equal-aspect bar) with demagnetization corrected, on one absolute scale.
- **Summary:** The M(B) difference is about the size of the expected shape demagnetization of a plate.


### B-04: Absolute magnetization scale

**Claim (verbatim).** "(b) Field-dependent magnetization M (B) measured at T = 1.8 K for magnetic fields applied along [001] and [120]." (Fig. 2b caption and plotted values, p. 3)

**Internal evidence.** Read from Fig. 2b: 8.8 ± 0.1 µB/f.u. along [120] and 7.6 ± 0.1 along [001]. The structure has one Eu per formula unit, and the text takes Eu²⁺.

**Literature.** For Eu²⁺ (S = 7/2, L = 0, g ≈ 2) the saturation moment is gS µB = 7.0 µB and is the same in every direction. Kowalczyk et al. measure 6.65 and 6.75 µB on EuAgAs for the two directions [C-009]. Calculation: 8.8/7.0 = 1.26; 8.8/7.6 = 1.16.

**Alternatives.** Conduction-electron polarization can add a few tenths of µB, not 1.8 µB, and not 16% differently by direction. A mass or normalization error, different holder backgrounds (quartz and brass were used) or an extra magnetic phase would each do it. The paper rules none out. The Curie constants (10.02 and 9.56 against 7.88 cm³ K/mol for Eu²⁺) are high in the same sense.

**Strongest reading.** The shapes of the curves and the field scales stand; the absolute moment scale does not.

**Severity.** Minor: the text draws only the saturation field and the anisotropy from Fig. 2b (Sec. II, p. 3), and the moment direction and order come from neutrons (Sec. II, p. 4). Correcting the scale leaves those conclusions as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. S2; C-009
- **Would settle it:** Remeasure on crystals of known mass, with the holder signal subtracted and Bi flux excluded; compare both directions on one crystal.
- **Summary:** Saturation moments of 8.8 and 7.6 µB exceed or differ beyond what Eu2+ allows.


### B-05: Curie-Weiss parameters

**Claim (verbatim).** "yielding C = 10.02 cm3 K mol−1, µeff = 8.95 µB per formula unit, and θCW = −5.05 K." (Fig. S2 caption, p. 13)

**Internal evidence.** Calculation: with C = 10.02 and θ = −5.05, 1/χ(400 K) = 405/10.02 = 40 mol/cm³. Fig. S2b shows about 223. Fig. 2a gives χ(50 K) ≈ 0.21, so 1/χ ≈ 4.8, while Fig. S2b shows about 25 there. Panel c (about 230 at 400 K against 40.8) has the same factor. µeff = √(8C) = 8.95 is consistent with C, and is 13% above the Eu²⁺ value 7.94.

The [001] data are curved. From Fig. 2a, χ(30 K) ≈ 0.39 against 0.29 from the fit parameters, and the 30 and 50 K points suggest a positive θ of a few kelvin, as others report (θ = 8.7 K [C-002], 6.4 K [C-009]). The negative θ depends on the fit range, which is not given.

**Strongest reading.** The moments are of Eu²⁺ order; θ along [001] and the 1/χ axis are unreliable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; paper: Fig. 2a
- **Would settle it:** Replot 1/χ in the stated units, give the fit range, and refit on a corrected mass scale.
- **Summary:** The plotted 1/χ is about 5.5 times what the quoted constants and Fig. 2a give.


### B-06: Quantum oscillations

**Claim (verbatim).** "quantum oscillations, which can be readily accessed by analyzing Shubnikov–de Haas (SdH) and/or de Haas–van Alphen (dHvA) oscillations which we observe appearing at 8 T" (Sec. II, p. 5)

**Internal evidence.** Fig. S5b, enlarged, shows a smooth negative MR above 8 T with irregularities no larger than the line width; no background subtraction or Fourier analysis is shown.

**Alternatives.** Noise or contact drift.

**Strongest reading.** Weak oscillations may be present in the unplotted residual.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5b
- **Would settle it:** Background-subtracted MR against 1/B with its Fourier transform, reproduced on a field sweep up and down.
- **Summary:** No oscillation can be distinguished in the plotted magnetoresistance.


## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
