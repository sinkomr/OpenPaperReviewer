# Group D: The "WAL-like" regime

### D-01: HLN describes 82–90 K

**Check.** Fig. 2f, 2g (B08D, 82 and 90 K): the two-parameter HLN curve (α′, ℓφ) follows the data over ±0.8 T; Fig. S6 shows the residual at 82 K of ±0.04 μS on a signal of ≈ −8 μS (0.5 %). Residual structure (an oscillation with about eight sign changes) is called random by the authors; with one temperature shown it cannot be judged. The fit range (±0.8 T) is smaller than the measured range (data extend to ≈ ±1.2 T), and no result for other windows is shown (P-11). As a statement that the HLN form fits the curves, it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two-parameter HLN form fits the 82 and 90 K curves closely over ±0.8 T.

### D-02: α′ below unity, "consistent with transport dominated by weak antilocalization (WAL)"

**Claim (verbatim).** "The extracted prefactor α′ remains below unity (0.85 at 82 K, 0.15 at 90 K) throughout this temperature range [Fig. 2(e)], consistent with transport dominated by weak antilocalization (WAL)." (p. 5)

**Internal evidence.** The values are as printed in Fig. 2f, 2g. α′ falls by a factor 5.7 between 82 and 90 K (and from 3.76 at 80 K). For WAL in a fixed number of channels α′ is a constant of order 1/2 per channel; an interference correction does not drop by a factor of five over 8 K. Being below one does not distinguish WAL from the Maki–Thompson term, whose amplitude G1 = Cβ is a free quantity in the fits (see D-05). The cited [46] is the authors' own paper on topological insulators.

**Literature.** [C-002]: WL and MT contributions share the same form with different amplitudes.

**Alternatives.** MT term with free C (see D-05).

**Standard practice.** Test the T-dependence of α′ against the model (P-25).

**Strongest reading.** α′ stays below one at 82 and 90 K in HLN fits; this does not discriminate WAL from the other contribution of the same form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, 2g; C-002
- **Would settle it:** α′ versus T over a wider range at fixed C and a test against the MT amplitude scaling.
- **Summary:** The values are below one, but α′ varies fivefold in 8 K and "below one" does not separate WAL from MT.

### D-03: Spin-orbit coupling from heavy Bi

**Check.** Asserted with "may be attributed"; no measurement of spin-orbit scattering (no field-dependent crossover, no gate or angle data) is given. The strongly spin-orbit-coupled conduction in BSCCO takes place in the CuO2 planes; the Bi sits in the BiO layers (recalled, not checked).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** A hedged suggestion with no supporting measurement.

### D-04: Quadratic model fails, HLN better

**Check.** Fig. 2e–g: the magenta −aB² curve departs from the data at low field (data sharper), the HLN curve follows. HLN has two free parameters against one; no goodness-of-fit statistic is given, but the difference is visible. Quadratic alone is not the relevant alternative: a classical orbital term plus SF is not tried.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The −B² curve is visibly poorer than HLN in Fig. 2e–g.

### D-05: WAL-like cusp where "SF does not exist"

**Claim (verbatim).** "In the narrow temperature window well above Tc where SF does not exist, a cusp in MC can be attributed to WAL-like signature well described by the Hikami–Larkin–Nagaoka (HLN) framework." (Abstract)

**Internal evidence.** (1) *Functional form.* For BSF ≫ B, ψ(1/2 + BSF/B) → ln(BSF/B), so Eq. 14 (MT) becomes −G1 (e²/2π²ħ)[ψ(1/2 + Bφ/B) − ln(Bφ/B)]: Eq. 9 with α′ ≡ G1 = Cβ (sign of the plotted data; Eq. 9 as printed has the opposite sign, see the synthesis, minor points). With D in the paper's range, BSF = 8.1–14.9 T (D = 10⁻⁴ m²/s) to 24–44 T (D = 3.4 × 10⁻⁵ m²/s) at 80–90 K; the two brackets, computed over 0.02–0.8 T with Bφ for ℓφ = 30 nm, differ by < 0.01 % (BSF = 30 T), < 0.05 % (14 T) and < 0.4 % (5 T). A cusp of HLN shape therefore cannot distinguish WAL from the MT fluctuation term; [C-002] says so in general ("they all have the same functional form"). (2) *"SF does not exist."* This is read from the fit windows of Fig. 2h (SF 66.5–80 K) and S3b (72–80 K), not tested above 80 K. R(T) of B08D (Fig. 2h) lies below the paper's normal-state line R0 + AT (R0 = 193.89 Ω, A = 0.7606 Ω/K, Fig. S3a): 225–229 vs 254.7 Ω at 80 K (−10 to −12 %), 244 vs 258.5 at 85 K (−5.6 %), 254–255 vs 262.3 at 90 K (−2.8 to −3.2 %), 259–262 vs 266.1 at 95 K (−1.5 to −2.7 %), reading ±3 Ω (≈ ±1.2 %; first reading and Phase 7 re-reading), so the 95 K deficit is within the uncertainty. Excess conductance is present across most of the "WAL" window (SF, pseudogap or other); the kink of R(T) at 80 K marks where the drop steepens, not that the excess is zero above it (5.6 % at 85 K). (3) *Parameters.* ℓφ = 27.5 nm (82 K) and 34.8 nm (90 K) increase with T, the opposite of dephasing ("phase coherence lengths shrink rapidly", p. 2), and equal the film thickness (35 nm), so 2D HLN is marginal (B-12); α′ falls by 5.7 in 8 K (D-02). (4) *Sample dependence.* In B18 "SF" extends to 100 K (T/Tc = 1.31) and "WAL" lies at 100–110 K; in B08D SF ends at 80 K (1.20) and WAL is 80–90 K: the boundary moves by 20 K between samples. (5) The WAL control is not measured in this temperature range (E-01). (6) *The paper's own hedges.* On p. 5 it says SF and WAL give "qualitatively similar low-field MC signatures", so "distinguishing between these mechanisms based solely on the experimental MC curves is challenging", that "both WAL and SF can be contributing simultaneously" at 80 K, and it calls the feature "WAL-like". The abstract and p. 6 then assign the 80–90 K cusp to WAL, say SF "does not exist" there and that interference "dominate[s]", and the introduction's own argument that a persistent cusp is more naturally SF (G-05) is set aside without a test: the limitation is stated and not carried into the conclusions, so it does not lower the severity.

**Literature.** [C-002] (same form); [C-001] and [C-008] report SF and WL coexisting above Tc in TiN and SnInTe, where the WL contribution is separated by its field and temperature dependence and sign structure.

**Alternatives.** MT/SF term in the high-BSF limit; classical MR; inhomogeneity. Nothing in the paper excludes the first.

**Standard practice.** Separate WAL from SF by temperature dependence of amplitude at fixed C, by the field range beyond BSF, or by a reference film in the same temperature range (P-24, P-25, P-27).

**Strongest reading.** At 82–90 K (B08D) and 100–110 K (B18) there is a low-field cusp fitted by the HLN form with ℓφ ≈ 28–35 nm; its origin (WAL, the MT fluctuation term, or both) is not determined, and the absence of SF is assumed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 9, 11–14; Fig. 2f–h; Fig. S3a; Fig. S2; C-002
- **Would settle it:** amplitude-versus-T at fixed C for the cusp, excess conductivity against a fixed normal-state baseline above 80 K, and a metallic control measured over 80–110 K.
- **Summary:** The cusp fits HLN, but in this regime the paper's own MT term has the same form, so the fits cannot show WAL or absent SF.

### D-06: "quantum interference effects dominate the low-field transport"

**Check.** The inference from "well described by the HLN model" to "quantum interference effects dominate" fails for the reasons in D-05 (identity of forms; SF absence assumed). In addition the MC at 82–90 K is 1–3 μS against a device conductance of ≈ 4 mS (0.02–0.07 %), and the excess conductance in R(T) at 80–90 K (D-05) is about 0.11–0.52 mS (from 1/R against 1/(R0 + AT), first and re-read values), so only about 0.6–1.5 % of an SF-type excess would need to be field-suppressed to give the whole cusp; "dominate" is not shown. By the same token the cusp magnitude cannot exclude a QI origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Eqs. 9, 14; Fig. 2f–h; Fig. S3a
- **Would settle it:** as D-05.
- **Summary:** A good HLN fit does not show that interference dominates when the MT term has the same shape and SF absence is assumed.

### D-07: HLN "fails" below 80 K

**Check.** The claim says "below 80 K", and the paper shows no HLN fit at T < 80 K (Fig. 2b–d show SF fits only, with ΔG at the mS scale). At 80 K (Fig. 2e) the black HLN curve follows the data over ±0.8 T (α′ = 3.76, ℓφ = 21.9 nm); the curve that fails there is the red SF curve (≈ −9 μS against ≈ −3.6 μS at 0.55 T). The sentence after the claim says what the paper means by "fails": "The fitted prefactor α′ exceeds unity, reaching unphysically large values" (p. 5); it is the amplitude α′ > 1 that the authors reject, not the shape. The review first judged the claim Contradicted by Fig. 2e; in Phase 7 this was lowered, because Fig. 2e is the 80 K panel and not "below 80 K", and the paper's next sentence defines the failure. On the paper's own equations the SF fit failing at 80 K is not physical (the AL part is ≈ 0.1 μS at 0.8 T and the MT part has the HLN form), so it points to fit bounds. This makes the 80 K regime boundary a statement about parameter plausibility, not about the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–e; p. 5
- **Would settle it:** the SF fit at 80 K with C unbounded and D, τφ released.
- **Summary:** At 80 K the HLN curve follows the data with α′ = 3.76 > 1, which the paper calls unphysical; no HLN fit is shown below 80 K, and the SF curve is what fails in Fig. 2e.

### D-08: B18, 100–110 K WAL

**Check.** Fig. S2a (110 K, T/Tc = 1.444): ΔG ≈ −6 μS, noisy (± ≈ 1 μS point scatter), HLN with α = 0.58. Fig. S2f is labelled 105 K and shows ΔG ≈ −48 mS at 1 T with a sharp cusp, 150 times the value at 100 K (−0.31 mS) and 8000 times that at 110 K, with no fit; the text does not discuss it. "Above 100 K, superconducting fluctuations are absent" (SI Sec. 2) is not tested for B18 (no R(T) excess analysis above 100 K). If the 105 K label is right, the data do not support a monotonic crossover; if wrong, a panel is mislabelled (P-18).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a, S2f
- **Would settle it:** the correct temperatures of the Fig. S2 panels and fits for each.
- **Summary:** The 110 K cusp fits HLN, but the 105 K panel is anomalous and SF absence above 100 K is asserted.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate (D-07 lowered from Contradicted in Phase 7)
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
