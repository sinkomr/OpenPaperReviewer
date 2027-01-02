# Review of "Substitution modulated transition from semimetal to superconductor in ZrTe2−xSex with coexistence of nontrivial electronic topology"

| | |
|---|---|
| Paper | arXiv:2605.25906v1 |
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

The paper reports superconductivity in Se-substituted ZrTe2 crystals with a dome in Tc against x, and uses band calculations to argue that it coexists with a nontrivial Dirac semimetal and may be unconventional or topological. Resistive transitions, their suppression by field, and a calculated nontrivial Z2 at x = 0.15 hold. The attribution to Se, the calorimetric conclusions and the unconventional character do not: Te deficiency is not excluded, the heat-capacity figure and Table I disagree, and the diamagnetic signal points to at most a small shielded fraction if the measuring field was 1 Oe or more. The most important single problem is that bulk superconductivity is not demonstrated.

**In plain language.** Some crystals lose their electrical resistance when cooled to a few degrees above absolute zero. The measurements do not show that the whole crystal is superconducting, or that selenium is the cause. The stronger statements about exotic superconductivity are not supported by the data shown.

## 2. What the paper establishes

- Crystals with a single c-axis orientation and narrow rocking width were grown (A-01).
- Resistive transitions occur for nominal x = 0.07 to 0.20, reaching zero within noise for 0.10 to 0.20; x = 0.30 shows only the start of one (B-01 in narrowed form, B-06).
- The x = 0.15 transition moves down steadily with field (B-09).
- In the calculations: nearly unchanged DOS at EF (E-01), a nontrivial Z2 = 1 at x = 0.15, in line with published ZrTe2 values (E-06), and surface-weighted bands at all x (E-05).
- As a hedged statement, ZrTe1.85Se0.15 is a candidate worth testing for topological superconductivity (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The calorimetry does not show what Se changes (C-01, C-03, C-04, C-05, F-07)

Only one heat-capacity curve is shown (x = 0.15) and there is no Se-free measurement. Its fit, γ = 1.7547 mJ/mol K² and β = 0.9446 mJ/mol K⁴, reproduces the x = 0.30 row of Table I (n = 0.371, β = 0.94), not the x = 0.15 row (0.486, 1.53). The 201.9 K Debye temperature follows from β = 0.945 only with 4 atoms per formula unit instead of 3. The ZrTe2 value against which γ is said to fall (1.1 states/eV) and the 2.1 listed for "ZrTe1.75" are DFT results in Ref. [15] [C-001], and the measured 3.2 K there belongs to ZrTe1.8. The inference that superconductivity is not driven by the density of states leans on this comparison; the calculation supports it only for ideal, stoichiometric cells. Table I's two Se rows differ, but only one crystal is reported as measured, so they do not show a change with Se. Resolution: show the fits behind every row, with a ZrTe2 crystal measured the same way.

### 3.2 Major

#### I-2: Bulk superconductivity is not demonstrated, so unconventional and topological readings do not follow (D-01, D-02, D-03, D-04, D-05, F-03)

A field shift occurs for filaments as well as bulk. The magnetization is about −4×10⁻⁴ emu/g; full shielding would be about H/81 emu g⁻¹Oe⁻¹, so the fraction is 0.3 % if H = 10 Oe and 3 % if H = 1 Oe (H is not stated). The paper itself (p. 11) calls the signal of order 10⁻³ of that in an intercalated compound and suggests surface-confined superconductivity; nothing measured tells surfaces from filaments or a minority phase. A weak signal indicates a small shielded fraction, not unconventional pairing. The expected BCS jump, 2.5 mJ/mol K² at 4.6 K, is 11 % of Cp/T there but 0.5 % of the axis of Fig. 4, so the figure cannot show whether it is absent; if it were, that would favour a small fraction. No measurement probes topology below Tc. Resolution: shielding fraction with stated field, and Cp/T from 2 to 6 K in zero and high field.

#### I-3: Superconductivity is not isolated as an effect of Se (B-01)

The paper's Ref. [15] finds 3.2 K superconductivity in Te-deficient ZrTe1.8 grown the same way [C-001]. No Zr:(Te+Se) ratio or x = 0 control from this growth series is reported. The higher Tc here (up to 4.6 K) and its variation with x make a role for Se plausible, but do not isolate it.

#### I-4: The dome and phase diagram are stronger than the data (B-02, B-08, F-02)

The quoted 4.8 K is an onset; the legend of Fig. 2b gives 4.6 K at 90 % (about 4.5 K as read from the curve), and the x = 0.15 curve of Fig. 2c gives about 4.35 K, the value read for x = 0.10 in Fig. 2b. Each composition has one curve. Only the five Tc points of Fig. 3 are measured here; the calculated nontrivial range is wider than the superconducting range, so "coexists exactly" does not hold.

#### I-5: Statements with no data behind them: CDW and chemical pressure (B-07, C-08)

No CDW signature and no lattice parameter is shown; the work cited for the CDW state [53] studies TiSe2 [C-011].

#### I-6: The topological superconducting phase of the heterostructure model is not established (F-05)

Fig. 12c shows Γ-point levels against Zeeman splitting, without an invariant or edge modes.

## 4. Minor and cosmetic points

- A-02: the five XRD peaks are (002) to (006), not (001) to (005); the rocking curve is at the angle of the first of them, not of "(003)".
- A-03: a θ–2θ scan of one face does not establish phase purity.
- A-04: EDS values have no uncertainties.
- A-05: Se sits on the Te site, not in the van der Waals gap.
- B-03: x = 0.30 reaches 90 % near 2.0 K, not 2.4 K.
- B-04: no data for x > 0.3 are shown.
- B-05: "suppressed at 0.05% Se" appears to be a misprint.
- C-02: the fit covers about 2–12 K, not 0–180 K.
- C-06, C-07: λ is about 0.7–0.8 (0.73 with Fig. 4 inputs), usually called intermediate coupling.
- D-06: the "exclusively ZrTe2" statement rests on Ref. [8], which could not be read (unverified).
- E-02: interpolation is checked on bands at one composition only.
- E-03: a virtual crystal with unchanged symmetry should not turn a protected nodal line into a point.
- E-04: Fig. 10 gives Z2 = 0 at x = 0.45, against "x ≤ 0.45".
- E-07, E-08: proposed mechanisms are untested.
- F-04: the full gap of Fig. 12a follows from the assumed s-wave pairing, which the paper states.
- F-06: Ref. [56] is on FeSe1−xSx, not MoTe2.
- Ref. [17] gives a maximum of 4.4 K where the introduction quotes 4.5 K.

## 6. References

Refs. [15], [21], [7], [62], [63] support their main use; [15]'s calculated numbers are used in Table I without saying so. [18] and [56] were read as abstracts; [56] does not support the MoTe2 sentence. [53], cited for the CDW state, concerns TiSe2 under pressure. [8] could not be read. Records of the reference list matched on lookup, apart from a year difference for [92]; [47] is a web link presented as supplementary material and was not checked.

## 7. Methods

Sound: c-axis oriented crystals, zero resistance at three compositions, a systematic field study, and a supercell-against-interpolation band check with stated limits (GGA gap, no disorder). Gaps: stoichiometry and controls, magnetization protocol and volume fraction, heat-capacity resolution and table consistency, lattice parameters, repeat crystals, and experimental data only on request.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical finding and the bulk question.

1. Cp/T fits for ZrTe2, x = 0.15 and x = 0.30, consistent with Table I.
2. Cp/T from 2 to 6 K in zero and high field.
3. ZFC/FC magnetization with stated field and shielding fraction.
4. Zr:Te:Se analysis of measured crystals and an x = 0 control.
5. Several crystals per x, with c(x) and one Tc criterion, including x > 0.3.
6. A direct CDW probe at x = 0.07.
7. Tunnelling or phase-sensitive data below Tc; Chern number for the heterostructure model.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Se substitution induces superconductivity | established in part |
| B-02: Tc peaks at x = 0.15 with 4.8 K | established in part |
| B-08: phase diagram from CDW to semiconductor | established in part |
| C-01: calorimetry shows Se changes γ and lattice modes | not established |
| E-06: nontrivial Z2 and (001) surface states (calculated) | established |
| F-01: candidate for topological superconductivity | established |
| F-02: Dirac semimetal coexists exactly with SC | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (00l) orientation | 1 | Supported | none | Medium |
| A-02 | Reflection indices and rocking curve | 1 | Contradicted | Minor | High |
| A-03 | Phase purity from θ–2θ | 1 | Partially Supported | Minor | High |
| A-04 | EDS compositions | 1 | Partially Supported | Minor | Medium |
| A-05 | Se site | 1 | Contradicted | Minor | High |
| B-01 | Se substitution induces superconductivity | 2 | Partially Supported | Major | Medium |
| B-02 | Dome and peak Tc | 2 | Partially Supported | Major | High |
| B-03 | x = 0.30 transition | 1 | Contradicted | Minor | High |
| B-04 | No superconductivity above x = 0.3 | 2 | Unsupported | Minor | High |
| B-05 | Suppression at "0.05 %" | 1 | Unsupported | Minor | High |
| B-06 | Filamentary at x = 0.07 | 1 | Supported | none | High |
| B-07 | CDW coexistence | 2 | Unsupported | Major | High |
| B-08 | Phase diagram | 2 | Partially Supported | Major | High |
| B-09 | Field shift | 1 | Supported | none | High |
| C-01 | Calorimetry shows Se changes γ and lattice | 2 | Unsupported | Critical | High |
| C-02 | Fit range | 1 | Contradicted | Minor | High |
| C-03 | Table I against Fig. 4 | 2 | Contradicted | Major | High |
| C-04 | γ decrease against ZrTe2 | 2 | Unsupported | Major | High |
| C-05 | Not driven by DOS | 2 | Partially Supported | Major | Medium |
| C-06 | λ = 0.79 | 1 | Partially Supported | Minor | High |
| C-07 | Coupling strength | 1 | Partially Supported | Minor | Medium |
| C-08 | Chemical pressure | 2 | Unsupported | Major | High |
| D-01 | Not filamentary | 2 | Unsupported | Major | High |
| D-02 | Weak diamagnetism as unconventionality | 3 | Unsupported | Major | High |
| D-03 | Intrinsically topological | 3 | Unsupported | Major | High |
| D-04 | Missing specific-heat anomaly | 2 | Unsupported | Major | High |
| D-05 | BCS contradicted | 3 | Unsupported | Major | High |
| D-06 | "Exclusive" behaviour | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Calculated DOS | 1 | Supported | none | Medium |
| E-02 | Interpolation validity | 2 | Partially Supported | Minor | Medium |
| E-03 | Nodal line to Dirac | 2 | Unsupported | Minor | Medium |
| E-04 | Z2 range | 2 | Contradicted | Minor | High |
| E-05 | Surface states persist | 1 | Supported | none | Medium |
| E-06 | Nontrivial Z2 at x = 0.15 | 2 | Supported | none | Medium |
| E-07 | Mechanism of gap opening | 1 | Unsupported | Minor | Medium |
| E-08 | Disorder suppresses CDW | 2 | Unsupported | Minor | Medium |
| F-01 | Candidate platform | 2 | Supported | none | Medium |
| F-02 | DSM and SC coexist | 2 | Partially Supported | Major | High |
| F-03 | Intrinsic superconductor | 3 | Unsupported | Major | High |
| F-04 | Fully gapped surface states | 2 | Partially Supported | Minor | High |
| F-05 | Topological SC in heterostructure | 3 | Unsupported | Major | Medium |
| F-06 | Citation for MoTe2 | 1 | Unsupported | Minor | Medium |
| F-07 | Literature rows of Table I | 1 | Contradicted | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. E. Correa et al., Superconductivity in Te-deficient ZrTe2, J. Phys. Chem. C 127, 5162 (2023) | full_text | confirmed |
| C-002 | S. Zhu et al., Pressure-induced superconductivity and topological quantum phase transitions in the topological semimetal ZrTe2, Advanced Science 10, 2301332 (2023) | full_text | confirmed |
| C-003 | X. Zhu et al., Superconductivity and charge density wave in ZrTe3-xSex, Scientific Reports 6, 26974 (2016) | full_text | confirmed |
| C-004 | X. Zhu, H. Lei, C. Petrovic, Coexistence of bulk superconductivity and charge density wave in CuxZrTe3, Phys. Rev. Lett. 106, 246404 (2011) | full_text | confirmed |
| C-005 | L. E. Correa et al., Evidence for multiband superconductivity and charge density waves in Ni-doped ZrTe2, J. Alloys Compd. 907, 164477 (2022) | full_text | confirmed |
| C-006 | Z. Muhammad et al., Transition from semimetal to semiconductor in ZrTe2 induced by Se substitution, ACS Nano 14, 835 (2020) | abstract | confirmed |
| C-007 | R. Sun et al., Chemical pressure boost record-high superconductivity in van der Waals materials FeSe1-xSx, Adv. Funct. Mater. 31, 2102917 (2021) | abstract | confirmed |
| C-008 | L. de Faria et al., Superconductivity, antiferromagnetism, and charge density waves in ZrTe3 intercalated with terbium, J. Alloys Compd. 1005, 175919 (2024) | metadata | unverified |
| C-009 | Y. Tian, N. Ghassemi, J. H. Ross, Topological nodal line in ZrTe2 demonstrated by nuclear magnetic resonance, Phys. Rev. B 102, 165149 (2020) | full_text | confirmed |
| C-010 | I. Kar et al., Metal-chalcogen bond-length induced electronic phase transition from semiconductor to topological semimetal in ZrX2, Phys. Rev. B 101, 165122 (2020) | full_text | confirmed |
| C-011 | R. D. H. Hinlopen et al., Lifshitz transition enabling superconducting dome around a charge-order critical point, Science Advances 10, eadl3921 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [8] was not read (publisher not opened; SSRN record without text; no arXiv copy). D-06 is Cannot Evaluate.
- Refs. [18] and [56] were read as abstracts only; other cited sources in Appendix B, except [8], were read as arXiv versions.
- Ref. [53] was read as arXiv:2308.02475v1; the remaining references were checked as records only.
- The authors' data repository and the linked tutorial were not opened; no raw data were available.
- Values read from plots carry the stated reading uncertainties. The magnetization estimate depends on the unstated field.
- The EDS accuracy remark in A-04 and the remarks marked as judgement are not source-checked.
