# Review of "Signatures of superconductivity above 116 K in a pyramid nickelate under high pressure"

| | |
|---|---|
| Paper | arXiv:2612.33008v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistance drops with onsets up to 116.5 K in La4Ni3O8-δ crystals compressed in helium, after a structural transition near 21 GPa. The structural transition and the field-sensitive drops are well shown. What is not shown is that the drops are bulk superconductivity of the proposed pyramidal (T*) phase: there is no magnetic measurement, zero resistance is reached only near 3 K, and the single-crystal refinement behind the structure is reported only as a typical R1 value. "Signatures" of superconductivity with an onset near 116 K is supported, as is the absence of saturation in the data; a record transition temperature and a new structural motif are supported only in narrower forms.

**In plain language.** When squeezed very hard, these crystals start to lose some electrical resistance below about 116 K, and a magnetic field weakens the effect, as expected for superconductivity. Most of the resistance remains until far lower temperatures, and the tests that would show that the bulk of the material is superconducting were not reported. The idea that a particular arrangement of atoms is responsible is possible but not yet demonstrated.

## 2. What the paper establishes

- The crystals show the known 105 K stripe transition in resistance, susceptibility and heat capacity (B-08, B-10), a cation ratio near 4/3 (B-04) and powder and single-crystal patterns matching La4Ni3O8 (B-02, B-03, B-06).
- A first-order structural transition occurs near 21 GPa at room temperature, seen in two powder runs and in agreement with earlier work (C-01, C-03).
- The stripe transition is absent at 6.1 GPa (D-01).
- Resistance drops that a magnetic field suppresses appear in every crystal for which field data are shown (D-06, D-09), with onsets rising with pressure to 116.5 K at 68.2 GPa in one crystal (D-05) and 110 K at 71 GPa in another (D-08). Zero resistance appears near 3 K (D-04). As signatures of superconductivity, this stands (E-01).
- The onset is still rising at the highest pressure in all three crystals, with no plateau (E-04). The rise in Crystal #6 is slower above 51.5 GPa (about 0.5 against 1.5 K/GPa), but split at 47 GPa the two rates are similar (1.06 and 1.15 K/GPa).
- Using helium and repeating the pressure trend on three crystals are strengths of the transport work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Bulk superconductivity of the pyramidal phase is not shown (E-02, E-05)

The evidence is resistance alone. Much of the resistance remains well below the onset, zero is reached only near 3 K, and structure was measured at room temperature on other pieces than transport. Crystal #6 already has a small knee, a few ohms in size and poorly resolved, below about 20 K at 6.1 to 23.5 GPa, below the transition (Fig. 3a), so a low-temperature drop need not belong to the new phase. Field suppression and the absence of high-temperature drops below the transition support the word "signatures" (E-01), not the unqualified statement that superconductivity of this phase emerges. Intergrowth defects have been found in related reduced crystals and proposed as a host of weak superconductivity [C-011]. No measurement here excludes a minority phase or filaments. A diamagnetic signal with a volume fraction, and microscopy of measured crystals, would resolve this.

#### I-2: The pyramidal structure rests on data that are not shown (C-02)

One powder fit at 40.5 GPa is shown. For the single-crystal refinement the model came from, Methods give only R1 values typically below 4 % (p. 9); no coordinates, occupancies or data are given, and no comparison with the alternative oxygen arrangement is made. Earlier work proposed a similar rock-salt-block phase [C-007], so the model is plausible. Coordinates, occupancies, reflection data and a structure file would settle it.

#### I-3: "Highest Tc" compares a resistive onset with stronger demonstrations (E-03)

116.5 K is the highest nickelate onset found in this review's searches. The 96 K benchmark is also an onset, but its study reports zero resistance at 73 K and a Meissner signal for a sister composition [C-003]. The conclusion words it as an onset; the abstract says "highest Tc". The claim holds as "highest reported resistive onset signature".

## 4. Minor and cosmetic points

- The trilayer Hg cuprate is not a "T* structure" compound; T* cuprates are single-layer with Tc near 30 K (A-03).
- Field data are labelled 68.2 GPa in the text and panel and 67.1 GPa in the caption and Extended Data Fig. 4b (D-07).
- No data below 6.1 GPa support a stripe boundary at 3 GPa (E-07).
- The Fig. 5 region marked superconductor is drawn from onsets, and its run legend does not match the markers (E-08).
- Raman band positions vary between crystals (B-05); oxygen content is not measured (B-07, B-11).
- Metallic behaviour had been argued before from thermopower (B-09).
- The two-step transitions in the cited films have film-specific proposed causes, which need not apply to a crystal (D-03, not a fault).
- Non-hydrostatic runs and single-crystal intensities under pressure are mentioned but not shown (D-10, C-04).
- The suggested route to higher Tc rests on the points above (E-06).
- The printed DOI of ref. 3 is malformed.

## 6. References

Refs 3, 4, 5, 36, 40 and 47 report what they are cited for. Ref. 38 does not support the T* statement. Ref. 41 supports the absence of a metal in abstract and names the high-pressure structure T†. Ref. 43 supports the five-day reduction and records semiconducting resistance, together with an earlier thermopower argument for a metallic state. Ref. 48 attributes two-step transitions to substrate steps. Ref. 37 (preprint) reports a two-step transition in superstructure films. Ref. 39 was confirmed only as a record.

## 7. Methods

Helium medium, three crystals and field dependence are sound. The gaps are the missing magnetic measurement, onset uncertainties, contact and current details, oxygen content, single-crystal structural data and data deposition.

## 8. What would settle the open questions

1. Meissner or AC-susceptibility measurements under pressure with a volume fraction (smallest set for I-1, with item 2).
2. Electron microscopy of crystals from the measured batches.
3. The single-crystal refinement under pressure, with CIF files (I-2).
4. Low-temperature, field-dependent resistance below the transition pressure for Crystal #6 and others.
5. Onsets with uncertainties, and data above 75 GPa, to test the pressure trend further.
6. The raw data in a repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: signatures of superconductivity above 116 K | established |
| C-01: structural transition near 21 GPa | established |
| C-02: pyramidal high-pressure structure | established in part |
| D-05: onset rises to 116.5 K at 68 GPa | established |
| E-02: superconductivity emerges above the transition | established in part |
| E-03: highest Tc among nickelates | established in part |
| E-04: no saturation | established |
| E-05: pyramidal Ni as a new motif | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Previous Tc records | 1 | Supported | none | Medium |
| A-02 | 63 K at ambient pressure | 1 | Supported | none | Medium |
| A-03 | T* structure assigned to the trilayer cuprate | 1 | Contradicted | Minor | High |
| A-04 | Prior pressure work on La4Ni3O8 | 1 | Supported | none | Medium |
| A-05 | Cuprate Tc values | 1 | Supported | none | High |
| B-01 | Shorter reduction | 1 | Supported | none | High |
| B-02 | Powder pattern matches La4Ni3O8 | 1 | Supported | none | High |
| B-03 | Plate orientation | 1 | Supported | none | High |
| B-04 | La:Ni ratio | 1 | Supported | none | High |
| B-05 | Raman peaks | 1 | Partially Supported | Minor | Medium |
| B-06 | Single-crystal pattern at ambient pressure | 1 | Supported | none | Medium |
| B-07 | Crystal quality | 1 | Partially Supported | Minor | Medium |
| B-08 | 105 K transition | 1 | Supported | none | High |
| B-09 | Metallic resistance above 105 K | 2 | Partially Supported | Minor | Medium |
| B-10 | Susceptibility and heat capacity | 1 | Supported | none | High |
| B-11 | Choice of reduction time | 2 | Partially Supported | Minor | Medium |
| C-01 | Structural transition near 21 GPa | 2 | Supported | none | High |
| C-02 | Pyramidal high-pressure structure | 2 | Partially Supported | Major | Medium |
| C-03 | Lattice response | 1 | Supported | none | High |
| C-04 | Single-crystal intensity changes at 22.8 GPa | 2 | Cannot Evaluate | Minor | High |
| D-01 | Stripe transition gone at 6 GPa | 1 | Supported | none | High |
| D-02 | Two resistance drops at 28.8 GPa | 2 | Supported | none | High |
| D-03 | Comparison with two-step films | 1 | Supported | none | High |
| D-04 | Zero resistance near 3 K | 2 | Supported | none | Medium |
| D-05 | Onset of 116.5 K at 68 GPa | 3 | Supported | none | Medium |
| D-06 | Field suppression | 2 | Supported | none | High |
| D-07 | Pressure of the field measurements | 1 | Contradicted | Minor | Medium |
| D-08 | Crystal #7 | 2 | Supported | none | High |
| D-09 | Field dependence across crystals | 2 | Supported | none | High |
| D-10 | Non-hydrostatic runs | 1 | Cannot Evaluate | Minor | High |
| E-01 | Signatures of superconductivity above 116 K | 3 | Supported | none | Medium |
| E-02 | Superconductivity emerges above the transition | 3 | Partially Supported | Major | Medium |
| E-03 | Highest Tc among nickelates | 3 | Partially Supported | Major | Medium |
| E-04 | No indication of saturation | 2 | Supported | none | Medium |
| E-05 | Pyramidal Ni as a new motif | 3 | Partially Supported | Major | Medium |
| E-06 | Route to higher Tc | 2 | Partially Supported | Minor | Low |
| E-07 | Stripe phase gone below 3 GPa | 2 | Unsupported | Minor | High |
| E-08 | Three-phase diagram | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., Nature (2026), doi:10.1038/s41586-026-11385-8 | abstract | confirmed |
| C-002 | Cai et al., arXiv:2608.02042 | full_text | confirmed |
| C-003 | Li et al., Nature 649, 871, doi:10.1038/s41586-025-09954-4 | abstract | confirmed |
| C-004 | Zhou et al., Natl. Sci. Rev. 13, nwag151, doi:10.1093/nsr/nwag151 | abstract | confirmed |
| C-005 | Chu, Deng and Lv, Physica C 514, 290, arXiv:1502.04686 | full_text | confirmed |
| C-006 | Gao et al., Phys. Rev. B 50, 4260, doi:10.1103/PhysRevB.50.4260 | abstract | confirmed |
| C-007 | Cheng et al., Phys. Rev. Lett. 108, 236403, doi:10.1103/PhysRevLett.108.236403 | abstract | confirmed |
| C-008 | Zhang et al., PNAS 113, 8945, arXiv:1601.03711 | full_text | confirmed |
| C-009 | Asano et al., arXiv:1904.07541 | full_text | confirmed |
| C-010 | Liu et al., Nano Lett. 26, 12409, doi:10.1021/acs.nanolett.6c03024, arXiv:2610.27729 | full_text | confirmed |
| C-011 | Ahn et al., arXiv:2609.19686 | full_text | confirmed |
| C-012 | Zhang et al., Phys. Rev. Lett. 122, 247201, doi:10.1103/PhysRevLett.122.247201 | abstract | confirmed |
| C-013 | Nie et al., Nature 652, 628, doi:10.1038/s41586-026-10352-7, arXiv:2509.03502 | full_text | confirmed |
| C-014 | Schilling et al., Nature 363, 56, doi:10.1038/363056a0 | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 41 and several others were read only as abstracts; the publisher copy of ref. 41 was refused (403). Full-text sources were read in the passages relevant to the claims.
- Ref. 39 (the original 134 K report, C-014; the value was confirmed in ref. 38) and most background references were not read; background references without identifiers were not record-checked.
- The search for a higher nickelate onset was a web search, not an exhaustive survey.
- Values read from plots carry the uncertainties given in the extraction; the low-pressure step in Fig. 3a occupies a small part of the panel.
- No raw data or structure files were available. Phase 7 was done in a separate context by the same model.
