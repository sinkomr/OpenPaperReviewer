# Review of "Intrinsic anomalous Hall response in the bilayer kagome ferromagnet Co3Sn"

| | |
|---|---|
| Paper | arXiv:2608.27025v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE films of a new kagome ferromagnet, Co3Sn, on Pt-buffered sapphire, with room-temperature magnetism and an anomalous Hall conductivity near 90 Ohm^-1 cm^-1 that DFT assigns to Berry curvature. The data show an epitaxial, c-axis-textured Co-Sn-containing film stack that is magnetic at 300 K and has a Hall conductivity of about 85-98 Ohm^-1 cm^-1. They do not show that the film is Co3Sn. No composition is measured, the stated growth flux (Co:Sn = 1:1.3) does not account for a 3:1 film, and the single film reflection at 42.6 deg is where CoSn, a known paramagnetic kagome compound, diffracts. Because the title compound is not identified, the structure, the mechanism assignment and the stacking comparison do not stand.

**In plain language.** The authors say they made a new magnetic material with three cobalt atoms for every tin atom. The recipe they give does not show that three cobalt atoms arrived for every tin atom, and they did not measure what ended up in the film. One of their measurements also fits an already known material with one cobalt per tin. The electrical results are partly shaped by a platinum layer under the film that the paper does not account for.

## 2. What the paper establishes

- The XPS surface spectra show metallic Co and Sn without visible oxide (B-01).
- The film is crystalline, epitaxial in plane, with a flat surface (A-04, A-08, both in narrower form).
- The stack is magnetic at 300 K, with easier in-plane magnetization (B-03, B-04, narrower form).
- The ordinary-Hall subtraction is standard (C-06). The stack's anomalous Hall resistivity is flat to 2% from 2 to 300 K (C-08), and sigma_AHE is 98 falling to 85 Ohm^-1 cm^-1 (C-09). The last is largely insensitive to the Pt shunt, because sheet Hall conductances of parallel layers add.
- The resistivity is of the same order as in related kagome metals (C-02); the calculated Berry curvature has hotspots at intermediate k (D-02); the Co3Sn2S2 values quoted match the source (E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The film is not shown to be Co3Sn (A-01, A-02, A-03, A-05, A-06, E-01)

No quantitative composition is given. The stated flux, Co:Sn = 1:1.3 (p. 2), gives about 0.8 Co per Sn if it is an atomic ratio, and about 2 if it is a beam-equivalent-pressure ratio (reviewer's estimate; conversion formula and gauge factors from unverified knowledge, cell temperatures assumed). Co3Sn needs 3. Sn re-evaporation at 200-220 C should be negligible (reviewer's knowledge).

The one film peak at 42.6 deg gives c = 4.24 A. CoSn has c = 4.260 A [C-001], and MBE CoSn films show (0002) at 42.57 deg [C-002]. A one-peak scan cannot separate P63/mmc Co3Sn from P6/mmm CoSn. A test exists: (0001) near 20.8 deg is forbidden in the former and weakly allowed in the latter (reviewer's calculation). The wide scan is in a supplement that was not available. The 36-45 deg window cannot show single-phase growth.

CoSn is Pauli paramagnetic [C-001], so if the film were CoSn the magnetism and Hall signal would have to come from another phase (for example Co-rich inclusions or a Co-Pt interface alloy; speculation). The data neither show nor exclude this. The film may still be Co3Sn if the flux ratio is misprinted or excess Sn was lost, but that has not been shown. Room-temperature magnetism does not settle it, since no absolute moment says how much of the film is magnetic. Novelty (A-02) and the stacking argument (E-01) depend on the identification.

**Resolves it:** RBS or calibrated EDS, a full-range scan with off-specular reflections, and cross-section STEM-EDS.

#### I-2: The intrinsic Berry-curvature assignment is not established (D-05, D-07, D-06)

The calculation is for a structure not shown to be the film. The computed 108 agrees with the data only to 10-28%. rho_xx varies by 6%, too little to separate mechanisms. An intrinsic, constant sigma would make rho_AHE rise 13% from 2 to 300 K; it falls 2%. The text's T-independence argument therefore does not select Berry curvature (M(T), not shown, could compensate). Side jump cannot be separated from the intrinsic term by scattering dependence [C-005]. sigma_xx = 6700 is a stack value, below the 1e4 boundary of the cited review [C-005] though inside the 3e3 lower bound of Onoda et al. [C-006]; correcting for Pt could put the film near or below 3e3.

**Resolves it:** identify the phase, then scale rho_AHE against rho_xx over a wide range with the buffer corrected.

### 3.2 Major

#### I-3: The Pt buffer is not accounted for in the transport (C-01, C-07, C-08)

A 5 nm Pt(111) layer lies under the film. For Fe3Sn on the same buffer, the same group corrects the transverse data for shunting by a factor of up to 1.19 [C-007]; no correction is mentioned here. With 5 nm Pt at 25-100 uOhm cm (about 25 for annealed films on TiN [C-004]; higher values assumed for range) and a 50 nm film, Pt carries an estimated 15-60% of the current. Metallic behaviour and rho_AHE(T) are therefore not shown to be properties of the film alone. The Hall analysis behind n = 5.01e22 cm^-3 is in the absent supplement, so the carrier density cannot be evaluated (C-07).

**Resolves it:** measure Pt(5 nm)/Al2O3 and apply a two-layer correction.

#### I-4: The magnetic evidence is narrower than stated (B-03, B-04, B-06, C-09)

Loops are shown only at 300 K, to 2 kOe, normalized and unsaturated. Shape anisotropy of any ferromagnetic film gives an easier in-plane direction. The Hall signal saturates near 400 mT, beyond the magnetization data, and rises more slowly than the out-of-plane M in the range they share. Order at 300 K is shown for the sample, not for Co3Sn. The sigma_AHE magnitude holds, but it falls 13% from 2 to 300 K and is not yet tied to the compound.

**Resolves it:** absolute M(H) to saturation and M(T) on the transport film.

#### I-5: The field-independent offset is not in-plane-magnetization AMR (C-05)

The offsets of Fig. 3(c) are the same at 2.5 T as near zero field. At 2.5 T out of plane (the direction is inferred; the paper does not state it) the magnetization should point out of plane, where a term from in-plane magnetization vanishes. The Fig. 3(a) caption calls the magnetization "fixed along Mx", but nothing shows an in-plane moment that survives 2.5 T, and the in-plane loop is soft. Contact misalignment or a non-magnetic anisotropy is the more likely kind of origin (speculation).

![Fig. 3(c), Hall resistivity at several current angles](figures/fig3c_offsets.png)

*What to look at: the vertical offsets are unchanged far above the 0.4 T saturation. From Fig. 3(c) of Qin et al., arXiv:2608.27025; cropped and enlarged.*

## 4. Minor and cosmetic points

- The 0.007 deg rocking-curve width is not attributable to the film (A-07): the text calls it the (001) reflection, which P63/mmc forbids, and a width that narrow implies micrometre lateral coherence, hard to reconcile with the grain-boundary scattering invoked on p. 3. It may be a misprint or a substrate reflection (speculation). Name the reflection and show film and substrate curves. Epitaxy itself is shown by the phi scans.
- Streaks show a flat surface, not a layer-by-layer mode (A-04).
- The Bragg angle of the phi-scan label (11-23) is 76.4 deg, not 61.2 deg; the paper's "2theta-chi" is not defined (A-08).
- No shake-up satellites are visible in Fig. 2(d) (B-02); loops are not saturated at 2 kOe (B-05).
- RRR read from Fig. 3(b) is 1.06, not 1.08 (C-03); the disorder statement holds for the stack (C-04).
- Second device not available (C-10).
- Weyl points are not excluded by a band path (D-01), so E-03 is not supported; calculation inputs unstated (D-03); "excellent agreement" is 10-28% (D-04); Tc inference assumes AHE follows M (D-08); the exchange-coupling explanation is intuition (E-02).
- The data link is a placeholder (E-05).
- rho_xx is printed in "uOhm" instead of uOhm cm; "Fig. 3(d)" is cited for rho_AHE; McGuire and Potter is dated 2003 (1975); [44] repeats [12].

## 6. References

[12]/[44] supports the classification but not a secure intrinsic placement. [10] supports the resistivity comparison and shows the buffer issue. [31]'s Co3Sn entry could not be accessed. [32] and [34] could not be opened. Records of the other references checked match, apart from the [34] year; [8] carries a publisher correction, which no finding here rests on.

## 7. Methods

Sound: MBE with calibrated sources on a buffered substrate, in-plane phi scans, a multi-direction circular Hall bar, standard antisymmetrization and OHE subtraction, and a dense Wannier AHC mesh. Gaps: composition and phase identification; buffer conduction; unsaturated normalized magnetometry; a scaling analysis with almost no range; no uncertainties, replicate growths or data.

## 8. What would settle the open questions

1. Composition (RBS or EDS) and STEM of the measured film.
2. Full-range XRD, including 20.8 deg, and off-specular reflections.
3. Pt(5 nm)/Al2O3 control for rho and Hall.
4. Absolute M(H) and M(T).
5. A thickness or disorder series for AHE scaling.
6. Non-magnetic control for the offset; DFT inputs; supplement and data.

Items 1 and 2 would resolve I-1; with item 5 they would address I-2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: The film is Co3Sn | not established |
| A-02: First realization of Co3Sn | not established |
| A-03: Structure P63/mmc with A-B bilayers | not established |
| B-03: Easy-plane ferromagnetism | established in part |
| B-04: Curie temperature above 300 K | established in part |
| C-09: sigma_AHE about 90, temperature independent | established in part |
| D-05: AHE is intrinsic Berry curvature | not established |
| E-01: Stacking controls the properties | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The film is Co3Sn | 3 | Unsupported | Critical | High |
| A-02 | First realization of Co3Sn | 3 | Unsupported | Critical | High |
| A-03 | Structure P63/mmc with A-B bilayers | 2 | Unsupported | Critical | High |
| A-04 | Layer-by-layer growth from RHEED | 1 | Partially Supported | Minor | Medium |
| A-05 | Single-phase film | 2 | Unsupported | Major | Medium |
| A-06 | Lattice parameter agrees with theory | 2 | Partially Supported | Major | High |
| A-07 | Mosaicity from the rocking curve | 2 | Unsupported | Minor | Medium |
| A-08 | Epitaxy and no domains | 1 | Partially Supported | Minor | High |
| B-01 | Metallic Co and Sn, no oxide | 1 | Supported | none | Medium |
| B-02 | Shake-up satellites | 1 | Contradicted | Minor | Medium |
| B-03 | Easy-plane ferromagnetism | 2 | Partially Supported | Major | High |
| B-04 | Curie temperature above 300 K | 2 | Partially Supported | Major | High |
| B-05 | Normalization at saturation | 1 | Contradicted | Minor | High |
| B-06 | Hall saturation matches magnetization | 2 | Unsupported | Major | Medium |
| C-01 | Metallic behaviour | 1 | Partially Supported | Major | High |
| C-02 | Resistivity comparable to other kagome metals | 1 | Supported | none | Medium |
| C-03 | Residual resistivity ratio | 1 | Contradicted | Minor | High |
| C-04 | Disorder-dominated scattering | 1 | Partially Supported | Minor | Medium |
| C-05 | Field-symmetric offset is AMR | 2 | Contradicted | Major | Medium |
| C-06 | OHE subtraction | 1 | Supported | none | High |
| C-07 | Carrier density | 2 | Cannot Evaluate | Major | Medium |
| C-08 | rho_AHE nearly temperature independent | 2 | Partially Supported | Major | High |
| C-09 | sigma_AHE about 90, temperature independent | 2 | Partially Supported | Major | High |
| C-10 | Second device reproduces | 1 | Cannot Evaluate | Minor | High |
| D-01 | No Weyl points | 2 | Unsupported | Minor | Medium |
| D-02 | Berry curvature hotspots | 2 | Supported | none | Medium |
| D-03 | Calculated AHC | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Excellent agreement | 2 | Partially Supported | Minor | High |
| D-05 | AHE is intrinsic Berry curvature | 2 | Unsupported | Critical | High |
| D-06 | Intrinsic regime | 2 | Partially Supported | Major | High |
| D-07 | Temperature independence indicates Berry curvature | 2 | Unsupported | Major | High |
| D-08 | T independence implies high Tc | 1 | Partially Supported | Minor | Medium |
| E-01 | Stacking controls the properties | 2 | Unsupported | Critical | High |
| E-02 | Higher Tc from direct stacking | 2 | Unsupported | Minor | Medium |
| E-03 | Moderate AHE because no Weyl points | 2 | Unsupported | Minor | Medium |
| E-04 | Co3Sn2S2 benchmark | 1 | Supported | none | High |
| E-05 | Data availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Meier et al., CoSn-type compounds | full_text | confirmed |
| C-002 | Cheng et al., epitaxial kagome (CoSn) films | full_text | confirmed |
| C-003 | Cheng et al., Fe3Sn2 atomic layer epitaxy | full_text | confirmed |
| C-004 | Dutta et al., Pt-group film resistivity | full_text | confirmed |
| C-005 | Nagaosa et al., Anomalous Hall effect | full_text | confirmed |
| C-006 | Onoda et al., quantum transport theory of AHE | full_text | confirmed |
| C-007 | Sankar et al., Fe3Sn films | full_text | corrected |
| C-008 | Ye et al., Fe3Sn2 | full_text | confirmed |
| C-009 | Liu et al., Co3Sn2S2 | full_text | confirmed |
| C-010 | Biesinger et al., XPS | metadata | unverified |
| C-011 | Jain et al., Materials Project | metadata | unverified |
| C-012 | McGuire and Potter, AMR | metadata | unverified |

## Appendix C: Limits of this review

The supplement (wide-range XRD, Hall analysis, second device) was not available. [32], [34] and the database entry behind [31] were not opened. Outside sources were read as arXiv preprints, not published versions, except the Fe3Sn paper [C-007], whose published text (not its supplement) was opened. Values read from figures carry reading uncertainty. The Pt resistivity used is from annealed sputtered films on TiN, not this buffer. Sn volatility, the beam-pressure-to-flux conversion, ion-gauge sensitivity factors, the angular form of anisotropic magnetoresistance, the (0001) selection rule and XPS satellite behaviour are the reviewer's knowledge or calculation, not verified against a source in this run.
