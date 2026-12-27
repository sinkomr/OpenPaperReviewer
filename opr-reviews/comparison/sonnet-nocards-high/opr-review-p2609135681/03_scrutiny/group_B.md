# Group B: Superconducting transition, upper critical field and coherence length

### B-01: Suppression and broadening shown; 'dirty-limit curvature' conflicts with the later WHH conclusion

**Check.** Fig. 4a shows R/R(4.5 K) curves moving to lower temperature and broadening with field, which supports the first sentence. The second sentence says the curvature is that expected for a dirty-limit superconductor, while the paper concludes in the abstract and Sec. IV that the dirty-limit (WHH) form does not describe the curvature (B-02). The two statements are not reconciled.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; paper: Sec. III p3-4

### B-02: Power law fits slightly better over 2-3 K; spin terms and uncertainties absent; 'BCS' mislabelled

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; Sec. III p3-4, Fig. 4b, Eqs. 1-3)

**Internal evidence.** Three one-sample fits to Hc2(T) between about 2.0 and 3.05 K (T/Tc above 0.6) are compared by R-squared alone: 0.968, 0.983, 0.999. No residuals, parameter uncertainties or penalty for the free exponent are given (the WHH curve has one adjustable quantity, the slope at Tc; Eq. 3 has at least two). The Eq. 1 curve is described in the paper itself as the thermodynamic critical field of a type-I superconductor and a Gorter-Casimir interpolation, not as a BCS prediction of Hc2(T), so labelling it 'the standard BCS model' in the abstract misdescribes what was tested. The WHH curve used is the orbital-only form (Eq. 2) although ref 26, which the paper cites for it, is the spin and spin-orbit paper. For Tc of about 3.05 K the weak-coupling Pauli limit is 1.84 Tc = 5.6 T (recomputed; C-008), below the orbital-only extrapolations of 10.9 T and 13.0 T and below the free-exponent 6.4 T. Spin-paramagnetic limiting would flatten Hc2 at low T just as the free exponent n = 3.47 does. The text itself says the WHH form 'performs better' and is 'consistent with dirty-limit orbital pair breaking'.

**Literature.** C-008 gives the weak-coupling Pauli limit as 1.84 Tc. The same group's TiN paper (C-002) uses WHH with the 0.69 Tc |dHc2/dT| relation near Tc, not a free exponent.

**Alternatives.** Pauli paramagnetic limiting or spin-orbit scattering (not tested); a distribution of Tc in an inhomogeneous film, which changes the curvature of the midpoint-defined Hc2; a field-dependent definition of the transition midpoint (R normalized at 4.5 K).

**Standard practice.** Fit WHH with spin-orbit and Maki parameters; show the fits with uncertainties and residuals; extend the data below 1.8 K (dilution-refrigerator data exist per Methods) to constrain curvature. (checklist items P-3, P-11, P-15, P-21, P-26)

**Strongest reading.** Over 2.0-3.05 K, a two-parameter power law tracks the midpoint Hc2(T) more closely than the orbital-only WHH curve and a parabola. It is not established that dirty-limit theory fails, because spin terms were not fitted and uncertainties were not given.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Sec. III p3-4; C-008
- **Would settle it:** WHH fits including spin-orbit and spin-paramagnetic terms, with parameter uncertainties, to Hc2 data extending below 1 K.

### B-03: Fit tracks data over 2-3 K; n has no uncertainty or physical meaning

**Check.** The curve tracks the data between 2.0 and 3.05 K (Fig. 4b), and the paper itself treats Eq. 3 'only empirically'. n has no uncertainty and depends on the Tc used and the fit range; an exponent of 3.47 corresponds to no stated mechanism. At 2 K the fit gives 6.4 (1 - (2/3.05)^3.47) = 4.9 T (recomputed), matching the data (about 5 T).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b

### B-04: Hc2(2 K) about 5 T measured; 6.4 T is one extrapolation of a 6.4-13 T range, no uncertainty

**Claim (verbatim).** "extrapolates to µ0 Hc2 (0) ≈ 6.4 T" (Abstract; Sec. III p4, Fig. 4b; Sec. IV)

**Internal evidence.** The paper states that all three fits are constrained only by data above 1.8 K and 'none of them is anchored near T = 0', and that the zero-temperature values differ by a factor of two (6.4, 10.9, 13.0 T). The abstract nonetheless quotes 6.4 T without an uncertainty or the model dependence. The data cover T/Tc of 0.6 to 1 only. The sentence 'Measurements repeated in fields up to 9.8 T gave similar results' (B-11) is not accompanied by data. The 6.4 T value lies above the Pauli limit (5.6 T for Tc of about 3.05 K, C-008). The quoted value is also close to the 6.40 T reported for conventionally sputtered ZrN with Tc up to 7.32 K (C-001), where the same abstract gives Tc up to 7.32 K for the ZrN samples (more than twice the Tc here); the paper presents the match as agreement without examining the difference. The film for Fig. 4 is not identified (R, Tc, thickness).

**Literature.** C-001 (abstract only): ZrN with Tc up to 7.32 K and critical field 6.40 T.

**Alternatives.** Because only the high-T end is measured, any monotonic function that fits 2-3 K can be extrapolated; flattening from Pauli limiting would place Hc2(0) near or below 6 T, whereas orbital behaviour would give 10-13 T.

**Standard practice.** Measure Hc2 to T/Tc of 0.1-0.3 (dilution-refrigerator data exist per Methods) or give the extrapolation with an uncertainty and state the model. (checklist items P-3, P-4, P-15, P-26, P-27)

**Strongest reading.** Hc2 is about 5 T at 2 K (measured, Fig. 4b), so Hc2(0) is at least that large, and one empirical extrapolation gives 6.4 T; the paper's own fits allow 6.4-13 T.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b caption; paper: Sec. III p4; C-008
- **Would settle it:** Hc2(T) data below 1 K on the same film, or an uncertainty on the extrapolation.

### B-05: Accurate statement of the extrapolation limitation

**Check.** Fig. 4b shows data from about 2.0 to 3.05 K and extrapolated curves that separate below 2 K (about 6.4, 10.9 and 13 T at 0). The statement is accurate and is the key limitation for B-04 and B-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b

### B-06: Arithmetic checks; value is 5-7 nm model-dependent and refers to one unidentified film

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Sec. III p4; Sec. IV)

**Internal evidence.** The relation xi(0) = [Phi0/(2 pi mu0 Hc2(0))]^(1/2) reproduces the numbers: 7.2 nm for 6.4 T, 5.5 nm for 10.9 T, 5.0 nm for 13.0 T (recomputed). So xi is 5-7 nm depending on the model, an uncertainty the abstract omits. One film's Hc2 is analysed, but the abstract says 'the films'; the film is not identified, and no value is given for other films, including the many in Fig. 8. The quantity is the Ginzburg-Landau coherence length from Hc2, which in the dirty limit differs from the BCS coherence length; the paper does not say which it intends.

**Literature.** The group's TiN paper (C-002) obtains xi from Hc2 in the same way and reports 1.96 nm for a TiN film.

**Alternatives.** A different Hc2(0) (Pauli-limited or orbital) changes xi by up to 30 %.

**Standard practice.** Quote xi with the model and an uncertainty, and give it for the films whose Tc and T0 are compared. (checklist items P-3, P-4, P-17)

**Strongest reading.** For the one film shown, xi(0) is 5-7 nm, with 7 nm if the free-exponent extrapolation is used.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Sec. III p4; paper: Fig. 4b caption
- **Would settle it:** xi from several films with fit-model uncertainty.

### B-07: Cited 7 nm is in ref 8's abstract; films differ greatly in Tc

**Check.** C-001 (abstract, opened): ZrN with Tc up to 7.32 K, critical field 6.40 T and coherence length 7 nm. The numeric match holds. The same abstract gives Tc up to 7.32 K for its ZrN samples, more than twice the Tc here, so agreement of 6.4 T and 7 nm between films of such different Tc is unexplained rather than corroborating. Access was to the abstract only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001

### B-08: xi < column width is shown; confinement of pairing within columns is not tested

**Claim (verbatim).** "indicating that superconductivity develops within individual columns rather than averaging across them" (Sec. III, p4)

**Internal evidence.** The comparison xi (5-7 nm) < column width (21-34 nm, Fig. 3d, 'about 25 nm') is arithmetic. It shows only that xi is smaller than the grain size, which holds for most polycrystalline films and does not show that pairing is confined to columns or that boundaries are weakly coupled. The film used for Fig. 4 is not tied to a particular column width. No measurement of inter-column coupling (two-step transitions, Josephson-like I-V, resistance-versus-width scaling) is shown.

**Literature.** No outside source.

**Alternatives.** Bulk-like superconductivity with strong coupling across the boundaries; nitrogen vacancy or composition gradients inside columns; electron-electron interaction corrections to Tc in a 3D disordered film.

**Standard practice.** An independent test: sample-by-sample Tc versus width, or transition shape analysis, or local probes. (checklist items P-8, P-13)

**Strongest reading.** xi is several times smaller than the typical column width, so a single column can in principle host the superconducting order parameter.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; paper: Sec. III p4
- **Would settle it:** Tc and transition width versus column width across the films, with xi per film.

### B-09: Tesla-scale Hc2 shows type-II behaviour; WHH departure judged under B-02

**Check.** A resistive transition that survives to about 5 T at 2 K (Fig. 4a-b) shows type-II behaviour; a type-I film would show a field scale of mT. The departure from WHH is addressed in B-02; here only the 'type-II' part is judged. No kappa is quoted.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4

### B-10: A poor parabolic fit to Hc2(T) is not a test of type-I versus type-II

**Check.** Eq. 1 is applied to the measured Hc2(T), not to a thermodynamic critical field. A type-I superconductor has no Hc2 in the paper's sense, so the quality of a parabolic fit to Hc2(T) does not test type-I against type-II; the type-II conclusion follows from the Tesla-scale field itself (B-09). The inference as written is a non sequitur.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p3-4

### B-11: Replication at 9.8 T asserted, no data shown

**Check.** No data, figure or supplementary item for the 9.8 T measurements is given. At 1.8 K Hc2 is about 5 T, so fields to 9.8 T constrain the fits only if data were taken far below 1.8 K or on a different film; neither is stated. The statement cannot be checked.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p4 (no data shown)
- **Would settle it:** The 9.8 T Hc2(T) data and their fits.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
