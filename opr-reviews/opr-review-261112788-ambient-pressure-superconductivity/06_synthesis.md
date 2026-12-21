# Review of "Ambient-pressure superconductivity in bulk single crystals of La5Ni4O10"

| | |
|---|---|
| Paper | arXiv:2611.12788, version v2 (20 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Eight of nine outside sources were opened and confirmed (four in full text, four at abstract level); one (the paper's Ref. 39, C-009) was seen only as a bibliographic record and no verdict rests on it.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports high-pressure growth of bulk single crystals of the four-layer Ruddlesden-Popper nickelate La5Ni4O13, reproduces the five-layer La6Ni5O16, and reduces La5Ni4O13 crystals with CaH2 to square-planar La5Ni4O10, which superconducts at ambient pressure with onset near 18 K. The central result holds: three independent probes (a resistive drop that shifts in field, diamagnetic shielding, and a bulk specific-heat anomaly corresponding to about half of the electronic specific heat) show bulk superconductivity in a single-phase, single-crystalline square-planar n = 4 compound (E-01, D-09). The small Hc2 anisotropy (γ ≈ 2-3.6) supports substantial coupling between the four-layer blocks near Tc (F-02, F-05). What does not hold as written is quantitative and interpretive: the "above 60 %" shielding fraction is uncorrected for a demagnetising factor that, for the stated crystal dimensions, is 0.17-0.39 rather than "minimal", and is normalised by masses inconsistent with those dimensions (C-04, C-08, C-10); the reduced phase is not shown to be "fully reduced" (B-07); and the closing claim that layer number alone tunes the Ni valence into the superconducting regime is not demonstrated (G-06). The most important reason is that the oxygen content, and hence the Ni valence on which the doping picture rests, is not measured with a stated uncertainty, and the single value given (O9.6) is below nominal.

**In plain language.** The authors made crystals of a new layered nickel oxide under very high pressure, then chemically pulled oxygen out of them. The resulting material becomes a superconductor at about 18 K (−255 °C) without any squeezing, and heat-capacity measurements show that roughly half of each sample, not just a thin surface layer, takes part. Some of the numbers used to describe how much of the sample superconducts are overstated, and the broader claim that simply changing the number of layers is enough to make this family superconduct is a reasonable hypothesis rather than something the paper demonstrates.

## 2. What the paper establishes

- **Bulk n = 4 crystals grown by HPHT** (A-01, A-03, A-09). Single-crystal XRD maps, PXRD Rietveld fits and Table 1 identify a monoclinic four-layer phase whose stacking period is 3.83 Å shorter than the five-layer phase, as expected for one fewer octahedral layer. Growth conditions are reported in full, and a pressure series (5 and 7 GPa) and an impurity-producing precursor are shown (SM5).
- **Single crystallinity survives topotactic reduction** (B-01). The reduced crystals give sharp single-crystal XRD maps and refine in I4/mmm with fluorite-type spacer oxygen.
- **Bulk superconductivity at ambient pressure** (E-01, D-01, D-04, D-09). The Cp hump is visible in raw data above both the fitted background and the parent compound; fSC = 1 − γ0/γn ≈ 53-57 % across nine choices of fitting ranges (D-07); the onsets from resistance, magnetisation and Cp agree within ~1 K. The specific-heat analysis is careful: an entropy-conservation constraint, residuals, fit-range sensitivity, a comparison with the parent phase, and explicit model comparisons for the anomaly shape are all shown (Topic 4).
- **Reproducibility across crystals and reduction conditions** (C-01, C-05, C-07, E-10). Shielding is shown for 4-5 crystals from each of three ampoules with masses listed, including over-reduced controls (SM8); all superconducting crystals share Tc ≈ 18 K.
- **Small Hc2 anisotropy** (F-01 to F-04, F-06). Three resistive criteria, WHH and GL fits, power-law exponents and the main systematic uncertainties (criterion spread, 0.4 K Tc offset between runs, misalignment) are reported openly in the SM. γ ≈ 1.9-2.4 at 90 % Rn without divergence near Tc, and the coherence lengths recompute as stated (2.95 nm, 1.22 nm).
- **A reproducible normal-state anomaly** near 95-100 K, hysteretic and field-independent, in all four transport crystals (E-06, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Shielding fraction: demagnetisation and normalisation (C-04, C-08, C-10).** The abstract's "shielding fraction above 60%" is the uncorrected 4πM/H of the best crystal at 10 Oe (≈ −0.85); at 50 Oe the small crystals give −0.55 to −0.63 (Fig. 3b, SM8a). The paper states, without giving a value, that the demagnetisation factor is "minimal" for in-plane field (p. 4), but its own dimensions, "typically 200×200×100–200 µm3", give N ≈ 0.31-0.39 by the cuboid formula of Prozorov and Kogan [C-005], and N ≈ 0.17 even for the thinner platelet implied by the stated masses. Corrected fractions are roughly 0.40-0.54 at 50 Oe and 0.52-0.71 at 10 Oe. Separately, the stated dimensions correspond to 0.028-0.056 mg at the paper's (correct) density of 7.04 g/cm3, not the stated 0.01-0.02 mg, and no balance precision is given for masses near 0.01 mg; since the volume is mass/ρ, the normalisation is uncertain by a comparable factor. ZFC shielding is also an upper bound on superconducting volume, especially when, as the paper proposes, reduction proceeds from the surface. The specific-heat fraction (≈ 56 %), which does not depend on mass or shape, independently supports "about half", so the bulk conclusion survives; the "above 60 %" figure and the "remarkably well" agreement (D-10) do not. *Would resolve it:* measured dimensions and masses with precision for each crystal, and demagnetisation-corrected fractions.

**Oxygen content and "full reduction" (B-07; also B-03, B-04, C-02).** The claim that reduction "proceeds essentially to completion, yielding a fully reduced La5Ni4O10 phase" rests on TGA (O = 9.605, below nominal, no uncertainty, atmosphere or sample mass stated), SEM-EDX (O9.5 ± 1.7, which cannot discriminate O8 from O11.5) and a c-axis trend that is computed inconsistently for n = 5 (2a instead of 2a sinβ; corrected, the trend is not linear) and does not test completeness. The paper's own data point to oxygen variation between and within crystals: 130 h reductions over-reduce, 44 % of the volume is not superconducting, and the Cp anomaly has two components the paper attributes to "regions of differing local oxygen content". Hydrogen uptake during CaH2 reduction, proposed for related nickelates [C-006], is not addressed. For the n = 5 analogue, Ref. 15 [C-001] states that single-crystal oxygen stoichiometry still needs microscale characterisation. *Would resolve it:* TGA with uncertainty on the measured batch, an oxygen-occupancy refinement (neutron or single-crystal X-ray) and a hydrogen check.

**"Layer number alone tunes the nickel valence into the superconducting regime" (G-06).** Only n = 4 is reduced and measured here. With Ref. 15 [C-001], two unsubstituted members (n = 4, 5) superconduct in bulk, at the same Tc ≈ 18 K, which the paper itself suggests "could indicate a similar oxidation state either from partial reduction in either case, or from charge order" (p. 7). The n = 3 point (Ref. 32 [C-002]) needs Pr or Y substitution, has ≈ 2 % volume fraction and may come from intergrowths. Actual valences are not measured (B-07). What stands is narrower: reduced RP nickelates form a bulk ambient-pressure superconducting platform. *Would resolve it:* measured Ni valence and Tc for several La-only bulk members.

## 4. Minor and cosmetic points

- **Framing contradicted by the paper's own citations.** The abstract's first sentence says superconductivity in RP nickelates has "so far been confined" to pressure or films (G-01), and that n = 4 and n = 5 were "previously accessible only as thin films" (A-04); the body cites bulk n = 5 growth and bulk ambient-pressure superconductivity in La6Ni5O12 (Ref. 15 [C-001]) and SC signatures in bulk (La,Pr)4Ni3O8 (Ref. 32 [C-002]).
- **Zero resistance** (E-03) is not shown within a stated resolution: the paint-contacted sample reaches ≲ 0.1 Ω at the noise level; epoxy-contacted samples keep ≈ 2 %. Fig. 4a and 4b captions disagree on S1's contacts; the paint method is missing from Methods. The residual is attributed to "surface decomposition in air" without a test (E-05); the 350 °C epoxy cure, above the 300 °C reduction temperature, is an untested alternative.
- **The ~90-100 K anomaly**: the interpretations offered (partially gapped Fermi surface, non-SC fraction) are untested (E-08), and the Discussion's statement that a coexisting "anisotropic charge order" "shows" the compound is underdoped (E-09) goes beyond the paper's own statement that the origin "remains to be clarified". Ref. 15 [C-001] attributes a similar anomaly in n = 5 to incomplete reduction.
- **Hc1 ≈ 1060 Oe** (C-03): extraction method not stated; the M(H) extremum is a full-penetration field; the shielding falls between 10 and 50 Oe; Fig. 3a's magnitude (~10 emu/cm3) is about an order of magnitude below what ~60 % shielding implies; units may be wrong.
- **γ0 as a normal fraction** (D-03) and **two components from oxygen regions** (D-08) are untested interpretations; the Discussion's "gapped insulating state with finite gamma" conflicts with the SM's "ungapped quasiparticles".
- **Diffusion-limited reduction** (C-06) rests on one larger crystal; ampoule-2 crystals show no mass trend. **Reduction as the principal limit** (G-05) is plausible but only three conditions were tried.
- **Bulk dome shift / "better crystallinity"** (G-04) is speculative; Nd-based films vs La-based crystals is an untested confound [C-003].
- **Parent-phase transport** (A-11, A-12): n = 4 resistivities span four orders of magnitude between configurations; the "factor of 10" between n = 4 and n = 5 cannot be read from Fig. 1h,j.
- **Synthesis interpretation** (A-07, A-08): pressure was not varied below 5 GPa; the precursor comparison changes La:Ni ratio together with mixing route.
- **Structure reporting** (A-05): P2/c (Table 1) vs P21/c (SM5) for La5Ni4O13; La6Ni5O16 "same space group" in text but P21/c vs P2/c in Table 1; no refinement statistics or CIF.
- **Number consistency** (Topic 6): Tc^onset 18.7 K (abstract) vs 18 K and 17.2 K in the body, criterion for 18.7 K unstated (E-02); anomaly "near 90 K" vs "near 98 K"; c_red(n = 4) 32.80 vs 32.752 Å; "Fig. 3d" cited for a magnetisation panel and "d,e,f" used twice in the Fig. 3 caption; Supplementary figures start at SM5.
- **Priority of the bulk n = 4 phase** (A-02) could not be evaluated beyond an arXiv search.
- No data or code availability statement (Topic 8).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All 44 references have DOIs or arXiv identifiers and all records match (scripts/verify_citations.py). One carries a correction notice (Ref. 39, Nat. Mater. 24, 1221; correction doi:10.1038/s41563-025-02394-5); nothing in this review rests on it. Deep-dives:

- **Ref. 15** (bulk La6Ni5O12) [C-001], full text: supports its uses in the body; contradicts the abstract's framing (G-01, A-04); reports a similar 94 K anomaly tied to incomplete reduction.
- **Ref. 32** ((La,Pr)4Ni3O8) [C-002], full text: supports in part; the paper's use as an n = 3 dome point omits the ≈ 2 % volume fraction, the Pr substitution and the possible intergrowth origin.
- **Ref. 17** (multilayer film phase diagram) [C-003], abstract: supports "signatures ... n = 4 to n = 8"; film Tc values in Fig. 4f not checked against its figures.
- **Ref. 16** (n = 5 films) [C-004], abstract: supports.
- **Ref. 40** [C-008], full text: supports the thin-film 2D Hc2 contrast (F-07).

Outside sources added by this review: Prozorov and Kogan on demagnetising factors [C-005, full text]; Si et al. on topotactic hydrogen [C-006, abstract]; Klemm, Luther and Beasley on Hc2 in layered superconductors [C-007, abstract].

## 7. Methods

- *Growth and phase identification* (Topic 1): sound conditions and lattice-parameter identification; refinement statistics missing; space group inconsistent.
- *Reduction and oxygen content* (Topic 2): the main gap; oxygen content lacks uncertainty, is below nominal, and is not measured on the crystals used for physical properties; hydrogen not checked.
- *Magnetometry* (Topic 3): good replication across crystals and conditions with ZFC and FC; demagnetisation, mass/dimension consistency and Fig. 3a units are gaps.
- *Specific heat* (Topic 4): careful and transparent background and robustness analysis; sample mass, parameter uncertainties and Cp in field are missing.
- *Transport* (Topic 5): Hc2 criteria and uncertainties well described; contact configuration, geometry, noise floor and per-sample contact method are not.
- *Consistency* (Topic 6) and *replication* (Topic 7): several small inconsistencies; spread among crystals is shown, but Cp, Hc2 and TGA are each from one specimen of unstated batch.
- *Availability* (Topic 8): no data statement.

## 8. What would settle the open questions

No Critical findings; the smallest set resolving the Major findings is marked *.

1. * Oxygen (and hydrogen) content with uncertainty on the batch used for Fig. 3-4: TGA in a stated atmosphere, plus an oxygen-occupancy refinement (B-07, G-06).
2. * Measured dimensions and masses with precision for each magnetisation crystal, and demagnetisation-corrected shielding fractions (C-04, C-08, C-10, D-10).
3. * Measured Ni valence (e.g. XAS) for reduced La-only n = 4 and n = 5 crystals alongside Tc (G-06).
4. Specific heat in magnetic field, to confirm the superconducting origin of both components and to test two components vs two gaps and the origin of γ0 (D-03, D-08).
5. Diffraction below 100 K for superlattice reflections, and the anomaly size against each crystal's SC fraction (E-08, E-09).
6. R(T) with stated noise floor, paint vs cured-epoxy contacts on one crystal (E-03, E-05).
7. Low-field virgin M(H) with corrected Hc1 extraction and checked units (C-03).
8. CIFs with refinement statistics; a sol-gel 5:4 growth; a growth below 5 GPa (A-05, A-07, A-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: HPHT growth of bulk La5Ni4O13 single crystals | established |
| A-03: reproduction of La6Ni5O16 | established |
| B-01: single crystallinity preserved on reduction | established |
| B-07: reduction essentially complete, fully reduced La5Ni4O10 | established in part |
| C-04: shielding / volume fraction above 60 % | established in part |
| D-01: specific-heat anomaly at Tc | established |
| D-04: fSC ≈ 56 % from 1 − γ0/γn | established |
| D-09: superconductivity is a bulk property | established |
| E-01: La5Ni4O10 is a bulk ambient-pressure superconductor | established |
| E-02: Tc^onset ≈ 18.7 K | established |
| E-06: anomaly near 90 K in all crystals | established |
| F-02: γ ≈ 2.4, finite as T → Tc | established |
| F-05: anisotropic 3D superconductivity with coupled blocks | established |
| G-06: layer number alone tunes Ni valence into SC regime | established in part |

## Appendix A: Verdict for every claim

Totals: 35 Supported, 15 Partially Supported, 8 Unsupported, 3 Contradicted, 1 Cannot Evaluate (62 claims). No Critical severities; 5 Major (B-07, C-04, C-08, C-10, G-06).

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HPHT growth of bulk La5Ni4O13 single crystals | 2 | Supported | none | Medium |
| A-02 | First bulk report of n = 4 | 2 | Cannot Evaluate | Minor | Low |
| A-03 | Reproduction of La6Ni5O16 | 1 | Supported | none | High |
| A-04 | "previously accessible only as thin films" | 1 | Contradicted | Minor | High |
| A-05 | P2/c structure with two Ni sites | 2 | Partially Supported | Minor | Medium |
| A-06 | Single-phase PXRD | 1 | Supported | none | Medium |
| A-07 | Pressure necessary but not a fine control parameter | 2 | Partially Supported | Minor | Medium |
| A-08 | Precursor homogeneity is decisive | 2 | Unsupported | Minor | Medium |
| A-09 | Stacking period grows by 3.8 Å | 1 | Supported | none | High |
| A-10 | 150 K anomaly in La5Ni4O13 | 2 | Supported | none | Medium |
| A-11 | Metallic, approximately linear resistance | 1 | Partially Supported | Minor | Medium |
| A-12 | Resistance falls by a factor of 10 with n | 1 | Unsupported | Minor | Medium |
| B-01 | Single crystallinity preserved on reduction | 2 | Supported | none | Medium |
| B-02 | BSE homogeneity | 1 | Supported | none | Medium |
| B-03 | Linear c-axis trend and full reduction | 2 | Partially Supported | Minor | Medium |
| B-04 | I4/mmm single phase, free of higher-oxygen impurities | 2 | Partially Supported | Minor | Medium |
| B-05 | EDX composition | 1 | Supported | none | High |
| B-06 | TGA oxygen contents | 1 | Supported | none | Medium |
| B-07 | Reduction essentially complete, fully reduced La5Ni4O10 | 2 | Partially Supported | Major | Medium |
| C-01 | Same Tc ≈ 18 K in every superconducting crystal | 1 | Supported | none | Medium |
| C-02 | Tc intrinsic to the fully reduced phase | 2 | Partially Supported | Minor | Medium |
| C-03 | Hc1 ≈ 1060 Oe from the M(H) loop | 2 | Unsupported | Minor | Medium |
| C-04 | Superconducting volume fraction exceeds 60 % | 2 | Partially Supported | Major | Medium |
| C-05 | About −0.65 for 0.01 mg direct-contact crystals | 1 | Supported | none | Medium |
| C-06 | Larger crystals show less, consistent with diffusion-limited reduction | 1 | Partially Supported | Minor | Medium |
| C-07 | 130 h reduction suppresses shielding to about −0.2 | 1 | Supported | none | Medium |
| C-08 | Demagnetisation factor is minimal for in-plane field | 1 | Unsupported | Major | Medium |
| C-09 | Background subtraction from over-reduced crystals | 1 | Supported | none | Medium |
| C-10 | Crystal size and mass | 1 | Contradicted | Major | High |
| D-01 | Specific-heat anomaly at Tc | 2 | Supported | none | Medium |
| D-02 | ΔCe/Tc ≈ 80 and γn ≈ 91 mJ mol-1 K-2 | 2 | Supported | none | Medium |
| D-03 | Finite γ0 means part of the sample stays normal | 1 | Partially Supported | Minor | Medium |
| D-04 | fSC = 1 − γ0/γn ≈ 56 % | 2 | Supported | none | Medium |
| D-05 | Jump consistent with BCS for half the sample | 2 | Supported | none | Medium |
| D-06 | La5Ni4O13 agrees with the fitted phonon background within 3 % | 1 | Supported | none | Medium |
| D-07 | fSC robust to fitting ranges (53-57 %) | 1 | Supported | none | High |
| D-08 | Two components from oxygen-content regions, not multi-gap | 2 | Partially Supported | Minor | Medium |
| D-09 | Superconductivity is a bulk property | 2 | Supported | none | Medium |
| D-10 | Shielding and Cp fractions "agree remarkably well" | 2 | Partially Supported | Minor | Medium |
| E-01 | La5Ni4O10 is a bulk, ambient-pressure superconductor | 2 | Supported | none | Medium |
| E-02 | Tc onset ≈ 18.7 K | 1 | Supported | none | Medium |
| E-03 | (Near) zero resistance with conductive paint | 2 | Partially Supported | Minor | Medium |
| E-04 | S2 onset 17.2 K, 50 % at 16.5 K, 98 % drop | 1 | Supported | none | Medium |
| E-05 | Residual resistance from surface decomposition in air | 1 | Unsupported | Minor | Medium |
| E-06 | Anomaly near 90 K in all crystals | 2 | Supported | none | Medium |
| E-07 | Hysteretic, field-independent | 1 | Supported | none | Medium |
| E-08 | Anomaly may arise from a partially gapped Fermi surface or the non-superconducting fraction | 2 | Unsupported | Minor | Medium |
| E-09 | Coexisting charge order places the compound in the underdoped regime | 2 | Unsupported | Minor | High |
| E-10 | All crystals from a batch superconduct | 1 | Supported | none | Medium |
| F-01 | Stronger suppression for H⊥, small anisotropy | 1 | Supported | none | High |
| F-02 | γ ≈ 2.4, finite as T → Tc | 2 | Supported | none | Medium |
| F-03 | Hc2∥ ∝ (1 − T/Tc)^n with n = 0.85-0.95 | 2 | Supported | none | Medium |
| F-04 | Coherence lengths exceed the plane spacing and interblock gap | 2 | Supported | none | High |
| F-05 | Anisotropic three-dimensional superconductor with coupled blocks | 2 | Supported | none | Medium |
| F-06 | Orbital Hc2∥(0) ≈ 63 T above the Pauli limit | 2 | Supported | none | Medium |
| F-07 | Thin films show (1 − T/Tc)^1/2 and diverging γ | 1 | Supported | none | Medium |
| G-01 | SC in RP nickelates "so far been confined" to pressure or films | 1 | Contradicted | Minor | High |
| G-02 | n = 5 film SC and signatures for n = 4-8 | 1 | Supported | none | Medium |
| G-03 | HPHT overcomes the thermodynamic limit on n | 2 | Supported | none | Medium |
| G-04 | Bulk dome shift; raised Tc suggests better crystallinity | 2 | Unsupported | Minor | Medium |
| G-05 | Reduction limits the SC fraction | 1 | Partially Supported | Minor | Medium |
| G-06 | A bulk platform where layer number alone tunes the Ni valence into the SC regime | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shi et al., arXiv:2610.20249 (paper's Ref. 15) | full_text | confirmed |
| C-002 | Ahn et al., arXiv:2609.19686 (paper's Ref. 32) | full_text | confirmed |
| C-003 | Pan et al., Science 392, 1390 (2026) (paper's Ref. 17) | abstract | confirmed |
| C-004 | Pan et al., Nat. Mater. 21, 160 (2022) (paper's Ref. 16) | abstract | confirmed |
| C-005 | Prozorov & Kogan, Phys. Rev. Applied 10, 014030 (2018) | full_text | confirmed |
| C-006 | Si et al., Phys. Rev. Lett. 124, 166402 (2020) | abstract | confirmed |
| C-007 | Klemm, Luther & Beasley, Phys. Rev. B 12, 877 (1975) | abstract | confirmed |
| C-008 | Hsu et al., Nat. Commun. 17, 3760 (2026) (paper's Ref. 40) | full_text | confirmed |
| C-009 | Liu et al., Nat. Mater. 24, 1221 (2025) (paper's Ref. 39) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material is appended to the PDF (SM5-SM10); figures SM1-SM4 are absent and nothing refers to them. No ancillary files on arXiv. No raw data available.
- Refs. 16, 17 (and the added C-006, C-007) were read at abstract level only; the film Tc values plotted in Fig. 4f were not checked against Ref. 17's figures. Ref. 39 was seen only as a record. Other references (e.g. Refs. 24-26, 33, 38, 43, 44) were record-checked but not opened; no verdict rests on them.
- The priority claim for bulk n = 4 (A-02) could not be evaluated without a database search.
- Values read from figures (shielding, residual resistance, anomaly temperatures) carry the precision of 100-400 dpi renderings.
- The run had no sub-agent tool: all phases, including Phase 7 verification, were done by one agent in one context (see 07_verification.md).
- No person has checked this review.
