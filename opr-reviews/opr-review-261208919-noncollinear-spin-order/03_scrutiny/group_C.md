# Group C: Proton NMR

Re-read before this group: Sec. II (NMR), Sec. III.D, Sec. IV (NMR paragraphs); Fig. 9 rendered at 400–600 dpi. Line positions below were read from a 600 dpi rendering of Fig. 9 with a 0.01 T grid placed from the printed axis labels; the dashed Larmor lines then fall at 3.5147 T (Fig. 9a) and 7.4008 T (Fig. 9b), matching f/γ = 3.5148 T and 7.4007 T, which checks the grid. Reading precision is about ±0.001 T.

### C-01: Two-Gaussian line at 100 K

**Check.** The 100 K spectra (Figs. 9a–c) are narrow lines with two partly resolved maxima. No fit, residuals or Gaussian parameters are shown (P-30), so "well described" is asserted, but the two-peak shape is visible. Accepted as an observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Two classes of proton environments

**Claim (verbatim).** "This indicates that the proton local environments are effectively grouped into two classes." (Sec. III.D, p. 8)

**Internal evidence.** The grouping is argued from the O–H coordination (three Cu neighbours for O–H1 to O–H4, two for O–H5 and O–H6; Fig. 9d). No line assignment is tested: there is no angular dependence, no relative-intensity check (a 4:2 site ratio predicts a 2:1 intensity ratio between classes), and no calculated dipolar shifts.

**Alternatives.** Two maxima at one field orientation can also arise from magnetically inequivalent positions of the same sites (different dipolar tensors projected on the field direction), not from two chemical classes.

**Strongest reading.** The paramagnetic line has two components, and the O–H coordination offers a plausible, untested assignment.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d; Sec. III.D
- **Would settle it:** the intensity ratio of the two components and calculated dipolar shifts of the six sites for H∥a* and H∥b.

### C-03: Splitting below ~20 K for H∥a*

**Check.** Fig. 9a: single line at 40 K, a separated low-field component at 15 K (3.4992 T) that moves further at 10 K (3.4937 T) and 8 K (3.4892 T). Fig. 9b: the same pattern (7.3566, 7.3482, 7.3426 T at 15, 10, 8 K). The onset between 20 and 15 K is visible. Whether it is "abrupt" is a judgement; with spectra only at 40, 20, 15 K the onset is bracketed but not resolved.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: No comparable evolution for H∥b

**Check.** Fig. 9c: the line at ~3.505 T keeps its two-peak shape from 100 K to 8 K, then broadens strongly below 6 K. As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Spectral change attributed to quasi-static AFM short-range order (headline: title)

**Claim (verbatim).** "This behavior can be attributed to the development of short-range order (SRO) above TN(H), likely reflecting the formation of low-dimensional AFM correlations" (Sec. III.D, p. 8; also Sec. III.D p. 9 and Sec. IV "quasi-static AFM short-range correlations")

**Internal evidence.** The only evidence is the line-shape change in Figs. 9a, b. The paper measured the same orientation at two fields, which allows a direct test: a spontaneous (field-independent) internal field from quasi-static correlations shifts lines by the same field amount at both frequencies, whereas a field-induced (paramagnetic) hyperfine or dipolar shift scales with the applied field. Measured shifts of the most-shifted low-field line from the Larmor field:

| T | Fig. 9a (3.515 T) | Fig. 9b (7.401 T) | ratio |
|---|---|---|---|
| 15 K | −0.0156 T | −0.0441 T | 2.8 |
| 10 K | −0.0211 T | −0.0525 T | 2.5 |
| 8 K | −0.0256 T | −0.0581 T | 2.3 |

The applied-field ratio is 7.401/3.515 = 2.11. The shift grows at least in proportion to the field, which is what a field-induced shift does, not what a static internal field from spontaneous AFM correlations does (ratio 1). The low-field line is also one-sided: there is no mirror line at positive shift, whereas static antiferromagnetic fields give ± pairs. No spin-lattice or spin-spin relaxation data are shown, so "quasi-static" has no direct support either.

**Literature.** A field-induced shift is a fractional shift of the resonance, K = Aχ0/ħγµB, where K "measures the percent shift of the resonance frequency" [C-005]; it therefore scales with the applied field. [C-001] attributes the broad 60 K maximum of M(T) to "short-range low-dimensional AFM correlations", and [C-003] reports short-range-order entropy up to ~50 K with a cmag/T hump near 20 K; so correlations above TN are expected, and a growing local susceptibility below 20 K could reflect them, but that is not the static SRO the paper describes.

**Alternatives.** (1) Growth of a site-dependent paramagnetic shift (local susceptibility times anisotropic hyperfine/dipolar coupling), which the two-field data favour. (2) Field-induced staggered moments (from DM or staggered g-tensors), which also scale with field. (3) Genuine quasi-static SRO; the data do not single it out.

**Standard practice.** A static internal field should be distinguished from a shift and from fluctuations, e.g. with shift-versus-susceptibility (Clogston–Jaccarino) plots, field dependence, and T1/T2 (P-29, P-30 depart; P-8 departs).

**Strongest reading.** Below ~20 K the H∥a* proton spectrum develops a site-dependent shift that grows on cooling and scales at least linearly with field, signalling a growing anisotropic local susceptibility; it is absent for H∥b at 3.5 T. Quasi-static AFM short-range order is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 9a, 9b (line positions at 15, 10, 8 K); C-005; C-001; C-003
- **Would settle it:** plot the line shifts at both frequencies against T and against bulk χa(T); add T1 and T2 to test for quasi-static fields.

### C-06: Evolution also at fields above Ha

**Check.** Fig. 9b (7.4 T) shows the same evolution between 20 K and 8 K. As stated. Note that above TN there is no metamagnetic transition, so "exceeding the metamagnetic critical field" describes the field value, not a phase.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Collinear AFM structure not consistent with the NMR spectra

**Claim (verbatim).** "These observations therefore indicate that a collinear AFM structure is not consistent with the NMR spectra." (Sec. III.D, pp. 8–9)

**Internal evidence.** The argument: with three classes of H sites, a collinear AFM gives "a pair of internal fields ±Hint" per class and "a total of six resonance lines", while the 1.7 K spectrum is more complex. Two steps are untested. (a) Three classes is an approximation adopted for the paramagnetic line (C-02); there are six crystallographic H sites, and in the ordered state each site sees its own internal field, so a collinear structure can give up to twelve lines. (b) The count does not distinguish collinear from noncollinear order within the same magnetic space group. Working through the symmetry of P2′1/a (the group of both the earlier collinear model and the new ones): the four positions of one H site are related by 1, 2′1, 1̄′ and a; for a field along a* the projections of the local field are +P, +P, −P, −P, and for a field along b also a ± pair. So any Γ4 structure, collinear or not, gives one ± pair per crystallographic site, at most twelve lines, plus the shifts of C-05. No calculated spectrum for either model is shown; the paper itself says further analysis "will be necessary to determine whether these spectra are consistent with the noncollinear magnetic structure".

**Literature.** [C-001] assumed collinearity because the data could not determine angles; it gives no NMR prediction.

**Alternatives.** Twin or stacking domains (reported for this mineral in [C-001]) and field-induced canting at 3.5 T (close to Ha) can multiply lines for either model.

**Standard practice.** Simulated spectra from the candidate structures with computed dipolar fields (P-30, P-8 depart).

**Strongest reading.** The 1.7 K spectra are more complex than a six-line scheme; they do not discriminate between collinear and noncollinear Γ4 order.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D, Fig. 9a,c; SM Table S2 (P2′1/a operations)
- **Would settle it:** simulate the 1H spectra (dipolar fields at the six H sites) for the collinear model of [25] and for the Fig. 8 models and compare line positions with Fig. 9.

### C-08: Multi-component spectra at 1.7 K on both sides of Ha

**Check.** Fig. 9a (3.5 T) and 9b (7.4 T) at 1.7 K both show a separated low-field component (≈3.453 T; ≈7.318 T) and a broad multi-peak band; neither is the two-Gaussian 100 K shape. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-09: Correlations persist where long-range order is suppressed

**Claim (verbatim).** "These observations indicate that the correlations responsible for the multi-component local-field distribution persist into the high-field regime where long-range magnetic order is suppressed." (Sec. III.D, p. 9)

**Internal evidence.** Two premises: (i) the multi-component structure comes from SRO (C-05, Unsupported); (ii) long-range order is absent above Ha (A-06, rests on SH not shown). In Fig. 9b the low-field line keeps moving from 8 K (−0.058 T) to 1.7 K (−0.083 T), and the broad band develops below ~6 K; whether this marks ordering at 7.4 T or a continued crossover is not analysed. A spectrum that stays multi-component is also what a field-polarized or canted ordered state would give, since site-dependent shifts persist in any polarized state (C-05).

**Strongest reading.** At 7.4 T and 1.7 K the spectrum is multi-component and not the high-temperature shape.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05, A-06
- **Basis:** paper: Fig. 9b; Sec. III.A "(not shown)"
- **Would settle it:** neutron diffraction at 7–9 T for H∥a, and the NMR shift analysis described under C-05.

### C-10: Commensurate-like splitting for H∥b

**Check.** Fig. 9c below 6 K shows many sharp lines rather than a continuum, which is what commensurate order gives and incommensurate order usually does not. Consistent with k = 0 from neutrons (B-01). The qualitative wording matches the evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (D-05, D-06, D-07), C-08 (D-03, D-05)
- Registry changes made in this phase: none
