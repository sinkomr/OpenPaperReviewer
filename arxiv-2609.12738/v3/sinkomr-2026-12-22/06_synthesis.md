# Review of "In-plane anomalous and third-harmonic Hall response in an easy-plane trigonal magnet"

| | |
|---|---|
| Paper | arXiv:2609.12738v3 |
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

The paper reports an in-plane anomalous Hall effect (IPAHE) and a third-harmonic angular Hall signal in Se-substituted Mn3Si2Te6 flakes, attributed to threefold crystal symmetry and enabled by reduced magnetic anisotropy. What holds: a field-odd, saturating transverse voltage appears at low temperature with the field nominally in the plane, and the angular dependence has a large sin 3θ component. The interpretation does not hold as presented. The third harmonic does not grow as B³ (in the paper's own 5 K curves it is nearly flat or falls); the harmonic angle θ is a polar angle, so sin 3θ is not a signature of the threefold axis; the linear in-plane coefficient used in the model is forbidden by that same axis; and the magnetization data indicate increased, not reduced, hard-axis anisotropy. The single most important reason is that the central field-scaling and symmetry arguments are not borne out.

**In plain language.** The authors see an unusual sideways voltage in a magnetic crystal when the magnet points within the crystal layers. The signal is visible. The explanation given for it (a specific crystal-symmetry effect that grows with the cube of the field) is not supported by the plotted data. Some figures also disagree with one another.

## 2. What the paper establishes

- The crystals have compositions close to the labels and keep the parent structure (A-01, A-02) and the easy plane (A-03); in-plane saturation is reached more easily with Se (A-04).
- The sharp c-axis Hall peak of MST is absent in the Se devices (A-06).
- With B∥ab the Se-substituted devices show a nonlinear transverse signal that fades on warming and is larger at x = 0.30 (B-01, B-02, B-03).
- ρxy(θ) is strongly non-sinusoidal with a large third harmonic (C-01), which exceeds the first at the highest fields in MSTS30 (C-04). The Fourier reconstructions describe the curves well (C-05, C-06).

Showing raw field sweeps and angular curves at many fields and temperatures is a strength: it is what allows the points below to be checked.

## 3. Main problems

Numbers marked "digitized" were read by this review from the Fig. 3 image (about ±0.02 Ω cm).

### 3.1 Critical

#### I-1: The claimed field laws do not follow from the data (D-01, D-02; Major: C-03, D-03, D-04)

No signal is shown to grow as B³. Digitized A3 of MSTS30 at 5 K is 0.18, 0.22, 0.17, 0.13, 0.14 Ω cm from 1 to 9 T (a B³ law would mean a factor 729); A1 falls from 0.48 to 0.02. So A3/A1 rises because A1 collapses (D-03), and the abstract's "cubic field dependence" is contradicted (D-01). The ratios recomputed from Fig. 3 do not follow the linear B² law of Fig. 5(a), although they are higher at 9 T than at 1 T (D-02), the FFT maps of Fig. 4 do not match the curves (C-03), and the near-constant 30 K ratios of Fig. 5(b) are not recovered (D-04). Resolution: publish the sweep data, A1(B) and A3(B) in Ω cm with uncertainties, and the FFT script.

#### I-2: The anisotropy premise (A-05, C-02)

Hard-axis magnetization at 7 T falls from 1.45 to 0.65 µB/Mn as x goes to 0.30, while the in-plane value rises; for easy-plane rotation this implies an anisotropy field rising from roughly 8 to 19 T (calculation, A-05). An earlier study [C-001] reports a lower anisotropy constant with Se from a model fit, and a calculation a slightly lower energy (about 15% at x = 0.3) [C-007]; neither overrides the curves shown here. A3 is larger in MSTS30 (C-02); that this is due to reduced anisotropy is not shown. Resolution: torque or saturation measurements along c.

#### I-3: Symmetry and mechanism (E-01, E-06, E-07, E-02, E-05, E-08)

The threefold axis acts on the in-plane azimuth φ, but the experiment rotates B in a plane containing c, so sin 3θ is not its signature (E-01); the established test is a φ rotation [C-005]. A term linear in M_ab, used in Appendix D, is forbidden by the threefold axis (E-02; derivation in the block, consistent with [C-003]). Without ρxx, conductivity scaling or a φ test, "intrinsic, symmetry-controlled" is not established (E-06), nor the design route (E-07), a common mechanism (E-05) or a link to magnetization coherence (E-08). Resolution: φ rotation, ρxx, scaling, corrected expansion.

### 3.2 Major

#### I-4: Identification of the in-plane anomalous Hall signal (B-04)

The signal with B∥ab is 14-20 times the B∥c Hall signal, which is not discussed, and it differs between figures: at 1 T and 5 K, digitized angle sweeps give 0.69 and 0.35 Ω cm (MSTS30, MSTS8) against 0.41 and 0.20 Ω cm in the field sweeps of Fig. 7. Contamination by out-of-plane conduction is a known issue [C-004] and ρxx is not shown (B-04). Resolution: overlay field and angle sweeps, a second geometry, ρxx.

## 4. Minor and cosmetic points

- The plotted "anomalous" resistivity in Fig. 7 is |fit − data|, largest at zero field where the Hall signal is zero. It is the complement of the anomalous part; replot ρxy − R0·B. The zero-field values, and the temperature trend drawn from them, stand (B-05).
- Reversibility does not show coherent reversal (B-06).
- Seven unlabelled orientations cannot exclude a transition on tilting (B-07).
- "Nearly sinusoidal at 30 K" holds only partly; Fig. 3(d) is not periodic (C-07).
- [26] is a theoretical prediction, described as showing existence (E-03).
- [29] reports higher magnetization with Se but not weaker anisotropy (E-04).
- Fig. 5(a) points sit at about 0.93 of the nominal B².
- Fig. 9(a) and Fig. 3(a) show different amplitudes for MSTS8 at 9 T and 5 K.
- Fig. 3(h) carries a stray label "% (6)"; "Charecterization" and "Remenant" are misspelled.

## 6. References

[28] reports the anisotropy trend the paper cites it for; [29] supports the magnetization part only, not weaker anisotropy; [26] supports only a prediction; [25] supports in part, and its cautions are not applied; [4] supports the symmetry statement. [30]-[32] support the MST Hall peak in part. Preprint versions were read where noted.

## 7. Methods

Sound: composition and orientation checks, raw field and angle data, Fourier reconstruction. Gaps: device geometry and count, ρxx, angle-sweep processing, uncertainties, data availability, azimuthal rotation, agreement between field and angle sweeps.

## 8. What would settle the open questions

Smallest set for the Critical issues:
1. Deposit the raw sweeps and A1(B), A3(B) with the analysis script.
2. Measure ρxy against in-plane azimuth φ at fixed |B|.
3. Determine K from torque or c-axis saturation.

Then: ρxx(B,θ) and conductivity scaling; a second device per composition with dimensions; A3 at fine field steps below in-plane saturation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Se reduces magnetic anisotropy | contradicted |
| B-04: B∥ab signal is an IPAHE | established in part |
| C-01: strong sin 3θ component | established |
| C-02: third harmonic grows as anisotropy falls | established in part |
| D-01: cubic field dependence | contradicted |
| D-02: A3/A1 linear in B² | contradicted |
| D-03: growing dominance of nonlinear channel | established in part |
| E-01: sin 3θ reflects C3 symmetry | not established |
| E-06: intrinsic symmetry-controlled mechanism | not established |
| E-07: route to engineer higher-order Hall response | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Trigonal structure preserved | 1 | Supported | none | Medium |
| A-02 | Stoichiometry | 1 | Supported | none | High |
| A-03 | Easy plane retained | 1 | Supported | none | High |
| A-04 | In-plane saturation improves with Se | 1 | Supported | none | High |
| A-05 | Se substitution reduces magnetic anisotropy | 2 | Contradicted | Critical | Medium |
| A-06 | Topological Hall signal of MST removed by Se | 1 | Supported | none | Medium |
| B-01 | Nonlinear B∥ab Hall signal appears with Se | 2 | Supported | none | High |
| B-02 | Signal vanishes on warming | 2 | Supported | none | High |
| B-03 | Finite B∥ab signal trends | 2 | Supported | none | Medium |
| B-04 | B∥ab signal identified as IPAHE | 2 | Partially Supported | Major | Medium |
| B-05 | Extraction of the anomalous part | 1 | Contradicted | Minor | High |
| B-06 | Hysteresis-free reversal as coherent reversal | 2 | Unsupported | Minor | Medium |
| B-07 | Smooth crossover on tilting the field | 2 | Partially Supported | Minor | Low |
| C-01 | Departure from sinusoid, strong third harmonic | 2 | Supported | none | High |
| C-02 | Third harmonic grows as anisotropy is reduced | 2 | Partially Supported | Major | Medium |
| C-03 | A3 rises rapidly with field | 2 | Contradicted | Major | High |
| C-04 | Third harmonic exceeds first in MSTS30 | 2 | Supported | none | High |
| C-05 | First plus third harmonic reconstruction | 1 | Supported | none | High |
| C-06 | sin 3θ alone for MSTS30 at 9 T | 1 | Supported | none | High |
| C-07 | Sinusoid recovers at 30 K | 2 | Partially Supported | Minor | Medium |
| D-01 | Cubic field dependence | 3 | Contradicted | Critical | High |
| D-02 | A3/A1 linear in B² | 2 | Contradicted | Critical | Medium |
| D-03 | Growing dominance of the nonlinear channel | 2 | Partially Supported | Major | High |
| D-04 | A3/A1 field independent at 30 K | 2 | Unsupported | Major | Medium |
| E-01 | sin 3θ reflects threefold symmetry | 3 | Unsupported | Critical | High |
| E-02 | Linear in-plane coefficient proportional to M_ab | 2 | Contradicted | Major | High |
| E-03 | Previous reports of IPAHE in monolayer MST | 1 | Partially Supported | Minor | High |
| E-04 | Se weakens anisotropy (citation) | 1 | Partially Supported | Minor | Medium |
| E-05 | Common mechanism for IPAHE and third harmonic | 3 | Unsupported | Major | High |
| E-06 | Intrinsic symmetry-controlled mechanism | 3 | Unsupported | Critical | High |
| E-07 | Route to engineer higher-order Hall response | 3 | Unsupported | Critical | High |
| E-08 | Third harmonic reflects coherent in-plane magnetization | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Das and S. Mukhopadhyay, Tuning the chiral orbital currents in a colossal magnetoresistive nodal-line ferrimagnet, Phys. Rev. B 111, 174419 (2025) | full_text | confirmed |
| C-002 | Y. Zhang et al., Control of chiral orbital currents in a colossal magnetoresistance material, Nature 611, 467 (2022) | full_text | corrected |
| C-003 | D. Li, M. Wang, D. Li and J. Zhou, Switchable in-plane anomalous Hall effect by magnetization orientation in monolayer Mn3Si2Te6, Phys. Rev. B 109, 155153 (2024) | full_text | confirmed |
| C-004 | T. Kurumaji, Symmetry-based requirement for the measurement of electrical and thermal Hall conductivity under an in-plane magnetic field, Phys. Rev. Research 5, 023138 (2023) | full_text | confirmed |
| C-005 | A. Nakamura et al., In-plane anomalous Hall effect associated with orbital magnetization: measurements of low-carrier density films of a magnetic Weyl semimetal, Phys. Rev. Lett. 133, 236602 (2024) | full_text | confirmed |
| C-006 | Y. Ni et al., Colossal magnetoresistance via avoiding fully polarized magnetization in the ferrimagnetic insulator Mn3Si2Te6, Phys. Rev. B 103, L161105 (2021) | full_text | confirmed |
| C-007 | Y. Zhang, L.-F. Lin, A. Moreo and E. Dagotto, Electronic structure, magnetic properties, spin orientation, and doping effect in Mn3Si2Te6, arXiv:2211.13321 (2022) | full_text | confirmed |
| C-008 | C. Ran et al., Anomalous Nernst effect and topological Nernst effect in the ferrimagnetic nodal-line semiconductor Mn3Si2Te6, Phys. Rev. B 108, 125103 (2023) | abstract | confirmed |
| C-009 | A. Das and S. Mukhopadhyay, Chiral orbital current driven topological Hall effect in Mn3Si2Te6, arXiv:2512.14298 (2025) | full_text | corrected |

## Appendix C: Limits of this review

- Amplitudes from Fig. 3 are digitized from an image, not from author data; overlaps add error.
- Sources [C-001] to [C-006] were read as preprints; [C-007] in its abstract and doping section, [C-008] by abstract.
- [34], [24] and references without identifiers were not checked.
- No raw data, ρxx or device dimensions exist in the paper to test alternatives.
