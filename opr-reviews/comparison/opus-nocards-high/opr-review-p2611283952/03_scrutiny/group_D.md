# Phase 3: Group D: XPCS: magnetic dynamics

Passages, figures, tables and SM items were re-read before writing each block. Single agent; date 2026-12-15.

### D-01: Two timescales in (1 2 0) at 100 K

**Claim (verbatim).** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes." (Sec. IV.C, p. 6; Fig. 4(e–g))

**Internal evidence.** Fig. 4(e–g) show a decay within about 10–30 s to a plateau, then a second decay near 10³ s, in all three ROIs. The raw g2 in SM Fig. 7 shows the same two-step shape (middle ROI: about 1.012 at 1 s, about 1.005 by 30 s, about 1.002 at 1800 s). The speckle contrast is very small (g2 − 1 of about 0.003–0.012), so the |F|² curves in Fig. 4 are strongly amplified; the scatter of |F|² (about ±0.1 in Fig. 4(e)) reflects this. Only one temperature is measured for (1 2 0).

**Literature.** Two timescales in AFM domain XPCS are reported by Shpyrko et al. [C-005].

**Alternatives.** Normalization: a fast drop could come from an incorrect contrast or offset (SM Sec. I subtracts a filtered background and shifts by the minimum); the plateau in the raw g2 argues against a pure artefact.

**Standard practice.** P-27, P-28: contrast and baseline should be reported; here they are in the SM.

**Strongest reading.** At 100 K, the (1 2 0) speckle intensity correlation decays in two steps, on about 10 s and about 10³ s.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e–g); SM Fig. 7; C-005

### D-02: Multiscale, temperature- and wave-vector-dependent dynamics

**Claim (verbatim).** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics" (Abstract; Sec. IV.C; Fig. 4(i))

**Internal evidence.** Multiscale: fast τ ≈ 12–16 s and slow τ ≈ 950–3000 s at 100 K (Fig. 4(i)). The slow values rest on decays that are incomplete within the 1800 s window (30 min at 1 Hz): in Fig. 4(e) |F|² is still about 0.5 at 1800 s, and for Q1 τ_slow ≈ 3000 s exceeds the window. These values depend on fixing g∞ = 1 "for simplicity" (p. 6), while for (3 2 4̄) the fitted g∞ is far above 1 (SM Fig. 9). Wave-vector dependence: shown at one temperature for (1 2 0). Temperature dependence: shown for (3 2 4̄) at four temperatures (200–220 K), and as static behaviour at 170–190 K; (1 2 0) at 200–205 K is shown only in the SM with contrast near the noise (SM Figs. 6, 8).

**Literature.** Not needed for the observation.

**Alternatives.** Baseline choice and an incomplete decay can turn a static fraction into an apparent slow channel.

**Standard practice.** Relaxation times beyond the window should be reported as lower bounds, with robustness to g∞ (P-19, P-28).

**Strongest reading.** At 100 K the (1 2 0) correlations decay on about 10 s and on timescales of order 10³ s or longer, with Q-dependent weights; the (3 2 4̄) relaxation time changes between 200 and 220 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e–i); Sec. IV.C; SM Figs. 7, 9
- **Would settle it:** Longer acquisitions at more temperatures for (1 2 0), with g∞ fitted or bounded and τ_slow reported as a lower bound where the decay is incomplete.

### D-03: Fast fraction grows from Q1 to Q3

**Check.** The fast-component amplitude in Fig. 4(e–g) is about 0.2 (Q1), 0.5 (Q2) and 0.62 (Q3), and the plateau falls correspondingly; the raw g2 of SM Fig. 7 shows a larger early drop in the middle ROI than at the edges, consistent with this.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e–g); SM Fig. 7

### D-04: Slow channel is 3D, fast channel is 2D XY-like

**Claim (verbatim).** "A slow relaxation channel (∼ 10³ s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 10¹ s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Sec. I, p. 2; Sec. IV.C.1, p. 8)

**Internal evidence.** The assignment rests on the correlation between the fast fraction (rising Q1 → Q3, D-03) and the Pk1 ("2D") weight in the ROI profile (Fig. 4(c, d)); the three ROIs are contiguous and both components contribute to each. The paper states the limit itself: "assigning these dual dynamical channels strictly to the intrinsic magnetic correlation dimensionalities remains highly suggestive rather than definitive" (p. 8). The dimensional labels inherit the open question of B-08.

**Literature.** Dean et al. report faster recovery of 2D than 3D correlations, but picoseconds after photo-excitation [C-008], a non-equilibrium regime about 13 orders of magnitude faster than 10–10³ s (E-07).

**Alternatives.** If Pk1 and Pk2 are two regions or crystallites (B-08), the two channels are dynamics of two regions, not of two dimensionalities.

**Standard practice.** P-8: an alternative-discriminating measurement, such as XPCS on each component at several temperatures, including above T3D where only Pk1 remains.

**Strongest reading.** The fast channel's weight follows the Pk1 component's share of the ROI intensity at 100 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Fig. 4(c–g); Sec. IV.C.1, p. 8; C-008
- **Would settle it:** XPCS of Pk1 alone between 225 and 244 K, where Pk2 is absent, at several temperatures.

### D-05: Compressed exponents in all cases

**Claim (verbatim).** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function." (Sec. IV.C, p. 7; Fig. 4(j))

**Internal evidence.** Fig. 4(j) gives γ from about 1.27 to 2.45 for (1 2 0) at 100 K and 1.72–2.10 for (3 2 4̄); the lowest values have error bars reaching about 1.13–1.15, so all stay above 1. Fig. 4(h) shows visibly compressed (sharper than exponential) decays for (3 2 4̄). For (1 2 0) the γ values depend on the g∞ = 1 choice and on very low contrast (D-01, D-02); the largest (2.45) has an error bar spanning about 1.75–3.15.

**Literature.** Compressed exponents above 1 are standard in XPCS of AFM domains [C-005] and jammed systems [C-009].

**Alternatives.** A γ near 2 can arise from uniform drift of the speckle pattern; the static (3 2 4̄) speckle at 170–190 K (D-06) argues against instrumental drift at those temperatures.

**Standard practice.** P-19: robustness of γ to the baseline and fit window.

**Strongest reading.** Every fitted exponent exceeds 1; for (3 2 4̄) the compressed shape is evident in the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(h, j); C-005

### D-06: (3 2 4̄) static at 170–190 K

**Check.** Fig. 4(h) inset and the raw g2 in SM Fig. 9(a–c) are flat over 1–1800 s at 170 and 180 K, with a small drop near 1800 s at 190 K. This also serves as a partial stability control for the set-up (P-29).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(h) inset; SM Fig. 9(a–c)

### D-07: Complete decorrelation of (3 2 4̄) at 190–200 K

**Claim (verbatim).** "The ISF associated with the (3 2 4̄) magnetic reflection exhibits complete decorrelation within the experimental observation window at temperatures between 190 and 200 K" (Sec. IV.C.2, p. 8; Fig. 4(h))

**Internal evidence.** SM Fig. 9(d) prints the values used to build the 200 K ISF: g2(1) = 1.093574, contrast β = 0.008862, g2(∞) = 1.084712. Only g2(1) − g2(∞) = 0.0089 decays, about 9 % of the total excess correlation g2(1) − 1 = 0.0936; the rest stays correlated over 1800 s. At 210, 215 and 220 K the decaying fraction is 14 %, 41 % and 72 % (SM Fig. 9(e–g)). Fig. 4(h) normalizes each curve to run from 1 to 0, which presents a partial decorrelation as complete. The main text also says g∞ is "taken to be unity" when no plateau is reached; here g∞ was fitted, far above 1.

**Literature.** Not needed: the basis is the paper's own SM.

**Alternatives.** None that would make a 9 % decay complete.

**Standard practice.** P-28: static fractions and contrast should be reported, not normalized away; P-15.

**Strongest reading.** At 200 K a small fraction (about 9 %) of the (3 2 4̄) speckle correlation decays within the window, rising to about 72 % at 220 K.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Fig. 9(d–g); Fig. 4(h); Sec. IV.C
- **Would settle it:** ISFs plotted as (g2 − 1)/β without renormalizing g∞ away, with the static fraction reported at each temperature.

### D-08: τF rises from 200 to 220 K

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K" (Sec. IV.C.2, p. 8; Fig. 4(i))

**Internal evidence.** Fig. 4(i) gives τF ≈ 220, 350, 390 and 650 s at 200, 210, 215 and 220 K, with small error bars, and the decays in Fig. 4(h) shift to longer times in the same order. Four points over 20 K.

**Literature.** Not needed for the observation.

**Alternatives.** The decaying fraction and the contrast change strongly over the same range (SM Fig. 9: contrast excess falls from about 0.09 to 0.007 between 210 and 215 K), so the curves may describe different parts of the speckle; the rocking curve also shifts with temperature (SM Fig. 4(b)), so the illuminated region may change.

**Standard practice.** P-23, P-20.

**Strongest reading.** The fitted relaxation time of the decorrelating fraction of (3 2 4̄) increases about threefold between 200 and 220 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(h, i)

### D-09: Critical slowing down near T3D

**Claim (verbatim).** "indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2, p. 8; Abstract ("signatures of critical slowing down near the magnetic transition"))

**Internal evidence.** Four τ values over 200–220 K, without a fit to a critical form (τ ∝ ξ^z or |T − T3D|^{−zν}) and with no data within 5 K of T3D. Over the same range the decaying fraction rises from 9 % to 72 % and the contrast falls about tenfold between 210 and 215 K (SM Fig. 9), so the property being timed changes. At 170–190 K the (3 2 4̄) speckle is static and at 190–200 K it begins to decay, so τ is non-monotonic: very long at 190 K, short at 200 K, longer again at 220 K. Critical slowing down concerns order-parameter fluctuations; the paper itself describes the measured times as domain-configuration lifetimes (p. 6).

**Literature.** Chen et al. observe the opposite trend for AFM domain fluctuations in Dy: domains freeze on cooling below TN, with relaxation times following a Vogel–Fulcher law [C-010]. The paper does not discuss why its trend differs.

**Alternatives.** Changing static fraction, changing illuminated region as the crystal moves (SM Fig. 4(b)), thermally activated domain-wall dynamics with a temperature-dependent landscape.

**Standard practice.** A claim of critical slowing down normally shows τ against reduced temperature on both sides of the transition, fitted with a dynamic exponent (P-21, P-19).

**Strongest reading.** The relaxation time of the decorrelating part of the (3 2 4̄) speckle increases about threefold between 200 and 220 K.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(h, i); SM Fig. 9; C-010
- **Would settle it:** τ measured at closely spaced temperatures through T3D on both sides, with a constant illuminated region and static fraction reported, fitted to a dynamic scaling form.

### D-10: (3 2 4̄) exponents γ ≈ 1.7–2.1

**Check.** Fig. 4(j) shows (3 2 4̄) γ ≈ 1.95, 1.97, 1.72 and 2.10 at 200, 210, 215 and 220 K, matching the range stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(j)

### D-11: Average γ ≈ 1.8

**Check.** Averaging the ten values read from Fig. 4(j) (2.45, 1.27, 1.33, 1.52, 1.67, 2.15 for (1 2 0); 1.95, 1.97, 1.72, 2.10 for (3 2 4̄)) gives 1.81, which agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(j)

### D-12: (3 2 4̄) and (1 2 0) dynamics comparable

**Claim (verbatim).** "The characteristic relaxation times (τF ) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection" (Sec. IV.C.2, p. 8)

**Internal evidence.** The (1 2 0) slow channel was measured at 100 K (τ ≈ 950–3000 s, γ ≈ 1.5–2.15) and the (3 2 4̄) at 200–220 K (τ ≈ 220–650 s, γ ≈ 1.7–2.1). At 170–190 K (3 2 4̄) shows no decay within 1800 s (D-06), and it was not measured at 100 K, so no comparison at a common temperature exists. Orders of magnitude are similar; the comparison is across a 100–120 K temperature difference.

**Literature.** Not needed.

**Alternatives.** Coincidence of scales at different temperatures.

**Standard practice.** Comparison at the same temperature.

**Strongest reading.** The two reflections give relaxation times within a factor of about 10 and similar γ, at temperatures 100–120 K apart.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(i, j); Fig. 4(h) inset
- **Would settle it:** Both reflections measured at the same temperatures.

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-07, D-09
- Registry changes made in this phase: none
