# Phase 3: Group D, Redox mechanism

### D-01: Cr3+/6+ without a Cr4+ intermediate

**Claim (verbatim).** "The active redox couple in transformed C20 is Cr3+/6+, with no clear intermediate Cr4+ state, since the pre-edge ratio rises directly from 0.12 (100% Cr3+) to 0.36 at 3.0 V on discharge (0.29 on charge)"

**Internal evidence.** Fig. 4d shows the ratio moving from 0.12 to 0.86–0.87, so most Cr swings between 3+ and 6+.

**Literature.** No outside source needed.

**Alternatives.** A ratio above the CrO2 value (0.14) can come from a mixture of Cr6+ with Cr3+ and octahedral Cr4+; with CrO2 at 0.14, close to Cr3+, the intensity alone barely distinguishes Cr4+ from Cr3+.

**Standard practice.** Speciation normally uses linear-combination or L-edge fitting with a Cr4+ reference (P-13).

**Strongest reading.** Cr3+ and Cr6+ are the end states of the redox.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Linear-combination fit of Cr K or L-edge spectra including a Cr4+ reference.
- **Summary:** The net Cr3+↔Cr6+ swing is shown; pre-edge intensity cannot exclude Cr4+ in mixtures.

### D-02: Cr6+ moves to tetrahedral sites

**Check.** The strong pre-edge at 4.8 V (Fig. 4b) is consistent with tetrahedral Cr6+, and ref. 39 [C-001] and an in situ XAS study of a related oxide [C-010] report this migration, but the confirming EXAFS is not visible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14; C-001; C-010
- **Would settle it:** Supplementary Fig. 11.
- **Summary:** The EXAFS analysis is only in the supplement.

### D-03: Cr end states

**Check.** Fig. 4d: pre-edge ratio 0.86–0.87 at 4.8 V (about 85% of the way from the 3+ powder value to CrO3) and 0.12 at 2.0 V, near the 3+ powder reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Pre-edge ratios support both end states.

### D-04: Reversible three-electron Cr redox

**Claim (verbatim).** "combined with the reversible three-electron redox provided by Cr"

**Internal evidence.** Fig. 4d shows about 85% of Cr reaching 6+ and returning to 3+ in the first cycle after activation, so about 2.5 electrons per Cr. Ex-situ cells were held at voltage for 6 h before disassembly (Methods p. 25), which lets slow reactions finish and can hide kinetic hysteresis present during cycling. Pre-edge ratios differ between branches at 3.0 V (0.36 vs 0.29) and 3.5 V (0.60 vs 0.50). Fig. 2f shows charge capacity above discharge capacity throughout: 297 vs 256 mAh/g at cycle 1 and about 237 vs 228 at cycle 100 (coulombic efficiency about 86% and 96%, read from the plot). No coulombic efficiency is stated.

**Literature.** Ref. 39 reports that reversible Cr3+/6+ in Li1.2Cr0.4Mn0.4O2 needs a wide window because of polarization [C-001, abstract]; an in situ XAS study reports highly reversible three-electron Cr redox after the first charge in that compound [C-010].

**Alternatives.** Irreversible charge of several mAh/g per cycle can be electrolyte oxidation, shuttling or loss of active redox; the data do not separate these.

**Standard practice.** Reversibility over life needs spectroscopy after many cycles and reported coulombic efficiency (P-6).

**Authors' reply considered.** Cr supplies most of the metal capacity, and 89% of it is retained over 100 cycles at an unchanged average voltage (Fig. 2f), with normalized profiles in Supplementary Fig. 8a. This argues against gross irreversibility, but capacity alone does not show how much of the Cr swing survives, and the abstract's claim is about that redox.

**Strongest reading.** In the first cycle after activation, most Cr can be taken to 6+ and back to 3+ near equilibrium.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; Fig. 4d; Methods p. 25; C-001
- **Would settle it:** Cr K-edge at cycle 100 without the long hold, plus reported coulombic efficiency per cycle.
- **Summary:** Large Cr3+/6+ swing shown on relaxed samples in one cycle; reversibility over cycling is not demonstrated.

### D-05: Mn stays between 3+ and 4+

**Check.** Fig. 4e edge energies move monotonically with charge; the labelled valences come from linear-combination fits shown only in the supplement and have no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** Edge energies and fitted endpoints support the range.

### D-06: Both metals active over the window

**Check.** Cr pre-edge (0.82→0.87 discharge, 0.78→0.86 charge) and Mn edge energy both change, by small amounts, between 4.5 and 4.8 V; the changes are not given uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Summary:** Both indicators change across the full window, only slightly at the top.

### D-07: Capacity equals TM redox capacity

**Check.** Recomputed: M = 83.69 g/mol; 0.6 e− (Cr) + 0.2 e− (Mn from 3.67) = 0.8 e− per formula = 256.2 mAh/g. The arithmetic is right; what it implies is D-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 15
- **Summary:** The arithmetic agrees.

### D-08: Remainder attributed to O redox

**Claim (verbatim).** "XAS shows that both remain slightly below full oxidation at the top of charge, so we expect the remainder to be attributed to O redox"

**Internal evidence.** The paper's own values: Mn from 3.83–3.89 to 3.36 (0.6 Mn gives 0.28–0.32 e−); Cr pre-edge fraction from about 0.85 to 0.02 (0.2 Cr × 3 e− gives about 0.50 e−). Total 0.78–0.81 e−, or 251–261 mAh/g at 320 mAh/g per electron (reviewer calculation). This equals 256 mAh/g within the reading and fit accuracy, so no remainder is required on discharge.

**Literature.** No outside source needed.

**Alternatives.** O redox may still take place, as the RIXS feature indicates (D-09), and can overlap with parasitic charge.

**Standard practice.** A capacity balance uses the measured initial and final valences, with uncertainties (P-2).

**Strongest reading.** The capacity balance is consistent with TM redox supplying essentially all of the discharge capacity; O redox is indicated spectroscopically but not quantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e; p. 15
- **Would settle it:** A balance with measured valences and uncertainties on the same cycle.
- **Summary:** Mn is reduced below 3.67 on discharge, so the metals' measured swing already covers 256 mAh/g.

### D-09: Reversible oxygen redox

**Check.** Fig. 4f: the 4.8 V spectra (points 1 and 9) overlap closely and the 523.7 eV feature disappears on discharge. The 2.0 V curve and the pristine powder differ visibly near 524–525 eV. RIXS reports on electronic state, not on gas release. The narrower statement: the oxidized-O feature recurs on the next charge and vanishes on discharge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Quantified feature area over several cycles with gas analysis.
- **Summary:** Overlap shows the feature returns; the discharged spectrum differs somewhat from pristine and no quantity is given.

### D-10: No oxygen loss during activation

**Claim (verbatim).** "the oxidized O feature intensity in C20 is unchanged between the 1st and last pulse, indicating no O loss during the activation protocol"

**Internal evidence.** The first charge in Fig. 2c reaches about 345 mAh/g, 0.28 e− per formula above the 256 mAh/g available from Cr3+→Cr6+ and Mn→4+ (reviewer calculation). The excess needs oxygen oxidation, oxygen release or electrolyte oxidation. The RIXS data are in the supplement; no gas measurement is reported.

**Literature.** Refs. 22 and 53 are cited for O loss in other LMRs; 22 is missing from the list and 53 was not opened.

**Authors' reply considered.** The sentence concerns the activation protocol (1st to last pulse), not the first charge. Even so, a retained-species signal cannot show that nothing left the particles, and p. 4 contrasts the design with transformation driven by O redox and loss.

**Alternatives.** Oxygen oxidized and then released from surfaces early in the first charge would leave the retained oxidized-O feature of later states unchanged.

**Standard practice.** O loss is normally tested by online electrochemical mass spectrometry from the first charge (P-6).

**Strongest reading.** The bulk oxidized-O signature does not decrease measurably between the first and last pulse.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; pp. 17-18
- **Would settle it:** DEMS/OEMS from the first charge through the 80 pulses.
- **Summary:** A constant RIXS feature does not measure released oxygen, and the first charge passes about 90 mAh/g beyond TM capacity.

### D-11: Weaker, more stable O redox than Ni LMRs

**Check.** No N20 O K RIXS is shown. The paper adds that cross-system quantification "should be treated with caution", which limits the severity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15
- **Would settle it:** O K RIXS of N20 under identical conditions.
- **Summary:** No Ni-based spectrum is measured here; the paper itself advises caution.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
