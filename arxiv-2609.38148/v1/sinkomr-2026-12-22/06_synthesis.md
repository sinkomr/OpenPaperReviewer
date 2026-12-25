# Review of "Anisotropic interface-confined superconductivity in FeTe-based heterostructures"

| | |
|---|---|
| Paper | arXiv:2609.38148v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the diamagnetic response of six FeTe-based films with a tunnel-diode resonator and converts it to a penetration depth with a thin-disc London model. The disc electrodynamics is correct: an independent solution in this review reproduces the plotted calibration. The main limit is that the absolute scale is not measured. λ(0) comes from a Drude estimate (1.14 µm), although the paper's own Ref. [30] reports 0.52 µm in stoichiometric FeTe. The geometry radius is not explained, no background run is described, and the total signal varies twelvefold between samples. Four of six curves are later attributed to a distribution of Tc, which limits the statements that broad transitions need no inhomogeneity and that the gap is anisotropic. No headline claim fails in every form, so there is no Critical finding; several need narrowing.

**In plain language.** The authors cooled six thin superconducting films and watched how well they push out a weak magnetic field. Turning that signal into a physical length needs a number they estimated rather than measured. The data do show screening, but several conclusions about how the electrons pair are stronger than the evidence.

## 2. What the paper establishes

- Each film shows diamagnetic screening that starts within about 1 K of the resistive transition (A-01).
- For a thin film with Pearl length comparable to a few percent of its radius, assuming perfect screening at T = 0 is wrong; the disc calculation is sound and reproducible (B-03).
- With λ(0) left free, the 4TL CrTe2 and 6SL MnBi2Te4 curves follow a clean d-wave form closely (D-04).
- For 10 nm thickness and λ(0) of 1.1–1.6 µm, vortex unbinding does not explain the low curves (E-03); the λ(0) derived from He et al.'s data follows from those numbers (E-04).
- Films with a topologically trivial overlayer superconduct, so overlayer topology is not needed (F-05); lower Tc at 2 TL matches earlier work (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute scale is assumed, not measured (B-01, B-02, B-05, E-01)

Every curve is forced to χ(0) = −0.7. The "tens of percent" deficit, the absolute λ(T) and "λ(0) of order 1 µm" follow from the Drude input. Ref. [30] measures 522 ± 22 nm in FeTe films, which would give −0.90 to −0.95. The mass of 46 is a d_xy-type value [56] and is not shown to describe the condensate. The stated lower bound of 1.14 µm also exceeds the 0.90 µm the paper derives in Sec. V for a Bi2Te3/FeTe film. a = 2.55 mm is not derived from the 3×4 mm size (area radius 1.95 mm, χ = −0.65), no background is described, and total Δf ranges from 8.6 to 105 kHz. Resolution: measured λ(0) and a per-sample frequency-to-χ calibration.

#### I-2: Breadth without inhomogeneity holds for part of the data only (C-01, D-10)

At the assumed λ(0) a homogeneous d-wave film gives χ = −0.60 at half Tc; four of the six curves are at −0.27 to −0.44 (Fig. 3a). The paper itself then assigns those four to a Tc distribution, without modelling one. Resolution: forward-model each χ(T).

#### I-3: The λ(T) versus R(T) match is not a test (C-02)

The visible step in Fig. 5 lies where |χ| is below about 0.04, because λ is plotted linearly up to 90 µm. λ also falls above its peak in two samples. Onsets agree; sharpness is not shown to agree.

#### I-4: Gap conclusions rest on two fitted samples (D-01, D-02, D-05)

A clean homogeneous isotropic s-wave state does not describe the data if all of Δf is superconducting, but inhomogeneity and background are open. Nodal behaviour is supported over the full range by two films with fitted λ(0); 4TL needs 1.595 µm, above the paper's own bound of about 1.2 µm, and Table I predicts no 1.1–1.6 µm range.

#### I-5: Overlayer independence and interface origin are not isolated (F-01, F-02)

One film each for Bi2Te3 and MnBi2Te4, FeTe thickness varies with sample, and two identical-recipe films differ as much (n = 1.5 and 1.9) as different overlayers. There is no bare or Te-free-capped control, and bare Te-annealed stoichiometric FeTe superconducts [29], although as-grown bare FeTe does not [26], [30].

## 4. Minor and cosmetic points

- A-02: residual dc field not reported; first-entry estimate 0.2 Oe.
- A-03: no structural data for these films shown (Cannot Evaluate).
- A-04: two-coil stiffness data on FeTe bilayers already exist [26].
- B-04: thickness does affect χ(0) and the bound when λ(0) is the input; 6 nm at 1.14 µm is equivalent to 1.47 µm at 10 nm, not 0.88 µm.
- B-06: exponents survive the χ(0) scan; disorder numbers do not, and Fig. 6 goes outside it.
- B-07: Λ/λ is about 100, not 1000; Λ = λ²/d and 2λ²/d both appear.
- C-03: whole-sample coverage is not quantified.
- D-03: no fit uncertainties; a kink near 2 K (close to the helium λ point, a hypothesis) lies in the fit window.
- D-06: n near 1.9 gives T* above Tc by Eq. (1).
- D-07: the weak-disorder bound holds for n ≲ 1.6 only.
- D-08: the Born argument covers a fully T² law, not intermediate exponents.
- D-09: the four curves are not below d-wave at the lowest temperatures.
- E-02: the stiffness bound assumes d = 6–10 nm (stated), a d-wave form near Tc and an onset criterion; the 4TL fit exceeds it.
- F-03: the Te-reservoir reading is a hypothesis, as the paper indicates.
- Citations: [86] (title on nickelates) is cited for cuprates, judged from the title only; 'stoichiometric bulk FeTe' with [29] refers to films.
- The arXiv listing shows seven authors while the PDF prints eight.

## 6. References

[30], [29], [27], [26], [82] and [18] were read in full text of their arXiv versions. [30], [27], [26], [82] and [18] support their uses; [29] supports in part ("bulk"). [56] supports the Table I mass only in part (arXiv version). [79], [57], [84], [86] and Prozorov and Kogan's 2011 review (benchmark for checklist item P-22) were checked as records only. The other references were not individually checked.

## 7. Methods

Sound: the thin-disc solution, disclosure of λ(0) as a free parameter in Fig. 6, and showing raw Δf. Gaps: no background or per-sample calibration, assumed λ(0), no fit uncertainties, linear-axis comparison with transport, companion pieces with unstated air exposure, no controls or replicates, no data statement.

## 8. What would settle the open questions

1. Measure λ(0) on companion pieces (scanning SQUID or two-coil). Smallest set, with item 2, for the Major findings.
2. Publish outline, background run and Δf-to-χ factor for each film; test against a reference film.
3. Forward-model χ(T) with a gap function and with a Tc distribution.
4. Run bare and Te-free-capped FeTe controls and replicate overlayers at one FeTe thickness.
5. Temperature sweep of the empty coil through 2.2 K; I–V curves for BKT.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: normalization fails by tens of percent | established in part |
| B-02: calibration and λ(T) | established in part |
| C-01: breadth without inhomogeneity | established in part |
| C-02: λ(T) tracks resistance | established in part |
| D-01: not isotropic s-wave | established in part |
| D-02: anisotropic, possibly nodal | established in part |
| E-01: λ(0) of order 1 µm | established in part |
| F-01: no overlayer dependence | established in part |
| F-02: interfacial FeTe origin | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Screening onset matches resistive onset | 1 | Supported | none | High |
| A-02 | Linear Meissner regime without vortices | 1 | Partially Supported | Minor | Medium |
| A-03 | Atomically sharp interfaces | 1 | Cannot Evaluate | Minor | Low |
| A-04 | First whole-sample measurement | 2 | Partially Supported | Minor | Medium |
| B-01 | Conventional normalization fails | 2 | Partially Supported | Major | High |
| B-02 | Calibration and inversion to λ(T) | 2 | Partially Supported | Major | High |
| B-03 | Numerics agree with Brandt | 1 | Supported | none | Medium |
| B-04 | Thickness uncertainty is immaterial | 2 | Partially Supported | Minor | High |
| B-05 | Drude value bounds λ(0) from below | 2 | Unsupported | Major | Medium |
| B-06 | Conclusions unchanged across χ(0) range | 2 | Partially Supported | Minor | High |
| B-07 | Pearl length versus λ | 1 | Contradicted | Cosmetic | High |
| C-01 | Broad transitions without inhomogeneity | 2 | Partially Supported | Major | High |
| C-02 | λ(T) tracks resistance | 2 | Partially Supported | Major | High |
| C-03 | Coherent state across the whole sample | 2 | Partially Supported | Minor | Medium |
| D-01 | Not isotropic s-wave | 2 | Partially Supported | Major | Medium |
| D-02 | Anisotropic, possibly nodal | 2 | Partially Supported | Major | Medium |
| D-03 | Exponents between 1 and 2 | 2 | Partially Supported | Minor | Medium |
| D-04 | Two samples follow d-wave | 2 | Supported | none | High |
| D-05 | λ(0) range independently expected | 2 | Contradicted | Major | High |
| D-06 | Crossover temperature range | 2 | Contradicted | Minor | High |
| D-07 | Disorder far from destroying nodes | 2 | Partially Supported | Minor | Medium |
| D-08 | Born scattering excluded | 2 | Partially Supported | Minor | Medium |
| D-09 | Four samples below d-wave everywhere | 1 | Contradicted | Cosmetic | High |
| D-10 | Near-linear curves reflect Tc distribution | 2 | Unsupported | Major | Medium |
| E-01 | λ(0) of order 1 µm | 2 | Partially Supported | Major | High |
| E-02 | Upper bound on λ(0) | 2 | Partially Supported | Minor | Medium |
| E-03 | BKT does not explain low curves | 1 | Supported | none | Medium |
| E-04 | Comparison with He et al. | 1 | Supported | none | High |
| F-01 | No dependence on overlayer | 2 | Partially Supported | Major | High |
| F-02 | Interfacial FeTe as common origin | 2 | Partially Supported | Major | Medium |
| F-03 | Overlayer acts chemically | 2 | Unsupported | Minor | Medium |
| F-04 | Tc follows overlayer thickness | 1 | Supported | none | Medium |
| F-05 | Overlayer topology does not produce pairing | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [30] Li et al. | full_text | confirmed |
| C-002 | [29] Yan et al. | full_text | confirmed |
| C-003 | [18] He et al. | full_text | confirmed |
| C-004 | [27] Yan et al. CrTe2/FeTe | full_text | confirmed |
| C-005 | [26] Yan et al. (Pb,Sn)Te/FeTe | full_text | confirmed |
| C-006 | [56] Lin et al. | full_text | confirmed |
| C-007 | [82] Kogan et al. | full_text | confirmed |
| C-008 | [79] Hirschfeld and Goldenfeld | metadata | unverified |
| C-009 | [86] Shi et al. | metadata | unverified |
| C-010 | [57] Tamai et al. | metadata | unverified |
| C-011 | Prozorov and Kogan (checklist benchmark) | metadata | unverified |
| C-012 | [84] Nelson and Kosterlitz | metadata | unverified |

## Appendix C: Limits of this review

No raw data, supplementary material or background runs were available. Most references were not checked individually, including [19] and [25]. Journal versions of [27], [29] and [56] were not read. P-22 rests on unverified judgement. Numbers read from plots carry about ±0.02 in χ and ±0.05 in n. The thin-disc solver is this review's own and models a disc, not a rectangle.
