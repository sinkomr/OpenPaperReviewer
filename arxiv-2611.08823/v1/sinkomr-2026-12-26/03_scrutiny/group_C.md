# Scrutiny, group C: Transport quality after mask removal

### C-01: Plateau near 2e2/h

**Check.** The archived line cut gives 0.95-1.06 (2e2/h) over about 0.1 V of gate (C-010). The height depends on the subtracted 3 kΩ: an error of ±500 Ω moves it by about ±4%, so 'near' is the right wording.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-010
- **Summary:** The plateau reproduces from the archived data.

### C-02: Subband spacing and lever arm

**Check.** The diamond vertices lie near ±6 mV over about 0.18-0.2 V of gate, giving about 30-35 meV/V. No uncertainty is given; the diamond edges are broad, so about ±20% is a fair reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Consistent with the diamond in Fig. 3a to reading accuracy.

### C-03: Consistent with the Fig. 2 lever arm

**Claim (verbatim).** "This value is consistent with the lever arm extracted from the QD spectroscopy in Fig. 2." (Sec. II)

**Internal evidence.** Fig. 2d: one gate, 15 nm oxide, 60 meV/V. Fig. 3: three gates swept together, 30 nm oxide, 34 meV/V.

**Literature.** None.

**Alternatives.** Sweeping three gates raises the effective lever arm compared with one gate.

**Standard practice.** Compare like with like.

**Strongest reading.** Both are tens of meV/V, far above the 1.1 meV/V of the mask device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 2, Fig. 3
- **Would settle it:** Both lever arms from the same gate configuration.
- **Summary:** 34 and 60 meV/V come from different gate configurations; they agree only in order of magnitude.

### C-04: Zeeman-split plateau and g about 16

**Check.** g = 5.3 / (0.05788 × 5.5) = 16.6. The archived 5.5 T cut shows a plateau of 0.44-0.5 (2e2/h). Similar values, about 15, are in the ref. [14] preprint (C-003).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c-f; C-010
- **Summary:** 5.3 meV / (0.0579 meV/T × 5.5 T) = 16.6, and the e2/h plateau reproduces.

### C-05: Zero-bias dip from dissipative tunnelling

**Claim (verbatim).** "The minor dip at zero bias is likely due to dissipative tunneling [37, 38]." (Sec. II)

**Internal evidence.** The dip is seen in Fig. 3a only; no temperature or bias scaling is given.

**Literature.** Ref. [37] (C-008) shows environmental Coulomb blockade with a deliberately resistive lead in InAs-Al. The present device has no stated resistive lead. Ref. [38] was not read.

**Alternatives.** Weak Coulomb blockade (finite charging energy appears in narrow wires, ref. [39]), a resonance, or contact effects.

**Standard practice.** Scaling test (P-5). (P-5)

**Strongest reading.** A small zero-bias suppression exists; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Fig. 3a; C-008
- **Would settle it:** Temperature and bias power-law scaling of the dip, or its dependence on a controlled lead resistance.
- **Summary:** No test of the mechanism; charging effects in narrow wires are not excluded.

### C-06: Dip indicates different environments

**Claim (verbatim).** "but is absent in those with large areas [19, 20], indicating different electro-magnetic environments." (Sec. II)

**Internal evidence.** No data here compare sizes.

**Literature.** Supplementary plateau maps in the ref. [39] preprint (C-002) show dark zero-bias lines in narrow devices without discussing them; the text of the [20] preprint (C-001) on its wide devices does not discuss a dip.

**Alternatives.** Smaller wires also have larger charging energy and contact resistance.

**Standard practice.** Controlled comparison.

**Strongest reading.** The dip appears in narrow wires; the paper shows no comparison with wide ones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Devices of both sizes on the same circuit, with the environment varied.
- **Summary:** A difference between wire sizes does not identify an electromagnetic-environment cause.

### C-07: Transport channel preserved after mask removal

**Claim (verbatim).** "These results confirm that the pristine, low-disorder transport channel is well-preserved during the new fabrication steps, i.e., the mask removal." (Sec. II)

**Internal evidence.** One representative device, 95 nm wide, 450 nm long, with a chosen 3 kΩ subtraction. No count of devices tried.

**Literature.** The ref. [14] preprint (C-003) reports g about 15 and subband spacings near 8 meV; the [19] preprint (C-004) reports smaller spacings. The [20] preprint (C-001) reports quantization in channels up to 1.7 µm, and that 26 of 28 devices with 240-450 nm channels from an intermediate recipe showed none.

**Alternatives.** A short channel can show a plateau despite appreciable disorder; a selected device may not be typical.

**Standard practice.** Device statistics and channel-length comparison (P-13). (P-8, P-13)

**Strongest reading.** Ballistic transport with a quantized plateau and Zeeman splitting can survive mask removal, in at least one short device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 3; C-001
- **Would settle it:** Several mask-removed devices, including long channels, against mask-retaining controls from the same growth.
- **Summary:** One 450 nm device shows ballistic features; it cannot show that disorder is unchanged from wires ballistic over 1.7 µm.

### C-08: Ballistic transport despite small area

**Claim (verbatim).** "More importantly, as demonstrated in Fig. 3, the ballistic transport remains despite the small area and the increased surface-to-volume ratio." (Sec. III)

**Internal evidence.** The sentence follows the comparison of the narrow wire of Fig. 4g (about 25 nm) with an earlier 240 nm wire. Fig. 3's device is about 95 nm wide (Sec. II), and the growth steps it cites (Figs. 1a-c) include no Te cap.

**Literature.** The [39] preprint (C-002) shows ballistic signatures in devices of 1500 and 460 nm2 cross-section (the latter 30 nm wide at the top). They carry no Pb, and it defers their growth to another work, so whether they saw a Te step is not stated.

**Alternatives.** Surface damage from capping and decapping would appear only in Te-processed wires. The authors can reply that 95 nm is already under half the earlier width and that [39] goes down to 30 nm; neither tests a capped and decapped wire, and the sentence rests on Fig. 3.

**Standard practice.** Test the structure the claim is about. (P-4, P-13)

**Strongest reading.** Ballistic features persist in a 95 nm wire here, and the authors' preprint reports signatures in narrower ones; no wire known to be Te-processed has been measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II (width 95 nm), Fig. 4g,h; C-002
- **Would settle it:** Transport on a narrow wire that has been capped, exposed and decapped.
- **Summary:** The Fig. 3 wire is about 95 nm wide, not the 25 nm wire just discussed, and its described growth has no Te cap step.

### C-09: Much smaller cross-section

**Check.** At the common 50 nm scale bar the inset wire is about 26 nm wide and the earlier one about 240 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4h; C-002
- **Summary:** The inset wire is about 25 nm wide against about 240 nm.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
