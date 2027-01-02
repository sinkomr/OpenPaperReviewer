# Review of "Eigenmode and field imaging of a compact superconducting resonator array"

| | |
|---|---|
| Paper | arXiv:2611.13791v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images a 33-site honeycomb array of NbTiN lumped-element resonators two ways: laser scanning microscopy (LSM) on the bare device and NV-diamond magnetometry with a diamond on top. The imaging results hold: the measured maps are specific to each mode or drive condition and resemble the matching simulations, and an edge-sublattice state is seen. The disorder figure does not hold as stated. The ≈0.3% called an upper bound in the abstract is a central estimate in the body, with no confidence level, and the six bare-device maps printed in the paper give a mean left-right asymmetry about 2.4 times the value used to obtain it. The explanation that the low LSM sublattice polarization comes from probe non-locality is reasonable, but rests on a model fit rather than a measurement of the probe.

**In plain language.** The authors took pictures of where microwaves sit in a small artificial lattice, using two different probes. The pictures match expectations reasonably well. The paper also says how uniform the lattice is, to within 0.3%, but its own pictures suggest that number may be too optimistic, and the full data needed to decide are not shown.

## 2. What the paper establishes

- A 33-resonator zigzag-terminated honeycomb array was made, with states expected on the edge sublattice (A-01, A-02), and its transmission peaks sit within about 10 MHz of the calculated ones (A-05).
- LSM resolves mode weight site by site (B-01, B-03). The reviewer digitized the site colours: measured and simulated maps correlate at 0.53–0.94 for the bare device, while non-matching pairs are mostly near zero or negative. No shown map is localized on a few sites (B-04). The first-order theory of the signal holds (A-07).
- NV imaging gives relative maps of the microwave field that follow the simulated pattern for three drive conditions (correlations 0.66–0.92) (D-03, D-04), with a dead time shown to be long enough for recovery (D-09).
- A driven edge state is strongly polarized on the edge sublattice (0.75 quoted; 0.73 recovered from the plot), and the LSM value of 0.28 also reproduces (B-05, D-05, E-02). The NV map shows a right-localized state that transmission LSM misses (D-08).
- At mode-structure level the array behaves as designed (E-01), and the two techniques are demonstrated on one array (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The disorder value and its status as a bound (C-01, C-03)

**What is wrong.** Three things.

1. *Bound or estimate.* Sec. III reads the data as σ ≈ 10 MHz (≈0.3%). The abstract and Sec. V call 0.3% an upper bound. No confidence level or exclusion procedure is given.
2. *The input value.* σ follows from a mode-averaged asymmetry of 0.0054 (the measurement line in Fig. 3). Applying Eq. 8 to the printed bare-device maps gives:

| Map | 2c | 2d | 2e | 6b | 6c | 6d | mean |
|---|---|---|---|---|---|---|---|
| A | 0.011 | 0.022 | 0.018 | 0.011 | 0.012 | 0.0055 | 0.013 |

The values are read from the vector graphics of the PDF; fill colour and marker size give the same A to within 0.0005 per map. The same colours give a mean participation ratio of 27.0, close to the other measurement line in Fig. 3, and simulated maps that should be mirror symmetric give A = 0. The six values add up to 0.079, more than the 14 × 0.0054 = 0.076 allowed for all 14 modes. So 0.0054 cannot be the Eq. 8 mean if the Fig. 6 profiles are among the 14 (the paper does not say). With only Fig. 2, the other 11 modes would need to average 0.0022, against 0.017 for the three shown. If the other modes resemble these six, A ≈ 0.013, which at the paper's η ≈ 0.25 is the top of Fig. 3: σ of about 30 MHz (≈1%) or more. That extrapolation rests on six modes; the printed maps alone require only a mean of at least 0.0057. Other readings tried do not reproduce 0.0054: |ψ| in place of |ψ|² gives 0.0082, halving the normalized difference gives 0.0066, and the with-diamond maps of Fig. 7 are far more asymmetric (0.05–0.30). The closest is a signed average in place of Eq. 8's absolute value, 0.0059; this is a hypothesis only.

3. *What the input leaves open.* Asymmetry from ports or noise would make σ inferred from A too large, so a larger A does not by itself show larger disorder. It does show that the stated input and the printed maps need to be reconciled.

**What stands.** Disorder is weak compared with the coupling J = 83 MHz (2.4% of f0): the maps remain mode specific. No bound as tight as 0.3% is established. The comparison with 0.22% for NbN arrays (C-001) inherits this.

**What would resolve it.** A table of A and PR for all 14 modes with the averaging code, then the σ excluded at a stated confidence. A mean near 0.0054 from the full per-mode table would answer point 2.

## 4. Minor and cosmetic points

- LSM sublattice polarization (B-06, E-04): non-locality is modelled, not measured. One parameter fitted to the participation ratio also gives 0.26 against 0.28 measured, which supports it, and Fig. 2b shows that any noise floor is too small to explain the reduction. The NV value of 0.75 argues that the lattice is not the cause, but comes from another device condition and cannot "confirm" the probe mechanism. A fine scan across one resonator and its neighbours would test it.
- Eq. 4: S = iKGKᵀ − 1 with G = (H_NH − ω)⁻¹ gives |S11| above 1 at resonance (up to 3 if one port dominates); the identity term should have the other sign. S21 and δS are unaffected (A-06).
- "Temperature-independent" internal Q and the linear-regime statement have no data (A-03, A-04).
- Only six of the 14 LSM maps are shown (B-02). The simulation giving 0.26 is not shown (B-07).
- Frequencies printed on Fig. 2c–e are 11–22 MHz below the arrows in Fig. 2a,b, with a 16.5 MHz integration window; the two plotted traces match the maps when integrated at the arrows. Please say what the printed values are (B-03). The upper trace in Fig. 2b appears offset for display; say so.
- The two traces in Fig. 2b appear to be assigned to the opposite circled sites in Fig. 2c: the trace marked with a star matches the values of the lower circled site (B-03).
- Coupling-disorder statements: A is about as sensitive to σJ as to σ per MHz (C-05), and the 2.5 MHz "upper bound" rests on a plateau with σ fixed (C-06).
- NV contrast linearity is calibrated at 600 ns, one hyperfine line, then applied to 400 and 800 ns maps at zero field (D-02). The Rabi formula lacks 1/√2 for a linearly polarized drive on one spin-1 transition; normalized maps are unaffected.
- The on-resonance value of 0.9 and the 2.5% gradient are not derived or shown (D-06, D-07).
- "Unperturbed" (Sec. V) needs the qualification already in App. H (D-10).
- "Agreement between the two methods" is agreement of each with its own simulation; no mode is imaged by both under the same conditions (E-03).
- The T1 source spans milliseconds to minutes and does not test 183 ms (D-11).
- No data or code availability statement.

## 6. References

All 43 references with identifiers match their records. Nine were opened as arXiv versions: the disorder figure for NbN arrays (C-001), the LSM method papers (C-002, C-003, C-007, C-008), the edge-mode theory (C-006) and NV imaging (C-009) support their use. The recombination-time source (C-004) supports nanosecond lifetimes for related films. The T1 source (C-005) supports the comparison only in part. The other references were not read.

## 7. Methods

- **LSM reconstruction:** sound first-order theory and mode-specific maps; baseline handling, window robustness and repeats are not reported.
- **Disorder inference:** two metrics with different sensitivities is a good design; per-mode values, ensemble size, band meaning and confidence are missing.
- **NV imaging:** on/off-resonance subtraction and a checked dead time are sound; calibration covers one setting and there are no error bars.
- **Model:** peak positions agree well; the origin (fitted or simulated) of ω0, J and the gradient should be stated.
- **Availability:** one device; no data or code statement.

## 8. What would settle the open questions

1. Per-mode A and PR for all 14 modes and the averaging code (smallest step; settles whether 0.0054 is right).
2. A likelihood or exclusion in (σ, σJ, η) with a stated confidence.
3. A fine LSM scan across one resonator and its neighbours, to measure the non-locality.
4. One mode imaged by both LSM and NV with the diamond in place.
5. NV transfer curves at each pulse length and field setting; the gradient fit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 33-resonator honeycomb array | established |
| A-02: hosts edge states | established |
| B-01: LSM images the eigenmodes | established |
| D-03: NV maps the field amplitude | established |
| E-01: realized lattice matches design | established |
| E-02: edge state imaged, polarization measured | established |
| C-03: upper bound ≈0.3% on disorder | established in part |
| E-05: combined characterization approach | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 33-resonator honeycomb array | 1 | Supported | — | High |
| A-02 | Lattice hosts edge states | 1 | Supported | — | High |
| A-03 | Internal Q values | 1 | Partially Supported | Minor | High |
| A-04 | Linear regime | 1 | Unsupported | Minor | High |
| A-05 | Calculated spectrum agrees | 2 | Supported | — | Medium |
| A-06 | Scattering-matrix formula | 1 | Partially Supported | Minor | High |
| A-07 | LSM signal ∝ mode weight | 1 | Supported | — | High |
| B-01 | LSM images eigenmodes | 2 | Supported | — | High |
| B-02 | All port-coupled modes imaged | 1 | Cannot Evaluate | Minor | High |
| B-03 | Maps agree with simulation | 2 | Supported | — | Medium |
| B-04 | No defect-like profiles | 1 | Supported | — | Medium |
| B-05 | LSM polarization 0.28 | 1 | Supported | — | High |
| B-06 | Reduction due to non-locality | 2 | Partially Supported | Minor | Medium |
| B-07 | η reproduces 0.26 | 1 | Cannot Evaluate | Minor | High |
| C-01 | σ ≈ 10 MHz | 2 | Unsupported | Major | Medium |
| C-02 | A tracks disorder, PR non-locality | 1 | Supported | — | High |
| C-03 | 0.3% upper bound | 2 | Partially Supported | Major | Medium |
| C-04 | Comparable to NbN on Si | 1 | Partially Supported | Minor | High |
| C-05 | Coupling disorder matters less | 1 | Partially Supported | Minor | Medium |
| C-06 | σJ ≲ 2.5 MHz | 2 | Unsupported | Minor | Medium |
| D-01 | Hyperfine splitting | 1 | Supported | — | High |
| D-02 | Contrast proportional to field | 2 | Partially Supported | Minor | High |
| D-03 | NV maps field amplitude | 2 | Supported | — | High |
| D-04 | Bulk maps match simulation | 1 | Supported | — | Medium |
| D-05 | Edge polarization 0.75 | 2 | Supported | — | Medium |
| D-06 | Detuning explains deficit | 1 | Cannot Evaluate | Minor | High |
| D-07 | 2.5% diamond gradient | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | Edge mode seen by NV only | 1 | Supported | — | Medium |
| D-09 | Dead time suffices | 1 | Supported | — | High |
| D-10 | Unperturbed measurement | 1 | Partially Supported | Minor | High |
| D-11 | T1 consistent with literature | 1 | Partially Supported | Minor | High |
| D-12 | Recombination ≈100 ns | 1 | Supported | — | Medium |
| E-01 | Lattice matches design | 2 | Supported | — | Medium |
| E-02 | Edge state and polarization | 2 | Supported | — | Medium |
| E-03 | Two methods validate Hamiltonian | 2 | Partially Supported | Minor | High |
| E-04 | NV confirms non-locality | 2 | Partially Supported | Minor | Medium |
| E-05 | Combined approach | 2 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. Jouanny, S. Frasca, V. J. Weibel et al., High kinetic inductance cavity arrays for compact band engineering and topology-based disorder meters, Nature Communications 16, 3396 (2025) | full_text | confirmed |
| C-002 | A. Morvan, M. Féchant, G. Aiello, J. Gabelli, J. Estève, Observation of topological valley Hall edge states in honeycomb lattices of superconducting microwave resonators, Optical Materials Express 11, 1224 (2021) | full_text | confirmed |
| C-003 | A. Morvan, M. Féchant, G. Aiello, J. Gabelli, J. Estève, Bulk properties of honeycomb lattices of superconducting microwave resonators, Physical Review Research 4, 013085 (2022) | full_text | confirmed |
| C-004 | C. Li, Y. Xu, Y. Wu et al., Fast recovery of niobium-based superconducting resonators after laser illumination, Communications Physics 8, 503 (2025) | full_text | confirmed |
| C-005 | A. Jarmola, V. M. Acosta, K. Jensen, S. Chemerisov, D. Budker, Temperature- and magnetic-field-dependent longitudinal spin relaxation in nitrogen-vacancy ensembles in diamond, Physical Review Letters 108, 197601 (2012) | full_text | confirmed |
| C-006 | E. Di Benedetto, X. Sun, M. A. Pinto et al., Emergent cavity-QED dynamics along the edge of a photonic lattice, Quantum Science and Technology 11, 045055 (2026) | full_text | confirmed |
| C-007 | H. Wang, A. P. Zhuravel, S. Indrajeet et al., Mode structure in superconducting metamaterial transmission-line resonators, Physical Review Applied 11, 054062 (2019) | full_text | confirmed |
| C-008 | A. P. Zhuravel, C. Kurter, A. V. Ustinov, S. M. Anlage, Unconventional rf photoresponse from a superconducting spiral resonator, Physical Review B 85, 134535 (2012) | full_text | confirmed |
| C-009 | A. Horsley, P. Appel, J. Wolters et al., Microwave device characterization using a widefield diamond microscope, Physical Review Applied 10, 044039 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Site values were read from the vector graphics of the figures (fill colour against the colour bar); raw data were not available.
- The disorder simulations and the LSM simulation with non-locality were not reproduced; the σ read for A ≈ 0.013 is at the edge of Fig. 3 and assumes the six printed modes are typical.
- Sources were read as arXiv versions; published versions were not opened. References outside the reading list were checked for their records only.
- No search for uncited related work beyond the sources above.
