# Review of "Reversible field-free superconducting diode effect controlled by an antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2609.38003v1 |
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

The paper reports a superconducting diode effect at zero field in Al separated by a 2 nm AlAs barrier from the collinear antiferromagnet CuMnAs, with a polarity set by the history of an in-plane field, and attributes it to the remanent Néel state. The zero-field asymmetry is shown, and on one bar its sign follows the preparation field between 0.1 and 1 T. Control by the antiferromagnet is not shown. The most important reason: the diode polarity reverses by 0.1 T, whereas the magnetic readout offered as its counterpart (Fig. 4c) does not change sign until about 1.3 T. Trapped flux, which can produce the same field-history signature, is not tested.

**In plain language.** The authors built a superconducting wire on top of a special magnet and saw that it carries slightly more current one way than the other, even with no field applied. A large magnet pulse beforehand can change which way is favoured. The paper says the hidden magnetic order of the underlying material does this, but the two measurements meant to show it change at very different field strengths. Magnetic flux caught in the superconductor could explain the behaviour and was not ruled out.

## 2. What the paper establishes

- A well-characterized epitaxial CuMnAs/AlAs/Al stack (A-01), with superconductivity near 0.35 K for a 2.0 nm barrier and none seen for 1.5 nm (A-06, A-07).
- An average uncompensated moment below about 3e-3 µB/Mn (A-02), and, for bulk CuMnAs, broken time reversal with spin-degenerate bands (A-03, A-05).
- A zero-field-cooled diode efficiency of about 7 % with well-separated switching distributions (B-01, B-02).
- On the [010] bar, opposite switching-current order after −1 T and +1 T along [100] (B-03).
- A CuMnAs film without superconductor with a hysteretic, remanent even-order resistance for fields along [100] and little for [010] (C-02, C-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The diode and the magnetic readout switch at different fields (C-06, C-07)

In Fig. 3d the sign of η follows the preparation field by 0.1 T. In Fig. 4c, at ±0.1 T, R_even is still at its reset value; it crosses zero near ±1.3 to 1.45 T, and at ±1 T still has the reset sign. The mismatch is at least a factor of ten. Published measurements on other CuMnAs films put the reorientation for this field direction between about 1 and 2 T [C-003], in line with Fig. 4c. The two measurements used different samples and temperatures (5 K and 20 mK), and the diode reset field is not stated; neither is shown to close the gap. So the statements that the polarity dependence "closely mirrors" and that a "direct correspondence" is established do not stand. Resolution: R_even above Tc and η below Tc on one device with one protocol.

#### I-2: Trapped flux is not excluded (D-01, B-04)

The argument against flux is that a reference film without superconductor also has a remanence. A sample that cannot hold vortices cannot test them. The diode data show what flux would give: after ±1 T the switching current is about 35 % below the zero-field-cooled value (18.7 and 19.2 µA against 29.1 µA, read from Fig. 3a,b), while the text says the preparation does not suppress superconductivity; the structure sits near 0.1 T and is not monotonic. For a 5 µm strip, Φ0/w² is 83 µT, reached by a 0.1° tilt at about 50 mT. A ±1 T in-plane poling field sets the sign of a zero-field diode effect by trapped flux in PtBi2 [C-002], a paper the authors cite; in-plane-field diode polarity reversed with 0.01° misalignment in another study [C-001]. Resolution: after preparation, warm above Tc at zero field and re-measure.

#### I-3: Field polarity selecting the Néel sign is not shown (C-05)

A uniform field has no linear coupling to the sign of a fully compensated Néel vector, and along the easy axis it drives a spin-flop that is symmetric in ±H [C-003]. Deterministic 180° reversal in the cited readout work was written by current [C-004]. A field-sign dependence needs an uncompensated moment or other symmetry breaking, which is not identified. The orientation of the reference bar is not stated, although the second-order signal depends on it. Resolution: independent imaging of the states after ±H, or comparison with current-written states.

#### I-4: Antiferromagnetic control, and what follows from it (D-03, E-03, E-04)

The conclusion rests on I-1 to I-3. The AlAs variation changes whether the film superconducts (there are no diode data for 1.5 nm), so it does not test control. The [100] bar also raises an unaddressed question: for a uniform Néel vector exactly along [100], mirror symmetry would forbid nonreciprocity for a current along [100], yet that bar shows up to about 16 % (Ext. Data Fig. 4a). Tilted domains (the arrows in Ext. Data Fig. 5 are drawn off axis) or device imperfections could account for it; the paper does not say. Consequently the statements that neither spin splitting nor magnetization is required (E-03) and that the platform stores the polarity in the antiferromagnet (E-04) are not established. The film, between different top and bottom layers, also lacks the bulk PT symmetry that protects spin degeneracy. Resolution: persistence through a warm-up above Tc, reversal by current-induced Néel switching, and a control without magnetic order.

### 3.2 Major

#### I-5: The [100] bar reproduces the [010] bar only at low field, and the crystal-axis argument is incomplete (B-07, B-08)

At −1 T and +1 T the [100] bar gives about −3 % and −4 %: the same sign (Ext. Data Fig. 4a). Polarity reversal appears there only from about 0.05 to 0.2 T, although [100] preparation still gives more structure than [010]. So "same qualitative dependence" holds only in that narrower sense. The two bars argue against a field-current-angle dependence but not against a chip tilt, which also differs between the two field axes. Resolution: measure the [100] bar to higher field with repeats, and repeat with the chip rotated 90°.

#### I-6: The description of the reversal is stronger than Fig. 3d (B-05)

The sign follows the field polarity from about 0.02 to 1 T, but neighbouring points differ by 10 to 15 %; the extremes are near 0.1 to 0.15 T and the values at 1 T are about −6 and +8 %. "Evolves continuously" should be dropped or shown with repeats.

## 4. Minor and cosmetic points

- The SQUID bound excludes a uniformly uncompensated plane on average, not local stray fields: it corresponds to µ0 M ≈ 0.8 mT over a large area, and only local magnetometry of a prepared bar would settle that (D-02).
- The instability model predicts Tc above 1 K at seven layers, against 0.35 K measured (A-08).
- "Substantially weaker" response for [010] holds only at low field; at 1 T and above the magnitudes are similar to [100] (B-06).
- The XMLD images show zero-field texture and do not by themselves show the field anisotropy or the axis (C-03).
- Priority for identifying broken time reversal without spin splitting is not shown by the citations (A-04).
- Fig. 1d energy axis reads −0.1 at both ends.
- Error bars are undefined; no data or code statement; the Fig. 4 bar orientation and Fig. 3 reset field are missing.

## 6. References

Sources [27], [28], [29], [30], [10], [25], [19] support the sentences they are attached to; [22], [18], [15] and [16] support narrower ones. [27] and [29] also supply evidence against the paper's interpretation: a field-induced reorientation scale of 1 to 2 T and field-set polarity from trapped flux. The sources in this paragraph were read as preprints. Crossref lists an author correction to reference [9] [C-013]; only that record was seen (unverified), and nothing in this review rests on it.

## 7. Methods

Sound: structural characterization, the switching threshold and statistics for the zero-field distributions, and the arithmetic of the SQUID bound. Gaps: no alignment or thermal-reset test for trapped flux; a Néel readout on another wafer, at another temperature and of unstated orientation; one device per geometry with undefined error bars; no data statement; a model that does not reproduce Tc.

## 8. What would settle the open questions

The smallest set that resolves the Critical findings is items 1 to 3.

1. After ±H preparation, warm above Tc in zero field, cool and re-measure η. Antiferromagnetic memory survives; trapped flux does not.
2. Measure R_even (above Tc) and η (below Tc) on the same bar with identical reset and preparation fields, up to several tesla.
3. Write the Néel state by current, without any field, and test whether η reverses.
4. Null the out-of-plane field; rotate the chip by 90°; repeat on further devices.
5. A control film with Al on a non-magnetic layer of similar conductivity.
6. Local magnetometry and XMLD of states prepared with ±H.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: CuMnAs breaks time reversal without spin splitting (bulk) | established |
| B-01: zero-field diode effect after ZFC | established |
| B-05: polarity reverses with preparation along [100] | established in part |
| C-05: R_even branches are opposite Néel imbalances | not established |
| C-06: R_even mirrors the diode reversal | contradicted |
| C-07: direct correspondence with the antiferromagnetic state | not established |
| D-01: remanence is not from flux trapping | not established |
| D-03: the antiferromagnet controls the diode effect | not established |
| E-03: neither spin splitting nor magnetization required | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layer structure | 1 | Supported |  | High |
| A-02 | SQUID moment bound | 1 | Supported |  | High |
| A-03 | Broken time reversal without spin splitting | 1 | Supported |  | High |
| A-04 | Where the departure was identified | 1 | Partially Supported | Minor | Low |
| A-05 | Asymmetry reverses with Néel vector | 1 | Supported |  | High |
| A-06 | Superconductivity with the two barriers | 1 | Supported |  | High |
| A-07 | Sizable proximity coupling | 1 | Supported |  | Medium |
| A-08 | Agreement with the model | 2 | Partially Supported | Minor | High |
| B-01 | Zero-field-cooled diode effect | 2 | Supported |  | High |
| B-02 | Asymmetry exceeds switching spread | 1 | Supported |  | High |
| B-03 | Order of switching currents reverses at ±1 T | 2 | Supported |  | High |
| B-04 | Preparation does not suppress superconductivity | 2 | Contradicted | Major | High |
| B-05 | η versus preparation along [100] | 2 | Partially Supported | Major | High |
| B-06 | Weaker response for [010] preparation | 2 | Partially Supported | Minor | High |
| B-07 | The [100] bar behaves the same way | 2 | Partially Supported | Major | High |
| B-08 | Anisotropy tied to crystal axes | 2 | Partially Supported | Major | Medium |
| C-01 | Nonlinear response distinguishes reversed Néel states | 1 | Supported |  | High |
| C-02 | Field response of the reference bar | 2 | Supported |  | High |
| C-03 | XMLD-PEEM support for the easy axis | 1 | Partially Supported | Minor | Medium |
| C-04 | Remanent R_even hysteresis | 2 | Supported |  | High |
| C-05 | Branches are opposite Néel-domain imbalances | 3 | Unsupported | Critical | Medium |
| C-06 | R_even mirrors the diode reversal | 3 | Contradicted | Critical | High |
| C-07 | Direct correspondence established | 3 | Unsupported | Critical | High |
| D-01 | Flux trapping ruled out by the reference sample | 3 | Unsupported | Critical | High |
| D-02 | Stray fields disfavoured by SQUID | 2 | Partially Supported | Minor | Medium |
| D-03 | The antiferromagnet controls the diode effect | 3 | Unsupported | Critical | High |
| E-01 | Nonreciprocity needs broken time reversal | 1 | Supported |  | High |
| E-02 | Reversible control was elusive in Mn3Pt | 1 | Supported |  | High |
| E-03 | Neither spin splitting nor net magnetization is required | 3 | Unsupported | Critical | High |
| E-04 | Non-volatile platform | 2 | Unsupported | Major | High |
| E-05 | Terahertz writing | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-002 | N. Jiang et al., Zero-field superconducting diode effect induced by magnetic flux in a van der Waals superconductor trigonal PtBi2, arXiv:2512.05427 (2025) | full_text | confirmed |
| C-003 | M. Wang et al., Spin flop and crystalline anisotropic magnetoresistance in CuMnAs, Phys. Rev. B 101, 094429 (2020) | full_text | confirmed |
| C-004 | J. Godinho et al., Electrically induced and detected Néel vector reversal in a collinear antiferromagnet, Nat. Commun. 9, 4686 (2018) | full_text | confirmed |
| C-005 | L. Šmejkal et al., Electric control of Dirac quasiparticles by spin-orbit torque in an antiferromagnet, Phys. Rev. Lett. 118, 106402 (2017) | full_text | confirmed |
| C-006 | P. Tang et al., Dirac fermions in an antiferromagnetic semimetal, Nat. Phys. 12, 1100 (2016) | full_text | confirmed |
| C-007 | S. Sachin et al., Altermagnetic Superconducting Diode Effect in Mn3Pt/Nb Heterostructures, arXiv:2601.03366 (2026) | full_text | confirmed |
| C-008 | J. Li et al., Field-free superconducting diode enabled by geometric asymmetry and perpendicular magnetization, Adv. Mater. 38, e11414 (2026) | full_text | confirmed |
| C-009 | P. Wadley et al., Control of antiferromagnetic spin axis orientation in bilayer Fe/CuMnAs films, Sci. Rep. 7, 11147 (2017) | full_text | confirmed |
| C-010 | K. Olejník et al., Terahertz electrical writing speed in an antiferromagnetic memory, Sci. Adv. 4, eaar3566 (2018) | full_text | confirmed |
| C-011 | P. Wadley et al., Electrical switching of an antiferromagnet, Science 351, 587 (2016) | full_text | confirmed |
| C-012 | Xu, Luo, Tian and Hao, Néel-Vector Control of the Josephson Diode Effect in PT-symmetric Antiferromagnets, arXiv:2609.08278 (2026) | full_text | confirmed |
| C-013 | K.-R. Jeon et al., Author Correction to reference [9], Nat. Mater. (2022), doi:10.1038/s41563-022-01340-z | metadata | unverified |

## Appendix C: Limits of this review

- All outside sources whose text was opened were read as arXiv versions; published versions were not opened.
- Values from figures were read from 300 dpi crops of the preprint PDF; no raw data are available.
- The mirror-symmetry argument is this review's own derivation for an ideal film; it was not checked against an outside source.
- The historical remark in A-04 is recollection and unverified.
- The correction to reference [9] (C-013) could not be opened (publisher returned HTTP 503).
- References not listed in Appendix B were not opened.
