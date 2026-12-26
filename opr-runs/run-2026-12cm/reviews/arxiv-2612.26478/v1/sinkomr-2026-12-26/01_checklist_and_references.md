# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal XRD; resistivity and its derivative; EDX; tight-binding Fermi-volume modelling; Drude analysis. Ad hoc items are written for XRD/order-parameter analysis, the Fermi-volume model and the derivative analysis.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | XRD, Tmin, V_FS |
| P-3 | Do headline quantities carry uncertainties and is their origin stated? | C-UNCERTAINTY | Ts, Tmin, δ, n, τ⁻¹ |
| P-4 | Are uncertainties carried into derived quantities, including model assumptions? | C-UNCERTAINTY | Fig. 5 |
| P-5 | Are instruments and thermometry calibrated? | C-UNCERTAINTY | XRD, ρ |
| P-6 | Is there a null case where the effect is absent? | C-CONTROLS | x ≥ 0.16 crystals |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS | dρ/dT minimum, τ⁻¹ drop |
| P-8 | Are processing steps described and robust? | C-PROCESSING | dρ/dT, smoothing, fits |
| P-9 | Are unprocessed data shown? | C-PROCESSING | diffraction peaks |
| P-10 | Is evidence in proportion, with more than one line per headline claim? | C-EVIDENCE | headline claims |
| P-11 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusions |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | α fit, n, τ⁻¹ |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Fig. 1, 2 |
| P-15 | How many independent crystals support each result? | C-STATISTICS | all |
| P-16 | Does the scatter suit the measurement? | C-STATISTICS | Fig. 2, 5 |
| P-17 | Is the order-parameter exponent fitted with stated range, not assumed? (reviewer judgement) | ad hoc | §2.1 |
| P-18 | Is the XRD detection limit for orthorhombic splitting stated? (reviewer judgement; comparison: capacitance dilatometry, arXiv:1607.01288) | ad hoc | x ≥ 0.16 |
| P-19 | Do model carrier densities agree with measured ones? (benchmark: Watson et al., PRL 115, 027006) | ad hoc | Fig. 5 |
| P-20 | Does the model conserve charge across temperature? (benchmark: Rhodes et al., PRB 95, 195111) | ad hoc | 100 K and 300 K surfaces |

No core card was dropped. The blinding item of C-CONTROLS was not carried over: it does not apply to this kind of measurement.

## Part B: Reference triage

Record check: all 46 entries were checked by DOI with `verify_citations.py`. 44 matched at once; [19] was found under doi:10.1038/s42005-022-00873-8 (the DOI first tried was the reviewer's own construction, not the paper's); [41] is not in the registry under the DOI the reviewer built from the volume and article number, and its preprint arXiv:2602.20756 matches title and authors. One notice: [44] has an erratum (doi:10.1038/nmat4535); no claim here depends on it.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 | sole support for carrier drop below Ts | p. 2 | matches | high |
| 16 | xc, Curie–Weiss susceptibility argument | pp. 2, 11 | matches | medium |
| 17 | 35 T minimum; quantum-critical transport | pp. 3, 10–12 | matches | high |
| 18 | source of m* = 6 mₑ; no mass divergence | pp. 2, 9 | matches | high |
| 21 | source of x = 0 a, b data | pp. 3–6 | matches | medium |
| 22 | source of x = 0 c data | pp. 3, 8 | matches (text says 2016; record 2010) | low |
| 23 | superconducting fluctuations | pp. 3, 10, 12 | matches | medium |
| 28 | basis of model, µ(T) | pp. 5, 8 | matches | high |
| 29 | basis of nematic model | p. 5 | matches | high |
| 31, 32 | topology of nematic Fermi surface | pp. 5, 10 | matches | medium |
| 33 | tetragonal x = 0.18 resembles 100 K FeSe | p. 5 | matches | medium |
| 35 | prior scattering-only attributions | p. 11 | matches | medium |
| 38, 39 | local fluctuations | p. 11 | matches | medium |
| 41, 42 | electron–phonon candidate | p. 11 | see above / matches | low |
| 19 | both nematic and magnetic fluctuations; A | pp. 2, 11 | matches | medium |

Background, low priority: [1–14, 20, 24–27, 30, 34, 36, 37, 40, 43–46]; records match.

Incomplete or wrong citations: the supplementary text (p. 16) cites [37] for Khasanov's data, which is [22]; [46] is cited only in Section 8.3.

Relevant work not cited: L. Wang et al., "Superconductivity-enhanced nematicity and 's+d' gap symmetry in Fe(Se1−xSx)", arXiv:1607.01288, reports δ(T) for x = 0, 0.08, ~0.15 by capacitance dilatometry. A reader would expect it because the paper claims the first such measurement.
