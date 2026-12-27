# Group D: Solar cells

### D-01: upper limits for device lifetimes

**Claim (verbatim).** "we arrive at upper limits for interface-dominated recombination lifetimes: 200 ns (control) and 750 ns (OAI-treated)" (p.5)

**Internal evidence.** Solving S50-S56 with Table 1 values (n_phi from Figs. S10-S12, G = 2.5e21 cm-3 s-1) reproduces 202 and 751 ns. In that solution p is far below n and most carriers sit in the transport layers: (n+p)/2G ignores them, and counting them gives 1.7 and 3.3 µs. The slowest small-signal mode of the same model is 0.63 and 1.2 µs. The control value falls from 383 to 166 ns between 0.1 and 2 suns. It runs from about 420 to 90 ns for the range of spiro kint plotted in Fig. S11 (2e-10 to 2e-9 cm3/s), and n_phi of that stack is not constrained (flat profile; 1.5e15 cm-3 gives about 310 ns). Narrower statement: the model, at its point estimates and one sun, gives 200 and 750 ns for the absorber-resident effective lifetime.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-2, P-7, P-12.

**Strongest reading.** The numbers reproduce, but count absorber carriers only and are not shown to bound the IMPLS lifetime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S13; Table 1
- **Would settle it:** Compute the model's own IMPLS and IMVS response for the full stack, analyse it like the data, and give uncertainty bands.
- **Summary:** The numbers reproduce, but count absorber carriers only and are not shown to bound the IMPLS lifetime.

### D-02: device value matches the limit

**Claim (verbatim).** "We determined 190 ns for the control device (just below the predicted limit)" (p.6, conclusion)

**Internal evidence.** The measured value is a small-signal circuit time constant; the limit is a steady-state (n+p)/2G. The model limit depends on intensity (383 to 166 ns) while the measured control tau_eff is flat (S16b), and it moves by about 60 % for a factor of two in kint of the spiro stack. Closeness at one sun therefore tests neither number. The paper presents 200 ns as an upper limit and draws no further conclusion from the closeness (p.6), and the device values rest on their own fit (D-07), so what is missing is a caveat. Narrower statement: the two point estimates at one sun are close.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-5, P-7.

**Strongest reading.** The point values are close, but they are differently defined and carry no uncertainty, so this is no test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S13; Fig. S16b
- **Would settle it:** Model-predicted device spectra against measured ones over intensity.
- **Summary:** The point values are close, but they are differently defined and carry no uncertainty, so this is no test.

### D-03: circuit model describes data

**Claim (verbatim).** "However, we will show that the model still describes our data accurately." (p.5)

**Internal evidence.** A two-pole, one-zero function fitted per intensity has enough freedom to follow Re(IMPLS) whatever the underlying circuit, so fit quality does not test the assumptions, two of which the paper says are not strictly valid. The testable prediction is Vint/Velec = 1 + iw*tau_elec (S66) with shared poles: the fast pole differs 1.5-3 times, and in the control cell above about 0.7 suns the slow pole also differs, by about 1.5 times (S16a). IMVS fits miss low-intensity data (Figs. S15b, S17b). Narrower statement: the functional forms fit IMPLS well and IMVS at higher intensity.

**Literature.** Cited: [25]. Sources opened are in the citations table.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-5, P-11.

**Strongest reading.** IMPLS is fitted well; IMVS departs at low intensity and its poles disagree (fast; in the control also slow).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S15, S17; S66; C-001
- **Would settle it:** Test the measured IMPLS/IMVS ratio against S66.
- **Summary:** IMPLS is fitted well; IMVS departs at low intensity and its poles disagree (fast; in the control also slow).

### D-04: fast constant blamed on cabling

**Claim (verbatim).** "We attribute this to limitations in the IMVS setup: long cables (≈ 2.5 m) introduce a signal delay and stray capacitance" (p.6)

**Internal evidence.** IMVS and IMPLS were measured simultaneously with the cell connected (S19), so stray capacitance is part of the circuit whose poles both observe; it cannot by itself give them different poles. A readout delay or readout transfer function could, but references were measured (S19) and no cable-length test is shown. A breakdown of the circuit model is not excluded. The explanation addresses only the fast constant; in the control cell above about 0.7 suns the slow constants disagree as well (S16a).

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-3, P-5.

**Strongest reading.** No test is shown, and capacitance on a shared circuit acts on both signals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; S19
- **Would settle it:** Repeat with short cables and report both fast poles.
- **Summary:** No test is shown, and capacitance on a shared circuit acts on both signals.

### D-05: IMPLS measures the device lifetime

**Claim (verbatim).** "We emphasize the ability of IMPLS to measure the charge-carrier lifetime in full solar cells, a clear advantage over IMVS." (p.6, conclusion)

**Internal evidence.** The algebra is sound (A-05): three fitted frequencies give three times without extra measurements. But tau_eff = w0/(wc1 wc2) assigns the zero to Rexc*Cg, the assumptions (no band offsets, uniform carriers) are stated as not strictly valid, and in the reviewer's solution of the paper's own three-layer model p is far below n. No transient, other electrical method or thickness series checks tau_eff. Narrower statement: IMPLS yields an effective device time constant within the Ravishankar circuit model.

**Literature.** Cited: [25]. Sources opened are in the citations table.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-7, P-11.

**Strongest reading.** The extraction holds only if the circuit model does, and no independent check is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5-6; S13; C-001
- **Would settle it:** An independent lifetime on the same devices at matched Voc, or recovery of a known lifetime from simulated full-stack spectra.
- **Summary:** The extraction holds only if the circuit model does, and no independent check is shown.

### D-06: OAI cell lifetime values

**Claim (verbatim).** "The effective recombination lifetime decreases from about 760 ns at 0.06 suns to about 370 ns at two suns with 470 ns at one sun." (p.6)

**Internal evidence.** Fig. 4d agrees within reading error. The slope gives delta of 1.26, and 1.2*470 = 564 ns as quoted.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-2.

**Strongest reading.** Matches Fig. 4d as model outputs; no uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Matches Fig. 4d as model outputs; no uncertainties.

### D-07: control lifetime flat

**Claim (verbatim).** "For the control device, τeff ≈ 190 ns" (p.6)

**Internal evidence.** One device; scatter about 25 %; no uncertainty. The value is a model output of the IMPLS fit; at one sun the IMVS poles of this cell do not match the IMPLS ones (S16a), which is judged under A-04 and D-05.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-2, P-9.

**Strongest reading.** Fig. S16b shows a roughly flat value of 150-240 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S16b
- **Summary:** Fig. S16b shows a roughly flat value of 150-240 ns.

### D-08: lifetime gain matches PL gain

**Claim (verbatim).** "The observed increase in τrec by a factor of 2.9 roughly matches the increased steady-state PL intensity" (p.6)

**Internal evidence.** 560/190 = 2.9 and sqrt(6.5) = 2.55. Fig. S5: the measured control gives 13.5 % (0.93 V) backward, outside the backward-scan statistics of Fig. S6 (about 16.2-17.3 %), while its forward value (16.8 %) fits: either the scan labels are swapped or the device is not representative. No absolute PL comparison of the two devices is shown.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-4, P-9.

**Strongest reading.** The arithmetic holds, but rests on one device each and the control J-V is unusual.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S5, S6
- **Would settle it:** Confirm scan labels and measure more than one device of each type.
- **Summary:** The arithmetic holds, but rests on one device each and the control J-V is unusual.

### D-09: lifetime cannot explain voltage gain

**Claim (verbatim).** "this increase in charge-carrier lifetime can explain neither the average VOC increase of 90 mV" (p.6)

**Internal evidence.** With n proportional to lifetime and QFLS = kT ln(n^2/ni^2), the gain is 55 mV at 300 K; from the PL ratio 6.5 it is 48 mV.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-8.

**Strongest reading.** 2kT ln 2.9 is 55 mV, below 90 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6
- **Summary:** 2kT ln 2.9 is 55 mV, below 90 mV.

### D-10: recombination via deep traps

**Claim (verbatim).** "this indicates that the recombination proceeds mostly via deep traps" (p.6)

**Internal evidence.** delta of 1.2 and nid of 1.7-1.9 are compatible with deep-trap recombination but do not exclude interfaces; the bilayer analysis finds second-order interface recombination, which the paper says it cannot yet reconcile.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-5.

**Strongest reading.** Interface recombination is not excluded, and the paper reports the conflict with the bilayers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6
- **Would settle it:** Intensity-dependent data on bulk-only and interface-modified devices.
- **Summary:** Interface recombination is not excluded, and the paper reports the conflict with the bilayers.

### D-11: comparison with thin films

**Claim (verbatim).** "compared to 500 ns (control) and 2 µs (OAI-treated) of the corresponding thin films at the same injection level" (p.6, conclusion)

**Internal evidence.** Film values match Fig. 1c times delta at one sun. Films and devices differ in carrier distribution at equal illumination. Narrower statement: at the same illumination.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-8.

**Strongest reading.** Same illumination is not shown to mean same carrier density or QFLS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1d
- **Would settle it:** Compare at matched QFLS.
- **Summary:** Same illumination is not shown to mean same carrier density or QFLS.

## Group D summary

- Verdicts: 3 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
