# Review of "Thickness-Dependent Spintronic Terahertz Emission in MBE-Grown PtTe2: From Semiconductor to Type-II Dirac Semimetal"

| | |
|---|---|
| Paper | arXiv:2605.22932v1 |
| Notices on the paper | none found on arXiv. A later journal version exists (Nano Letters 26, 16592, doi:10.1021/acs.nanolett.6c02467); this review is of v1 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows PtTe2 films of 1–20 monolayers (ML), measures THz emission from Al/Co/PtTe2 stacks and a Pt reference series, and argues that emission follows PtTe2's semiconductor-to-Dirac-semimetal evolution through surface-state and Rashba conversion channels that go beyond the bulk inverse spin Hall effect (ISHE). The measurements show a field-odd, isotropic signal that rises from 1 to about 10 ML and falls by 20 ML. The mechanism is not established: the turnover that is said to rule out bulk ISHE is also expected of an ISHE emitter whose conducting layer thickens, which the paper itself invokes, and nothing separates surface-state, Rashba and bulk contributions. Several supporting statements are at odds with the paper's own figures or cited sources.

**In plain language.** The authors made very thin crystal films of platinum ditelluride and used them to turn laser pulses into terahertz radiation. The output depends on the film thickness, and that measurement looks reasonable. The explanation offered for why it depends on thickness has not been tested. The "six times better than platinum" figure holds only against one unusually weak thin platinum film; thick platinum gave about twice as much signal as the best new film.

## 2. What the paper establishes

- The films are crystalline with a preferred in-plane orientation (A-01, A-04, A-06).
- For the 10 ML stack and the Pt reference, emission reverses with magnetic field, has the same polarity in both, is independent of azimuth with a negligible even part, reaches about 3 THz and is linear in pump power to 110 mW (B-01, B-02, B-03, B-05, B-06).
- Across seven thicknesses the amplitude is small at 1 ML, peaks broadly near 10 ML and is lower at 20 ML (C-01, C-04).
- 10 ML PtTe2 holds the Pt of a 1.08 nm Pt film (C-11), and near that Pt content it emits more than the Pt series, by a factor that depends on the reference chosen.

## 3. Main problems

### 3.1 Critical

#### I-1: The turnover does not exclude bulk ISHE, and no channel is identified (D-01, D-02, C-07, C-13)

The paper argues that bulk ISHE emission saturates and cannot fall (p. 12), then attributes the fall to THz reabsorption. The emitted field is the converted current times the impedance of the metal stack [C-005], so a saturated ISHE source with a thickening conductor also declines. Eq. (1) has no absorption or impedance term and so cannot turn over by construction. The Pt films do not fall up to 7 nm, which the authors could cite against this; it counts equally against their own reabsorption explanation, and neither material was measured for loss. A rough estimate with assumed conductivities (PtTe2 1–3.3×10⁶ S/m, Co sheet conductance 0–0.009 S, SiC index 3.1) gives E(20 ML)/E(10 ML) = 0.62–0.83 against 0.55 measured: loading could supply much of the drop, if those values apply. Neither absorption nor conductivity was measured, so the reabsorption explanation itself is only partly supported (C-07). The excess over the Pt ISHE curve (C-13) compares PtTe2 with a different material and does not test PtTe2's own bulk ISHE. No measurement or calculation splits the signal into surface-state, Rashba and bulk parts (D-02).

**To resolve:** measure pump absorptance and THz sheet impedance of every stack, normalise, and test an ISHE-only fit; then use a spacer or reversed stacking order to separate interface from bulk conversion.

### 3.2 Major

#### I-2: The Pt benchmark and its fit (C-06, C-08)

The factor of six is 1.01/0.17 against two 1 nm Pt films that lie at less than half of the paper's own fit (0.38×10⁻³ at 1 nm). Against the fit at 1.09 nm the ratio is about 2.2; against the 1.5 nm film about 1.2; thick Pt reaches 1.8–1.94×10⁻³, about twice the best PtTe2. Fig. 2 calls the reference 1 nm and p. 10 calls it 1.09 nm. Eq. (1) uses tanh², whereas the cited source uses a single tanh for THz emission and tanh² for magnetoresistance [C-004]; refitting the digitised points gives a length of about 1.6 nm instead of the 1.0 nm that tanh² gives here (paper: 0.95 ± 0.09 nm), although the single-tanh form fits these points less well. The fitted length and its comparison with the literature are minor points (C-09, C-10, section 4).

**To resolve:** characterised, repeated Pt films near 1 nm; refit with the emission expression including absorption; state ratios against each material's optimum.

#### I-3: The link to the electronic phases rests on coarse thickness data (A-08, C-02, C-03, C-05)

No measurement supports "single-monolayer precision". The monolayer emits 0.15×10⁻³, as much as the 1 nm Pt reference, although the abstract says emission is absent (p. 12 says "weak but nonzero"). The points at 1, 2 and 5 ML show a gradual rise, not a demonstrated sharp turn-on. The phase diagram used is for bare films [C-001], not for films under Co, so "tracks" is a coincidence of trends. No Al/Co control shows what the stack emits without PtTe2. The journal version's abstract says "remains weak" for the monolayer [C-012].

**To resolve:** verified thickness at and around 1–4 ML with repeats, an Al/Co control, and conductivity or spectroscopy on the capped stacks.

#### I-4: Calculations against experiment (D-03, D-04, D-08)

Between 3 and 10 ML the calculated interface spin accumulation and the measured amplitude have similar shapes after free scaling. Nothing is calculated for 1–2 ML. Fig. 4e leaves out the measured 12 and 20 ML values (0.88, 0.55), where experiment falls and theory stays flat, so "agreement across the full studied thickness range" is contradicted by Fig. 3a. The layer profiles of Fig. 4c are nearly equal and opposite on the two faces, as for a free slab; they do not contain the Co interface whose Rashba splitting the text says they quantify. The computational details are in the unavailable supplement.

**To resolve:** plot all measured points, calculate 1–2 ML and slabs with Co, and model how accumulation becomes emitted field.

#### I-5: Surface-state evolution read from Fig. 4a (D-05)

The band plots of Fig. 4a have no layer projection, so the sharpening of surface states and loss of hybridisation are not shown; the arrowed states lie 0.5 eV below the Fermi level.

**To resolve:** show layer-projected bands and Fermi-level spin textures.

#### I-6: Conversion efficiency and wider implications (F-01, F-02, F-03)

Thickness changes the emitted amplitude of these stacks. That it controls conversion efficiency, lifts a limit set by spin Hall conductivity, or serves SOT memories is not shown: efficiency is not separated from losses, and no torque is measured.

**To resolve:** absorption- and impedance-normalised efficiency, and torque measurements against thickness.

## 4. Minor and cosmetic points

- A-02: one STEM field; 5.06 Å is 3% below the quoted c.
- A-03: the EDX panel is labelled Co; the caption says Te.
- A-05: an RMS bound of about one layer does not show layer-by-layer growth.
- A-07: strain without uncertainty; attribution to graphene untested.
- B-04: nonlinear terms are excluded at 10 ML; ferromagnet self-emission is not.
- B-07: linearity says nothing about absolute absorption.
- B-08: sapphire results cannot be evaluated.
- C-09: the Pt length depends on the fitted expression; the ±0.09 nm does not include that choice.
- C-10: ref. 22 measures 8.0 ± 0.5 nm; 0.95 nm matches only the low end of the 1–10 nm scatter it quotes.
- C-12: PtTe2 is not above the Pt curve at 20 ML (less than half of it, Fig. 3c); limit the sentence to 1–12 ML.
- D-06: a M–Γ–K cut cannot show the type-II tilt, which is along Γ–A.
- D-07: saturation is reached by 9 ML; 10 ML was not calculated.
- D-09: one texture map does not assign features to mechanisms.
- E-01: a cited source reports 10⁷ S/m, above the quoted 3.3×10⁶.
- E-02: the topological-insulator comparison conflicts with the paper's own values.
- E-04: surface states do not arise from the type-II cones in the cited work.
- E-06: ref. 13 is a plasmon study; ref. 17 is the ARPES work.
- F-04: priority cannot be established.
- The Raman mode is called E2g in the text and Eg in the figure.

## 5. Concerns raised at intake

None: standard review.

## 6. References

All 23 listed references match their records. Refs. 16 and 17 support their use (17 for bare films). Ref. 22 measures a different value from the one it is said to agree with (while noting a 1–10 nm literature spread); ref. 21 does not give Eq. (1) in the form used for THz emission; ref. 13 does not report the thickness-resolved ARPES it is cited for; ref. 12 supports the surface states but not their stated origin. Refs. 10, 14, 15, 16 and 13 were read as abstracts only.

## 7. Methods

Field reversal, azimuthal rotation and power dependence are sound checks for the 10 ML film, and the structural characterisation covers phase and orientation well. The gaps are thickness verification, a no-conversion-layer control, absorption and impedance normalisation, the Pt reference and fit, slab calculations without the Co interface, and absence of replicates, error bars and data statement.

## 8. What would settle the open questions

1. Absorptance and THz impedance of all stacks, then normalised amplitude against thickness (settles most of I-1; smallest set for the Critical findings, with item 2).
2. A spacer, reversed-order or equivalent experiment that separates interface from bulk conversion.
3. Characterised Pt films near 1 nm and a refit with the emission expression.
4. Verified thicknesses, repeats at 1–4 ML and an Al/Co control.
5. Slab calculations with Co, including 1–2 ML.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: thickness circumvents the conductivity limit | established in part |
| A-08: single-monolayer precision, 1–20 ML | established in part |
| C-05: emission tracks the phase diagram | established in part |
| C-02: absent in the monolayer | established in part (weak, not absent) |
| C-03: sharp turn-on near 2 ML | established in part |
| C-04: broad maximum near 10 ML, decline at 20 ML | established |
| C-06: six times equivalent Pt | established in part |
| C-07: decline from THz reabsorption | established in part |
| D-01: inconsistent with bulk ISHE | not established |
| D-02: surface states and Rashba both contribute | not established |
| D-03: calculations reproduce the trend | established in part |
| F-02: thickness controls conversion efficiency | established in part |
| F-03: route to emitters and SOT memories | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | confirming epitaxial growth and long-range crystalline order across the film | 1 | Supported | none | High |
| A-02 | the regularity of the stacking confirms the absence of structural… | 1 | Partially Supported | Minor | Medium |
| A-03 | EDX) elemental maps showing the distribution of Pt (blue) and… | 1 | Contradicted | Minor | High |
| A-04 | no additional peaks attributable to secondary phases such as PtTe… | 1 | Supported | none | Medium |
| A-05 | The root-mean-square roughness remains below 0.5 nm over a 5×5… | 1 | Partially Supported | Minor | Medium |
| A-06 | the PtTe2 grains adopt a preferred in-plane crystallographic orientation relative… | 1 | Supported | none | High |
| A-07 | the small residual compressive strain of approximately −0.37% attributed to… | 1 | Unsupported | Minor | Medium |
| A-08 | Using molecular beam epitaxy to grow PtTe2 films with single-monolayer… | 2 | Partially Supported | Major | Medium |
| B-01 | Reversing the applied field inverts the polarity of the emitted… | 1 | Supported | none | High |
| B-02 | The sign of the emission is the same for both… | 1 | Supported | none | High |
| B-03 | the magnetic contribution is isotropic and dominates the signal for… | 1 | Supported | none | High |
| B-04 | the THz emission is genuinely spin-current-driven and free of other… | 2 | Partially Supported | Minor | High |
| B-05 | broadband emission extending to approximately 3 THz for both stacks,… | 1 | Supported | none | Medium |
| B-06 | The emission scales linearly with pump power up to the… | 1 | Supported | none | High |
| B-07 | The absence of nonlinear rolloff also indicates that the PtTe2… | 2 | Unsupported | Minor | High |
| B-08 | these properties are also preserved while growing PtTe2 films on… | 1 | Cannot Evaluate | Minor | High |
| C-01 | The emission is weak but nonzero at 1 ML | 1 | Supported | none | Medium |
| C-02 | it is absent in the single-layer semiconducting phase | 2 | Partially Supported | Major | High |
| C-03 | turns on sharply at the semimetal transition near 2 ML | 2 | Partially Supported | Major | High |
| C-04 | reaches a broad maximum near 10 ML, and then decreases… | 2 | Supported | none | Medium |
| C-05 | the spintronic THz emission tracks the underlying electronic phase diagram… | 2 | Partially Supported | Major | Medium |
| C-06 | reaches a peak amplitude six times that of an equivalent… | 2 | Partially Supported | Major | High |
| C-07 | declining at larger thicknesses due to THz reabsorption in the… | 2 | Partially Supported | Major | Medium |
| C-08 | The data follow the standard ISHE thickness dependence cleanly | 1 | Partially Supported | Major | High |
| C-09 | This yields a spin relaxation length of lsf = 0.95… | 2 | Unsupported | Minor | Medium |
| C-10 | in good agreement with previously reported spin diffusion lengths in… | 1 | Partially Supported | Minor | High |
| C-11 | 10 ML of PtTe2 contains the same amount of Pt… | 1 | Supported | none | High |
| C-12 | The PtTe2 data, by contrast, already exceed the ISHE prediction… | 2 | Contradicted | Minor | High |
| C-13 | This excess emission above the ISHE prediction cannot be accounted… | 3 | Unsupported | Major | High |
| D-01 | This non-monotonic behavior is inconsistent with a bulk inverse spin… | 3 | Unsupported | Critical | Medium |
| D-02 | spin-momentum-locked topological surface states and a thickness-dependent interfacial Rashba splitting… | 3 | Unsupported | Critical | Medium |
| D-03 | First-principles calculations of the interfacial spin accumulation reproduce the experimental… | 2 | Partially Supported | Major | High |
| D-04 | demonstrating quantitative agreement across the full studied thickness range | 2 | Contradicted | Major | High |
| D-05 | As the thickness increases to 6 and 9 ML, this… | 2 | Unsupported | Major | Medium |
| D-06 | The bulk limit, shown in Fig. 4b, represents the endpoint… | 1 | Unsupported | Minor | High |
| D-07 | The magnitude of this interfacial peak grows monotonically from 3… | 2 | Partially Supported | Minor | High |
| D-08 | the strengthening of interfacial Rashba splitting — is quantified through… | 2 | Unsupported | Major | Medium |
| D-09 | The complex winding pattern, with vortex-like features distributed across the… | 2 | Unsupported | Minor | Medium |
| E-01 | it carries the highest room-temperature electrical conductivity of any known… | 1 | Partially Supported | Minor | Medium |
| E-02 | a spin Hall conductivity of 0.2–2 × 105 (h̄/2e)(Ω·m)−1 ,… | 1 | Partially Supported | Minor | Medium |
| E-03 | PtTe2 /Co bilayers have been shown to surpass optimized Pt/Co… | 1 | Supported | none | Medium |
| E-04 | strongly tilted Dirac cones that violate Lorentz invariance and give… | 1 | Partially Supported | Minor | High |
| E-05 | at the single-ML limit, a Lifshitz transition converts the material… | 1 | Supported | none | High |
| E-06 | The initial rise directly tracks the electronic phase evolution established… | 2 | Unsupported | Minor | Medium |
| F-01 | this limitation can be circumvented by exploiting the dramatic thickness-driven… | 3 | Partially Supported | Major | Medium |
| F-02 | thickness as a direct and physically transparent handle on spin-to-charge… | 2 | Partially Supported | Major | High |
| F-03 | thickness engineering of van der Waals semimetals as a new… | 2 | Partially Supported | Major | High |
| F-04 | The correspondence between the well-established electronic phase diagram of PtTe2… | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lin et al., Dimensionality-Mediated Semimetal-Semiconductor Transition in Ultrathin PtTe2 Films, Phys. Rev. Lett. 124, 036402 (2020) | full_text | confirmed |
| C-002 | Yan et al., Lorentz-violating type-II Dirac fermions in transition metal dichalcogenide PtTe2, Nature Communications 8, 257 (2017) | full_text | confirmed |
| C-003 | Tao et al., Self-consistent determination of spin Hall angle and spin diffusion length in Pt and Pd: The role of the interface spin loss, Science Advances 4, eaat1670 (2018) | full_text | confirmed |
| C-004 | Krishnia et al., Quantifying the large contribution from orbital Rashba–Edelstein effect to the effective damping-like torque on magnetization, APL Materials 12, 051105 (2024) | full_text | confirmed |
| C-005 | Seifert et al., Efficient metallic spintronic emitters of ultrabroadband terahertz radiation, Nature Photonics 10, 483 (2016) | full_text | confirmed |
| C-006 | Abdukayumov et al., Atomic-Layer Controlled Transition from Inverse Rashba–Edelstein Effect to Inverse Spin Hall Effect in 2D PtSe2 Probed by THz Spintronic Emission, Advanced Materials 36, 2304243 (2024) | full_text | confirmed |
| C-007 | Yadav et al., Highly Efficient Spintronic Terahertz Emitter Utilizing a Large Spin Hall Conductivity of Type-II Dirac Semimetal PtTe2, Nano Letters 24, 2376 (2024) | abstract | confirmed |
| C-008 | Xu et al., High Spin Hall Conductivity in Large-Area Type-II Dirac Semimetal PtTe2, Advanced Materials 32, 2000513 (2020) | abstract | confirmed |
| C-009 | Hao et al., Low-Temperature Eutectic Synthesis of PtTe2 with Weak Antilocalization and Controlled Layer Thinning, Advanced Functional Materials 28, 1803746 (2018) | abstract | confirmed |
| C-010 | Fu et al., Highly Organized Epitaxy of Dirac Semimetallic PtTe2 Crystals with Extrahigh Conductivity and Visible Surface Plasmons at Edges, ACS Nano 12, 9405 (2018) | abstract | confirmed |
| C-011 | Politano et al., 3D Dirac Plasmons in the Type-II Dirac Semimetal PtTe2, Phys. Rev. Lett. 121, 086804 (2018) | abstract | confirmed |
| C-012 | Thickness-Dependent Spintronic Terahertz Emission in Molecular Beam Epitaxy-Grown PtTe2: From Semiconductor to Type-II Dirac Semimetal, Nano Letters 26, 16592 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supporting Information (Figs. S1, S2, S6, DFT details, further STEM) is not part of v1 and there are no arXiv ancillary files. The journal version has a supplement record; the publisher page refused the fetch (HTTP 403) and it was not read.
- The journal version was read only as an abstract; it may already answer some points made here.
- Refs. 10, 13, 14, 15 and 16 were read as abstracts only. Refs. 9, 12, 17 and 21 and the outside source C-005 were read as preprints or accepted manuscripts.
- Values from figures were read from crops rendered at 350 dpi (about ±0.02×10⁻³ in Fig. 3). The refit and the impedance estimate are this review's own, with the stated assumptions.
- No raw data are available.
