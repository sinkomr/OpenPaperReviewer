# Group E: Magnetic mechanism

### E-01: Coexisting couplings in multilayer CrBr3

**Claim (verbatim).** "Multilayer CrBr3 hosts coexisting ferromagnetic and antiferromagnetic interlayer couplings, giving rise to ferrimagnetic (FIM) states and multistep magnetization reversal" (p.1)

**Literature.** [C-009] finds stacking-dependent FM or AFM bilayers grown by MBE. [C-007] finds AFM stackings in some exfoliated parts and notes that only FM coupling had earlier been reported in exfoliated multilayers. [C-008] obtains AFM and mixed states by thermally assisted strain engineering and notes that exfoliated CrBr3 is widely used as a ferromagnet.

**Strongest reading.** Some multilayer CrBr3 samples host mixed couplings; it is not a general property. Whether this flake does rests on E-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; C-008; C-009
- **Would settle it:** Characterization of the stacking or magnetization of the flake used.
- **Summary:** The sources show this for particular stackings in particular samples; exfoliated CrBr3 is commonly ferromagnetic.

### E-02: RMCD shows a layered ferrimagnet

**Check.** No RMCD data are in the main text. This is the only experimental evidence that the relevant CrBr3 is ferrimagnetic.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** RMCD loops of the device flake with field range and temperature.
- **Summary:** The RMCD data are not supplied, and it is not said whether they were taken on the transport device.

### E-03: Simulations reproduce RMCD

**Check.** Fig. 4(b) shows a three-layer loop with plateaus. The layer number and interlayer couplings are chosen (a minimal configuration), and no parameters are given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** Overlay of simulation and RMCD, with the parameters used.
- **Summary:** The simulated loop is shown, but the data it is said to reproduce are not.

### E-04: Interface layer dominates proximity

**Check.** Exchange proximity is short ranged, so the conditional 'can acquire' is plausible if the stack is ferrimagnetic. The calculation itself cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** The first-principles results.
- **Summary:** The calculations are not supplied; short-range dominance of the adjacent layer is physically plausible.

### E-05: Transport crossings are exchange compensation points

**Claim (verbatim).** "The transport-defined sign-reversal fields Bcf and Bcb correspond to compensation points of the low-field superconducting nonreciprocity coefficient, where the interfacial exchange-induced contribution and the external-field induced contribution cancel." (p.4)

**Internal evidence.** Fig. 4(b) draws Bcf and Bcb near -33 and +23 mT; Fig. 2(c) gives -3.6 and +1.8 mT, while the Fig. 2(a) axis would give about -36 and +18 mT (C-01). The drawn markers therefore agree with one plotted scale and not the other. The simulated loop switches near +/-75 mT; the smoothed maps of Fig. 2(a), which run to about +/-100 mT, show no abrupt feature there. Bprox is inferred from the crossings it is meant to explain.

**Alternatives.** Field offset plus conventional diode [C-001, C-003], if the Fig. 2(c) scale is right.

**Defence.** On the map scale the crossings are close to the drawn markers. The markers are not shown to be calculated from any interface exchange field, so this is not an independent prediction.

**Strongest reading.** The identification is a hypothesis consistent with the sign ordering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,c), Fig. 4(b)
- **Would settle it:** An independent measurement of Bprox and of the switching fields on the same device, predicting the crossings on a corrected field axis.
- **Summary:** No independent value of the exchange field exists, and the drawn crossing markers agree with only one of the two conflicting transport field scales.

### E-06: Attribution to layered ferrimagnetism

**Claim (verbatim).** "we attribute these unconventional behaviors to layered ferrimagnetism in CrBr3" (Abstract)

**Internal evidence.** The support is a simulation of a chosen trilayer and a sign-ordering argument. RMCD and first-principles results are not supplied. Whether the simulated field scale matches the measured one cannot be told, because Fig. 2(a) and Fig. 2(b,c) differ by a factor of ten (C-01).

**Literature.** Bare few-layer NbSe2 has a large Bz-driven diode [C-002]; CrBr3 multilayers need special stacking to be ferrimagnetic [C-007, C-008].

**Alternatives.** NbSe2 or edge-barrier diode, odd in Bz, translated by magnet remanence or pinning. This needs no ferrimagnet. Magnet remanence could do the translating only on the Fig. 2(c) scale.

**Defence.** On the Fig. 2(a) scale the inverted crossings would be real and near the Fig. 4(b) markers. That would leave ferrimagnetism a candidate, but no supplied measurement shows it in this flake, so the attribution is still not established.

**Standard practice.** Control heterostructure or bare flake under the same protocol (P-5, P-17).

**Strongest reading.** Ferrimagnetism is one candidate explanation. The paper offers it as an attribution; the evidence shown does not single it out, and if it is removed the abstract's explanation of the reversals does not stand.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 2(c), Fig. 4(b); C-001; C-002
- **Would settle it:** A bare-NbSe2 control and a calibrated-field repeat, plus in-situ magnetometry of the device flake.
- **Summary:** No control without CrBr3, no magnetic data shown for the device, and no independent value of the exchange field.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
