# Group C

### C-01: finite MIM-Im at insulating fillings

**Claim (verbatim).** "MIM-Im stays above the substrate level [upper left inset of Fig. 3(a)] while MIM-Re drops to the noise floor" (II, p. 6)

**Internal evidence.** Fig. 3a inset: about 0.04 V above substrate at ν=±2 (noise bar about ±0.02 V), 0.07 V at 0, 0.11 V at ±1. Fig. 5 line cuts independently show bulk about 0.05 V above substrate at ν=2; Fig. S6 shows it at ten fields.

**Literature.** No outside source needed.

**Alternatives.** Offset between the graphene region and the off-flake reference; this affects the interpretation (C-02), not the observed difference.

**Standard practice.** Repeated scans give adequate support.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 5, Fig. S6
- **Summary:** The offset appears in bulk sweeps and in independent line cuts.

### C-02: sheet polarizability at ν=2

**Claim (verbatim).** "In the fully incompressible 𝜈 = 2 state, MIM detects a finite sheet polarizability from virtual mixing of Landau levels" (Abstract)

**Internal evidence.** ΔMIM-Im ≈ 4 ± 1.5 % of the metallic contrast (Fig. 3a), about 2.7 bars from zero; converted by FEA to 33–36 ± 15 nm. Fig. S6 adds a field trend.

**Literature.** Finite dielectric response of an incompressible graphene level is expected [C-001; C-007].

**Alternatives.** The "substrate" reference is the region without graphene; the paper does not show that it differs from the measured region only by the graphene sheet (gate coverage, topography). FEA assumes identical background and assigns the whole difference to in-plane α of graphene, which includes σ-band and any residual-carrier contributions. No measurement separates these (no second reference, no B = 0 or thickness control) (P-4, P-5).

**Standard practice.** A reference in which the Landau-level term is absent or scaled would be expected; Fig. S6 is the nearest, and its bars also allow a constant (C-04).

**Strongest reading.** The ν=2 bulk gives a small reactive signal above the bare-substrate level, of a size compatible with a polarizable insulating sheet.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. S6, S6
- **Would settle it:** Measure the offset against B on the same pixels with field-independent references, with error bars small enough to separate B^-1/2 from constant.
- **Summary:** A small excess reactive signal is shown; its assignment to Landau-level mixing is not isolated.

### C-03: agreement with quantum metric

**Claim (verbatim).** "with a magnitude consistent with the quantum metric value" (Abstract; II, p. 6)

**Internal evidence.** The main text compares 36 nm with 39 nm, the 0→1 term alone, evaluated with the paper’s own Δ±2 ≈ 150 meV, called "independently measured" though it comes from the same MIM data (B-02). The SM gives 48.8 nm for all transitions and notes the data are "lower than the full theoretical estimate" (S6). With Δ = 108 meV (v_F = 1.05×10⁶ m/s [C-001]): α0→1/ε0 = e²/(πε0Δ) = 53 nm, total 1.247 × 53 = 66 nm, against 33–36 ± 15 nm, about two bars.

**Literature.** The relation α = e²g/Δ for a single transition matches Ref. 45 [C-007]. The bound g ≥ |C|/2π applies to the full metric; α weights each transition by 1/Δ_a, so a measured α and lowest gap give only a lower bound on g.

**Alternatives.** Agreement at the 39 nm level follows from the choice of gap and of one transition.

**Standard practice.** Comparison should be with the full prediction and an independent gap, with calibration uncertainty included (P-9).

**Authors’ best reply.** 36 ± 15 nm lies within one bar of both 39 nm and 48.8 nm, and S6 states that the data fall below the full estimate. The abstract and p. 2 carry no such qualification, and the gap used is not independent.

**Strongest reading.** Theory and measurement agree in order of magnitude (tens of nm).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: p. 6, S6; C-001; C-007
- **Would settle it:** Compare with the all-transition value using an independent gap, after propagating calibration and tip-geometry uncertainty.
- **Summary:** Order of magnitude agrees; the quoted match uses one transition and a gap that is not independent.

### C-04: field dependence

**Claim (verbatim).** "the bulk polarizability extracted from the 𝜈 = 2 profiles at 𝐵 = 3.5–8 T increases with decreasing 𝐵, in agreement with 𝛼2D = 𝑒 2 ⁄(𝜋ℏ𝜔𝐵 ) ∝ 𝐵 −1/2" (III, p. 9)

**Internal evidence.** Fig. S6b: 56 nm (3.5 T) falling to 34 nm (8 T), trend visible in ten points; bars ±12–17 nm, so a constant near 45 nm also passes through all of them. The theory line is the 0→1 term normalized to the 8 T gap of B-02.

**Literature.** B^-1/2 follows from Dirac Landau-level spacing [C-007 for α ∝ metric/gap].

**Alternatives.** Drift of offset or gain between field settings would also give a smooth trend.

**Standard practice.** A fitted exponent with uncertainty would be expected.

**Strongest reading.** The extracted value tends to decrease with field, compatibly with B^-1/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Would settle it:** Fit the exponent, with scatter from repeated scans.
- **Summary:** Trend is compatible with B^-1/2 but the error bars do not exclude no dependence.

### C-05: ν=0, ±1 enhancement

**Claim (verbatim).** "The enhanced polarizability therefore points to additional low-energy channels associated with the interaction-driven order, such as collective modes of the QH ferromagnet." (II, p. 7)

**Internal evidence.** ν=0: 61 ± 17 nm; ν=±1: 106–114 ± 20 nm. The Fig. 3a inset shows the ±1 minima as sharp dips, not flat plateaus, and they are the narrowest windows (0.03–0.04 V).

**Literature.** No source or calculation gives a density-coupled mode of this size; none is cited.

**Alternatives.** Incomplete gapping (residual c_q and σ just below the MIM-Re noise, or inside the tip footprint and V_G resolution) raises MIM-Im most where the gap is weakest, which is the observed ordering. The paper’s own detection limits allow it (S3.3: c_q up to 0.019 µF/cm²).

**Standard practice.** Temperature or field dependence, or a quantitative mode calculation, would be needed (P-5).

**Severity.** A hedged explanation ("such as") that is not among the four findings of p. 2 or in the Conclusion (p. 12); a caveat leaves those standing.

**Strongest reading.** These states give a larger reactive signal than ν=±2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset, S3.3
- **Would settle it:** Temperature and field dependence of the ν=±1 offset down to a flat, width-independent floor.
- **Summary:** Residual compressibility explains the ordering; no evidence selects collective modes.

### C-06: first spatially resolved measurement

**Claim (verbatim).** "this is the first spatially resolved quantitative measurement of the in-plane polarizability of an incompressible QH state" (II, p. 6)

**Internal evidence.** Asserted ("To our knowledge").

**Literature.** One web search in this run turned up no earlier scanning measurement; it was not exhaustive.

**Alternatives.** Not applicable.

**Standard practice.** Novelty cannot be proven by search.

**Strongest reading.** A spatially resolved observation of an excess signal is new as far as this run found; its quantitative standing is limited by C-02 and C-03 (±40 % bars).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3a
- **Would settle it:** Tighter, independently calibrated α2D.
- **Summary:** Spatial resolution is shown; "quantitative" is limited by C-02 and C-03.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
