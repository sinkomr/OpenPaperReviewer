# Review of "Stabilizing Magnetic Bubble Domains in Epitaxial 2D Magnet/Topological Insulator Heterostructures through Interfacial Interactions"

| | |
|---|---|
| Paper | arXiv:2603.24055v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material that the paper refers to was not available.

## 1. Summary

The paper images an MBE-grown Fe3GeTe2/Bi2Te3 film, transferred to an X-ray membrane, and reports bubble domains after zero-field cooling that it attributes to the Bi2Te3 interface. The images do show irregular sub-micrometre reversed domains at 75-165 K and an ordinary reversal sequence. The attribution is not established: no film without Bi2Te3 was imaged, and no calculation without the interfacial terms is shown. The zero-field-cooled states are also strongly net-magnetised in the paper's own data, which points to a bias field during cooling, a known way to get isolated domains instead of stripes [C-003]. Several statements about the simulations disagree with Fig. 4.

**In plain language.** The researchers photographed tiny magnetic spots in a very thin layered film. The spots are there, but the study does not show that the layer underneath causes them. The measurements suggest the film may have been cooled in a small stray magnetic field, which could produce spots like these on its own.

## 2. What the paper establishes

- Large-area transfer of an MBE-grown FGT/Bi2Te3 film to a membrane, with ferromagnetism surviving (A-01; A-02 and A-03 in narrower form), and element-specific imaging of it.
- Regions with one to five copies of the film, with saturated XMCD amplitude linear in the number (B-04).
- A field-driven reversal through non-uniform states between about 40 and 60 mT at 165 K (B-06).
- Irregular reversed domains of median equivalent diameter about 0.2 µm after nominal zero-field cooling (B-01 in narrower form, B-10).
- In the calculation: moments on Fe only, a symmetry-allowed net interfacial DMI, and reversal fields that depend on D (D-01, D-02, D-09).
- The thin-flake statement of the literature comparison (C-02) and the framing (C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The interface is not shown to cause the domain phase (C-04, D-10, D-04, D-05, D-11, C-06)

Every imaged region is a copy of the same film with the same interface, so similarity across folds and temperatures cannot say what sets the texture (C-04). No FGT without Bi2Te3 was measured. On the theory side the main text shows no phase diagram without DMI, or with the anisotropy of isolated FGT (Fig. S13 and S.I.X were not available), so no "shift" is demonstrated (D-10, D-04, D-11), and no anisotropy value is given at all (D-05, Cannot Evaluate). The computed D of 0.15 mJ/m² is close to the 0.12 mJ/m² that ref. 27 took, as a lower-bound estimate, for exfoliated FGT without a topological insulator [C-003], and zero-field bubble states have been reported in such flakes of about 15-25 nm [C-001, C-002]. Thinner exfoliated flakes show no domains, but that comparison also changes oxidation, probe and growth [C-003, C-004], so it does not isolate Bi2Te3. The proposed superlattice route rests on the same attribution (C-06). Resolution: STXM on MBE FGT without Bi2Te3 under the same protocol, and simulations with D = 0.

### 3.2 Major

#### I-2: The zero-field-cooled states carry a large net magnetisation (B-11, B-01, C-05)

In Fig. 3a the ZFC starting points sit 0.6-0.85 of the way from the lower to the upper remanent level. The minority-domain area fraction in the ZFC maps of Fig. 3e is 0.13-0.34, which gives M/Ms of about +0.3 to +0.7 at all three temperatures. A film demagnetised in zero field would be expected near zero. The field comes from rotated permanent magnets and no residual value is given. The same figure shows a uniform state at 0 mT after saturation, so the summary's insensitivity to "magnetic-field history" does not hold (C-05).

![XMCD hysteresis loops for one to five folds, with zero-field-cooled starting points well above loop centre](figures/fig3a.png)

*Look at the short branch that starts at 0 mT in each loop, and at the nearly saturated values at 0 mT on the outer branches. From Fig. 3a of T. M. J. Cham et al., arXiv:2603.24055v1; cropped and resampled.*

Resolution: measure and null the residual field, degauss, repeat, and show remanent images.

#### I-3: Comparison with exfoliated FGT omits contrary results (C-01)

The paper says exfoliated flakes give stripes after ZFC and bubbles only under field or after field cooling. Its own ref. 24 reports zero-field-stabilized bubbles in 20 nm FGT [C-001], and the preprint of that work reports them after zero-field cooling for about 15-25 nm, with stripes dominating above 35 nm [C-002]. Ref. 27 also finds ZFC stripes in thicker regions [C-003], so the narrower statement that thicker flakes show ZFC stripes holds.

#### I-4: Folded regions are not a superlattice or a thickness series (A-04, B-02, B-03, B-05)

The paper calls the regions folds, but the film carries a 10 nm Te cap, so n folds are n separated copies, possibly with alternating orientation, not [FGT/Bi2Te3]n repeats and not FGT of n times the thickness (A-04). A saturated amplitude linear in n cannot show columnar domains or coupling (B-05). Domain analysis covers only n = 1-3 (B-02). No areal density is reported, and in the paper's own maps the minority area fraction roughly doubles from n = 1 to 3 (B-03).

#### I-5: The segmentation cannot be checked (B-08, Cannot Evaluate)

Noisy images are smoothed twice and thresholded by eye, and the main text gives no parameters, null test or robustness check; it refers to S.I.VII-IX, which were not available. The smallest counted domains are a few pixels.

#### I-6: The DFT cell compresses Bi2Te3 by about 7 % (D-03)

The cell uses a = 4.00 Å for both materials. The paper's ref. 39 measures about 3.90 Å for FGT and 4.30 Å for Bi2Te3 in this epitaxial system [C-005]; ref. 10 gives 3.985 Å for FGT [C-007], so the strain falls mainly on Bi2Te3. The DMI value carries no uncertainty or strain study.

#### I-7: Statements about the simulations disagree with Fig. 4 (D-06, D-07, D-08)

Fig. 4d shows bubbles, not stripes, at the largest exchange stiffness; its stripes lie at low anisotropy or low exchange, which does not match stripes where "exchange or anisotropy strongly outweighs" DMI (D-06). In Fig. 4e the sweeps for D = 0.10 and 0.16 mJ/m² start uniformly magnetised, not in a zero-field bubble state (D-07). The snapshots at the σ(Mz) peaks show one to about nine large domains; for an up/down pattern σ is set by the mean magnetisation (D-08).

## 4. Minor and cosmetic points

- Raw MCD loops on a sloping background do not show squareness or 100 % remanence (A-02).
- "No degradation" rests on a comparison of two techniques at different temperatures (A-03).
- No stripes is shown at 165 K only in the available material (B-07); size "no dependence" has unknown counts (B-09).
- A 40 nm step limits image resolution to about 80 nm, not 20 nm (B-12).
- Priority for 6.4 nm could not be checked (C-03); the intact surface state is not demonstrated (D-12).
- Text cites Fig. 2f-h (no such panels); Fig. 3d caption says 160 K, axis 165 K; references 35 and 36 repeat 11 and 12.

## 6. References

Ref. 24 contradicts one use and supports another. Refs. 4, 10 and 26 support their use; 25, 27, 38 and 39 support it in part. Ref. 29 was read only as an abstract. Refs. 31-34 had their records checked but were not read.

## 7. Methods

Element-specific imaging with a full field sweep is a sound choice, and the transfer route is useful. Gaps: zero-field state not verified; no control film; segmentation not checkable; DFT cell strongly strained; no micromagnetic methods in the Methods section; no data, code or supplement available.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical issue.

1. STXM on MBE FGT of the same thickness and composition without Bi2Te3.
2. Verified zero field (measured, degaussed), repeated cool-downs, remanent images.
3. Simulations and DFT with and without the interfacial terms (D = 0; K for isolated FGT).
4. Cross-section of a folded region; domain analysis for n = 4, 5 with densities.
5. Null and robustness tests of the segmentation; release of raw images and inputs.
6. DFT strain study.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ZFC bubble domains 75-165 K | established in part |
| B-02: same across n = 1-5 | established in part |
| C-01: exfoliated flakes give ZFC stripes | established in part |
| C-04: interface dictates morphology | not established |
| D-03: interfacial DMI of about 0.15 mJ/m² | established in part |
| D-05: Bi2Te3 modifies the anisotropy | not established |
| D-10: interface shifts the phase space to bubbles | not established |

D-05 could not be evaluated from the material available.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sharp interfaces | 1 | Supported | none | Medium |
| A-02 | MCD: perpendicular anisotropy and Tc | 1 | Partially Supported | Minor | Medium |
| A-03 | Transfer preserves properties | 2 | Partially Supported | Minor | Medium |
| A-04 | Folds as superlattice repeats | 2 | Partially Supported | Major | Medium |
| B-01 | ZFC bubble domains 75-165 K | 2 | Partially Supported | Major | Medium |
| B-02 | Same phase across n = 1 to 5 | 2 | Partially Supported | Major | Medium |
| B-03 | No change in size or density | 2 | Partially Supported | Major | Medium |
| B-04 | Amplitude linear in n | 1 | Supported | none | High |
| B-05 | Columnar bubbles and interlayer coupling | 2 | Unsupported | Major | High |
| B-06 | Field-driven evolution | 1 | Supported | none | High |
| B-07 | No stripe domains | 2 | Partially Supported | Minor | Medium |
| B-08 | Reliable domain identification | 2 | Cannot Evaluate | Major | Medium |
| B-09 | No systematic dependence of sizes | 2 | Partially Supported | Minor | Medium |
| B-10 | Diameter of order 100 nm | 1 | Supported | none | Medium |
| B-11 | Zero-field cooling | 2 | Unsupported | Major | Medium |
| B-12 | Resolution | 1 | Partially Supported | Minor | High |
| C-01 | Exfoliated FGT: ZFC stripes only | 2 | Partially Supported | Major | Medium |
| C-02 | No domains below 15 nm | 1 | Supported | none | Medium |
| C-03 | First ZFC bubbles in 6.4 nm FGT | 2 | Cannot Evaluate | Minor | Low |
| C-04 | Interface dictates morphology | 3 | Unsupported | Critical | High |
| C-05 | Insensitive to field history | 2 | Contradicted | Major | High |
| C-06 | Route to superlattice spin textures | 3 | Unsupported | Major | Medium |
| C-07 | Open question addressed | 1 | Supported | none | Low |
| D-01 | Moments on Fe only | 1 | Supported | none | High |
| D-02 | Layer-resolved DMI | 1 | Supported | none | Medium |
| D-03 | DMI value | 2 | Partially Supported | Major | Medium |
| D-04 | DMI sufficient for chiral bubbles | 2 | Unsupported | Major | Medium |
| D-05 | Anisotropy modified | 2 | Cannot Evaluate | Major | High |
| D-06 | Where stripes and bubbles lie | 2 | Contradicted | Major | Medium |
| D-07 | Sweep starts from bubble state | 2 | Contradicted | Major | High |
| D-08 | Sigma peak means dense bubbles | 2 | Contradicted | Major | Medium |
| D-09 | Peak position depends on DMI | 1 | Supported | none | Medium |
| D-10 | Interface shifts the phase space | 3 | Unsupported | Critical | High |
| D-11 | Same interactions control field evolution | 2 | Unsupported | Major | Medium |
| D-12 | Surface state and hybridisation | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Wang et al., Characteristics and temperature-field-thickness evolutions of magnetic domain structures in van der Waals magnet Fe3GeTe2 nanolayers, Appl. Phys. Lett. 116, 192403 (2020) | abstract | confirmed |
| C-002 | H. Wang et al., Direct observations of chiral spin textures in van der Waals magnet Fe3GeTe2 nanolayers, arXiv:1907.08382 (2019) | full_text | confirmed |
| C-003 | M. T. Birch et al., History-dependent domain and skyrmion formation in 2D van der Waals magnet Fe3GeTe2, Nat. Commun. 13, 3035 (2022) | full_text | confirmed |
| C-004 | Z. Fei et al., Two-dimensional itinerant ferromagnetism in atomically thin Fe3GeTe2, Nat. Mater. 17, 778 (2018) | full_text | confirmed |
| C-005 | B. M. Goff et al., Scanning tunneling microscopy study of epitaxial Fe3GeTe2 monolayers on Bi2Te3, arXiv:2303.10113 (2023) | full_text | confirmed |
| C-006 | Z. Li et al., Full-film dry transfer of MBE-grown van der Waals materials, arXiv:2502.16353 (2025) | full_text | confirmed |
| C-007 | W. Zhou et al., Tuning the Curie temperature of a two-dimensional magnet/topological insulator heterostructure to above room temperature by epitaxial growth, Phys. Rev. Mater. 7, 104004 (2023) | full_text | confirmed |
| C-008 | B. Ding et al., Observation of magnetic skyrmion bubbles in a van der Waals ferromagnet Fe3GeTe2, Nano Lett. 20, 868 (2020) | full_text | confirmed |
| C-009 | A. Chakraborty et al., Magnetic Skyrmions in a Thickness Tunable 2D Ferromagnet from a Defect Driven Dzyaloshinskii-Moriya Interaction, Adv. Mater. 34, 2108637 (2022) | full_text | confirmed |
| C-010 | M. T. Birch et al., Control of stripe, skyrmion and skyrmionium formation in the 2D magnet Fe3-xGeTe2 by varying composition, 2D Mater. 11, 025008 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material (S.I.I-X, Figs. S1-S15) was supplied or found in the arXiv posting.
- Refs. 24, 4, 25, 39 and 10 were read as preprints; the published full text of ref. 24 was not opened and its preprint differs in title and in the Néel/Bloch assignment.
- Ref. 29: abstract only. Refs. 31-34 and background references not read.
- Values from figures (ZFC starting points, area fractions, component counts, coercive fields, simulation start values) are my readings of the posted PDF, not the authors' data.
- The literature search for prior work was limited.
