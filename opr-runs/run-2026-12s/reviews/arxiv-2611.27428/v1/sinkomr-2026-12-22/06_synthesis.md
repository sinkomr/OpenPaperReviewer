# Review of "A Negative-U Double Quantum Dot in a LaAlO3/SrTiO3 Membrane on Silicon"

| | |
|---|---|
| Paper | arXiv:2611.27428v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a gate-defined double quantum dot in a LaAlO3/SrTiO3 membrane on silicon with attractive on-site interaction. Local gating, two coupled dots with different gate couplings, and field-induced splitting consistent with electron pairing are shown. The quantitative picture is weaker than stated. No anticrossing is resolved at the (0,2)-(1,1) point, but with linewidths near 200 µeV this cannot show that the interdot interaction W and spin-orbit tunneling t_SO are negligible; t = 80 µeV and the extraction of parameters inherit that assumption. The paper's own supplement shows pairing fields for the second dot well above the single quoted value. The simulation reproduces resonance positions but not widths or amplitudes, series coupling is not shown, and a double dot in an oxide (ZnO) had been reported before.

**In plain language.** The authors made two tiny, coupled electron traps in a thin oxide film placed on silicon, in a material where electrons like to pair up. The evidence that the two traps exist and that pairing occurs is good. Several of the numbers and "this effect is absent" statements are less certain than written. It is also not the first double trap made in an oxide.

## 2. What the paper establishes

- Top gates deplete the buried electron gas in transferred membranes, in two single-gate devices and one double-gate device (A-01), with much weaker back-gate action (A-03); the imaged interface is ordered (A-02).
- Two coupled dots with distinct gate couplings and anticrossings (B-01). Addition energy consistent with the diamonds (B-02); lever arms show no resolved dependence on resonance or opposite gate (B-04).
- Resonances split with field and diamonds double, as expected for a paired ground state (B-05), and the splitting persists at 300 mK (B-08).
- The zero-field anticrossing expression is correct under the stated Hamiltonian (C-02), and its fit gives t = 60 ± 30 µeV for W = 0 (C-06).
- Pairing survives spalling and the main energy scales can be estimated (E-07); oxide membranes can host double dots (E-08). No earlier negative-U double dot turned up in a brief search (E-06, low confidence).
- The Hamiltonian and simulation parameters are tabulated, which made the checks below possible.

## 3. Main problems

No Critical finding.

### 3.2 Major

#### I-1: W and t_SO are not constrained, and the parameter extraction rests on setting them to zero (C-04, C-07, C-08, E-03)

Table I gives full widths of 196-230 µeV at the degeneracy point, against |U| = 35 µeV and t = 80 µeV. The paper says in Results and Sec. S7 that no upper bound can be set, yet calls both negligible there and in the Conclusion, and the Abstract lists the spin-orbit tunneling among extracted parameters. Exact diagonalization of the S9 Hamiltonian (t = 80, U = -35 µeV, g = 1.5, 3 T), evaluated at the renormalized degeneracy where the paper takes its cut, gives no resolvable splitting for W = t_SO = 0 (-7 µeV), about 114 µeV for t_SO = 60 µeV and only about 34 µeV for W = 60 µeV, both below the linewidth. The printed formula Δ02-11 = W + 2√2 t_SO overstates the sensitivity: the coefficient is 2 (C-09), and t reduces the effect of W (C-03). Because Δ01-10 = W + 2t, t = (166 µeV - W)/2 is conditional on W. The narrower statement that stands: no anticrossing is resolved, and the data are compatible with W = t_SO = 0. A forward fit of the measured maps with W and t_SO free would give limits.

#### I-2: One pairing field and one U are quoted for two dots that the supplement shows differing (B-06, B-07, D-04)

Fig. S5b,c shows QD2 pairing fields near 2.05, 1.9 and 1.15 T against the quoted 0.4 ± 0.1 T, and QD1 values from -0.9 to 1.3 T with scatter far beyond the error bars. Taken at face value with the QD2 g values, these imply |U2| of roughly 130-155 µeV and |U2|/t near 1.7-1.9, not 0.4. The model uses a single U. QD2 has few points and they may be biased by neighbouring resonances; the paper does not say. |U| ≈ 35 µeV is supported for QD1 as a weighted average. Per-dot values with scatter-based uncertainties, and a field sweep on a QD2 resonance, would settle it.

#### I-3: The simulation reproduces positions, not the transport (D-01)

The agreement of branch positions and their field evolution stands. It uses parameters taken from the same data plus two gate offsets. The simulated Γ = 0.12 µeV is far below measured widths of order 200 µeV, amplitudes are arbitrary (stated in Sec. S9), Fig. 3b is on a log scale, and the Pauli master equation is first order in the lead coupling [C-003], whereas electron-pair tunneling at a negative-U degeneracy is second order [C-002, C-004]. "Reproduced" therefore holds for resonance positions only. A second-order calculation with fitted widths would test the rest.

#### I-4: Series coupling is not shown (C-01)

In a series double dot with opaque barriers linear conductance appears at triple points [C-001]. Fig. 3a shows bright conductance along whole transition lines, far from the anticrossings, which points to both dots coupling to the leads or to strong cotunneling. That the dots are coupled stands. The paper should state the lead couplings used in the model and compare line intensities.

#### I-5: Not the first double dot in an oxide host (E-05)

A gate-defined few-electron double quantum dot in a (Mg,Zn)O/ZnO heterostructure, with a stability diagram, was posted in January 2025 and published in 2026 [C-005]. A claim restricted to LaAlO3/SrTiO3 or to transferred oxide membranes may hold; this review did not establish priority for it.

## 4. Minor and cosmetic points

- QD1 is not tuned "approximately equally" by both gates: α12/α11 = 3.7 (B-03, Contradicted).
- The t_SO coefficient should be 2, not 2√2 (C-09).
- "Does not depend on t" holds to within 10 µeV for W = 0; for W ≠ 0 the (0,2)-(1,1) splitting depends on t and is smaller than W (C-03).
- That zero-field transport is "dominated" by 2e pairs is not shown: the first-order calculation has no pair tunneling [C-002, C-003] and no temperature dependence is given; [C-004] finds second-order pair and thermally excited single-electron currents together (D-02).
- ±1 µeV on t from line cuts omits lever-arm uncertainty; 83 and 89 µeV differ by several quoted errors (C-05).
- The paired weight at δ = 0 is 0.55 against 0.50 for no interaction, so "pair dominated" is slight (D-03).
- The Δ02-20 arrow in Fig. 4a spans about 0.32 meV, not the defined 0.14 meV (D-05).
- Table II and Fig. 4c: GaAs U/t should be 23-50, not 10-20 [C-006] (E-01); W/U in the table extends down to 0.1 (E-02).
- The spin-orbit mechanisms explain a suppression not yet shown (E-04).
- Table III uses α12 = 10e-4, Sec. S5 gives 9.6e-4; Table I gives A in units of 2e²/h while Fig. 3f is in e²/h; 4D-STEM is named in Methods with no data shown.

## 6. References

[21], [25] and [36] support their use for what they describe; [36] does not make a first-order calculation adequate for pair transport, and [21] states that zero-field current includes second-order pair tunneling. [37] is sound background. [38] supports the listed U and t but not the U/t range. Noro et al. (ZnO double dot) and Koch et al. (pair tunneling) are not cited. Other references were not read.

## 7. Methods

Stability mapping and field spectroscopy are suited to the question, and the model is fully specified. Gaps: pairing-field scatter and unstated fit window; a null result without a detection limit; a first-order transport method; lever arms from two methods differing by up to 60% (about 20% for α12 and α22), which the µeV uncertainties do not include; one DQD device; no raw data or code deposited.

## 8. What would settle the open questions

1. Forward fit of the 0 T and 3 T maps with W, t_SO, t and both U free, with limits (I-1, I-2).
2. Per-dot pairing fields with uncertainties that reflect the scatter (I-2).
3. Second-order transport calculation with fitted Γ (I-3), plus the temperature dependence of the zero-field peaks (D-02).
4. Line intensities against a model with stated lead couplings, or charge sensing (I-4).
5. Narrow the priority statement and cite the ZnO work (I-5).

There are no Critical findings; items 1 and 2 address the most consequential ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: local gate control of membranes | established |
| B-01: two separate coupled dots | established |
| B-05: splitting above a pairing field | established |
| B-07: \|U\| = 35 ± 8 µeV | established in part |
| C-01: serial DQD honeycomb | established in part |
| C-04: W and t_SO negligible | established in part |
| C-07: t = 80 ± 10 µeV | established in part |
| C-08: all interdot and intradot parameters extracted | established in part |
| D-01: excellent agreement of simulation | established in part |
| D-04: \|U\|/t ≈ 0.4, substantial hybridization | established in part |
| E-03: negligible couplings (conclusion) | established in part |
| E-08: oxide membranes host DQDs | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Local gate control of transferred membranes | 1 | Supported | none | High |
| A-02 | High-quality interface after spalling | 1 | Supported | none | Medium |
| A-03 | Weak back-gate action | 1 | Supported | none | Medium |
| B-01 | Two dots with different gate coupling | 2 | Supported | none | High |
| B-02 | Addition energy | 1 | Supported | none | Medium |
| B-03 | QD1 coupling geometry | 1 | Contradicted | Minor | High |
| B-04 | Lever arms independent of resonance and opposite gate | 1 | Supported | none | Medium |
| B-05 | Splitting above a pairing field | 2 | Supported | none | Medium |
| B-06 | One pairing field for all resonances and both dots | 2 | Contradicted | Major | High |
| B-07 | Size of the attraction | 2 | Partially Supported | Major | High |
| B-08 | Pairing persists beyond superconductivity | 2 | Supported | none | Medium |
| C-01 | Honeycomb from a serial double dot | 2 | Partially Supported | Major | Medium |
| C-02 | Zero-field anticrossing formula | 1 | Supported | none | High |
| C-03 | Splitting at the paired-odd degeneracy independent of t | 2 | Partially Supported | Minor | High |
| C-04 | W and tSO negligible | 2 | Partially Supported | Major | High |
| C-05 | Tunnel coupling from field-split anticrossings | 1 | Partially Supported | Minor | High |
| C-06 | Zero-field estimate of t | 1 | Supported | none | Medium |
| C-07 | Adopted tunnel coupling | 2 | Partially Supported | Major | Medium |
| C-08 | Parameters extracted, including W and tSO | 2 | Partially Supported | Major | High |
| C-09 | Coefficient of tSO | 1 | Contradicted | Minor | High |
| D-01 | Model reproduces the observations | 2 | Partially Supported | Major | High |
| D-02 | Pair transport at zero field | 2 | Unsupported | Minor | Medium |
| D-03 | Paired configurations dominate at zero detuning | 2 | Partially Supported | Minor | High |
| D-04 | Strong hybridization regime | 2 | Partially Supported | Major | Medium |
| D-05 | Fig. 4a levels | 1 | Partially Supported | Cosmetic | High |
| E-01 | Semiconductor DQD U/t values | 1 | Partially Supported | Minor | High |
| E-02 | Typical W/U | 1 | Partially Supported | Cosmetic | Medium |
| E-03 | Negligible couplings (conclusion) | 2 | Partially Supported | Major | High |
| E-04 | Explanations for weak spin-orbit tunneling | 2 | Unsupported | Minor | High |
| E-05 | First DQD in an oxide host | 2 | Contradicted | Major | High |
| E-06 | First negative-U DQD | 3 | Supported | none | Low |
| E-07 | Pairing survives spalling; DQDs can be characterized | 2 | Supported | none | Medium |
| E-08 | Oxide membranes as hosts for DQDs | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. G. van der Wiel et al., Electron transport through double quantum dots, Reviews of Modern Physics 75, 1 (2002) | full_text | confirmed |
| C-002 | J. Koch, M. E. Raikh, F. von Oppen, Pair tunneling through single molecules, Physical Review Letters 96, 056803 (2006) | full_text | confirmed |
| C-003 | G. Kiršanskas et al., QmeQ 1.0: An open-source Python package for calculations of transport through quantum dot devices, Computer Physics Communications 221, 317-342 (2017) | full_text | confirmed |
| C-004 | G. E. Prawiroatmodjo et al., Transport and excitations in a negative-U quantum dot at the LaAlO3/SrTiO3 interface, Nature Communications 8, 395 (2017) | full_text | confirmed |
| C-005 | K. Noro et al., Charge sensing of few-electron ZnO double quantum dots probed by radio-frequency reflectometry, Physical Review Applied 26, 014065 (2026) | full_text | confirmed |
| C-006 | L. DiCarlo et al., Differential charge sensing and charge delocalization in a tunable double quantum dot, Physical Review Letters 92, 226801 (2004) | full_text | confirmed |
| C-007 | G. Meucci et al., Intrinsic negative-U centers in freestanding LaAlO3/SrTiO3 micro-membranes, arXiv:2601.13366 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- One paper version; no raw data or code, so line shapes, fits and simulations of the authors were not rerun. The exact diagonalization covers energy levels of the closed two-site model, not transport or line shapes.
- Values read from figures carry the stated reading uncertainty.
- Priority searches were brief; absence of earlier work is not shown.
- Background references were not read or record-checked.
- The judgement that linewidths imply lifetime or noise broadening was not checked against a source.
- Electron temperature and lock-in excitation are not stated in the paper.
