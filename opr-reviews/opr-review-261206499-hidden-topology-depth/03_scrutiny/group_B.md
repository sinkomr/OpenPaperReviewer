# Group B: Two bubble states at zero DMI

Re-read before writing: Sec. II C (p. 3), Sec. III A (pp. 5–6), Figs. 1–3, Table II (page images viewed at 110 dpi).

### B-01: the two states have very similar mz profiles

**Claim (verbatim).** "Despite being reached from different initial magnetization ansätze, the two states have very similar out-of-plane magnetization profiles." (Sec. III A, p. 5; abstract: "nearly identical")

**Internal evidence.** Fig. 1(a–c) and 1(g–i) show mz maps of the same size and polarity at three depths. Fig. 3(c) and 3(f) show line scans whose mz plateaus and wall positions (about ±64 nm) coincide to within the plotted resolution. The type 2 core in Fig. 1(i) is slightly less circular near the top surface. The normal-incidence X-ray images (Fig. 8a,b) agree.

**Literature.** That type 1 and type 2 bubbles share an mz profile is the standard bubble-literature picture (Sec. I, [34], [37] [C-010, unverified]). Not opened in this run; not needed for the verdict.

**Alternatives.** None needed: this is a statement about two simulated fields that the figures show directly.

**Standard practice.** A quantitative difference metric (e.g. the rms difference of mz) would be good to have; it is optional.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 3(c,f), 8(a,b)

### B-02: the type 2 wall has Bloch-line-like interruptions

**Claim (verbatim).** "the type 2 wall contains localized interruptions … consistent with Bloch-line-like defects." (Sec. III A, p. 5)

**Internal evidence.** Fig. 1(j–l) shows the in-plane angle of the type 2 wall with sectors where the hue jumps, and the colour does not cycle through the full wheel around the wall in the central layer (k). Fig. 3(e) shows my of the same sign at both wall crossings along x, which is what a wall with a net in-plane direction (two Bloch lines) gives. The two pieces of evidence agree. The paper does not locate the lines quantitatively (e.g. by the azimuth at which φip jumps, or by vorticity density).

**Literature.** A type 2 bubble with two Bloch lines is standard (Sec. I, [34], [37] [C-010, unverified]); not opened, not needed.

**Alternatives.** The "interruptions" could be smooth but rapid rotations rather than lines. "Bloch-line-like" already hedges for this.

**Standard practice.** Locating the Bloch lines and their extent through z would strengthen it (optional).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(j–l), Fig. 3(e)

### B-03: two distinct locally stable (metastable) configurations

**Claim (verbatim).** "Relaxation from the skyrmion and cylindrical ansatz yields two distinct locally stable configurations, referred to here as the type 1 and type 2 bubbles, respectively." (Sec. II C, p. 3; abstract "two metastable bubble states")

**Internal evidence.** The evidence is that each state persists after OOMMF energy minimisation and that both lie above the uniform state (Table II). The paper does not give the minimiser, its stopping criterion, the residual torque, or a stability test (small random perturbation and re-relaxation, a different solver, or a finer mesh). For the type 1 bubble this is the ordinary standard of the field and the result is expected (dipolar-stabilised bubbles at this field and Keff are well known; D-07). The type 2 state is different. Its layer-resolved Q (Fig. 2) is about 0 in the eight interior layers and about 1 in the outermost layer at each surface. For a continuous magnetization with a uniform background, the in-plane Q of a layer can change with depth only through a point singularity (a Bloch point) [C-009]. The type 2 state as simulated therefore very probably contains two Bloch points, one near each surface, between the first and second computational layers. The paper does not mention them. On a finite-difference mesh, Bloch points are known to be pinned by the lattice, so whether this state is a local minimum of the continuum energy, or one held in place by 5 nm cells, is the open question.

**Literature.** Birch et al. describe skyrmion tubes whose winding is removed by "a pair of Bloch points (C+ and C-), which unwind the SkT" [C-009]: a change of winding along a tube goes with Bloch points. That mesh pinning of Bloch points also applies here is reasoning, not a checked source. No source was opened that shows it for this geometry.

**Alternatives.** (1) The type 2 configuration is a saddle or a very slowly relaxing state that the minimiser stopped on. (2) The surface Bloch points are mesh-pinned, so the state is stable only on this mesh. Nothing in the paper excludes either.

**Standard practice.** P-20 and P-22: a stated convergence criterion, a perturbation test, and a mesh-refinement test for states with singularities. None reported.

**Strongest reading.** Both states persist after energy minimisation on the 1×1×5 nm³ mesh. The type 1 bubble is very probably metastable in the continuum model too. For the type 2 state, continuum metastability is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II C; Fig. 2; Table II; C-009
- **Would settle it:** re-relaxing the type 2 state after a small random perturbation on a mesh with finer z cells (e.g. 1–2.5 nm), stating the convergence criterion, and locating any Bloch points.

### B-04: excess energies 2.54×10⁻¹⁹ J and 3.74×10⁻¹⁸ J

**Check.** From Table II: 2.562700×10⁻¹⁵ − 2.562445×10⁻¹⁵ = 2.55×10⁻¹⁹ J; with seven-figure rounding of each total the difference lies between 2.540 and 2.560×10⁻¹⁹ J, so 2.541×10⁻¹⁹ J is consistent. 2.566182 − 2.562445 = 3.737×10⁻¹⁸ J, as stated. The excesses are 10⁻⁴ and 1.5×10⁻³ of the totals. Convergence of the energies is not shown (see B-03), but the reported arithmetic is consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: type 1 is energetically favoured over type 2

**Check.** Type 2 lies 3.48×10⁻¹⁸ J above type 1, about 14 times the type 1 excess. A gap that size is unlikely to be reversed by minimiser tolerance, although the mesh dependence of the type 2 energy (B-03) is not tested. The ordering also agrees with type 2 carrying extra Bloch-line (and probably Bloch-point) energy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: type 1 has Q ≈ 1 in every layer

**Check.** Fig. 2 shows type 1 Q between about 0.98 and 1.0 in all ten layers. Eq. (4) is the standard definition, and the value is what a continuously wound wall with an oppositely magnetized core gives. Fig. 1(d–f) shows the full colour cycle at each depth.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: type 2 has Q ≈ 0 over most of the interior

**Check.** Fig. 2 shows type 2 Q ≈ 0.00–0.03 at z = 7.5–42.5 nm (eight layers). The statement matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: the Q suppression comes from the segmented wall

**Claim (verbatim).** "This behavior is consistent with the segmented domain-wall structure observed in Fig. 1(j)–(l), for which contributions from regions with different local winding largely cancel." (Sec. III A, p. 6)

**Internal evidence.** In the interior layers, Q ≈ 0 coincides with the interrupted wall in Fig. 1(k) and the same-sign my in Fig. 3(e). A wall whose in-plane moment does not wind (two Bloch lines of opposite winding) gives Q = 0 for a reversed-core bubble. That is a topological identity, so "consistent with" is the right strength.

**Literature.** Standard bubble theory ([34], [37] [C-010, unverified]). The identity follows from Eq. (4) and needs no outside source.

**Alternatives.** None that would give Q ≈ 0 with a uniform background and an oppositely magnetized core other than a non-winding wall.

**Standard practice.** Adequate for a statement of consistency.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(j–l), 2, 3(e)

### B-09: Q rises to about 1 in the outermost layers

**Check.** Fig. 2 shows type 2 Q ≈ 0.98 at z = 2.5 nm and 47.5 nm. The statement matches the figure. What the paper does not say is that a depth change in layer Q requires Bloch points (see B-03, A-05). That bears on B-03 and on how "hidden topology" is described, not on this observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: my changes sign across the type 1 bubble but not across type 2

**Check.** Fig. 3(b) shows my ≈ +1 at x ≈ −64 nm and ≈ −1 at x ≈ +64 nm for type 1; Fig. 3(e) shows my ≈ +1 at both walls for type 2. The paper rightly adds that one line scan does not by itself fix the topology.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 9 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (G-01, F-06, H-03), B-03 (D-07, H-01), B-06, B-07 (H-03)
- Registry changes made in this phase: none
