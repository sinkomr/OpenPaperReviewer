# Review of "Spontaneous Circular Dichroism and Memory Effect from Surface Defects in Altermagnetic MnTe"

| | |
|---|---|
| Paper | arXiv:2610.41797v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports hysteretic 633 nm circular dichroism in a flux-grown MnTe crystal, shifted in field, that disappears after mechanical polishing and is not seen in a thin film. It concludes that the signal comes from surface defects, that there is a memory effect set by the cooling field, and that the transport anomalous Hall effect (AHE) is likely not intrinsic. The loops, their sign reversal between 150 and 200 K and the loss of signal after polishing are well shown. Cooling in a positive field goes with positive shifts near 100 K, but reversal by negative cooling is not established: one −3 T loop is hardly shifted, some loops after +3 T cooling are shifted negative, and zero-field loops scatter widely. The step from "removed by polishing" to "surface defects, not bulk altermagnetism, and so the AHE is not intrinsic" skips damage, orientation and sample-dependence alternatives, and no Hall data are shown.

**In plain language.** The crystal shows a magnetic-optical signal that vanishes when its surface is ground and polished. That shows the signal depends on the surface as it was grown. It does not show that defects cause it, or that a related electrical effect in this material is unimportant. The paper also does not show clearly that the direction of the cooling field sets the direction of the shift.

The coercive fields, loop centres and step sizes quoted below were computed in this review by fitting a step plus a linear background to each branch of the vector curves in the figures. They reproduce the loop-width changes stated for Fig. 2b.

## 2. What the paper establishes

- Hysteretic CD loops in the as-grown crystal (B-01), with step sign reversing between 150 and 200 K in three temperature series (B-03).
- Loops shifted from zero field, by up to 1.4 T (C-01), and different from one cool-down to the next (B-05).
- Loop width changes after the first sweep following a +5 T cool (C-05).
- No hysteresis on the polished surface where measured (D-01) and none above a few 10^-5 in the film (D-02); both are useful controls.
- The standard relation for the CD (A-01) and the procedure statements (A-02, A-03, E-05, E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Surface-defect and not-bulk conclusion (D-06, D-04)

Polishing removes the loop on one crystal. It also leaves a mechanically damaged, strained layer within optical depth, probes a new position and possibly a different face (no orientation given; Fig. 3b shows inclined facets). No defect is observed. Bulk crystals with cleaved faces show spontaneous Kerr signals at 1550 nm, assigned to altermagnetic order in one study [C-001] and to self-doping, in disjoint patches, in another [C-002]. What stands is that the loop belongs to the as-grown surface state of this crystal (D-04); that defects cause it is not shown, and it does not exclude bulk order. Cleaving, etching or annealing the polished crystal, with orientation and composition analysis, would settle it.

#### I-2: The AHE is not shown to be extrinsic (E-03)

No Hall measurement is shown for the crystal with the MCD. The paper's film and two further crystals are said to have an AHE and no MCD; a sensitivity limit, which the paper offers, leaves the link untested. Reference [19] sees spontaneous AHE in free-standing bulk crystals only at 200–300 K [C-003], unlike an MCD largest below 150 K, and its transport samples were polished. Same-crystal Hall and MCD, before and after surface treatment, would settle it.

### 3.2 Major

#### I-3: Cooling-field control of the shift is shown only in part (C-02, C-04)

Fig. 2a at 200 K gives centres +0.38 T (+3 T cool), −0.09 T (−3 T) and −0.16 T (0 T): the order is as claimed, but the −3 T loop is not shifted relative to the zero-field one, with one loop per sign. Zero-field cools at 200 K give +0.53, −0.20 and −0.16 T, and the Fig. 1c loop after +3 T cooling is at −0.29 T (taken after earlier sweeps). In Fig. 1c every loop from 150 to 237.5 K is shifted to negative field, against the caption and p. 3. Positive shifts after positive cooling do appear at 100–137.5 K (Figs. 1c, 2b), but no negative cool was done there. Repeated alternating ±3 T cools near 100 K would settle it.

#### I-4: Title and memory effect hold in a weaker form (C-09, C-03)

The title attributes the memory effect to surface defects, while p. 5 says defects are unlikely to cause it; what is shown is history dependence on the as-grown surface (Fig. 2b; positive shifts after positive cooling near 100 K). The proposed secondary spin population is not detected by any measurement (C-08).

#### I-5: Domain map (B-06)

The Fig. 1d map spans about ±1.4×10^-3, some 35–65 times the full step between domain states at 200 K (3–5.5×10^-5), so it does not show time-reversed domains as it stands.

#### I-6: Support not shown or borrowed (D-03, D-05, E-01, E-02)

The two extra crystals have no data. The hematite references [45–47] contain no before-and-after polishing test that was found [C-006, C-007, C-012]. Agreement of temperature scales with earlier AHE data holds mainly for films [C-003, C-004], and no same-sample comparison supports the shared-origin hypothesis.

## 4. Minor and cosmetic points

- No loop above 237.5 K is shown for the onset "around 250 K" (B-02).
- The stated direction of the zero-field shift above the sign change holds for run 1 only (B-04).
- Several Fig. 1e values cannot be recovered from Fig. 1b: at 87.5 K about −20×10^-6 against −45 plotted, and a 250 K point has no loop (B-07). The sign change is visible in the raw loops.
- The secondary spin population is a labelled proposal without a measurement (C-08).
- Ref. [22] reports a surface AHE but ties it to bulk altermagnetic order, not defects (D-08).
- Fitted step sizes vary by about 1.6 times below 150 K (B-08).
- "A second magnetic system is required" is stronger than the argument (C-06); the training statement from [38] could not be checked (C-07).
- Priority claim not assessed (C-10). The preprint of [18] reports a vertical magnetization shift, not an opposite horizontal one (C-11).
- Hopping consistency is not testable (D-07); [22] has no optical CD data in its preprint (E-04).
- Reference [19] is dated 2026 in the paper and 2025 on arXiv; [22]'s current title differs.

## 6. References

[19], [36], [37], [41] support the statements they are cited for, [19] only in part for the temperature comparison. [18] supports the null CD but, in preprint form, not the opposite-direction bias. [22] supports a surface-dominated AHE only, not a defect origin, and no optical CD data were found in its preprint. [45]–[47] do not show that polishing is harmless. [38] could not be read.

## 7. Methods

Sound: distinct data in all panels; before/after and film controls; reproducible width changes. Gaps: no optical-setup description, spot size or power; no coercive-field table or Fig. 1e procedure; no replication of cooling-field signs; domain map without reference; polished surface uncharacterised; no transport on the measured crystal; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) cleave/etch/anneal the polished crystal, with orientation check, and repeat loops at several spots; (2) Hall measurement on the same crystals.

Then: repeated ±3 T and 0 T cools with tabulated coercive fields; reference-subtracted domain maps; raw data and the Fig. 1e procedure; data for the CVT crystals; spot size and sensitivity for the film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: hysteresis in a bulk crystal below 250 K | established |
| C-01: loop shifted from zero field | established |
| C-02: cooling-field sign sets the shift | established in part |
| C-03: memory effect | established in part |
| C-09: effects arise from surface defects (title) | established in part |
| D-01: gone after polishing | established |
| D-02: none in thin films | established |
| D-04: bulk-crystal hysteresis from surface defects | established in part |
| D-06: MnTe MCD not from bulk altermagnetic order | not established |
| E-03: AHE likely not intrinsic | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Standard small-off-diagonal expression. | 1 | Supported | none | High |
| A-02 | Procedure statement; the facet is not characterised. | 1 | Supported | none | High |
| A-03 | Micrometres exceed any plausible penetration depth. | 1 | Supported | none | Medium |
| B-01 | Clear hysteretic loops in the as-grown crystal below about 230 K. | 2 | Supported | none | High |
| B-02 | Steps seen up to 237.5 K; no loop at 250 K is shown. | 2 | Partially Supported | Minor | Medium |
| B-03 | All three temperature series reverse step sign between 150 and 200 K. | 2 | Supported | none | High |
| B-04 | True for the first run only; the second run and Fig. 2a give different shifts. | 2 | Partially Supported | Minor | High |
| B-05 | Centres differ by 1.15, 0.29 and 0.73 T at the three temperatures. | 1 | Supported | none | High |
| B-06 | Map values are tens of times larger than the loop signal at 200 K. | 2 | Unsupported | Major | Medium |
| B-07 | Several plotted values cannot be recovered from Fig. 1b. | 2 | Contradicted | Minor | Medium |
| B-08 | Fitted step sizes vary by about 1.6 times below 150 K. | 2 | Partially Supported | Minor | Medium |
| C-01 | Shifts up to 1.4 T are plainly visible. | 2 | Supported | none | High |
| C-02 | Positive cooling goes with positive shifts; reversal by negative cooling is not established. | 2 | Partially Supported | Major | Medium |
| C-03 | History dependence is seen; controllable cooling-field memory is not shown. | 2 | Partially Supported | Major | Medium |
| C-04 | At 150 K and above the loops in Fig. 1c are shifted to negative field. | 2 | Contradicted | Major | High |
| C-05 | Recomputed widths 1.31, 1.77, 1.67, 1.59, 1.75 T match. | 2 | Supported | none | High |
| C-06 | A frozen source of bias is needed, but it need not be a distinct magnetic system. | 2 | Partially Supported | Minor | Medium |
| C-07 | The review article could not be opened. | 1 | Cannot Evaluate | Minor | Low |
| C-08 | No measurement detects the proposed population. | 3 | Unsupported | Minor | Medium |
| C-09 | Surface dependence is shown; defects, and a defect origin of the memory, are not. | 3 | Partially Supported | Major | Medium |
| C-10 | A priority claim; no systematic search was made here. | 2 | Cannot Evaluate | Minor | Low |
| C-11 | The preprint of [18] reports a vertical shift, not an opposite horizontal one. | 1 | Unsupported | Minor | Medium |
| D-01 | Null at about 10^-5 from 5 to 150 K. | 2 | Supported | none | High |
| D-02 | No loop within noise; earlier null results on such films agree. | 2 | Supported | none | Medium |
| D-03 | Neither the transport nor the optical data are shown. | 2 | Unsupported | Major | High |
| D-04 | The loop belongs to the as-grown surface state; defects are not shown. | 3 | Partially Supported | Major | Medium |
| D-05 | No opened source compares a surface before and after polishing. | 2 | Unsupported | Major | Medium |
| D-06 | One polished crystal and one film cannot exclude a bulk origin in MnTe. | 3 | Unsupported | Critical | Medium |
| D-07 | No testable link between hopping and the optical loop. | 2 | Unsupported | Minor | Medium |
| D-08 | Ref. [22] reports a surface AHE, but ties it to bulk altermagnetic order, not defects. | 2 | Partially Supported | Minor | High |
| E-01 | Films agree roughly; unstrained bulk AHE is reported only at high temperature. | 2 | Partially Supported | Major | Medium |
| E-02 | No same-sample comparison, and the paper's own samples dissociate the two. | 3 | Unsupported | Major | Medium |
| E-03 | No transport was measured on the crystal, and the shared origin is unshown. | 3 | Unsupported | Critical | High |
| E-04 | Ref. [18] reports null CD; the preprint of [22] has no optical CD data. | 1 | Partially Supported | Minor | Medium |
| E-05 | Matches the source. | 1 | Supported | none | High |
| E-06 | Established background, consistent with opened sources. | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Watanabe et al., Altermagnetic domains in MnTe with large spontaneous magneto-optical Kerr rotation, arXiv:2604.14947v2 (2026) | full_text | confirmed |
| C-002 | W. Yang et al., Giant spontaneous Kerr effect and its self-doping dependence in altermagnetic MnTe, arXiv:2604.21021v4 (2026) | full_text | confirmed |
| C-003 | Z. Liu et al., Strain-tunable anomalous Hall effect in hexagonal MnTe, arXiv:2509.19582 (2025) | full_text | confirmed |
| C-004 | L.-J. Zhou et al., Surface-Dominated Anomalous Hall Effect in Altermagnetic MnTe Films, arXiv:2602.09363 (2026) | full_text | confirmed |
| C-005 | M. Chilcote et al., Stoichiometry-induced ferromagnetism in altermagnetic candidate MnTe, arXiv:2406.04474 (2024) | full_text | confirmed |
| C-006 | H. Yoshimochi et al., Large magneto-optical Kerr effect induced by collinear antiferromagnetic order, arXiv:2601.13723 (2026) | full_text | confirmed |
| C-007 | H. Pan et al., Experimental Evidence of Néel-order-driven Magneto-optical Kerr Effect in an Altermagnetic Insulator, arXiv:2512.07149 (2025) | full_text | confirmed |
| C-008 | C. Menil et al., Magnetic memory and distinct spin populations in ferromagnetic Co3Sn2S2, arXiv:2407.11836 (2024) | full_text | confirmed |
| C-010 | J. Nogués and I. K. Schuller, Exchange bias, J. Magn. Magn. Mater. 192, 203 (1999) | metadata | unverified |
| C-011 | O. J. Amin et al., Altermagnetism imaged and controlled down to the nanoscale, arXiv:2405.02409 (2024) | full_text | confirmed |
| C-012 | J. Luo et al., Symmetry-driven giant magneto-optical Kerr effects in altermagnet hematite, arXiv:2512.09451 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data were not available; curve-based values come from the figures' vector paths and a simple step fit, with about ±0.02 T for sharp switches and about ±0.2 T for gradual ones. Drift between branches affects step sizes.
- Journal versions of [18], [41], [45], [46] were not read (preprints used); [38] was not reached.
- Kerr results at 1550 nm do not transfer quantitatively to 633 nm.
- Judgements about polishing damage in MnTe rest on general experience, with no MnTe-specific source found.
- This is an AI-assisted draft for a qualified person to check.
