# Review of "Vapor Growth of Lead-Free Inorganic Perovskite Nanowires for near-infrared Optical Lasing"

| | |
|---|---|
| Paper | arXiv:2612.13911, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a catalyst-free, two-step CVD route to Sn-containing perovskite nanowires on SiO2-terminated substrates, near-infrared photoluminescence, hot-carrier emission on SiO2/Si, and cryogenic lasing on a protected silver mirror. The wires, the room-temperature emission and lasing-like behaviour in one wire on silver are supported. The hot-carrier assignment is not: the only evidence is a blueshift and broadening that laser heating or band filling could also give. The text's statement of which emission is polarized along the wire is the reverse of what Fig. 4f and its caption show. The perovskite phase and composition are not established. The headline threshold (444 µJ/cm2) and Q (408) stand, with caveats on the spot size and on how many wires were measured.

**In plain language.** The authors grew tiny tin-based crystals shaped like needles and showed that they glow in the near infrared. One needle on a mirror behaves like a very small laser when cooled to about 6 K. Some of the explanations and numbers need more evidence, and one figure disagrees with the text.

## 2. What the paper establishes

- Two-step CVD without catalyst or anneal gives elongated structures on SiO2/Si and on SiO2-coated silver (A-08, A-01 in narrowed form), with iodine, caesium and tin signals on the wire (B-03) and local lattice order (B-01, B-05).
- Morphology changes with Step II time from dots to triangles and rods (C-01).
- Room-temperature PL at 1.32–1.34 eV with about 0.09 eV width (D-01, D-03).
- At 6.4 K, one wire on SiO2/Si blueshifts and broadens with fluence with roughly linear output (E-01, E-03).
- One wire on SiO2/Ag shows a narrow line near 1.304 eV with a slope change and a collapse of width from about 55 to 3 meV (F-01). This is a clear, well-presented set of light-in, light-out and linewidth data. The low-fluence energy is consistent with CsSnI3 (F-10).
- The plotted wire supports a threshold near 460 µJ/cm2, in line with "around 444" (F-02), and its 3.2 meV line gives Q of 408 (F-03).
- The polarization setup, with a rotating half-wave plate and fixed polarizer, is a sound design.

## 3. Main problems

### 3.1 Critical

#### I-1: Hot-carrier emission is not demonstrated (E-02)

Fig. 4a,b show a shift of 25 meV and broadening from 66 to 96 meV. No carrier temperature or time-resolved data are given. The CsSnI3 gap rises by 0.35 meV/K [C-004], so about 70 K of heating would give the same shift; the pump averages roughly 60 kW/cm2 at 790 µJ/cm2 (78 MHz, 1.2 µm spot assumed to be a diameter). Heating is not shown to occur; it is not excluded. The near-linear intensity of Fig. 4b argues against strong thermal quenching but measures no temperature. The cited FASnI3 work used time-resolved carrier temperatures [C-005]. A repetition-rate series and time-resolved PL would decide it.

### 3.2 Major

#### I-2: Perovskite phase and composition are not established (A-01, B-04, G-01)

The PL energies and lattice fringes fit CsSnI3 but do not identify it. EDX maps are qualitative, Br is at background, x is not given, and no diffraction is indexed. An oxidised Sn(IV) or mixed phase has not been excluded (a possibility, not an identification). Indexed XRD or electron diffraction and quantified composition would resolve it.

#### I-3: Polarization direction in text and figure disagree (F-05, F-06)

With the caption's 0° along the wire, Fig. 4f shows lasing strongest along the wire (161, 145 at 0°, 180°; 42, 51 at 90°, 270°) and spontaneous emission strongest across it (134, 151 against 96, 69). Repeated analyser states scatter by 30–40%, which does not undo either pattern. The text says the reverse and infers a transverse-electric-like mode. A swapped legend or axis offset may explain it; the authors need to say which is right.

![Fig. 4f of the paper](figures/fig4f_crop.png)

*Fig. 4f of arXiv:2612.13911v1 (authors' figure), cropped and enlarged. The paper's caption: 0° is parallel to the NW length.*

#### I-4: Cavity control of the anisotropy is untested (F-04)

One wire, no variation of geometry, no mode calculation.

## 4. Minor and cosmetic points

- Threshold: abstract, introduction and conclusion give 444 µJ/cm2, Fig. 4e gives 459 and the text 460 (also "near 500"); data for a 444 wire are not shown, no point lies between 375 and 500, and the definition of the 1.2 µm spot is not stated (F-02, supported as "around 444").
- Q: 408 (text also 406) is an above-threshold emission linewidth, not a passive cavity Q; Fig. 4e has a point near 3.0 meV, and no spectral resolution or other wires are given (F-03).
- Reference 19, cited for vapor-phase CsSnX3 wires, is a paper on solution-grown lead halide wires [C-001] (A-03). The intended work may be Chen et al. 2019 [C-002].
- Reference 24, cited for ripening and nanowire formation, concerns halide conversion [C-006] (C-03).
- SnI2 mass: 3.7 mg (p. 6) and 3 mg (p. 12) (A-05).
- Fig. 1e caption and panel labels disagree on left and right (B-02).
- Figs. S1–S5 and the sublinearity figure are not supplied (A-04, A-06, A-07, E-05).
- "NWs formed directly after Step II (S3a)" points to the Step I figure; the Method paragraph is repeated.
- Excitonic recombination (E-04), multi-exciton states (F-09) and a smoother-surface explanation (F-08) lack supporting measurements; the last is offered as a possibility.
- "NW population relatively unchanged" from 30 to 120 s is not borne out by the triangles disappearing (C-02); the growth sequence is a reasonable proposal, not shown (C-03).
- Lasing on silver only rests on one wire per substrate (F-07).
- The CsSnI3 literature value used for composition could not be checked (D-02).

## 6. References

Records of all 30 references match Crossref. [19] and [24] do not support the uses noted above. [30] supports its use in part. [29] could not be read and only a one-sentence abstract of [21] was available; [23] could not be judged from its abstract.

## 7. Methods

The recipe is given in usable detail and comparisons (one-step, flow rate) were run, though their data are missing. Phase identification, heating checks, wire counts, uncertainties and a data statement are absent. Filtering of the HRTEM images is not described.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) repetition-rate series at fixed fluence on the SiO2/Si wire; (2) time-resolved PL with fitted carrier temperature.

Then: (3) indexed diffraction and quantified composition; (4) Fig. 4f redone with lab-frame wire orientation and a fit; (5) thresholds, linewidths and lengths for several wires, with the measured spot profile; (6) the supplement; (7) repeat growths with size statistics.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: direct growth of CsSnI3-xBrx perovskite NWs | established in part |
| D-01: room-temperature PL near 1.33 eV | established |
| E-02: hot-carrier emission on SiO2/Si | not established |
| F-01: lasing near 1.31 eV on silver | established |
| F-02: threshold 444 µJ/cm2 | established |
| F-03: highest Q 408 | established |
| F-04: anisotropy tuned by cavity geometry | established in part |
| G-01: effective vapor-phase method | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Direct growth of CsSnI3-xBrx perovskite NWs | 2 | Partially Supported | Major | Medium |
| A-02 | Novelty | 2 | Supported | none | Low |
| A-03 | Prior vapor-phase CsSnX3 growth | 1 | Partially Supported | Minor | High |
| A-04 | One-step control | 1 | Cannot Evaluate | Minor | High |
| A-05 | SnI2 loading | 1 | Contradicted | Minor | High |
| A-06 | Flow-rate dependence | 1 | Cannot Evaluate | Minor | High |
| A-07 | Growth on DBR glass | 1 | Cannot Evaluate | Minor | High |
| A-08 | Density and length on the two substrates | 1 | Supported | none | Medium |
| B-01 | Local crystalline order | 1 | Supported | none | Medium |
| B-02 | Fig. 1e caption | 1 | Contradicted | Cosmetic | High |
| B-03 | EDX association | 1 | Supported | none | Medium |
| B-04 | Iodide-rich perovskite | 2 | Partially Supported | Major | Medium |
| B-05 | Lattice spacings | 1 | Supported | none | Medium |
| C-01 | Change from 0 to 30 s | 1 | Supported | none | Medium |
| C-02 | Change from 30 to 120 s | 1 | Partially Supported | Minor | Medium |
| C-03 | Proposed growth sequence | 2 | Partially Supported | Minor | Medium |
| D-01 | Room-temperature PL near 1.33 eV | 1 | Supported | none | High |
| D-02 | Comparison with CsSnI3 | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | Linewidths | 1 | Supported | none | Medium |
| E-01 | Blueshift and broadening | 1 | Supported | none | High |
| E-02 | Hot-carrier emission | 2 | Unsupported | Critical | Medium |
| E-03 | Linear intensity | 1 | Supported | none | Medium |
| E-04 | Excitonic origin | 2 | Unsupported | Minor | Medium |
| E-05 | Sublinearity and Auger | 2 | Cannot Evaluate | Minor | High |
| F-01 | Lasing near 1.31 eV | 2 | Supported | none | Medium |
| F-02 | Threshold 444 µJ/cm2 | 2 | Supported | none | Medium |
| F-03 | Q factor 408 | 2 | Supported | none | Medium |
| F-04 | Anisotropy tuned by the cavity | 2 | Partially Supported | Major | Medium |
| F-05 | Which emission is along the wire | 2 | Contradicted | Major | High |
| F-06 | TE-like mode | 2 | Contradicted | Major | Medium |
| F-07 | Lasing only on silver | 2 | Partially Supported | Minor | Medium |
| F-08 | Proposed cause: smoother surface | 2 | Unsupported | Minor | Medium |
| F-09 | Multi-exciton states | 2 | Unsupported | Minor | Medium |
| F-10 | Low-fluence PL energies | 1 | Supported | none | Medium |
| G-01 | Effective method for lead-free Sn perovskite NWs | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu et al. 2015 | abstract | confirmed |
| C-002 | Chen et al. 2019 | abstract | confirmed |
| C-003 | Han et al. 2019 | abstract | confirmed |
| C-004 | Yu et al. 2011 | abstract | confirmed |
| C-005 | Fang et al. 2018 | full_text | confirmed |
| C-006 | Solis-Ibarra 2015 | full_text | confirmed |
| C-007 | Smith et al. 2017 | abstract | confirmed |
| C-008 | Peedikakkandy 2016 | abstract | unverified |
| C-009 | Chen et al. 2012 | metadata | unverified |
| C-010 | Samuel 2009 | metadata | unverified |

## Appendix C: Limits of this review

No supplementary material was available. C-009 and C-010 were not read; for C-008 only a one-sentence abstract without the cited value was read. Several sources were read as abstracts only (C-001 to C-004, C-007). Values read from plots carry the stated reading errors. No raw data were available. The heating estimate is order of magnitude only. Phase 7 was done by a separate agent.
