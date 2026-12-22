# Phase 3: Group B, Calibration to penetration depth

### B-01: Conventional normalization fails

**Claim (verbatim).** "In the ultrathin limit, the conventional normalization of the measured susceptibility, χ(T → 0) = −1, fails by tens of percent." (Abstract)

**Internal evidence.** I solved the thin-disc London problem independently (N = 140 rings). For a = 2.55 mm, d = 10 nm it gives χ/χ0 = −0.982, −0.898, −0.700, −0.561 at λ = 0.19, 0.53, 1.14, 1.595 µm, matching Fig. 2 and Table II. So the 30% deficit follows if λ(0) = 1.14 µm. At λ(0) = 0.522 µm the same calculation gives −0.90 (d = 10 nm) or −0.95 (d = 25 nm), a 5–10% deficit.

**Literature.** Ref. [30] (C-001) reports λ(0) = 522 ± 22 nm at one location of a stoichiometric FeTe film.

**Alternatives.** A large deficit could be real if the interfacial condensate is much more dilute than in [30]; no measurement of the absolute χ of these films decides it.

**Standard practice.** The absolute screening of each film should be measured against a reference (P-22, P-23). Items P-16, P-23.

**Strongest reading.** In a film with Λ/a near 0.05 or larger, perfect screening is not reached and assuming −1 would be wrong. The mismatch is tens of percent only if λ(0) is about 1 µm or more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Table I, Sec. VII B; C-001
- **Would settle it:** An absolute calibration of Δf for this coil (a thick superconducting film of identical outline) and an independent λ(0) on the same films.
- **Summary:** The thin-disc deficit is correct, but its size for these films rests on an assumed λ(0), d and radius.

### B-02: Calibration and inversion to λ(T)

**Claim (verbatim).** "We establish the appropriate calibration and invert χ(T ) to determine the London penetration depth λ(T )." (Abstract)

**Internal evidence.** The calibration is fixed by choosing χ(0) = χ_disc(λ0) with λ0 from a Drude estimate: every curve in Fig. 3a ends at −0.7 by construction. So absolute λ(T) is conditional on λ0. Three further inputs are undocumented. (1) a = 2.55 mm is not derived from the 3×4 mm piece; the area-equivalent radius is 1.95 mm, which gives −0.648 instead of −0.700 at 1.14 µm. (2) No empty-substrate or holder background is described, although SrTiO3 and magnetic overlayers are present. (3) The total Δf in Fig. 1 ranges from 8.6 to 105 kHz, a factor of 12, for pieces of one stated size under one normalization; the paper does not discuss this.

**Literature.** The thin-disc treatment and its inversion are established (cited [73], [78]).

**Alternatives.** Unequal superconducting area, partial coverage or a background would each change the mapping from Δf to χ; the Δf spread suggests at least one differs between samples (hypothesis).

**Standard practice.** Tunnel-diode work normally fixes the frequency-to-susceptibility factor from geometry or a reference response (P-22). Items P-4, P-5, P-8, P-22, P-23.

**Strongest reading.** Given an assumed λ0, a and d, Δf(T) can be mapped to a λ(T) shape for a homogeneous disc with no background.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 1, Fig. 3a, Sec. VII B
- **Would settle it:** Publish for each sample the outline, total Δf, background run and conversion factor, and show that total Δf agrees with the disc model.
- **Summary:** The inversion is sound, but its absolute scale is an input, not a measurement, and background and geometry are not shown.

### B-03: Numerics agree with Brandt

**Check.** My solver reproduces the Fig. 2 arrows (−0.98, −0.89, −0.70) and Table II values to about 0.002. The 0.1% comparison with Brandt's expansion itself was not repeated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Table II
- **Summary:** An independent solution reproduces the plotted and tabulated values.

### B-04: Thickness uncertainty is immaterial

**Claim (verbatim).** "the thickness uncertainty therefore does not propagate into the conclusions at all." (Sec. III)

**Internal evidence.** At fixed χ(0), λ scales as √d and normalized quantities are unchanged. With λ0 taken from Drude as the input, d = 6 nm changes χ(0) from −0.70 to −0.60 (equivalent to λ = 1.47 µm at d = 10 nm, not 0.88 µm). The BKT bound also scales with √d, as Sec. V says. The Fig. 1 legends give 35–60 UC of FeTe (about 22–38 nm), so larger d is not excluded by what is shown.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** None beyond what is discussed above.

**Standard practice.** Items P-4, P-10.

**Strongest reading.** Exponent values at a chosen χ(0) do not depend on d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Sec. V
- **Would settle it:** A measured superconducting thickness for these films.
- **Summary:** True for exponents at fixed χ(0); not for the normalization constant or the phase-stiffness bound.

### B-05: Drude value bounds λ(0) from below

**Claim (verbatim).** "so the Drude–London value is an upper bound of carrier concentration, hence a lower bound of λ(0)" (Sec. III)

**Internal evidence.** Table I uses m* = 46 and n = 1e21 cm^-3. λ ∝ √(m*/n), so fewer carriers raise λ only if m* is right.

**Literature.** [30] (C-001) measures λ(0) = 522 ± 22 nm in a stoichiometric FeTe film (Tc about 12 K) and uses m* ≈ 10 for its density estimate. The arXiv version of [56] (C-006) reports 29–53 electron masses for the d_xy band, whose weight it says is heavily suppressed in FeTe, and 4–6 for d_yz; a mass average relevant to the condensate is not given.

**Alternatives.** The authors can reply that the interfacial layer is depleted (Sec. III), and that [30] reports one location, with nearly twofold stiffness variation (about 1.4 in λ) elsewhere. Neither shows λ0 ≥ 1.14 µm, and the paper's own Sec. V derives 0.90 µm for a Bi2Te3/FeTe film, below that bound.

**Standard practice.** Items P-14, P-23.

**Strongest reading.** λ0 = 1.14 µm is one possible input. It is not shown to be a lower bound.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001, C-006
- **Would settle it:** Measure λ(0) on these heterostructures (for example scanning SQUID or two-coil on companion pieces).
- **Summary:** The bound assumes a heavy mass of 46 and is not compared with the much smaller λ(0) measured in FeTe in Ref. [30].

### B-06: Conclusions unchanged across χ(0) range

**Claim (verbatim).** "and found that the conclusions are unchanged." (Sec. III)

**Internal evidence.** From χ(0) = −0.98 to −0.45 the exponents shift by up to about 0.5 (10TL #2: 1.5 to 2.0). Eq. (1) then changes t* by more than an order of magnitude. Fig. 6 uses χ(0) = −0.1 to −0.4 for four samples, outside the scanned range.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** None beyond what is discussed above.

**Standard practice.** Items P-10.

**Strongest reading.** The statement that n lies between about 1 and 2 survives the scan.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. 6
- **Would settle it:** Show ρs comparisons and t* across the same range.
- **Summary:** Exponents stay near 1–2, but derived disorder numbers and the Fig. 6 fits are not invariant, and Fig. 6 goes outside the range.

### B-07: Pearl length versus λ

**Claim (verbatim).** "which for our films exceeds λ by three orders of magnitude." (Sec. III)

**Internal evidence.** λ/d = 1.14 µm / 10 nm = 114. The same paragraph says λ/d ∼ 10^2. The paper also writes both Λ = λ²/d and Λ = 2λ²/d; its numbers use λ²/d.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** None beyond what is discussed above.

**Standard practice.** Items P-16.

**Strongest reading.** Λ exceeds λ by about two orders at low temperature; only near Tc, where λ is tens of µm, is the wording right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Correct the wording and the definition.
- **Summary:** The ratio Λ/λ = λ/d is about 114, two orders of magnitude.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
