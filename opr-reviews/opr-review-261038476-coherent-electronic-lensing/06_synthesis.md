# Review of "Coherent Electronic Lensing in Proximitized Graphene"

| | |
|---|---|
| Paper | arXiv:2610.38476, v1 (28 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans a biased SGM tip over a ballistic graphene Josephson junction with Nb contacts, whose contact-doped n-p-n cavity shows Fabry-Pérot (FP) oscillations. It reports circular fringes in maps of the switching current Isw and of the junction conductance G. With the tip parked at the centre, it separates a global gating effect (29% lever arm) from oscillations that persist at fixed effective Fermi wave vector. It attributes the latter to "coherent lensing", a position-dependent phase from the local tip potential, and concludes that the same mechanism shapes the supercurrent. What holds: the fringes, the n-p-n FP cavity, the global lever arm, and the key observation that the tip changes the FP phase in a way a uniform gate does not (C-01, C-02, C-04, D-01, D-02, G-09). What does not hold as written: the exclusion of a cavity-length change (D-04) and with it the claim that lensing is the only remaining interpretation (D-05); the "excellent agreement" of the model, which is qualitative, with tuned parameters (E-03); the simulations as a reproduction of the maps (F-05); and the superconducting mechanism, which rests only on Isw and G fringes coinciding (G-01, G-02). The single most important reason: the decisive exclusion test is less sensitive than the effect it must exclude, since a ~12 nm change of Lc would already swap FP maxima and minima, while Lc is measured to ±25 nm.

**In plain language.** The authors moved a charged tip over a tiny superconducting graphene device and saw ring-shaped patterns in how much current it carries. They show convincingly that the tip changes the way electron waves interfere inside the device, more than a simple uniform gate would. Their explanation, that the tip acts like a small lens shifting the waves' phase, fits the data reasonably but has not been shown to be the only explanation. The claim that the same lens effect controls the superconducting current is plausible but rests on the two patterns lining up, not on a calculation.

## 2. What the paper establishes

- **The device and its cavity.** The junction is phase-coherent and quasi-ballistic over ~0.45 µm (A-01), contact-induced n-doping makes an n-p-n FP cavity in the hole regime (C-01), and FP oscillations appear in the back-gate sweep with a period matching the geometry (C-02, C-03). This agrees with earlier graphene–Nb junctions [C-002], [C-003].
- **SGM maps.** The tip produces a background modulation of Isw with the expected sign at both polarities (B-01) and intersecting circular fringes in Isw (B-02), with the same pattern in G from the same sweeps (B-04); the 32 nA fringe contrast is read correctly (B-03). Their closed, roughly elliptical shape follows from the global term of the tip potential (F-03).
- **Global gating plus a local effect.** The effective CNP shifts linearly with Vtip, giving a ~29% lever arm (C-04, recomputed from Fig. 2b as 0.29–0.30). At fixed kF,eff the conductance still oscillates with Vtip, with crossings that a uniform gate would not produce (D-01, D-02, G-09), as expected from two-gate FP studies [C-005]. This is the paper's central experimental result and it is shown cleanly, with the raw data next to the background-subtracted data (Figs. 2b, S3).
- **Model structure.** The analytical model is a faithful extension of the Fabry-Pérot treatment of [C-001] to an x-dependent phase, and its description of main and finer harmonics is correct (E-04).
- **Methods done well.** Switching current and conductance are extracted from the same sweeps, so their maps are aligned by construction; a lock-in map reproduces the DC fringe pattern after alignment (B-08, in pattern); simulation parameters are tabulated (Table S1).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The exclusion of a cavity-length change is not sensitive enough (D-04; affects D-05).** In the paper's own model (Eq. 2), turning an FP maximum into a minimum at fixed kF,eff needs δLc = π/(2kF,eff) ≈ 12–14 nm at the kF,eff values of Fig. 2g. The measured Lc = 460 ± 25 nm, with a Fourier resolution of ~57 nm over the kF,eff window of Fig. 2d, cannot exclude such a change. A tip-induced displacement of the p-n interfaces is therefore not ruled out by the evidence given (a crude estimate from the paper's own Table S1 suggests the local tip potential could move each interface by ~10 nm at Vtip = 10 V, i.e. of the size needed), and "the only remaining interpretation" (D-05) holds only in the broad sense that the tip changes the FP phase. *Resolve:* compute, with the existing Kwant model or an electrostatic calculation, how far the tip moves the interfaces at ±10 V; or repeat Fig. 2c–d with the tip parked near each interface, where interface displacement and a central phase shift predict different behaviour.

**M2. The model agreement is qualitative and its parameters are tuned; "lensing" holds as a phase-plate analogy (E-03, E-02, with E-01, E-05).** The word in the title rests on E-02: in the model the tip imposes a smooth, axis-centred phase δθ(x) on straight, locally kx-conserving paths, which is the phase-profile part of a lens; no focusing or change of trajectories is computed or measured, so "in all respects, a coherent lensing effect" is established only in that narrower sense. Fig. 2g compares three curves in arbitrary units, over ±7 V of a ±10 V dataset, with η, Lc and R chosen by an unstated procedure; Lc = 530 nm is ~3σ from both measured values; there are no residuals. Two of the three curves match in their main extrema; the third (kF,eff = −125.08 µm⁻¹) does not. The perturbative expansion is used at ηVtip ≈ 0.7–1, and the interface reflection r = 1 − exp(−2kx²/kF,eff²) does not follow from [C-001], where the exponent depends on the potential slope. The radius dependence of Fig. S4 is a property built into Eq. 3 rather than a test of lensing (E-05, Unsupported). *Resolve:* fix Lc from Fig. 2f and R from an independent measurement of the tip potential (e.g. the background profile in Fig. 3a), fit η only over the full range, and report residuals.

**M3. The simulations do not reproduce the maps in a checkable way (F-05; affects F-04, F-06, G-10).** The simulated maps (Fig. 3i,j) cover only the junction footprint on a ~100 nm grid, show a different background, and resemble the data only in the spacing of features; the circular fringes outside the junction are not simulated, the disorder realization is not explained, and no simulation without the local term is shown. The claims that lensing makes the fringes deviate from equipotentials (F-04) and that simulations "exclude other non-tip-induced effects" (F-06) are therefore Unsupported. *Resolve:* simulate the full measured area for several disorder realizations, with and without the local term, and compare line cuts quantitatively.

**M4. The FP origin of the map fringes lacks a control (F-02, G-10).** The tip-parked FP analysis was done at the junction centre only; the maps are attributed to FP at all tip positions by a line-cut match between two measurements at the same settings, which shows reproducibility, not origin. *Resolve:* maps in the electron-doped regime (no n-p-n cavity), where FP fringes should be weak, as on the electron side of Fig. 2a; this is the single most direct control.

**M5. The superconducting mechanism is inferred, not shown (G-01, G-02, G-08; B-07 Minor).** The evidence that lensing "determines" the Isw pattern is that Isw and G extrema coincide along one line cut (Fig. 1f). Their amplitudes differ: Isw changes by 15% and G by 3.4% between the two points of Fig. 1d, so Isw·R drops by ~11% across a fringe (B-06), similar to the ~3× larger Ic than Rn oscillations reported in [C-002] and explained there by FP-dependent junction transparency rather than a constant IcRn. No ABS or Isw calculation is given. In the Andreev picture the hole retraces the electron path [C-009]; within the usual Andreev approximation a scalar potential then drops out of the electron–hole loop phase and acts through normal reflection at the interfaces, unlike the magnetic-field mechanism of [C-002] that the paper invokes. This last step is the reviewer's reasoning, flagged for an expert to check, and no verdict rests on it alone. *Resolve:* compute Isw(xtip, ytip) with superconducting leads in the existing tight-binding model and compare with Fig. 1c; show Isw·R and an Isw–G scatter plot over the map.

**M6. Generality from one device and one density (G-07, G-08; Topic 6).** All maps are at VBG = −20 V in one device. "Establish SGM as a tunable local lens" and "a wide range of mesoscopic phenomena" go beyond what one device shows. *Resolve:* state how many devices were measured; add maps at other densities or in a second device.

## 4. Minor and cosmetic points

- B-05: "a positive correlation exists between normal-state resistance Rn and switching current Isw" has the sign reversed (Isw is positively correlated with G = 1/Rn); [C-002] also shows that IcRn oscillates across FP resonances; [C-003] does not state that the product is constant.
- Topic 2: the lock-in point (2 µA DC, V ≈ 0.65–0.7 mV) is below 2Δ/e ≈ 2.7 mV for Nb, so the Fig. 2b caption's "large enough to suppress any contribution from the excess current" is not justified by the numbers given, and "normal-state conductance" (abstract) is a sub-gap differential conductance; GDC ≈ 110 vs GLI ≈ 75–80 e²/h at the same settings (B-08) shows the bias dependence. The Nb gap is not reported.
- B-08: the maximum Pearson coefficient is not reported, the Fig. S2d colour scale is labelled "e²/h", and the correlation is likely dominated by the shared background dome.
- B-09: Fig. S1 is a 6 × 1.2 µm strip with an artefact row; circular fringes are not resolvable in it.
- B-10: "exceptional reproducibility and stability" rests on one pair of maps after a 0.5 µm re-alignment.
- C-04: the effective CNP at Vtip = 0 (≈ −7.8 V) differs from the tip-free −6.3 V without comment.
- D-03: the full Lc(Vtip) is not shown; the origin of ±25 nm and ±30 nm is not stated.
- E-05: main text says "the main harmonic increases" as R decreases; the SI says its period increases.
- G-04: "precisely the same" as FP lensing is asserted.
- G-05: the novelty statement does not acknowledge [C-004], an earlier SGM study of a pre-existing graphene p-n-p FP cavity with circular halos; the new element is doing this in a Josephson junction.
- Topic 5: Eq. 3 uses L and the sine uses Lc; Eq. S7 integrates from −Lc to Lc; SI p. 12 cites "Fig. S2" for scattering modes; R is 430 nm in one model and 436 nm in the other; SiO2 thickness is not stated.
- Ref. [53] is cited as "…from inherent asymmetric disorder"; the arXiv record reads "…from asymmetric disorder".
- No text addressed to reviewers or AI systems was found.

## 6. References

Six references were read in full (arXiv versions): [20] (C-001) supports the FP framework in part, since the specific reflection formula attributed to it is not the one it gives; [41] (C-002) supports in part, because it also shows that Ic oscillates ~3× more than Rn and applies the closed-loop argument to magnetic fields; [40] (C-003) supports in part (Ic and GN co-oscillate; no explicit constant-product statement found); [33] (C-004) supports its use, and bears on the novelty claim; [21] (C-005) and [36] (C-006) support their uses. Records of 64 of the 65 references match Crossref or arXiv; [54] (textbook) was not checked; [37] carries a correction notice and supports only background; [33] has a linked publisher's note that was not opened. [56] (Born & Wolf), [57], [58] were not opened.

## 7. Methods

- Topic 1, SGM tip potential: the global lever arm is measured (sound); the local width and amplitude are fitted in both models and not checked against the data that could fix them.
- Topic 2, Isw and "normal-state" G: same-sweep extraction is sound; G is sub-gap in both DC and lock-in modes; Isw threshold and switching statistics are not given.
- Topic 3, processing: raw data shown next to the processed data (sound); polynomial orders, FFT windows, uncertainty methods and the correlation coefficient not given.
- Topic 4, models and simulations: well motivated, but with no fitting procedure, residuals, sensitivity or local-term-off control.
- Topic 5, consistency: several values (Lc, R, G scale, CNP offset) differ without explanation.
- Topic 6, replication: one device and one density for the maps; within-device consistency is good.
- Topic 7, availability: no data or code statement.

## 8. What would settle the open questions

Most decisive first. Items 1–3 are the smallest set that would resolve the Major findings on the lensing identification (M1–M3); item 4 resolves M5.

1. **Interface displacement vs local phase (M1):** an electrostatic or Kwant estimate of the tip-induced shift of the p-n interfaces at ±10 V, compared with π/(2kF,eff) ≈ 12 nm; or Fig. 2c–d repeated with the tip near each interface.
2. **Constrained model fit (M2):** Eq. 2 with Lc fixed to the measured value and R from the Fig. 3a background profile, η fitted over the full ±10 V, with residuals.
3. **Local-term-off simulation (M3):** Kwant maps over the full area with ⟨Vtip⟩ only and with the Lorentzian, for several disorder realizations, compared by line cuts.
4. **Supercurrent calculation (M5):** Isw(xtip, ytip) from the tight-binding model with superconducting leads, plus Isw·R and Isw–G scatter plots of the measured maps.
5. **Electron-side control maps (M4):** SGM maps at VBG > VCNP.
6. **Disclosure:** Nb gap, DC voltage at the lock-in point, polynomial orders, FFT window and uncertainty method, Pearson coefficient on detrended maps, Isw threshold and switching spread, number of devices measured.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: circular intersecting fringes in Isw | established |
| B-04: same fringes in G | established |
| C-01: contact-doped n-p-n cavity | established |
| C-02: FP oscillations in the back-gate sweep | established |
| C-04: global gating, ~29% lever arm | established |
| D-01: crossings at constant effective chemical potential | established |
| D-02: tip not reducible to a global gate | established |
| D-05: only remaining interpretation is tip action on FP interference | established in part |
| E-02: local phase shift is "in all respects" lensing | established in part |
| E-03: "excellent agreement" of the lensing model | established in part |
| F-02: SGM fringes are tip-tuned FP interference | established in part |
| F-03: circular shape from ⟨Vtip⟩ equipotentials | established |
| F-05: simulations reproduce the fringe pattern | established in part |
| G-01: lensing determines the Isw pattern | established in part |
| G-02: tip drives ABS off resonance | established in part |
| G-08: SGM established as tunable local lens in SC graphene | established in part |
| G-09: global kF shift plus local oscillations at fixed kF (abstract) | established |
| G-10: map fringes from two distinct tip effects (abstract) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ballistic graphene JJ with Nb edge contacts | 2 | Supported | none | Medium |
| A-02 | n = 8.2 × 10¹¹ cm⁻² at −20 V | 1 | Supported | none | Medium |
| A-03 | Tip-to-graphene distance 100 nm | 1 | Supported | none | Medium |
| A-04 | Isw by threshold, G by fit | 1 | Supported | none | High |
| B-01 | Background reduction of Isw at centre | 1 | Supported | none | High |
| B-02 | Intersecting circular fringes in Isw | 2 | Supported | none | High |
| B-03 | ΔIsw = 32 nA | 1 | Supported | none | High |
| B-04 | Same fringes in G map | 1 | Supported | none | High |
| B-05 | IswRn constant [40, 41] | 1 | Partially Supported | Minor | High |
| B-06 | IswRn link observed here | 1 | Partially Supported | Minor | High |
| B-07 | G and Isw equivalent for fringes | 2 | Partially Supported | Minor | Medium |
| B-08 | Lock-in and DC maps consistent | 1 | Partially Supported | Minor | Medium |
| B-09 | Opposite-bias Isw map comparable | 1 | Partially Supported | Minor | High |
| B-10 | Exceptional reproducibility | 1 | Partially Supported | Minor | Medium |
| C-01 | Contact-doped n-p-n cavity | 1 | Supported | none | High |
| C-02 | FP oscillations in back-gate sweep | 1 | Supported | none | High |
| C-03 | Lc = 427 ± 30 nm | 1 | Supported | none | Medium |
| C-04 | Linear CNP shift, 29% lever arm | 1 | Supported | none | High |
| D-01 | Crossings at constant chemical potential | 1 | Supported | none | High |
| D-02 | Tip not a global top gate | 2 | Supported | none | High |
| D-03 | Lc = 460 ± 25 nm, no Vtip dependence | 1 | Partially Supported | Minor | Medium |
| D-04 | Lc renormalization ruled out | 2 | Unsupported | Major | Medium |
| D-05 | Only remaining interpretation | 2 | Partially Supported | Major | Medium |
| E-01 | Model generalizes Shytov et al. | 2 | Partially Supported | Minor | Medium |
| E-02 | "In all respects" a lensing effect | 2 | Partially Supported | Major | Medium |
| E-03 | Excellent agreement with data | 2 | Partially Supported | Major | Medium |
| E-04 | Main harmonic and finer oscillations | 1 | Supported | none | Medium |
| E-05 | Radius dependence supports lensing | 2 | Unsupported | Minor | Medium |
| E-06 | Tip as active agent for phase control | 2 | Partially Supported | Minor | Medium |
| F-01 | Background and pattern in G(Vtip, xtip) | 1 | Supported | none | Medium |
| F-02 | SGM fringes are tip-tuned FP | 2 | Partially Supported | Major | Medium |
| F-03 | Circular shape from ⟨Vtip⟩ equipotentials | 1 | Supported | none | Medium |
| F-04 | Lensing distorts equipotential pattern | 2 | Unsupported | Minor | Medium |
| F-05 | Simulations reproduce fringes | 2 | Partially Supported | Major | Medium |
| F-06 | Non-tip-induced effects excluded | 1 | Unsupported | Minor | Medium |
| G-01 | Lensing determines Isw pattern | 2 | Partially Supported | Major | Medium |
| G-02 | Tip drives ABS off resonance | 2 | Partially Supported | Major | Medium |
| G-03 | Closed e–h loops needed [41] | 1 | Supported | none | High |
| G-04 | Same condition as FP lensing | 2 | Unsupported | Minor | Low |
| G-05 | Novelty vs earlier SGM on graphene | 2 | Partially Supported | Minor | High |
| G-06 | Control over hundreds of nm, N and SC | 2 | Partially Supported | Minor | Medium |
| G-07 | SGM controls phase across phenomena | 2 | Partially Supported | Minor | Medium |
| G-08 | SGM established as tunable local lens | 2 | Partially Supported | Major | Medium |
| G-09 | Global kF shift plus local oscillations | 2 | Supported | none | High |
| G-10 | Map fringes from two tip effects | 2 | Partially Supported | Major | Medium |

Counts: 19 Supported, 21 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shytov, Rudner, Levitov, PRL 101, 156804 (2008) [20] | full_text | confirmed |
| C-002 | Ben Shalom et al., Nat. Phys. 12, 318 (2016) [41] | full_text | confirmed |
| C-003 | Calado et al., Nat. Nanotechnol. 10, 761 (2015) [40] | full_text | confirmed |
| C-004 | Herbschleb et al., PRB 92, 125414 (2015) [33] | full_text | confirmed |
| C-005 | Young & Kim, Nat. Phys. 5, 222 (2009) [21] | full_text | confirmed |
| C-006 | Brun et al., PRB 100, 041401(R) (2019) [36] | full_text | confirmed |
| C-007 | Sellier et al., Semicond. Sci. Technol. 26, 064008 (2011) | full_text | confirmed |
| C-008 | Octavio, Tinkham, Blonder, Klapwijk, PRB 27, 6739 (1983) | abstract | confirmed |
| C-009 | Beenakker, Rev. Mod. Phys. 80, 1337 (2008) | full_text | confirmed |

## Appendix C: Limits of this review

- One agent ran all phases, including verification; no sub-agent tool was available, so Phase 7 was not done in a fresh context.
- All outside sources were read as arXiv preprints, not the published versions, except C-008 (abstract only, via OpenAlex; the APS page was not reachable). The publisher's note linked to [33] was not opened.
- References [56] (Born & Wolf), [57], [58], [49], [50] and [22] were not opened; statements about the lensing analogy and the simulation inputs do not rest on them.
- The physics argument in M5 about scalar potentials in the Andreev loop is the reviewer's reasoning, supported only in part by C-009 (retroreflection), and is flagged Low/Medium confidence.
- Values read from figures (CNP offset, slopes, amplitudes, kF,eff ranges) were read from page renders at 250–400 dpi and carry reading errors of a few percent.
- No raw data or code were available; nothing was reanalysed beyond arithmetic on quoted and plotted values.
