# Review of "Magnetostriction of Gd3Ru4Al12: indication of skyrmion phases by lattice effects"

| | |
|---|---|
| Paper | arXiv:2612.05458v1 (journal header: J. Phys.: Condens. Matter 38, 485802) |
| Notices on the paper | none found (arXiv listing and Crossref, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports capacitive dilatometry of one Gd3Ru4Al12 crystal along three strain and three field directions, and a mean-field exchange-striction simulation. The measurements show clear lattice anomalies that trace the field–temperature phase boundaries, and, for H∥c, an intermediate-field region with in-plane strain plateaus and a volume expansion of about 2×10⁻⁵ at 4 K. The reading of these as an indication of the skyrmion lattice is weaker than stated: the same features persist to 2 K after zero-field cooling, where the cited diffraction and Hall studies find a non-skyrmion transverse conical state [C-001, C-002]. The simulation's in-plane strains break hexagonal symmetry at saturation, and its reproduction of the propagation-vector change is stated without any figure or number beyond the two q values.

**In plain language.** The authors measured how a magnetic crystal changes size in a magnetic field. They see a clear change in size in a certain field range. That range is where others have found tiny magnetic whirls, but only above a few kelvin, so the size change alone does not show the whirls. The computer model does not yet support the explanation offered.

## 2. What the paper establishes

- Lattice anomalies trace phase boundaries for H∥a, a* and c (C-01, C-03, C-07; B-04, B-06, B-08, B-10).
- A positive volume anomaly in the intermediate-field region, about 2×10⁻⁵ at 4 K and about 1.3×10⁻⁵ at 9 K, visible in up and down sweeps (D-01). It can be recomputed from Fig. 6c.
- Irreversible low-field steps in plane, consistent with domain selection in a single-q state (F-04).
- The model gives the signs and order of magnitude of c contraction and mean in-plane expansion (E-06, E-10).
- Method done well: a full set of normal strains on one specimen, with up and down sweeps and listed model parameters (E-02).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical: every headline claim stands in at least a narrower form.

### 3.2 Major

#### I-1: The lattice signature does not single out the skyrmion lattice (B-09, C-06, D-05, F-05)

The paper states that persistence to the lowest temperature "is a signature of centrosymmetric skyrmion phases" and attaches the plateau and volume expansion to the SkL. For this compound the cited work finds the transverse conical (single-q, non-skyrmion) state at the lowest temperature and the SkL only above about 5–8 K, absent at low temperature after zero-field cooling [C-001]; a later diffraction study finds the commensurate SkL at 7–8 K and an incommensurate TC state at 1.5 K [C-002]. The paper's data are zero-field cooled, its volume anomaly is largest at 2–4 K, and it says itself that it cannot separate SkL from TC. What holds: an intermediate-field region containing TC and SkL states is marked by lattice anomalies. Its lower limit is also strain dependent (about 0.9 T from Δc, 1.2 T from Δa and Δa*), so "0.9–2.1 T" needs one reconciled value. A lattice feature that changes at the TC–SkL boundary, or diffraction or Hall data on this specimen, would settle it.

#### I-2: The simulated in-plane strains break the crystal symmetry (F-03)

For a hexagonal crystal with H∥c, Δa/a and Δa*/a* must be equal once saturated. Fig. 6d gives about +2.3×10⁻⁵ and +3.1×10⁻⁵. Under the stated isotropic exchange striction (Eq. 5) the saturated strains also cannot depend on field direction, yet Fig. 6b gives +4.0 and +1.4 (c, −5.5, and the in-plane sum agree). The measured a and a* for H∥c coincide. The general-agreement conclusion therefore holds only for signs and order of magnitude.

![Fig. 6 of the paper, all four panels](figures/fig6_simulation.png)

*What to look at: in (d) the red and blue points stay apart at saturation, while in the experiment (c) they coincide. From Fig. 6 of Grumbach et al., arXiv:2612.05458; cropped.*

#### I-3: The model's propagation-vector lock-in and energy analysis are not shown (E-05, E-11)

The Abstract says the change of propagation vector "is reflected also in the model calculation". Section 4 reports 0.27 in HE and F and 0.25 in the triple-q state, and S2 says each phase is found with the correct propagations, but there is no figure, table, magnetic cell or q search (E-05). What holds is that the authors report these values. The Conclusions add that a free-energy analysis "indeed confirms" both phases; no such analysis appears in the text, supplement or appendix (E-11). Showing free energy against q, or against supercell size, in each phase would resolve it.

#### I-4: The "plateaus along all directions" description does not match the c-axis curves (B-05)

Δa/a and Δa*/a* show a flat step between about 1.2 and 2.0 T at low temperature, but Δc/c shows a hump (Fig. 3c, 6c). What holds: all three directions mark an intermediate-field region, with plateaus in plane. The related wording that the region expands "in every direction" (B-07) holds for c and the volume and, for a and a*, only against nearby fields; it is listed under minor points.

#### I-5: The claims on what stabilizes the phases rest on unshown runs and an omitted anisotropy (E-01, E-03, E-04)

The role of further and third neighbours is described in words in S2 without any truncated-model output. Skyrmion character is not demonstrated: no spin texture or topological charge is shown, and a triple-q state need not be a skyrmion lattice. Single-ion anisotropy is left out as smaller than the dipolar term, without numbers; FMR gives K1 = −0.13 meV per Gd and links it to the commensurate SkL [C-002], and the nearest-neighbour dipole scale is about 0.05 meV (estimate in E-01).

#### I-6: An effect of the lattice on skyrmion formation is not tested (F-01, F-02)

The data show the lattice responding to magnetic order. No strain or pressure is varied, so the conclusion that coupling "affects the formation of a stable SkL phase" is not established. No q was measured here and the model has no volume effect, so the link from lock-in to volume change is a hypothesis. Dilatometry or transport under controlled uniaxial stress, and q with ΔV on one specimen, would test these.

## 4. Minor and cosmetic points

- B-02: "7·10⁻⁶" at 3.5 T should be about 7×10⁻⁵ for Δc/c (Fig. 2).
- A-08, B-01: T1 is given as 17.0 and 16.5 K; [23] reports 17.5 K.
- A-07: ferromagnetic nearest-neighbour triangles are not frustrated.
- D-04: the bond-length argument has the wrong sign relative to Fig. S2.
- E-08: fixed elastic constants do not explain the missing volume effect. The model's isotropic stress vanishes identically (S9, from the assumed scaling of the Fermi wavevector), and with the nearly isotropic constants of S8 a change in their size alone gives no volume effect. S3 names other routes, so this calls for rewording.
- E-09: no route from shear stress to volume is shown; the model's matrix S6 gives none.
- B-07: the region does not expand "in every direction" relative to the whole higher-field phase; a and a* rise well above the plateau there.
- F-08: the announced test of whether distortions favour or prevent the SkL is not made.
- D-02: [26] gives a critical tilt of 10–15°, not 5° and 10°.
- C-08: the cited condensation picture is from non-centrosymmetric FeGe.
- G-01 to G-04: reference numbers [3]–[5] point to unsuited works and [2] apparently stands where [34] was meant; [13], [29], [34] are not cited in the main text.
- A-06, C-05, D-03, D-07, D-08, E-07, F-06, F-07: stated more strongly than shown.
- B-03: the 3.5 T transition is not visible in the expansion coefficient.
- B-11: only normal strains were measured (cosmetic).
- C-04: the "fan-like" attribution to [24] could not be checked.

## 6. References

[C-001] and [C-002] (read as arXiv versions) bear against the low-temperature skyrmion reading. [C-002] supports the commensurate locking. [C-003] supports a small critical tilt but with other values. [C-004] supports the helix and q = 0.27 but gives T1 = 17.5 K. [24] could not be confirmed (preprint only). The FeGe paper (abstract) does not support a centrosymmetric-specific feature. The SrFeO3 papers (abstracts) do not concern Gd3Ru4Al12. The Gd2PdSi3 and GdRu2Si2 dilatometry abstracts support D-06.

## 7. Methods

Dilatometry coverage is broad and internally consistent (a ≈ a* for H∥c); calibration, remount reproducibility, alignment and demagnetization are not described. ΔV/V has no uncertainty, though the effect exceeds the visible artefact level of about 0.5×10⁻⁵. The simulation needs symmetry checks, its magnetic cell and energies, and an anisotropy test.

## 8. What would settle the open questions

1. A probe separating TC from SkL on this specimen, or a lattice feature at the TC–SkL boundary.
2. Corrected simulated strains that satisfy a = a* at saturation.
3. Free energy and q for each simulated phase, with input files.
4. The simulation with the measured easy-plane anisotropy, showing spin textures and topological charge.
5. An error band on ΔV/V from repeat mountings, and one reconciled lower boundary.
6. Strain- or pressure-controlled measurements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: plateaus in all directions | established in part |
| C-01: phase diagrams verified | established |
| C-06: intermediate phase 0.9–2.1 T | established in part |
| D-01: volume expansion | established |
| E-03: further neighbours important | established in part |
| E-04: dipole and third neighbour suffice | established in part |
| E-05: propagation vector in model | established in part |
| F-01: coupling affects SkL formation | established in part |
| F-03: simulation explains data | established in part |
| F-05: lattice effects indicate SkL coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | skyrmion size | 1 | Supported | none | High |
| A-02 | crystal provenance | 1 | Supported | none | Medium |
| A-03 | resolution | 1 | Supported | none | Medium |
| A-04 | uniaxial stress | 1 | Supported | none | High |
| A-05 | effective moment | 1 | Supported | none | Medium |
| A-06 | exchange anisotropy | 1 | Partially Supported | Minor | Medium |
| A-07 | frustration from first neighbours | 1 | Contradicted | Minor | High |
| A-08 | T1 = 17.0 K | 1 | Contradicted | Minor | High |
| B-01 | zero-field transitions | 1 | Partially Supported | Minor | High |
| B-02 | field effect at 3.5 T | 1 | Contradicted | Minor | High |
| B-03 | transition near 7 K | 1 | Partially Supported | Minor | High |
| B-04 | signs for H∥c | 1 | Supported | none | High |
| B-05 | plateaus in all directions | 2 | Partially Supported | Major | High |
| B-06 | hysteretic boundaries | 1 | Supported | none | Medium |
| B-07 | expansion in every direction | 2 | Partially Supported | Minor | Medium |
| B-08 | exists down to 2 K | 1 | Supported | none | High |
| B-09 | low-T extension as signature | 2 | Contradicted | Major | High |
| B-10 | plateaus vanish at 15 K | 1 | Supported | none | Medium |
| B-11 | all tensor components | 1 | Partially Supported | Cosmetic | High |
| C-01 | phase diagrams verified | 1 | Supported | none | Medium |
| C-02 | F phase for a vs a* | 2 | Supported | none | Medium |
| C-03 | domain selection | 1 | Supported | none | Medium |
| C-04 | fan-like F phase | 2 | Cannot Evaluate | Minor | Low |
| C-05 | phase V boundary | 2 | Unsupported | Minor | Medium |
| C-06 | intermediate phase 0.9–2.1 T | 2 | Partially Supported | Major | High |
| C-07 | saturation fields | 1 | Supported | none | Medium |
| C-08 | condensation analogy | 2 | Contradicted | Minor | Medium |
| D-01 | volume expansion | 2 | Supported | none | Medium |
| D-02 | alignment excluded | 2 | Partially Supported | Minor | High |
| D-03 | elastic-constant change | 2 | Unsupported | Minor | Medium |
| D-04 | canting-angle picture | 2 | Contradicted | Minor | Medium |
| D-05 | SkL has expanded volume | 2 | Partially Supported | Major | High |
| D-06 | sharp transitions elsewhere | 1 | Supported | none | Medium |
| D-07 | volume effects as indicator | 2 | Unsupported | Minor | Medium |
| D-08 | volume effect in TE | 2 | Unsupported | Minor | High |
| E-01 | no crystal field | 2 | Partially Supported | Major | Medium |
| E-02 | RKKY parametrisation | 1 | Supported | none | Medium |
| E-03 | further neighbours important | 2 | Partially Supported | Major | Medium |
| E-04 | dipole and third neighbour suffice | 2 | Partially Supported | Major | Medium |
| E-05 | propagation vector in model | 2 | Partially Supported | Major | Medium |
| E-06 | general agreement | 1 | Supported | none | High |
| E-07 | a-direction for H∥a* | 2 | Partially Supported | Minor | Medium |
| E-08 | fixed elastic constants | 2 | Unsupported | Minor | High |
| E-09 | shear stresses | 2 | Unsupported | Minor | Medium |
| E-10 | zero isotropic stress | 1 | Supported | none | Medium |
| E-11 | free-energy analysis | 2 | Unsupported | Major | High |
| F-01 | coupling affects SkL formation | 2 | Partially Supported | Major | High |
| F-02 | lattice–commensurate coupling | 2 | Unsupported | Major | High |
| F-03 | simulation explains data | 2 | Partially Supported | Major | High |
| F-04 | single-q and irreversibility | 1 | Supported | none | Medium |
| F-05 | lattice effects indicate SkL coupling | 2 | Partially Supported | Major | High |
| F-06 | common characteristic | 2 | Unsupported | Minor | Medium |
| F-07 | new perspective | 2 | Unsupported | Minor | High |
| F-08 | lattice favours or prevents SkL | 2 | Unsupported | Minor | High |
| G-01 | refs for material properties | 1 | Partially Supported | Minor | High |
| G-02 | ultrasound support | 1 | Partially Supported | Minor | Medium |
| G-03 | growth method reference | 1 | Cannot Evaluate | Minor | Low |
| G-04 | model-calculation refs | 1 | Partially Supported | Minor | Medium |
| G-05 | commensurate locking | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hirschberger et al. 2019, [34] | full_text | confirmed |
| C-002 | Hirschberger et al. 2024, [25] | full_text | confirmed |
| C-003 | Hirschberger et al. 2021, [26] | full_text | confirmed |
| C-004 | Matsumura et al. 2019, [23] | full_text | confirmed |
| C-005 | Nakamura et al. 2023, [24] (preprint) | full_text | unverified |
| C-006 | Mo et al. 2025, [29] | abstract | confirmed |
| C-007 | Mito et al. 2024, [36] | abstract | confirmed |
| C-008 | Kang et al. 2016, [3] | abstract | confirmed |
| C-009 | Ishiwata et al. 2011, [4] | abstract | confirmed |
| C-010 | Ishiwata et al. 2020, [5] | abstract | confirmed |
| C-011 | Spachmann et al. 2021, [8] | abstract | confirmed |
| C-012 | Gries et al. 2025, [12] | abstract | confirmed |
| C-013 | Sourd et al. 2026, [13] | abstract | confirmed |
| C-014 | Küchler et al. 2012 | abstract | confirmed |

## Appendix C: Limits of this review

- Cited works [23]–[26], [34] were read as arXiv versions; published versions were not opened. The TC-at-low-temperature finding rests on the preprints of [25] and [34].
- [24] published text, [2], [16], [17], [27], [28], [32], [38], S1 and S4 were not opened.
- Several citation checks used abstracts only.
- The data share link was blocked by the network policy; raw data and McPhase inputs were not examined. The simulation was not rerun.
- The cited transport and diffraction fields are partly internal (demagnetization-corrected) fields; the paper's are applied fields. For a cube-shaped sample the difference is expected to be small, but it was not quantified.
- Values were read from figures (about ±0.2×10⁻⁵ for simulated strains, ±0.4×10⁻⁵ for measured ones).
- The publisher's page was not opened; notices were checked through arXiv and Crossref.
