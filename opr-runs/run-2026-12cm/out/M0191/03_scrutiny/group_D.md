# Group D

### D-01: 20 nm decay length

**Claim (verbatim).** "phonons, which are expected to dissipate within a few picoseconds in AC at cryogenic temperatures (34) ... would indicate a characteristic decay length in the order of 20 nm." (p. 4)

**Internal evidence.** 2 km/s × 10 ps = 20 nm; 'a few picoseconds' (3 ps) would give 6 nm, so the order of magnitude holds only at the upper end.

**Literature.** Only the abstract of reference 34 was read; it gives no times [C-007]. References 39 and 40 were read as abstracts [C-009, C-010]; they do not show the 2 km/s value there.

**Alternatives.** Group velocity of high-frequency phonons can be much lower than acoustic sound speed.

**Standard practice.** Cite the lifetime and velocity values used.

**Strongest reading.** If lifetimes are a few ps, high-energy phonons travel nanometres to tens of nanometres.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-007
- **Would settle it:** The text of reference 34 with the lifetime used.
- **Summary:** Lifetime and velocity sources could not be checked.

### D-02: rate follows excited-state population

**Check.** Fig. 4A: saturation curves fit the four data sets (0.7–3.1 nW).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fits are good over the range shown.

### D-03: independent of base temperature

**Check.** Fig. 4A inset: added rates at 1.98–2.27 K overlap within a few per ms while the baseline changes about fifteenfold. Thermal heating at fixed power would scale the added rate with the baseline.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Overlap is clear and is a strong non-thermal signature.

### D-04: ratio 0.65 against 20

**Claim (verbatim).** "switching rates of the fast and slow TLSs caused by the heater molecule are proportional at a ratio Δrfast/Δrslow = 0.65. This is in strong contrast to the much larger slope ... when the sample was conventionally heated" (p. 5; Fig. 4B)

**Internal evidence.** Fig. 4B: molecular points run from (16, 296) to (86, 335) per ms and classical from (19.5, 370) to (29, 560): slopes near 0.6 and 20. The contrast is large and clear. But at r_slow = 16–29 per ms Fig. 4B has r_fast 295–560, where Fig. 2D gives about 470–750 for the same TLSs. Fig. 2D implies dln r_fast/dln r_slow = 30/40 = 0.75; the classical points of Fig. 4B give ln(560/370)/ln(29/19.5) = 1.04 ± 0.08.

**Literature.** Not applicable.

**Alternatives.** A different cool-down, TLS parameters that drifted, or a different rate definition could explain the mismatch; none is stated.

**Standard practice.** Say when each data set was taken (P-7). One molecule, one TLS pair (P-8).

**Strongest reading.** Self-excitation raises the two rates by similar amounts; chromium heating raises the fast rate about twenty times more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2D, Fig. 4B
- **Would settle it:** Slow and fast rates from the same session for both figures.
- **Summary:** Contrast holds; absolute fast rates disagree with Fig. 2D.

### D-05: high-energy phonons make the rates comparable

**Claim (verbatim).** "In the case of a molecular heater, however, the TLS barrier heights are much lower than the energies of the generated phonons. Consequently, switching rates become comparable for the two TLSs." (p. 5)

**Internal evidence.** D-03 and D-04 show the drive is not thermal.

**Literature.** Vibrons of 5–100 THz and their relaxation to phonons are described in reviews [C-011]; a phonon cut-off set by molecular size is used in [C-012].

**Alternatives.** Excitation may flip the TLSs directly: the same coupling that shifts the molecular line changes the TLS potential when the molecule is excited, and local vibrational relaxation can act on a nearby TLS without any travelling phonon. Either gives comparable added rates. Neither is tested.

**Standard practice.** A control that separates electronic excitation from heat deposited, for example pumping a vibronic line against the zero-phonon line (P-4).

**Strongest reading.** Molecular excitation drives both TLSs by a process that does not depend on their barrier as thermal activation does.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Added rates per excitation as a function of excess vibrational energy deposited.
- **Summary:** Non-thermal drive shown; phonons as its cause not isolated.

### D-06: non-equilibrium heat propagation

**Claim (verbatim).** "revealing the non-equilibrium character of heat propagation from a quantum emitter." (Abstract)

**Internal evidence.** The non-equilibrium evidence (Fig. 4) is from the readout molecule acting on its own TLSs. No propagation is measured there, and no fast/slow ratio is given for the distant heaters.

**Literature.** By the paper's own estimate high-energy phonons decay within about 20 nm (p. 4).

**Alternatives.** Direct excitation-induced switching, as in D-05.

**Standard practice.** An independent line for the tier-3 claim (P-6).

**Strongest reading.** A single emitter drives its nearby TLSs out of thermal equilibrium; nothing is shown about how non-equilibrium energy propagates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; p. 4
- **Would settle it:** Fast/slow ratio against heater distance.
- **Summary:** Local non-thermal drive shown, not propagation.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: D-04 set to not headline (the abstract's statement is carried by D-06)
