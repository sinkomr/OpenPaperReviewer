# Group B: Coercivity and the AP state

### B-01: Two coercivities appear at t_Pt = 1 nm

**Check.** Fig. 2a (300 K, t_GGG = 5 nm): for t_Pt = 0.5 and 0.7 nm the loop has one sharp switch near 0.1-0.3 mT; at 0.9 nm the loop begins to broaden; at 1 nm a sharp step (≈ ±0.2 mT) and a second gradual transition (completing near ±1.3 mT) appear. The dM/dH curve shows two features. The observation is shown directly and the quoted statement holds. Fig. 2a shows only four values of t_Pt, with the change occurring between 0.9 and 1 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a shows a two-step loop at t_Pt = 1 nm and single-step loops below 0.9 nm.

### B-02: Without Pt the two YIG layers show nearly identical coercivity

**Claim (verbatim).** "even when the thickness of the inserted GGG layer is increased up to 16 nm which far exceeds the magnon transport length in GGG,[25] the coercive fields of the two YIG layers remain nearly identical, making it impossible to achieve the AP magnetic configuration by applying external magnetic field." (p. 7)

**Internal evidence.** Fig. S3 (±200 µT range) shows single-transition loops with coercive fields ≈ 30-50 µT for t_GGG = 8, 12 and 16 nm. The loops of the 8 and 16 nm samples show a slight asymmetry in slope (a tail at the approach to saturation) but no distinct second step. The statement that this is "impossible" is limited to these three thicknesses; the control at the actual device thicknesses (5, 6, 7 nm) without Pt is not shown.

**Literature.** Zhu et al. [25] report spin propagation through GGG up to 7 nm at room temperature [C-003] (abstract, opened), so 16 nm "far exceeds" the transport length (≈ 2×).

**Alternatives.** A single transition could mean identical coercivity or strong coupling that makes the layers switch together; the paper treats it as the former (the same observation is offered in Fig. 5 as evidence of strong coupling on cooling).

**Standard practice.** A like-for-like no-Pt control at 5-7 nm; optional.

**Strongest reading.** For 8-16 nm GGG without Pt the stack switches as a single step in a ±0.2 mT field window at 300 K, so no AP state is accessible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; C-003
- **Summary:** Fig. S3 shows single-step loops without Pt at 8-16 nm GGG; the like-for-like 5-7 nm control is not shown.

### B-03: Pt thickness tunes the top-YIG coercivity

**Claim (verbatim).** "By precisely controlling the nominal thickness of deposited Pt, the coercivity of the upper YIG layer can be finely tuned, enabling the realization of an AP magnetic configuration of the two YIG layers." (p. 4)

**Internal evidence.** Fig. 2a shows a threshold: no second step for t_Pt ≤ 0.7 nm, onset at 0.9 nm and a clear step at 1 nm; no thicker t_Pt (1.2, 1.5 nm) is shown and no plot of Hc against t_Pt is given, so "finely tuned" rests on four points, one of which gives the effect. The assignment of the high-field step to the upper YIG is not measured: VSM sums both layers. The standalone GGG(5)/Pt(1)/YIG(30) film has Hc ≈ 3.3 mT at 300 K whereas GGG//YIG(40) has ≈ 0.01 mT (Fig. S4c, d, p. 25), which supports the T-YIG being the high-Hc layer.

**Literature.** No source is cited for the effect.

**Alternatives.** The coercivity increase of T-YIG may come from pinning at the Pt particles or from a more defective T-YIG microstructure; the paper itself attributes the larger switching fields of the devices to "induced pinning centers" (p. 11). This is an ordinary explanation of larger coercivity, and it is the same mechanism that the paper blames for the degraded layers in earlier junctions (see C-06, F-02). Nothing in the paper excludes it.

**Strongest reading.** At t_Pt = 1 nm the Pt nanoparticles produce a second, higher-field switching step, assigned to the T-YIG on the basis of reference films, which makes a field-accessible AP-like state possible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. S4c, d; p. 11
- **Would settle it:** Hc(t_Pt) for more Pt thicknesses (including > 1 nm), and a layer-resolved measurement of which layer carries the high-field step (e.g., a stack where B-YIG is replaced by a non-magnetic layer).
- **Summary:** A threshold effect at t_Pt ≈ 1 nm is shown; "precisely" and "finely tuned" are not, and the mechanism is not isolated.

### B-04: AP states at t_GGG = 5, 6 and 7 nm

**Check.** Fig. 2b (t_Pt = 1 nm): for 5 and 6 nm the loops show a sharp step near ±0.2 mT followed by a second transition ending near ±1.3 mT. For 7 nm the second transition is gradual and extends to about ±3-4 mT with no plateau; an AP-like intermediate state is inferred from the first step. The caption's "confirming the effectiveness of Pt nanoparticles in tuning the coercivity of the T-YIG layers" for each GGG thickness compares with Fig. S3 (8-16 nm only). The AP states themselves are seen as distinct switching events, which is enough for the claim as a statement about the existence of AP configurations; M has no plateau at the AP value in any of the loops.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two-step loops for 5, 6 and 7 nm in Fig. 2b support AP-like states; the 7 nm loop has no plateau.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
