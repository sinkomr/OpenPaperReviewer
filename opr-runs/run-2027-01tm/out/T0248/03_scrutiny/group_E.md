# Group E: Hall and anomalous Hall effect

### E-01: sign change of R0

**Claim (verbatim).** "reveals a clear sign change from positive to negative near TSRT ≈ 100 K." (Sec. III E)

**Internal evidence.** The high-field slopes in Fig. 5a and R0 in Fig. 5b change sign between 90 and 100 K on the scale of ±0.1 to +0.9×10⁻¹⁰ Ω cm/Oe. The fit assumes the anomalous term is field independent. With ρA ∝ ρxx² (which the paper infers below TSRT), the H∥c magnetoresistance of Fig. 3c lowers ρA between 1 and 5 T. Reviewer's estimate from read values: this adds a slope of about −0.65×10⁻¹⁰ (range about −0.6 to −0.8) at 100 and 110 K and −0.06×10⁻¹⁰ at 90 K, against R0 = +0.12, +0.88 and −0.07. Removing this term alone would make R0 more positive at 100–110 K, so it does not by itself undo the sign change. The growth of M with field acts the other way, is not given, and could account for positive high-field slopes above TSRT (Fig. 5a curves still bend at 100 K and above). The value of R0 near and above 100 K is therefore not isolated (P-17). No uncertainties are given.

**Literature.** [29] reports R0 changing from positive to negative near TSR in flakes and back to positive below about 40–50 K, fitting M(H) explicitly [C-002]. Here R0 stays negative to 2 K, which the paper does not mention.

**Alternatives.** MR and M(H) in the anomalous term; two-band compensation.

**Standard practice.** Fit ρyx = R0H + Rs(ρxx(H))M(H).

**Strongest reading.** The apparent high-field Hall slope changes sign near 95–100 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 5a, 5b; C-002
- **Would settle it:** A refit using measured ρxx(H) and M(H) on the same crystal.
- **Summary:** The slope changes sign, but field-dependent anomalous-Hall terms, comparable with R0 near 100 K, are not removed.

### E-02: carrier-type crossover

**Claim (verbatim).** "The sign reversal of R0 therefore indicates a crossover of the dominant carriers from hole-like above TSRT to electron-like below TSRT." (Sec. III E)

**Internal evidence.** Rests on E-01 and a one-band reading. S is negative both above and below TSRT (Fig. 2a), and R0 near compensation does not give a dominant carrier.

**Literature.** [29] states the same reading for its flakes [C-002]; Section IV of the paper itself concedes a multiband redistribution could give the sign change.

**Alternatives.** Mobility-weighted multiband cancellation; E-01's systematic.

**Standard practice.** Two-band fit or independent carrier probe.

**Strongest reading.** The mobility-weighted balance may shift.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 5b; Sec. IV
- **Would settle it:** Two-band analysis after correcting E-01.
- **Summary:** A single-band reading of a multiband metal with negative thermopower throughout.

### E-03: carrier density anomaly

**Claim (verbatim).** "The extracted carrier density n(T) shows a pronounced anomaly around ∼ 100 K [Fig. 5(c)], which reflects a reconstruction of the Fermi surface associated with the SRT." (Sec. III E)

**Internal evidence.** n = 1/(eR0). R0 of 1×10⁻¹⁰ Ω cm/Oe is 1×10⁻⁸ m³/C, so at 250 K n = 6×10²⁰ cm⁻³, but Fig. 5c shows 0.2×10²⁰. The ratio is 29–31 at all ten temperatures, so Fig. 5c is wrong by a constant factor of about 30 (Fig. 5b agrees with the slopes in Fig. 5a). The spike at 100 K is 1/R0 where R0 is closest to zero, which a smooth two-band crossover also produces.

**Literature.** Not needed.

**Alternatives.** Compensation.

**Standard practice.** No single-band n near a sign change.

**Strongest reading.** R0 passes through zero near 95 K, and 1/R0 therefore changes sharply there. A constant factor does not remove that shape, so the anomaly is visible but does not show a Fermi-surface reconstruction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5b, 5c
- **Would settle it:** Recomputed n with units, and a two-band analysis.
- **Summary:** The spike is a 1/R0 divergence, and the plotted n disagrees with R0 by a factor of about 30.

### E-04: anomaly in ρA

**Check.** Fig. 5d peaks at 100 K (29 µΩ cm, against 27 at 90 K and 24.7 at 110 K). [19] also finds the maximum near 100 K, but as a broad turnover (23.5, then about 23 at 110–130 K) [C-001]; "sharp" is not reproduced there, and the two data sets differ by about 20 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A maximum at 100 K is plain in Fig. 5d.

### E-05: α ≈ 2 and Berry phase

**Claim (verbatim).** "yielding α ≃ 1.98 ± 0.11 between 2 and 100 K, which evidences a Berry-phase-driven AHE in F4GT" (Sec. III E)

**Internal evidence.** Six points support the slope. α = 2 is shared by intrinsic and side-jump mechanisms, as the preceding sentence says.

**Literature.** [19] argues side-jump is small and extracts an intrinsic 462 Ω⁻¹cm⁻¹ [C-001].

**Alternatives.** Side-jump.

**Standard practice.** P-6.

**Strongest reading.** Skew scattering is not dominant; intrinsic origin is likely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III E, Fig. 5e; C-001
- **Would settle it:** Separation of intrinsic and side-jump terms by varying disorder.
- **Summary:** α ≈ 2 alone does not separate intrinsic from side jump.

### E-06: breakdown of scaling means topology change

**Claim (verbatim).** "This deviation suggests that the AHE is no longer governed by a nearly temperature-independent Berry-curvature contribution associated with a fixed Fermi-surface geometry, but instead reflects a substantial reorganization of the electronic topology" (Sec. III E)

**Internal evidence.** Above 110 K ρxx changes only from about 0.278 to 0.292 mΩ cm while ρA falls from 24.7 to 19.7 µΩ cm towards TC. ρA = RsM and M falls on warming, so a power law in ρxx need not hold there, and σA is not divided by M (P-18). Reviewer's rough check with the c-axis M(H) at 5 T of [19] (a different crystal, read by eye): M falls by about 40 % from 100 to 250 K, close to the 42 % fall of σA, but by only a few per cent from 100 to 110 K, where σA falls by 20 %. Magnetization can account for much of the later decline, not for the step at 100–110 K, whose cause is not tested.

**Literature.** [19] restricts the fit to 2–100 K for this reason ("the magnetic transition comes into play") [C-001]; [29] notes Rs or σ must be scaled with M [C-002].

**Alternatives.** Falling M(T); side-jump and skew terms; [29] links the reduced conductivity near TSR in a thin flake to side jump from electron–magnon scattering [C-002].

**Standard practice.** Test SH = σA/M.

**Strongest reading.** The simple scaling does not extend above 100 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 5d, 5e; C-001
- **Would settle it:** σA/M(5 T) against T on the same crystal.
- **Summary:** The fall is not normalised by magnetization, and no test ties the remaining step to a change of topology.

### E-07: σA constant below TSRT

**Check.** ρA/ρxx² from Figs. 1c and 5d gives about 405 at 2 K and 398 Ω⁻¹cm⁻¹ at 100 K, matching Fig. 5f (400–440). [19] reports about 490 at 2 K [C-001]; the 20 % difference is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputation agrees.

### E-08: drop in σA above TSRT

**Check.** Recomputed 320 Ω⁻¹cm⁻¹ at 110 K against 398 at 100 K, as in Fig. 5f. [19] finds a more gradual fall (about 480 at 100 K, 440 at 110 K) [C-001], so how abrupt it is may depend on the crystal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The drop follows from the plotted ρA and ρxx.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-08
- Registry changes made in this phase: none
