# Review of "Confinement-Dependent Photodimerization and Cleavage of Coumarin in Bulk Polymer Networks"

| | |
|---|---|
| Paper | arXiv:2612.39966, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper post-cures PEG-acrylate gels containing 0.5 to 9 mol% of a coumarin acrylate at 365 nm for up to 48 h, and reports stiffening, NMR signs of dimerization, little response to 254 nm, face-dependent creasing and lower captive-bubble angles. The observations largely hold: coumarin dimerizes in the network over hours, far more slowly than the acrylates react; the gels stiffen; and one-sided irradiation leaves 2 mm specimens with faces that crease differently. The explanations are weaker. The paper's own saturation times do not show that more permanent cross-links slow the process. The stiffening at 0.5 mol% coumarin is several times larger than the dimers can supply in ideal rubber elasticity, and no coumarin-free gel was irradiated as a control. The attenuation estimate leaves out coumarin. The reported Young's moduli are also about 100 times below the storage moduli of the same materials, although their relative changes agree.

**In plain language.** Shining ultraviolet light on these soft gels for many hours makes them stiffer and changes how they wrinkle in water. A light-sensitive ingredient does link up during this time. The paper has not shown that this linking causes all of the stiffening, or why the two faces differ. Some of the reported stiffness numbers look wrong in scale.

## 2. What the paper establishes

- Acrylate cure is complete in minutes (A-02), and coumarin dimerizes under further 365 nm light, in solution (A-03) and in the gel (B-01, C-01), much more slowly than the cure (C-02).
- E′ rises on post-cure and the irradiated 1:9:90 gel has a broad glass transition (C-12). A lower total cross-linker content can give the stiffer gel at 20 h (C-09).
- 254 nm light does not measurably soften the 0.5:0.5:99 gel (D-01, D-05).
- After 20 h of one-sided post-cure, 2 mm 1:9:90 gels crease on the lower face only (E-01); captive-bubble angles are lower after 24 h than after 7 min (F-01).
- Methods done well: three thicknesses; NMR in both solution and gel; untraced micrographs supplied (Fig. S34); captive-bubble goniometry suited to swelling gels, with its angle convention stated; synthesis documented with spectra (A-01). The earlier work is described consistently with its preprint (G-01), and the cinnamate gradient study with its abstract (G-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Slowing by permanent cross-links is not shown (C-10)

The conclusion states that with more permanent cross-links the process is slower. In Fig. 5, 1:1:98 (1% PEGDA) and 0.5:0.5:99 (0.5%) both level off by about 8 h. 1:9:90 and 0.5:4.5:95 both level off at about 20 to 24 h, and the dashed line starts slightly earlier for 1:9:90. The authors could point to 16 to 20 h, where the 1 and 2 mm specimens of 1:9:90 are further from their plateau than those of 0.5:4.5:95. At 0.5 mm the order is strongly reversed, and at 24 h 1:9:90 is level or ahead at 1 and 2 mm. Each pair also doubles coumarin, so PEGDA is never varied alone. The times are judged by eye from points at least 4 h apart, hence Medium confidence. A PEGDA series at fixed coumarin content, with conversion against time, would settle it.

![Young's modulus against post-cure time for four formulations](figures/fig5_modulus.png)

*What to look at: compare a with b, and c with d, for saturation time; in c and d, note that which gel is further from its plateau at 16 to 24 h depends on thickness. From Fig. 5 of Punhani-Schillinger et al., arXiv:2612.39966v1; CC BY 4.0; cropped.*

### 3.2 Major

#### I-2: The stiffening is not tied quantitatively to coumarin dimers (C-06, D-06)

One dimer adds one junction, so ideal rubber elasticity allows at most a factor 1 + x_coumarin/(2 x_PEGDA): 1.5 for 0.5:0.5:99. E′ rises about 7 times (0.053 to 0.36 MPa, Fig. 7) and Young's modulus about 13 times. Counting every coumarin group as a junction raises the bound only to 2. If only a quarter of the PEGDA junctions were effective before post-cure, as the 7 min E′ suggests for 400 g/mol PEGMA, the bound is 3. Other cross-linking, drying or heating over many hours at 0.35 W/cm2 would not be reversed by 254 nm, so the cleavage null does not measure how much cleavage occurred. Ideal elasticity is an approximation; a base network close to its gel point could amplify a few junctions. Irradiating a coumarin-free 1:99 gel with the same protocol would decide this.

#### I-3: Slower kinetics and efficiency rest on modulus alone (C-03, C-11)

Stiffness levels off later at high coumarin content, but it also rises faster in absolute terms, and it is far from linear in conversion: at 8 h the 1:9:90 gel has 71% of its vinyl signal gone (Table S2) and about 6% of its modulus rise (Fig. 5d, 1 mm). No conversion kinetics compare formulations. The efficiency argument compares 20 h values, before 1:9:90 has levelled off; at plateau it is the stiffer gel. Its plateau is less than twice that of 0.5:4.5:95 despite twice the cross-linker, but coumarin and PEGDA both differ. Conversion against time for all four formulations would settle these.

#### I-4: Depth gradients, their cause and their design use (C-07, E-03, E-04, E-07)

- The transmitted intensity of 0.037 W/cm2 is computed for 22 mM photoinitiator alone (Fig. S35). Coumarin, about 0.2 M or more in 1:9:90, is absent, and the initiator is largely used up before post-cure. The earlier preprint reports a measured 20% transmission through 2 mm for its preparation [C-002], which supports attenuation but not this number.
- The face asymmetry is consistent with a gradient, as is the lower modulus of thick high-coumarin specimens (C-07). But the faces also differ in air exposure, drying and heating. No cross-link profile is measured, and no low-coumarin gel is imaged.
- No modulus gradient is measured, so tailored modulus gradients are not shown.

Transmission measurements, a flipped-irradiation control and a Raman or indentation profile would resolve these. A narrower statement stands: long one-sided post-cure of 2 mm 1:9:90 gives faces that behave differently.

#### I-5: Wetting mechanism and attribution (F-02, F-03)

No roughness is measured. The 7 min creases coarsen and fade over 5 to 30 min while the bubble angle stays roughly constant. A less cross-linked surface that holds more water would raise the angle without any Wenzel effect. Only two irradiation times and one formulation are compared, with no coumarin-free gel, so the changes are tied to long irradiation more firmly than to dimerization.

#### I-6: Design principles (G-04)

What can be used is a set of saturation times for four formulations under one source. The permanent-cross-link rule (I-1), the dimer origin of the stiffness (I-2) and patterning (I-4) are not established.

## 4. Minor and cosmetic points

- B-02: completion at 20 h rests on a peak that Table S2 says could not be resolved. Sec. 3.1.2 itself says the plateau need not mean that all coumarin has dimerized.
- C-04: plateau times are read by eye, without fit or criterion.
- C-05: 1:1:98 rises 3.5 to 10 times, not one to two orders of magnitude.
- C-07: modulus does depend on thickness at high coumarin content (2 to 3 times even at the plateau), as the paper's gradient conclusion would lead one to expect.
- C-08: at 7 min Young's modulus is 0.33 kPa (0.5:0.5:99) and 1.7 kPa (1:9:90), while E′ near 25 °C is 53 and 200 kPa (Figs. 5, 7), ratios of 120 to 160. The 7 min to 10 h rises agree between the two measures, which points to a constant scale factor that leaves the conclusions standing. A slope taken per per cent of strain would give a factor of 100; raw curves would show whether that happened. The earlier preprint has the same two scales [C-002].
- D-02: the 5 h 254 nm plateau E′ is about 40% higher, not lower; Figs. S36a and S37 swap tan δ labels, and S36b and S37 disagree on the 32 °C peak.
- D-03: the penetration-depth explanation is not tested.
- D-04: the NMR null covers 30 min only, in another formulation.
- E-02: flip the specimen to separate depth from face exposure.
- E-05: a top-surface bubble angle cannot show that a gradient is more severe in thick gels; the 2 mm angles are lower even at 7 min.
- E-06: the non-linear stress-strain curves described are not shown.
- G-02: the cited source reports lower transmission with cross-linking; an excess over Beer-Lambert was not found in the portion read.
- Other: PEGMA and PEGDA molar masses, replicate numbers and error-bar definitions are missing; Fig. S31 is captioned 24 h but labelled 20 h in its data; the Fig. 2 mould size differs from the text.

## 6. References

The earlier preprint [35] supports its two uses. Colanges et al. [14] supports its use at abstract level. Kabb et al. [30] supports the photochemistry; the synthesis procedure could not be checked. Alharbi et al. [28] supports the transmission trend but no Beer-Lambert excess was found. The attenuation web demo [39] was not opened. Other records were looked up but their content was not checked.

## 7. Methods

Tensile and sweep data lack raw curves and settings, and the two disagree in scale. No coumarin-free control accompanies the post-cure. NMR is sound for showing dimerization but not for completion. The optical estimate omits the main chromophore. Wetting lacks a roughness measure. Replicate numbers and a data statement are absent.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1). For the main Major findings add (2) and (3); (4) and (5) close minor points.

1. PEGDA varied at fixed coumarin content, with conversion against time for all formulations.
2. Coumarin-free gels through the same post-cure, with temperature logging and gel fraction.
3. Measured 365 nm transmission of the gels, a flipped-irradiation control and a depth profile.
4. Raw stress-strain data with strain units and n, reconciled with E′.
5. NMR integrals with detection limits at 20 to 48 h and after 5 h at 254 nm.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: 365 nm post-cure dimerizes coumarin | established |
| C-02: much slower than polymerization | established |
| C-03: more coumarin, slower cross-linking | established in part |
| C-10: more permanent cross-links, slower | not established |
| D-05: no stiffness change on 254 nm | established |
| D-06: cleavage is limited | established in part |
| E-03: gradients from attenuation | established in part |
| E-07: complex modulus gradients | established in part |
| F-03: dimerization extent affects surface properties | established in part |
| G-04: design principles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis of CoumAc | 1 | Supported | none | Medium |
| A-02 | Acrylates consumed by the cure | 1 | Supported | none | Medium |
| A-03 | Dimer fraction in solution | 1 | Supported | none | High |
| B-01 | NMR shows dimer formation in the gel | 1 | Supported | none | Medium |
| B-02 | Dimerization complete at 20 h | 2 | Unsupported | Minor | Medium |
| C-01 | 365 nm post-cure dimerizes coumarin | 1 | Supported | none | High |
| C-02 | Dimerization slower than polymerization | 1 | Supported | none | High |
| C-03 | Higher coumarin content, slower cross-linking | 2 | Partially Supported | Major | Medium |
| C-04 | Plateau times by formulation | 2 | Partially Supported | Minor | Medium |
| C-05 | Modulus rose 1-2 orders of magnitude | 2 | Contradicted | Minor | High |
| C-06 | Stiffening confirms dimer cross-links | 2 | Partially Supported | Major | Medium |
| C-07 | Modulus independent of thickness | 2 | Contradicted | Minor | High |
| C-08 | Reported Young's moduli | 2 | Unsupported | Minor | Medium |
| C-09 | Lower total cross-linker can be stiffer | 1 | Supported | none | Medium |
| C-10 | More permanent cross-links, slower process | 2 | Unsupported | Critical | Medium |
| C-11 | Permanent cross-links limit efficiency | 2 | Unsupported | Major | Medium |
| C-12 | Broad glass transition after irradiation | 1 | Supported | none | Medium |
| D-01 | No Young's modulus change at 254 nm | 1 | Supported | none | Medium |
| D-02 | No change in plateau modulus or Tg | 1 | Partially Supported | Minor | Medium |
| D-03 | Penetration depth explains limited cleavage | 1 | Unsupported | Minor | Medium |
| D-04 | NMR confirms no cleavage change | 1 | Partially Supported | Minor | Medium |
| D-05 | No stiffness change on cleavage irradiation | 1 | Supported | none | Medium |
| D-06 | Cleavage is limited | 2 | Partially Supported | Major | Medium |
| E-01 | Crease asymmetry after 20 h | 1 | Supported | none | Medium |
| E-02 | Crease asymmetry shows a depth gradient | 2 | Partially Supported | Minor | Medium |
| E-03 | Gradients from attenuation at high coumarin | 2 | Partially Supported | Major | Medium |
| E-04 | Transmitted intensity 0.037 W/cm2 | 2 | Unsupported | Major | High |
| E-05 | Gradient more severe in thick samples | 2 | Unsupported | Minor | Medium |
| E-06 | Ductile curves in thick samples | 1 | Cannot Evaluate | Minor | Medium |
| E-07 | Complex modulus gradients by irradiation | 2 | Partially Supported | Major | Medium |
| F-01 | 24 h samples have lower bubble angles | 1 | Supported | none | Medium |
| F-02 | Wenzel enhancement by roughness | 2 | Unsupported | Major | Medium |
| F-03 | Dimerization extent affects surface properties | 2 | Partially Supported | Major | Medium |
| G-01 | Prior work on 365 and 254 nm | 1 | Supported | none | Medium |
| G-02 | Attenuation beyond Beer-Lambert | 2 | Partially Supported | Minor | Medium |
| G-03 | Colanges gradients | 1 | Supported | none | Medium |
| G-04 | Design principles established | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kabb et al. 2018 | abstract | confirmed |
| C-002 | VanZanten et al. 2026 (read as arXiv:2511.09520v1) | full_text | corrected |
| C-003 | Colanges et al. 2025 | abstract | confirmed |
| C-004 | Alharbi et al. 2023 | full_text | confirmed |
| C-005 | LearnChemE attenuation demo | none | unverified |

## Appendix C: Limits of this review

- hal.science, par.nsf.gov and other hosts were refused by the session's network policy; [14] and [30] were read as abstracts.
- The attenuation demo was not opened, and no source for the 365 nm absorptivity of the coumarin was obtained; no finding relies on a value for it.
- The ad hoc checklist items are unverified judgement, without benchmark sources.
- Values read from plots carry about 15 to 20% uncertainty.
- No raw data or stress-strain curves were available.
