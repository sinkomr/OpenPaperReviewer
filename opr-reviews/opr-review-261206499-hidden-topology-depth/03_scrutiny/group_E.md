# Group E: Reduced single-cell sweep and classification

Re-read before writing: Sec. II F (p. 4), Secs. III D–E (pp. 8–9), Figs. 6 and 7 (page 9 rendered at 250 dpi).

### E-01: BIC selects five clusters from two to five

**Claim (verbatim).** "Models containing two to five components are compared using the Bayesian information criterion, which selects five clusters." (Sec. II F, p. 4)

**Internal evidence.** Five is the largest number tested. If the BIC is lowest at the top of the range, all that shows is that at least five components are preferred; six or more might be preferred again. The BIC values are not shown. The training/validation split for the autoencoder is mentioned ("lowest validation loss") but not described (P-18). Labels were assigned by inspection, and the paper says the class boundaries "should not be interpreted as sharp physical phase boundaries" (p. 9). That caveat limits how much rests on the clustering.

**Literature.** Ref. [53] (method basis) was not opened; the verdict concerns the selection range, which the paper states itself.

**Alternatives.** With a wider range (e.g. 2–10), BIC might split the Bloch–Néel continuum (Classes 3–5) or the maze region further.

**Standard practice.** P-18, P-11: report the BIC curve over a range whose optimum lies inside it, and the split used. A baseline that needs no ML (thresholds on the fitted γ and on mean |mz|) would also have reproduced Classes 3–5 (optional).

**Strongest reading.** Among two to five components, five gave the lowest BIC. That five is the optimal number is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II F; Sec. III D, p. 9
- **Would settle it:** the BIC as a function of the number of components up to, say, 10.

### E-02: Class 1 at strongly negative Keff is an in-plane vortex-type state

**Check.** Fig. 6(a) places Class 1 at Keff ≲ −60 kJ/m³ (moving to about −40 at the largest D). The representative state in Fig. 6(b) is a four-domain in-plane closure (vortex) pattern with weak mz. Matches the text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Class 2 (maze domains) at weakly negative Keff

**Check.** Fig. 6(a) places Class 2 between Keff ≈ −60 and −35 kJ/m³, and Fig. 6(b) shows a maze. Matches. Note: Fig. 6(a) shows Classes 3–5 (isolated skyrmions) from Keff ≈ −35 kJ/m³ upward, i.e. also at negative Keff, while Sec. III E and Fig. 7 analyse only "the positive-Keff isolated-skyrmion region". The fitted maps therefore leave out part of the isolated-skyrmion region (noted under minor points). This does not affect E-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Classes 3→5 track the Bloch→Néel rotation

**Check.** Fig. 6(b) shows mx/my patterns that rotate by 90° from Class 3 to Class 5, and the class boundaries in Fig. 6(a) follow the γ contours in Fig. 7(c): the Class 4/5 boundary near D ≈ 0.6–0.7 mJ/m² sits where γ reaches π, and the Class 3/4 boundary near D ≈ 0.25–0.45 mJ/m² sits at intermediate γ. An independent quantity, the fitted γ, therefore supports the interpretation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: R from about 35 to more than 90 nm, increasing with D, decreasing with Keff

**Check.** Fig. 7(a): colour scale from about 35 nm (dark, high Keff, low D) to about 90 nm (yellow, low Keff, high D), with monotonic trends along both axes. Matches.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: w spans about 5.5–9 nm, widest at small D and small Keff

**Check.** Fig. 7(b): yellow (≈ 9 nm) at the low-Keff, low-D corner, darkest (≈ 5.2–5.5 nm) at high Keff and D ≈ 0.5–0.6 mJ/m². Matches.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: γ evolves smoothly, with no abrupt change between Bloch and Néel

**Claim (verbatim).** "The line cut at Keff ≃ 24 kJ/m3 shown in Fig. 7(d) makes this continuous crossover explicit: γ evolves smoothly rather than undergoing an abrupt change between the Bloch and Néel limits." (Sec. III E, p. 9)

**Internal evidence.** Fig. 7(d), read at 250 dpi, shows γ rising continuously from π/2 at D = 0, slowly at first and then ever more steeply, reaching π at D ≈ 0.55 mJ/m². Above that it stays fixed at π. The last two or three points before saturation are spaced well apart in γ (from about 0.85π to 0.95π to π), and the curve has a sharp kink at saturation. Fig. 7(c) correspondingly shows a sharp boundary across the whole Keff range at D ≈ 0.5–0.55. The evolution is continuous up to the resolution of the D grid (0.02 mJ/m²), but it is not smooth at the Néel limit: there is a well-defined threshold D above which the wall is pure Néel. That is the behaviour of a continuous transition with a critical DMI, not a featureless crossover.

**Literature.** Not needed.

**Alternatives.** A finer D grid near 0.5–0.55 mJ/m² could show whether the approach is a square-root-like threshold or a small jump.

**Standard practice.** P-5: the figure should be described as it appears.

**Strongest reading.** γ increases continuously with D, with no jump between the Bloch limit and the Néel limit, and saturates at π beyond a threshold D ≈ 0.55 mJ/m² (at Keff ≈ 24 kJ/m³), with a kink there.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(c,d)
- **Would settle it:** a finer D sweep near the saturation point, and a statement of the threshold D(Keff).

### E-08: the reduced sweep maps the competition between Keff and DMI

**Claim (verbatim).** "A reduced parameter sweep maps the competition between effective anisotropy and DMI." (Abstract)

**Internal evidence.** Figs. 6 and 7 show how the relaxed state, R, w and γ vary over a 50×50 grid of (Keff, D), with the expected regimes and trends (E-02 to E-07). Two limits are stated in the body but not in the abstract. All 2500 runs start from one Bloch-skyrmion seed, so the map shows the states reached from that seed, not the lowest-energy state. And the single-cell model has no depth structure. A further point the paper does not state: at the depth-resolved model's parameter point (Keff ≈ 57 kJ/m³, D = 0), Fig. 7(a) reads about 40–45 nm, whereas the ten-layer model at the same parameters gives ⟨R⟩ ≈ 64.5 nm (Figs. 4d, 5b). The single-cell approximation therefore shifts the radius by roughly a third at that point. This matters for the comparison with experiment (F-04), but not for the qualitative trends the abstract sentence refers to.

**Literature.** Not needed.

**Alternatives.** Not applicable to a statement this general.

**Standard practice.** P-12: the seed dependence is disclosed (Sec. II F).

**Strongest reading.** As written, read as a map of relaxed states from one seed in the single-cell approximation, which the body states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II F; Figs. 6, 7

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05 (F-04, F-05)
- Registry changes made in this phase: none
