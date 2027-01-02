# Phase 3: Group E: Transport interpretation and significance

### E-01: Cusp is weak antilocalization

**Claim (verbatim).** "This low-field cusp is a signature of weak antilocalization (WAL)" (Sec. IV, Fig. 4(e); Abstract ("magnetotransport measurements display weak antilocalization"))

**Internal evidence.** σ(0) = 4e7 S/m (Fig. 4a,g). Sheet conductance G = σt = 4000 S for t = 0.1 mm (t unstated). Even a generous 10 e²/h = 3.9e-4 S gives ΔG/G ≈ 1e-7; the rise to 7% at 3 T needs 280 S. It would require t below 0.2 nm. A bulk 3D correction, about (e²/2π²ħ)·sqrt(eB/ħ) ≈ 8e2 S/m at 3 T, is about 2e-5 of σ.

**Literature.** Lee et al. and the paper's own sources treat surface conduction in this material [C-004]; none removes the size limit. Roy et al. report 2D WAL in TaAs2 nanowires, whose surface-to-volume ratio is vastly larger [C-006].

**Alternatives.** Classical orbital MR from misalignment and anisotropic Fermi surface, and current jetting at µB ≈ 4, known to shape longitudinal MR [C-008, C-009, C-010].

**Standard practice.** A 2D surface channel responds to the field normal to its plane, so B in the plane should suppress surface WAL on the main faces (P-15). Potential-distribution test (P-14).

**Strongest reading.** A positive low-field longitudinal MR is measured.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 4e, Sec. II (crystal size)
- **Would settle it:** Thickness dependence and contact-position tests; a sheet-conductance fit in units of e²/h.
- **Summary:** Quantum interference changes sheet conductance by order e²/h, many orders too small to give a 7% effect in a millimetre crystal of ρ ≈ 2.5 µΩ cm.

### E-02: Prior WAL in TaSb2 and TaAs2 attributed to surface states

**Claim (verbatim).** "This low-field cusp is a signature of weak antilocalization (WAL), previously observed in isostructural TaSb2 [32] and TaAs2 nanowires [62], where it was attributed to the topological surface states." (Sec. IV)

**Internal evidence.** —

**Literature.** Li et al. (arXiv:1601.02062, published version not opened) report MR for B∥I positive and parabolic below about 6.5 T, then negative, and interpret it through the chiral anomaly; they mention weak localization only as a possible reason for a limited field window [C-005]. Roy et al. report a cusp as a sign of 2D WAL from surface states in nanowires [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Cite what each source reports (P-7).

**Strongest reading.** The nanowire attribution is correct; the bulk TaSb2 one is not found in the preprint. Sec. IV cites [62] alongside [32] and rests its reading on Fig. 4e, so correcting the citation changes no conclusion by itself; the WAL reading fails on other grounds (E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** Check the published version of [32].
- **Summary:** Roy et al. do attribute a nanowire cusp to surface WAL; the Li et al. preprint reports no antilocalization and attributes negative MR to the chiral anomaly.

### E-03: Surface states dominate low-field transport

**Claim (verbatim).** "the topological surface states we have identified by ARPES, dominate the low-field transport near the in-plane orientation." (Sec. IV)

**Internal evidence.** ρ(5 K) ≈ 2.5 µΩ cm with RRR about 25, sheet conductance thousands of siemens for t ~ 0.1 mm. A generous Drude estimate for open surface contours (total length 4 Å⁻¹, mean free path 1 µm, two faces: G ≈ 2·(e²/h)(L_k/2π)l ≈ 0.5 S) is about 1e-4 of it; surfaces would dominate only in a crystal a few nanometres thick. The ARPES and transport are not linked quantitatively.

**Literature.** The topological premise fails (C-03) [C-002].

**Alternatives.** Bulk orbital MR, current jetting.

**Standard practice.** Thickness scaling or gating (P-15).

**Strongest reading.** No surface contribution is resolved.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03, E-01
- **Basis:** paper: Fig. 4a, Fig. 4e, Sec. II; C-002
- **Would settle it:** Transport versus thickness down to where surface conductance is comparable.
- **Summary:** A metallic millimetre crystal conducts through its bulk; surface sheets cannot dominate, and the face parity gives no topological protection.

### E-04: Chiral anomaly

**Claim (verbatim).** "At higher fields, the onset of negative LMR indicates crossover to a transport regime influenced by the chiral anomaly." (Sec. IV)

**Internal evidence.** The introduction says SOC gaps the nodal lines. The negative part is a few percent, from +7% to −3%.

**Literature.** Negative longitudinal MR from current jetting can dominate in high-mobility semimetals [C-008, C-009]; tests for it exist [C-010]. Field-induced Weyl points are a proposal for TaAs2 [C-006] not examined here.

**Alternatives.** Current jetting (contact geometry unstated), misalignment, orbital effects.

**Standard practice.** Contact-geometry tests (P-14).

**Strongest reading.** A negative slope of the measured voltage ratio above 3 T at θ = 90°.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I (SOC gaps nodal lines), Fig. 4e; C-008; C-009
- **Would settle it:** Spine-and-edge voltage test and field-induced band calculation.
- **Summary:** No Weyl or Dirac nodes are shown in this gapped centrosymmetric crystal, and current jetting is not excluded.

### E-05: Angle sensitivity supports E·B mechanism

**Claim (verbatim).** "The extreme angular sensitivity of the effect, with the negative MR component disappearing when the magnetic field is tilted by only 5◦ away from the longitudinal configuration (θ = 85◦ ), is consistent with a transport mechanism that depends on a finite E ·B term" (Sec. IV)

**Internal evidence.** E·B = EB sinθ stays near maximal at 85° (sin 85° = 0.996), so a dependence on E·B alone would not change sharply between 85° and 90°.

**Literature.** Current jetting shows a typical strong angular dependence [C-009].

**Alternatives.** Current jetting.

**Standard practice.** P-14.

**Strongest reading.** The negative slope is confined near alignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-009
- **Would settle it:** Potential-distribution test.
- **Summary:** Consistency is true but not discriminating: current jetting has a similarly sharp angle dependence.

### E-06: Compensation drives large MR

**Check.** Recomputed two-band MR is 920% at 7 T, close to the measured 850% (D-01), so near compensation with high mobility accounts for it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Summary:** The two-band model with these parameters yields MR of several hundred percent.

### E-07: Open FSs are topological and cause WAL

**Claim (verbatim).** "the open FSs in the (201̄) plane of TaSb2 originate from topologically protected surface states, which gives rise to the WAL in MR." (Sec. IV)

**Internal evidence.** See C-03 and E-01.

**Literature.** [C-001, C-002].

**Alternatives.** Trivial surface states; classical MR.

**Standard practice.** P-11, P-15.

**Strongest reading.** Surface-like open intensity and a positive low-field longitudinal MR are separately observed.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03, E-01
- **Basis:** paper: Sec. I, Fig. 4a; C-001; C-002
- **Would settle it:** As in C-03 and E-01.
- **Summary:** Neither premise holds: the face carries no weak-topology protection and the cusp is far too large for antilocalization.

### E-08: Both surface and bulk set transport

**Claim (verbatim).** "these transport results demonstrate that both topological surface states and the bulk electronic structure play crucial roles in determining the lowtemperature electrical properties of TaSb2 ." (Sec. IV)

**Internal evidence.** Hall, two-band and MR results describe bulk carriers. The only surface link is the WAL reading (E-01).

**Literature.** None needed.

**Alternatives.** Bulk only.

**Standard practice.** Thickness or gate dependence.

**Strongest reading.** Bulk electron and hole carriers govern the transport.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4
- **Would settle it:** Thickness dependence.
- **Summary:** The bulk role is shown; no measurement isolates a surface contribution.

### E-09: First isolation of the surface states

**Claim (verbatim).** "in this work, for the first time, we successfully isolated the topological surface states from the bulk, and their impact in transport." (Sec. IV)

**Internal evidence.** Asserted.

**Literature.** Lee et al. identify the (11̄1̄) primitive plane as the cleavage plane and report distinct bulk and surface states with ARPES and DFT [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State what is new relative to [29] (P-7).

**Strongest reading.** The sentence joins isolation with "their impact in transport", which Lee et al. did not measure; dichroism and angle-dependent MR may be new. The same passage acknowledges earlier work [29, 32, 36], and the Conclusions make no priority claim, so removing "for the first time" leaves every conclusion as it was.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** A comparison with [29].
- **Summary:** Lee et al. (2024), cited as [29], already reported surface states on this same cleavage plane and called them topological.

### E-10: Platform for spin-polarized transport

**Claim (verbatim).** "establishing TaSb2 as a platform for spin-polarized topological transport on a weakly topological surface." (Abstract)

**Internal evidence.** No spin-resolved or spin-transport measurement.

**Literature.** See C-03 [C-002].

**Alternatives.** Bulk transport.

**Standard practice.** Spin-resolved ARPES and non-local or spin-valve transport.

**Strongest reading.** TaSb2 has surface-like bands worth further study.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-03, E-01
- **Basis:** paper: Figs. 3, 4; C-002
- **Would settle it:** Spin-sensitive transport.
- **Summary:** No spin-polarized or surface transport is measured, and the topological premise fails.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
