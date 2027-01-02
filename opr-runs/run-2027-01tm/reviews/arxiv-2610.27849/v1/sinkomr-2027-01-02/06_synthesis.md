# Review of "On the origin of nonreciprocal charge transport in topological insulator BiSbTeSe2"

| | |
|---|---|
| Paper | arXiv:2610.27849v1 (listed as Appl. Phys. Lett. 129, 163103 (2026), doi:10.1063/5.0349993; published text not read) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a second-harmonic resistance, odd in an in-plane field and linear in current and field, in one dual-gated BiSbTeSe2 flake. The signal peaks near the total-resistance maximum, changes sign on both sides, and is much weaker without gating at low temperature. Those observations stand. The mechanism assignment (spin–momentum-locking inhomogeneity rather than hexagonal warping) is not established: the angle test cannot exclude warping without the crystal orientation, and thermoelectric voltages with the same symmetry are not tested. Quantitatively, the coefficient differs by a factor of about 2 between figures, the Bi2Se3 benchmark is wrong by about 1000 according to the cited source, and "robust up to 300 K" describes a signal that has fallen at least about a hundredfold.

**In plain language.** The device passes current slightly differently in the two directions when a magnetic field is applied, and a voltage on the gates controls how much. That is shown clearly. Why it happens, how big the effect is compared with other materials, and whether it is still useful at room temperature are much less certain.

## 2. What the paper establishes

- Linearity of the field-odd second-harmonic resistance in current and field at 20 K (B-01).
- A gate dependence with an extremum near the resistance maximum and two sign reversals (C-01).
- A roughly tenfold or larger enhancement over the zero-gate signal at low temperature (E-01).
- Device behaviour: metallic-surface-like R(T) and a single dual-gate resistance ridge (A-02, A-03).
- Angle dependence consistent with γ I·(P×B), P along z, at zero gate (D-07).
- Opposite-sign contributions from the two surfaces and the inversion argument for the bulk are sound background (C-03, D-02, D-03).

Good practice shown: field antisymmetrization, a current series, a frequency series and three rotation planes.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is not discriminated (D-01, D-05, D-06, D-08, F-03)

The angle argument: the x–z scan is null, taken to mean warping is not dominant (p.6). The null does count against warping for most current directions, but not for all. Ref. 12's preprint shows that in warped Bi2Se3 the out-of-plane signal is present for current along ΓK and negligible along ΓM, while in-plane signals persist [C-001]. The flake's orientation is not given, and the scans were at zero gate. The sign reversals also follow from a two-surface version of the warping model (D-06; derivation assumes ε_b fixed). The near-neutrality maximum requires the two surfaces to be unequal there, and the 1/|ε_F|³ theory is stated to hold only for |ε_F| ≫ B, Γ0 [C-003]. A Nernst voltage from a vertical temperature gradient would have the same current, field and angle symmetries; a rough estimate makes it unlikely to be large enough, but no measurement excludes it. The generalisation to topological insulators as a class rests on this one device.

**Resolution:** crystal orientation or a second current direction at (−2 V, 2 V); independent ε_t and ε_b and fits of both models; a thermal control.

#### I-2: The size of γ is not reproducible from the figures (C-04)

At 20 K, 1 T, 5 µA, (−2 V, 2 V): R2ω = −3.3 Ω (Figs. 2a,b, 5a) and −7.0 Ω (Fig. 3b). With the printed formula and R0 ≈ 1.9 kΩ these give γ ≈ 350 and 740 A⁻¹T⁻¹; the paper quotes about 500. An unstated peak-current convention would give 490 from the smaller value. **Resolution:** state the convention and raw R0, V2ω and current for each dataset.

#### I-3: The Bi2Se3 comparison is wrong (F-01)

Table I lists γ = 5 A⁻¹T⁻¹ for Ref. 12. That work's preprint gives R2ω = 45 mΩ at 9 T, 0.55 mA, 60 K, with R ≈ 1818 Ω (read at 125 K), so γ = 0.005 A⁻¹T⁻¹ [C-001]; Ref. 11's geometry-normalised table and Ref. 20 agree [C-002, C-005]. The stated "two orders of magnitude" becomes about five in γ. Because γ scales as 1/width and no width is given, even that is not a materials comparison. The published version of Ref. 12 was not opened. **Resolution:** correct the entry and compare γ × width.

#### I-4: Room-temperature robustness and application (E-02, F-05)

γ falls from about −520 A⁻¹T⁻¹ at 20 K to a few (0 to −10 by reading) at 300 K (Fig. 5c). The 300 K trace in Fig. 5a tilts by only about 0.03 Ω at 1 T, inside its plotted linewidth. A response is clear at intermediate temperatures and persists weakly at 300 K, but no noise floor or repeat shows how reliable it is there; "robust" and a room-temperature use are not shown. **Resolution:** an expanded 300 K sweep with uncertainty.

#### I-5: Suppression attributed to bulk states (C-02)

The signal is small at large |Vtg|, but no data show that the Fermi level has entered bulk bands there. **Resolution:** Hall density and band-edge estimate.

## 4. Minor and cosmetic points

- A-01, B-03: evidence only in the supplement (Cannot Evaluate).
- A-04: a resistance maximum is not by itself a charge-neutrality point of both surfaces.
- B-02: Fig. 2c is labelled V_xy while the caption says V_xx; −29 µV does not match 16.5 µV expected from Fig. 2a.
- D-04: from the stated inputs the two-surface denominator should be (ε_t²+ε_b²)², and γ should not carry I_TSS.
- D-09: "previous works" is uncited and omits the current-direction condition.
- E-03, E-04: the 75 K correlation and bulk-shunting explanation are not quantified.
- F-02: 7.4 A⁻¹T⁻¹ is not in the Ref. 34 preprint, which attributes that signal to the gate.
- F-04: the priority claim on temperature dependence could not be judged.
- Zero-gate sign differs between Fig. 4 and the low-temperature traces of Fig. 5b (D-07).
- Fig. 1d is labelled V_tg = 2 V where the caption says V_bg = 2 V.
- Wording: "maximin" (p.2), "a finite and clearly response" (p.5).

## 6. References

Ref. 11 supports its quoted value. Ref. 12 contradicts the Table I value and supports the angle argument only with a condition the paper omits. Ref. 14 supports the scalings, not their use as ε_F → 0. Ref. 34's preprint lacks both the quoted value and a frequency test. Ref. 20 supports its value. All reference records checked match; Refs. 2 and 30 carry publisher corrections that do not affect the claims.

## 7. Methods

Sound: antisymmetrization, current and frequency series, rotation in three planes. Gaps: no Hall densities or geometry; no lock-in phase or amplitude convention; no thermal control; unknown crystal orientation; one device; no uncertainties or data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. One self-consistent table of R0, current, V2ω, width and γ for Figs. 2, 3, 5.
2. Correct the Bi2Se3 entry.
3. Angle scans at (−2 V, 2 V) for two current directions with known axes.
4. Heater or transverse control for thermoelectric voltages.
5. Hall densities and fits of both two-surface models.
6. 300 K data with noise estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: linear in I and B | established |
| C-01: maximum near CNP, sign reversals | established |
| C-02: suppressed in bulk states | established in part |
| C-04: γ value | established in part |
| D-01: locking-inhomogeneity mechanism | established in part |
| E-01: tenfold gate enhancement | established |
| E-02: robust to 300 K | established in part |
| F-05: room-temperature platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | flake thickness | 1 | Cannot Evaluate | Minor | High |
| A-02 | surface-dominated transport | 1 | Supported | none | Medium |
| A-03 | single resistance ridge | 1 | Supported | none | High |
| A-04 | CNP location | 1 | Partially Supported | Minor | Medium |
| B-01 | linearity in I and B | 1 | Supported | none | High |
| B-02 | frequency independence | 1 | Partially Supported | Minor | Medium |
| B-03 | reversal and contact checks | 1 | Cannot Evaluate | Minor | High |
| C-01 | maximum and sign reversals | 2 | Supported | none | High |
| C-02 | suppression in bulk states | 2 | Partially Supported | Major | High |
| C-03 | bulk symmetry | 1 | Supported | none | Medium |
| C-04 | value of γ | 2 | Partially Supported | Major | High |
| D-01 | SML-inhomogeneity mechanism | 2 | Partially Supported | Major | Medium |
| D-02 | energy scaling of the two mechanisms | 1 | Supported | none | High |
| D-03 | opposite surfaces | 1 | Supported | none | High |
| D-04 | two-surface expression | 2 | Partially Supported | Minor | Medium |
| D-05 | origin of the maximum | 2 | Partially Supported | Major | Medium |
| D-06 | sign reversals as support | 2 | Unsupported | Major | Medium |
| D-07 | angular symmetry | 1 | Supported | none | Medium |
| D-08 | warping not dominant | 2 | Unsupported | Major | Medium |
| D-09 | prior xz responses | 1 | Partially Supported | Minor | High |
| E-01 | gate enhancement | 2 | Supported | none | Medium |
| E-02 | robust to 300 K | 2 | Partially Supported | Major | Medium |
| E-03 | 75 K onset | 1 | Partially Supported | Minor | Medium |
| E-04 | bulk suppression | 1 | Unsupported | Minor | Medium |
| F-01 | two orders over Bi2Se3 | 2 | Contradicted | Major | High |
| F-02 | Table I literature values | 1 | Partially Supported | Minor | Medium |
| F-03 | dominant role in TIs | 2 | Unsupported | Major | High |
| F-04 | temperature dependence uninvestigated | 2 | Cannot Evaluate | Minor | Low |
| F-05 | room-temperature platform | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Nat. Phys. 14, 495 (preprint) | full_text | confirmed |
| C-002 | Fu et al., Nano Lett. 22, 7867 (preprint) | full_text | confirmed |
| C-003 | Dyrdał et al., PRL 124, 046802 (preprint) | full_text | confirmed |
| C-004 | Kölling et al., PR Applied 24, 014024 (preprint) | full_text | confirmed |
| C-005 | Wang et al., PRB 106, L241401 (preprint) | full_text | confirmed |
| C-006 | Ahn et al., Electron. Mater. Lett. (2025) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S7 were not available: no arXiv ancillary files, and the publisher page returned HTTP 403. D-04, D-05 and E-04 might be answered there.
- The published APL version was not read.
- All sources were read as arXiv preprints, including those behind F-01 and D-08. Long sources were read in the parts relevant here.
- Values read from figures carry the stated reading uncertainties.
- Bibliographic notices on Refs. 2 and 30 were checked as records only.
- The Nernst estimate uses assumed geometry and thermal conductivity and could be off by an order of magnitude or more.
- One priority claim (F-04) was not resolved.
