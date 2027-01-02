# Phase 3: Group B, Gate-voltage measurements and carrier model

### B-01: modulation of 60% and 49%

**Claim (verbatim).** "Gate tuning selectively modulates the Berry curvature driven linearly polarized THz component by up to 60% and 49% at positive and negative bias, respectively" (Abstract; also p. 9)

**Internal evidence.** Fig. 2e: E_Y goes from 2.07 (0 V) to 0.89 (+90 V), a 57% fall, and to 2.97 (−90 V), a 43% rise; Fig. 1d plots the same 0.43 and 1.43. From the traces: Fig. 2a gives 2.04 → 0.93 (54%), and Fig. 2c gives 1.98 → 2.93 (48%). Neither route gives 60% for positive bias (the main trough alone in Fig. 2a does fall by about 58–60%, but that is not the stated peak-to-peak measure); the introduction says "over 60%". No uncertainty or repeat is given. This claim is judged for the size of the change only; the Berry attribution is C-04.

**Literature.** The 60% figure matches the value quoted in [20] [C-003].

**Alternatives.** Sweep hysteresis or drift could change the values; no repeat is shown.

**Standard practice.** Uncertainty, repeated sweeps, and one stated definition of modulation (P-2, P-9). (Checklist P-2, P-7, P-9.)

**Strongest reading.** A gate-dependent E_Y of roughly +45% to −55% at ∓90 V in one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2c, 2e; Fig. 1d
- **Would settle it:** The raw peak-to-peak table with repeats.
- **Summary:** The figures give 57% and 43% (or 54% and 48%), not 60% and 49%.

### B-02: E_XZ unchanged with gate

**Claim (verbatim).** "while the orthogonal linearly polarized photon-drag component remains unchanged" (Abstract; Fig. 2b, d, e)

**Internal evidence.** Fig. 2e shows E_XZ between 1.64 and 1.79 (±4%) while E_Y changes by a factor of 3.3. The traces of Fig. 2b give 1.69–1.80, consistent with that. The traces of Fig. 2d give 1.44–1.52 for −10 to −90 V, below the 1.64–1.72 plotted for the same voltages in Fig. 2e, and 16–20% below the 0 V value of Fig. 2b. Panel d has no 0 V trace.

**Literature.** None needed.

**Alternatives.** Different alignment or drift between the positive- and negative-bias runs would explain the offset between panels b and d.

**Standard practice.** A 0 V reference in each run and stated repeatability (P-3). The within-panel constancy is a useful internal control. (Checklist P-3, P-7.)

**Strongest reading.** Within each bias polarity, E_XZ varies far less than E_Y.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2d, 2e
- **Would settle it:** Both runs with their own 0 V traces, and an explanation of the d–e difference.
- **Summary:** Nearly constant within each panel, but panel d does not match panel e.

### B-03: E_Y falls with positive and rises with negative bias

**Claim (verbatim).** "EY exhibits a systematic decrease with increasing positive gate voltage from 0 to +90 V" (p. 9, Fig. 2a)

**Internal evidence.** Fig. 2a, c and e show a monotonic trend over nine voltages, far larger than the variation in E_XZ.

**Literature.** A similar reduction with positive bias is reported in [20] [C-003].

**Alternatives.** None that matters for this statement.

**Standard practice.** One device and no repeats (noted under B-01). (Checklist P-3, P-9.)

**Strongest reading.** E_Y depends monotonically on gate voltage in this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** The trend is shown directly.

### B-04: E_F lies 210 meV above the Dirac point

**Claim (verbatim).** "Since the Fermi level in Cd3As2 lies only ~210 meV above the Dirac point" (p. 5; SI S7)

**Internal evidence.** No measurement or source is given for this film. E_F0 sets n_0, the screening length and the whole model curve.

**Literature.** Reported Fermi levels of Cd3As2 films vary with growth; [C-002] quotes about 50 meV for its film.

**Alternatives.** None that matters for this statement.

**Standard practice.** Hall or gated transport on the film (P-14). (Checklist P-14.)

**Strongest reading.** An assumed value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, SI S7
- **Would settle it:** Hall density of this film against gate voltage.
- **Summary:** No source or measurement for the film's Fermi level.

### B-05: gating too weak to change pump absorption

**Claim (verbatim).** "electrostatic gating shifts EF by an amount far too small to modify the optical absorption at the pump frequency through Pauli blocking" (p. 5)

**Internal evidence.** Interband absorption at 1.55 eV is Pauli blocked only near 2E_F ≳ 1.55 eV. With E_F of 0.21–0.25 eV (SI S2), 2E_F ≤ 0.5 eV.

**Literature.** None needed.

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-7.)

**Strongest reading.** Gate-induced shifts of tens of meV cannot block the 1.55 eV transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, SI S2
- **Summary:** Holds for any plausible E_F of this film.

### B-06: shift from 210 to about 250 meV

**Claim (verbatim).** "corresponding to 𝐸𝐹 shifting from 210 meV to approximately 250 meV." (SI S2, p. 18)

**Internal evidence.** Δn = CV/eA = 1.0×10¹² cm⁻² reproduces. With n_0 = 6.5×10¹⁷ cm⁻³ and a 21 nm layer, ΔE_F = 43 meV reproduces. But the stated expression for λ_TF with the stated two-node density of states gives 14.6 nm, not 21 nm; 21 nm corresponds to one node, while n_0 uses two. SI S9 then drops the factor 2.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Consistent degeneracy and a measured E_F0. (Checklist P-2, P-7, P-14.)

**Strongest reading.** An estimate of tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S2, S9
- **Would settle it:** Gated Hall measurement.
- **Summary:** Order of magnitude holds; the node counting is inconsistent.

### B-07: reversible, room-temperature switching

**Claim (verbatim).** "This electrically driven transition from elliptical to circular polarization is reversible and operates at room temperature." (Introduction, p. 3)

**Internal evidence.** No forward and return sweep, cycling or hysteresis data are shown. The methods state no temperature.

**Literature.** None.

**Alternatives.** Charge trapping in SiO2 or at interfaces could give hysteresis.

**Standard practice.** A forward and reverse voltage sweep. (Checklist P-9.)

**Strongest reading.** Measurements were presumably at ambient temperature; reversibility is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, Fig. 2
- **Would settle it:** A voltage loop with return to 0 V.
- **Summary:** No reversibility data.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
