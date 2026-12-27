# Group E: Figure of merit, benchmarks and significance

### E-01: Short-device figure of merit

**Claim (verbatim).** "exhibited an RON sp of 8.2 mΩ∙cm2, a breakdown voltage of 545 V, and a PFOM of 35 MW/cm2" (Sec. III, p.3 (LGD = 3 µm))

**Internal evidence.** 149 Ω·mm × 5.5 µm = 8.2 mΩ·cm2; 545^2/8.2e-3 = 36 MW/cm2. Adding 2LT ≈ 1.2 µm (LT = Rc/Rsh = 9.94/16600 mm = 0.6 µm) gives 10.0 mΩ·cm2 and about 30 MW/cm2.

**Literature.** [C-004] normalises to LSD + 2LT.

**Alternatives.** None.

**Standard practice.** P-18, P-19. (Checklist P-13, P-18.)

**Strongest reading.** About 30–36 MW/cm2 depending on the area definition, using differential RON.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-004
- **Would settle it:** State area and RON definitions.
- **Summary:** Arithmetic holds; transfer length is left out of the area.

### E-02: Area normalisation

**Claim (verbatim).** "The specific on-resistance (RON sp) was obtained by normalizing the measured RON with respect to LSD." (Sec. III, p.2–3)

**Internal evidence.** With 2LT ≈ 1.2 µm, Ron,sp rises by 22% at LSD = 5.5 µm and 4% at LSD = 31.5 µm.

**Literature.** [C-004] includes 2LT.

**Alternatives.** None.

**Standard practice.** Active area LSD + 2LT. (Checklist P-18.)

**Strongest reading.** A usable definition that is optimistic by 4–22%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-004
- **Would settle it:** Report both definitions.
- **Summary:** Done as stated, but omitting contact transfer length flatters short devices.

### E-03: 222 MW/cm2 figure of merit

**Claim (verbatim).** "a power figure of merit of 222 MW/cm2 was achieved" (Abstract, fourth sentence)

**Internal evidence.** 6.6 kV^2 / 196 mΩ·cm2 = 222 MW/cm2. 196 mΩ·cm2 over LSD = 31.5 µm implies RON ≈ 622 Ω·mm; no output curve or RON value for this device is shown. The stated fit (71.6 Ω·mm + 17.4 kΩ/sq × 31.5 µm = 620 Ω·mm) agrees. Sec. III says the fit was made to measured RON and that RON,sp comes from measured RON, so a measured value is taken as given; what is missing is the curve and the definition. Including 2LT lowers PFOM to about 213. The short device shows a knee (C-02), so a low-bias value could be lower still.

**Literature.** Differential RON,sp benchmarking is used elsewhere [C-004].

**Alternatives.** A differential RON above a knee, as for the short device, against V/I at low bias.

**Standard practice.** Output curve of the device whose PFOM is headlined. (Checklist P-2, P-10, P-18, P-19.)

**Strongest reading.** A DC, differential-type estimate of roughly 210–220 MW/cm2, pending the 28 µm on-state data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Figs. 3a, 5b
- **Would settle it:** Show the 28 µm device output curve and its RON extraction.
- **Summary:** Arithmetic holds, but the 28 µm on-state data behind it are not shown.

### E-04: Highest MODFET figure of merit

**Claim (verbatim).** "a PFOM of 222 MW/cm2 which is the highest reported for β-(AlxGa1-x)2O3/β-Ga2O3 MODFETs" (Sec. III, p.3)

**Internal evidence.** Open circles (MODFETs) in Fig. 5b at (839 V, 1.72 mΩ·cm2) and (660 V, 1.10) give 409 and 395 MW/cm2; both lie on the better side of the dashed 222 MW/cm2 line. Headline is set to no: the abstract gives the value without this record claim.

**Literature.** [35] reports 408 MW/cm2 for an (AlGa)2O3/Ga2O3 double-heterojunction FET [C-001]. [19] reports 376 MW/cm2 for a device its abstract describes as β-Ga2O3 [C-003].

**Alternatives.** The intended scope may be multi-kV MODFETs; the sentence does not say so.

**Standard practice.** A record claim should agree with its own benchmark. (Checklist P-22.)

**Strongest reading.** 222 MW/cm2 exceeds the other MODFET point above 1 kV in the plot ([34], about 16 MW/cm2).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-001
- **Would settle it:** Restrict the sentence to a voltage class, or withdraw it.
- **Summary:** The paper's own benchmark and [35] show higher MODFET values, about 400 MW/cm2.

### E-05: Highest MODFET breakdown voltage

**Claim (verbatim).** "the demonstrated breakdown voltage represents the highest reported value for a β-(AlxGa1-x)2O3/β-Ga2O3 MODFET" (Abstract, fifth sentence)

**Internal evidence.** Fig. 5b shows no MODFET above 1.37 kV.

**Literature.** [34]: 1.37 kV [C-002]. Web searches in this run found no higher MODFET value; this is not exhaustive.

**Alternatives.** Unfound recent work.

**Standard practice.** "To the best of the authors' knowledge" is stated.

**Strongest reading.** Highest known to this review.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 5b
- **Summary:** Best prior value found is 1.37 kV; the search was limited.

### E-06: Among the highest lateral Ga2O3 values

**Claim (verbatim).** "ranks among the highest for lateral β-Ga2O3 transistors" (Sec. I, p.1)

**Internal evidence.** In Fig. 5b only the 10 kV point lies to the right.

**Literature.** [7]: >10 kV [C-006]. Other >6.6 kV lateral reports exist but do not remove "among the highest".

**Alternatives.** None.

**Standard practice.** Ranking with stated scope.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; paper: Fig. 5b
- **Summary:** 6.6 kV is high for lateral devices, below the 10 kV report.

### E-07: Prior uniformly doped records

**Check.** Abstracts match.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Summary:** [7] reports >10 kV and [8] 0.95 GW/cm2.

### E-08: Limits of uniformly doped channels

**Claim (verbatim).** "lightly doped channels are required to achieve high mobility, which in-turn requires thick channels (> 300 nm) for reasonable channel conductivity, hence large gate lengths (> 3 microns)" (Sec. I, p.1)

**Internal evidence.** The paper gives no calculation for the thresholds.

**Literature.** [7] reaches >10 kV with 50 and 160 nm channels doped 1.5e18 cm^-3 [C-006]. References [4], [9]–[13] were not read.

**Alternatives.** Superjunction or fin gates relax the trade-off.

**Standard practice.** A stated estimate with assumptions. (Checklist P-9.)

**Strongest reading.** Mobility, conductivity and gate control trade off in bulk-doped channels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Sec. II, Fig. 3
- **Would settle it:** An electrostatic-length estimate with its assumptions.
- **Summary:** A real trade-off, but the >300 nm and >3 µm limits are not general.

### E-09: Field largely unexplored

**Check.** [34] is the highest-voltage example in the benchmark [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Few kV-class MODFET reports were found.

### E-10: Benchmark against prior devices

**Claim (verbatim).** "Fig. 5 (b) benchmarks the devices with previously reported β-Ga2O3 power transistors in terms of PFOM." (Sec. III, p.3)

**Internal evidence.** [8] (0.95 GW/cm2) is not plotted. Ron,sp definitions of the plotted works are not stated. A device without heterojunction, [19], appears to carry the MODFET marker.

**Literature.** [15] (arXiv version) pairs 4.4 kV with 148 mΩ·cm2, while the plotted point is near (4.4 kV, 219) [C-004]; the published version was not opened. [8] reports 0.95 GW/cm2 [C-007].

**Alternatives.** Published values differ from the preprint.

**Standard practice.** Uniform definitions, best reports included. (Checklist P-22.)

**Strongest reading.** A partial survey that places these devices among mid-range lateral β-Ga2O3 FETs by PFOM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-004; C-007
- **Would settle it:** Table of benchmark values with definitions.
- **Summary:** The plot mixes definitions and omits the 0.95 GW/cm2 report cited in the introduction.

### E-11: Promise of modulation doping

**Claim (verbatim).** "highlights the potential of modulation-doped β-Ga2O3 heterostructures for nextgeneration multi-kV power devices" (Abstract, fifth sentence)

**Internal evidence.** Headline is set to no: an outlook sentence. Sheet resistance is 14.8–17 kΩ/sq with µ = 132 cm2/Vs, and several uniformly doped devices in Fig. 5b have higher PFOM. No comparison device isolates modulation doping.

**Literature.** None needed.

**Alternatives.** The blocking voltage may come from long LGD and passivation and not from the channel type.

**Standard practice.** A uniformly doped control processed alike (optional for a demonstration). (Checklist P-6.)

**Strongest reading.** MODFETs can be made to block several kV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5b
- **Would settle it:** A like-for-like control device.
- **Summary:** Multi-kV blocking is shown; an advantage over uniformly doped channels is not.

## Group E summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
