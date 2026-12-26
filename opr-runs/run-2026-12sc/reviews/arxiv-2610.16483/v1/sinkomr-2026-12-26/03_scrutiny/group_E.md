# Phase 3: Group E

### E-01: reversed junction shows no diode

**Claim (verbatim).** "Unlike the original configuration, the reversed junction shows no detectable zero-field diode response (Fig. 4b)." (Results, p. 5; Abstract)

**Internal evidence.** Fig. 4b: the two distributions overlap between 113.6 and 114.8 µA; by eye their centres differ by less than about 0.1 µA, η below about 0.05 %, against ~3 % in the main device. Same switching method, so this is a useful null. One reversed junction; temperature 100 mK.

**Literature.** Not needed.

**Alternatives.** The junction differs in critical current (≈ 114 against ≈ 23 µA), not only in stacking.

**Standard practice.** State means, widths and number of reversed devices (P-3, P-5).

**Strongest reading.** The reversed junction measured shows no zero-field diode. This is about one junction, which the sentence "the reversed junction" states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Overlapping distributions in the reversed junction measured.

### E-02: phase originates in the superconducting state

**Claim (verbatim).** "This comparison indicates that the anomalous phase originates within the superconducting state, while its manifestation in the Josephson diode response depends on the electrode configuration" (Results, p. 5)

**Internal evidence.** The diode is seen in three junctions of the original order (Fig. 3; ED Fig. 4g,h), but the inference rests on a single reversed junction without it (Fig. 4a,b), whose critical current is about five times that of the main device. Its absence need not exclude an interfacial mechanism, because a reversed stack of separate flakes is also a new interface.

**Literature.** Ref. [6] finds no correlation of η with TaS2 thickness or RN in pristine junctions and argues against an interfacial origin [C-001]; that is support from other devices, not from this comparison.

**Alternatives.** Device-to-device variation of the oxide interface, current distribution or trapped flux could each leave the one reversed junction without a diode.

**Standard practice.** Several junctions per stacking order, with comparable Ic and interface characterization (P-4, P-5).

**Strongest reading.** The diode response differs between the two junctions measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b, Fig. 1h; C-001
- **Would settle it:** Statistics of η over several junctions of each stacking order, made from the same flakes.
- **Summary:** A single reversed junction cannot separate interface, geometry and bulk origin.

### E-03: Tc of 0.9 K as monolayer NbSe2

**Claim (verbatim).** "its transition temperature decreases to Tc ≃ 0.9 K (Fig. 4c), as reported for monolayer NbSe2" (Results, p. 5)

**Internal evidence.** Fig. 4c: supercurrent vanishes near 0.9–1 K.

**Literature.** Wang et al. report 1.0 K (R = 0.5 RN) for CVD-grown monolayer NbSe2 [C-008]. The preprint of [33] quotes 3 K for monolayer NbSe2 from exfoliated flakes [C-003].

**Alternatives.** Disorder or charge transfer from CTA+ and the anode could suppress Tc without monolayer-like decoupling.

**Standard practice.** Cite both values.

**Strongest reading.** Tc matches CVD monolayer material, not the higher exfoliated value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-008; C-003
- **Would settle it:** Hc2 anisotropy of the intercalated NbSe2 electrode.
- **Summary:** Matches one monolayer value and not the other.

### E-04: diode appears after NbSe2 intercalation

**Claim (verbatim).** "Crucially, the emergence of the zero-field diode response after NbSe2 intercalation (Fig. 4d and Extended Data Fig. 5)" (Results, p. 5; Abstract)

**Internal evidence.** Fig. 4d: 5.41 against 5.21 µA at 100 mK, Δ ≈ 0.2 µA, η ≈ 2 %, well above the pre-intercalation bound. ED Fig. 5b agrees. One device.

**Literature.** Not needed.

**Alternatives.** The Mg anode used for NbSe2 intercalates both materials (Methods), and the treatment changes Ic by ~20 times; the observation is solid, its attribution is judged under E-05.

**Standard practice.** Replicate (P-5).

**Strongest reading.** After the second intercalation this junction shows a zero-field diode.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; ED Fig. 5
- **Summary:** Shifted distributions after intercalation in one device.

### E-05: intercalation tunes internal phase structure

**Claim (verbatim).** "molecular intercalation acts as a tuning knob for its internal phase structure." (Abstract; p. 5)

**Internal evidence.** One device goes from no diode to a diode after CTA+ intercalation (Fig. 4b,d). No measurement of any phase is made; the treatment also changes Ic (114 → 5 µA), Tc and interface, and by Methods it can act on TaS2 too.

**Literature.** The authors' cited preprint [6] reports that TMA intercalation of TaS2 lowers η in the same junctions [C-001], so intercalation does change the response.

**Alternatives.** A changed current-phase relation, interface, current path or trapped flux after wet processing would each change η without a change of the relative interband phase.

**Standard practice.** A current-phase-relation or SQUID measurement, repeated intercalations and controls (P-4, P-7).

**Strongest reading.** Intercalation can change whether a zero-field diode appears in a junction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d, Methods; C-001
- **Would settle it:** Phase-sensitive measurement of the current-phase relation before and after intercalation on several devices.
- **Summary:** A changed diode in one device does not show what changed inside the superconductor.

### E-06: bottom electrode through current paths

**Claim (verbatim).** "The diode response is therefore predominantly sensitive to the superconducting state of the bottom electrode, likely owing to the asymmetric current paths imposed by the bottom-contact geometry" (Results, p. 5)

**Internal evidence.** Argued from bottom-contact geometry and transport anisotropy; hedged "likely". No measurement varies the current path at fixed stacking.

**Literature.** Ref. [9] reports transport properties of intercalated flakes but no test of this path argument [C-002].

**Alternatives.** The bottom-electrode pattern rests on one reversed junction, before and after intercalation.

**Standard practice.** Contacts on top and bottom of the same junction.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5; C-002
- **Would settle it:** Swap current injection between contacts on one junction.
- **Summary:** Offered explanation without a test.

### E-07: consistency with NbSe2 homojunction report

**Check.** Ma et al. report a field-free diode in thin-flake NbSe2 homojunctions (abstract) [C-007]; whether it is restricted to thin flakes is not settled by the abstract, and the full text could not be read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** Read Ma et al. on thickness dependence.
- **Summary:** Full text not reached.

### E-08: response linked to intercalation-modified lower electrode

**Claim (verbatim).** "This electrode-selective behavior disfavors a purely interfacial origin and instead links the spontaneous response with the intercalation-modified superconducting state of the lower electrode." (Introduction, p. 1–2)

**Internal evidence.** Fig. 4: no diode with pristine NbSe2 below; diode after NbSe2 is intercalated; main device with intercalated TaS2 below has one.

**Literature.** Ref. [6], cited by the paper for other purposes, reports a zero-field diode in junctions with pristine, unintercalated 2H-TaS2 below NbSe2, η ≈ 3 % in one device, and a lower η after TMA intercalation [C-001]. The response therefore does not require an intercalation-modified electrode. The paper does not say this.

**Alternatives.** The TaS2 electrode's own state, with or without intercalation, or the interface could be the source.

**Standard practice.** Include pristine TaS2-bottom junctions as the baseline (P-3, P-4).

**Strongest reading.** Intercalation changes the response; the response in TaS2-bottom junctions exists without it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** η before and after intercalation on the devices of this paper.
- **Summary:** The authors' cited preprint sees the effect without intercalation.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
