# Group E: Logic demonstration

### E-01: Reconfigurable logic in a single Hall bar

**Claim (verbatim).** "we realize a reconfigurable spin logic operation within a single Hall-bar device" (Abstract)

**Internal evidence.** Fig. 5 (scheme 1: inputs of −15/+15 mA each, summed to −30, 0, 0, +30 mA, reset by ∓40 mA) and Fig. 6 (scheme 2: 0/+30 mA inputs, with the (1,1) case limited to +40 mA instead of the nominal +60 mA, ±40 mA reset). I checked every column of the truth tables against the switching types of B-04: for each type, the state set by the −40 mA reset, whether −30, 0 and +30 mA switch it (small threshold on the negative side for I and II, on the positive side for III and IV) and the polarity. All 32 entries of Fig. 5(a) follow from those rules. Fig. 6(a) follows from them once the labels II and III are exchanged (E-04); as labelled, 6 of its 32 entries differ. Each gate is shown for two passes of the four input combinations (Figs. 5b,c, 6b,c), with level changes of 15 to 20 mΩ against levels held to about ±1 mΩ. All of this is on one Hall bar. The way the demonstration works is disclosed: the two inputs are applied as one summed pulse by the current source (Fig. 5), the (1,1) input of scheme 2 is limited to +40 mA, each evaluation follows a ±40 mA reset, readout comes 5 s after the pulse, and the preset needs a field of 500 Oe, "which may limit device scalability" (p. 15).

**Literature.** [39] (full text, C-001) shows the same architecture (summed inputs IA + IB, a reset pulse, gate selected by the bias field, NOT from NAND) at 1.5 mA with an applied ±0.6 kOe field. See `04_references/ref_39.md`.

**Alternatives.** Not applicable to a truth-table demonstration; the Fe planar Hall term (B-08) would matter only if the Fe state changed.

**Standard practice.** Logic demonstrations normally report all input combinations repeated many times with error counts and the margin between inputs and thresholds (P-28, P-20). Two passes per gate are shown.

**Strongest reading.** On one Hall bar, with the Fe layer preset along four directions, the Hall-resistance state after a reset and a summed-current pulse follows AND, NAND, OR, NOR, TRUE and FALSE truth tables, two passes each. That is the claim, with the disclosed conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; p. 11-13, 15
- **Summary:** truth tables follow from the four switching types and are measured twice each on one device, with the stated reset, summed input and field preset.

### E-02: Seven operations

**Claim (verbatim).** "By selecting the Fe layer magnetization, we demonstrate seven Boolean logic operations within the same device, including AND, OR, NOT, NAND, NOR, TRUE, and FALSE." (p. 11)

**Internal evidence.** Measured: AND, OR, NAND, NOR (Figs. 5b,c, 6b) and TRUE and FALSE (Fig. 6c, and Type I, II columns of Fig. 5) where the Rxy state does not change after a reset. NOT is "realized from the NAND operation by fixing one input" (p. 12): it is read from two rows of the NAND truth table ((0,1) → 1 and (1,1) → 0 in Fig. 5a) and has no measurement of its own. TRUE and FALSE are constant outputs: no switching occurs, and a device with no function would give the same. The Discussion lists "AND, NAND, NOR, and NOT" (p. 14) and the Conclusions list seven, an inconsistency of wording only.

**Literature.** [39] obtains NOT from NAND in the same way.

**Alternatives.** Not applicable.

**Standard practice.** A NOT gate is tested with a single input as input (P-28).

**Strongest reading.** Four two-input gates (AND, OR, NAND, NOR) were measured; NOT is read from the NAND table; TRUE and FALSE are constants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; p. 12
- **Would settle it:** a measured NOT sequence with one input held at "1".
- **Summary:** six operations are measured (two of them constants); NOT is derived from NAND rows.

### E-03: Operating window of scheme 1

**Check.** The statement is consistent with the loops: small-threshold transitions near 15 to 25 mA and large-threshold near 35 to 40 mA (B-03), so ±30 mA lies between them. The pulse trains of Fig. 2(f) and S7 show the effect at those amplitudes. The window is about 5 to 15 mA wide on each side and the thresholds are gradual, so the margin is modest. The sentence conflicts with the earlier "small switching current appearing at about ±30 mA" (B-03), which is the looser of the two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ±30 mA lies between the small (15 to 25 mA) and large (35 to 40 mA) thresholds; the margin is modest.

### E-04: Gate labels for Types II to IV in scheme 2

**Claim (verbatim).** "Type-Ⅱ and Type-Ⅳ correspond to “OR” and “NOR” operations, respectively" (p. 13)

**Internal evidence.** Two inconsistencies. (a) Text against figure: Fig. 6(a) gives Type II as 1,0,0,0 (NOR) and Type IV as 0,1,1,1 (OR) under the −40 mA reset; Fig. 6(b) labels Type II "NOR" and Type IV "OR"; the paragraph after the quoted sentence says "OR (Type-Ⅳ)". The sentence has the two swapped. (b) Fig. 6 against Fig. 5 and p. 7: in Fig. 6(b) the panel labelled II is switched down by the +30 mA inputs and the panel labelled III is not (only +40 mA switches it). In Fig. 5(b),(c) it is the other way round: Type III is switched by +30 mA (NAND from the (1,1) input of +30 mA) and Type II is not (constant output at −40 mA reset). The definition on p. 7 agrees with Fig. 5 (Types III and IV have the small threshold at positive current). Derived from those thresholds, scheme 2 with a −40 mA reset gives I AND, II NAND, III NOR, IV OR; Fig. 6 shows I AND, II NOR, III NAND, IV OR. So the II and III labels of Fig. 6 are exchanged relative to the rest of the paper (or the presets differ). The four gates are all still measured; only the type-to-gate map is affected.

**Literature.** None.

**Alternatives.** The Fe preset for Fig. 6 may have differed from that for Fig. 5; the paper does not say.

**Standard practice.** One naming of the presets throughout (P-16, P-18).

**Strongest reading.** Scheme 2 yields AND, NAND, NOR and OR on the four presets; which preset gives NAND and which NOR is stated inconsistently.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a),(b); Fig. 5(a),(b); p. 7; p. 13
- **Would settle it:** the corrected labels of Fig. 6(a),(b), and the Fe preset used for each panel.
- **Summary:** the text swaps OR and NOR for Types II and IV, and Fig. 6 swaps II and III relative to Fig. 5 and p. 7.

### E-05: Origin of the gate set

**Check.** The gate for each type follows from its polarity (which state a −40 mA reset gives) and its bias (which current sign has the small threshold). I derived the 32 entries of Fig. 5(a) and the 32 of Fig. 6(a) from these two properties and the amplitudes −30, 0, +30 (+40 clipped) mA. All of Fig. 5(a) agrees. Fig. 6(a) agrees in 26 entries as labelled and in all 32 when the II and III labels are exchanged (E-04). For example, Type IV (polarity up at positive current, small threshold positive): −40 mA gives 0, −30 mA does not switch it, +30 mA does: AND. So the statement is a correct reading of the tables.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** polarity plus bias reproduce every row of the two truth tables.

### E-06: Reconfiguration by the Fe preset as the key advantage

**Claim (verbatim).** "A key advantage of this method is that multiple logic functions can be reconfigured in a single device element by programming the Fe layer magnetization." (p. 14)

**Internal evidence.** Reconfiguration is shown only by the external 500 Oe preset along an axis before each configuration (p. 7), and the next paragraph says "the programming step currently requires an external magnetic field, which may limit device scalability". No electrical programming is shown, and no comparison of cost against other schemes. [39] reconfigures the same architecture by switching the sign of an applied field. What differs here is that the field is applied only to set the preset and not during operation.

**Literature.** [39] (C-001).

**Alternatives.** Not applicable.

**Standard practice.** An advantage claim needs the comparator (P-14, P-28).

**Strongest reading.** One Hall bar can be put into four gate configurations by a field preset that need not be present during operation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; p. 15; C-001
- **Would settle it:** electrical reprogramming of the Fe state in this stack, and a comparison with field-programmed devices.
- **Summary:** reconfiguration is by a field preset (stated on p. 15); the advantage over field-programmed schemes is operation without a bias field.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (for F-06, F-07)
- Registry changes made in this phase: none
