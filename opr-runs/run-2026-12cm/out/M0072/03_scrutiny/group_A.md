# Phase 3: Group A

### A-01: Size of r42

**Check.** Bulk r42 ≥ 1300 pm/V against the lithium niobate value of about 31 pm/V gives a ratio of 42 or more; Chelladurai et al. use 31 pm/V for LiNbO3 [C-001], and Kim et al. quote r42 = 1640 pm/V for BaTiO3 [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratio of the two coefficients recomputes to above 40.

### A-02: Thin-film LiNbO3 VπL

**Check.** The number is attributed to refs. 1 and 2. The abstract of ref. 1 [C-002] does not state it and the full text was not reached; no other opened source gave it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 1
- **Would settle it:** Read the voltage-length product in ref. 1.
- **Summary:** The cited full text was not reached, so the value could not be checked.

### A-03: Free-space EO values against bulk

**Claim (verbatim).** "where the measured EO can exceed that of bulk BaTiO3 by an order of magnitude" (p. 2)

**Internal evidence.** The paper itself gives bulk r42 > 1300 pm/V (p. 1). An order of magnitude above that would be more than 10^4 pm/V. No figure or value is given.

**Literature.** Ref. 5 reports 2516 ± 100 pm/V at 5 K and calls it an order of magnitude above the best previous thin-film performance, not above bulk; its largest fitted r51 is 4649 pm/V at 15 K against a bulk room-temperature value of about 1640 pm/V [C-003]. Ref. 6 reports 2850 pm/V against a bulk r51 of 1600 pm/V, and states the order of magnitude against BaTiO3-on-Si and strain-relaxed BaTiO3; its preprint calls the cryogenic response comparable to room-temperature bulk [C-004].

**Alternatives.** A comparison with bulk r33 (about 100 pm/V) instead of r42 would allow a factor above 10, but the sentence and the next one treat bulk BaTiO3 by its large coefficient.

**Standard practice.** A comparison names the coefficient and temperature on both sides (P-3).

**Strongest reading.** Cryogenic thin films have exceeded the room-temperature bulk coefficient by a factor of about 1.5 to 3, and earlier thin films at low temperature by about an order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1 (r42 > 1300 pm/V); C-003; C-004
- **Would settle it:** State the bulk coefficient meant and the measured thin-film value.
- **Summary:** The cited results exceed room-temperature bulk by about 1.5 to 3 times, not ten.

### A-04: EO values of etched devices

**Check.** Posadas et al. report 157 pm/V in a Mach-Zehnder [C-005], Kim et al. 162 pm/V [C-006], Berman et al. 154 and 145 pm/V [C-007]. All fall in the stated range; ref. 9 gives no number in its abstract [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Three opened sources report 145 to 162 pm/V.

### A-05: hMBE growth rate

**Check.** Zulu et al. state rates above 100 nm/h [C-008]; Tian et al. report about 75 nm/h for BaTiO3 on Si [C-009]. The claim is about the method. The films of this paper do not show it: a Ba flux of 3.6e13 cm^-2 s^-1 over 1/(3.99 Å)^2 = 6.28e14 cm^-2 per unit cell gives 0.0573 cells/s × 0.399 nm = 82 nm/h at unit sticking. Their own growth rate is not stated (see F-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Rates above 100 nm/h are reported in the literature, though not reached in this work.

### A-06: Priority claim

**Check.** Tian et al. measure the EO response of hMBE films with no photonic waveguides [C-009]; Zulu et al. transfer and pattern hMBE films without reporting optical devices [C-008]. A title search found no earlier hMBE BaTiO3 waveguide device. The search was limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No earlier integrated photonic device in hMBE BaTiO3 was found.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
