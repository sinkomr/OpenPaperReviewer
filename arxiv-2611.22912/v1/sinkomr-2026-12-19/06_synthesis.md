# Review of "Electrical addressing of compensated magnetic order in artificial spin ice"

| | |
|---|---|
| Paper | arXiv:2611.22912, v1 (submitted 17 Nov 2026) |
| Notices on the paper | none found on the arXiv abstract page (no correction, retraction or comment) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review; the run was not interactive, so the intake question was not asked) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport measurements on CoFeB nanomagnets patterned on a Ta/W Hall bar. Magnets with three long-axis orientations (a triangular artificial spin ice) switch under 10 ns current pulses at three different, non-overlapping current ranges, and a differential planar Hall resistance, whose weight for each orientation depends on the angle of a 5 mT probing field, reads the state. The claims that stand are the central demonstrations: the three orientations are reversed in sequence through one channel (C-02, D-01), the readout can be tuned to one or both of two orientations (C-03), the two-orientation signals add (C-04), and the compensated state ⑤ can be written by two pulses and told apart electrically from the others, with MFM support and a non-vanishing signal at 90° (D-05, D-06, D-08). Two findings are Major. The phrase "direct electrical readout of a magnetically compensated state … central open challenges in antiferromagnetic spintronics" outruns a readout that works by sublattice-specific weights and an applied field (D-07), and the claim of "all eight states" lacks any ΔR curve for state ⑧ (D-02). The paper gives no ΔR zero and states no offsets for the stacked panels of Fig. 4a, but the 90° panel shows the two compensated states about 10 mΩ apart, a difference that needs no zero, so the non-vanishing signal stands (D-06). The mechanism claims (SOT origin, two regimes, Oersted exclusion) are plausible but are not shown to the standard of the text, mainly because the pulse amplitude at the device and the heating are not given. The single most important reason for caution is that the paper presents a design-specific readout in an artificial lattice as progress on the antiferromagnetic readout problem.

**In plain language.** The authors use tiny bar magnets in three directions. A short current pulse flips one direction at a time, because each direction needs a different amount of current. They check which magnets flipped by measuring a small voltage across the metal underneath, with a weak magnetic field turned to different angles to make some directions invisible. They show that this works and that they can set up a state in which the magnets cancel each other. What they do not show is the readout of one of the eight arrangements or the signal against a true zero (although the two cancelled states are clearly told apart), so the larger statements about antiferromagnets and computing are not yet backed by their data.

## 2. What the paper establishes

- **Sequential switching through one channel (C-02, D-01, C-01).** In the measured arrays the three orientations reverse in separate current ranges (about 14 to 23, 25 to 36 and 37 to 43 mA, read from Fig. 2d) and Fig. 4a (top) steps through the six states of the major loop in the stated order, with step signs and sizes as the single-orientation data predict.
- **Tunable, sublattice-selective readout (C-03, C-04, D-11).** The differential planar Hall signal of each orientation follows a known dependence on the probing-field angle (Fig. 2e), and in two-orientation arrays the step heights equal half the single-array values within about 10% at four angle and sublattice combinations (my check from Figs. 2e and 3). A given θH can make one orientation invisible (leakage about 12%, A-04).
- **A compensated state written and read (D-05, D-06, D-08, D-03).** The flux-closure state ⑤ is reached from ④ by one −24 mA pulse, its ΔR level differs from ④ by about 8.5 ± 1.4 mΩ (predicted 6.7 mΩ from the major-loop steps) and an MFM image of ⑤ shows the intended pattern in an annotated region. In the 90° panel of Fig. 4a the two compensated states ② and ⑤ lie about 10 mΩ apart (my reading, ±1 mΩ), so a non-vanishing signal is shown without a zero (D-06). The response depends on history (D-03).
- **Foundations of the readout and the field choice (A-01, A-02, A-03).** The current is nearly uniform over the array in the FEM model, the reversal field is about 6 mT and the 5 mT probe does not switch the magnets in practice (stable levels between pulses).
- **Methods done well.** The MFM instrument is described in detail (vacuum operation, a thin 7 nm Co coating to limit tip influence, capacitive height control); the signal analysis is simple (a difference of two readings) and the angular and superposition behaviour of ΔR is mapped on single-orientation arrays before it is used on mixed arrays; the macrospin and micromagnetic inputs are listed; all supplementary notes referred to in the text were supplied.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The compensated-state readout is framed as a solution to the antiferromagnetic readout problem, though it works by design-specific sublattice weights and an applied field (D-07)

Fig. 4a plots three panels on one axis but offset: state ① at θH = −60° reads 18.5 mΩ in the top panel and −3 mΩ in the middle one (Fig. 4a), and Figs. 1f, 3 and SI Fig. 7 are stacked in the same way with no statement in the captions. No reference measurement (a channel without nanomagnets) fixes the zero. In the top panel the compensated states ② and ⑤ lie at 25.5 and 23 mΩ, between ① (18.5) and ④ (31.5); relative to the midpoint of ① and ④ (25.0, ±0.8) they are at +0.5 and −2.0 mΩ (±1.2) for a noise of about 0.7 mΩ. A prediction from the paper's own Fig. 2e (one third of the signed sum of the sublattice weights) gives for ② about −3.5, −0.2, +3.2, +5.9, +7.2, +6.9 and +3.6 mΩ at θH = −90°, −60°, −30°, 0°, 30°, 60° and 90°; so −60°, where the two upper panels are measured, is where the model gives zero, and at 90° (predicted +3.6) the panel does not label the compensated states. A non-zero signal is expected at most angles. The panel at 90° shows it without a zero (Phase 7 reading at 400 dpi, ±1 mΩ): ② at about −19.5 and ⑤ at about −30 mΩ, +4.9 and −5.6 from the mid-point of ① and ④, and about 10 mΩ apart; ② and ⑤ are the reverse of each other, so their difference does not depend on any state-independent term. The signal is therefore shown, but the panel does not label ② and ⑤, states no offset and gives no null reference (05_methods, Topic 1; D-06, Supported). What is read is ΔR = Σ si ai(θH), a weighted sum over three differently oriented, separately switchable nanomagnet groups in a field of ±5 mT; the compensated state gives a signal because the weights differ, as set by the geometry of current and field, not because of a response to a staggered order parameter. The paper's sentence on p. 11 states that this "constitutes a direct electrical readout of a magnetically compensated state, a capability that remains one of the central open challenges in antiferromagnetic spintronics", and the Discussion likens the response to altermagnets (E-01), but the properties that make the readout possible (separately addressable sublattices of different orientation, switching-current windows and a probing field) are specific to this artificial design and are not shown to transfer. What stands is the narrower statement that in this ASI a compensated plaquette state can be identified electrically (D-05). Resolution: the sentence restricted to the ASI, with a statement of why a readout that needs sublattice-selective weights and a probing field would or would not transfer to an antiferromagnet; labels and offsets for Fig. 4a and ΔR of ⑤ and ② against a null reference. Evidence: Fig. 4a, Fig. 2e; p. 11.

#### I-2: "All eight states" is shown for seven (D-02)

Fig. 4a labels states ① to ⑦; no ΔR curve exists for ⑧, which the text says is obtained "with a minor-loop current sweep from 46 mA to −36 mA" (p. 10) and which Fig. 4c draws as the end of a four-pulse protocol. State ⑦ is shown once (at θH = −60°), and MFM shows ④ and ⑤ only. The eight levels expected at −60° from the measured step sizes are −10.1, −6.1, −3.4, −0.6, +0.6, +3.4, +6.1 and +10.1 mΩ, so the two compensated states ② and ⑤ differ by only about 1.2 mΩ at that angle (observed 2.5 ± 1.4), close to the noise. Seven states are shown electrically; the eighth follows from the protocol but is not shown. Resolution: the ΔR curve of the minor loop 46 → −36 mA, and MFM of ⑥ to ⑧ or at least ⑦ and ⑧. Evidence: Fig. 4a, 4b–c, 4d, SI Fig. 7, p. 10.

## 4. Minor and cosmetic points

- D-06 (note): Fig. 4a has no ΔR zero and states no offsets between its stacked panels; the compensated states ② and ⑤ are not labelled in the 90° panel; their ΔR is shown only as a difference (about 10 mΩ at 90°, 2.5 ± 1.4 mΩ at −60°).
- A-04: the zero crossing of the −20° magnets is at about −11° (12% residual at θH = −20°), that of the 40° magnets at about +15° to +20°, not at θH = θnm (Fig. 2e).
- A-05: the simulated switching field (about 12 to 18 mT) is 2 to 3 times the measured 6 mT, and no simulated ΔR(θH) is compared with Fig. 2e (SI Fig. 2, 3).
- B-01: no pulse current at the device, resistance or temperature rise is given; with an assumed 100 to 200 µΩ·cm and 10 ns, the estimated rise is about 340 to 690 K at 48 mA and 85 to 170 K at 24 mA (my calculation; the resistivity is not from the paper). Heating is not discussed.
- B-04: the two-regime/precession reading is not shown by data, and the paper's best-fit curve (τFL/τDL → 0, SI Fig. 4) has no Type X/Y boundary, while the main text puts a boundary near 50°.
- B-05: the macrospin curve is 11 to 24% below the data from 20° to 60°; the spin Hall angle 0.25 is attributed to ref. SI-4, whose text gives about 0.32 for a different underlayer (C-002); the experimental current density (0.98 × 10^12 A/m² at 48 mA) is above the COMSOL value at the array (about 0.8 × 10^12).
- B-06: the Oersted field is 3.5 mT (FEM) against 6 mT; a straight-strip estimate gives 5.0 mT. The opposite orientation trend, which a field along y would give (my Stoner–Wohlfarth estimate), favours an SOT origin.
- B-07: the field during the write pulse is not stated (the sequence ends at −5 mT); the windows do not move with θH.
- B-02, B-03 (Cosmetic): the quoted 22 and 50 mA are the ends of the ranges (the means are 24 and 47 mA, ratio 1.99 ± 0.07), and the current falls by 32% between 50° and 90°, not "relatively constant".
- D-04, D-09: state ⑤ has a few unintended reversals in the MFM image (not counted); only two of eight states are imaged; same-device status of the MFM array is not stated; Fig. 4e colours an SEM image.
- D-10: the "ground state" label has no energy calculation.
- D-11 (note): the sweep arrows in Fig. 4a (bottom) seem reversed relative to the coloured segments.
- E-01, E-03, E-04, E-05, E-06: the altermagnet analogy, the paired-magnet route, the reservoir-computing prerequisites and the outlook are asserted or speculative; E-06 (novelty) was not checked by a literature search.
- Figures 1f, 3, 4a, SI 2, 7 are stacked with offsets that the captions do not state; Fig. 2d plots positive θnm while the text uses −80° and −20°.
- Ref. 41 has no volume or page number; the Zenodo data record could not be opened from this session.
- The closest earlier work on the orientation dependence of the switching current on the same platform (ref. 37, CoFeB/MgO nanomagnet arrays on a Ta/W Hall bar read by DPHR; C-003, abstract) is cited only for the readout method; its abstract states that the dependence "significantly varies with the pulse width", which matters for windows used at one pulse width.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Opened in full: ref. 38 (Liu et al. 2021, as arXiv v1) supports the Type X/Type Y picture in general but reports a sharp transition near 21° in simulation without field-like torque and a more gradual experimental trend, so it supports the paper's use only in part (C-001); ref. SI-4 (Liu et al. 2020, arXiv v1) reports an effective damping-like efficiency of about 0.32 for W(3 nm), not 0.25 (C-002). Opened as an abstract: ref. 37 (Takahashi et al. 2019) supports its use for the readout method and is related prior work on the orientation dependence of the threshold current (C-003). Records only, not opened: refs. 10, 20, 31, 32, 36, 39, 42 (C-004 to C-010) and, for the notices on their records or the incomplete entry, refs. 11, 15, 27, 41, 43 (C-011 to C-015); the records of refs. 10, 11, 15, 27 and 43 carry a correction or erratum notice, none of which is cited for a number the paper uses. Of the 47 references looked up by DOI, 46 matched their records; the other (ref. 11) differed only in the transliteration of a surname in the lookup text, and matches when the surname is spelled Skjærvø (Phase 7).

## 7. Methods

Eight topics (05_methods.md). Sound: the readout and its superposition on single-orientation arrays; the MFM instrument description; the simple processing. Gaps: no ΔR zero, unlabelled compensated states in the 90° panel and unstated offsets (Topic 1); one device per array type and 1 to 2 mA between windows (Topic 2); no estimate of the current at the device or of heating (Topic 3); the field during the pulse (Topic 4); modelling parameters and quantitative comparison (Topic 5); no per-magnet count for MFM (Topic 6); presentation (Topic 7); data record not opened (Topic 8).

## 8. What would settle the open questions

1. A statement limiting the p. 11 sentence to the ASI (resolves I-1, with item 2 the smallest set for the Major findings); ΔR of ⑤ and ② (and of all eight states) against a null reference at several θH, with labels in the 90° panel and captions that state the offsets (D-06).
2. The ΔR curve for the minor loop 46 → −36 mA (state ⑧) and for ⑦ at several angles, with MFM of states other than ④ and ⑤ (resolves I-2).
3. The pulse current at the device and the channel temperature during the pulse, with the same array on a non-SOT underlayer, and the field during the write pulse (B-01, B-06, B-07).
4. Repeated sweeps (for example 100 cycles of each protocol) and a second device; the distribution of switching currents per sublattice (C-02, D-01).
5. Critical current versus pulse width with a macrospin fit on this stack (B-04, B-05).
6. A count of correctly oriented magnets in each MFM image and a statement that the array is the one measured (D-04, D-09).
7. A dipolar energy calculation for the eight states (D-10) and a reservoir-computing benchmark if that application is to be kept (E-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: non-overlapping windows allow sequential, independent switching through one channel | established (for the measured arrays; margin 1 to 2 mA, one device) |
| C-03: θH selects which sublattices are detected | established |
| D-01: the major loop passes through six states in order | established |
| D-02: access to all eight states | established in part (seven shown electrically; ⑧ not shown) |
| D-03: nonlinear, history-dependent response | established |
| D-05: combined electrical writing and reading of a compensated state | established |
| D-06: clear, non-vanishing ΔR in the compensated state | established (≈10 mΩ difference between ② and ⑤ at 90°, which needs no zero; null reference, offsets and labels missing) |
| D-07: direct electrical readout of compensated order, a central AFM challenge | established in part (in the ASI; relevance to antiferromagnets not shown) |
| D-08: compensated order engineered, imaged and electrically controlled | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Current is uniform over the array (FEM) | 1 | Supported | none | Medium |
| A-02 | R_H minimum at about ±6 mT | 1 | Supported | none | High |
| A-03 | 5 mT probe is below the switching field | 1 | Supported | none | Medium |
| A-04 | ΔR vanishes at θH = θnm with sign change | 1 | Partially Supported | Minor | Medium |
| A-05 | Micromagnetics reproduce the angular dependence of R_H | 1 | Partially Supported | Minor | Medium |
| B-01 | Reversal is SOT-induced | 2 | Partially Supported | Minor | Medium |
| B-02 | Critical current more than doubles, 22 to 50 mA | 1 | Partially Supported | Cosmetic | High |
| B-03 | Critical current nearly constant from 50° to 90° | 1 | Partially Supported | Cosmetic | High |
| B-04 | Two regimes reflect a change of switching mechanism | 2 | Partially Supported | Minor | Medium |
| B-05 | Macrospin reproduces the trend; torques damping-like | 2 | Partially Supported | Minor | Medium |
| B-06 | Oersted field is not responsible | 2 | Partially Supported | Minor | Medium |
| B-07 | Field-free, selective SOT switching of sublattices | 2 | Partially Supported | Minor | Medium |
| C-01 | Four ΔR jumps in the two-sublattice loop | 1 | Supported | none | High |
| C-02 | Non-overlapping currents allow sequential, independent switching through one channel | 2 | Supported | none | Medium |
| C-03 | θH selects which sublattices are detected | 2 | Supported | none | High |
| C-04 | Each sublattice contributes independently | 1 | Supported | none | Medium |
| D-01 | Major loop runs through six states in order | 2 | Supported | none | High |
| D-02 | Access to all eight states | 2 | Partially Supported | Major | Medium |
| D-03 | Nonlinear, history-dependent response | 1 | Supported | none | High |
| D-04 | Compensated state reached by pulses alone, no field | 2 | Partially Supported | Minor | Medium |
| D-05 | Combined electrical writing and reading of a compensated state | 2 | Supported | none | Medium |
| D-06 | Clear, non-vanishing ΔR in the compensated state | 3 | Supported | none | Medium |
| D-07 | Direct electrical readout of compensated order; central AFM challenge | 3 | Partially Supported | Major | Medium |
| D-08 | Compensated order engineered, imaged and electrically controlled | 2 | Supported | none | Medium |
| D-09 | Configurations confirmed by imaging and correlated with readout | 2 | Partially Supported | Minor | Medium |
| D-10 | State ⑤ is the magnetic ground state | 1 | Unsupported | Minor | Medium |
| D-11 | Different ΔR response at θH = 90° | 1 | Supported | none | Medium |
| E-01 | Finite planar Hall response, reminiscent of altermagnets | 2 | Partially Supported | Minor | Low |
| E-02 | Lattice cannot carry a net toroidal moment | 1 | Supported | none | Low |
| E-03 | Paired magnets would allow antiferrotoroidal order | 2 | Unsupported | Minor | Medium |
| E-04 | Key prerequisites for reservoir computing fulfilled | 2 | Unsupported | Minor | Medium |
| E-05 | Approach to programmable compensated systems; foundation for computing | 2 | Partially Supported | Minor | Medium |
| E-06 | Complete state-space writing and readout not realized before | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Anatomy of Type-x SOT Switching, Phys. Rev. Appl. 16, 024021 (2021) | full_text | confirmed |
| C-002 | Liu et al., Determination of SOT Efficiencies…, Phys. Rev. Appl. 13, 044032 (2020) | full_text | confirmed |
| C-003 | Takahashi et al., Appl. Phys. Lett. 114, 012410 (2019) | abstract | confirmed |
| C-004 | Mihajlović et al., Appl. Phys. Lett. 109, 192404 (2016) | metadata | unverified |
| C-005 | Feng et al., Nat. Electron. 5, 735 (2022) | metadata | unverified |
| C-006 | Spaldin, Fiebig, Mostovoy, J. Phys.: Condens. Matter 20, 434203 (2008) | metadata | unverified |
| C-007 | Feng et al., J. Magn. Magn. Mater. 551, 169073 (2022) | metadata | unverified |
| C-008 | Hu et al., Nat. Commun. 14, 2562 (2023) | metadata | unverified |
| C-009 | Kubota et al., APL Mater. 13, 091110 (2025) | metadata | unverified |
| C-010 | Lehmann et al., Nat. Nanotechnol. 14, 141 (2019) | metadata | unverified |
| C-011 | Skjærvø et al., Nat. Rev. Phys. 2, 13 (2019) | metadata | unverified |
| C-012 | Hofhuis et al., Nat. Phys. 18, 699 (2022) | metadata | unverified |
| C-013 | Wang et al., Nature 439, 303 (2006) | metadata | unverified |
| C-014 | Rougemaille et al., Phys. Rev. Lett. 106, 057209 (2011) | metadata | unverified |
| C-015 | Hutter and Bechhoefer, Rev. Sci. Instrum. 64, 1868 (1993) | metadata | unverified |

## Appendix C: Limits of this review

- The Zenodo data record (ref. 45) could not be reached from this session and was not opened.
- Refs. 10, 20, 31, 32, 36, 39 and 42 were checked as records only; ref. 37 as an abstract; the arXiv preprints of refs. 38 and SI-4 were read, not the published versions. Statements resting on unopened sources are marked unverified (E-01, E-02, E-03, E-06, and the benchmarks of P-26 and P-28).
- The review of the literature on prior electrical work in artificial spin ice was not exhaustive (E-06 is Cannot Evaluate).
- Values read from figures carry the reading uncertainties stated with them (±0.7 mΩ and ±0.7 mA unless noted); figures were enlarged to 300 to 400 dpi. The estimates of Joule heating, the Stoner–Wohlfarth trend, the Oersted field of a strip, the number of magnets per array and the superposition checks are the reviewer's calculations from stated or assumed inputs; the film resistivity and the SiN thermal properties used for heating are recalled, not sourced, so the heating estimate is uncertain by a factor of 2 to 3.
- The step sizes in the triangular array were compared with single-orientation arrays from different devices; the check is approximate.
- No sample, device or analysis code was available to rerun any analysis.
