# Review of "Reentrant Superconductivity and Supercurrent Rectification in a Focused-Ion-Beam-Fabricated Tungsten Island–Platinum Hybrid Structure"

| | |
|---|---|
| Paper | arXiv:2612.36441v1 |
| Notices on the paper | none found (arXiv abstract page opened in Phase 7: v1 only); none printed on the PDF |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in focused-ion-beam-deposited W/Pt structures on Bi0.91Sb0.09: a superconducting transition, zero resistance that is lost and recovered with in-plane field, a critical-current asymmetry that changes sign with field at 4.30 K, and two dissipation thresholds. The transport observations are largely visible in the data. The statement that only the lower critical current rectifies has no data for the upper one, rectification data exist for one structure only, and the proposed mechanism (weak inter-island links, phase-slip lines, coupling through Pt, spin–orbit coupling) is not tested against ordinary alternatives such as field misalignment, vortex edge barriers or heating.

**In plain language.** The device carries current without resistance, and at one temperature it carries slightly more one way than the other when a magnet is applied. That much is seen in one device. Why it happens, and whether it happens only at the lower of two current limits, has not been shown.

## 2. What the paper establishes

- Sample a superconducts with onset near 5.9 K and zero resistance below about 4.6 K (A-04), above the value reported for an earlier FIB tungsten strip (A-05).
- Zero resistance is lost and recovered with increasing in-plane field in two structures, with peaks that move with temperature (B-01, B-02, B-03); the upper critical field follows from the stated criterion (B-04).
- At 4.30 K and ±20 mT, sample a has a critical-current asymmetry whose sign follows the field; traces for both field and current signs are shown (C-01). At 0.35 K the ±20 mT traces coincide (C-05).
- The V–I curves show two dissipation thresholds and intermediate steps (D-01).

## 3. Main problems

### 3.1 Critical

None. Each headline observation survives at least in a narrower form.

### 3.2 Major

#### I-1: No data show that the upper critical current does not rectify (C-06)

Every dV/dI trace with reversed field stays at the lower threshold: 0.45–0.58 mA at 0.35 K and |I| ≤ 0.22 mA at 4.30 K (Fig. 4). The upper critical current is about 0.33 mA at 4.3 K and about 1.04 mA at 0.35 K (Fig. 5d). The word "exclusively", and the conclusion that ties rectification to phase-slip dissipation in weak regions, rest partly on this comparison. Measuring ΔIc at the upper threshold would settle it.

#### I-2: Reproducibility is stated, not shown (C-02)

The text says similar behaviour was seen in four samples, but only sample a has rectification data, and Fig. 1 defines three measurable structures (a, bc, d) on the device. Data for each sample, identified, would resolve this.

#### I-3: The mechanism is not tested (E-01, E-02, A-01)

No control lacks the Pt layer, no measurement identifies phase-slip lines, the field alignment is not reported, and no angle dependence is shown. Vortex edge barriers and screening currents give diode effects in ordinary films, and an out-of-plane component as small as 0.01° can mimic an in-plane effect (Hou et al., arXiv:2205.09276). The tungsten islands of the title are not resolved in these devices; the cited characterisation is of W deposited directly on Bi0.91Sb0.09. Spin–orbit coupling is allowed by the geometry but not probed (E-03, listed as minor).

#### I-4: The lower critical current is not shown to be a phase-slip onset (D-06)

The fit temperature Tc* = 4.90 K is compared with the zero-resistance temperature of 4.6 K. Any critical current must vanish where zero resistance ends, so the closeness does not identify phase slips, and no phase-slip diagnostic is measured. Microwave-driven V–I (Shapiro steps) or local imaging would settle it.

## 4. Minor and cosmetic points

- C-04: the Fig. 4d error bars are not defined and each equals 10% of its own value. The points from 60 mT up scatter by several µA (−0.7 to 4.1), far more than those bars, and there is no zero-field point. The 20 mT asymmetry stands; values and trend at higher fields do not.
- A-02: Fig. 1d shows Pt touching the flake on both sides of the narrow SiO2 block, so the Pt layer is not electrically isolated.
- A-03: the critical currents include data down to 0.35 K, not only well above 1.8 K.
- A-06: a broad transition does not show that coupling is through Pt.
- B-05, B-06: the reentrance mechanism is untested; zero-field voltage steps do not bear on it.
- C-03: the joint-reversal symmetry holds to a few µA only.
- D-02: heating is argued against only by an unshown absence of hysteresis, although about 12 µW is dissipated just below the upper jump. Pulsed V–I and both sweep directions would settle it.
- D-03: the two model forms are fitted to different ranges; above 3.8 K they are nearly indistinguishable (rms 0.019 and 0.021 mA on 6 points).
- D-04: the Ambegaokar–Baratoff relation describes a zero-voltage tunnel supercurrent, but the upper jump starts near 12 mV; IcHigh × R_N is about 49 mV against about 1.2 mV for one junction.
- D-05: the IcLow points at 4.78 and 4.90 K lie above the zero-resistance temperature and are comparable to the 0.1 mV criterion divided by the resistance.
- E-03: spin–orbit coupling as the origin is offered as a possibility and not tested; the conclusion does not rest on it.
- E-04: the Pt barrier in the cited precedent is magnetised by an adjacent ferrimagnet.
- E-05 (cosmetic): [21] is cited for the Pt-interface superconductivity; the work reporting it is [23].
- E-06: the basis for engineering tunable rectifiers is a motivation, not yet a demonstration.

## 6. References

Most deep-dived references support their use. [21] does not report what it is cited for. [15] and [22] support narrower statements (magnetised Pt; islands on a different surface). [29] is applied outside the zero-voltage condition. [13] and [34] support part of what they are attached to. Several were read only as abstracts. [15] carries a 2022 Author Correction whose text could not be loaded; the point used here is in the article's title.

## 7. Methods

Fabrication parameters and geometry are stated, raw V–I and dV/dI traces are shown, both polarities are compared at 20 mT, and the fit parameters reproduce. Gaps: no repeats or defined uncertainties, no field-alignment procedure, no heating test, no Pt-free control, no data statement, and no excitation current for the magnetoresistance.

## 8. What would settle the open questions

1. ΔIc at both thresholds at 4.30 K, repeated, with H = 0 and ±H (smallest set for I-1, C-04).
2. The same for each of the other structures (I-2).
3. Field-angle dependence with out-of-plane field nulled (I-3).
4. Pulsed V–I with both sweep directions (D-02, D-04).
5. Pt-free control, imaging of the gap region, and microwave (Shapiro) measurements (I-3, I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: W islands on Pt, superconducting | established in part |
| A-04: onset 5.9 K, zero below 4.6 K | established |
| B-01: reentrant superconductivity | established |
| C-01: field-reversing asymmetry at 4.30 K | established |
| C-02: seen in four samples | established in part |
| C-05: none detected at 0.35 K | established |
| C-06: only the lower critical current rectifies | established in part |
| D-01: steps and two critical currents | established |
| E-01: crossover to weak-link transport | established in part |
| E-02: rectification from phase-slip onset in weak regions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | W islands on Pt | 2 | Partially Supported | Major | Medium |
| A-02 | SiO2 isolates Pt | 1 | Contradicted | Minor | Medium |
| A-03 | transition attributed to W | 1 | Partially Supported | Minor | High |
| A-04 | onset and zero-R temperatures | 1 | Supported | none | High |
| A-05 | Tc above earlier FIB-W | 1 | Supported | none | High |
| A-06 | coupling through Pt | 2 | Unsupported | Minor | Medium |
| B-01 | reentrance | 2 | Supported | none | High |
| B-02 | peak fields | 1 | Supported | none | High |
| B-03 | reentrance in second structure | 1 | Supported | none | High |
| B-04 | Hc2 extraction | 1 | Supported | none | High |
| B-05 | vortex/phase-slip origin | 2 | Unsupported | Minor | Medium |
| B-06 | consistency with steps | 2 | Unsupported | Minor | Medium |
| C-01 | field-reversing asymmetry | 2 | Supported | none | High |
| C-02 | four samples | 2 | Partially Supported | Major | High |
| C-03 | joint-reversal invariance | 1 | Partially Supported | Minor | Medium |
| C-04 | ΔIc versus field | 2 | Partially Supported | Minor | High |
| C-05 | none at 0.35 K | 2 | Supported | none | Medium |
| C-06 | only IcLow rectifies | 2 | Partially Supported | Major | High |
| D-01 | two critical currents | 1 | Supported | none | High |
| D-02 | no hysteresis, not thermal | 2 | Unsupported | Minor | Medium |
| D-03 | AB vs Bardeen | 1 | Partially Supported | Minor | High |
| D-04 | crossover in IcHigh | 2 | Unsupported | Minor | Medium |
| D-05 | IcLow power-law fit | 1 | Partially Supported | Minor | High |
| D-06 | IcLow is phase-slip onset | 2 | Unsupported | Major | Medium |
| E-01 | crossover to weak links | 2 | Partially Supported | Major | Medium |
| E-02 | SRE tied to phase slips | 2 | Partially Supported | Major | Medium |
| E-03 | spin-orbit origin | 2 | Unsupported | Minor | Medium |
| E-04 | precedent in [15] | 1 | Partially Supported | Minor | Medium |
| E-05 | citation for interface SC | 1 | Partially Supported | Cosmetic | Medium |
| E-06 | basis for rectifiers | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hou et al., arXiv:2205.09276 | full_text | confirmed |
| C-002 | [15] Jeon et al. 2022 | abstract | confirmed |
| C-003 | [21] Qu et al. 2013 | abstract | confirmed |
| C-004 | [23] Qu et al. 2018 | full_text | confirmed |
| C-005 | [22] preprint arXiv:2301.00086 | full_text | confirmed |
| C-006 | [33] Clem et al. 1987 | abstract | confirmed |
| C-007 | [29] Ambegaokar and Baratoff 1963 | abstract | confirmed |
| C-008 | [18] Sun et al. 2013 | full_text | confirmed |
| C-009 | [19] Córdoba et al. 2013 | abstract | confirmed |
| C-010 | [20] Kumar et al. | abstract | confirmed |
| C-011 | [34] Bawa et al. 2015 | full_text | confirmed |
| C-012 | [13] Guo et al. 2008 | abstract | confirmed |
| C-013 | [35] Eley et al. 2012 | abstract | confirmed |
| C-014 | [25] Bagwe et al. 2024 | abstract | confirmed |
| C-015 | [27] Vodolazov 2007 | abstract | confirmed |
| C-016 | [28] Chen et al. 2009 | abstract | confirmed |
| C-017 | [17] Sivakov et al. 2003 | abstract | confirmed |
| C-018 | [26] Paradiso et al. 2019 | abstract | confirmed |
| C-019 | Courtois et al. 2008, doi:10.1103/PhysRevLett.101.067002 | abstract | confirmed |

## Appendix C: Limits of this review

No supplementary material or raw data exist to check against. Values were read from the PDF's vector figures. Several references were read only as abstracts ([13], [15], [17], [19]–[21], [25]–[29], [33], [35]); the published version of [22] was not read (its preprint was); [1]–[12], [14], [16], [24], [30]–[32] were checked as records only and no finding rests on them. Phase 7 was done by a separate agent.
