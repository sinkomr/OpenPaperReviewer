# Phase 3: Group A, Samples, structure, normal state

### A-01: epitaxy

**Check.** θ-2θ scans show only (200) film and substrate reflections; φ scans of (220) show four peaks spaced by 90° (two films shown, three said to be alike). That is the usual demonstration of in-plane registry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Single out-of-plane orientation and fourfold φ scans establish epitaxy.

### A-02: composition

**Claim (verbatim).** "the atomic ratio of nitrogen to zirconium (x) in the ZrNx films increases from ∼1.21 to ∼1.50 as the nitrogen partial pressure is enhanced from 5.0% to 20.0%." (III.A, p.2-3, Table I)

**Internal evidence.** Values are given to 0.01 with no uncertainty, standard or method of quantification. The ordering with nitrogen partial pressure and with resistivity is consistent.

**Literature.** The preprint of Ref. [28] [C-007] places a strongly insulating state at x ≈ 1.33 and above, and estimates conduction electrons per Zr as about 4 − 3x for N-rich films. Here films at x = 1.35-1.50 are superconducting and only weakly insulating. This points to a different absolute composition scale (or different defect chemistry, e.g. Zr vacancies).

**Alternatives.** EDS quantification of N next to Zr in a film on MgO carries systematic error; nothing in the paper bounds it.

**Strongest reading.** x rises with N2 pressure; the absolute values are nominal EDS readings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-007
- **Would settle it:** WDS or RBS/ERDA composition on the same films, with uncertainties.
- **Summary:** The trend holds; absolute x has no uncertainty or calibration and sits awkwardly with the cited phase diagram.

### A-03: lattice constant

**Check.** Recomputed with Bragg's law and λ = 1.5418 Å (Cu Kα average; the paper does not state λ): 2θ = 38.94° gives a = 4.626 Å and 39.15° gives 4.602 Å, matching the quoted range within rounding. Which film has which value is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: III.A
- **Summary:** Recomputation reproduces the range.

### A-04: rock salt to 1.50

**Check.** Only rock-salt (200)/(220) reflections are seen, for every film. The preprint of Ref. [28] reports the same structure up to x = 1.40 [C-007]. The statement is about the average lattice; local interstitials or vacancies are not probed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-007
- **Summary:** Diffraction shows a single rock-salt phase in all films.

### A-05: carrier concentration

**Claim (verbatim).** "we also give the values of carrier concentration n and the Ioffe-Regel parameter kFℓ" (III.A, p.3, Table I)

**Internal evidence.** No Hall data, field range or method is shown or described; the Methods mention only ρ(T, B). n = 1.41e23 cm^-3 at x = 1.21 is about 3.5 electrons per Zr site (4 Zr per cell of a ≈ 4.6 Å gives 4.1e22 cm^-3 Zr sites).

**Literature.** The preprint of Ref. [28] expects about 4 − 3x mobile electrons per Zr for N-rich films (printed there as "4 − 4/3x", which does not vanish at its stated x = 1.33) and its Hall data give about 1×10²² cm⁻³ at x = 1.23 [C-007], an order of magnitude below. Multiband compensation can inflate a single-band Hall number, but no data allow a check.

**Alternatives.** Thickness or geometry error; near-zero Hall voltage; two-carrier effects. None can be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-007
- **Would settle it:** Show ρxy(B) and state the extraction.
- **Summary:** n is reported without any Hall data or method and is large compared with prior work.

### A-06: kFl formula

**Claim (verbatim).** "kFℓ is calculated using the free-electron model [34] as kFℓ = (ℏ/e2)(3π2)1/3n−2/3ρ−1" (III.A, p.3)

**Internal evidence.** Units: (ℏ/e²) is in Ω, n^(-2/3) in m², 1/ρ in Ω^-1 m^-1, so the right side is a length: it is ℓ, not kFℓ. The free-electron result is kFℓ = (ℏ/e²)(3π²)^(2/3) n^(-1/3) ρ^-1. With the Table I n and ρ(10 K) read from Fig. 2, the correct formula reproduces the tabulated kFℓ (e.g. x = 1.50: 0.31), so only the printed expression is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: III.A formula (dimensional analysis); Table I
- **Would settle it:** Correct the statement to agree with the paper's own numbers.
- **Summary:** The printed expression gives the mean free path; the tabulated numbers follow the correct formula.

### A-07: kFl below 1

**Check.** Table I gives 0.63, 0.38 and 0.31: below 1, but by up to a factor of three. These rest on the unverified n of A-05 (kFℓ scales as n^(-1/3) at fixed ρ).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Correct the statement to agree with the paper's own numbers.
- **Summary:** Below 1 as tabulated, not 'slightly' for two films.

### A-08: n suppresses Tc

**Check.** n falls monotonically with x but Tc rises from x = 1.30 (3.68 K) to 1.35 (3.86 K), and disorder rises in step with x, so the two causes are not separated. Ref. [35] reports a doping-driven insulator-superconductor transition in single-layer FeSe [C-011], a different system from ZrNx; it makes the mechanism plausible but does not show it here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; III.A
- **Would settle it:** Correct the statement to agree with the paper's own numbers.
- **Summary:** A plausible contributor; not separated from disorder.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
