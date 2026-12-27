# Phase 3, Group C: Se M4,5 edge

Passages re-read: pp. 7–9, Fig. 3 (panels cropped at 300 dpi), SI pp. 18–20, Figs. S3b, S5.

### C-01: Features at 56.5 (+), 58.1 (−), 59.3 (−) eV; later 57.5 (+)

**Check.**
- Fig. 3a shows a positive band at ≈ 56.5 eV from t0, strongest below ~0.8 ps.
- There is a weaker negative band at ≈ 58.1 eV at early delays, and a persistent negative band at ≈ 59.3 eV.
- A weak positive feature at ≈ 57.5 eV grows over ~1 ps.
- The Fig. 3b lineouts (0.07 and 2.3 ps) show the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The four features and their evolution are visible in Fig. 3a and 3b.

### C-02: Spin–orbit assignment of the four features

**Check.**
- Spacings: 56.5 → 57.5 eV is 1.0 eV, and 58.1 → 59.3 eV is 1.2 eV.
- VB→CB separations are 1.6 eV (3d5/2) and 1.8 eV (3d3/2). These are compatible with the gap given the 0.25 eV broadening and feature overlap.
- The BSE hole and electron spectra (Fig. 3c, S5a, S5b) place hole features at ≈ 55.5–57.5 and electron features at ≈ 58–60.5 eV, consistent with the assignment.
- Caveat: 57.5 eV (3d3/2 → VB) and 58.1 eV (3d5/2 → CB) lie only ≈ 0.6 eV apart, so they overlap (relevant to D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c, S5
- **Summary:** The spin–orbit pairing and VB/CB assignment are consistent with the spacings and the BSE spectra; features 57.5 and 58.1 eV overlap.

### C-03: Se 3d spin–orbit spacing ~1 eV, citing ref. 36

**Claim (verbatim).** "The Se M4,5 edge consists of … transitions from two spin-orbit separated Se 3 core levels, 3d3/2 and 3d5/2, with ~ 1 eV energy spacing.36" (p. 8)

**Internal evidence.** The paper also says the spacing "is consistent with our measured and BSE calculated ground-state core-level absorption spectra shown in Figure S3". The ground-state BSE includes the core spin–orbit splitting (Fig. 1 caption).

**Literature.** Ref. 36 (Clancy et al. [C-010], full text read) reports L2,3-edge XAS of Ir and Re 5d compounds. It contains no Se 3d data, so it does not support the cited value.

**Alternatives.** Not applicable.

**Standard practice.** Cite a core-level binding-energy table or Se 3d photoemission.

**Strongest reading.** A spacing of ~1 eV is consistent with the paper's own ground-state comparison, but the citation is to an unrelated work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. S3; C-010
- **Would settle it:** Replace ref. 36 with a Se 3d binding-energy source.
- **Summary:** The ~1 eV spacing fits the paper's own spectra, but ref. 36 is about Ir/Re L-edges and contains nothing on Se 3d.

### C-04: Holes thermalize at the Se edge

**Claim (verbatim).** "For lineouts following carrier thermalization (Fig. 3b, blue dashed line), BSE state-filling of an electron cutoff energy of 3.1 eV and a hole cutoff energy of 1.5 eV best agree with experiment. … while the holes do thermalize." (p. 8)

**Internal evidence.**
- The positive 3d5/2 → VB feature decays (τ = 0.9 ± 0.2 ps) and a 3d3/2 → VB feature grows at 57.5 eV (Fig. 3d).
- The BSE hole spectra (Fig. 3c top, S5a) show the hole absorption moving from ≈ 55.4 eV (Eh = 3.1 eV) to ≈ 56.7 and 57.5 eV (Eh = 1.5 eV) as holes approach the VBM. This is the observed trend.
- In a state-filling model holes near the VBM absorb at higher photon energy than deep holes, so the shift is the expected signature of hole cooling.
- Cutoffs come from a coarse set with no metric (P-28). At 0.07 ps the Se edge prefers Eh = 2.5 eV, against 3.1 eV at the Re edge (D-02).

**Literature.** As for B-06: sub-ps hot-hole cooling is ordinary [C-006, C-012].

**Alternatives.** The same untested alternatives as B-06 apply: population decay, lattice heating of ≈ 500 K (group B calculation), dispersive reflectivity. The opposite kinetics at 56.5 eV (decay) and 57.5 eV (rise) are what a feature moving up in energy gives. A pure population change would give the same kinetics at both spin–orbit replicas. So the data favour a shift.

**Standard practice.** As for B-06.

**Strongest reading.** The Se hole signal shifts to higher energy within ≈ 1 ps, as the hole-cooling model predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c, 3d, S5a
- **Summary:** The Se hole feature shifts up in energy in ~1 ps, matching the BSE hole-cooling trend.

### C-05: Little to no electron thermalization at the Se edge

**Claim (verbatim).** "This suggests that, like carriers at the Re O2 edge, there is little to no electron thermalization" (p. 8)

**Internal evidence.**
- Both Se lineouts are modelled with Ee = 3.1 eV (Fig. 3b, S5c), and the shape of the ≈ 59.3 eV bleach is similar at 0.07 and 2.3 ps.
- Against this, the Fig. 3d caption states: "The electrons in the CB at ~59.3 eV have a thermalization time constant of 0.8 ± 0.4" (no unit). The trace falls in magnitude from ≈ −2.5 to ≈ −1.4 × 10⁻⁴, a ≈ 40 % change. The p. 9 text calls it "a decrease in electron signal at the M4 edge".
- The paper thus says both that electrons hardly thermalize and that they have a 0.8 ps thermalization time.
- The p. 9 restatement is weaker: "electronic thermalization is not readily resolved at the edge".
- The Se electron model is itself sensitive to Ee (Fig. 3c bottom: ≈ −3.5 → −0.7 × 10⁻⁴ near 59.5 eV from 3.1 to 1.5 eV). So, within the model, the 40 % amplitude decrease is not obviously "no thermalization".
- Ground-state theory misses the measured Se spectrum above 57 eV (A-10), the region of these features.

**Literature.** Heavier band-edge electrons than holes [C-003] make slower electron cooling plausible.

**Alternatives.** The 40 % decrease may be population loss (Auger [C-008], diffusion out of the probed depth), not thermalization. Or it may be electron cooling the model does not capture. The paper does not distinguish them (P-8).

**Standard practice.** One distribution across both edges (P-27); population and line-shape analysed separately.

**Strongest reading.** At the Se edge no change in the electron feature's shape is resolved, while its amplitude falls by ≈ 40 % on ≈ 0.8 ps, of undetermined origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c, 3d and caption; paper: p. 9
- **Would settle it:** A fit separating the amplitude and line shape of the 59.3 eV bleach, with the 0.8 ps decay assigned by a fluence series (Auger is density-dependent, cooling is not).
- **Summary:** The bleach shape is unchanged, but the paper's own Fig. 3d gives a 0.8 ps electron 'thermalization' time and a 40% decrease.

### C-06: The Se edge probes different, higher-energy CBs

**Claim (verbatim).** "Further, this suggests the Se M4,5 edge’s is sensitive to different CBs than the Re edge, as BSE state-filling of electrons at the Re edge agree better with spectra at lower electron cutoff energies (Fig. 3c)." (p. 9)

**Internal evidence.**
- In the state-filling model, Ee fixes which band states are occupied: all CB states between the CBM and Ee (Eqs. S1–S2, SI p. 19).
- That occupation belongs to the band states, whichever core level probes them. Element selectivity enters through the matrix elements and projected DOS that the BSE already contains at each edge.
- If electrons reach 3.1 eV above the VBM, as the Se fit requires (Fig. 3b, S5c), the Re-edge model must use the same occupation. With Ee = 3.1 eV its electron-only spectrum falls below −8 × 10⁻⁴ near 40.5 eV and stays at ≈ −2 to −7 × 10⁻⁴ over 41–43 eV, where the hole spectra are near zero (Fig. 2c, S4b). The Re data never show this.
- No single electron distribution therefore reproduces both edges at one delay.
- The paper calls the cutoffs "phenomenological state-filling cutoff energies that parameterize the modeled spectral sensitivity to hole and electron occupations" (p. 6), not carrier energies (SI p. 19). Read so, per-edge values need not agree, but they then cannot carry the carrier-energy inferences drawn from them (B-07, C-05, D-02, D-07).
- The SI wording, "higher energy electrons are being probed at the Se M4,5 edge due to the element-specific nature of the core-level probe" (p. 19), restates the discrepancy without resolving it (same for holes, D-02).

**Literature.** None; a matter of model logic (P-27, unverified judgement).

**Alternatives.** A CB-response error at one edge (Se above 57 eV, A-10; Re at 40–43 eV), or a non-cutoff distribution. Either changes what the two Ee values mean.

**Standard practice.** One carrier distribution per delay, fitted jointly to both edges.

**Strongest reading.** Fitted separately, the two edges prefer different electron cutoffs. The paper does not show why one distribution cannot fit both.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 3c, S4b, S5b, S5c; paper: pp. 6, 8, 9, 19
- **Would settle it:** One joint fit of both edges with a common Ee(t) and Eh(t), or a demonstration that the Re-edge 40–43 eV electron response is an artefact.
- **Summary:** One electron distribution must serve both edges; Ee = 3.1 eV (Se) contradicts the Re-edge model, and "element-specific probing" does not reconcile them.

### C-07: Se time constants 0.9 ± 0.2 and 0.7 ± 0.3 ps

**Claim (verbatim).** "The feature at ~56.5 eV attributed to a Se 3d5/2 transition to the VB has a time constant of 0.9 ± 0.2 ps (red). The feature at ~57.5 eV associated with a Se 3d3/2 transition to the VB increases in intensity with a time constant of 0.7 ± 0.3 ps (yellow)." (Fig. 3d caption)

**Internal evidence.**
- Fig. 3d shows three fitted traces.
- The 3d5/2 hole trace falls from ≈ 2.2 to ≈ 1.0 × 10⁻⁴, a change well above its scatter.
- The 3d3/2 rise is ≈ 0.7 × 10⁻⁴ against point-to-point scatter of ≈ 0.4 × 10⁻⁴, about 2σ per point, so it is weakly defined.
- The fit model, IRF, energy windows and meaning of ± are not stated (P-3, P-9, P-23).
- The two features overlap with the 58.1 eV electron bleach (C-02).

**Alternatives.** The window at 57.5 eV may include the decay of the overlapping 58.1 eV bleach (D-03).

**Standard practice.** Stated windows, fit function and uncertainty definition; a global fit.

**Strongest reading.** Time constants of the order of 1 ps are shown for both features. The precision quoted is not demonstrated, particularly for the 3d3/2 rise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** The fit function, windows and uncertainty definition, plus a global fit across 56–60 eV.
- **Summary:** ~1 ps kinetics are visible, but the 3d3/2 rise is only ~2× the point scatter and the fit procedure is unstated.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06 (D-02, D-04, D-07, D-08)
- Registry changes made in this phase: C-04 and C-05 texts re-cut so that C-04 is the hole part and C-05 the electron part of p. 8; C-05 depends on C-02 and B-07
