# Review of "Flat-band driven bipolar anomalous Nernst effect towards volt-scale transverse thermoelectric conversion"

| | |
|---|---|
| Paper | arXiv:2611.19039v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the anomalous Nernst signal of a Co2TiGe crystal changes sign on warming while the anomalous Hall conductivity stays nearly constant up to 300 K. It explains this with a calculated flat-band Weyl feature, reports a screening that found 249 bipolar materials, and projects a 4 V thermopile. The measured sign change holds. The explanation and the wider claims do not. The most decisive reason is that the paper's own simulated curve at the chosen Fermi level changes sign near 65-80 K, not at the stated 210 K, and is about 2.5 times larger than the measurement. The screening computes no Nernst property, no n-p junction or device was made, and bipolar anomalous Nernst thermopiles had already been reported.

**In plain language.** A magnetic crystal was found to produce a sideways voltage from heat that flips direction as it warms. That observation is shown. The paper's explanation does not match its own calculation. The promised high-voltage device exists only on paper, under conditions that could not practically be produced.

## 2. What the paper establishes

- A centimetre-scale Co2TiGe crystal with the expected structure (C-01, C-02).
- A Hall resistivity of one sign (D-01), and σxy near 39 S/cm from 2 to 300 K (the narrower form of D-02).
- A sign change of the anomalous Nernst signal between 220 and 250 K (D-03), with a minimum near -0.7 µV/K (D-06).
- A conversion to αxy that the reviewer could reproduce from the plotted data, with the sign change surviving it (D-04, D-05). The field loops and off-on-off voltage reading are good practice.
- A documented screening funnel and magnetic classifier (B-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The calculation does not reproduce the data it is said to explain (E-03, E-04, E-10)

The text says the curve at 0.4473 eV captures the 210 K compensation temperature and the size of the peak. The inset of Fig. 3d, labelled with that energy, changes sign near 65 ± 10 K and reaches about -1.9×10⁻³ A m⁻¹ K⁻², against a measured -0.78×10⁻³. Ext. Data Fig. 6 gives no crossing above about 115 K at any energy shown. Ext. Data Fig. 5 shows the opposite sign at 200 K to Figs. 3d and 6. The Fermi level and the attribution to flat bands and Weyl nodes rest on this agreement. Resolution: an overlay of a corrected calculation on the data, at a Fermi level fixed independently.

#### I-2: No chemical-potential shift is computed or measured (E-11, F-04)

The abstract's mechanism is a thermal shift of the chemical potential across a band edge, and the conclusion gives its size as below 26 meV. No µ(T) appears anywhere; the calculations use fixed energies. Fermi-window averaging at fixed µ could change the sign by itself. The reversal itself stands, so the 26 meV statement (F-04) is rated Major and the mechanism (E-11) Critical. Resolution: µ(T) from charge neutrality with the computed density of states.

#### I-3: No bipolar pair or bridge-free integration was demonstrated (A-04, A-05)

One composition changes sign with temperature, so at any one temperature it has one polarity. The positive partner in the module is "hypothesized". The narrower statement that stands is a temperature-driven sign reversal (A-05, rated Major). Resolution: two legs of opposite sign at one temperature, joined, with the voltages adding.

#### I-4: The 4 V module is not supported (F-02)

The arithmetic is correct, but it assumes 10 K across a 1 µm film (10⁷ K/m). Electronic thermal conduction alone, from Wiedemann-Franz with the paper's resistivity, gives at least 3.7 kW/cm² through the film for 0.87 mW/cm² out. The p leg is hypothetical and the film coefficient is not shown (I-9). Resolution: a thermal budget at a stated heat flux, or a built module.

#### I-5: Prior bipolar anomalous Nernst work (A-03, A-01)

Noguchi et al. (the paper's reference 18) report bipolar anomalous Nernst effect from intrinsic Berry curvature, tuned by Fermi energy, and a thermopile (abstract read; full text not reached). A 2026 preprint reports temperature-driven bipolarity in YCo3. The paradigm is therefore not established here for the first time, and thermopiles are not universally unipolar. The flat-band route may be new, and the temperature-driven reversal in Co2TiGe stands as its own claim (A-05); the paper should say what differs.

### 3.2 Major

#### I-6: The screening does not test polarity switching (B-02)

The filters are flat-band and topology flags, metallicity, magnetic or not (antiferromagnets included), density-of-states peaks and manual curation. None computes a Nernst sign or its temperature dependence, and the 249 are not listed. They are candidates for a calculation, not identified bipolar materials. The paper also calls them candidates (pp. 3, 5, 10). That shortlist stands (Partially Supported); the switching property is not shown.

#### I-7: Temperature invariance holds only to 300 K (D-02)

σxy is about 32 S/cm at 350 K and 10 S/cm at 400 K.

#### I-8: Composition and disorder contradict the Fermi-level and purity statements (C-04, C-05)

Co1.88Ti1.07Ge1.05 has about 25.4 valence electrons against 26, so a rigid shift would lower EF, not raise it by 0.447 eV. The residual resistivity of about 197 µΩ cm with RRR near 1.55 does not indicate high crystallographic perfection, and a constant σxy does not exclude side jump.

#### I-9: The room-temperature film values are not shown in the paper (F-01)

Only bulk crystals were measured; they give -0.40 µV/K at 300 K. With that value the same model gives about 2.3 V. The device resistivity of 0.2 mΩ cm is the crystal's 2 K value; at 300 K it is about 0.28 mΩ cm.

#### I-10: The mechanism inferences from the data and bands are too strong (D-07, E-09)

Sxy is a sum of two comparable terms here, so its sign can differ from that of αxy and from ρxy for any origin. The computed AHC peak is tens of meV wide, not delta-like, and the hot-spot fraction does not converge.

#### I-11: Fermi-level candidates (E-01, E-02)

The inset itself reaches 40 S/cm again near 0.49 eV, the search window is unexplained, and the curve said to rule out 0.248 eV is not shown.

#### I-12: Prior work shows sign reversal at small shifts (A-02)

Liu et al. find the Nernst sign reversing between Ni contents 0.02 and 0.06 in Co3Sn2S2, in a series whose chemical-potential shifts they estimate at no more than about 20 meV. Their Hall data suggest the estimate may be low, by up to about fivefold, which still leaves the shift below 100 meV.

#### I-13: Gain over unipolar designs (F-03)

The fourfold voltage and order-of-magnitude power density are given without a reference design or a heat-flux constraint.

## 4. Minor and cosmetic points

- Ten-material ranking uses partly subjective scores (B-03).
- Fe3Ga is given TC = 1000 K "determined experimentally in this work"; no such data exist here, and the published value is about 720 K (B-04).
- TC quoted as 400 K from a 0.5 T curve; literature gives 371-380 K (C-03).
- Bandwidth, node versus avoided crossing, "Fermi arcs" shown only as an energy cut, and the ±5 meV collapse are stated more sharply than shown (E-05 to E-08).
- The sign change is quoted as 225 K and 210 K; Fig. 2d crosses near 235 K (D-03).
- Table I prints ∇Tz = 1.0×10⁻⁷ K/m instead of 10⁷. Fig. 4d-f labels differ from the caption by 0.3 meV. S5 writes the occupation step with reversed argument. S4 announces a scaling plot that is absent.
- No uncertainties, specimen count, geometry or data statement.

## 6. References

Noguchi (18): abstract only; it reports prior bipolar ANE; the ≥100 meV statement could not be checked. Chang (28): supports Weyl nodes in Co2TiGe, not the growth method it is also cited for; its node energies differ (0.315 eV, U = 0). Barth (30): supports compound properties, not a Weyl-network analysis. Sakai 2020 (9): supports its use; gives TC ≈ 720 K for Fe3Ga. Pu (17): abstract supports the Mott relation. Nagaosa (21): side jump and intrinsic terms are not separable by dc measurement. Uncited work that bears on the claims: Liu et al., Roy et al., Xu et al.

## 7. Methods

Phase and orientation checks, field loops, background subtraction and the αxy conversion are sound. Gaps: no transport geometry, uncertainties or specimen count; no DFT convergence or µ(T); conflicting signs between calculated figures; no property calculation in the screening; device inputs unmeasured and no thermal budget; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first four.

1. Recompute αxy/T(T) with one sign convention, solve µ(T), and overlay on the data.
2. Fix EF independently (ARPES, quantum oscillations, or composition-resolved DFT).
3. Measure an n-p pair at one temperature and state what differs from reference 18.
4. Publish the 249 with computed αxy(T); give the module a heat-flux budget.
5. Measure further crystals of different disorder, with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: BANE paradigm established | contradicted |
| A-04: bridge-free n-p series integration | not established |
| A-05: experimental realization in Co2TiGe | established in part |
| B-02: 249 materials with near-room-temperature switching | established in part |
| D-02: AHC temperature invariant up to TC | established in part |
| D-03: Nernst sign change across about 225 K | established |
| E-03: calculation matches 210 K and magnitude | contradicted |
| E-04: Fermi level pinned at 0.4473 eV | not established |
| E-10: DFT attributes the effect to flat bands and Weyl nodes | not established |
| E-11: thermal shift of chemical potential | not established |
| F-02: module above 4 V | not established |
| F-04: reversal under shifts below 26 meV | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | existing transverse thermopiles are universally restricted to unipolar materials… | 2 | Contradicted | Major | Medium |
| A-02 | realizing such a polarity inversion in conventional dispersive or Weyl… | 2 | Contradicted | Major | Medium |
| A-03 | Here, we circumvent these limitations by establishing an intrinsic bipolar… | 3 | Contradicted | Critical | Medium |
| A-04 | enabling seamless series integration analogous to Seebeck n–p pairs without… | 3 | Unsupported | Critical | High |
| A-05 | we experimentally realized this phenomenon in single crystals of the… | 2 | Partially Supported | Major | High |
| B-01 | high-throughput screening is performed based on topological, metallic, and magnetic… | 1 | Supported | none | Medium |
| B-02 | we identified 249 BANE materials, exhibiting near-room-temperature polarity switching… | 3 | Partially Supported | Major | High |
| B-03 | Among the identified candidates, the full-Heusler ferromagnet Co2TiGe stands out… | 2 | Partially Supported | Minor | Medium |
| B-04 | The value of 1000 K for Fe₃Ga was determined experimentally… | 1 | Contradicted | Minor | High |
| C-01 | we successfully pulled high-purity, centimetre-scale Co2TiGe single crystals using an… | 1 | Supported | none | Medium |
| C-02 | all diffraction peaks index cleanly to the ordered L21 full-Heusler… | 1 | Supported | none | Medium |
| C-03 | revealing a robust ferromagnetic phase transition with a Curie temperature… | 1 | Partially Supported | Minor | Medium |
| C-04 | revealing a slight cobalt sub-stoichiometry that shifts of the actual… | 2 | Contradicted | Major | High |
| C-05 | This robustness fundamentally manifests the high crystallographic perfection of our… | 2 | Contradicted | Major | High |
| D-01 | the spontaneous anomalous Hall resistivity ρxy maintains a strictly unipolar… | 1 | Supported | none | High |
| D-02 | its intrinsic anomalous Hall conductivity (AHC) remains rigorously temperature-invariant up… | 2 | Partially Supported | Major | High |
| D-03 | the anomalous Nernst signal undergoes a sharp polarity inversion across… | 2 | Supported | none | Medium |
| D-04 | The sign-reversal trajectory persists unabated after this full tensor transformation,… | 2 | Supported | none | Medium |
| D-05 | αxy/T undergoes a steep, monotonic escalation, peaking at ∼ −0.8… | 2 | Supported | none | Medium |
| D-06 | it delivers a peak n -type transverse thermoelectric coefficient Sxy… | 1 | Supported | none | Medium |
| D-07 | they are fundamentally incapable of inducing an isolated sign reversal… | 2 | Unsupported | Major | High |
| E-01 | Projecting this experimental value onto the zero-temperature AHC spectrum σxy(ε)… | 2 | Contradicted | Major | Medium |
| E-02 | while ε1 = 0.2480 eV yields a monotonic, sign-invariant profile… | 2 | Unsupported | Major | High |
| E-03 | the simulated thermal trajectory at ε2 = 0.4473 eV captures… | 3 | Contradicted | Critical | High |
| E-04 | we unequivocally pin the actual Fermi level of our as-grown… | 3 | Unsupported | Critical | High |
| E-05 | the calculated electronic structure unveils a topologically non-trivial crossing embedded… | 2 | Partially Supported | Minor | Low |
| E-06 | this flat-band manifold hosts 8 symmetry-related pairs of magnetic Weyl… | 2 | Partially Supported | Minor | Low |
| E-07 | these nodes project distinct, open topological Fermi arcs onto the… | 2 | Partially Supported | Minor | Medium |
| E-08 | this singular Berry curvature collapses precipitously within an ultraconfined energy… | 2 | Partially Supported | Minor | Medium |
| E-09 | This sharp energy localization microscopically generates the quasi-δ-function AHC resonance… | 3 | Contradicted | Major | Medium |
| E-10 | First-principles calculations attribute this behavior to the interplay between flat… | 3 | Unsupported | Critical | High |
| E-11 | thermal depopulation shifts the chemical potential across the band edge,… | 3 | Unsupported | Critical | High |
| F-01 | Experimentally, single-phase thin films exhibit a room-temperature anomalous Nernst coefficient… | 2 | Unsupported | Major | High |
| F-02 | a 1 cm × 1 cm flexible BANE module yields… | 3 | Unsupported | Critical | High |
| F-03 | quadrupling the cumulative open-circuit voltage per unit projected footprint and… | 3 | Unsupported | Major | High |
| F-04 | enables clean, intrinsic polarity reversal under minute thermodynamic shifts (ΔEF… | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Noguchi et al. 2024 | abstract | confirmed |
| C-002 | Liu et al., arXiv:2303.08715 | full_text | confirmed |
| C-003 | Barth et al. 2011 | full_text | confirmed |
| C-004 | Roy et al., arXiv:2008.04837 | full_text | confirmed |
| C-005 | Chang et al. 2016 | full_text | confirmed |
| C-006 | Sakai et al. 2020 | full_text | confirmed |
| C-007 | Xu et al., arXiv:2605.29297 | full_text | confirmed |
| C-008 | Pu et al. 2008 | abstract | confirmed |
| C-009 | Hu et al. 2018 | abstract | confirmed |
| C-010 | Nagaosa et al. 2010 | full_text | confirmed |

## Appendix C: Limits of this review

- Noguchi et al. read as an abstract only (publisher 503; repository host blocked), so its doping levels and device design were not checked.
- Barth, Chang and the arXiv sources were read as preprints; Sakai as a repository manuscript; its author correction was not read.
- Nagaosa was read as arXiv v1. Items P-19 and P-20 are unverified judgement.
- The polyimide thermal conductivity in F-02 is recalled, not checked.
- Plot readings carry the stated uncertainties; no raw data are available.
- The DFT and ML work were not rerun.
