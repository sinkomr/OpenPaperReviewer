# Group E: Terrace-width dependence

### E-01: Wider terraces "frequently" reach zero resistance

**Claim (verbatim).** "Experimentally, we frequently observe that films grown on substrates with larger step-terrace widths (corresponding to smaller miscut angles) more readily reach zero resistance." (p.4)

**Internal evidence.** Four samples are shown (Fig. 5). No count of films, substrates or the fraction reaching zero per width range is given (P-25).

**Literature.** C-004 found step-induced tails in five YBCO samples on 0.5° substrates, a comparable but different system.

**Alternatives.** Substrate batch, film composition or thickness, growth run and anneal duration could covary with miscut; not reported (P-26).

**Standard practice.** A statement of frequency needs the number of samples behind it (P-25).

**Strongest reading.** In the four samples shown, the two widest-terrace films reach zero resistance and the two narrowest do not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; p.4 para 8
- **Would settle it:** a table of all films with terrace width, composition, thickness and whether zero resistance was reached.

### E-02: The four Fig. 5 samples

**Check.** Fig. 5e,f: both configurations reach ~0 (the 540 nm red curve only at the lowest temperatures, ~3 K); Fig. 5g: red still ~0.15 at the lowest temperature; Fig. 5h: no transition, upturn at low T. The zero-resistance resolution is not stated (P-10), and the terrace widths have no uncertainty (P-27); the 120 nm width was read from AFM taken after an extra anneal (caption). These limit precision but not the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Comparable crystallinity and same anneal

**Claim (verbatim).** "despite exhibiting comparable or even better crystallinity as indicated by X-ray diffraction (XRD, Figure S5) and undergoing the same post-growth ozone anneal protocol3." (p.4)

**Internal evidence.** XRD is in Fig. S5, not supplied. "Same protocol" is asserted; ref 3's protocol ends annealing at resistivity saturation, so the anneal is adaptive and its completeness per sample is a measured quantity the paper does not report.

**Literature.** Ref 3 (C-002) shows incomplete annealing gives "broad and incomplete" transitions, the main alternative this control must exclude.

**Alternatives.** Different oxygen content at equal protocol; different thickness or composition; a symmetric θ–2θ scan would not detect in-plane strain relaxation or small secondary-phase fractions (P-24).

**Standard practice.** Thickness, composition, strain (RSM) and anneal endpoint for each Fig. 5 sample (P-23, P-26).

**Strongest reading.** Not assessable without S5.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p.4; Fig. S5 not supplied; C-002
- **Would settle it:** Fig. S5 plus each sample's thickness and anneal-saturation record.

### E-04: Strong dependence on average terrace width (headline)

**Claim (verbatim).** "Transport measurements further reveal a strong dependence of transition characteristics — and even the occurrence of superconductivity itself — on average terrace width." (Abstract)

**Internal evidence.** Four samples, one per width (920, 540, 250, 120 nm), show a monotonic worsening (Fig. 5). Composition of these samples is not stated; widths are nominal, without uncertainty, and the narrowest was measured after an extra anneal. The control for other variables is in the missing S5 (E-03). Abstract's "dependence" implies causation from n = 1 per condition.

**Literature.** Consistent with C-004 in kind. Ref 3 and ref 4 tie transition quality to annealing and crystallinity (C-002, C-008).

**Alternatives.** Anneal completeness, thickness, secondary phases, substrate surface quality (higher miscut substrates can also have step bunching or different termination), any of which could covary with miscut across four films. The complete absence of superconductivity at 120 nm terraces, roughly 40–70 times ξab (120/3 = 40 to 120/1.7 ≈ 70), is not obviously explained by weak links between superconducting terraces, and the paper itself needs an additional argument (E-05, E-07).

**Standard practice.** Several samples per width and reported film parameters (P-25, P-26).

**Strongest reading.** In a four-sample series, transition quality worsens monotonically as nominal terrace width decreases.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 5 caption; p.4 para 8
- **Would settle it:** several films per miscut grown and annealed together (or on one substrate with a graded miscut), with thickness, composition and anneal endpoint reported.

### E-05: Narrow terraces form a fragmented weak-link network

**Claim (verbatim).** "narrow terraces (larger miscut angles) form a dense and fragmented network of weak-link segments, in which cross-talk between neighboring step edges more effectively disrupts global superconducting percolation and destroy the zero-resistivity state." (p.4)

**Internal evidence.** Meandering steps are shown only in Fig. S6 (not supplied); the network and "cross-talk" are not imaged or modelled. The finite-element model uses straight stripes.

**Literature.** Ref 29 shows step-induced defects (C-003), not their network topology.

**Alternatives.** Same as E-04.

**Standard practice.** A percolation simulation with measured meandering step maps would test it (P-33).

**Strongest reading.** A plausible hypothesis for E-04.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4 para 9; Fig. S6 not supplied
- **Would settle it:** simulations on AFM-derived step networks for each terrace width.

### E-06: STEM shows ~10 nm interfacial roughening

**Check.** "STEM measurements reveal" is stated with no figure reference; Fig. 2g shows one step, not a ~10 nm roughening period. Asserted without evidence shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4 para 9
- **Would settle it:** the STEM images and the length-scale analysis.

### E-07: Superconductivity suppressed locally in the narrowest-terrace film

**Claim (verbatim).** "we suspect that the fragmented network appears sufficiently dense that superconductivity is suppressed not only at the mesoscopic percolation level but even locally within individual patches or islands." (p.4)

**Internal evidence.** One sample (Fig. 5h) with no transition. No local probe (e.g. mutual inductance, which would also see isolated superconducting islands; local spectroscopy) is reported. Explicitly hedged ("we suspect").

**Literature.** Ref 32 (inverse proximity) not opened.

**Alternatives.** The film may simply be non-superconducting for another reason (oxygen, phase, strain relaxation) despite "same protocol" (E-03).

**Standard practice.** Mutual inductance or magnetometry on this film (P-11).

**Strongest reading.** The film shows no resistive transition down to ~2 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5h; p.4 para 9
- **Would settle it:** a diamagnetic measurement on the 120 nm film.

### E-08: Comparable domain length scale in bulk infinite-layer nickelates

**Check.** Ref 33 (C-009, full text) reports 3D block-like structural domains from intersecting defects that disrupt continuity in non-superconducting bulk Nd0.8Sr0.2NiO2, and interstitial oxygen. No ~10 nm length scale was found in its text (figures not inspected), so "comparable length scale" is only partly confirmed. The claim is hedged ("potentially").

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** the domain size quoted from ref 33.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04 (G-01, G-04, G-05)
- Registry changes made in this phase: none
