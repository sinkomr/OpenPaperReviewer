# Review of "Maraging of LPBF Ti-6242S investigated by tensile testing and correlative atom probe tomography and transmission electron microscopy"

| | |
|---|---|
| Paper | arXiv:2612.23523, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares as-built and 598 °C / 8 h aged LPBF Ti-6242S by tensile testing, APT, EBSD and TEM orientation mapping. The microstructural observations largely hold: solute-enriched lath boundaries before ageing, β precipitates at boundaries, junctions and inside laths after it, and a small rise in yield strength with a fall in tensile strength. The mechanical and crystallographic interpretations are weaker. The work-hardening plateau said to be higher after ageing is the elastic modulus (C-03). The slip-transfer analysis leaves out basal-to-prismatic pairs, which reach m′ ≈ 0.81 at the 63.26° boundary, above the paper's own 0.64 threshold (E-06). The most important reason for caution is that the reading of the tensile response rests on a plot that includes elastic loading.

**In plain language.** The authors heat-treated a 3D-printed titanium alloy and looked at it atom by atom. The pictures of what changed inside the metal are mostly convincing. The explanation of why it became less strong at the top end, and less able to stretch, is not yet demonstrated, and one graph and one geometric calculation need redoing.

## 2. What the paper establishes

- As-built material already has α′ lath boundaries enriched in Mo, Zr, Si and slightly Sn (A-03).
- Ageing produces Mo-rich β at boundaries, junctions and in parallel arrays inside α laths (B-01, B-04).
- Over three tests each, UTS falls by about 105 MPa and YS rises by about 30 MPa; the UTS minus YS interval drops from 219 to 83 MPa; the aged specimen analysed reaches its load maximum at lower stress (C-01, C-04, C-05).
- KAM is clearly lower after ageing (D-02), and Zr, Mo and Si segregate at an aged α/α boundary (E-02, E-10).
- The same-needle orientation-mapping and APT correlation is a well-executed method, with its misregistration and phase-overlap limits stated. All six tensile curves are shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The work-hardening plateau is elastic loading (C-03)

Fig. 7c shows θ flat at ≈118 GPa (aged) and ≈111 GPa (as-built) up to ≈1050 and ≈850 MPa. The test-3 moduli in Table 2 are 118 and 110 GPa. The Methods say θ was computed against true plastic strain; the plotted curves cannot have been. The higher aged plateau is a higher modulus reading and a later onset of yield, not more work hardening. The later onset also keeps the aged curve higher from ≈850 to ≈1190 MPa. Above ≈1190 MPa the aged θ is the lower of the two. Replotting θ against plastic strain for all six tests would resolve it.

![Fig. 7c: flat θ near 110-120 GPa from zero stress](figures/fig7c_crop.png)

*What to look at: the two flat levels, equal to the elastic moduli, starting at zero stress. From Fig. 7c of Kim et al., arXiv:2612.23523v1; CC BY-NC-ND 4.0; cropped from the figure, otherwise unchanged.*

### 3.2 Major

#### I-2: Slip-transfer analysis omits the best-aligned pairs (E-06, E-07)

Table 3 reports basal-basal and prismatic-prismatic m′ only. For the ideal 63.26° relation these are 0.475 and 0.474, as tabulated, but basal-prismatic pairs give 0.81 (calculation in 07_verification.md). The statement holds for like-to-like transfer only. The link to limited ductility (E-07) then lacks its geometric premise and has no deformation or fracture observation.

#### I-3: "Predominant" boundary type rests on a small sample (E-05)

Four of seven interfaces in two needles. The EBSD maps already collected could give the population.

#### I-4: The boundary-chemistry comparison is not secured (E-08)

Two boundaries, no uncertainties, no boundary planes. The data in Fig. 11a differ from the GB2 profile of Fig. 10b that they should represent (Zr matrix level 2.28 vs ≈1.6 at.%; highest Mo points ≈1.3 vs ≈1.7), and the five-region averaging named in the Methods does not explain it as described. That misorientation alone does not fix segregation is expected from earlier work on carbon in ferrite [C-002].

#### I-5: The strengthening balance and tensile mechanism are not quantified (D-01, D-04, F-01)

No term (precipitation, lath boundaries, dislocations, solid solution) is estimated, lath density is not measured, and the matrix change in solutes is mostly in Mo. A measured-input strengthening estimate is needed.

#### I-6: Elongation scatter attributed to precipitates without evidence (D-05)

Three tests, one low value, no fractography; process defects are an open alternative.

#### I-7: As-built β embryo and its thermal-cycling origin (A-04, A-05)

A ≈5 at.% Mo region is shown, not its crystal structure. Segregation could also arise in the first cooling; no build-height or top-layer control separates the two.

#### I-8: Precipitate shape (B-03)

The tabulated axes give b/a = 0.26-0.60: these are triaxial, plate- to lath-like bodies rather than oblate ellipsoids, and only three are quantified.

## 4. Minor and cosmetic points

- E-01: text says 5.5 at.% Zr at the aged boundary; Fig. 3e shows ≈2.6.
- E-04: "angles cluster between 63.34° and 64.84°" omits three of seven entries in Table 3; a 1.90° interface is listed despite a 5° threshold.
- E-11: 57.42° about [1 0 -1 1] appears to be the {10-11} twin relation about ⟨1 -2 1 0⟩.
- B-06: Si is called poorly soluble in β, but β holds far more Si than α.
- B-07: intragranular β has ≈16 at.% Mo against ≈13 at.% at boundaries, not "similar".
- B-02: aged precipitate arrays are compared with striations in an as-built image.
- D-03: matrix Si is not markedly lower in the pair of profiles cited.
- C-02: the modulus increase is within scatter.
- E-03: the "twin boundary" has no crystallographic identification.
- E-09: excesses are fits without uncertainty, in at.%·nm.
- A-01: the values cited from [14] could not be checked; [14] has a corrigendum.
- Reference [11] could not be located (Crossref title search and one web search).

## 6. References

[41] supports its use. [19] supports α′ decomposing to α + β on heat treatment; its abstract does not show the precipitate sites it is also cited for. [14] and [89] could not be read beyond abstract or record. [14]'s abstract reports that direct ageing raised strength in LPBF Ti-6242, opposite in sign to the UTS change here; the paper would benefit from discussing this.

## 7. Methods

Tensile replication, the same-site correlation and identical EBSD processing are sound. Gaps: θ plotted including elastic strain; one example per APT phenomenon without statistics; m′ restricted to same-family pairs; no uncertainties on derived APT quantities; build orientation and surface finish unstated; data only on request.

## 8. What would settle the open questions

1. θ against true plastic strain for all six tests (resolves the Critical finding).
2. Full m′ matrices with Schmid factors from the measured orientations.
3. Profiles behind Fig. 11 with uncertainties and boundary planes.
4. Lath width, precipitate statistics and a strengthening estimate.
5. Fractography and more tensile specimens.
6. Diffraction of the as-built Mo-rich feature and a top-layer control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: as-built boundary segregation | established |
| A-04: β embryo | established in part |
| A-05: origin in thermal cycling | established in part |
| B-01: three β precipitate sites | established |
| B-03: oblate ellipsoid shape | established in part |
| B-04: parallel arrays | established |
| C-01: YS up, UTS down | established |
| C-03: higher aged work-hardening rate | contradicted |
| C-04: earlier Considère point | established |
| D-01: strengthening balance | established in part |
| E-05: predominant 63.26° boundary | established in part |
| E-06: unfavourable slip transfer | established in part |
| E-08: segregation not fixed by misorientation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reported prior LPBF strength | 1 | Cannot Evaluate | Minor | Low |
| A-02 | As-built basket-weave α′ | 1 | Supported | — | High |
| A-03 | As-built boundary segregation | 2 | Supported | — | Medium |
| A-04 | Mo-rich feature is a β embryo | 2 | Partially Supported | Major | Medium |
| A-05 | Origin in repeated thermal cycling | 2 | Partially Supported | Major | Medium |
| B-01 | Three β precipitate sites | 1 | Supported | — | High |
| B-02 | Arrays align with as-built striations | 2 | Unsupported | Minor | High |
| B-03 | Oblate ellipsoid shape | 2 | Partially Supported | Major | High |
| B-04 | Parallel arrays | 1 | Supported | — | Medium |
| B-05 | Zr gradient and Si enrichment in large β | 1 | Supported | — | Medium |
| B-06 | Si poorly soluble in β | 2 | Contradicted | Minor | High |
| B-07 | Similar Mo, Si in intragranular and boundary β | 1 | Partially Supported | Minor | Medium |
| B-08 | Mo diffuses fast in α-Ti | 1 | Supported | — | Medium |
| C-01 | YS up, UTS down | 1 | Supported | — | High |
| C-02 | Modulus increases on ageing | 2 | Unsupported | Minor | Medium |
| C-03 | Higher aged work-hardening rate | 2 | Contradicted | Critical | High |
| C-04 | Earlier Considère point | 1 | Supported | — | Medium |
| C-05 | UTS − YS interval | 1 | Supported | — | High |
| D-01 | Strengthening balance | 2 | Partially Supported | Major | High |
| D-02 | Lower KAM, recovery | 1 | Supported | — | Medium |
| D-03 | Matrix Mo and Si depletion | 1 | Partially Supported | Minor | Medium |
| D-04 | Fine laths preferentially removed | 2 | Unsupported | Major | High |
| D-05 | Elongation scatter from precipitates | 2 | Unsupported | Major | High |
| E-01 | Zr level at aged boundary | 1 | Contradicted | Minor | High |
| E-02 | Segregation at an α/α boundary | 1 | Supported | — | High |
| E-03 | Twin boundary with minor Zr | 2 | Unsupported | Minor | High |
| E-04 | Misorientation angle cluster | 1 | Contradicted | Minor | High |
| E-05 | 63.26° boundary predominant | 2 | Partially Supported | Major | High |
| E-06 | Unfavourable slip transfer | 2 | Partially Supported | Major | High |
| E-07 | Boundary geometry limits ductility | 2 | Unsupported | Major | High |
| E-08 | Segregation not fixed by misorientation | 2 | Partially Supported | Major | Medium |
| E-09 | Comparable total excess | 1 | Partially Supported | Minor | Medium |
| E-10 | Segregation at GB2 and GB6 | 1 | Supported | — | Medium |
| E-11 | Rotation axes in Table 3 | 1 | Contradicted | Minor | Medium |
| F-01 | Mechanistic description | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bayerschen, McBride, Reddy, Böhlke, Review on slip transmission criteria in experiments and crystal plasticity models, J. Mater. Sci. (2015), doi:10.1007/s10853-015-9553-4 | full_text | confirmed |
| C-002 | Herbig, Raabe, Li, Choi, Zaefferer, Goto, Atomic-scale quantification of grain boundary segregation in nanocrystalline material, Phys. Rev. Lett. 112, 126103 (2014), doi:10.1103/PhysRevLett.112.126103 | abstract | confirmed |
| C-003 | Fan, Yang, Effects of direct aging on near-alpha Ti-6Al-2Sn-4Zr-2Mo (Ti-6242) titanium alloy fabricated by selective laser melting (SLM), Mater. Sci. Eng. A 788, 139533 (2020), doi:10.1016/j.msea.2020.139533 | abstract | confirmed |
| C-004 | Fan, Yang, Corrigendum to Effects of direct aging on near-alpha Ti-6242 titanium alloy fabricated by selective laser melting, Mater. Sci. Eng. A 795, 139938 (2020), doi:10.1016/j.msea.2020.139938 | metadata | unverified |
| C-005 | Fleißner-Rieger, Pfeifer, Jörg, Kremmer, Brabetz, Clemens, Mayer, Selective laser melting of a near-α Ti6242S alloy for high-performance automotive parts, Adv. Eng. Mater. 23, 2001194 (2021), doi:10.1002/adem.202001194 | abstract | confirmed |
| C-006 | Xu, Shang, Zhou, Wang, Chen, Wang, Liu, Liu, A first-principles study of the diffusion coefficients of alloying elements in dilute α-Ti alloys, Phys. Chem. Chem. Phys. 18, 16870 (2016), doi:10.1039/c6cp01899h | abstract | confirmed |
| C-007 | Hémery, Nizou, Villechaise, In situ SEM investigation of slip transfer in Ti-6Al-4V: Effect of applied stress, Mater. Sci. Eng. A 709, 277 (2018), doi:10.1016/j.msea.2017.10.058 | metadata | unverified |

## Appendix C: Limits of this review

[14], its corrigendum and [89] were not read beyond abstract or record. Most of the paper's references were not opened or record-checked. No raw data were available; values read from figures carry about ±0.1-0.2 at.%. The m′ calculations use ideal orientations, since measured ones are not reported. No supplementary material exists. The benchmark items on APT distortion and Kocks-Mecking practice are unverified judgement.
