# Phase 3: Group E, Exchange-striction model and interpretation

### E-01: Thermodynamic relation

**Check.** With dg = -µ0 M dH + (ΔL/L) dp_b, Eqs. (2), (3) follow; Eq. (1) holds if only J4 depends on p_b and δ does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1-3
- **Summary:** The Maxwell relation and Eq. (1) follow for a single strain-dependent coupling.

### E-02: Single-bond J4 explanation

**Claim (verbatim).** "We further demonstrate that the observed behavior along the chain-axis can be quantitatively explained through exchange striction of a single bond, namely J4." (Sec. I, p.2; Sec. V)

**Internal evidence.** The scale and offset are fixed to the endpoints, so the endpoints carry no test. The model misses the Néel plateau (E-06) and is low by about 0.2e-5 in the spin-flop phase. J1 = 0.06 meV is 0.45 J4 and couples along b through the zigzag. An exact diagonalization by the reviewer (XYZ zigzag ladder, 12-18 sites) gives a J1 bond-correlator change of 0.41-0.46 against 0.81-0.86 for J4, so the J1 term is about 0.21-0.25 r relative to J4, where r is the ratio of the two strain log-derivatives.

**Literature.** Ref. [28] [C-003] supports the J1/J4 = 0.45 ratio. Ref. [25] notes single-ion anisotropy comparable with the Zeeman energies [C-001].

**Alternatives.** J1 striction, single-ion anisotropy striction, or a mix; proportionality of ΔL to M near saturation follows for any couplings that set Hsat (Eqs. 8-10).

**Standard practice.** Independent bound on ∂J1/∂p_b, or a fit with both terms (P-11).

**Strongest reading.** J4 exchange striction of plausible size accounts for the overall magnitude and trend; a single bond is an assumption.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, Sec. IV.B
- **Would settle it:** Pressure or strain dependence of J1, J4 and D along b (spectroscopy under uniaxial stress, or ab initio).
- **Summary:** A J4-only model reproduces the trend, but the agreement cannot exclude J1 or anisotropy striction, and the model misses the Néel plateau and spin-flop values.

### E-03: Localized kinks

**Claim (verbatim).** "Given that the emergent axial anisotropy due to crossed anisotropy planes in Cs2CoBr4 is very strong, the kinks can be treated as localized on a single bond." (Sec. IV.B, pp.7-8)

**Internal evidence.** The paper's own δ ≈ 0.6 (in-chain ratio 1.6) is moderate; the Ising limit needs a ratio far above 1.

**Literature.** Ref. [28] uses δ = 0.6 and finds bound states need interchain confinement [C-003].

**Alternatives.** Extended domain walls; Eq. (4) then holds only approximately.

**Strongest reading.** A classical kink picture is a useful caricature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B; C-003
- **Would settle it:** Compare Eq. (4) with the quantum correlator against magnetization for δ = 0.6.
- **Summary:** δ ≈ 0.6 is a moderate anisotropy, for which domain walls are not confined to one bond.

### E-04: Kink magnetization

**Claim (verbatim).** "Classically, it is described as an ordered array of domain walls (kinks) in the underlying Néel structure (see Fig. 12), each carrying a unit pseudospin magnetization" (Sec. IV.B, p.8)

**Internal evidence.** UUD: m̃ = 1/3 with one ferromagnetic bond per three, so M = N S/3 for N/3 walls: S = 1/2 per wall. A magnon changes Sz by 1. The text and conclusion speak of "unit magnetization" for both, inviting a factor-two confusion.

**Strongest reading.** Each kink adds one ordered-moment unit S = 1/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.B, Fig. 12
- **Would settle it:** Give the value in ħ for both quasiparticles.
- **Summary:** Each domain wall carries Sz = 1/2, half the change of a spin flip; "unit" holds only in units of the ordered moment.

### E-05: Correlator formulas

**Check.** Re-derived: C = S²(1+δ)(2m̃-1); S²[(2+δ)m̃²-1]; fan expansion of Eq. (6) agrees to second order. The fan form assumes ψ = 0 (stated), although ψ ≈ 28° and φ ≈ 35° would give m̃ ≈ 0.80, not tied to the measured M.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 4-7
- **Summary:** Eqs. (4)-(7) and the fan expansion check algebraically for rigid moments.

### E-06: Model-data agreement

**Claim (verbatim).** "Qualitative agreement is observed across the entire range and is particularly good in the Néel, SDW and UUD phases." (Sec. IV.B, p.9)

**Internal evidence.** Fig. 13 at 1.0 T: model ≈0.10e-5, data ≈0.00; at 1.4 T: 0.14 against 0.03. The model there is just the magnetization rescaled, so the flat data plateau is not reproduced. The abstract-level statement that kink striction is captured rests on this.

**Alternatives.** Quantum gap: a true m = 0 plateau at T → 0; thermal or impurity background in M.

**Strongest reading.** Good agreement in SDW and UUD; qualitative agreement elsewhere; a Néel-phase discrepancy of about 0.1e-5.

**Severity.** The sentence claims only qualitative agreement overall (Sec. IV.B, p.9), and the kink account rests on SDW and UUD, where the Néel state is the kink vacuum (p.8). Removing "Néel" from the sentence leaves the conclusions standing; the tracking statement itself is judged in B-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Would settle it:** Residuals plot; check the Van Vleck subtraction against the Néel-phase slope.
- **Summary:** Agreement is good in SDW and UUD but not in the Néel phase, where the model gives several times the measured elongation.

### E-07: Fixed distortion per magnon

**Claim (verbatim).** "each condensing magnon (spin flip) causes a fixed local exchange bond-energy change, and therefore produces a fixed lattice displacement." (Sec. IV.B, p.9)

**Internal evidence.** Eqs. (8)-(10) follow if F depends on H only through Hsat - H, a stated postulate valid near saturation; it holds whatever bonds set Hsat.

**Strongest reading.** Near saturation, ΔL ∝ ΔM under the stated postulate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 8-10
- **Would settle it:** State the field range and the bonds covered.
- **Summary:** The argument gives ΔL proportional to ΔM near saturation only, and does not localize the energy on one bond.

### E-08: Gapless transverse phases

**Claim (verbatim).** "This is supported by the fact that both transverseordered phases, unlike the Néel, UUD and saturated states, show gapless specific heat [24]." (Sec. IV.B, p.9)

**Internal evidence.** The transverse-ordered phases here are spin-flop and fan (phases D, E of [24]).

**Literature.** Ref. [24]: the T^2.5 gapless description applies to phase B (SDW, 2 T data); the 4.5 T scan through D and E has its "true" temperature dependence obscured by critical behaviour [C-002].

**Alternatives.** With XYZ anisotropy there is no U(1) symmetry about b in these collinear-to-canted states, so a gapless mode is not automatic; an incommensurate fan can have a phason.

**Standard practice.** Low-temperature specific heat or spectroscopy inside D and E.

**Strongest reading.** Not shown by the cited work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Cp(T) in the spin-flop and fan phases down to 0.1 K, or cite a source that shows it.
- **Summary:** Ref. [24] reports gapless-like behaviour only for the SDW phase and does not analyse the spin-flop and fan phases for a gap.

### E-09: Kink and magnon interpretation

**Claim (verbatim).** "This behavior is interpreted in terms of kinks in the Néel structure and magnons in the transverse-ordered magnetic-BEC phases, each carrying a fixed lattice distortion." (Abstract; Sec. V)

**Internal evidence.** In SDW and UUD, ΔL ∝ M is consistent with a fixed distortion per added moment. For spin-flop and fan the magnon argument is restricted to near saturation, assumes axial symmetry that the material lacks (stated), and relies on E-08. The MF model misses the steps there.

**Literature.** The gapless evidence is not in [24] [C-002].

**Alternatives.** Smooth mean-field canting with several strain-dependent couplings gives the same proportionality without quasiparticles.

**Standard practice.** Evidence for U(1)-like order and a BEC in these phases (P-5).

**Strongest reading.** Elongation is approximately linear in magnetization; kinks are a fair language for SDW/UUD; magnons are an analogy at high field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, Sec. IV.B; C-002
- **Would settle it:** Gap spectroscopy in D and E, and the J1 and anisotropy terms of E-02.
- **Summary:** The kink count describes the collinear phases; a magnon-BEC description of spin-flop and fan is not established.

### E-10: Mean field accounts for kinks

**Claim (verbatim).** "Their contribution to striction is accounted for by a simple mean-field treatment." (Sec. V, p.11)

**Internal evidence.** "Their" refers to kinks, which occur in SDW and UUD; the Néel state is the kink vacuum (Sec. IV.B, p.8). Fig. 13 agrees well in SDW. In UUD the data stay near 0.90e-5 up to 3.9 T while the model climbs to about 1.0e-5.

**Strongest reading.** Mean field accounts for the kink-phase elongation to about 0.1e-5.

**Severity.** The Néel discrepancy (E-06) is not a kink contribution; the remaining UUD slope calls for a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Would settle it:** As E-06.
- **Summary:** Mean field matches SDW well; in the upper UUD plateau it rises by about 0.1e-5 more than the data.

### E-11: DTN comparison

**Check.** [14] relates striction to the nearest-neighbour correlator, not to M, with nonmonotonic field dependence [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** Ref. [14] shows nonmonotonic striction following the bond correlator between Hc1 and Hc2.

## Group E summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
