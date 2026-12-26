# Review of "Junction-free polarity-tunable superconducting diode effect enables XNOR logic operation"

| | |
|---|---|
| Paper | arXiv:2609.09097v1 |
| Notices on the paper | none found on the arXiv record |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a superconducting diode effect on NbSe2 voltage contacts in an Fe3GeTe2/NbSe2/Fe3GeTe2 stack, with magnetic-history-controlled polarity at zero magnet setting, up to 29.7 % efficiency at 50 mT, and an XNOR truth table built from the field-odd diode. The nonreciprocity, its reversal with premagnetization, the rectification and the truth table are visible in the data. The attribution to magnetic proximity is not established: no control without Fe3GeTe2 exists, the large applied-field diode does not track the magnet's magnetization, and published NbSe2 and plain-film diodes show comparable effects without a ferromagnet. This is the most important problem. The quoted efficiency also depends on an unstated sub-microvolt critical-current criterion, and the account of prior work does not say that a ferromagnetic Fe3GeTe2/NbSe2 zero-field diode with reversible polarity is already reported.

**In plain language.** The device lets current flow without resistance more easily in one direction than the other, and this can be switched with a magnetic field. That part is shown. The paper has not shown why it happens: several ordinary effects could do the same. The headline efficiency of 30 % holds only if the first trace of voltage counts as the end of superconductivity.

## 2. What the paper establishes

- A superconducting transition on the NbSe2 contacts near 6.5 K (A-04) and a junction magnetoresistance that grows on cooling (A-07).
- A nonreciprocity whose sign follows the ±1 T magnetic history and reverses as that field is swept (B-04), with little difference between outward and return current branches (B-08), vanishing at 6 K (C-01).
- A zero-magnet-setting efficiency of about 11 % after −1 T, at voltage onset (B-03); the value recomputes from Fig. 4c.
- An odd-in-field diode peaking near ±50 mT, with matching maps for both field sweep directions (D-02, D-04).
- A proof-of-principle XNOR truth table with field and current as inputs (F-01).

The printed efficiencies recompute from the plotted onset currents, and the rectification and logic traces agree with the V–I curves.

## 3. Main problems

### 3.1 Critical

#### I-1: Attribution to magnetic proximity is not established (E-01, B-06)

The evidence is that ΔIc depends on magnetic history and field. Exchange proximity is not the only thing that does that.

- There is no NbSe2 device without Fe3GeTe2, or with an insulating spacer.
- The applied-field diode (about 0.1 mA at ∓50 mT) is twice the remanent value, has the opposite sign to the magnetization a positive field produces, and fades by ±0.4 T where the magnet is aligned (Fig. 3c).
- Few-layer NbSe2 without a ferromagnet reaches η ≈ 30 % (in this paper's definition) at about 35 mT [C-001]. Plain superconducting films give diodes through vortex edge barriers and screening currents, and non-volatile ones through the stray field of a ferromagnetic film (in-plane magnetized there) [C-002]. The first comparison is with 2–5-layer NbSe2, so for a 35 nm flake the second is the closer one.
- Order-of-magnitude estimate: B ~ μ0M·t/(2πr) ≈ 15 mT for μ0M ~ 0.4 T (assumed, not verified), t = 231 nm, r = 1 µm. Outside the flake this stray field is opposite to M, which matches the sign of the remanent diode against Fig. 3c.

The sign change of the remanent diode near ±0.28 T suggests that a sample magnet is involved, but it does not separate exchange from stray field or explain the larger applied-field diode.

These points do not show that proximity is absent. They show that it has not been separated from simpler causes. A bare-NbSe2 device and a spacer device of the same shape, under the same field history, would settle it.

### 3.2 Major

#### I-2: The "field-free", F3GT-spin-controlled state is not pinned down (B-01, B-02, B-05)

- The magnet's remanent field after ±1 T is not reported. The diode changes strongly within tens of mT (Fig. 3c). The sharp switching in Fig. 2b makes magnet remanence unlikely to be the whole cause (my judgement).
- Fig. 3d sweeps ±1.5 T in both directions, yet both maps look the same near B = 0. Fig. 2b implies ΔIc(0) of about ±0.04 mA in the two directions, a 0.08 mA difference. I read about 0.03 mA, of the opposite sense; the contour map limits the precision.
- The diode switches at 0.28 T, but the hysteresis of Fig. 1d, offered as matching, switches near 0.50–0.55 T (at 7–20 K; no 1.7 K loop is shown), so the two are not shown to agree.

Nulling or measuring the field, anomalous-Hall readout of each flake at 1.7 K and an explanation of Fig. 3d would resolve this.

#### I-3: The efficiency depends on an unstated criterion (D-01)

![Fig. 5a,b with a 10 µV line](figures/fig5ab_10uV.png)

*At the orange 10 µV line the two current directions nearly coincide; the 28–30 % values come from where the voltage first leaves zero. From Fig. 5a,b of Bera and Mukhopadhyay, arXiv:2609.09097v1; CC BY-NC-SA 4.0; cropped, resized, orange lines added.*

Digitized values (±0.003 mA, ±0.2 µV): η ≈ 25–26 % at about 0.3 µV, 17–19 % at 1 µV, 13–14 % at 2 µV, 7–8 % at 5 µV, 1–2 % at 10 µV. One branch leaves zero as a long resistive tail. The "resistive" state at 0.23 mA is about 15 % of the normal resistance. The criterion, η against criterion and the spread over repeated sweeps are needed.

#### I-4: The current path through the probed NbSe2 is not shown (A-01, E-02)

![Device circuit](figures/fig1a.png)

*The only current source connects the two Fe3GeTe2 flakes; V is on NbSe2. From Fig. 1a of Bera and Mukhopadhyay, arXiv:2609.09097v1; CC BY-NC-SA 4.0; cropped.*

As drawn, the plotted current is not the current in the measured segment, and it crosses both interfaces; the text (p. 2) says V and the junction voltage are probed simultaneously. It is also not stated whether that segment lies on the bottom flake. The schematic may be simplified; a contact map would say. Data with current driven through NbSe2 contacts would test "junction-free" NbSe2 behaviour directly.

#### I-5: The microscopic account is asserted (E-03, E-04, E-05)

No measurement shows spin splitting or finite-momentum pairing; Fig. 2c,d are sketches. The flake is 35 nm thick. Ising spin–momentum locking is destroyed in bulk NbSe2 [C-003], and the cited F3GT/NbSe2/F3GT study reports that band splitting is strongly suppressed for thick NbSe2 (abstract) [C-004]. A thickness series and momentum-sensitive evidence would be needed.

#### I-6: The account of prior work omits a close precedent (G-02)

Refs [54]–[57] are said to lack efficiency and/or polarity-reversible zero-field operation because of antiferromagnetic layers. The "and/or" leaves the sentence open on efficiency, which I could not check for ref. [57]. But the abstract of ref. [57] reports a junction-free zero-field diode in NbSe2 with ferromagnetic Fe3GeTe2, polarity and size set by premagnetization, with half-wave rectification [C-005]. The paper should say what it adds over that work. Ref. [16] also reports a logic gate (XOR) with a Josephson diode in the same materials [C-006].

## 4. Minor and cosmetic points

- A-02, A-03: magnetization and thickness data are in supporting information that was not supplied; ref. [58] is a placeholder address (www.yyy.com).
- A-05: the BKT assignment has no fit.
- A-06: the field in Fig. 1c is Hc2, not Hc1.
- A-08: the vortex-creation reading of the MR is not tested.
- B-07, C-03: comparisons with ref. [16] could not be checked from its abstract.
- B-09, B-10: endurance data are not available.
- C-01: Fig. 3a annotations (2.02–2.54 mA) appear ten times too large.
- C-02: "almost linear" is not tested.
- D-03: "0.5 m T" should be 50 mT.
- D-05, D-06: the 100 µA window and the comparison with junction diodes hold only at onset.
- F-02: the text swaps logic levels relative to Fig. 5c (and would give XOR).
- F-03: the field period is 80 s, not 40 s.
- G-01: close prior devices exist.
- G-04: the engineering advantages are not measured.
- G-05: the outlook "high-performance, energy-efficient logic" has no speed or energy measurement. One input is an external magnet switched every 40 s, the output is about 7 µV and cannot drive either input, and operation is at 1.7 K. If the drive passes through the Fe3GeTe2 flakes as drawn, about 13 µW is dissipated in series resistance.
- Fig. 1b and Fig. 1d disagree by about 14–23 Ω in junction resistance above Tc (unless curves in Fig. 1d are offset, which is not stated).
- Ref. [26], cited for degradation in junction-free diode studies, is an optical study of a cuprate with no diode [C-009].

## 5. Concerns raised at intake

None (standard review; the run was not interactive).

## 6. References

[57] reports the polarity-reversible zero-field operation with a ferromagnet that the paper's sentence on prior work does not credit. [16] and [61] were read as abstracts only. [61] supports the MR enhancement for thin NbSe2 but not its transfer to a thick flake. [60] supports the Ising statement for thin layers. [53] shows a BKT tail established by a fit. [55] does use an antiferromagnet. [26] does not support its citation. [17] shows that junction-free few-layer NbSe2 diodes without a ferromagnet are large.

## 7. Methods

Sound: reproducible sign reversal across several figures, consistent efficiency arithmetic, rectification and logic traces that agree with V–I data. Gaps: no Ic criterion; no field-remanence check; unclear current path; no control device; one device, no error bars, no data statement, supporting information unavailable.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. NbSe2 of the same thickness and shape without Fe3GeTe2, same field protocols.
2. An Fe3GeTe2/hBN/NbSe2 device, keeping stray field and removing exchange.
3. Current driven through NbSe2 contacts, with a contact map.
4. Nulled or measured magnet field and 1.7 K anomalous-Hall loops of each flake.
5. V(I) data, η against criterion, repeated sweeps, a second device.
6. The supporting information.
7. Energy and switching-time measurements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: junction-free efficient diode in NbSe2 | established in part |
| B-01: field-free rectification | established in part |
| B-02: polarity tunable by F3GT spin polarization | established in part |
| D-01: up to 30 % at 50 mT | established in part |
| E-01: enabled by proximity-induced symmetry breaking | not established |
| F-01: XNOR gate operation demonstrated | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | junction-free diode in NbSe2 | 2 | Partially Supported | Major | Medium |
| A-02 | Curie temperature and anisotropy | 1 | Cannot Evaluate | Minor | High |
| A-03 | flake thicknesses | 1 | Cannot Evaluate | Minor | High |
| A-04 | NbSe2 transition | 1 | Supported | none | High |
| A-05 | BKT description of the junction resistance | 2 | Unsupported | Minor | High |
| A-06 | "lower critical field" | 1 | Contradicted | Minor | High |
| A-07 | MR ratio growth | 1 | Supported | none | High |
| A-08 | vortex picture and tunnelling | 2 | Unsupported | Minor | Medium |
| B-01 | field-free rectification | 2 | Partially Supported | Major | Medium |
| B-02 | polarity set by F3GT spin | 2 | Partially Supported | Major | Medium |
| B-03 | zero-field efficiency 11.1 % | 2 | Supported | none | Medium |
| B-04 | sign change with premagnetization | 2 | Supported | none | High |
| B-05 | agreement with the Hall response | 2 | Partially Supported | Major | Medium |
| B-06 | "direct verification" of proximity origin | 2 | Unsupported | Major | Medium |
| B-07 | larger switching field than a junction | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | Ic equals retrapping current | 1 | Supported | none | Medium |
| B-09 | more than 100 cycles | 1 | Cannot Evaluate | Minor | High |
| B-10 | stability and durability | 2 | Cannot Evaluate | Minor | High |
| C-01 | diode disappears at 6 K | 1 | Supported | none | High |
| C-02 | almost linear decrease | 1 | Partially Supported | Minor | High |
| C-03 | better temperature resilience than a junction | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | up to 30 % at 50 mT | 2 | Partially Supported | Major | High |
| D-02 | antisymmetric, non-monotonic | 1 | Supported | none | High |
| D-03 | peak at 0.5 mT | 1 | Contradicted | Minor | High |
| D-04 | no hysteresis in active field | 2 | Supported | none | Medium |
| D-05 | 100 µA window | 2 | Partially Supported | Minor | High |
| D-06 | comparable to Josephson diodes | 2 | Partially Supported | Minor | Medium |
| E-01 | proximity-induced symmetry breaking | 2 | Unsupported | Critical | Medium |
| E-02 | interface breaks inversion | 2 | Partially Supported | Major | Medium |
| E-03 | spin-split bands in NbSe2 | 3 | Unsupported | Major | Medium |
| E-04 | finite-momentum (FFLO) origin | 3 | Unsupported | Major | High |
| E-05 | Ising spins at 35 nm | 2 | Unsupported | Major | Medium |
| F-01 | XNOR operation | 2 | Supported | none | Medium |
| F-02 | logic level definition | 1 | Contradicted | Minor | High |
| F-03 | field period | 1 | Contradicted | Cosmetic | High |
| G-01 | junction-free efficient vdW diode unexplored | 2 | Partially Supported | Minor | Medium |
| G-02 | prior work fails because of antiferromagnetic layers | 2 | Partially Supported | Major | Medium |
| G-03 | logic gate with junction-free diode not yet shown | 2 | Supported | none | Low |
| G-04 | engineering advantages of junction-free | 2 | Unsupported | Minor | High |
| G-05 | high-performance, energy-efficient logic | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bauriedl et al. 2022, arXiv:2110.15752v2 | full_text | confirmed |
| C-002 | Hou et al. 2023, arXiv:2205.09276v5 | full_text | confirmed |
| C-003 | Xi et al. 2016, arXiv:1507.08731v1 | full_text | confirmed |
| C-004 | Zeng et al. 2023 | abstract | confirmed |
| C-005 | Hu et al. 2025, Nano Research | abstract | confirmed |
| C-006 | Hu et al. 2026, Adv. Mater. | abstract | confirmed |
| C-007 | Hu et al. 2023, Nat. Commun. | full_text | confirmed |
| C-008 | Yun et al. 2023 | abstract | confirmed |
| C-009 | Sandilands et al. 2014 | abstract | confirmed |
| C-010 | Jeon et al. 2022, author correction to ref. [5] | metadata | unverified |

## Appendix C: Limits of this review

- The supporting information was not supplied and has only a placeholder address.
- Refs [16], [57], [61] were read as abstracts; the publishers refused or the network blocked the full text. No preprint was found.
- Plot values are digitized by eye from the figures; raw data are not available.
- The magnet remanence explanation is a hypothesis: no source on the sign or size of this magnet's offset was verified, and the authors' instrument is not named.
- The F3GT magnetization value used in the stray-field estimate is recalled, not verified.
- The correction notice on the background ref. [5] [C-010] was confirmed only as a record; its content was not read, and no finding rests on it.
- No systematic literature search for other junction-free logic demonstrations was made.
