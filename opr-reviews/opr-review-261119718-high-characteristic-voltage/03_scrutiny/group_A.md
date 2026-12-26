# Group A: Fabrication and junction writing

Re-read before this group: Sec. II-A and II-B (pp. 2–3), Fig. 1 (rendered at 100 dpi).

### A-01: Film growth

**Check.** A standard route for YBCO on CeO2-buffered sapphire with an in situ Au cap, with growth references [17], [18]. No XRD or thickness measurement is shown, but Fig. 2 shows a metallic normal state, a ratio ρ(300 K)/ρ(100 K) of 2.6 and a sharp transition near 88 K, as expected for such films. The record of the procedure is what the claim needs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Beam diameter about 0.5 nm

**Check.** The edge scan and the burned-spot image are described but not shown (P-23). A sub-nanometre probe is the established performance of the He microscope: the first He-FIB junction paper reports a "500-pm-diameter focused beam" [C-001]. The claim is a routine statement of instrument performance, and nothing in the paper conflicts with it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Barrier width follows from the beam profile

**Claim (verbatim).** "This step sets the junction geometry, because the barrier width and uniformity follow from the beam profile." (Sec. II-B, p. 2)

**Internal evidence.** No measurement of the barrier width is given. The paper later takes the barrier to be "about 1 nm long" (Sec. III-B) without derivation.

**Literature.** Earlier work from the same laboratory says the damage region is set by lateral straggle as well as by the beam: the 2015 preprint stresses that "lateral straggle of defects must be minimized" and thins the film to 30 nm so that the ions pass through [C-001]; Cho, Li and Cybart take the barrier length as 3 nm from simulations and give straggle of about 3 nm [C-004]; the same group's 2026 paper says prior work "established the barrier width to be < 3 nm" [C-003]. The film here is 40 nm, thicker than in [C-001].

**Alternatives.** Barrier width set mainly by straggle within the 40 nm film (several nm, larger than the 0.5 nm beam), with focus affecting it only partly.

**Standard practice.** A statement of barrier width normally rests on a simulation (for example SRIM) for the actual film thickness, or on microscopy (P-38). Neither is given.

**Strongest reading.** Good focus narrows the irradiated line and helps uniformity; the barrier width is set by the beam profile together with lateral straggle in the film.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II-B; C-001; C-004
- **Would settle it:** a straggle simulation for 35 keV He in 40 nm YBCO on CeO2/sapphire at 500 ions/nm, or TEM of a written barrier.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (via A-03), A-03 (relevant to E-02)
- Registry changes made in this phase: none
