# Review of "Localized corrosion resistance of ultrafine-grained austenitic steel 321 obtained by Rotary Swaging: The role of annealing conditions"

| | |
|---|---|
| Paper | arXiv:2611.23160v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper swages a commercial 321 steel rod from 20 to 6 mm without cooling, anneals it, and measures structure, strength and electrochemical corrosion at the surface and centre. The structural and mechanical results largely stand: more martensite after swaging, about 1.6 GPa tensile strength, reversion of martensite by 650 °C, and softening with recrystallization. The corrosion conclusions are much weaker than written. There is no coarse-grained data for general or pitting corrosion, so "unaffected by swaging" has no comparison. The central intergranular-corrosion index K differs between the text, Fig. 15 and the DLEPR curves of Fig. 14, and the swaged and coarse-grained curves were reversed at different potentials. The direction of the loss against coarse-grained steel is visible in the curves; its size is not settled. The proposed causes (TiC nanoparticles, martensite relative to ECAP steel, grain-boundary free energy) are not demonstrated, and one rests on a comparison that the cited ECAP study does not support. The most important reason is that the numbers carrying the corrosion story cannot be reconciled with each other.

**In plain language.** The authors hammered a stainless-steel rod into a much finer, stronger material and then heated it. The strength results are believable. The claims about how this changes its resistance to corrosion are not yet solid, because some key comparisons are missing and some numbers disagree with the paper's own graphs. The explanations offered for the changes have not been tested.

## 2. What the paper establishes

- Swaging raises the ferromagnetic (martensite plus ferrite) content (A-01) and gives a submicron structure at the centre (A-03).
- UTS 1580 MPa and about 4 % elongation (B-01); hardness up and ductility down at 450–550 °C (B-03).
- Martensite reverts mainly between 550 and 650 °C (A-06).
- After swaging the surface layer has twice the active-dissolution peak of the centre (C-02); Tafel rates barely separate the two (C-03).
- A surface–centre potential difference of roughly 35–50 mV appears after 700–800 °C (C-07).
- Supported only in narrower form: the hardness minimum is 1–2 mm below the surface (B-02); swaged specimens show much more reactivation current than coarse-grained steel in the curves shown (E-01).

Sound practice: separate surface and centre windows with an entire-area check, full-diameter hardness traverses, and two independent methods for martensite content.

## 3. Main problems

### 3.1 Critical

#### I-1: No coarse-grained reference for general or pitting corrosion (C-01, D-01)

Table 3 and Figs. 9–13 hold only swaged and annealed-swaged states. "Largely unaffected by the RS processing" needs the as-received steel measured the same way. Resolve with Tafel and pitting tests on the starting bar.

#### I-2: The pitting index does not show the claimed loss at 450–550 °C (D-02)

Fig. 13c: imin/i0 is 0.247 as swaged, 0.260 at 450, 0.233 at 500 and 0.236 at 550 °C. Higher is read as worse, so two of the three are slightly better and the third within about an error bar.

#### I-3: TiC nanoparticles are not shown, and are not shown to cause the corrosion changes (A-05, F-02, D-05)

The only evidence is EDS maps at 550 °C (Fig. 6, credited to the earlier study [40]) of Ti-rich particles about 2–11 µm long, comparable with primary Ti(C,N) already present, with no before-annealing map. The image label gives 0.1 % Ti against 0.49 % in Table 1. Fig. 15 has K already high at 300–350 °C (surface 0.089), below the claimed precipitation range. A different study reports nanosized TiC at 475 °C in another swaged Cr–Ni–Ti steel [C-002, abstract], so the hypothesis is reasonable; it needs TEM with diffraction and particle statistics against K.

#### I-4: Martensite does not explain the gap with ECAP steel (F-01)

The preprint of the cited ECAP study [C-001] reports a BCC (α+δ) fraction of 5.9–7.7 % after pressing at 150 °C and up to 17.4 % at 450 °C, with K of 1.6–3.3 × 10⁻⁴ throughout. This rod holds about 12 % ferromagnetic phase (11 % centre, 22 % near surface). The 150 °C steels hold less, as the authors could point out, but the 17.4 % steel holds more than the rod centre and still has K = 2.2 × 10⁻⁴ against 10⁻³ or more here. The published version was not opened. Heat, solution treatment and scan protocol differ, and any could matter.

#### I-5: Grain-boundary free energy is invoked but not measured (F-03)

No boundary energy, defect density or diffusivity is measured or modelled, so it is not shown that the term is "necessary".

### 3.2 Major

#### I-6: The intergranular-corrosion numbers disagree with each other (E-02, E-05, E-06, E-03, E-04)

For the rod centre, the Fig. 14b curves give area ratios of 0.022, 0.026, 0.031, 0.031, 0.021, 0.020 at 450–700 °C (computed here from the vector paths), while Fig. 15 gives 0.086, 0.043, 0.082, 0.030, 0.045, 0.019 with ±0.01 bars. The 450 °C curve lies close to the unannealed one, yet Fig. 15 puts their K some forty times or more apart. No ratio of areas or peaks taken from these curves closes that gap. The curves may be single examples and Fig. 15 a mean, but the paper does not say. For the swaged state the text gives K = 3.2 (full), 13.9 (surface) and 2.7 (centre) × 10⁻³ against 1.7, 2.1 and 1.1 × 10⁻³ plotted; the error bars cover much of this, but then also the surface–centre difference. In Fig. 14a the curve labelled surface gives a lower ratio (0.018) than the curve labelled centre (0.022), and the unannealed "centre" curve of Fig. 14b coincides with that surface curve. Consequently the size of the loss at 450–550 °C, the surface/centre contrast and the recovery at 700–800 °C are unsettled. Fig. 15 also has its highest surface value at 350 °C, which the text does not discuss.

#### I-7: Swaged and coarse-grained scans reverse at different potentials (E-01, E-09)

The Methods state −0.55 to 1.2 V. All swaged curves reverse at 0.5 V; the coarse-grained curve goes to 1.2 V, and over that whole scan its area ratio is about 0.010, above the swaged entire-area curve (0.007). The plotted coarse-grained value of 2 × 10⁻⁴ needs the current above about 1 V left out, which is plausibly right but not stated. Below 0.5 V the swaged steel clearly reactivates more.

![DLEPR curves of Fig. 14](figures/fig14_dlepr.png)

*Compare the vertex of the black coarse-grained curve (1.2 V, panel a) with the swaged curves (0.5 V); the leader lines for surface and centre in panel a; and the 450 °C and unannealed (dotted) curves in panel b. From Fig. 14 of Nokhrin et al., arXiv:2611.23160v1; cropped and resized.*

#### I-8: Cross-study ECAP comparison (E-07)

The numerical gap is large, but the two studies differ in heat, pre-treatment and scan window.

#### I-9: Surface and centre, and general-corrosion statements (C-04, C-05)

The surface has the higher active peak in polarization, but no higher Tafel rate, and the DLEPR data do not show it to be worse. "General corrosion rate does not change" holds at the surface; centre jcorr halves (0.12 to 0.06 mA/cm²), and the uncertainty is given as both 0.01 and 0.1–0.15 mA/cm².

#### I-10: Conclusion values (B-04)

Peak hardness is 5.04 GPa at 500 °C, not 4.3–4.4; UTS rises only at 450 °C.

#### I-11: Pitting at 700–800 °C (D-04)

At 750–800 °C the current index is below the swaged value; at 700 °C it equals it.

#### I-12: No annealing condition giving a good combination is named (B-05)

At 650–700 °C the data show UTS 1080–1315 MPa and K below the 0.11 criterion, but K is about ten times the swaged value, and the paper neither names this condition nor states targets.

## 4. Minor and cosmetic points

- A-02, A-04, A-08, A-09: homogeneity, radial martensite values, grain-size ratio and self-heating are asserted without quantitative support.
- A-07: recrystallization is seen at 650 °C, not only 700 °C.
- B-02: surface and centre hardness are equal (3.99 and 3.96 GPa); the soft ring is 1–2 mm below the surface, as p.17 says and the Abstract does not.
- B-06: the compression-yield Hall–Petch fit has R² = 0.68, not 0.92–0.99.
- D-03: the drop at 800 °C is 30 % (Fig. 13c) or about 40 % (Fig. 13b), not 58–60 %.
- E-04: the quoted mean K (3.2 × 10⁻³) is not the plotted one (1.7 × 10⁻³), and the coarse-grained value is given two ways.
- C-06: surface jacr is not a smooth decrease. C-08: centre Ecorr falls, not rises. C-09: the rate formula omits valence; Table 3 implies n = 3 (n = 2 would raise rates by half).
- D-06: the Discussion reverses the sign of the δ-ferrite effect on pitting. F-04, F-05: δ-ferrite dissolution and tensile residual stress are unmeasured.
- E-08, F-06: annealed ECAP values and novelty could not be evaluated.
- Table 3 ΔEp entries at surface 450 and centre 550, 600 °C do not equal Epp − Epass.
- Fig. 6 panel letters swapped against the text; wrong figure cross-references (9a, 5, 13g, 3c); γ-Fe volume said to exceed a larger tabulated value; "0.43–0.47 GPa" on p.19 appears mistyped; reference [39] uncited and [40] apparently cited in its place.

## 6. References

[36] (read as preprint) supports the quoted ECAP K values but not the premise of lower martensite, and tabulates no annealed values. [16] and [18] (abstracts) support in part. [37] (abstract) supports its use. [55], [26], [49], [52] and GOST 9.914-91 could not be read; no verdict rests on them.

## 7. Methods

DLEPR: unequal vertex potential, unstated integration window and K values that do not match the curves. Polarization: good surface/centre design, but no starting-steel reference and conflicting uncertainties. Pitting: a normalized current is a weak index. Phases: martensite measurement is sound; precipitate identification is not. Mechanical testing: sound, with specimen numbers and grain sizes missing.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first four.

1. Coarse-grained and swaged specimens of one heat: Tafel, pitting potential (chloride) and DLEPR with one vertex, with per-specimen values.
2. TEM with diffraction and particle statistics at 0, 350, 450, 550 °C.
3. An ECAP or cooled-swaged specimen of the same heat to vary martensite alone.
4. Either measured boundary/defect quantities with a model, or removal of the free-energy claim; a named annealing condition with its targets.
5. Raw DLEPR curves and K table, including 300 and 350 °C, the integration window and the surface/centre labels; etched post-test sections.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: more martensite after swaging | established |
| A-05: TiC nanoparticles at 450–550 °C | not established |
| B-01: UTS and elongation | established |
| B-05: good-combination conditions | established in part |
| C-01: general corrosion unaffected | not established |
| C-04: surface less corrosion resistant | established in part |
| D-01: pitting unaffected | not established |
| D-02: pitting loss at 450–550 °C | contradicted |
| D-04: pitting gain at 700–800 °C | established in part |
| E-01: swaged steel lower IGC resistance | established in part |
| E-02: IGC loss at 450–550 °C | established in part |
| E-03: IGC gain at 700–800 °C | established in part |
| F-01: martensite is the primary cause | contradicted |
| F-02: TiC is the primary cause | not established |
| F-03: grain-boundary free energy needed | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | More martensite in the RS rod | 2 | Supported | none | High |
| A-02 | Heterogeneous yet homogeneous | 2 | Partially Supported | Minor | Medium |
| A-03 | 0.5 µm austenite fragments | 1 | Supported | none | Medium |
| A-04 | 11 % centre, 22 % near surface | 1 | Partially Supported | Minor | Medium |
| A-05 | TiC nanoparticles at 450–550 °C | 2 | Unsupported | Critical | High |
| A-06 | Reversion at 550–650 °C | 1 | Supported | none | High |
| A-07 | Recrystallization onset | 1 | Contradicted | Minor | High |
| A-08 | Fully recrystallized at 800 °C | 1 | Partially Supported | Minor | Medium |
| A-09 | Self-heating limits martensite | 2 | Partially Supported | Minor | Low |
| B-01 | Strength and elongation | 1 | Supported | none | High |
| B-02 | Surface softer than centre | 1 | Partially Supported | Minor | High |
| B-03 | Hardness up, ductility down | 1 | Supported | none | High |
| B-04 | Conclusion values for hardness and UTS | 1 | Partially Supported | Major | High |
| B-05 | A good combination has been determined | 2 | Partially Supported | Major | Medium |
| B-06 | Hall–Petch fit quality | 1 | Partially Supported | Minor | High |
| C-01 | General corrosion unaffected by RS | 2 | Unsupported | Critical | High |
| C-02 | Active peak twice as high at surface | 1 | Supported | none | High |
| C-03 | Tafel insensitive to radial position | 1 | Supported | none | Medium |
| C-04 | Surface corrodes more than centre | 2 | Partially Supported | Major | Medium |
| C-05 | General rate unchanged at 450–550 °C | 2 | Partially Supported | Major | Medium |
| C-06 | jacr trends with annealing | 1 | Partially Supported | Minor | High |
| C-07 | Surface–centre potential difference | 1 | Supported | none | Medium |
| C-08 | Sign of centre Ecorr change | 1 | Contradicted | Minor | High |
| C-09 | Corrosion-rate formula | 1 | Contradicted | Minor | High |
| D-01 | Pitting unaffected by RS | 2 | Unsupported | Critical | High |
| D-02 | Pitting resistance drops at 450–550 °C | 2 | Contradicted | Critical | High |
| D-03 | 58–60 % drop at 800 °C | 1 | Contradicted | Minor | High |
| D-04 | 700–800 °C raises pitting resistance | 2 | Partially Supported | Major | Medium |
| D-05 | TiC causes small pits | 2 | Unsupported | Major | High |
| D-06 | Cause of increased pitting stated backwards | 2 | Contradicted | Minor | High |
| E-01 | RS lowers IGC resistance | 2 | Partially Supported | Major | Medium |
| E-02 | IGC resistance drops at 450–550 °C | 2 | Partially Supported | Major | Medium |
| E-03 | 700–800 °C raises IGC resistance | 2 | Partially Supported | Major | Medium |
| E-04 | Mean K of swaged steel against CG | 2 | Partially Supported | Minor | Medium |
| E-05 | Surface K five times centre | 2 | Contradicted | Major | Medium |
| E-06 | Threshold approached only at 450–550 °C | 2 | Contradicted | Major | High |
| E-07 | Higher IGC rate than ECAP steel | 2 | Partially Supported | Major | Medium |
| E-08 | Smaller annealing effect in ECAP steel | 2 | Cannot Evaluate | Minor | Medium |
| E-09 | DLEPR potential window | 1 | Contradicted | Major | High |
| F-01 | Martensite explains swaged versus ECAP | 2 | Contradicted | Critical | Medium |
| F-02 | TiC is the primary cause after annealing | 2 | Unsupported | Critical | High |
| F-03 | Grain-boundary free energy | 2 | Unsupported | Critical | High |
| F-04 | Faster δ-ferrite dissolution | 2 | Unsupported | Minor | Medium |
| F-05 | Tensile residual stress near yield | 2 | Unsupported | Minor | High |
| F-06 | Not previously investigated | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kopylov et al. [36], read as arXiv:2203.12102 | full_text | corrected |
| C-002 | Rybalchenko et al. [16] | abstract | confirmed |
| C-003 | Panov et al. [18] | abstract | confirmed |
| C-004 | Feng et al. [37] | abstract | confirmed |
| C-005 | He et al. [27] | abstract | confirmed |
| C-006 | Min and Nam [55] | metadata | unverified |
| C-007 | Bai et al. [26] | metadata | unverified |
| C-008 | Aydoğdu and Aydinol [49] | metadata | unverified |
| C-009 | Segal et al. [52] | none | unverified |
| C-010 | GOST 9.914-91 | none | unverified |

## Appendix C: Limits of this review

- MDPI, meganorm.ru and hdl.handle.net were blocked by the session's network; publisher pages for [26] and [55] returned redirect stubs. [36] was read only as a preprint, and F-01 rests on it.
- K values from Fig. 14 were computed from vector path coordinates with axis calibration by this review; they depend on the legend and leader-line labels and are representative curves, not the replicate means.
- Plot readings carry the stated reading uncertainties. No raw data were available.
- Electrochemical practice items on pitting and precipitate identification are unverified judgement.
