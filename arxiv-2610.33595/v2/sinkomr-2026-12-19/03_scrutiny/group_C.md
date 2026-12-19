# Group C: Coercivity

### C-01: HC at 175 K is 1133 Oe for 4 nm against 445, 410 and 240 Oe

**Check.** Table 1 gives 445, 1134, 410, 240 Oe at 175 K; the text says "about 1133" for the 4 nm stack; Fig. 8 and the 175 K loops in Fig. 6a (4 nm loop switching around ±1.1–1.2 kOe; 6 and 10 nm near ±0.4 and ±0.25 kOe) agree. The values come from single loops of one stack per thickness, without uncertainty or repeats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table, Fig. 8 and Fig. 6a agree; one measurement per stack.

### C-02: The grain size does not account for the coercivity pattern

**Claim (verbatim).** "The grain size does not account for this behaviour." (Sec. 3.2.2, p. 7)

**Internal evidence.** The observation is right: 1134/240 = 4.7 and D rises monotonically from 4.98 to 6.57 nm, a ratio of 1.32 ("about 30%"). The inference needs a relation between HC and D, which is not given. The paper itself says D and the grain sizes are "comparable to the exchange correlation length" L0 ≈ 6 nm. I recomputed L0 = √(A/K1) = √(1.5×10⁻¹¹ / 4.5×10⁵) m = 5.8 nm, which agrees.

**Literature.** I read Bachleitner-Hofmann et al., arXiv:1610.03630 (C-003, full text), which reviews Herzer's random-anisotropy model [45]. Below the exchange length the effective anisotropy, and so HC, rises steeply with D: ⟨K⟩ ∝ D^6 for 3D averaging and ∝ D² for 2D averaging (thin films with thickness not above the grain size; an experimental exponent of 1.5 is cited), and HC passes through a maximum at D equal to the exchange length. A factor of 1.32 in D then gives 1.32^6 = 5.3 (3D), 1.32² = 1.7 (2D) or about 1.5 (exponent 1.5). The Co layers here are 2–9 nm thick against grains of 3–5 nm laterally (Fig. 4), between the two cases. So "30% against fivefold" is decisive only for the 2D exponent. A maximum near D ≈ L0 is itself what the model predicts, and the HC maximum is at 4 nm (D = 5.2 nm) with D = 6.2 nm at 6 nm. The model also needs the true grain size, which the paper says it cannot get from a composite peak ("D is an effective value and a lower bound").

**Reply considered (Phase 7).** D rises only 4.98 → 5.22 nm (+4.8%) from the 2 to the 4 nm stack while HC rises ×2.5, more than any D^n law with n ≤ 6 gives (1.3). This narrows the finding without removing it: D is an out-of-plane width of a composite reflection without uncertainty, and no lateral grain size was measured for the 4 nm stack (those of the 2 and 6 nm stacks, 3.3 and 4.7 nm, differ by 42%).

**Alternatives.** Grain-size effects; interface anisotropy and roughness (acknowledged, "may also contribute [61–63]"); magnetoelastic or stress contributions of the thinnest, most strained layers; a deposition-run difference for the 4 nm stack, which is also the stack with the largest XRR thickness excess (A-03) and the largest excess inactive thickness at 4 and 6 nm (B-06).

**Standard practice.** Test the model with several stacks per thickness, measured grain sizes in the stacks on Si and the dimension-appropriate exponent (P-29, P-20).

**Strongest reading.** HC is non-monotonic in tCo. A grain-size contribution through the random-anisotropy mechanism is not excluded by the 30% change in D.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2.2, p. 7; Table 1; C-003
- **Would settle it:** HC against measured grain size for a set of stacks with controlled grain size at fixed layer thickness, or a model with the film's exponent.
- **Summary:** With the random-anisotropy exponent between 2 and 6 a 30% change in D can give 1.7 to 5 times in HC.

### C-03: HC enhancement tentatively attributed to coupling with the oxide

**Claim (verbatim).** "We therefore tentatively attribute the enhancement to coupling between the metallic top Co and the surface oxide" (Sec. 3.2.2, p. 8)

**Internal evidence.** The case rests on the coincident loss of HC and ΔHEB between 175 and 250 K (two temperatures, Figs. 8, 11). Three points from the paper's own data weigh against a top-layer-only effect. (i) By Table 1 the top layer of the 4 nm stack carries 2.2/(2.2 + 3.3) = 40% of the magnetic thickness. HC is defined at M = 0, which, for two layers that each switch abruptly, is the switching field of the layer with the larger moment (the bottom layer, 60%), whichever layer switches first. So HC = 1134 Oe means the bottom layer, separated from the oxide by 5 nm of Ir, also reverses near 1 kOe or the layers reverse together. (ii) Fig. 6a shows one broad step from −1.7 to −1.0 kOe covering most of the moment, not a separate top-layer step. (iii) The enhancement over the other stacks is about 700 Oe against a loop shift of 48 Oe; the paper does not say what relation between the two it expects from oxide pinning. The sentence is hedged ("tentatively") and records interface roughness [61–63] as another contributor.

**Literature.** [59, 60] cited for the phenomenology (records only; C-010, C-012).

**Alternatives.** Grain-size effects (C-02); interface roughness and disorder; coupled switching of the two layers; remanent-field offsets.

**Standard practice.** Field-cooled loops through the blocking temperature, a capped control, and a measurement showing which layer carries the enhancement (P-6, P-28).

**Strongest reading.** The 4 nm stack shows a transient low-temperature coercivity enhancement that disappears together with a small loop shift. Its attribution is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2.2, p. 8; Fig. 6a; Fig. 8; Fig. 11; Table 1
- **Would settle it:** Field-cooled loops with a capped and an uncapped 4 nm stack.
- **Summary:** The attribution is hedged by the paper; the paper's own layer moments and loop shape do not fit a top-layer-only origin. The severity is carried by E-08.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03 (E-08, F-03)
- Registry changes made in this phase: none
