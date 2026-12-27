# Group A: Device and superconducting gap

Re-read for this group: pp. 3–5, Fig. 1 (rendered page 4), and ref. 36 (arXiv:2503.16410, opened in this run; see `04_references/ref_36.md`).

### A-01: Gapped region coincides with zero resistance

**Check.** Fig. 1c shows a dark low-bias depletion between VBG ≈ −4 V and −2.2 V, and Fig. 1d shows Rxx at zero on the scale of the plot (0–14 kΩ) over the same range, with grey dashed guides at both ends. The residual resistance is not stated numerically (P-24), but on a kΩ scale the coincidence is plain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Low-energy tunneling gap is tied to superconductivity

**Check.** The coincidence of A-01 and the temperature evolution in Fig. 1e (sharp gap gone by 1–2 K, Tc = 1.1 K at VBG = −3 V) support the link, which reproduces ref. 36's central observation [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Coexisting ~0.1 meV and ~1 meV gaps

**Check.** In Fig. 1e at 0.11 K there is a sharp cusp at zero bias (width of order 0.1–0.2 mV) inside a broader depression with shoulders near ±1.5 mV. Energy resolution (lock-in amplitude, P-30) is not stated, but the two scales are an order of magnitude apart and visibly distinct. Consistent with ref. 36 [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Low-energy gap disappears near Tonset

**Claim (verbatim).** "As the temperature approaches and exceeds the transport critical temperature Tc , the low-energy superconducting gap is rapidly suppressed and disappears near the onset temperature Tonset where superconductivity is fully suppressed" (p. 5)

**Internal evidence.** Fig. 1e shows spectra at 0.11, 1, 2, …, 8 K only. Between 0.11 K and 1 K the zero-bias dip rises from ~1.0 to ~2.3 µS and the cusp is largely gone at 1–2 K. No spectrum lies between 0.11 and 1 K, and Tonset at VBG = −3 V is not given in the main text; the closer comparison is in Extended Data Fig. 1, which was not supplied.

**Literature.** Ref. 36 reports the same behaviour in its device [C-001].

**Alternatives.** Thermal broadening alone also fills a gap of ~0.1 meV by 1 K (3.5kBT ≈ 0.3 meV at 1 K), so Fig. 1e cannot by itself distinguish disappearance of the gap from thermal smearing; the coincidence with Tonset is what would, and it is in the missing figure.

**Standard practice.** A temperature series with points between base and Tc and an extracted gap or zero-bias value against T, with Tonset marked (P-24). Stated to be in Extended Data Fig. 1.

**Strongest reading.** The sharp low-energy gap is strongly suppressed between 0.11 K and 1–2 K while the higher-energy gap persists.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Extended Data Fig. 1 not supplied
- **Would settle it:** Extended Data Fig. 1 (zero-bias conductance or gap versus T with Tonset marked at VBG = −3 V).

### A-05: High-energy gap persists to 8 K

**Check.** In Fig. 1e the broad depression with shoulders near ±1.5 mV is still visible at 2–5 K and has nearly vanished by 7–8 K. "Nearly unperturbed until about 2 K" is a reasonable reading of the 1 K and 2 K curves away from zero bias.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Low-energy V-shaped spectrum is a nodal gap

**Claim (verbatim).** "Such behaviors are consistent with previous observations36 and show that the low-energy V-shaped spectrum corresponds to a nodal superconducting gap in MATTG." (p. 5)

**Internal evidence.** In this paper the support is the V shape of the 0.11 K spectrum (Fig. 1e) and its link to SC (A-02). The further nodal signatures (linear-T filling, Volovik effect) are stated to be in Extended Data Figs. 1–2, not supplied (A-07).

**Literature.** Ref. 36 [C-001] reports a V-shaped low-energy gap with linear gap filling in T and B, and a square-root B⊥ dependence of the zero-bias conductance below Bc⊥ ≈ 0.04 T, which it describes as "consistent with a nodal order parameter". The source thus supports nodality as the favoured reading, stated with the hedge "consistent with". Refs. 33 and 37 also report V-shaped gaps in twisted trilayer (records only; not opened).

**Alternatives.** A V-shaped spectrum can also come from a fully gapped but strongly anisotropic or spatially inhomogeneous gap broadened by Dynes-type pair breaking; the paper itself grants "quasi-nodal" states (p. 13). The Volovik √B dependence discriminates better, but its evidence for this device is in missing material.

**Standard practice.** Several independent signatures in the same device (spectral shape, T dependence, B dependence) with fits that compare nodal and gapped-anisotropic forms (P-13, P-28).

**Strongest reading.** The low-energy spectrum is V-shaped and tied to SC, as in ref. 36, which supports a nodal or near-nodal gap; "nodal" rather than "strongly anisotropic with small minima" is not discriminated by the data shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-001
- **Would settle it:** Extended Data Figs. 1–2 for this device, with fits of the low-T spectrum to nodal and anisotropic-gapped forms including Dynes broadening.

### A-07: Linear-T gap filling and Volovik effect reproduced

**Claim (verbatim).** "other previously reported evidence for nodal superconductivity36 is also reproduced in this device, including the linear temperature-dependent gap filling behavior and the Volovik effect…" (p. 5)

**Internal evidence.** None in the PDF: the evidence is in Extended Data Figs. 1 and 2, which were not supplied with the arXiv version.

**Literature.** Ref. 36 reports both behaviours in another device [C-001].

**Alternatives.** Not assessable without the data.

**Standard practice.** Show the data in the same device (P-36).

**Strongest reading.** Not assessable.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Extended Data Figs. 1–2 not supplied
- **Would settle it:** Extended Data Figs. 1 and 2.

### A-08: Tilt compensation keeps |B⊥| < 1 mT

**Claim (verbatim).** "We compensate for the possible tilting of the sample by applying a small calibrated perpendicular magnetic field B⊥ , ensuring that the B⊥ component is smaller than 1 mT at each B∥ and θB data point" (p. 6)

**Internal evidence.** The procedure and calibration data are in Methods and Extended Data Fig. 3, not supplied. The main text does not state how the residual was determined (e.g. by a Hall sensor, by the sample's own Hall signal, or by maximising a superconducting property).

**Literature.** Ref. 40 [C-002] describes a similar compensation in MATBG.

**Alternatives.** If the residual is not < 1 mT at every angle, a misalignment fixed in the magnet frame gives an out-of-plane component ∝ cos(θB − θ0), whose magnitude has two-fold symmetry, which is exactly the symmetry reported. Whether a ≤ 1 mT residual is harmless depends on dG/dB⊥ at mT fields; with the √B⊥ (Volovik) behaviour of ref. 36 and Bc⊥ ≈ 0.04 T there, 1 mT is √(1/40) ≈ 16% of the way to the zero-bias conductance reached at Bc⊥ (reviewer's estimate from ref. 36's stated form). The paper's own Fig. 3d answers much of this indirectly: η stays at 9–12% with B⊥ = 30–120 mT applied, where the sensitivity to a ±1 mT residual is an order of magnitude smaller (see B-01). That argument is the reviewer's; the paper does not make it.

**Standard practice.** Field calibration described, with the residual B⊥ measured and its effect on G(V=0) bounded (P-5, P-34).

**Strongest reading.** A tilt-compensation procedure was used; its accuracy cannot be checked here.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; Methods and Extended Data Fig. 3 not supplied
- **Would settle it:** Extended Data Fig. 3 and the calibration method, with G(V=0) versus small B⊥ at B∥ = 0.7 T in this device.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-02, A-06, A-07, A-08
- Registry changes made in this phase: none
