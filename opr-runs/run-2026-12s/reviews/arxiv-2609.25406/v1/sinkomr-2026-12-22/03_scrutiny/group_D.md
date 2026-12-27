# Group D: Conventional SHE control

### D-01: SHE measured in the same devices

**Claim (verbatim).** "the conventional spin Hall and inverse spin Hall signals measured in the same devices" (Abstract)

**Internal evidence.** Note 4: D5 is "the same device used for the SHE and ISHE measurements presented in the main text". Table S1 lists MSHE results for D1–D4 only ("all the devices (D1D4)", Note 2). Fig. 3b (reference 2.2 mΩ, absorber 0.095 mΩ) differs from D5 in Fig. S3 (1.77, 0.035 mΩ); its ratio gives λ⊥ ≈ 0.47 nm, D1's value (recomputed). The SHE and MSHE data shown therefore come from different devices.

**Literature.** Not needed.

**Alternatives.** D5 might also have shown an MSHE; no such data are given.

**Standard practice.** One device for a side-by-side contrast (P-7).

**Strongest reading.** Both effects were measured in devices of one design from the same multilayer (p. 7, same electrical configurations; p. 8, "measured in the same PMA multilayer"). No conclusion other than the wording depends on device identity, apart from the ratio judged in E-03.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Note 4; paper: Table S1; paper: Fig. 3b; paper: Fig. S3
- **Would settle it:** Show SHE and MSHE data from one device, or reword to devices of the same design.
- **Summary:** The SHE data are from D5; Fig. 3 is not D5 and Table S1 omits it.

### D-02: SHE unchanged under magnetization reversal

**Claim (verbatim).** "remain unchanged under magnetization reversal, consistent with their time-reversal-symmetry-even character" (Abstract; Results p. 7; summary p. 8)

**Internal evidence.** The reversal the paper points to is the ±2 T preset along z (Fig. 4a, red against blue). But the sweeps run to ±1 T along x, a field that "saturates both the Py and PMA magnetizations along x" (p. 7). The preset is lost before the levels used for ΔR are read, so red and blue are two repeats of one magnetic history. Their agreement says nothing about reversal. The traces do carry a weaker test. Between +1 and −1 T the multilayer and the Py magnetizations reverse together, so the step R(+x) − R(−x) isolates the part of the conversion that keeps its sign when M_x reverses. A conversion purely odd in M_x would give no step. The steps of about 135 µΩ (Fig. 4a,b) therefore show a conversion that does not change sign with M_x. An odd admixture would appear in the midpoint of the two levels, which is not analysed and contains unexplained offsets (B-01).

**Literature.** A time-reversal-even SHE is what theory expects [C-001].

**Alternatives.** Identical red and blue traces arise whatever the parity of θ_SH; only the existence of the ±1 T step constrains it.

**Standard practice.** A control must vary the variable it controls for (P-3, P-13).

**Strongest reading.** The x-polarized conversion has a component that keeps its sign when the multilayer magnetization, saturated along x, reverses. Invariance under reversal of the perpendicular magnetization, and the absence of any odd part, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results, p. 7; paper: Note 4; paper: Fig. 4
- **Would settle it:** Rest the statement on the ±x step and say so, or compare two opposite magnetization states that survive the measurement, with the offsets explained.
- **Summary:** The preset comparison is erased by the x field; only the ±x step shows a sign-preserving component.

### D-03: SHE reciprocity

**Check.** Steps 2ΔR of about 135 and 140 µΩ with opposite signs. Read against Fig. 4b; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Steps 2ΔR of about 135 and 140 µΩ with opposite signs.

### D-04: Spin Hall angle

**Claim (verbatim).** "We obtain a value of |𝜃𝑆𝐻 | = (16.5 ± 0.9)%." (Results, p. 7; Table S2)

**Internal evidence.** σ_SH ρ = 2250 × 70.488e-6 = 15.9 %, against 16.5 % (within the quoted 0.9, but the two should follow exactly). x_PMA and the Cu and Py parameters are not printed, so θ cannot be recomputed. A check with assumed parameters, with the Py polarization set so that the model returns the measured reference signal (1.77 mΩ for D5) and ΔR taken as half the step, needs x_PMA ≈ 0.085 for 16.5 %; D1's θ_MSH needs ≈ 0.075. The two are roughly consistent.

**Literature.** Comparable with Pt at this resistivity (up to about 14 % in [C-003]).

**Alternatives.** Includes any anomalous-Hall-type spin current polarized along M, which is present for M ∥ x.

**Standard practice.** Print and propagate model inputs (P-2).

**Strongest reading.** θ for x-polarized spins of roughly 16 % within this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2; paper: Note 2
- **Would settle it:** Report x_PMA and the inputs; reconcile σ with θ.
- **Summary:** Model-dependent, one device; σ times ρ gives 15.9 %, not 16.5 %.

### D-05: Contrast supports the T-odd assignment

**Check.** The different direct/inverse sign relations are seen (MSHE/MISHE same sign at the same preset; SHE/ISHE opposite, where the preset plays no role). Read against Fig. 3; Fig. 4b; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 4b
- **Summary:** MSHE/MISHE steps have the same sign at one preset; SHE/ISHE steps have opposite signs.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
