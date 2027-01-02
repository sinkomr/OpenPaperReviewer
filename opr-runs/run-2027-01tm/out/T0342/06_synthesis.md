# Review of "Observation of robust one-dimensional edge channels in a three-dimensional quantum spin Hall insulator"

| | |
|---|---|
| Paper | arXiv:2512.23277v1 |
| Notices on the paper | none found on the arXiv page or the Crossref record of the published version |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Crossref lists this title and author list as Phys. Rev. X 14, 041048 (2024) [C-010]. The publisher refused automated access, so this review covers arXiv v1 only, without its supplement. The published version and supplement may answer some points below.

## 1. Summary

The paper reports STM/STS of step edges on α-Bi4I4 and DFT calculations assigning it to a non-symmetry-indicated three-dimensional quantum spin Hall insulator. The STM data show in-gap states at monolayer steps and two spatially separated maxima at BB' bilayer steps with no gap visible in the spectra. The weaker parts are quantitative and inferential. The 4 meV upper limit on an interlayer gap is below the instrumental width (about 4.4–6 meV FWHM). The paper's own Fig. 4i shows a calculated side-surface gap near 26 meV at kz = 0, not only the quoted 6 meV. STM at steps does not by itself select the claimed topological class.

**In plain language.** The microscope images do show electrical states running along atomic steps on this crystal, including two side by side on a two-layer step. The paper is less secure about how little those two states affect each other. Calling the material a new topological type rests mainly on computer calculations.

## 2. What the paper establishes

- In-gap states at monolayer steps, absent on the terraces and outside the gap (B-01), with a decay length of order 1.5 nm (B-04) that matches an earlier Bi4I4 ribbon study (B-05).
- The edge maxima sit near the top of one step face and the foot of the other, as calculated (B-07).
- Two maxima at the BB' bilayer steps shown, with no gap visible (D-01, D-04), and mono- and bilayer spectra that overlap (D-08).
- Within its calculation, trivial symmetry indicators (E-01) and spin Chern numbers ±2 at kz = 0 and π (E-02).
- The prior proposal of a higher-order TI is reported correctly (A-05).

Good practice visible in the data: terrace spectra and an out-of-gap map as controls, and topography and dI/dV acquired together and registered to the atomic lattice.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form.

### 3.2 Major

#### I-1: The interlayer-gap limit and its agreement with theory (D-09, D-10, D-11, E-05, D-15)

The Methods quote 3.77 meV from √2·Vm, which is the half-width of the modulation broadening. The full width at half maximum is 1.7 times the modulation amplitude [C-001]: about 6.1 meV in total if 2.5 mV is rms, 4.4 meV if it is the amplitude. No line-shape fit shows that a smaller gap would be seen, so "smaller than 4 meV" is not established. The text then calls this consistent with a calculated gap of about 6 meV, which exceeds the limit. In Fig. 4i, 6 meV is only the minimum near Z̄; along Γ̄–Ȳ the branches are about 26 meV apart. ARPES on the α-Bi4I4 side surface reports about 35–40 meV at Γ̄ and 5–7 meV at Z̄ [C-002], [C-003]; the 35 meV value is from the first of these [C-002], which the paper cites without mentioning it.

An estimate (speculative, assuming nearest-layer coupling that is the same at steps as on the side surface) gives a single-bilayer gap of about 10–16 meV from the paper's numbers, and about 14–23 meV from the ARPES values. Flat spectra at 6 meV resolution would then be surprising. Either the step-edge coupling is much weaker than the side-surface coupling, or the spectra hide a gap through broadening, position or energy. The paper does not decide between these. The observation of no visible gap stands; "robust against vertical stacking" stands for the BB' bilayer steps measured, at this resolution.

*Falsifying test:* low-modulation, low-temperature spectra on each channel of BB and BB' steps. A dip of 10–20 meV near the edge Dirac energy would overturn the weak-coupling reading.

#### I-2: From step states to the topological class (B-09, F-02, F-03, F-04, E-03, D-14)

The classification rests on DFT. Spin Chern numbers are shown at two kz planes in one functional, without the spin gap that defines them [C-007] (E-03). Edge position agreeing with a calculated wavefunction does not measure a bulk invariant (B-09). Two nearly gapless channels at a bilayer step do not tell equal from opposite layer spin Chern numbers, both of which the paper's Fig. 1a draws, and the cited model study finds bilayer edge states generically gapped for Cs = 2 [C-013] (F-02). Only edges along the chain direction were measured, and the calculation gaps the stacked side surface, so "encircling each layer" goes beyond the data (D-14). No spin Hall conductivity is computed, and the paper makes near quantization conditional on the edge gap and coupling (F-04). "First material realization" (F-03) is better read as a DFT-identified candidate with compatible STM.

#### I-3: Evidence that is only in the supplement (C-01, D-03)

Two abstract statements, edge states at *each* type of step and no interruption or backscattering at defects, depend on Supplementary Notes 4–6, which were not available. The verdict is Cannot Evaluate, not that they are wrong. The main figures show monolayer steps under an A terrace and BB' bilayers only, and no defects. Helicity is not measured.

## 4. Minor and cosmetic points

- Gap values: text 130/70 meV; Fig. 1i lines give about 106/78 meV (A-02). ARPES in [53] gives one (001) gap near 85 meV (A-03).
- The calculated monolayer gap (~200 meV) is about 50% above the measured 130 meV, more than "slightly" (B-06).
- A flat DOS is consistent with, not a fingerprint of, linear dispersion (B-02); uniformity along a defect-free edge does not test backscattering (B-03).
- Steep BB' step (D-05, D-06): in Fig. 4c the second maximum is about 1.8 nm onto the upper terrace, not at the top corner, and the spacing (3.3 nm) is not half the step width (about 2.2 nm, 10–90%). Fig. 4f does agree with the text. The paper notes that profiles taken from dI/dV maps show broadened edges, which does not explain the offset.
- Double tip (D-07): the spacing argument does not hold for Fig. 4c; the other two arguments rest on Figs. S9 and S10, which were not available. This does not show a double tip.
- Supplement-only items: A-01, A-04, B-08, D-02, D-12, D-13, E-06; Sz = 0.93 has no plot (E-04).
- Reference 18 lists Xue et al.; the title, venue and DOI are Schindler et al. [C-009]. References 75–76 were not found cited and 76 repeats 42.
- Typos: "APRES", "Brillion", "line prolines".
- The Methods do not mention spin–orbit coupling, although the results need it.

![Fig. 4c and 4f profiles](figures/fig4_profiles.png)

*Left: the second dashed line lies on the flat upper terrace. From Fig. 4c,f of Yu et al., arXiv:2512.23277v1; cropped and enlarged.*

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Supporting their use: [54] [C-006], [35] [C-007], [62] [C-013], [34] [C-008], [33] [C-012] (preprint), [32] [C-005]. In part: [53] [C-002], [18] [C-009] (wrong authors). Not cited but bearing on the claims: Zhao et al. [C-003] and Yang et al. [C-004]. All were read as preprints. An earlier manuscript by the same authors on Zenodo [C-011] was seen while looking for the supplement and was not used for any verdict.

## 7. Methods

Sound: controls on terraces and out of gap; simultaneous, lattice-registered profiles; mutually consistent indicator, spin-Chern and surface-spectrum calculations. Gaps: energy width underestimated and no line-shape analysis; no counts of steps or tips; spin gap, spin–orbit statement, structure and functional test not given; no data or code statement.

## 8. What would settle the open questions

1. Low-modulation spectra on both channels of BB and BB' steps, with simulated gapped line shapes (smallest set for I-1, together with item 2).
2. A calculation of a two-layer step ribbon for BB and BB', with the gap against kz for the bulk surface.
3. Re-measured step profiles with counts, tips and step-edge positions; publish Figs. S9–S10 with the preprint.
4. Spin gap across kz and a hybrid-functional repeat.
5. A helicity-sensitive test (in-field gap, magnetic scatterers, quasiparticle interference) and, for the spin Hall claim, a computed and measured conductivity.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-03: non-symmetry-indicated spin Chern topology by DFT | established in part |
| D-03: edge states at each type of step | not established (cannot be evaluated) |
| B-01: in-gap states at monolayer steps | established |
| C-01: robust to defects, helical | not established (cannot be evaluated) |
| D-01: two channels, no visible gap at bilayer steps | established |
| D-15: robustness against stacking | established in part |
| F-03: first non-symmetry-indicated 3D QSHI | established in part |
| F-04: pathway to nearly quantized spin Hall conductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | b/2 registry shift across steps | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Terrace gap values on the two terminations | 1 | Partially Supported | Minor | Medium |
| A-03 | Agreement of gaps and dispersion with ARPES | 1 | Partially Supported | Minor | Medium |
| A-04 | Origin of the finite DOS on termination A' | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Prior proposal that α-Bi4I4 is a higher-order TI | 1 | Supported | none | High |
| B-01 | In-gap states at monolayer step edges | 2 | Supported | none | High |
| B-02 | Flat DOS as fingerprint of linear dispersion | 1 | Partially Supported | Minor | Medium |
| B-03 | Uniformity of the edge channel along the step | 1 | Partially Supported | Minor | Medium |
| B-04 | Edge-state decay length | 1 | Supported | none | Medium |
| B-05 | Agreement of the decay length with ref. 33 | 1 | Supported | none | Medium |
| B-06 | Monolayer calculation against experiment | 1 | Partially Supported | Minor | Medium |
| B-07 | Position of the edge channel on the two step faces | 2 | Supported | none | Medium |
| B-08 | Rule holds at all monolayer step types | 2 | Cannot Evaluate | Minor | High |
| B-09 | Edge-mode position as proof of topological origin | 3 | Unsupported | Major | Medium |
| C-01 | Defect robustness and helical character | 2 | Cannot Evaluate | Major | High |
| D-01 | Two channels and no visible gap at bilayer steps | 2 | Supported | none | Medium |
| D-02 | Edge modes at all bilayer step types | 2 | Cannot Evaluate | Minor | High |
| D-03 | Edge states at each step type | 2 | Cannot Evaluate | Major | High |
| D-04 | Channel positions on the gentle face | 1 | Supported | none | Medium |
| D-05 | Channel positions on the steep face | 1 | Contradicted | Minor | Medium |
| D-06 | Channel spacing relative to step width | 1 | Contradicted | Minor | High |
| D-07 | Exclusion of a double-tip artefact | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | Mono- and bilayer edge spectra alike | 1 | Supported | none | Medium |
| D-09 | Weak interlayer coupling inferred from spectra | 2 | Partially Supported | Major | Medium |
| D-10 | Upper limit of 4 meV on the interlayer gap | 2 | Unsupported | Major | High |
| D-11 | Agreement of the experimental limit with the calculation | 2 | Contradicted | Major | High |
| D-12 | Gapping on narrow terraces | 2 | Cannot Evaluate | Minor | Medium |
| D-13 | Role of lateral channel separation | 1 | Cannot Evaluate | Minor | Low |
| D-14 | Helical channels encircling each layer | 3 | Partially Supported | Major | Medium |
| D-15 | Robustness of edge modes against stacking | 3 | Partially Supported | Major | Medium |
| E-01 | Trivial symmetry indicators | 1 | Supported | none | High |
| E-02 | Spin Chern numbers ±2 | 2 | Supported | none | Medium |
| E-03 | Classification as a non-symmetry-indicated 3D QSHI | 3 | Partially Supported | Major | Medium |
| E-04 | Edge spin polarization 0.93 | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Size of the calculated side-surface gap | 2 | Partially Supported | Major | High |
| E-06 | Electric-field splitting of edge states | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | Novelty of resolving channels at multilayer steps | 2 | Supported | none | Medium |
| F-02 | STM plus calculation nail down the class | 3 | Unsupported | Major | Medium |
| F-03 | First non-symmetry-indicated 3D QSHI | 3 | Partially Supported | Major | Medium |
| F-04 | Pathway to nearly quantized spin Hall conductivity | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Crampin, arXiv:cond-mat/0501102 | full_text | confirmed |
| C-002 | Huang et al., PRX 11, 031042 (read as preprint) | full_text | confirmed |
| C-003 | Zhao et al., npj Quantum Mater. 9, 103 (read as preprint) | full_text | confirmed |
| C-004 | Yang et al., arXiv:2412.13457 | full_text | confirmed |
| C-005 | Shumiya et al., Nat. Mater. 21, 1111 (read as preprint) | full_text | confirmed |
| C-006 | Yoon et al., arXiv:2005.14710 | full_text | confirmed |
| C-007 | Lin et al., Nat. Commun. 15, 550 (read as preprint) | full_text | confirmed |
| C-008 | Deng et al., PRB 105, 224103 (read as preprint) | full_text | confirmed |
| C-009 | Schindler et al., Nat. Phys. 14, 918 (read as preprint) | full_text | confirmed |
| C-010 | Yu et al., PRX 14, 041048 (Crossref record and abstract) | abstract | confirmed |
| C-011 | Zenodo 10208230, earlier manuscript | full_text | confirmed |
| C-012 | Zhuang et al., ACS Nano 15, 14850 (read as preprint) | full_text | confirmed |
| C-013 | Yao et al., PRB 109, 155143 (read as preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available (no arXiv ancillary files; publisher returned 403; the Zenodo manuscript has none). Claims resting on it are Cannot Evaluate.
- The published PRX version was not opened and may differ from v1.
- Journal versions of the outside sources were not opened; preprints were read, mostly in the passages relevant here rather than end to end.
- Figure values were read from 220 ppi embedded images; uncertainties are given where they matter.
- No raw data or code. No exhaustive search for priority claims.
- The two-channel gap estimate is the reviewer's model with stated assumptions.
