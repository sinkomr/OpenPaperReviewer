# Review of "Ising Dirac fermions across a topological phase transition"

| | |
|---|---|
| Paper | arXiv:2606.14829v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on twisted WSe₂ devices from 2.29° to 3.89° and reads a low-resistance state at two holes per moiré cell, near zero electric field, as a six-fold degenerate Dirac semimetal bounded by a quantum spin Hall (QSH) phase above a critical angle of about 3.3°. The data show a clear and interesting change of behaviour with angle, a weakly temperature-dependent low-resistance state, and Landau fans with a hole-side sequence matching odd multiples of three. No headline claim is judged to fail outright, but several must be narrowed. The most important reason: the data are compatible with six Dirac cones and do not single them out. A published calculation predicts an ordinary band-overlap semimetal from about 3.3° [C-003], Zeeman-split massive bands can give the same hole sequence, and the electron-side plateau values do not match the carrier density counted from the neutrality point.

**In plain language.** The authors stacked two atom-thin layers with a small twist and measured how they conduct. Above a certain twist they see a state that conducts well where, at smaller twist, there is an edge-conducting insulator. They say the electrons there behave like massless particles. That is possible, but simpler explanations have not been ruled out, and some of the proposed theory does not hold as written.

## 2. What the paper establishes

- A hole-side Landau fan from ν = −2 with slopes −3, −9, …, −33 (plus −6) in the 3.65° device (C-01, C-02).
- Resistance and nonlocal response at |E| ≈ 0.5 V/nm consistent with edge conduction, with negative in-plane magnetoconductance there and none at small field (B-03, B-04, B-06). Using three signatures together is a strength.
- Metallic temperature dependence away from ν = −2 (D-03).
- No Landau fan to 14 T below 3° (E-02), and an approximately linear rise of the resistance-maximum field with angle between 3.38° and 3.65° (E-07).
- The Ising spin-valley character expected of K-valley holes (F-07), and the general statements on SOC gaps and C2zT (A-01, F-05).
- A seven-angle device series with field symmetrization of the fan data, and second devices for two of the observations.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Dirac character is not singled out (F-01, F-02, C-06)

The evidence is the hole-side sequence and weak temperature dependence. Three readings remain open.

- **Band overlap.** A continuum-model study of twisted WSe₂ finds that above θ₂ ≈ 3.3° the indirect gap between the top two moiré bands vanishes while the direct gap stays open [C-003, preprint version]. At ν = −2 this is a compensated semimetal with no Dirac points, starting at the angle the paper calls critical. It is not discussed. The calculation is for zero field and one parameter set.
- **Zeeman-split massive pockets (estimate by this review).** Take three pockets in each of two valleys with levels (n + ½)ħω_c ± E_Z/2. If E_Z = ħω_c (g\*m\*/2m₀ = 1), the fillings are 3, 9, 15, 21, …, the observed sequence with no Dirac point. This needs that particular g\*m\*, which is neither measured nor excluded, and a band edge at ν = −2 with no gap above the broadening; large spin splitting is known for WSe₂ holes [C-005, a different valley].
- **Six Dirac cones**, the paper's reading.

No cyclotron mass, tilted field, compressibility, spectroscopy or band calculation is offered.

#### I-2: Electron-side plateaus do not match the density (C-05)

Fig. 2e, f plot assigned indices against a counting number, so they cannot test the offset. At the plateaus Rxy = h/Ne² of Fig. 2c (ν = −1.57), the filling n h/eB counted from ν = −2 exceeds N by about 2 to 3 (2.1–3.3, depending on whether the density is calibrated from 3.65° or from the slopes of the paper's own hole-side lines). The spacing in 1/B does agree with degeneracy 2. The authors can answer that the odd values are independent of calibration and that another, poorly conducting pocket holds the extra carriers. The paper notes that arched levels complicate the Středa analysis and mentions additional carriers, but does not identify them or show why Rxy stays quantized. The electron-side half-integer intercept needs that multiband account.

#### I-3: The proposed reasons for an extended Dirac phase do not hold (A-03, F-03)

Broken inversion is said to let the gap stay closed over a range, citing Ref. 30. That work finds gap closing at ±k0 at a transition value [C-001], and Ref. 29 states that a gapless phase of finite extent arises in three dimensions, "in contrast with the two-dimensional case" [C-002]. The proposed protection by C2xT uses an operation that, as the paper says, exchanges the layers. A vertical electric field breaks layer exchange, yet the phase is reported to |E| ≈ 0.5 V/nm. By this review's own argument, C2xT would not pin crossings in two dimensions even at zero field, since it acts at a given momentum only on lines. The paper does say that an extended phase needs a protecting symmetry; a calculation at finite layer bias that keeps the crossings, with that symmetry named, would resolve this.

#### I-4: The phase boundary and phase diagram go beyond the measurements (E-06, E-08, E-09)

- Ec is the position of a resistance maximum or plateau onset. Further out the resistance falls, at 3.46° from 9 to about 3 kΩ, and at 2.89° to about 2 kΩ inside the region shaded QSH. QSH signatures beyond resistance are shown only at 3.65°.
- No device lies between 2.89° and 3.38°. The 3.3° value is an extrapolation (3.29–3.32° refitted here) from four points, the first resting on a 13 % dip, with no angle uncertainty; the fan lines of Fig. 2d imply 3.55° for the "3.65°" device.
- The 3.5° device of Ref. 39 shows about 20 kΩ at ν = 2 near zero field, rising with in-plane field [C-004, preprint], on the QSH side of a region this paper assigns to the Dirac phase. Sample variation may explain it; the paper does not address it.

#### I-5: The QSH resistance is a peak, not a plateau (B-02)

Fig. 1f peaks near 15 kΩ at −0.52 V/nm and reads about 10.5 kΩ at +0.5 (h/2e² = 12.9 kΩ), and ED Fig. 6a agrees. ED Fig. 7f, also 3.65°, reads 11.5 and 5.3 kΩ. The QSH identification by nonlocal and in-plane data stands; the supported statement about the value is a resistance of order h/2e² near |E| ≈ 0.5 V/nm, not a quantized plateau.

## 4. Minor and cosmetic points

- A-02: prior Dirac-like reports in twisted WSe₂ [C-009, C-010] deserve discussion.
- B-01: the ν = −1 insulator appears only at finite E; "> 1 MΩ" exceeds the colour scale.
- C-02: the fan lines imply a moiré density about 6 % below that of 3.65°; the ratios of the slopes are unaffected.
- B-05: Rxx is about 3 kΩ, not below 2 kΩ, at |E| = 0.3.
- C-03: the −6 explanation is untested.
- C-04: Rxx is not below 0.01 h/e² at every plateau; higher plateaus are weak.
- C-07: in ED Fig. 3, Rxx is 0.025–0.08 h/e², not vanishing.
- C-08: the field range is shown only for negative E to 0.2 V/nm.
- D-01: "weakly metallic" holds in the 3.65° device (about 2.0 to 1.4 kΩ on cooling); the additional device rises from about 2.9 to 3.2 kΩ (ED Fig. 5c), although the text calls the results similar.
- D-02: the rise is a factor of about 4.7, not nearly 10; the ED Fig. 5 caption factors (about 3.5 and 2.9) are likewise overstated.
- D-04: the −0.3 V/nm curve does not decrease on cooling.
- E-01: below 3° the resistance is 20–70 % under h/2e² and 2.29° has no plateau.
- E-03: at 3.89°, which the sentence includes, the resistance stays below about 2.3 kΩ, with no near-quantized peak (ED Fig. 7g).
- E-04: fans are faint at 3.38° and largely absent at 3.89°.
- E-05: Ref. 47 predicts localization at low temperature, not robustness [C-006].
- F-04, F-06: the degeneracy mechanisms are asserted; three different explanations are given for the electron side.
- F-08: no mobility or spin transport is shown.
- Cosmetic: Fig. 3c colours are described differently in text and legend; "Landan", "hots", "insulating insulator"; lock-in frequency "<37 Hz" versus "<23 Hz".

## 6. References

- Refs. 30 and 29 do not support an extended gapless phase in two dimensions [C-001, C-002].
- Ref. 47 does not support robustness against localization (abstract read) [C-006].
- Ref. 49 does not discuss the C2zT protection it is cited for [C-008]; Ref. 48 was read only as an abstract and could not be judged [C-007].
- Refs. 39, 44 and 20 support their use [C-004, C-005, C-010]; Ref. 39's 3.5° data bear on the boundary.
- Uncited and relevant: [C-003], [C-009].

## 7. Methods

Device design and the combination of local, nonlocal and in-plane-field transport are sound. The gaps are: no twist-angle or density calibration or uncertainty; no rule for drawing fan guides or index plots from raw minima; an Ec criterion mixing "peak or saturation"; an unexplained difference between two 3.65° data sets; no band calculation; no data-availability statement.

## 8. What would settle the open questions

Smallest set for the main issues (1–3):

1. Cyclotron mass versus density on both sides of ν = −2, and tilted-field evolution of the sequence.
2. A multiband Landau-level calculation at the measured angles, including layer bias, that reproduces the hole sequence, the Rxy values and the electron plateau positions.
3. Twist angles with uncertainties, a device between 2.89° and 3.38°, and edge-transport tests beyond Ec.

Also useful:

4. Compressibility at B = 0, looking for a density of states that vanishes linearly.
5. A comparison with the 3.5° device of Ref. 39.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: six-fold Dirac fermions emerge | established in part |
| B-02: QSH with nearly quantized h/2e² | established in part |
| F-02: Dirac semimetal over broad field range | established in part |
| C-02: six-fold hole-side sequence | established |
| C-05: half-integer intercepts, both sides | established in part |
| C-06: Dirac fermions with a π Berry phase | established in part |
| E-06: beyond Ec is QSH | established in part |
| E-08: critical angle 3.3° | established in part |
| E-09: complete phase diagram | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SOC gaps Dirac points | 1 | Supported | — | Medium |
| A-02 | Realizations remain elusive | 2 | Partially Supported | Minor | Medium |
| A-03 | Broken inversion extends gap closing | 3 | Contradicted | Major | Medium |
| B-01 | ν=−1 insulator | 1 | Partially Supported | Minor | Medium |
| B-02 | Nearly quantized h/2e² | 2 | Partially Supported | Major | Medium |
| B-03 | Consistent with helical edges | 2 | Supported | — | Medium |
| B-04 | In-plane magnetoconductance | 2 | Supported | — | Medium |
| B-05 | Rxx < 2 kΩ for |E|<0.3 | 1 | Partially Supported | Minor | High |
| B-06 | Signals vanish at small E | 1 | Supported | — | Medium |
| C-01 | Linear hole-side minima | 1 | Supported | — | High |
| C-02 | Hole sequence, g=6 | 2 | Supported | — | Medium |
| C-03 | −6 from splitting | 2 | Partially Supported | Minor | Medium |
| C-04 | Electron plateaus, g=2 | 2 | Partially Supported | Minor | High |
| C-05 | Half-integer intercepts | 2 | Partially Supported | Major | Medium |
| C-06 | Dirac sequence with π Berry phase | 3 | Partially Supported | Major | Medium |
| C-07 | Other fillings and device | 1 | Partially Supported | Minor | High |
| C-08 | Persists for |E|<0.3 | 1 | Partially Supported | Minor | High |
| D-01 | Weakly metallic | 2 | Partially Supported | Minor | High |
| D-02 | Order-of-magnitude rise | 1 | Partially Supported | Minor | High |
| D-03 | ν=−2.5 metallic | 1 | Supported | — | High |
| D-04 | Decreases on cooling |E|≤0.3 | 1 | Partially Supported | Minor | High |
| E-01 | Plateau below 3° | 2 | Partially Supported | Minor | High |
| E-02 | No fan below 3° | 1 | Supported | — | High |
| E-03 | Dip and peak above 3.3° | 2 | Partially Supported | Minor | High |
| E-04 | Well-defined fans | 2 | Partially Supported | Minor | Medium |
| E-05 | Robust against localization | 2 | Unsupported | Minor | Medium |
| E-06 | Beyond Ec is QSH | 2 | Partially Supported | Major | Medium |
| E-07 | Ec linear in θ | 1 | Supported | — | Medium |
| E-08 | Critical angle 3.3° | 2 | Partially Supported | Major | Medium |
| E-09 | Complete phase diagram | 2 | Partially Supported | Major | High |
| F-01 | Six-fold Dirac fermions | 3 | Partially Supported | Major | Medium |
| F-02 | Dirac semimetal, broad E range | 3 | Partially Supported | Major | Medium |
| F-03 | C2xT protection | 3 | Contradicted | Major | High |
| F-04 | Degeneracy counting | 2 | Unsupported | Minor | Medium |
| F-05 | C2zT in graphene | 1 | Supported | — | Medium |
| F-06 | C3 breaking on electron side | 3 | Unsupported | Minor | Medium |
| F-07 | Ising spin-valley character | 1 | Supported | — | Medium |
| F-08 | High-mobility spintronics | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Murakami (2007) | full_text | confirmed |
| C-002 | S. Murakami (2007) | full_text | confirmed |
| C-003 | T. Devakul (2021) | full_text | confirmed |
| C-004 | K. Kang (2024) | full_text | confirmed |
| C-005 | S. Xu et al. (2017) | full_text | confirmed |
| C-006 | H. Suzuura (2002) | abstract | confirmed |
| C-007 | F. D. M. Haldane (1988) | abstract | confirmed |
| C-008 | A. A. Soluyanov (2011) | full_text | confirmed |
| C-009 | Z.-Y. Cao et al. (2025) | abstract | confirmed |
| C-010 | L. Ma et al. (2025) | full_text | confirmed |
| C-011 | P. Středa (1982) | abstract | unverified |
| C-012 | A. Roth et al. (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material or raw data; plot values were read from rendered figures (typical reading error ± 0.5 kΩ, ± 0.15 T).
- References read as preprints only: C-001 to C-005, C-008, C-010. Abstract only: C-006, C-007, C-009, C-012. C-011 is unverified and no finding rests on it.
- Most background references were not looked up.
- The band-overlap and Zeeman readings are alternatives, not demonstrated explanations.
- Many claim quotations contain mathematics that does not survive text extraction; Phase 7 rechecked by hand only those behind Major and Contradicted findings (07_verification.md).
- No person has checked this review.
