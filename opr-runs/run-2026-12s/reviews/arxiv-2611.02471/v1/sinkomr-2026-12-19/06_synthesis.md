# Review of "Electrically tunable moiré hybridization in scalable twist-with-a-spacer structures"

| | |
|---|---|
| Paper | arXiv:2611.02471, v1 |
| Notices on the paper | none found on the arXiv abstract page (no comment, no journal reference, no correction or withdrawal) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Six outside sources were opened in full (C-001 to C-006) and three further sources in full (C-007 to C-009). The Supplementary Information (Notes 1-6, Tables 1-2, Videos 1-2) was not supplied and could not be found; claims that rest on it are marked Cannot Evaluate or carry a stated limit. Paper references that were cited in a verdict or note but not opened (C-010 to C-022) are unverified and no verdict of Contradicted or Critical rests on them. Phase 7 re-opened C-001 to C-009 (abstract pages and full texts) and found every recorded quotation verbatim.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-temperature magnetotransport in six dual-graphite-gated hBN-encapsulated Hall bars, in which two graphene layers rotated by about 0.18° are separated by a third graphene layer rotated by 20°-30° (three bars from tear-and-stack exfoliated graphene, three from CVD-grown trilayers), and a continuum model that attributes the observed moiré effects to an effective inter-outer-layer hopping of about 5 meV mediated by the spacer. It claims that moiré minibands and Brown-Zak (BZ) oscillations persist across the spacer, that the hybridization can be tuned with a displacement field at fixed period, that the spacer suppresses lattice relaxation giving rigid, highly uniform superlattices down to 0.1°, and that this allows scalable CVD growth. What holds is the central observation: BZ oscillations at moiré periods of 65-80 nm in six bars of two kinds, a coupling estimate that can be reproduced from tabulated inputs, and twist-angle uniformity of at most 0.02° between regions up to 10 µm apart. What does not hold as written is that relaxation was shown to be suppressed (it is inferred, and the paper says so on p. 8), that hybridization was "tuned" and the roles "disentangled" by measurement (both are properties of a calculation), and that scalable growth was demonstrated (the origin of the 0.17-0.22° twist in the CVD devices is stated to be unknown). The most important single reason is that the structural claims (rigid, relaxation-free, grown) rest on transport agreement with a rigid-lattice model that is compared by eye.

**In plain language.** The authors stack three sheets of graphene so that the top and bottom sheets are almost perfectly aligned and the middle one is turned far away, and they find that the top and bottom sheets still "feel" each other through the middle one, producing the long-wavelength interference pattern known as a moiré. This is seen convincingly in the way the electrical resistance oscillates in a magnetic field, in several devices, including devices made from grown rather than hand-stacked graphene. The claims that the middle sheet keeps the structure rigid and that the method can be scaled up are argued from the electrical data and from a model but are not directly demonstrated, and the comparison of twist-angle spread with direct-contact graphene holds in degrees but not in relative terms.

## 2. What the paper establishes

- BZ oscillations, with lines at flux 1, 1/2, 1/3, 1/4 and further fractions, are seen in six Hall bars of two kinds and give moiré cells of 65-80 nm (B-02, B-04, D-01). The cell area, expressed as a twist angle, is 0.182 ± 0.006° for the device of Fig. 1c (recomputed in A-03), and the sizes agree between devices and regions. Graphene/hBN moiré cannot produce periods that large.
- The coupling estimate follows from the equation shown and from the tabulated inputs of [42]: Eq. (1) gives −5.0 to −5.9 meV, 18-34 times below the direct-contact value of 110 meV, and a magic angle near 0.04° (C-01 to C-03). The authors disclose the Dirac cones are essentially unchanged and the reconstruction happens at about 10 meV (G-04).
- At fixed magnetic-field positions of the BZ lines, the displacement field changes the transport and the visibility of the oscillations in the manual device (D-01).
- Moiré area expressed as twist angle varies by at most about 0.02° between regions up to about 10 µm apart, with peak widths bounding local variation below about 0.013° at 20 K (E-04, E-05), recomputed here from Fig. 4b. The BZ peaks are resolved up to 150 K (Fig. 4c) and to 250 K in a 0.42° device (G-01, G-02).
- Methods done well: the figures present wide, clean n-D and n-B maps; angles are reproducible from the figures; limitations (indirect inference of relaxation, unknown origin of the CVD twist, the unexplained peak in ED1) are stated in the paper.

## 3. Main problems

### 3.1 Critical

No finding is Critical.

### 3.2 Major

#### I-1: Suppression of atomic relaxation is inferred, not shown (E-01)

The abstract and the Conclusions state that "the spacer suppresses atomic relaxation, enabling highly uniform, rigid superlattices". Evidence in the paper is agreement between transport maps and a calculation without relaxation, which the paper words as "nearly ideal agreement" (p. 7) but compares by eye, with guide lines drawn by the authors, a ridge offset of about 0.3×10^11 cm^-2 and an unexplained peak (ED1d,e; Fig. 2); the overstated wording is itself rated Minor (C-06). The paper states on p. 8 that the suppression is "inferred indirectly from electronic-transport measurements" and that direct imaging "would therefore be valuable". The abstract does not carry that qualification. The outside sources opened here say that in direct contact relaxation matters for θ ≲ 1° (C-005) and that for θ < 0.5° "AB reconstruction dominates" (C-003); [43] is a bilayer theory and does not address a spacer. A physical mechanism is plausible (stacking energy across a 0.67 nm gap is expected to be very small; E-01 gives the estimate and its assumptions), but it is not in the paper. BZ oscillations exist in relaxed TBG and do not discriminate. What stands: transport at 0.16°-0.22° is described by a rigid-lattice model at the level of topology and approximate positions. What would resolve it: an image of the superlattice of one device at about 0.2° (nano-ARPES replicas, scanning probe, TEM), or a relaxed-lattice calculation with the model comparison repeated.

#### I-2: "Tunable hybridization" and "disentangled roles" are properties of the calculation (D-03)

D changes the transport and BZ visibility at fixed BZ field positions in one device (D-01). Hybridization h is a calculated overlap; in the inset of Fig. 3b it falls from about 0.225 to 0.165 (27 %) between D = 0 and 0.65 V/nm, on a y-axis whose labelled ticks span 0.17-0.23. The paper's Conclusions say the roles are disentangled "by combining transport measurements with theoretical calculations" (p. 8), which the abstract does not. No measured quantity tracks h (the one named, magnetic focusing in Supplementary Note 6, was not supplied), and D also moves carriers between layers, so the honeycomb Landau-level crossings in Fig. 3b,c and layer polarization act at the same time. "Disentangle" is carried out in the calculation (ED4d-f), not by varying θ at fixed D. What stands: at fixed period, D reshapes the transport in the way the model attributes to reduced hybridization. What would resolve it: the same measurement at two angles, and a measured proxy for the coupling.

#### I-3: "Grown directly by scalable chemical vapour deposition" and "the same moiré physics" are not demonstrated (F-03, F-04, F-05)

Three CVD bars, from crystals chosen optically, show BZ oscillations at 0.18°-0.22°, uniform angle and n-D maps like the manual device (B-02, F-02). The paper says the growth should give aligned outer layers, that the 0.17-0.22° twist has an origin that "requires further investigation", that it "may be introduced during transfer" or assembly, and that spontaneous misalignment during growth cannot be excluded (p. 8). The statement that the middle layer "prevents two outer layers from collapsing into Bernal stacking" has no measurement behind it (F-05), "scalable" has no yield, area or crystal count, and "this robustness" refers to relaxation suppression (I-1). The D-tuning of BZ oscillations (Fig. 3) is shown for the manual device only (F-03). The near-identical 0.18° in all CVD bars and in manual D1 is not explained; the alternatives (moiré from heterostrain between aligned layers, A-03; an angle set at transfer) are not tested. What stands: CVD trilayers with a 30° middle layer can be made into devices that show moiré BZ oscillations. What would resolve it: the outer-layer angle in as-grown crystals before and after transfer, for several crystals, and Fig. 3 for a CVD device.

## 4. Minor and cosmetic points

- Twist-angle spread compared with direct-contact graphene (E-06): against [10], whose span of 0.10°-0.13° is over micrometre-size regions (C-002), the paper's ≲ 0.02° is smaller in degrees (5-6 times); in relative terms the spans are comparable (10 % against 10-12 %), and [45] is a 100 nm standard deviation (0.024°-0.038°, C-003) with no 0.1° variation. The paper gives no standard deviation, so no like-for-like σ comparison exists.
- "Nearly ideal agreement" (p. 7) overstates a by-eye comparison with offsets of about 0.3×10^11 cm^-2 and one unexplained peak; the paper itself says the suppression of relaxation is "inferred indirectly" (C-06).
- Twist angle from BZ assumes no heterostrain; direct-contact TBG has about 0.2 % mean heterostrain, comparable in effect to 0.18° (A-03). The cross-check n0 = 4/S is not shown.
- "down to 0.1°" (Abstract, Conclusions): the smallest measured angle is 0.16° (ED1f); the text calls 0.1° the design target (E-02).
- "all Hall bars ... 0.17-0.22°" (p. 8) is true for the CVD bars shown; manual D2 is 0.16° and manual D3 0.42° (A-04).
- Eq. (1) contains ¼(γ2+γ5) while the text defines the direct term as ½(γ2+γ5); the choice moves γ̃ by about 25 % (C-02).
- The introduction says the coupling is "an order of magnitude weaker", p. 5 says 25 times (C-01); "substantially reconstruct" (Conclusions) against the Dirac cones of the individual layers that "remain essentially unchanged" (p. 5; G-05).
- "unique feature of our system" (p. 6) is a comparison with no second arm (D-05). The belt at |D|/ε0 ≤ 0.13 V/nm matches Fig. 2d for CVD D2 and cannot be read in D1; the text cites Fig. 2d for the inverse DoS, which is Fig. 2c (D-04).
- Regions A and C are swapped between the labels of Fig. 4a (A 0.21°, C 0.217°) and the legend of Fig. 4b (A 0.217°, C 0.21°); the peak positions show Fig. 4a is right (E-04).
- Room-temperature persistence is a processed 300 K trace of a 0.42° device; the 250 K derivative map is the stronger evidence (G-02). "Only weakly sensitive to temperature" has no scale (G-01).
- Novelty statement (p. 1): an hBN-spacer experiment (C-007) and a monolayer-spacer theory (C-008, three of whose authors are also listed on this paper) were posted 5 and 4 weeks before this paper and are not cited (G-06).
- The model-data comparison is by eye (C-04, C-05); ARPES is on a similar crystal, not a device (F-01); "electronic quality comparable to" the manual devices (p. 8) has no figure (F-06); the magic-angle outlook (G-07) sits next to a measured spread bound that is a large fraction of 0.04°.
- Fig. 1e caption says "resistivity" while its colour bar reads Rxx in Ω (cosmetic).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full: [5] (C-006), [10] (C-002), [39] (C-001), [42] (C-004), [43] (C-005), [45] (C-003), plus three uncited works (C-007 to C-009). [5], [39] and [42] support their use. [10] supports the paper's "approximately 0.1°" as a span over micrometre-size regions; [45] reports a 100 nm standard deviation of about 0.03° and no 0.1° variation. [43] supports relaxation weakening at large angles and says that relaxation matters at θ ≲ 1° in direct contact; it does not address a spacer. All 50 references have matching bibliographic records; [1] (background only) carries a correction notice. References cited in verdicts and not opened (C-010 to C-021) are unverified.

## 7. Methods

Sound: wide, clean n-D and n-B maps; reproducible angles; disclosed scaling of the high-temperature data; limitations stated for relaxation, CVD twist origin and the ED1 peak. Gaps: no calibration of D/ε0 and n in the main text; no uncertainty on angles; guide lines and model comparison by eye; selection and yield of devices not stated; the supplement is not available; data on request only. Detail in 05_methods.md.

## 8. What would settle the open questions

Smallest set that resolves the Major findings (marked *):

1. *An image or spectroscopic replica of the moiré superlattice in one device at about 0.2°, or a relaxed-lattice calculation of the trilayer compared with the same data (I-1).
2. *The outer-layer angle of as-grown CVD trilayers before and after transfer, for several crystals, with yield (I-3).
3. *The D-dependence of BZ oscillations in a CVD device, and in one device at two angles, with a measured proxy for the coupling (I-2, I-3).
4. Local twist-angle statistics of a spacer device at the same length scale as [10], [45], in degrees and in percent (E-06).
5. The n0 = 4/S cross-check and a heterostrain bound (A-03).
6. A table of measured and calculated feature positions with the adjusted inputs listed, and the full Supplementary Information (C-04, C-06, D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: minibands and BZ oscillations persist across a spacer | established |
| D-03: hybridization tunable by D at fixed periodicity, roles disentangled | established in part |
| E-01: the spacer suppresses atomic relaxation, rigid superlattices | established in part |
| E-04: highly uniform twist angles, ∆θ ≲ 0.02° over about 10 µm | established |
| F-03: CVD devices show the same moiré physics | established in part |
| F-04: grown directly by scalable CVD | established in part |
| G-04: tunnelling strong enough to reconstruct the band structures | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Six Hall bars (3 manual, 3 CVD) | 1 | Supported | none | High |
| A-02 | Middle layer decoupled by large twist angle | 1 | Supported | none | Medium |
| A-03 | BZ periodicity gives θ ≈ 0.18° | 2 | Partially Supported | Minor | Medium |
| A-04 | All Hall bars show 0.17-0.22° | 2 | Partially Supported | Minor | Medium |
| B-01 | Two persistent peaks vs decoupled layers | 2 | Partially Supported | Minor | Medium |
| B-02 | CVD devices show same zero-field signatures | 1 | Supported | none | High |
| B-03 | Fans converge to miniband-edge offsets | 2 | Partially Supported | Minor | Medium |
| B-04 | Minibands and BZ oscillations persist across spacer | 2 | Supported | none | Medium |
| C-01 | Coupling 25× smaller than direct stacking | 1 | Supported | none | Medium |
| C-02 | γ̃ ≈ −5 meV; virtual 4× direct | 2 | Supported | none | Medium |
| C-03 | Magic angle ≈ 0.04° | 1 | Supported | none | Medium |
| C-04 | Simulated DoS and Hall maps reproduce features | 2 | Partially Supported | Minor | Medium |
| C-05 | Hybridization vs umklapp features separated | 2 | Partially Supported | Minor | Medium |
| C-06 | "Nearly ideal agreement" with rigid-lattice model | 2 | Partially Supported | Minor | Medium |
| D-01 | BZ lines confined between peaks at finite D | 1 | Supported | none | High |
| D-02 | Falling h explains weaker BZ at high D | 2 | Partially Supported | Minor | Medium |
| D-03 | Hybridization tuned at fixed period; roles disentangled | 2 | Partially Supported | Major | Medium |
| D-04 | Hybridization belt |D| ≤ 0.13 V/nm | 2 | Partially Supported | Minor | Medium |
| D-05 | Strong gate-tunable hybridization "unique" | 2 | Unsupported | Minor | Medium |
| D-06 | Magnetic focusing shows layers remain coupled | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Spacer suppresses atomic relaxation | 3 | Partially Supported | Major | Medium |
| E-02 | Twist angles "down to 0.1°" | 1 | Partially Supported | Minor | High |
| E-03 | Relaxation suppressed at large angle [43] | 1 | Supported | none | Medium |
| E-04 | Δθ ≲ 0.02° over ~10 µm | 2 | Supported | none | Medium |
| E-05 | Within-segment disorder < 0.02° | 2 | Supported | none | Medium |
| E-06 | Disorder smaller than in direct-contact TBG | 2 | Partially Supported | Minor | Medium |
| F-01 | ARPES confirms 30° rotation | 1 | Partially Supported | Minor | Medium |
| F-02 | Close agreement of manual and CVD maps | 2 | Partially Supported | Minor | Medium |
| F-03 | CVD devices show same moiré physics | 2 | Partially Supported | Major | Medium |
| F-04 | Grown directly by scalable CVD | 3 | Partially Supported | Major | High |
| F-05 | Spacer prevents collapse into Bernal | 3 | Unsupported | Major | Medium |
| F-06 | CVD electronic quality comparable | 2 | Partially Supported | Minor | Medium |
| F-07 | Growth restricted to angles above 3-5° | 1 | Supported | none | Low |
| G-01 | BZ weakly sensitive to temperature | 2 | Partially Supported | Minor | Medium |
| G-02 | BZ persists to room temperature | 2 | Partially Supported | Minor | Medium |
| G-03 | Not reported in other moiré systems | 2 | Supported | none | Low |
| G-04 | Tunnelling strong enough to reconstruct bands | 2 | Supported | none | Medium |
| G-05 | "Substantially reconstruct" band structure | 2 | Partially Supported | Minor | Medium |
| G-06 | No prior evidence or theory | 2 | Partially Supported | Minor | Medium |
| G-07 | Route to magic angle and correlated phenomena | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Krishna Kumar et al., Science 357, 181 (2017), arXiv:1705.11170 ([39]) | full text | confirmed |
| C-002 | Uri et al., Nature 581, 47 (2020), arXiv:1908.04595 ([10]) | full text | confirmed |
| C-003 | Kazmierczak et al., Nat. Mater. 20, 956 (2021), arXiv:2008.09761 ([45]) | full text | confirmed |
| C-004 | Garcia-Ruiz et al., Phys. Rev. B 104, 085402 (2021), arXiv:2105.00086 ([42]) | full text | confirmed |
| C-005 | Al Ezzi et al., Phys. Rev. Lett. 133, 266201 (2024), arXiv:2401.00498 ([43]) | full text | confirmed |
| C-006 | Bistritzer and MacDonald, PNAS 108, 12233 (2011), arXiv:1009.4203 ([5]) | full text | confirmed |
| C-007 | Wang et al., arXiv:2609.36703 | full text | confirmed |
| C-008 | Fuller et al., arXiv:2610.08505 | full text | confirmed |
| C-009 | Lin et al., Nano Lett. 20, 7572 (2020), arXiv:2205.10988 | full text | confirmed |
| C-010 to C-021 | Paper references [25], [32]-[35], [38], [40], [41], [44], [46]-[48]: records checked, not opened | metadata | unverified |
| C-022 | Correction notice on paper ref [1], doi:10.1038/s41563-020-00917-w: Crossref record confirmed, notice not opened | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information (Notes 1-6, Tables 1-2, Videos 1-2) was not supplied and is not among the arXiv ancillary files; the model inputs, the angle table, the magnetic-focusing evidence (D-06) and the calibration of the gates could not be read.
- Figures were read from page renders and crops at 300-400 dpi; read-off values carry the stated reading uncertainties and no raw data were available.
- Only nine outside sources were opened. References [25], [32]-[35], [38], [40], [41], [44], [46]-[48] are used as the paper uses them and were not opened; F-07 (Supported, Low) and A-02 rest on them and stay marked unverified.
- Uri et al. was read as arXiv v1 (2019), whose title differs from the published one; the numbers quoted are from that version.
- Twist-angle conversions assume a = 0.246 nm and a pure twist.
- No author information was sought. No earlier review of this paper was consulted.
