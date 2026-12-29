# Review of "Reflection phase of a Kondo quantum dot probed by Fabry–Pérot interferometry"

| | |
|---|---|
| Paper | arXiv:2612.11011v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Fabry–Pérot fringe phases next to a quantum dot with a zero-bias Kondo-type peak, at six barrier asymmetries. It reports that the accumulated reflection phase goes from 0 to 2π as predicted by a scattering model, with an unexpected continuous crossover. The theory relation holds, the data are public, and the paper's phase curves can be reproduced from them. A fringe-phase feature across the valley grows with asymmetry. The quantitative values do not stand as written. They depend on fitting the background drift on one side of the valley: fitting the other side gives totals between 0.1 and 0.8π for all six configurations. The regime (U/Γ ≈ 1) and the near-symmetry calibration also weaken the comparison with theory, although the model's 0 and 2π limits do not depend on U/Γ.

**In plain language.** The experiment listens to how electron waves bounce off a tiny trap of electrons. The pattern clearly changes as the two entrances of the trap are made unequal. But the exact numbers depend on how a slow background trend is removed, and another reasonable choice gives very different numbers. So the reported agreement and disagreement with theory are not yet settled.

## 2. What the paper establishes

- The device shows a zero-bias ridge in an odd valley (A-03), with a width-based TK near 1 K (A-04, with caveats), and the occupancy is held along the studied line (A-05). Cavity level spacing is consistent with its length (A-02).
- In the scattering model, the reflection phase is δ plus an asymmetry term, and the total over a wide range is 0 or 2π (B-03, B-04, B-05, B-07).
- The fringe distortion across the valley depends on the asymmetry under either drift choice (D-02); non-universality in reflection follows from the scattering matrix and is seen qualitatively (D-07).
- Database and analysis notebook are deposited, and Fig. 3h was reproduced from them (A-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The phase totals depend on the drift fit (C-01, C-02, C-03, C-06)

The paper subtracts a line fitted to the fringe phase on the low-VDR side only. Re-running the pipeline on the deposited data [C-008] with the line fitted on the high-VDR side gives:

| ΓR/ΓL | 0.15 | 0.3 | 0.7 | 0.9 | 1.2 | 3 |
|---|---|---|---|---|---|---|
| total, low-side fit (π) | 0.06 | 0.40 | 1.11 | 1.86 | 1.87 | 2.15 |
| total, high-side fit (π) | 0.75 | 0.35 | 0.09 | 0.46 | 0.47 | 0.58 |
| within ±10 mV, low (π) | 0.13 | 0.28 | 0.79 | 1.13 | 1.24 | 1.76 |
| within ±10 mV, high (π) | 0.33 | 0.26 | 0.47 | 0.70 | 0.85 | 1.30 |

![Drift-subtracted fringe phase with the line fitted on each side](figures/drift_side.png)

*What to look at. Re-computed for this review from the Zenodo data of Fossion et al., 10.5281/zenodo.24926851 (CC-BY-4.0); the left panel repeats Fig. 3h of arXiv:2612.11011, the right panel changes only the side used for the drift fit. Vertical offsets 0.5π.*

The high-side fit is not claimed to be correct: it leaves a slope on the low side and a non-null curve at 0.15. The point is that the drift is not one line across the scan. At ratio 0.15, where no dot phase is expected, the two sides differ by 0.011π/mV, which over 66 mV is 0.7π. The model's own tails do not explain the difference: with ΓR fixed they are symmetric about mid-valley, and with ΓR rising with VDR they differ too little and, above ratio 0.3, in the opposite direction. The low-side choice has a case in its favour: the right barrier is most closed there, curve a comes out flat, and the high-side fit makes the two most asymmetric curves fall before the valley, which Eq. 1 does not predict. What survives is a valley-local feature that grows with asymmetry. An independent drift measurement per configuration would resolve this.

#### I-2: The crossover width rests on poorly constrained totals and ratios (D-01; A-06 is Minor)

The configurations labelled 0.7, 0.9 and 1.2 have G/Gmax = 0.96, 0.995 and 0.991; ±2% in G/Gmax moves 0.9 and 1.2 anywhere from 0.73 to 1.41, including 1; the points at 0.3 and 0.7 move much less. The fringe amplitudes do not follow the |t|²|r| expected for the quoted ratios (Topic 3 of the methods; this estimate assumes a fixed mirror and coherence). The companion paper on the same device reports an abrupt π shift of the oscillation phase at the conductance maximum [C-001], a different cut that this paper does not discuss. Intermediate values do appear, notably at 0.3, but the statement that the crossover spans almost a decade needs error bars on both axes. A second determination of the couplings would resolve it.

#### I-3: Comparison with local-moment, zero-temperature theory (A-07, D-06)

U = 350 µeV and Γ = 320–380 µeV give U/Γ ≈ 0.9–1.1, against U/Γ = 6 in the simulations. The cavity also modulates ΓR and TK [C-001]. With T/TK ≈ 0.05 (from the 50 mK base temperature; the electron temperature is not stated), temperature alone is an unlikely cause of the smooth crossover unless dephasing or heating is larger; charge fluctuations, gate-dependent couplings, cavity modulation and drift are not excluded. The model's limiting totals are independent of U/Γ, so the regime bears on the shape, the finite-window totals and the Kondo-regime description. A finite-U calculation with these included, run through the same analysis, would test whether anything is left to explain.

#### I-4: The two-step shape and the 50 µeV scale at ratio 3 (C-04, D-04)

The first step of curve f is a single +0.80π jump between adjacent points 1 mV apart. The other branch, −1.20π, turns the total from 2.15π into 0.15π. Its width is not resolved, and the fringe amplitude there falls to about a tenth of its usual value. Eq. 1 favours the rising branch, but the data do not fix it. The second rise, about 0.5π over 3 mV (about 55 µeV), is sampled and consistent with the quoted scale. Finer sampling, or tracking the complex Fourier amplitude through the jump, would fix its sense.

## 4. Minor and cosmetic points

- A-06: the inversion of G/Gmax is ill-conditioned near symmetry and no uncertainty is given; the ratios at 0.15, 0.28, 0.66 and 2.96 are stable to ±2%.
- A-04: TK errors are fit errors only; Eq. S1 is used outside U ≫ Γ.
- B-02: [7] reports a phase evolution that disagreed with the prediction [C-003]; only [9] supports π/2 locking as cited [C-002].
- B-06: the code test uses clean simulated maps only.
- C-05: resemblance to the U/Γ = 6 curve is not a test at U/Γ ≈ 1.
- C-07: the Fig. 4a values are typed into the notebook and differ from the Fig. 3h end points by up to 0.25π [C-008].
- D-05: the phase curve in Fig. 4c uses Γ = 40 µeV and ratio 4.17 (caption: Γ ≃ 50 µeV); the conductance curve uses Γ = 51.5 µeV and sin instead of sin² [C-008]. Γ = 40–50 µeV would mean TK of a few mK or less.
- D-03 (cosmetic): "0 to π" means the mid-valley plateau.
- Also: Ref. [25] is a placeholder, and the discussion it is cited for is not in the supplement. Eq. S3 needs the arctangent branch in (0, π) (the notebook uses it). The notebook comment says the Fig. 4c drift is fitted on the high-VDR side, but the sweep order makes it the low side.

## 6. References

[24] supports its use; [9] supports π/2 locking; [7] does not support it as cited; [15], [22], [10] and [20] support in part. [8] and [21] were not read; no finding rests on them.

## 7. Methods

Public data and code are a clear strength. RF conductance is calibrated against a low-frequency measurement (Fig. S1). The gaps are the drift model, the absence of any uncertainty, the ill-conditioned calibration near symmetry, the unused fringe-amplitude check, and the regime of the model comparison.

## 8. What would settle the open questions

No Critical finding. In order of weight:

1. Drift measured independently for each configuration over the same VDR window (I-1).
2. Finer VDR sampling through the jump at ratio 3, ideally in a second cool-down (I-4).
3. Couplings determined independently near symmetry, with errors (I-2).
4. Fringe visibility and phase against a finite-U model with cavity-modulated ΓR, at measured parameters (I-2, I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: reflection phase of a Kondo-regime dot probed | established in part |
| B-01: transmission phase locks near π/2 | established |
| B-04: model total is 0 or 2π | established |
| C-06: measurements reproduce 0 and 2π | established in part |
| D-01: continuous crossover over a decade | established in part |
| D-02: strong dependence on asymmetry | established |
| D-06: zero-temperature single-level description incomplete | established in part |
| D-07: reflection channel non-universal | established |
| D-08: reflection phase largely unexplored | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heterostructure parameters | 1 | Supported | none | Medium |
| A-02 | Cavity level spacing | 1 | Supported | none | High |
| A-03 | Zero-bias Kondo ridge | 1 | Supported | none | Medium |
| A-04 | Kondo temperature | 2 | Partially Supported | Minor | Medium |
| A-05 | Occupancy held along the blue line | 1 | Supported | none | Medium |
| A-06 | Asymmetry ratio from conductance | 2 | Partially Supported | Minor | High |
| A-07 | Probe of a Kondo-regime dot | 2 | Partially Supported | Major | Medium |
| A-08 | Data availability | 1 | Supported | none | High |
| B-01 | Transmission-phase universality | 1 | Supported | none | High |
| B-02 | Experimental citations for the locking | 1 | Partially Supported | Minor | High |
| B-03 | Reflection phase of the scattering model | 2 | Supported | none | High |
| B-04 | Only 0 or 2π in the model | 2 | Supported | none | High |
| B-05 | Fringes displace with the dot phase | 1 | Supported | none | High |
| B-06 | Code validation on simulated maps | 2 | Partially Supported | Minor | High |
| B-07 | Finite gate range | 1 | Supported | none | Medium |
| C-01 | Drift subtraction isolates the dot phase | 3 | Unsupported | Major | High |
| C-02 | No shift at small ratio | 2 | Partially Supported | Major | High |
| C-03 | Progressive growth from 0 to 2π | 3 | Partially Supported | Major | High |
| C-04 | Two steps of π at ratio 3 | 3 | Partially Supported | Major | High |
| C-05 | Shape predicted at U/Γ = 6 | 2 | Partially Supported | Minor | High |
| C-06 | Limits reproduced by measurement | 3 | Partially Supported | Major | High |
| C-07 | Plotted totals of Fig. 4a | 2 | Partially Supported | Minor | High |
| D-01 | Continuous crossover over a decade | 3 | Partially Supported | Major | Medium |
| D-02 | Strong dependence on asymmetry | 2 | Supported | none | Medium |
| D-03 | Range 0 to π | 1 | Partially Supported | Cosmetic | High |
| D-04 | Separate 50 µeV scale | 3 | Partially Supported | Major | High |
| D-05 | Model with Γ ≃ 50 µeV | 2 | Partially Supported | Minor | High |
| D-06 | Zero-temperature single-level description incomplete | 3 | Partially Supported | Major | Medium |
| D-07 | Reflection channel non-universal | 2 | Supported | none | Medium |
| D-08 | Reflection phase largely unexplored | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fossion et al., arXiv:2511.07232 | full_text | confirmed |
| C-002 | Takada et al., PRL 113, 126601 (preprint) | full_text | confirmed |
| C-003 | Ji et al., Science 290, 779 (preprint) | full_text | confirmed |
| C-004 | Gerland et al., PRL 84, 3710 (preprint) | full_text | confirmed |
| C-005 | Pustilnik and Glazman, JPCM 16, R513 (preprint) | full_text | confirmed |
| C-006 | Brun et al., PRL 116, 136801 (preprint) | full_text | confirmed |
| C-007 | Kretinin et al., PRB 85, 201301 (preprint) | full_text | confirmed |
| C-008 | Zenodo record 10.5281/zenodo.24926851 | full_text | confirmed |
| C-009 | Schuster et al., Nature 385, 417 (ref. [8]) | metadata | unverified |
| C-010 | De Gennes and Friedel, J. Phys. Chem. Solids 4, 71 (ref. [21]) | metadata | unverified |

## Appendix C: Limits of this review

- One map per configuration exists; no repeat could be checked.
- The notebook was read, not executed (SciPy was not available); the phase extraction was re-implemented with numpy. The Fig. 4b,c fits were not re-run.
- The paper's background references were checked by record only. [8] and [21] were not read (unverified); no verdict rests on them.
- Published versions of C-002 to C-007 were not opened; preprints were read, in the relevant passages.
- Novelty was checked with one web search.
