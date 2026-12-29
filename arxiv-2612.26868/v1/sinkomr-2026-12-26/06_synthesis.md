# Review of "Resolving Grain-Boundary Migration Kinetics in Nanocrystalline Metals through Machine Learning"

| | |
|---|---|
| Paper | arXiv:2612.26868, v1 |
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

The paper presents a pipeline that segments and tracks grain boundaries (GBs) in in situ TEM videos of nanocrystalline Ni and Al under tension, and reports migration velocities for 5,518 tracks. The measured contrasts stand: Ni slows during holds and speeds up on reload (B-02), the Al velocities stay flat (B-04), the 200 nm Al film is faster than the 100 nm one (C-02), and geometry correlates weakly with velocity (C-05). The explanations are less secure. The Al comparison changes film thickness together with grain size, one film each, so the trend cannot be assigned to grain size (C-06). Tracking is validated on one Al-200 video only (A-11). The junction data are compatible with a geometric-constraint effect but do not test it (D-07).

**In plain language.** The authors built software that follows the borders between tiny metal crystals while a thin film is stretched inside an electron microscope. It shows that these borders move at different rates in different films. Why they differ is not settled, because the films differ in more than one way at once.

## 2. What the paper establishes

- Time-resolved boundary displacements can be extracted from these videos, with a 0.31 nm mean difference from manual tracing and 81% of frame-to-frame matches recovered on one Al-200 video (A-06, A-07, A-12). Global specimen motion is removed explicitly before migration is measured (A-08, in part).
- In one Ni film, velocity falls with strain rate in two successive holds and recovers on reload (B-02, B-03). Al velocities change little over their holds (B-04). Velocity rises during monotonic loading (B-01).
- The Al-200 film's boundaries move 1.7 to 2.3 times faster than the Al-100 film's (C-02).
- Curvature and length predict velocity poorly (C-05), consistent with the coarse-Ni annealing result it cites (C-08).
- Junction travel goes with angle change and with motion of the adjoining boundaries, the latter fading with distance (D-01, D-02, D-03, D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Grain size is not isolated in the Al comparison (C-06, E-01, A-02)

Al-100 and Al-200 differ in thickness (100 and 200 nm) and grain size (55 and 93 nm), with one specimen of each. Surface drag, stress or batch could order the velocities the same way. No strain carried by migration is estimated, so the data do not test whether boundary plasticity becomes negligible in coarse grains (E-01).

The grain sizes rest on tracing that is not shown (A-02). The Al-200 orientation map in Fig. 1e is a crop of Fig. 1d of Ref. [19], whose 200 nm film, annealed at 450 °C, had a mean grain size of 57 ± 30 nm [C-002]. The paper also refers to "the same specimens reported in Refs. [18, 19]" for stresses. If the tested Al-200 is that material, the contrast with Al-100 (55 nm) largely disappears, unless the grains had grown before tracing; if it is not, Fig. 1e does not show the tested film. Resolve with size histograms for the tested films, stating when they were traced, and with equal-thickness, replicated films of different grain size.

![Fig. 1e of the paper beside the region of Ref. [19]'s map that it matches](figures/fig1e_vs_ref19.jpg)

*Left, the 150 nm bar; right, the same area (white box) with a 500 nm bar. By the right-hand bar, the left one spans about 240 nm. Left from Fig. 1e of Yang et al., arXiv:2612.26868; right from Fig. 1d of Stangebye et al., Materialia 16, 101068 (2021), submitted manuscript on OSTI; both cropped, box added.*

#### I-2: The junction-constraint explanation is not tested (D-07, D-09)

No velocity is compared with any measure of constraint. The angle change per nm of junction travel (8.6, 3.4, 1.6°/nm) would arise from rotating shorter boundary arms, if the arm length scales with grain size. Derivation for a 120° junction with fixed arm ends: Sθ ≈ 1.22 D/ℓ radians, so the slope is 70/ℓ °/nm; for ℓ equal to half the grain size this is 8.8, 2.6 and 1.5°/nm. Slope × grain size is 138, 189 and 147°, with no trend. With tracked segment length as ℓ a trend remains (about 170, 85, 65°), so the outcome depends on the angle-measurement length, which is not given. Separately, the argument that fine grains have more of their network affected needs a similar influence length in all films, but Fig. 7c3 shows the correlation fading fastest in Ni and barely by 10 nm in Al-200, so the affected fractions cannot be compared (D-09). The abstract's wording is tentative ("could result"); Conclusion 3 says "as evidenced by".

#### I-3: Tracking accuracy is shown for one material only (A-11)

Manual validation covers one Al-200 video, and the tracked set is a minority of boundaries. In Ni the mean tracked segment (about 20 nm) exceeds the 16 nm grain size, whereas in Al it is under half the grain size; this points to selection or merged boundaries, and possible overlap of grains through the 100 nm film is not discussed. Fig. S4 shows Ni tracks without a manual comparison. Validate on Ni and Al-100 and compare segment lengths with hand tracing.

#### I-4: The Ni–Al difference cannot yet be called a material effect, or explained (B-05, B-06)

The Ni and Al films differ in grain size, stress level, hold duration and possibly grain structure, as well as element, with one Ni film. The two Al films behaving alike is some support, but does not reach Ni's grain size or stress. Homologous temperature and dislocation coupling are reasonable hypotheses, but no temperature series or dislocation observation tests them.

## 4. Minor and cosmetic points

- Velocity is |net displacement| divided by an interval that is never stated, so a still boundary reads above zero (A-10). Scale estimate (derivation, 0.31 nm as noise): 0.31 nm / 3.1 s = 0.10 nm/s, above every reported mean, so longer windows were presumably used. The Ni minimum of about 0.009 nm/s and the nearly stationary boundaries of Fig. 3d suggest a small floor; state Δt and calibration per set.
- "Increasingly mobile" (C-07) is supported only as faster motion; driving force was not measured, which the end of Sec. 4 leaves to further work.
- The Fig. 1e scale bar disagrees with that of the map it is cropped from (A-02, figure above).
- The Spearman values and slopes in the text on p.15 (0.53, 0.64, 0.69; 0.55, 0.58, 0.68) do not match Fig. 7c1 (0.47, 0.63, 0.70; 0.49, 0.58, 0.73) (D-04).
- Slopes below 1 can come from noise in junction position as well as physical lag (D-05).
- Fig. 3d's time axis reads 0–2 s; with 3.1 s sampling it is presumably minutes (A-07).
- Monotonic image-derived strain rates (about 1.2–1.9×10⁻⁵ s⁻¹) are 5 to 8 times below the nominal 10⁻⁴ s⁻¹; the stated agreement with specimen-averaged values is not shown (A-09).
- Curvature smoothing window scales with segment length, which can contribute to the κ–L trend (C-03).
- Segmentation accuracy is judged by eye only (A-04).
- Fig. 6a's Ni mean (about 0.029 nm/s) is about twice the Fig. 5 level (C-01).
- Cited statements that could not be checked: B-09, D-08, E-02.
- Two figures are both numbered S5. S2 cites Figs. 4b and 4c for cumulative distance, which is in Fig. 4a. "Similar correlation technique have been" (p.6) and "and Shaded regions" (Fig. 4 caption) need correction. Videos S1–S3 are not available on arXiv.

## 6. References

Read and supporting their use: [28], [34], [36], [30] (full text), [17], [37] in the mobility-size part only (abstracts). In part: [19] (grain size differs from this paper's Al-200; its map is the source of Fig. 1e, with a discrepant scale bar), [31], [32]. Not readable well enough to judge: [10], [18] (procedure and stresses), [33], [35], [38], and [37]'s junction mechanism. Records checked for the listed references with a DOI found; no notice reported.

## 7. Methods

Sound: explicit affine registration before measuring migration; a manual check of association and displacement; bootstrap intervals on junction statistics; full reporting of accepted-track counts and of the limits of track identity (S1, S2). Gaps: averaging window and calibration per data set (the floor appears small); validation for two of three materials; no still-boundary velocity; one film per condition with several variables changing together; no data or code statement.

## 8. What would settle the open questions

1. Al films of one thickness with different grain sizes, more than one each, with size histograms.
2. Manual validation on Ni and Al-100, and a statement of grain structure through the Ni film.
3. Junction analysis with stated arm length, expressed dimensionlessly, and a within-film velocity comparison by constraint.
4. Δt and pixel size per data set, and the unloaded video processed identically to give a velocity floor.
5. Ni–Al transients at matched grain size; temperature series with dislocation imaging.

There are no Critical findings; items 1 to 3 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-11: framework quantifies migration kinetics across thousands of tracks | established in part |
| A-12: over 5,500 GB tracks analysed | established |
| B-02: Ni velocity falls during holds and recovers on reload | established |
| B-04: Al velocity stays comparatively constant | established |
| B-05: kinetics during holds are material dependent | established in part |
| C-02: coarser Al film shows faster boundaries | established |
| C-05: weak correlation with curvature and length | established |
| C-06: velocity and distance increase with grain size in Al | established in part |
| D-07: reduced junction constraints could explain it | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film textures | 1 | Supported | — | Medium |
| A-02 | grain sizes | 1 | Cannot Evaluate | Major | Medium |
| A-03 | creep during hold | 1 | Supported | — | Medium |
| A-04 | centerlines follow GBs | 1 | Partially Supported | Minor | Medium |
| A-05 | fraction tracked | 1 | Supported | — | Medium |
| A-06 | temporal association accuracy | 1 | Supported | — | Medium |
| A-07 | displacement accuracy | 2 | Supported | — | Medium |
| A-08 | affine registration | 2 | Partially Supported | Minor | Medium |
| A-09 | image strain agreement | 1 | Cannot Evaluate | Minor | Medium |
| A-10 | noise reduction | 2 | Partially Supported | Minor | Medium |
| A-11 | framework capability | 2 | Partially Supported | Major | Medium |
| A-12 | track count | 1 | Supported | — | High |
| B-01 | monotonic acceleration | 2 | Supported | — | Medium |
| B-02 | Ni slows and rebounds | 2 | Supported | — | Medium |
| B-03 | exponential fits | 2 | Supported | — | Medium |
| B-04 | Al stays steady | 2 | Supported | — | Medium |
| B-05 | material dependence | 2 | Partially Supported | Major | Medium |
| B-06 | proposed causes | 2 | Unsupported | Major | Medium |
| B-07 | critical stress in Al | 1 | Supported | — | Medium |
| B-08 | Ni temperature study | 1 | Supported | — | Medium |
| B-09 | migration before slip | 1 | Cannot Evaluate | Minor | Low |
| B-10 | SFE and stress localisation | 1 | Supported | — | Medium |
| C-01 | velocity distributions | 1 | Supported | — | Medium |
| C-02 | coarser Al is faster | 2 | Supported | — | Medium |
| C-03 | curvature falls with length | 1 | Partially Supported | Minor | Medium |
| C-04 | segments and grain size | 1 | Supported | — | Medium |
| C-05 | weak geometry correlation | 2 | Supported | — | Medium |
| C-06 | grain-size trend | 2 | Partially Supported | Major | High |
| C-07 | higher mobility | 2 | Partially Supported | Minor | Medium |
| C-08 | Ni curvature literature | 1 | Supported | — | High |
| D-01 | angle change versus TJ travel | 2 | Supported | — | Medium |
| D-02 | slope values | 2 | Supported | — | Medium |
| D-03 | greater rearrangement in fine grains | 2 | Supported | — | Medium |
| D-04 | near-junction statistics | 1 | Contradicted | Minor | High |
| D-05 | boundary lags junction | 2 | Partially Supported | Minor | Medium |
| D-06 | decay with distance | 2 | Supported | — | Medium |
| D-07 | constraint explanation | 2 | Partially Supported | Major | Medium |
| D-08 | simulation precedent | 1 | Cannot Evaluate | Minor | Low |
| D-09 | fraction affected by drag | 2 | Unsupported | Major | Medium |
| E-01 | challenge to convention | 2 | Unsupported | Major | Medium |
| E-02 | simulation on local intensity | 1 | Cannot Evaluate | Minor | Low |
| E-03 | basis for models | 1 | Supported | — | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M.-R. He et al., Linking stress-driven microstructural evolution in nanocrystalline aluminium with grain boundary doping of oxygen, Nature Communications 7, 11225 (2016) | full_text | confirmed |
| C-002 | S. Stangebye et al., Grain growth of nanocrystalline aluminum under tensile deformation: A combined in situ TEM and atomistic study, Materialia 16, 101068 (2021) | full_text | confirmed |
| C-003 | A. Bhattacharya et al., Grain boundary velocity and curvature are not correlated in Ni polycrystals, Science 374, 189 (2021) | full_text | confirmed |
| C-004 | C. Qiu et al., Why grain growth is not curvature flow, PNAS 122, e2500707122 (2025) | full_text | confirmed |
| C-005 | S. L. Thomas et al., Reconciling grain growth and shear-coupled grain boundary migration, Nature Communications 8, 1764 (2017) | full_text | confirmed |
| C-006 | Y. Yang et al., Decoupling the effects of temperature and stress on grain growth in nanocrystalline Ni films, Acta Materialia 313, 122305 (2026) | abstract | confirmed |
| C-007 | Y. Su and J. Kacher, Influence of stacking fault energy and slip planarity on dislocation/grain boundary interactions in FCC metals, International Journal of Plasticity 204, 104778 (2026) | abstract | confirmed |
| C-008 | Z. Jiang et al., A convergence relationship between slip transmission and grain boundary migration in nanocrystalline nickel, Materials Characterization 178, 111295 (2021) | abstract | confirmed |
| C-009 | D. Farkas, S. Mohanty, J. Monk, Linear grain growth kinetics and rotation in nanocrystalline Ni, Physical Review Letters 98, 165502 (2007) | abstract | confirmed |
| C-010 | Z. Pan, G. Wei, F. Sansoz, Persistent polycrystalline grain-boundary plasticity at all grain sizes, Acta Materialia 323, 122963 (2027) | metadata | unverified |
| C-011 | M. Legros, D. S. Gianola, K. J. Hemker, In situ TEM observations of fast grain-boundary motion in stressed nanocrystalline aluminum films, Acta Materialia 56, 3380 (2008) | metadata | unverified |
| C-012 | G. B. Bizana and L. A. Barrales-Mora, Kinetics of grain boundary migration in nanosized Al polycrystals, Acta Materialia 260, 119261 (2023) | metadata | unverified |
| C-013 | Y. Yang et al., Grain boundary stability dictates the rate-limiting deformation process in nanocrystalline metals, Acta Materialia 321, 122746 (2026) | abstract | confirmed |
| C-014 | E. Izadi et al., Grain rotations in ultrafine-grained aluminum films studied using in situ TEM straining with automated crystal orientation mapping, Materials & Design 113, 186 (2017) | metadata | unverified |
| C-015 | C. Frost and S. G. Thompson, Correcting for regression dilution bias: comparison of methods for a single predictor variable, Journal of the Royal Statistical Society A 163, 173 (2000) | abstract | confirmed |
| C-016 | M. J. Patrick et al., Automated grain boundary detection for bright-field transmission electron microscopy images via U-Net, Microscopy and Microanalysis 29, 1968 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Videos S1–S3 were not available; nothing was judged from them.
- No raw data or code; values from plots were read by eye from 110–600 dpi renderings (about ±5%). The Fig. 1e match and bar comparison used the submitted manuscript of [19]; its published version was not opened.
- [10], [33], [35], [38] were reached only as records. [17], [18], [31], [32], [37] were read as abstracts. SSRN preprints of [17] and [31] were refused by the network policy. [19] and [34] were read as repository manuscripts and [36] as a preprint.
- [25] has no DOI and was not checked. Background references were checked for record only.
- Ad hoc checklist items P-15, P-16 and P-18 rest on unverified judgement.
