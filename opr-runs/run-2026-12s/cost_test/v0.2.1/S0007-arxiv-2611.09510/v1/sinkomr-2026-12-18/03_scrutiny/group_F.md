# Group F: Regime map and headline conclusions

### F-01: WAL regime 80–90 K

**Check.** The regime is defined by where HLN fits: two temperatures (82, 90 K) are shown for B08D (Fig. 2f–g). For B18 the SI gives the WAL window as 100–110 K (p. 12), while the SF form is fitted at 90–100 K. In T/Tc the windows are 1.23–1.35 (B08D) and 1.31–1.44 (B18), but the SF and HLN assignments overlap at T/Tc 1.23–1.31 (D-03). The window is a statement about fit success, not an independently determined crossover.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; p. 12
- **Would settle it:** the full set of fits at every measured temperature with a common model
- **Summary:** the regime boundary follows the choice of fit function and differs between samples

### F-02: BKT regime between T_BKT and Tc

**Check.** For B08D this is 39.9–66.5 K, a gap of 26.6 K (B-11); no MC or I–V analysis is made inside it, and Table S3 gives T_BKT = 33 K and Tc0 = 74 K. The label follows from the two fitted numbers and is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; Table S3
- **Would settle it:** I–V on B08D
- **Summary:** a label from two fit parameters, one extrapolated

### F-03: quasi-2D treatment

**Check.** The argument is that ℓφ ≈ 277 nm is much larger than the film thickness (p. 4). That criterion applies to interference corrections, and the same fits give ℓφ = 27.5 and 34.8 nm at 82 and 90 K (Fig. 2f–g), comparable to the 35 nm thickness, in the window where the 2D HLN form is used. For fluctuations the relevant lengths are the Ginzburg–Landau length and the layer coupling; BSCCO's anisotropy makes 2D fluctuation forms common, but the paper does not argue it. The quoted τφ ≫ τ (2.4e-10 against 1.8e-15 s) is the condition for interference to exist, not for dimensionality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2f–g
- **Would settle it:** the fluctuation-length versus thickness argument, and field-orientation dependence
- **Summary:** the dimensionality argument uses the wrong length, and ℓφ is about the thickness where the 2D HLN form is used

### F-04: quasi-2D transport demonstrated via BKT

**Internal evidence.** The only BKT evidence beyond R(T) fits is the I–V of B18 (B-09). [41] says the α = 3 crossing has no particular significance in disordered films and nonlinear I–V alone does not demonstrate BKT (C-005). [24] finds T_BKT in a 3.5 nm film with a stiffness measurement and warns about heating in the nonlinear range (C-016); the paper has no stiffness measurement or heating check. The film is 35 nm thick, polycrystalline with mixed orientation (A-01, A-02). The authors' strongest reply is that two probes of one film agree (Fig. 1d, 1f) and that [41]'s own α = 1 test may pass: α falls to about 1.1 at 76 K and about 1.02 at 80 K (Fig. 1f, 400 dpi), against R ≈ 0 below about 70–72 K (Fig. 1d), a ratio of about 1.1, which is the value [41] finds for its BKT-like NbN film (Tc^α ≈ 1.1 Tc) and far from the 1.8 of its inhomogeneous interface (C-005). That answers the inhomogeneity objection in part and is why the narrower form ("compatible with", B-12) stands; it is one sample with no uncertainty, no stiffness or heating check, and the paper does not make the comparison, so "demonstrate" is still not supported.

**Alternatives.** Inhomogeneous transition, current heating.

**Strongest reading.** In one film the R(T) foot and the I–V exponent are compatible with 2D vortex physics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d–f; C-005; C-016
- **Would settle it:** the α = 1 temperature against the zero-resistance Tc, a stiffness or sharp-jump test, and a repeat on a second film
- **Summary:** compatibility in one film; "demonstrate" is stronger than the tests

### F-05: SF dominate the MC across the transition regime

**Internal evidence.** The SF form is fitted to three temperatures of one sample (68, 72, 78 K) and to B18 at 80–100 K (Fig. S2). Below 66.5 K, down to 40 K (the BKT band of Fig. 2h) and in the sub-Tc part of Fig. 2a, no MC analysis is given, and the paper itself attributes that range to vortex phase fluctuations (p. 6; p. 12). The fit's amplitude depends on a free C above 1 at 68–72 K (C-04), WL is not included, the equations come from [5], which fitted SF and WL jointly and found a crossover from SF to WL over about 1.0–1.4 Tc (C-011). Only the AL term has a theory-fixed amplitude, and it accounts for under 1 % of the 68 K signal if the printed ΔG is a sheet conductance, and under about 2 % for any length-to-width ratio above 0.3 (C-04). The abstract's "across the transition regime" is wider than 68–78 K.

**Literature.** C-010 and C-011 give the equations; neither treats a cuprate or gives a validity test near a cuprate's resistive transition.

**Alternatives.** Tc inhomogeneity, vortex flux flow below Tc.

**Strongest reading.** For B08D at 68–78 K, the MC has the AL+MT field dependence with free amplitude, consistent with fluctuations being a main contributor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d; Fig. 2h; p. 6; C-010; C-011
- **Would settle it:** a joint SF+WL fit with constant D and tabulated parameters at every temperature from 60 to 100 K on at least two films, and a test of the inhomogeneity alternative
- **Summary:** shape agreement at three temperatures; the range, amplitude and alternatives are not covered

### F-06: WAL-like cusp well described by HLN above Tc

**Internal evidence.** The descriptive part ("well described by the HLN model", p. 6) is supported at 82 and 90 K (D-01). The attribution to a WAL signature is not (D-03): parameter trends (α′ 0.85 to 0.15, ℓφ rising with T), no SF fit at those temperatures, SF reported to about 1.4 Tc in Bi-2212 (C-006, C-008), the same T/Tc range fitted by SF in B18, ℓφ ≈ thickness, and a control that does not address the window (D-08). The abstract's "where SF does not exist" is asserted from the failure of one SF fit at 80 K (D-06) and from absence of the SF term from the fits above it. In B18 the cusp assigned to WAL is at 110 K with α = 0.58 (Fig. S2a), which is close to the single-channel value and is the strongest piece of support for the claim, though SF are still said to be absent only by assertion.

**Alternatives.** SF tail; Tc inhomogeneity.

**Strongest reading.** An HLN-shaped cusp of order µS appears at 82–90 K in B08D and at 110 K in B18; it is not shown to be quantum interference.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 2e–g; Fig. S2; p. 2; C-006; C-008
- **Would settle it:** a joint SF+WAL fit (Eq. 8) and a field-orientation test
- **Summary:** HLN describes the shape; the quantum-interference attribution is not distinguished from an SF tail

### F-07: magnetotransport primarily governed by SF and vortex dynamics; interference subordinate

**Internal evidence.** The SF part rests on F-05 (Partially Supported); the vortex-dynamics part has no MC analysis, the R(B) data below 66.5 K being shown only as normalized curves (Fig. 2a) and for B06C without fits (Fig. S4); the "narrow precursor" role of interference rests on F-06 (the attribution at 80–90 K). The control (D-08, D-09) does not discriminate. The paper's samples differ in all their temperatures by up to 25–30 K (Tc 76.19 and 66.5 K; T_BKT 66.85 and 39.9 K; G-04), and the third sample has no analysis (G-05). For a tier-3 claim of this reach the tests aimed at the ordinary explanations (inhomogeneity, SF in the 80–100 K range) are absent (P-11). The authors' strongest reply is the Conclusion (p. 7), which states a weaker form: the approach to superconductivity is "governed primarily by SF rather than by only quantum interference". The three-temperature fit and the 82–90 K cusp support that form better than the abstract's "establish ... at most a subordinate, non-universal role"; the abstract is the headline form and is what is judged, so the rating stays Major.

**Strongest reading.** In B08D, at 68–78 K, the MC has the form expected for fluctuations; at 82–90 K a µS-scale cusp is HLN-shaped; the MC below Tc is not analysed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05, F-06
- **Basis:** paper: Fig. 2; Fig. S4; Fig. S5; p. 6
- **Would settle it:** the joint SF+WL analysis over 40–110 K on at least two films, and a same-batch non-superconducting control at the same temperatures
- **Summary:** the grand statement outruns a three-temperature fit and an unanalysed sub-Tc range

### F-08: results motivate theory prioritizing SF over interference

**Check.** A recommendation, not a measurement. The abstract says to prioritize SF and pairing excitations "over quasiparticle interference"; the conclusion says to prioritize their interplay "rather than treating the two on equal footing", which are not the same instruction. It follows from F-07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-07
- **Basis:** paper: abstract; p. 7
- **Would settle it:** the evidence behind F-07
- **Summary:** the abstract and the conclusion word the recommendation differently, and it depends on F-07

## Group F summary

- Verdicts: 0 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05, F-06
- Registry changes made in this phase: F-08 changed from headline to non-headline (a recommendation that follows from F-07); the extraction's headline table drops H-8 for the same reason
