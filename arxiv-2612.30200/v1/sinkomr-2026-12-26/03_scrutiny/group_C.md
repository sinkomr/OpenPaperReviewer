# Phase 3: Group C: Memory: write and read

### C-01: write above TN

**Claim (verbatim).** "A brief magnetic field applied and removed above the transition programs the orientation adopted on subsequent zero-field cooling" (Abstract)

**Internal evidence.** After +1 T at 200 K the zfc-FW moment is negative; after −1 T it is positive (Figs. 1G,I; S4). The result is consistent in S4. No step measures or removes the field left in the superconducting magnet, and the crystal stays in that magnet from write through cooling.

**Literature.** In MPMS systems the trapped field is 'directed opposite to the last experienced strong field' and approaches 30 Oe in a 7 T instrument after large fields (probably less after 1 T) [C-001]. A 2026 study of MnTe2 reports that nominally zero-field cooling selects a domain state, which its authors say is likely due to a small negative remanent field, and that a 500 G training field reverses it [C-002].

**Alternatives.** Remanence: a field of up to a few tens of oersted, negative after +1 T and positive after −1 T, would remain. The crystal is then field-cooled, not zero-field-cooled, in a field opposite to Hw, which is exactly the reported 'selection rule'. A few tens of oersted at most give the full δm (50 Oe, and nominally −0.4 Oe plus any residual, Fig. S4). The later ±50 Oe reads are small excursions that would not reset the trapped flux, so states appear to persist. The paper's own data show an offset: above TN, χ(+H) and χ(−H) differ in Fig. S7 as for a field of about −12 to −16 Oe added to the set value, and Figs. 3C and S9 show ±30 Oe loops in the paramagnetic state up to 400 K. Nothing in the paper excludes this.

**Standard practice.** Required: residual field measured with a paramagnetic standard or fluxgate, or removed (oscillating-mode demagnetization, magnet reset) between the write and the cooling; a write in one magnet with cooling in another; and a write with no temperature above TN separation (same field history, sample warmed only afterwards) (P-5, P-12, P-13).

**Strongest reading.** The sign of δm after nominal zero-field cooling correlates with the sign of the last 1 T excursion of the magnet.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1G,I, S4, S9; C-001; C-002
- **Would settle it:** Write at 200 K, reset or null the magnet (verified residual below 0.1 Oe, sign controlled), then cool and read. If δm no longer follows the sign of Hw, the memory is in the magnet; if it still does, the claim is established.
- **Summary:** No reported step measures or nulls the magnet's remanent field, which predicts the same sign reversal.

### C-02: intrinsic bistable memory

**Claim (verbatim).** "Here, we report an intrinsic bistable memory effect in pristine single crystals of the noncoplanar antiferromagnet MnTe₂" (Abstract)

**Internal evidence.** Two signs that persist below TN are established (B-02). The claim that the crystal carries information from above TN rests on C-01.

**Literature.** Field-cooling control of domain states in non-coplanar pyrite antiferromagnets is known [C-004, C-002].

**Alternatives.** Thermoremanent moment set by whatever field is present on cooling.

**Standard practice.** P-12 controls absent.

**Strongest reading.** The crystals hold a bistable thermoremanent moment whose sign is set by the field present on cooling through TN.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 1G, S4; C-001
- **Would settle it:** As C-01.
- **Summary:** A two-state moment set during cooling through TN is shown; memory of a field applied above TN is not.

### C-03: crystal remembers Hw

**Claim (verbatim).** "The crystal thus can remember the spin polarization induced by H_w in the absence of the long-range AFM order" (Results, p. 5)

**Internal evidence.** M(H) at 200 K is linear with no crystal-specific hysteresis (Figs. 1F,H); the only loop seen there has the same width at all temperatures (Fig. S9A).

**Literature.** Trapped flux gives apparent hysteresis in paramagnetic samples [C-001].

**Alternatives.** Remanent field of the magnet (see C-01).

**Standard practice.** P-12, P-13.

**Strongest reading.** Nothing about retention above TN is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. 1F, S9; C-001
- **Would settle it:** As C-01; also wait-time and write-temperature (up to 400 K) dependence with a nulled magnet.
- **Summary:** No polarization retained in the crystal above TN is measured; a remanent magnet field would retain one.

### C-04: sign rule

**Check.** Fig. 1G (after +Hw) zfc −19×10⁻⁶, Fig. 1I (after −Hw) +21×10⁻⁶; S4 (2)–(4) and (5)–(6) agree when δm is referred to the field direction. This is the sign expected from the magnet's trapped field [C-001], which bears on the interpretation (C-01), not on the correlation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1G,I, S4
- **Summary:** Every write shown is followed by a zfc moment opposite to Hw.

### C-05: nonvolatile between cycles

**Claim (verbatim).** "Once written, the zfc-FW state remains nonvolatile between thermal cycles" (Fig. S4 caption)

**Internal evidence.** S4 cycles (0)–(1), (2)–(4) and (5)–(6) keep one sign between 1 T writes. The crystal is above TN at the start of each cycle.

**Literature.** [C-001].

**Alternatives.** The same trapped field is present at every cooling until the next large-field sweep.

**Standard practice.** Remove the crystal, or reset the magnet, between cycles (P-12).

**Strongest reading.** The zfc sign repeats across cycles in one magnet without an intervening large field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. S4; C-001
- **Would settle it:** Warm above TN, take the sample out or null the magnet, cool, and read.
- **Summary:** Repeated cycles with only ±50 Oe reads would leave the trapped field in place, so persistence is not traced to the crystal.

### C-06: only zfc affected

**Check.** The FC branches in Figs. 1G, 1I and S4 are alike before and after writes, as expected when the read field applied during cooling dominates any offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1G,I, S4
- **Summary:** FC curves follow the read field whatever the write history.

### C-07: stores and writes information

**Claim (verbatim).** "We demonstrate that a single crystal of MnTe2 is capable of storing/writing information readable by magnetometry" (Abstract)

**Internal evidence.** Readout of the sign by magnetometry is demonstrated. The write step is confounded (C-01). No retention time, error rate or cycle endurance beyond a few cycles is given.

**Literature.** [C-001].

**Alternatives.** Ordinary field cooling.

**Standard practice.** P-8, P-12.

**Strongest reading.** One bit set by the field during cooling through TN can be read back by magnetometry during warming.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 1G, S4; C-001
- **Would settle it:** As C-01.
- **Summary:** A state set by field cooling is readable; writing by a pulse above TN is not shown.

### C-08: every crystal

**Claim (verbatim).** "every clean MnTe2 crystal can function as a bistable memory element" (Results, p. 4)

**Internal evidence.** S5 and S6 show cycles without write steps; all their zfc moments have one sign, so neither demonstrates switching by writing.

**Literature.** None.

**Alternatives.** Sample dependence of the moment (factor of about 3) is acknowledged.

**Standard practice.** P-10.

**Strongest reading.** Three crystals show a remanent moment below TN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. S4–S6
- **Would settle it:** Write protocol with nulled magnet on a stated set of crystals.
- **Summary:** Three crystals are shown and write steps only partly; the write mechanism itself is not established.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
