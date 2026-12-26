# Group F scrutiny

### F-01: Cusp and 2D Tinkham fit

**Claim (verbatim).** "A cusp-like angular dependence of the critical field, well described by the two-dimensional Tinkham model" (Abstract; Sec. 2.5, Fig. 7a,b)

**Internal evidence.** Fig. 7b shows a peak from 2.9 T (0°) to 3.8 T (90°) that the red curve follows; the plotted 3D curve does not. Evaluating Eq. (20) with 2.9 and 3.8 T gives 3.03 T at 60° and 3.44 T at 80°, matching. But the anisotropy is only 1.31: in the thin-film form Hc∥ = √12 Φ0/(2πξd) (textbook), ξ(2 K) = 10.7 nm and d ≈ 28 nm ≈ 2.6 ξ, outside the d < ξ regime in which 2D behaviour is defined [C-004]. Fig. 7a lists angles 0–50 in tens, 60, 65, 70, 73, 85, 90°; Fig. 7b has 75, 80, 88, 95, 100 and 120°, for which no curves are shown, and none at 65 or 73. The onset threshold behind the ±0.05 T bars is not stated, and onsets on the merging tails of Fig. 7a are hard to locate to that precision.

**Literature.** A cusp with a Tinkham fit also arises from surface superconductivity [C-005] and from any thin superconducting sheet or platelet, including a film of another phase.

**Alternatives.** A thin Pb–Bi film or platelet on a crystal face would give the same angular form.

**Standard practice.** Show all curves and the criterion; check consistency of d with ξ (P-9).

**Strongest reading.** The plotted onset fields peak sharply at θ = 90° and follow the Tinkham form; this does not identify where or what the superconductor is.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b; C-004
- **Would settle it:** Release R(H) for every fitted angle with the onset rule.
- **Summary:** The fit matches the points, but the data behind several are not shown and the implied thickness is not in the 2D limit.

### F-02: Strongly nonlinear I–V above 4.1 K

**Claim (verbatim).** "Above 4.1 K, where only the surface superconducting state remains, the I–V curves become strongly nonlinear" (Sec. 2.5, p.25; Fig. 7c; abstract)

**Internal evidence.** In Fig. 7c the curves at 7.91–8.30 K are close to straight lines through the origin. Read from the pixels: V(10 mA) and V(48 mA) are 27 and 183 μV at 7.91 K (V ∝ I^1.23), and 37 and 199 μV at 8.30 K (I^1.07); at 4.10 K 22 and 128 μV (I^1.11). A Phase 7 re-reading agrees (1.07–1.21 over 8–50 mA); the local slope at 7.91 K reaches about 1.5 above 35 mA. The clearly nonlinear curves (zero-voltage plateau, critical current) are those at 3.76–3.97 K, below bulk Tc.

**Literature.** 2D superconductivity is evidenced by a jump of the power-law exponent at the BKT temperature (to V ∝ I³) [C-004].

**Alternatives.** Mild upward curvature can be self-heating at up to 50 mA or a current-suppressed partial transition.

**Standard practice.** Log–log V(I) with exponents against T (P-8).

**Strongest reading.** The curves at 7.91–8.30 K are mildly nonlinear (average exponent about 1.2 or less), not strongly. That narrower form, and the abstract's "nonlinear current–voltage characteristics", stands, although it does not carry the two-dimensionality argument.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7c against Sec. 2.5, p.25; C-004
- **Would settle it:** Low-current log–log V(I) between 4.1 and 8.3 K.
- **Summary:** The curves above 4.1 K are only mildly nonlinear, not strongly.

### F-03: BKT transition at 8.1 K

**Claim (verbatim).** "the high-temperature superconducting transition is well described by the Halperin–Nelson model, yielding TBKT = 8.1 K" (Sec. 2.5, p.25; Fig. 7d; abstract)

**Internal evidence.** BKT unbinding means the linear resistance vanishes at TBKT, below the mean-field onset [C-004]. At 8.1 K Fig. 2a shows ρbb ≈ 20 μΩcm, about three quarters of the normal value, and it stays ≥15 μΩcm down to 4 K. Zero resistance is reached only with the bulk transition. In Fig. 7d the "linear fit" is a near-vertical line through the few points of the sharp rise at about 8.2–8.5 K, above a region (4–8 K) that does not go to zero monotonically; no fit range or b is given. The V(I) exponent near 8 K is ≈1.1–1.2, not 3.

A surface sheet in parallel with a normal bulk would still short the voltage contacts once its resistance vanished, so shunting by the bulk does not explain the finite value unless the superconducting regions are disconnected, and then the measured R(T) cannot yield TBKT.

**Literature.** Halperin–Nelson scaling describes the disappearance of ohmic resistance [C-004].

**Alternatives.** The minimum of (d ln R/dT)^(-2/3) near 8 K marks only the steepest part of the 8 K resistive step.

**Standard practice.** R → 0, exponent jump and a stated fit window (P-8).

**Strongest reading.** No BKT transition is shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 7c, 7d; C-004
- **Would settle it:** Show R(T) and V(I) exponent reaching the BKT criteria.
- **Summary:** Resistance at the claimed TBKT is about 75% of normal.

### F-04: Low-dimensional character established

**Claim (verbatim).** "establishes the low-dimensional character of this superconducting state" (Abstract; conclusion)

**Internal evidence.** Its three supports are the angular fit (F-01: partial), I–V (F-02: not as stated) and BKT (F-03: not shown). The ρcc contrast used in the text is unreliable (B-05).

**Literature.** See F-01 to F-03.

The angular cusp is a recognised 2D diagnostic [C-004], but it also occurs with surface superconductivity below the bulk Tc [C-005], and here the implied thickness exceeds ξ (F-01).

**Alternatives.** Thin foreign-phase platelets, filaments or interfaces give anisotropy without an intrinsic 2D state of NiBi3.

**Standard practice.** Thickness-dependent or surface-removal study (P-9, P-10).

**Strongest reading.** The angular data are suggestive of a flat, anisotropic superconducting region.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-03
- **Basis:** paper: Figs. 2b, 7; C-004
- **Would settle it:** Exponent jump with R → 0, or a thickness/surface study.
- **Summary:** BKT is not shown, the I–V nonlinearity is mild, and the angular fit is not decisive.

### F-05: Surface superconducting state

**Claim (verbatim).** "we demonstrate that Pb substitution in the conventional superconductor NiBi3 induces a high-temperature surface superconducting state" (Sec. 3, p.25; abstract)

**Internal evidence.** No measurement locates the superconductor: no etching, polishing, thickness series, contact-face comparison or local probe. Magnetization shows only that it is not bulk (C-03). The 8 K step ends in a finite plateau, as for a series segment or non-percolating patches; a continuous surface sheet between the voltage contacts would short them to zero resistance below its transition.

**Literature.** Pb–Bi alloys superconduct at 8.5–9 K [C-001, C-002], with Hc2(0) reported near 1.9–3.9 T. The growth uses a Bi–Pb flux removed only by centrifugation (p.26), and the paper notes residual flux on the crystals (p.5).

**Alternatives.** Residual Pb–Bi flux, a film or inclusions on or in the crystal. The paper raises Pb–Bi chemistry only as a possible role in Pb-substituted NiBi3 (p.8) and XRD (p.5) does not exclude a percent-level phase. Other options: interfaces, filaments, strain.

**Standard practice.** Etch or polish and re-measure; map Pb; compare with a Bi–Pb flux blank (P-3, P-10, P-11).

**Strongest reading.** Crystals grown from Pb-containing flux have a non-bulk superconducting component with onset near 8 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Secs. 2.2-2.5, p.26; C-001; C-002
- **Would settle it:** Surface removal plus elemental mapping: the step should survive if it belongs to substituted NiBi3.
- **Summary:** Neither surface location nor the flux alternative is tested.

### F-06: Pb substitution stabilizes the enhanced state in NiBi3

**Claim (verbatim).** "These results demonstrate that Pb substitution can stabilize an anomalously enhanced low-dimensional superconducting state in NiBi3" (Abstract, last sentence)

**Internal evidence.** The parent lacks the 8 K step and Pb-grown crystals show it. That ties the feature to Pb in the growth, not to Pb on lattice sites.

**Literature.** Pb–Bi phases account for 8–9 K onsets [C-001, C-002].

**Alternatives.** Flux-derived Pb–Bi phase (F-05).

**Standard practice.** A composition series and flux controls (P-11).

**Strongest reading.** Adding Pb to the growth produces crystals with a non-bulk resistive transition near 8 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; p.26; C-001
- **Would settle it:** An x series with surfaces cleaned, tracking onset and volume.
- **Summary:** Association with Pb is shown; substitution-induced origin is not.

### F-07: Pb–Bi chemistry reaches this temperature range

**Check.** Karn et al. report onset near 9 K for a Pb7Bi3-majority alloy [C-001] and Gutowska et al. Tc = 8.5–8.6 K for Pb0.64Bi0.36 [C-002]. The statement as written is correct; it also supports the alternative of F-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001, C-002
- **Summary:** Cited Pb–Bi transition temperatures are as stated.

### F-08: Coexistence "in Bi2212" cited to [31]

**Claim (verbatim).** "A similar coexistence of surface- and bulk-related superconducting behavior has been reported in optimally doped Bi2 Sr2 CaCu2 O8+δ" (Sec. 2.3, p.13)

**Internal evidence.** Reference [31] is cited on p.8 for transport in layered superconductors in general, and on p.13 for this Bi2212 statement.

**Literature.** Reference [31] (Li et al. 2007) is a study of stripe-ordered La1.875Ba0.125CuO4 [C-007], not Bi2Sr2CaCu2O8+δ. The Bi2212 pressure study is [30] [C-008].

**Alternatives.** A numbering slip.

**Standard practice.** Correct citation (P-6).

**Strongest reading.** Two-dimensional superconductivity has been reported in a cuprate, a different one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Cite the intended source.
- **Summary:** The cited paper studies a different compound.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 to F-05
- Registry changes made in this phase: none
