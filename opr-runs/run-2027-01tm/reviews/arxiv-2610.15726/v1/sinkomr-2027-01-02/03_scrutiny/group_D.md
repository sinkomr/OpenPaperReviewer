# Phase 3: Group D, Anomalous Hall conductivity and its mechanism

### D-01: Non-monotonic AHC

**Claim (verbatim).** "the anomalous Hall conductivity (AHC) exhibits a non-monotonic arch (170 → 1413 → 507 → 164 Ω-1cm-1)" (Abstract)

**Internal evidence.** σ = ρA/(ρxx² + ρA²) with ρA ≈ 0.17, 0.69, 3.0, 4.9 µΩ cm and ρxx = 30, 22, 77, 175 µΩ cm gives about 190, 1420, 505 and 160 Ω-1cm-1, agreeing with the quoted values within the reading error (A1 intercept is small and uncertain). Fig. 3b and Fig. 5 agree. Fig. 4e puts A1 at about 187 at 2 K (see D-06). No uncertainties or repeat crystals.

**Literature.** Lyu et al. report about 2000 and Rong et al. about 4200 Ω-1cm-1 for other PrAlSi crystals [C-005, C-004], so sample-to-sample spread is large.

**Alternatives.** Geometric-factor error scales σ roughly as 1/ρ and is usually of order 10 %, too small to remove the A2 maximum. Sample variation within a batch is not tested.

**Standard practice.** Error bars and at least two crystals per composition (P-2, P-11).

**Strongest reading.** In these four crystals the AHC is much larger in A2 than in the others.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values follow from the plotted ρyx and ρxx.

### D-02: Intrinsic-extrinsic-intrinsic crossover

**Claim (verbatim).** "off‑ stoichiometric tuning of the Al/Si ratio (from ~1.05 to ~0.75) reversibly drives an intrinsic–extrinsic–intrinsic crossover of the AHE in PrAlSi single crystals" (Title; abstract; §4)

**Internal evidence.** The crossover needs a mechanism assignment for each composition. The intrinsic assignments rest on a scaling test that cannot discriminate (D-05), a σ-MS plot that for A1 disagrees with Fig. 3b (D-06) and comparison with a number that is not a limit (D-09). For A2 an extra, probably extrinsic, contribution is plausible but not separated (D-03). No composition was changed back and forth: 'reversibly' describes a non-monotonic value across four separately grown crystals.

**Literature.** The standard separation varies residual resistivity at fixed band structure and fits σ against σxx² [C-010]; Yang et al. used two to three crystals per composition for this [C-003]. The paper does neither.

**Alternatives.** One mechanism mix throughout, with its size set by each crystal's band filling and disorder; or an A2 crystal with an unusual impurity population.

**Standard practice.** Several crystals of different ρxx0 per composition, or thickness variation (P-12).

**Strongest reading.** The AHC magnitude is non-monotonic across four compositions, and A2's is large enough to suggest an added contribution.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Figs. 3b, 4, pp. 29-30; C-010; C-003
- **Would settle it:** A σ = a σxx² + b separation (with skew term) on several crystals of each composition.
- **Summary:** The mechanism labels, especially the intrinsic ones, are not established by any test shown.

### D-03: A2 dominated by skew scattering

**Claim (verbatim).** "yielding a giant AHC of 1413 Ω-1cm-1 dominated by extrinsic skew-scattering" (Abstract; §3, p. 11)

**Internal evidence.** 1413 Ω-1cm-1 is several times the DFT intrinsic estimates for stoichiometric PrAlSi. No plot of σ against σxx, the signature of skew scattering, is given for A2. Fig. 4b,f show only that A2 does not follow ρA ∝ ρxx²M (D-07). The anomalous Hall angle of A2 (σA/σxx ≈ 3 %) is possible for skew scattering.

**Literature.** Calculated intrinsic values are about 300-400 [C-003] and about 200 Ω-1cm-1 near EF [C-004]. Rong et al. found σ ∝ σxx² in five PrAlSi crystals with σxx = 4-8×10^4 Ω-1cm-1, which brackets A2 (4.5×10^4), and attributed it to skew scattering [C-004]. Conventional skew scattering gives σ ∝ σxx [C-001], so even that attribution is open.

**Alternatives.** Intrinsic contribution enhanced at A2's own Fermi level (the calculation is for another filling, D-09); side jump; error in extracting ρA from a strongly nonlinear two-band ρyx.

**Standard practice.** Scaling with ρxx0 on A2-composition crystals (P-12).

**Strongest reading.** A2's AHC exceeds calculated intrinsic values for stoichiometric PrAlSi, consistent with an extra contribution that may be extrinsic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,f; C-001; C-003; C-004
- **Would settle it:** σ against σxx0 for several A2-composition crystals.
- **Summary:** An excess over calculated intrinsic values is shown; skew-scattering dominance is not.

### D-04: A1, A3, A4 intrinsic

**Claim (verbatim).** "The Si-poor and Si-rich compositions exhibit lower AHC values and intrinsic Berry-curvature-dominated AHE" (Abstract; §3, p. 12)

**Internal evidence.** Three arguments are offered. (1) KL collapse: from 2 to 16 K, ρxx (Fig. 2c, ±3 %) changes by about 20 % in A1, 8 % in A3 and 3 % in A4, so ρA ∝ ρxx²M and ρA ∝ ρxx M differ by less than those amounts; the test barely separates intrinsic or side jump from skew. At fixed T, ρA ∝ M holds for any mechanism. (2) σ ∝ MS: also expected for skew scattering at nearly constant ρxx, and A1's points are inconsistent (D-06). (3) Magnitude: not diagnostic (D-09).

**Literature.** ρA ∝ ρxx² is shared by intrinsic and side jump, and separation needs controlled variation of residual resistivity [C-001, C-010]. With σxx = 0.6-3×10^4 Ω-1cm-1, theory expects a roughly scattering-independent AHC to be natural here [C-002], which makes intrinsic dominance plausible, not shown.

**Defence considered (Phase 7).** The authors could answer that KL scaling visibly separates A2 from the other three, and that A1, A3 and A4 sit in the conductivity range where theory expects a scattering-independent AHC, with values of the size calculated for PrAlSi. Neither establishes a mechanism: A2 departs mainly near TC (D-07), and A1's own numbers fit a ρxx M form at least as well as ρxx² M (SH·ρxx goes from about 66 to 70, +6 %, while SH goes from 2.2 to 2.0, −9 %). The verdict stands; confidence is Medium because experts may weigh the theoretical expectation differently.

**Alternatives.** Side jump; skew scattering with constant ρxx; a mixture that happens to sum to a few hundred Ω-1cm-1.

**Standard practice.** Several ρxx0 per composition (P-12).

**Strongest reading.** The AHC of A1, A3, A4 is nearly temperature independent below 10 K and of a size an intrinsic mechanism could give.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 4; C-001; C-010
- **Would settle it:** Vary ρxx0 at fixed composition and fit the intercept.
- **Summary:** The scaling tests have almost no leverage on ρxx, and side jump or skew are not excluded.

### D-05: KL collapse observed

**Claim (verbatim).** "for each of A1, A3 and A4, the Karplus–Luttinger (KL) plot of ρ yxA vs. ρ xx2 M at different temperatures collapses onto a respective straight line with a temperature-independent scaling coefficient SH" (§3, p. 12, Fig. 4a,c,d)

**Internal evidence.** Fig. 4a,c,d and insets show near-collapse, with SH for A1 about 2.2 to 2.0 and for A3, A4 about 6-8, A4 rising somewhat. Axes are arbitrary units, so slopes cannot be checked. A1's flat SH implies σ ∝ M within about 10 %, but Fig. 4e has σ/M falling from 2.1 at 2 K (187/88.8) to 1.1 at its eighth point (74/65.3), and 0.7 at its ninth. Since ρxx of A1 rises about 17 % from 2 to 16 K while the inset SH falls about 9 %, SH·ρxx is about as flat (+6 %) as SH: A1 does not prefer ρxx² M over ρxx M.

**Literature.** No outside source is needed.

**Alternatives.** Small ρxx variation makes collapse nearly automatic.

**Standard practice.** Absolute units and a side-by-side test of ρxx and ρxx² (P-12).

**Strongest reading.** The A3 and A4 plots collapse approximately; A1's collapse is not consistent with Fig. 4e.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,e, p. 30
- **Would settle it:** Tables of ρA, ρxx, M against T for A1.
- **Summary:** Shown for A3 and A4; A1's flat SH conflicts with its σ-MS panel.

### D-06: σ linear in MS

**Claim (verbatim).** "Correspondingly, σ xyA scales linearly with MS" (§3, p. 12, Fig. 4e,g,h)

**Internal evidence.** A3 and A4 points lie close to lines and nearly pass through the origin. A1 in Fig. 4e has nine points, (MS, σ) = (88.8,187), (88.2,189), (87.8,183), (86.5,177), (83.7,165), (79.5,144), (73.4,118), (65.3,74), (55.5,39); the panel gives no temperatures. Fig. 3b gives eight values for A1 from 2 to 16 K, about 170, 178, 185, 180, 170, 158, 135, 105 Ω-1cm-1, and the text quotes 170 at 2 K. A3's panel also has nine points, the first eight matching Fig. 3b and the ninth (355) lying beyond 16 K, so A1's ninth point (39) is probably above 16 K too. Matched in order from 2 K, the A1 sets differ by +17 at 2 K and −31 at 16 K (74 against 105), against a reading error of about ±5. The A1 line has a large negative intercept (about -220), so σ is linear but not proportional to MS, unlike A1's nearly constant SH. A2, A3 and A4 panels match Fig. 3b.

**Literature.** No outside source is needed.

**Alternatives.** Different crystal, geometry factor or temperature set in one of the panels.

**Standard practice.** One data set per quantity (P-9).

**Strongest reading.** A3 and A4 AHC is proportional to MS; A1's panel cannot be reconciled with Fig. 3b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b p. 29; Fig. 4e p. 30; p. 11
- **Would settle it:** The A1 σ(T) and MS(T) table, with the crystal used.
- **Summary:** A1's Fig. 4e values contradict Fig. 3b; A3 and A4 hold.

### D-07: A2 non-scaling read as skew

**Claim (verbatim).** "A2 fails to collapse in the KL plot [Fig. 4(b)] and exhibits noticeable departure of individual points from the linear fit of σ xyA –MS [Fig. 4(f)]; its inferred SH is not constant, consistent with extrinsic skew-scattering dominance" (§3, p. 12)

**Internal evidence.** The non-collapse is shown: SH falls from about 16 at 2 K to 4 at 16 K. Failure of ρxx² scaling is not a signature of skew scattering. Pure skew (ρA = a ρxx M) would give SH ∝ 1/ρxx; with ρxx rising from 22 to about 29 µΩ cm that is a fall of about 25 %, against about 75 % seen. A σ ∝ σxx² skew law, as the introduction mentions, would give a fall of about 43 % (ρA independent of ρxx, SH ∝ 1/ρxx²), still well short. Most of the drop is at 14-16 K near TC = 16.4 K, where ρA extraction and MS are least reliable.

**Literature.** Conventional skew scattering is σ ∝ σxx [C-001].

**Alternatives.** Extraction of ρA near TC; temperature-dependent multi-band contributions; critical spin fluctuations.

**Standard practice.** Fit ρA against the skew form explicitly (P-12).

**Strongest reading.** A2 does not obey ρxx²M scaling above about 12 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 4b; C-001
- **Would settle it:** A fit of A2 data to a ρxx0 + b ρxx² forms, away from TC.
- **Summary:** The temperature dependence is much steeper than skew scattering predicts.

### D-08: Super-clean regime

**Claim (verbatim).** "as the Fermi level traverses the multi-carrier window, extrinsic skew scattering is amplified in the super-clean regime" (§3, p. 14)

**Internal evidence.** A2 has ρ0 = 22 µΩ cm, so σxx ≈ 4.5×10^4 Ω-1cm-1; the other crystals are lower still.

**Literature.** In the theory the paper cites, σxx of about 3×10^3 to 5×10^5 Ω-1cm-1 is the moderately dirty regime with nearly scattering-independent (intrinsic) AHC, and the super-clean regime lies well above it [C-002]. Nagaosa et al. place skew-dominated behaviour above about 0.5-1×10^6 [C-001].

**Defence considered (Phase 7).** That skew scattering dominates in a super-clean metal is correct as a general statement; the sentence applies it to these crystals, whose σxx is far below that regime.

**Alternatives.** Not applicable.

**Standard practice.** Place each sample's σxx on the regime diagram (P-13).

**Strongest reading.** A2 is the cleanest of the four, but 1-2 orders of magnitude short of the clean regime.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-002; C-001
- **Would settle it:** A residual conductivity above 10^6 Ω-1cm-1, which the data do not show.
- **Summary:** σxx of A2 is in the moderately dirty regime of the cited theory.

### D-09: ~400 as intrinsic limit

**Claim (verbatim).** "The values of AHC for A1 and A4 fall within the theoretical intrinsic limit (~400 Ω-1 cm-1 [36])" (§3, p. 14, Fig. 5)

**Internal evidence.** The paper argues that the Fermi level moves with composition, yet compares all four crystals with one number calculated for one filling.

**Literature.** Yang et al. quote a calculated AHC of about 300-400 Ω-1cm-1 for PrAlSi with EF shifted by 6 meV to fit quantum oscillations, and call it the same magnitude as experiment, not a limit [C-003]. Rong et al. calculate about 200 near EF and about 800 at 0.9 eV above it [C-004]: the intrinsic value depends on filling and is not bounded by 400. Onoda et al. give a resonant intrinsic scale of order e²/h per layer spacing, of order 10^3 Ω-1cm-1 [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State the filling at which the calculation holds (P-8).

**Strongest reading.** Calculations for near-stoichiometric PrAlSi give intrinsic values of a few hundred Ω-1cm-1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** DFT AHC as a function of EF matched to each crystal.
- **Summary:** The number is a filling-dependent calculation, not a limit.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-09
- Registry changes made in this phase: none
