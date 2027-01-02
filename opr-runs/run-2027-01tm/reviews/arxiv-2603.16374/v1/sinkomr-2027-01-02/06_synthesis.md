# Review of "Observation of a Reconstructed Chern Insulator in Twisted Bilayer MoTe2"

| | |
|---|---|
| Paper | arXiv:2603.16374v1 |
| Notices on the paper | none found on the arXiv page; a journal version exists (doi:10.1093/nsr/nwag610), record lookup shows no correction or retraction; its text was not reviewed |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dual-gated transport on twisted bilayer MoTe2 at about 4.54°. The integer quantum anomalous Hall state at ν = −1, its weakening near zero displacement field, and near-quantized Hall states at ν = −1/2 and −0.53 in the main device hold up. The field-induced "fractional Chern insulator" at ν = −2/3, which the abstract highlights, is not established: a |C| = 2/3 state should approach Rxy = 1.5 h/e², the observed maximum is 0.84 h/e², and the Středa slope cannot separate 2/3 from 1 over the available field range.

**In plain language.** The sample is two atom-thin crystal layers twisted against each other, cooled close to absolute zero. It shows several states in which the sideways (Hall) resistance takes a special value set by fundamental constants, and those results are largely convincing for the one device studied. The claim of a more exotic "fractional" version in a magnetic field is not backed by the numbers shown.

## 2. What the paper establishes

- A quantized anomalous Hall state at ν = −1 with hysteresis, a |C| = 1 fan and small Rxx (B-01), whose filling range narrows near zero field (B-03), with an activation-like temperature scale that is non-monotonic in D (B-05). The raw Rxy(T) curves show the trend without any fit.
- At ν = −1/2, a |C| = 1 state: the Rxx valley follows the Středa slope from near zero to 4 T (C-01), and loops reach about 97% of h/e² at 10 mT (C-02). Reading it as a quantum anomalous Hall crystal is appropriately hedged (C-06) and matches exact diagonalization here and elsewhere (C-04, C-05) [C-007].
- At ν = −0.53, loops close to h/e² without a Středa-like dispersion (C-08, C-09), offered with a suitably tentative interpretation (C-10).
- At ν = −2/3 and D/ε0 = 0.15 V/nm, a resistance peak removed by about 0.3 T with a falling activation gap (D-01, D-02); at 0.11 V/nm, a Hall maximum above about 3 T (D-04).
- Methods done well: hysteresis loops at many temperatures and fields, line cuts at several fillings around ν = −1, fan maps to ±4 T, and a second and third device shown.
- Independent, contemporaneous twist-angle data also show integer states at ν = 1/2 and near 0.52 around 4.6° [C-004], and related states occur in a mono-bilayer device [C-005].

## 3. Main problems

### 3.1 Critical

#### I-1: The field-induced state at ν = −2/3 is not shown to be a fractional Chern insulator (D-05, D-06)

*Value.* A gapped state with C = 2/3 has Rxy = 3h/2e² = 1.5 h/e²; at smaller twist angle this is what is measured at ν = −2/3 [C-001]. In Fig. 4h, at 4 T, Rxy peaks at 0.84 h/e² where Rxx has a local minimum of 0.24 h/e². The wiring question of I-3 does not rescue this: for a quantized chiral state the drawn configuration still reads h/(Ce²).

*Slope (calculation).* dν/dB = C·e/(h·n_M) = C × 0.0041 per tesla for n_M = 5.85×10¹² cm⁻². From ν = −2/3, the positions at 4 T are −0.6777 (C = 2/3) and −0.6832 (C = 1), 0.0055 apart. At 4 T the Rxy maximum and Rxx minimum sit at −0.680 ± 0.001, midway between the two. The authors' best reply is Extended Data Fig. 7d, where the Rxx minimum is said to follow C = 2/3: read from the colour map, it is nearer that line around 3.4 T and midway by 4 T, moving faster than either. The signal exists only above about 3 T, so the zero-field origin is assumed, and the overlaid lines are not fits. The conclusion depends little on n_M: a few per cent change moves both predictions by far less than their separation.

The main text calls the state "putative" and asks for verification; the abstract does not. Resolution: a fitted extremum trajectory with free intercept and slope over a wider field range, and Rxy approaching 1.5 h/e² (or h/e²) with falling Rxx on cooling.

![Fig. 4h: Rxy and Rxx versus filling at 4 T](figures/fig4h_crop.png)

*The Rxy maximum near ν = −2/3 stays below 1 h/e². From Fig. 4h of Wu et al., arXiv:2603.16374v1; cropped from the embedded figure, nothing else changed.*

### 3.2 Major

#### I-2: The insulator–metal transition and the field-induced state are at different conditions (D-07)

The suppressed insulator is at D/ε0 = 0.15 V/nm (layer-polarized) below 0.32 T; the Hall feature is at 0.11 V/nm (layer-hybridized) above 3 T (Fig. 4). The abstract's "accompanied by" is not shown. A (D, B) map at fixed ν = −2/3 would settle it.

#### I-3: Rxx and Rxy appear to come from one voltage pair (A-03)

Extended Data Fig. 2b draws current from contact 21 to contact 2 and a single voltmeter across contacts 1 and 3, on either side of the drain, labelled V_xx,xy. If so, "Rxx" and "Rxy" are the field-even and field-odd parts of one signal. Quantized values are still meaningful; values in dissipative regimes (activation data, zero-field Rxx, the 4 T state) are not sheet resistances. State the probes used, or repeat with a standard Hall-bar configuration.

#### I-4: The gap values depend on an unstated and inconsistent fit convention (B-04)

Reading the dashed-line slopes of Extended Data Fig. 5f,g (calculation): the Rxx labels follow R ∝ exp(−Δ/2T), the Rxy labels exp(−Δ/T). The fit windows are short, the plotted "Rxy" behaves as h/e² − Rxy, and fits for three of the six fields, including D = 0 behind the quoted 1.8 K, are not shown. The quoted Rxx values do follow the common exp(−Δ/2T) form where a fit is shown, but the text states no law. The non-monotonic trend survives (B-05); the kelvin values, and the Rxx/Rxy difference the text remarks on, do not carry over without a stated law.

#### I-5: The van Hove explanation is plausible but not tested (B-08)

Fig. 1b is in interlayer potential U_z, with no conversion to D, and no Curie temperature versus D is plotted. The zero-field Rxy(T) of Fig. 2b does show ferromagnetism surviving to higher temperature at intermediate D, so the enhancement is visible; its alignment with the van Hove crossing is not. An independent study reports the same rough coincidence [C-004]. Overlaying a measured or converted vHS trajectory on Fig. 1d, with Tc(D), would test it.

#### I-6: "Robust topological states" and "versatile platform" rest on one device (E-03)

The second device near 4.5° shows only a weak Hall signal at ν = −1 (colour scale ±1 kΩ) and none at −1/2 or −0.53; quantization lasts to about 250 and 150 mK. The broadening of the phase diagram stands for the main device and has outside support [C-004].

## 4. Minor and cosmetic points

- A-02: Ref [4] gives w = −13.3 meV, not 11.3 meV [C-003]; the quoted 33 meV bandwidth is obtained with either.
- Fig. 1b is reproduced only if its U_z is twice the U_z of Eq. (1); define it.
- B-02: at 2 K, Rxy is about 0.98 h/e².
- B-07: the zero-field Rxx peak vanishes in about 100 mT, as domain formation would give; it is not shown to be a new phase.
- C-03: zero-field Rxx at ν = −1/2 is about 4 kΩ at 10 mK (Fig. 3d, Extended Data Fig. 6a); the quoted 2 kΩ matches Fig. 3d only near 50–130 mK. State the temperature.
- C-07: the "been revealed previously in semiconductor moiré superlattices" ("has not, to our knowledge, …") sentence conflicts with the paper's own closing Note [C-005].
- C-11: Refs [39, 40] are reviews of 2D metallic behaviour [C-008, C-009], not reports of re-entrant integer Hall states; cite e.g. [C-010].
- C-12: translation-symmetry breaking is not inferred for the incommensurate state.
- D-03: Refs [41, 42] do not show that CDW order is typically field-stabilized [C-013, C-014].
- Labels: Extended Data Fig. 7a,b vertical axis reads B (T) for D; Extended Data Fig. 6d caption reads v = 0.53 without the sign; Ref [14]'s identifier has an extra digit (2504.069727); Ref [30] pages are 861–866.
- No data or code availability statement.

## 6. References

The deep-dives found Refs [7], [14], [23] and [44] support their uses; Ref [4] in part (w differs); Refs [39], [40] and [41] do not support theirs; Ref [42] in part. All sources used were read as arXiv versions.

## 7. Methods

Hysteresis, fan maps and multi-filling line cuts are sound. Gaps: probe configuration (I-3); Středa analysis by overlay without fitted positions (adequate for ν = −1 and −1/2, not for −2/3); activation law and windows unstated (I-4); one device for the fractional fillings; no data statement. The interaction scale e²/(4πε0·ε·a_M) ≈ 32 meV for a_M = 44.4 Å and ε = 10 and the 33 meV bandwidth recompute.

## 8. What would settle the open questions

1. (Smallest set for the Critical issue) Rxx and Rxy of the ν = −2/3 feature to higher field and lower temperature in a standard Hall configuration, with a fitted Středa trajectory.
2. A (D, B) map at ν = −2/3 connecting the insulator and the field-induced feature.
3. The probe pairs behind each figure.
4. One stated activation law with windows, for all six fields.
5. The ν = −1/2 and −0.53 states in a second device.
6. The D-to-U_z conversion, Tc(D), and the value of w used.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: IQAH at ν = −1 | established |
| B-03: Window narrows near D = 0 | established |
| B-04: Gap values vs D | established in part |
| B-05: Gap non-monotonic in D | established |
| B-08: vHS/Stoner explanation | established in part |
| C-01: |C| = 1 at −1/2 from fan | established |
| C-02: 97% quantization at −1/2 | established |
| C-06: Compatible with QAH crystal | established |
| C-08: ~0.99 h/e² at −0.53 | established |
| D-01: Field removes −2/3 peak | established |
| D-04: Field-induced feature at 0.1 V/nm | established |
| D-05: Středa |C| = 2/3 | not established |
| D-06: Field-induced FCI | not established |
| D-07: FCI accompanied by IMT | established in part |
| E-01: Multiple |C| = 1 states | established |
| E-03: Versatile platform, robust states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Moiré density, θ = 4.54° | 1 | Supported | none | Medium |
| A-02 | Model parameters from Ref [4] | 1 | Contradicted | Minor | High |
| A-03 | Rxx and Rxy of D1 | 1 | Partially Supported | Major | Medium |
| B-01 | IQAH at ν = −1 | 2 | Supported | none | High |
| B-02 | Quantized to 2 K | 2 | Partially Supported | Minor | High |
| B-03 | Window narrows near D = 0 | 2 | Supported | none | High |
| B-04 | Gap values vs D | 2 | Partially Supported | Major | Medium |
| B-05 | Gap non-monotonic in D | 2 | Supported | none | High |
| B-06 | Rxx peak, sign change | 1 | Supported | none | High |
| B-07 | New state-to-metal transition | 2 | Unsupported | Minor | Medium |
| B-08 | vHS/Stoner explanation | 2 | Partially Supported | Major | Medium |
| C-01 | |C| = 1 at −1/2 from fan | 3 | Supported | none | Medium |
| C-02 | 97% quantization at −1/2 | 3 | Supported | none | Medium |
| C-03 | Zero-field Rxx ~2 kΩ | 1 | Partially Supported | Minor | High |
| C-04 | ED four-fold manifold | 2 | Supported | none | Medium |
| C-05 | ED many-body C | 2 | Supported | none | Medium |
| C-06 | Compatible with QAH crystal | 3 | Supported | none | Medium |
| C-07 | First in semiconductor moiré | 2 | Contradicted | Minor | High |
| C-08 | ~0.99 h/e² at −0.53 | 2 | Supported | none | Medium |
| C-09 | No Středa dispersion at −0.53 | 2 | Supported | none | High |
| C-10 | Different mechanism at −0.53 | 2 | Supported | none | Medium |
| C-11 | Refs for re-entrant IQHE | 1 | Partially Supported | Cosmetic | High |
| C-12 | Broken translation symmetry | 3 | Partially Supported | Minor | Medium |
| D-01 | Field removes −2/3 peak | 2 | Supported | none | High |
| D-02 | Gap falls with field | 1 | Supported | none | Medium |
| D-03 | CDWs usually field-stabilized | 2 | Unsupported | Minor | High |
| D-04 | Field-induced feature at 0.1 V/nm | 2 | Supported | none | Medium |
| D-05 | Středa |C| = 2/3 | 3 | Unsupported | Critical | High |
| D-06 | Field-induced FCI | 3 | Unsupported | Critical | High |
| D-07 | FCI accompanied by IMT | 2 | Partially Supported | Major | High |
| E-01 | Multiple |C| = 1 states | 2 | Supported | none | Medium |
| E-02 | No FQAH at −2/3, −3/5 | 1 | Supported | none | High |
| E-03 | Versatile platform, robust states | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., doi:10.1038/s41586-023-06536-0 | full_text | confirmed |
| C-002 | Xu et al., arXiv:2504.06972 | full_text | confirmed |
| C-003 | Reddy, doi:10.1103/PhysRevB.108.085117 | full_text | confirmed |
| C-004 | Sun et al., arXiv:2603.16412 | full_text | confirmed |
| C-005 | Liu et al., arXiv:2512.03622 | full_text | confirmed |
| C-006 | Xu et al., doi:10.1103/PhysRevX.13.031037 | full_text | confirmed |
| C-007 | Sheng, doi:10.1103/PhysRevLett.133.066601 | full_text | confirmed |
| C-008 | Abrahams, doi:10.1103/RevModPhys.73.251 | full_text | confirmed |
| C-009 | Spivak, doi:10.1103/RevModPhys.82.1743 | full_text | confirmed |
| C-010 | Eisenstein, doi:10.1103/PhysRevLett.88.076801 | full_text | corrected |
| C-011 | Wang et al., doi:10.1038/s41563-020-0708-6 | full_text | confirmed |
| C-012 | Xia et al., doi:10.1038/s41586-024-08116-2 | full_text | confirmed |
| C-013 | Sinchenko, doi:10.1103/PhysRevB.96.245129 | full_text | confirmed |
| C-014 | Wang et al., doi:10.1103/PhysRevLett.132.246501 | full_text | confirmed |
| C-015 | Wu et al., doi:10.1093/nsr/nwag610 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; values read from embedded figure images carry reading uncertainty.
- The journal version was not reviewed and may differ from v1.
- Sources were read as arXiv versions, not the published ones.
- Reference-list entries without identifiers (background) were not individually checked.
- Text search, not a full reading, was used for most outside sources; no systematic novelty search was made.
- The band-structure recalculation used a truncated plane-wave basis written for this review; it is a consistency check, not a reproduction of the authors' code.
