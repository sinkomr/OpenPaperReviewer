# Review of "Pressure engineering of the excitonic moiré-potential landscape and exciton-charge interplay in semiconductor moiré superlattices"

| | |
|---|---|
| Paper | arXiv:2610.19542, v1 |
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

The paper puts gated WSe2/WS2 bilayers in a diamond anvil cell and follows exciton spectra under pressure. The measured changes are clear: moiré resonances move at different rates, a new resonance appears, and doping-induced shifts of intralayer and interlayer excitons change. The interpretations are weaker than the data. The two model parameters are not separately determined, the topological transition depends on fixed model inputs and is not measured, and the identity of the resonance called a charge-transfer exciton is not secured under doping.

**In plain language.** Squeezing two stacked atom-thin crystals clearly changes how they absorb and emit light. That part is well shown. The explanation of why, and the suggestion that pressure could switch a "topological" property, rest on a simplified model and need further tests.

## 2. What the paper establishes

- A working gated, cryogenic diamond-anvil optical platform with twisted bilayers (A-01, A-02), with a misaligned control (A-07, B-06).
- Distinct pressure evolution of the moiré intralayer resonances, repeated at a second spot (B-01, B-02, B-04, B-05, B-07, B-08).
- The continuum model's forward calculation is correct: the reviewer reproduced its peak positions, the new higher-energy cluster and the two Chern regions (C-05, C-08, C-09, C-10).
- Pressure changes the doping response of both exciton families; the energy step at integer filling grows on the electron and hole sides (E-02, E-05, F-01, F-02).
- The interlayer exciton redshifts and dims under pressure (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The topological transition is a parameter-dependent prediction (C-06, F-03)

The transition is obtained with J = 0.04 eV·nm, a value derived for MoS2 [C-001], and h_z = 1.5 meV. In the reviewer's recomputation the 0.5 GPa representative point has |C| = 1, but the 0.6 GPa (decompression) point already has C = 0. With J 16% lower (the size of change the paper estimates at 3.6 GPa), the 0.5 GPa point is trivial and no compression point has |C| = 1; with J 20% higher the transition lies between 1.2 and 1.8 GPa; with h_z = 0.5 meV, between 2.3 and 3.0 GPa. Nothing topological is measured. In the paper's favour, the text says "suggests", calls for density functional theory, and in every variant tried a boundary still lies between the 0.0 and 3.0 GPa centres. The conclusion nevertheless says "enables". What stands: in this model, pressure can move the lowest exciton band across a Chern boundary, at a pressure that is not fixed. Resolve with a Chern map carrying J, M and h_z uncertainties and a field-dependent measurement.

#### I-2: The fitted potential is weakly constrained (C-02, C-04)

The paper's Fig. S9h gives V* = 34, 29, 36, 32, 34, 42, 47, 47 meV from 0.0 to 3.6 GPa. Both centres rise on compression, but the decompression points break the trend, and the two nominally similar pressures 0.5 and 0.6 GPa differ by 7 meV. The accepted regions use a 30% tolerance and are wide (reviewer: V 18-48 meV at 0.5 GPa, 28-79 meV at 3.0 GPa): a constant V with only Ψ rising, or a constant Ψ with only V rising, also fits every compression pressure. The continuum model also cannot describe the charge-transfer character that the paper assigns to X_III [C-002]. What stands: the allowed band moves outward on compression, so the model needs a stronger confinement, without fixing which parameter or how much. In its favour, the X_I shift it predicts to 3.0 GPa (about −62 meV, using the control device for the background shift) is close to the observed −65 meV, though at 3.6 GPa it is not (−59 against −84). Resolve with confidence regions and a first-principles calculation under pressure.

#### I-3: The doping response of the "charge-transfer exciton" is not secured, nor is its interpretation (D-02, D-03, D-04)

The measured decrease of ΔE (33 to 3.5 meV) is for a traced feature. The neutral-filling X_III fits are continuous with pressure (Fig. S6), which supports its identity there but not the branch followed under doping. At 1.2 GPa the paper's Fig. S5b labels it "X_II or X_III?" and assigns it by its doping behaviour. Naik et al., cited for the charge-transfer character, report that peak III blueshifts under electron doping and that screening alone does not explain these shifts [C-002]. The image-charge model used here also implies, from 1.2 GPa on, that X_III is more compact than X_I, since it shifts less. What stands: the second strong resonance becomes less doping-sensitive under pressure; reduced charge-transfer character is a possible explanation. Resolve with branch-by-branch fits from 0 to 1.8 GPa and an exciton-wavefunction calculation.

## 4. Minor and cosmetic points

- A-03: the <0.1° twist accuracy has no uncertainty.
- A-05: X_I and X_II weights do not fully recover after decompression.
- A-06: "quasi-hydrostatic throughout" sits beside a stated loss of hydrostaticity above 3.0 GPa.
- B-03: X_III "enhanced" weight holds to 3.0 GPa and relative to X_I, not as an absolute value at 3.6 GPa.
- C-01: the Umklapp origin of X_III conflicts with the charge-transfer assignment used later.
- C-03: theory and experiment differ by up to about 25% in fitted quantities.
- C-07: the text says a 1.5 meV splitting; the computed diagram corresponds to ±1.5 meV, a 3 meV splitting (about 13 T at g ≈ −4).
- E-01: 53 meV at 3.0 GPa rests on a weak shoulder; no error bars on U.
- E-04: the mechanism for the larger IX step (deeper potential, more overlap) is neither calculated nor measured; the fitted potential acts on the intralayer exciton, not on doped electrons or the IX. It should be stated as a possibility.

## 6. References

[26] supports the charge-transfer character at ambient pressure but reports the opposite electron-doping shift for that peak. [25] supports the method; its J is for MoS2. [27] supports the repulsion reading of the integer-filling step. [2] supports that 1.5 meV splitting is accessible, not 3 meV at modest field. [43] (read in verification) supports screening-induced redshift in a graphene-covered monolayer, not in a doped moiré bilayer.

## 7. Methods

Sound: calibrated pressure at 4 K with reversibility checks, a misaligned control, a second measurement spot, raw spectra shown beside processed ones. Gaps: no uncertainties on pressure, ΔE, U, V or Ψ; baseline parameters not stated; one moiré device and one pressure cycle; data only on request and no code.

## 8. What would settle the open questions

1. Confidence regions for (V, Ψ) at all pressures, and the Chern boundary over the uncertainty of J, M and h_z.
2. Branch-resolved doping fits at closely spaced pressures between 0 and 1.8 GPa.
3. A first-principles exciton calculation under pressure (wavefunction size, potential).
4. Field-dependent measurements sensitive to the exciton-band topology.
5. A second moiré device; deposited spectra and model code.

Items 1 and 2 would decide most of the Major findings. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: distinct pressure evolutions | established |
| C-02: drastic potential modulation captured by model | established in part |
| C-04: V and Ψ both increase | established in part |
| C-06: feasible topological transition | established in part |
| D-02: CT exciton less doping-sensitive | established in part |
| D-04: reduced CT character | established in part |
| E-02: enhanced IX-charge repulsion | established |
| F-01: pressure control of both interplays | established |
| F-02: tuning knob | established |
| F-03: topology engineering enabled | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Platform | 1 | Supported | none | High |
| A-02 | Two devices | 1 | Supported | none | High |
| A-03 | Twist accuracy | 1 | Partially Supported | Minor | Medium |
| A-04 | Ambient-like spectra | 1 | Supported | none | Medium |
| A-05 | Reversibility | 1 | Partially Supported | Minor | High |
| A-06 | Hydrostaticity | 1 | Partially Supported | Minor | High |
| A-07 | Control has one exciton | 1 | Supported | none | High |
| B-01 | Distinct evolutions | 2 | Supported | none | High |
| B-02 | X_I shift | 2 | Supported | none | High |
| B-03 | X_III shift and weight | 2 | Partially Supported | Minor | High |
| B-04 | X_II | 1 | Supported | none | High |
| B-05 | X_IV | 2 | Supported | none | High |
| B-06 | Control blueshift | 1 | Supported | none | High |
| B-07 | Reproduced at second spot | 1 | Supported | none | High |
| B-08 | X_IV is intralayer | 1 | Supported | none | Medium |
| C-01 | Origin of X_II, X_III | 1 | Partially Supported | Minor | Medium |
| C-02 | Potential modulation captured by model | 2 | Partially Supported | Major | Medium |
| C-03 | Theory agrees with experiment | 2 | Partially Supported | Minor | High |
| C-04 | V and Ψ both increase | 2 | Partially Supported | Major | High |
| C-05 | Deeper and steeper potential | 2 | Supported | none | High |
| C-06 | Feasible topological transition | 3 | Partially Supported | Major | Medium |
| C-07 | Zeeman value | 1 | Contradicted | Minor | Medium |
| C-08 | Two Chern regions | 1 | Supported | none | High |
| C-09 | J and M insensitivity | 1 | Supported | none | High |
| C-10 | X_IV as cluster | 1 | Supported | none | High |
| D-01 | X_I doping shift unchanged | 2 | Supported | none | Medium |
| D-02 | CT exciton less doping-sensitive | 2 | Partially Supported | Major | Medium |
| D-03 | Redshift from screening | 2 | Partially Supported | Major | Medium |
| D-04 | Reduced CT character | 2 | Partially Supported | Major | Medium |
| E-01 | U from 38 to 53 meV | 2 | Partially Supported | Minor | High |
| E-02 | Enhanced IX-charge repulsion | 2 | Supported | none | Medium |
| E-03 | Step is carrier repulsion | 1 | Supported | none | High |
| E-04 | Mechanism: deeper potential | 2 | Unsupported | Minor | Medium |
| E-05 | Hole side | 2 | Supported | none | High |
| E-06 | IX redshift and quenching | 2 | Supported | none | High |
| E-07 | Proposed causes | 2 | Supported | none | Low |
| F-01 | Control of both interplays | 2 | Supported | none | High |
| F-02 | Tuning knob | 1 | Supported | none | Medium |
| F-03 | Topology engineering enabled | 3 | Partially Supported | Major | High |
| F-04 | Underexplored | 1 | Supported | none | Medium |
| F-05 | Supersolid physics | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., PRL 118, 147401 | full_text | confirmed |
| C-002 | Naik et al., Nature 609, 52 | full_text | confirmed |
| C-003 | Tang et al., Nature 579, 353 | full_text | confirmed |
| C-004 | Raja et al., Nat. Commun. 8, 15251 | full_text | confirmed |
| C-005 | Wang et al., Nat. Mater. 22, 599 | full_text | confirmed |
| C-006 | Jiao et al., arXiv:2602.15465 | full_text | confirmed |
| C-007 | Titvinidze et al., PRL 100, 100401 | abstract | confirmed |
| C-008 | Lian et al., Nat. Phys. 20, 34 | metadata | unverified |
| C-009 to C-023 | Background records and notices: refs [45], [55], [33], [28], [1], [34], [36], [38], [41], [46], [24], [40] and its correction, [30] and its correction | metadata | unverified |
| C-024 | Tateiwa and Haga, Rev. Sci. Instrum. 80, 123901 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or authors' code; values were read from figures.
- The reviewer's model calculations assume the Zeeman term h_z τ_z and the listed constants; they are not the authors' code.
- Lian et al. [17] and the background sources C-009 to C-024 were not read; E-03 rests on C-005, and checklist item P-10 (Tateiwa and Haga) is an unverified judgement. arXiv versions, not journal versions, were read for [2], [25], [26], [27], [37], [43].
- One checklist benchmark source (C-024) was not opened.
- Most of the paper's references were checked at record level only or not at all.
