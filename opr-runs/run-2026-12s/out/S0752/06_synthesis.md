# Review of "Epitaxial Synthesis of a Complex Cubic Phase of FeMn"

| | |
|---|---|
| Paper | arXiv:2612.16308v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE films of FeMn, about 20 nm thick, in the 58-atom α-Mn-type cubic structure (cI58) on MgO(111) and LaSrAlO4(001). The atomic-resolution STEM images make a convincing case for a large-cell phase whose projections match cI58, and the out-of-plane XRD series shows the matching 6.17 Å periodicity. The X-ray confirmation is weaker than stated: in the GIWAXS comparison (Fig. 4c,d) the plotted points sit 0.15–0.45 Å⁻¹ from the calculated reflections, with no tolerance or uncertainty given, although the text calls the match close (the film-normal component and |Q| agree much better). The composition is given without numbers, the EDS Mn map shows a Mn-depleted film top and a separate Mn layer in the cap, the transport results are stated without data, and single-crystallinity is not shown. Smaller points: the substrate XRD peak is about 0.36° from its expected angle, and the "novel phase" wording conflicts with the paper's own ref. [23], whose abstract reports this structure in Mn–Fe up to 70 % Fe. No finding is rated Critical.

**In plain language.** The pictures of the atoms support the claim that the films have an unusual, complicated crystal structure. The X-ray evidence offered as a second proof does not line up with the model, point by point, as well as the text says. The structure has been made before by a different method, and some statements (uniform mixing, electrical measurements) are not backed by what is shown.

## 2. What the paper establishes

- Films on MgO(111) contain a large-cell cubic phase matching the cI58 model in atomic-column images (D-03, D-04, D-07, G-01), with a harmonic out-of-plane XRD series (E-01).
- The orientation FeMn(101) ∥ MgO(111) with [-121] ∥ [-1-12] in the imaged region is self-consistent (D-02).
- Films on LaSrAlO4(001) show two domains of the same structure type, with a film normal different from that on MgO (G-04, G-05). From the Fig. 5 axes, the two are 90° variants of one orientation relationship with a <112> normal; the paper does not say this.
- The structural model and the body-centring extinction rule are correct (B-01, B-02); Mg and O stay in substrate and cap (C-04); Fe and Mn share column positions (D-06).
- Imaging along more than one zone axis and on two substrates is a real strength of the structural evidence.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The GIWAXS positions are not shown to match (F-01, F-02, G-02)

In Fig. 4c the three measured points are 0.15, 0.26 and 0.26 Å⁻¹ (in the plane of the slice) from the nearest model points; in Fig. 4d the five points are 0.20–0.45 Å⁻¹ away. The slice half-width is 0.10 Å⁻¹, and no centroid uncertainty or matching tolerance is given. Rotating the model by multiples of 60° about the film normal does not reconcile them (calculation, this review). In the authors' favour: the Qv values quoted for Fig. 4c do agree (Qv is along the film normal), |Q| of the features (2.9–3.3 Å⁻¹) is near that of strong cI58 shells, and if the azimuth were not resolved, comparing only the normal and total in-plane components would bring most points within about 0.15 Å⁻¹ (two stay near 0.22). The paper describes no such reduction. So "confirmed by ... synchrotron X-ray diffraction" is secure for the normal periodicity and suggestive off-normal; the structural identification rests on STEM. Resolution: raw reciprocal-space maps, indexed peaks, an orientation matrix with residuals, and centroid uncertainties.

#### I-2: Composition not quantified (C-06)

The near-1:1 Fe:Mn ratio, on which "equiatomic FeMn" rests, is stated with no numbers, spectrum, region or uncertainty, and Mn is not uniform near the film top (C-03). Resolution: at.% with uncertainty and quantified line profiles.

#### I-3: "Single-crystalline" is not shown (G-03)

MgO(111) is three-fold and a FeMn (101) plane is not, so several in-plane variants are expected by symmetry. One STEM field and a normal scan cannot exclude them. A phi scan would.

#### I-4: Transport results without data (H-03)

Metallic behaviour and a pronounced anomalous Hall effect are stated, as preliminary, with no figure, number or method. They should be shown or removed.

## 4. Minor and cosmetic points

- C-03, C-05: Fig. 2d shows Mn depleted in roughly the top 3 nm of the film, where Fe is not, and a separate Mn band just above it in the cap. This contradicts "homogeneous distribution" and interdiffusion limited to about 1 nm as written; most of the film thickness is uniform, so a caveat suffices.
- E-02: the four peaks give a = 8.73 Å (individual values 8.66–8.77 Å, recomputed), with no uncertainty. In the same scan MgO(111) reads 30.22 ± 0.05°, but λ = 1.253 Å and a(MgO) = 4.211 Å [C-002] give 29.86°; correcting by a constant angle or by rescaling λ gives a ≈ 8.80–8.83 Å.
- H-02: the conclusion calls it a "novel FeMn phase". The abstract of ref. [23] reports a single α-Mn-type phase in vapor-quenched Mn(1-y)Fe(y) for 0 ≤ y ≤ 0.7, which includes equiatomic FeMn [C-001]; α-Mn-type Mn–Fe–Al films have also been grown by MBE [C-009]. The paper's introduction itself calls the phase metastable, so the correction is to wording.
- C-02: the AFM caption says 5 nm film; the text treats it as the 20 nm films.
- D-01: "high epitaxial quality" has no quantitative measure.
- D-05: column overlap does not fix site occupancy.
- E-03: "good agreement" with STEM is asserted with no STEM value.
- G-06: "remarkably robust" rests on two substrates.
- An unlabelled sharp XRD peak sits at 31.17° (d = 2.33 Å).
- The PDF metadata title differs from the printed title.

## 6. References

[19], [20], [22], [23], [25] and [26] support the statements they are cited for, judged from abstracts. [23] also reports the phase at the composition studied here, which the paper does not mention. No bibliographic mismatch was found among the records looked up.

## 7. Methods

STEM is sound for identifying a large-cell motif, though matched by eye with no simulation. XRD lacks substrate referencing and uncertainty. GIWAXS reduction is not described enough and its positional comparison is not convincing as plotted. EDS lacks quantification. In-plane variants are not analysed. Sample numbers and raw data are not given.

## 8. What would settle the open questions

No finding is Critical. In order of effect:

1. Raw GIWAXS or reciprocal-space maps with indexing and an orientation matrix (I-1).
2. Phi scans on both substrates (I-3).
3. Quantified EDS composition and line profiles (I-2).
4. Transport data (I-4).
5. Substrate-referenced lattice refinement (E-02); a comparison with ref. [23] in the text (H-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: stabilization of the cubic phase on MgO(111) | established |
| D-04: STEM evidence for the cI58 phase | established |
| D-07: atomic-resolution imaging | established |
| G-02: confirmation by STEM and synchrotron XRD | established in part |
| G-04: two orientations on LaSrAlO4(001) | established |
| G-05: substrate-dependent orientation | established |
| H-01: a new materials platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | rarity of complex cubic structures | 1 | Supported |  | Low |
| A-02 | fcc FeMn and its 3Q order | 1 | Supported |  | Medium |
| A-03 | topological Hall effect in FeMn films | 1 | Supported |  | Medium |
| A-04 | metastability of the α-Mn-type phase | 1 | Supported |  | Medium |
| B-01 | cI58 model | 1 | Supported |  | High |
| B-02 | body-centring extinction rule | 1 | Supported |  | High |
| C-01 | film thickness | 1 | Supported |  | Medium |
| C-02 | AFM roughness | 1 | Partially Supported | Minor | High |
| C-03 | homogeneity of Fe and Mn | 1 | Contradicted | Minor | High |
| C-04 | Mg and O location | 1 | Supported |  | Medium |
| C-05 | interdiffusion of about 1 nm | 2 | Contradicted | Minor | Medium |
| C-06 | equiatomic composition | 2 | Unsupported | Major | Medium |
| D-01 | epitaxy and quality on MgO | 2 | Partially Supported | Minor | Medium |
| D-02 | orientation relationship | 2 | Supported |  | Medium |
| D-03 | column pattern along [11-1] | 2 | Supported |  | Medium |
| D-04 | STEM evidence for the cI58 phase | 2 | Supported |  | Medium |
| D-05 | same sublattice from EDS | 2 | Partially Supported | Minor | Medium |
| D-06 | consistent with random occupancy | 2 | Supported |  | Medium |
| D-07 | atomic-resolution imaging | 2 | Supported |  | High |
| E-01 | out-of-plane peaks | 1 | Supported |  | High |
| E-02 | lattice parameter 8.73 Å | 2 | Partially Supported | Minor | Medium |
| E-03 | agreement with STEM | 1 | Unsupported | Minor | Medium |
| F-01 | GIWAXS slice (c) | 2 | Partially Supported | Major | Medium |
| F-02 | GIWAXS slice (d) | 2 | Unsupported | Major | Medium |
| G-01 | stabilization of the cubic phase on MgO | 2 | Supported |  | Medium |
| G-02 | confirmation by STEM and synchrotron XRD | 2 | Partially Supported | Major | Medium |
| G-03 | single-crystalline films | 2 | Unsupported | Major | Medium |
| G-04 | two orientations on LaSrAlO4 | 2 | Supported |  | Medium |
| G-05 | substrate-dependent orientation | 2 | Supported |  | Medium |
| G-06 | robustness to epitaxial constraints | 2 | Partially Supported | Minor | Medium |
| H-01 | new materials platform | 1 | Supported |  | Medium |
| H-02 | novelty of the phase | 2 | Contradicted | Minor | Medium |
| H-03 | magnetotransport and anomalous Hall effect | 2 | Unsupported | Major | High |
| H-04 | AHE allowed by symmetry | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Sumiyama, N. Ohshima, Y. Nakamura, Magnetic Properties of Metastable α-Mn-Type Mn1-yFey Alloys Produced by Vapor Quenching, Physica Status Solidi A 98, 229 (1986) | abstract | confirmed |
| C-002 | Y. Hu, V. Turlo, Hydroxylation-driven surface reconstruction at the origin of compressive-to-tensile stress transition in metal oxide nanoparticles, arXiv:2503.04254 (2025) | full_text | confirmed |
| C-003 | H. Umebayashi, Y. Ishikawa, Antiferromagnetism of γ Fe-Mn Alloys, Journal of the Physical Society of Japan 21, 1281 (1966) | abstract | confirmed |
| C-004 | R. Shindou, N. Nagaosa, Orbital Ferromagnetism and Anomalous Hall Effect in Antiferromagnets on the Distorted fcc Lattice, Physical Review Letters 87, 116801 (2001) | abstract | confirmed |
| C-005 | Li et al., Surface topological Hall effect in the antiferromagnet γ-FeMn, Physical Review B 111, 174445 (2025) | abstract | confirmed |
| C-006 | M. Ekholm, I. A. Abrikosov, Structural and magnetic ground-state properties of γ-FeMn alloys from ab initio calculations, Physical Review B 84, 104423 (2011) | abstract | confirmed |
| C-007 | Hobbs et al., Understanding the complex metallic element Mn. I. Crystalline and noncollinear magnetic structure of α-Mn, Physical Review B 68, 014407 (2003) | abstract | confirmed |
| C-008 | H. Chen, Q. Niu, A. H. MacDonald, Anomalous Hall Effect Arising from Noncollinear Antiferromagnetism, Physical Review Letters 112, 017205 (2014) | abstract | confirmed |
| C-009 | Lian et al., Self-intermetallic α-Mn a spin glass by Fe and Al doping: transport study of the α-Mn structure type alloys, Materials Research Express 6, 1165e6 (2019) | abstract | confirmed |
| C-010 | A. Hexemer, P. Müller-Buschbaum, Advanced grazing-incidence techniques for modern soft-matter materials analysis, IUCrJ 2, 106 (2015) | abstract | confirmed |
| C-011 | S. Nakatsuji, N. Kiyohara, T. Higo, Large anomalous Hall effect in a non-collinear antiferromagnet at room temperature, Nature 527, 212 (2015) | abstract | confirmed |

## Appendix C: Limits of this review

- Cited sources were read as abstracts or summaries only, apart from passages of [C-002]. The full text of ref. [23] was not reached.
- No raw diffraction, image or spectral data were available. Values read from figures carry the reading uncertainties given.
- Image matching was judged by eye and Fourier analysis; no multislice simulation was run. Relative intensities of the cI58 reflections were not calculated.
- The background citations [1]–[18] and [21] (other than [21]'s abstract) were checked at most as records; [6] was not looked up.
