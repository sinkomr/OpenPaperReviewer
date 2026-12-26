# Phase 3: Group C, Pressure and cycles

### C-01: two steps at 2.2 GPa

**Check.** Fig. 2A shows overlapping traces with two steps near 4.4-4.5 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Summary:** Visible in Fig. 2A.

### C-02: incomplete contact

**Check.** Offered with 'likely' and no test. Multiple steps also appear at 10.5 GPa (Fig. 2C), so a two-step transition is not specific to low pressure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2A, 2C
- **Would settle it:** Contact resistance or a second voltage-probe pair versus pressure.
- **Summary:** No evidence for the proposed cause.

### C-03: onset at 6.3 GPa

**Claim (verbatim).** "Upon pressurization to 6.3 GPa, the V-I curves for the 0-p and 0-n sweeps start to diverge, with Ic+>|Ic-|" (p. 4)

**Internal evidence.** Fig. 2A step positions (about ±0.015 mA each), as Ic+ / |Ic−| in mA: 3.7 GPa 4.23/4.18; 5.0 GPa 3.99/4.02; 5.9 GPa 3.91/3.94; 6.3 GPa 3.82/3.73; 7.2 GPa 3.50/3.45. A forward split of 0.05 mA is already present at 3.7 GPa, the same size as the split at 7.2 GPa that the paper counts as a diode, and splits of 0.03 mA with reversed sign appear at 5.0 and 5.9 GPa.

**Literature.** None.

**Alternatives.** Either zero-field asymmetries of order 0.05 mA exist below the stated onset (and below the 5.7 GPa SHG onset), or 0.05 mA is within sweep-to-sweep scatter, in which case the 7.2 and 10.5 GPa splits are not established.

**Standard practice.** P-15: no repeated sweeps or switching distribution.

**Strongest reading.** From 6.3 GPa up, every loading except the 9.5 GPa null shows a forward split (0.05 to 0.36 mA); below it, the split at 3.7 GPa does not persist at 5.0 and 5.9 GPa (Fig. 2A). So 6.3 GPa is where a persistent forward split begins, not where the curves first differ. A split above 0.1 mA is first seen after warming to 6.7 GPa.

Not treated as headline: neither title nor abstract depends on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A
- **Would settle it:** Switching-current histograms (many sweeps, both polarities) at each pressure.
- **Summary:** A persistent forward split begins at 6.3 GPa, but a comparable one already appears at 3.7 GPa, so the onset is not sharp.

### C-04: polarity preserved

**Claim (verbatim).** "the forward diode polarity remains robustly preserved across all pressures" (p. 4)

**Internal evidence.** The sentence opens "Following the onset of the pressure-induced SDE", so it covers pressures from the stated onset. Fig. 2A and 2C: every loading from 6.3 GPa up, other than the 9.5 GPa null, has Ic+ > |Ic−|. The reversed offsets of 0.03 mA at 5.0 and 5.9 GPa lie before that onset (see C-03).

**Literature.** None.

**Alternatives.** A fixed extrinsic asymmetry (contact geometry) would also keep one sign; that bears on the mechanism (C-05), not on the observation.

**Standard practice.** P-9.

**Strongest reading.** Forward polarity in Device 1 for loadings from 6.3 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2A, 2C
- **Summary:** Every loading with a diode from the stated onset upward has forward polarity.

### C-05: implicit mechanism

**Check.** A constant sign follows from any fixed asymmetry of the device, including contacts or thermal geometry; no test separates these.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A
- **Would settle it:** Sign across devices with known crystal orientation and contact layout.
- **Summary:** Constant sign does not point to a particular mechanism.

### C-06: non-monotonic

**Check.** η from Fig. 2A runs 1.2, 4.9, 0.8, 3.0, 5.1, 3.2 % from 6.3 to 9.2 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Summary:** Seen directly in Fig. 2A.

### C-07: flip test

**Claim (verbatim).** "Fig. 2B shows the diode polarity remained unchanged as DAC flipped 180o in cryostat, ruling out residual magnetic flux in the cryostat as the origin of the SDE" (p. 4)

**Internal evidence.** Fig. 2B: forward polarity at 6.3 GPa and, after warming and inverting the cell, at 6.7 GPa. The split changed from 0.09 to 0.34 mA between the two.

**Literature.** None.

**Alternatives.** A static cryostat field would give a response odd in that field, which inversion reverses, so it is not the source. Flux or magnetization fixed in the cell or sample rotates with it and is not tested.

**Standard practice.** P-6: the flip was combined with a thermal cycle and pressure change.

**Strongest reading.** The polarity does not come from a static residual field of the cryostat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B
- **Summary:** Sign survives inversion, although other conditions also changed.

### C-08: SDE vanishes at 9.5 GPa

**Check.** Fig. 2C lower traces overlap to within about 0.02 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** Traces overlap.

### C-09: no recovery in field

**Check.** The evidence is Fig. S4, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S4.
- **Summary:** Evidence is in missing supplementary material.

### C-10: distinct from magnetochiral mechanism

**Check.** Loss of the effect after thermal cycling says nothing about magnetochiral anisotropy, which in ref 10 [C-002] is a field-odd effect absent at zero field. The paper itself offers stress redistribution as another reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-002
- **Would settle it:** A measurement that separates the two mechanisms in one device.
- **Summary:** A disappearance does not identify a mechanism.

### C-11: recovery at 10.5 GPa

**Claim (verbatim).** "when the stabilized pressure was manually increased to 10.5 GPa, the SDE re-emerged (Fig. 2C), suggesting that the restoration of SDE could be correlated with the re-introduction of stress" (p. 4)

**Internal evidence.** Fig. 2C upper: Ic+ ≈ 2.82, |Ic−| ≈ 2.76 mA, η ≈ 1 %, in a curve with several steps.

**Literature.** None.

**Alternatives.** The 0.06 mA split is about the size of the splits below the stated onset (C-03), so scatter or inhomogeneous current flow are open.

**Standard practice.** P-15, P-16: one loading; stress is not measured.

**Strongest reading.** A small forward split reappeared after reloading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Would settle it:** Repeated sweeps and a second vanish-and-reload sequence.
- **Summary:** The recovered split is small and the stress link rests on one instance.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
