# Group B: Electrical resistivity and Hall effect

### B-01: Metal-to-upturn crossover and kink at TF

**Check.** Fig. 1(c) shows ρxx decreasing from 300 K to a broad minimum near 70–80 K, then rising to ~2 mΩ cm at 2 K; the arrow marks TF ~ 70 K. [26] reports the same kink at 72 K [C-001]. Contact configuration and thickness measurement are not stated (P-28, P-29), which affects absolute values but not this shape.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: log T below 20 K, saturation below 10 K

**Claim (verbatim).** "Upon further cooling below ∼ 20 K, ρxx (T ) displays an approximately logarithmic temperature dependence ... Below ∼ 10 K, the resistivity deviates from the logarithmic behavior and tends to saturate, consistent with the development of Kondo screening." (p2–p3)

**Internal evidence.** On the log-T axis of Fig. 1(c) the curve is roughly straight between ~10 and ~20 K and flattens below ~5–10 K toward ~2.0 mΩ cm. The log-T range is narrow (a factor of two in T), so "approximately logarithmic" is a fair, weak description.

**Literature.** [26] reports a −log T upturn and a deviation below TK = 20 K, read as Kondo singlet formation [C-001].

**Alternatives.** Saturation of an upturn also occurs with weak localization/electron–electron interaction corrections or with parallel conduction in a gapped system (Kondo insulators often saturate from in-gap or surface conduction). Nothing in the paper excludes these, but "consistent with" is the strength claimed.

**Standard practice.** Field dependence of the low-T resistivity would discriminate; not required for a "consistent with" statement.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-001

### B-03: Modified-Hamann fit and TK = 15 K

**Claim (verbatim).** "the resistivity below 70 K can be well described by ρxx = ρ0 + AT + ρK , yielding the fitting parameters ρ0 = 0.27 mΩ cm, A = 1.2 × 10−3 mΩ cm K−1 , ρ1 = 0.94 mΩ cm, TK = 15 K, TW = 2.3 K, and S = 0.1." (p3, Eq. 1)

**Internal evidence.** Recomputed from Eq. (1) with the quoted parameters: ρ = 2.00 (2 K), 1.54 (10 K), 0.98 (20 K), 0.52 (70 K), 0.51 (100 K), 0.58 mΩ cm (200 K). These match Fig. 1(c) as read, so the parameters are self-consistent and the fit describes the curve. But six free parameters describe a smooth monotonic curve; no uncertainties, residuals or parameter correlations are given (P-41, P-42, P-45), S = 0.1 is far from any physical spin and is acknowledged as phenomenological, and the text says ρn is "estimated" from the linear 100–200 K range although the quoted A (1.2×10⁻³) is about twice the 100–200 K slope (~6×10⁻⁴, from the inset), so ρ0 and A are fit parameters, not fixed from high T.

**Literature.** [26] gives TK = 20 K from where ρ departs from −log T [C-001]; the scales differ by definition, which the paper notes ("low-energy Kondo scattering scale").

**Alternatives.** With this many parameters, other forms (e.g. log T plus a gap-activated term) would likely fit as well; TK is then poorly determined.

**Standard practice.** P-40–P-45: free-parameter count, uncertainties and correlations are expected for a quoted fitted scale.

**Strongest reading.** Eq. (1) with these parameters reproduces ρ(T) below 70 K; TK ~ 15 K is a phenomenological scale of unknown uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 1(c); C-001
- **Would settle it:** fit uncertainties and correlation matrix, and the sensitivity of TK to the fit window and to fixing ρ0 and A from the 100–200 K line.

### B-04: −T² below ~4 K

**Check.** The lower-left inset of Fig. 1(c) shows ρxx linear in T² with negative slope for T² ≈ 4–20 K² (2–4.5 K), and the fit curve follows it. Eq. (1) with TW = 2.3 K gives this behaviour by construction, so "captures" is correct; it is a weak test of Nagaoka physics.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Electron-dominated Hall

**Check.** Fig. 1(d) shows ρyx linear in B with negative slope at all temperatures (2–200 K), so electron-like carriers dominate the Hall response. Linearity does not exclude compensated multiband transport, but the claim is only about the dominant sign.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Apparent n decreases, µ increases

**Claim (verbatim).** "The apparent carrier density and mobility extracted from a single-band analysis ... Upon cooling, the carrier density decreases continuously, while the mobility increases smoothly." (p3, Fig. 1e,f)

**Internal evidence.** Fig. 1(e,f): n falls from ~1.2×10²² (200 K) to 1.3×10²⁰ cm⁻³ (2 K); µ rises from ~4 to ~50 cm²/Vs. The paper correctly labels them "apparent". [26] reported a low-temperature density of ~10¹⁹ cm⁻³ for CsCr6Sb6 [C-001], an order of magnitude below this paper's value; the paper does not mention the difference (P-47).

**Alternatives.** In a multiband system (flat plus dispersive bands), a falling single-band n can come from changing mobility ratios rather than carrier loss. The paper says "apparent", so the observation stands.

**Standard practice.** P-31 asks whether the single-band model was tested; it was not, but the hedge covers this claim. Its consequences for derived quantities are handled at D-04.

**Strongest reading.** As written, for apparent single-band values in this crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d–f); C-001

### B-07: Comparison with CsV6Sb6

**Claim (verbatim).** "Compared with the structurally related kagome metal CsV6 Sb6 [42, 43], CsCr6 Sb6 possesses a much lower carrier density of order ∼ 1020 cm−3 and a relatively higher mobility reaching ∼ 50 cm2 V−1 s−1 at low temperature." (p3)

**Internal evidence.** n = 1.3×10²⁰ cm⁻³ and µ ~ 50 cm²/Vs at 2 K (Fig. 1e,f).

**Literature.** [43] gives n = 2.1×10²¹ cm⁻³ for CsV6Sb6 at 2 K [C-006]; density comparison holds (factor ~16). [43] gives no mobility; [42], the other source, could not be read [C-009].

**Alternatives.** Not applicable.

**Standard practice.** P-47.

**Strongest reading.** CsCr6Sb6 has an apparent density about 16 times lower than CsV6Sb6; the mobility comparison is unverified here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e,f); C-006; C-009
- **Would settle it:** the CsV6Sb6 mobility value with its source.

### B-08: Low density from Kondo hybridization

**Check.** The low and falling apparent density is compatible with a hybridization gap reducing the carrier number (A-04), which is all "consistent with" claims. Ordinary alternatives (intrinsically low band filling, multiband compensation) are not excluded, so the statement adds no independent evidence for Kondo physics.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06 (n, µ feed C-04, C-05, C-07, D-04–D-08)
- Registry changes made in this phase: none
