# Phase 3: Group A

### A-01: new salt

**Check.** The SM (p. 1) says "A recent, independently reported study synthesized an isostructural compound using benzonitrile". The abstract of that study [C-001], published September 2025, reports synthesis, crystal structure and band structure of BETS2AuCl2 itself and of the bromide, and says the calculation puts them close to zero-gap semiconductors. Only the abstract was read (publisher HTTP 403), so identity of the two crystal phases rests on the SM's word "isostructural". The transport study is not in that abstract.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 1; C-001
- **Would settle it:** A statement in the main text of whether the phase is the same as in Yamamoto and Naito, comparing cell parameters.
- **Summary:** The AuCl2 salt, its structure and a near-zero-gap band structure had been reported in 2025; the main text calls it new without saying so.

### A-02: layered structure

**Check.** Fig. 1(a) and the refinement summary in ref. 20 (R1 = 0.0455, CCDC 2433895) show alternating layers. Dcalc recomputed from M, Z and V is 2.870 g/cm³, as stated. The deposited file was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard structure determination with refinement statistics and deposition.

### A-03: anion position and orientation

**Check.** Fig. 1(c) shows Au and Cl chains running along the donor stacking direction, unlike the tilted I3 in Fig. 1(d). No angle is quoted; the CIF was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 1(c).

### A-04: interlayer contraction

**Check.** Recomputed from the cell parameters: d001 = V/(ab sin γ) = 16.672 Å and 17.463 Å (4.5% difference); ab sin γ = 98.04 and 98.27 Å² (0.23%); V differs by 4.75%. All agree with p. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic reproduces every number.

### A-05: stronger 3D, intralayer unchanged

**Claim (verbatim).** "This implies stronger three-dimensionality in α-(BETS)2 AuCl2 than in α-(BETS)2 I3 , without significantly altering the intralayer interactions." (p. 2)

**Internal evidence.** The in-plane area changes 0.23% (A-04). Table S1 without SOC, AuCl2 against I3: ta1 −5%, ta2 +15% in magnitude, ta3 +3%, tb1 −7%, tb2 −4%, tb3 −4%, tb4 −34%. SM Fermi velocities give vF,z nine times larger in AuCl2.

**Literature.** No outside source needed.

**Alternatives.** Equal cell area does not imply equal transfer integrals, since molecular arrangement within the cell can change.

**Standard practice.** The two calculations use different temperatures (150 K and 30 K; P-26). Colder I3 structure should have the larger interlayer overlap, so this works against, not for, the stated difference.

**Strongest reading.** Interlayer coupling is stronger in AuCl2 and the intralayer integrals are similar in the dominant bonds, differing by several to tens of per cent in others.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: SM p. 4
- **Would settle it:** The same Wannier analysis for both salts on structures at one temperature, with interlayer integrals tabulated.
- **Summary:** Stronger interlayer coupling is supported; Table S1 shows intralayer integrals changing by up to 15% (ta2) and 34% (tb4).

### A-06: crystal dimensions

**Check.** The sentence assigns one crystal to "out-of-plane" and the other to "interlayer" resistivity, which are the same direction. One of them must be the in-plane crystal, so the reader cannot tell which geometry factor belongs to which, or which side is the current path.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p. 1
- **Would settle it:** Corrected labels, with current and voltage contact spacing for each crystal.
- **Summary:** Both crystals are labelled with the interlayer direction; one label is wrong.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
