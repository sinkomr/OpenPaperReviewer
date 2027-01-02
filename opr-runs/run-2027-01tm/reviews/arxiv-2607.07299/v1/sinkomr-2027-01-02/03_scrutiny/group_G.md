# Group G: Current-induced switching

### G-01: Current switches R_xy, polarity set by H_x

**Claim (verbatim).** "Fig. 4b captures an apparent positive (negative) jump in the Rxy under a negative (positive) current larger than a critical threshold (Ic) with an assistant magnetic field μ0Hx = 30 mT along the x direction at 170 K. Opposite switching polarity can be observed when the direction of μ0Hx is reversed" (p.8, Fig. 4b,c)

**Internal evidence.** Loops invert with H_x and disappear at 0 mT, over thirteen fields. Heating alone would not give a polarity set by H_x.

**Literature.** This is the usual spin-orbit switching signature.

**Alternatives.** Thermal artefacts [C-017] do not explain field-odd polarity.

**Standard practice.** Device count and repeats are not given (6000-pulse series supports repeatability). (P-3, P-9)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** Fig. 4b,c shows hysteretic R_xy–J loops that invert with the field and vanish at zero field.

### G-02: SOT manipulates the Néel vector

**Claim (verbatim).** "delivers efficient spin-orbit torque for manipulating the epitaxial perpendicular Néel vector in CrSb" (Abstract)

**Internal evidence.** (1) Switched fraction: Fig. 4b gives ΔR_xy ≈ 0.67 Ω; Fig. 4c at most ≈ 0.8 Ω, falling to ≈ 0.32 Ω at ±150 mT and ≈ 0.4 Ω at ±10 mT. The remanent AHE difference at 170 K in Fig. 2f is ≈ 2.5 Ω. So about 27% (at most about a third) is switched. The paper gives no fraction (it says only that 4 nm devices reach "almost full switching", p.9, Fig. S36, unseen), and it does not say whether Figs. 2f and 4 are the same device (their coercivities differ; see G-09). (2) The readout is the same AHE whose origin is open (D-05). (3) The field-independence argument does not discriminate (G-06).

**Literature.** He et al. confirm Néel switching in Cr2O3 by switching an exchange-coupled Y3Fe5O12 layer and name distinguishability criteria [C-002]; Han et al. use field-independence plus AHE in a system where they argue the Hall signal comes from L [C-001].

**Reply from the paper.** Partial switching alone does not refute Néel switching (Han et al. report at most 41% in Mn5Si3 [C-001]). The paper also offers 4 nm devices (Fig. S36) and a model in which switching L costs less energy than switching m_i alone (p.10, Fig. S37). Neither observes L in the measured device.

**Alternatives.** Spin-orbit switching of a perpendicular ferromagnetic interfacial layer with large anisotropy; domain-wall motion in part of the area; thermally assisted switching of either (Fig. S34 unseen).

**Standard practice.** A direct image or spectroscopy of L before and after pulses, and reporting of the switched fraction (P-10, P-11). (P-10, P-11, P-12)

**Strongest reading.** A current reversibly switches part of the perpendicular, hysteretic Hall state of PtTe2/CrSb, with polarity set by an in-plane field. That is a statement about the Hall state, not about L.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 4b–e; C-001; C-002
- **Would settle it:** XMLD-PEEM or NV magnetometry of the device across switching pulses.
- **Summary:** The switched signal is about a quarter to a third of the AHE, and nothing measured distinguishes Néel reversal from switching an interfacial moment.

### G-03: Heating does not dominate

**Check.** The field-odd polarity shows spin torque takes part; how much Joule heating assists (10 ms pulses at ≈1.4e7 A/cm^2) depends on Fig. S34.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.8, Fig. 4c
- **Would settle it:** Fig. S34.
- **Summary:** The temperature estimate is only in the supplement.

### G-04: J_c independent of H_x

**Claim (verbatim).** "With increasing the in-plane magnetic field μ0Hx, the critical switching current Ic remains almost constant (Figs. 4c and d)" (p.9)

**Internal evidence.** Fig. 4c edges near ±1.4e7 A/cm^2 at every field from 10 to 150 mT; Fig. 4d constant. The switched amplitude, by contrast, varies by a factor of about 2.5 with field, which the text does not mention.

**Literature.** None.

**Alternatives.** Not applicable to the observation.

**Standard practice.** Definition of J_c should be stated. (P-2, P-12)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Summary:** Loop edges in Fig. 4c sit at the same current for all nonzero fields.

### G-05: Field-independence shows Néel switching

**Claim (verbatim).** "These observations indicate switching of the altermagnetic order instead of only the interfacial moments, which is consistent with previous studies on antiferromagnets, such as Mn5Si3 (ref. 22), Cr2O3 (ref. 5) and Mn3Sn (refs. 4,10)" (p.9)

**Internal evidence.** The text argues that Zeeman energy is negligible against anisotropy "due to negligible magnetization". In the macrospin threshold for a perpendicular ferromagnet, J ∝ (H_K,eff/2 − H_x/√2) [C-014]; between H_x = 10 and 150 mT the relative change is about 0.2 T/H_K (speculative scale: 20% for H_K = 1 T, 5% for 4 T, 1% for 20 T). Without H_K, constancy cannot separate the cases. Domain-nucleation switching follows other laws.

**Literature.** Lee et al. [C-014]; Han et al. [C-001] use the same argument for Mn5Si3, and add that no switching occurs at 0.8 T.

**Alternatives.** A hard interfacial ferromagnet.

**Standard practice.** Measure H_K and extend H_x. (P-12)

**Strongest reading.** J_c does not fall measurably up to 150 mT.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9, Fig. 4d; C-014
- **Would settle it:** Measured H_K and J_c to several tesla.
- **Summary:** A ferromagnet with anisotropy field far above 150 mT also has a nearly field-independent threshold, and no anisotropy field is given.

### G-06: Holds to other T and 4 nm

**Check.** Not visible. The wording implies partial switching in the 8 nm devices of the main text, which is not quantified there.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.9
- **Would settle it:** Figs. S35, S36.
- **Summary:** Both are only in the supplement; note the implication that 8 nm devices do not switch fully.

### G-07: J_c linear in H_c

**Claim (verbatim).** "As the temperature decreases, Ic linearly depends on μ0Hc as shown in Fig. 4e, which is consistent with previous studies on Cr2O3 (ref. 5)" (p.9)

**Internal evidence.** Linear with an intercept of about 1e7 A/cm^2, so not proportional. The 50 K J_c reads ≈ 3.75e7 in the main panel and ≈ 3.4e7 in the inset; this 10% mismatch does not change linearity.

**Literature.** He et al. report J_c increasing commensurately with H_c on cooling [C-002].

**Alternatives.** Anisotropy controls both for ferro- and antiferromagnets, so the trend does not discriminate.

**Standard practice.** Fit with uncertainties. (P-8)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-002
- **Summary:** The inset shows a linear relation with a large offset; He et al. report J_c rising with H_c.

### G-08: Figure of merit 11.8

**Claim (verbatim).** "We calculate μ0Hc/Jc as a figure of merit to evaluate the SOT efficiency. It is found that μ0Hc/Jc is 11.8 mT cm2 MA-1, much larger than traditional ferromagnetic systems of ~ 1 mT cm2 MA-1 (refs. 1,2), indicating a higher efficiency in our heterostructure" (p.9)

**Internal evidence.** From Fig. 4e (H_c in mT, J_c in MA/cm^2): 50 K 290/37.5 = 7.7 (8.5 with the inset value); 100 K 176/23 = 7.7; 150 K 98/16.5 = 5.9; 170 K 68/14.2 = 4.8; 200 K 33/12 = 2.8; 220 K 13/10 = 1.3. The inset slope inverted, (290 − 13) mT/(34 − 10) MA/cm^2 ≈ 11.5, reproduces 11.8. A slope is not the ratio used for the comparison, and it discards the 1e7 A/cm^2 offset current. The ratio still exceeds the ~1 of the comparison at 50–200 K (2.8–7.7), so that ordering survives in weaker form.

**Literature.** Han et al. define the figure of merit as the ratio and obtain about 5 for Mn5Si3 against about 1 for Pt/Co/AlOx [C-001].

**Alternatives.** None; this is arithmetic on the paper's data.

**Standard practice.** Use the ratio at a stated temperature, or a measured torque efficiency. (P-2, P-8)

**Strongest reading.** μ0Hc/Jc of about 5 at 170 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e; C-001
- **Would settle it:** A table of H_c and J_c per temperature.
- **Summary:** 11.8 is the inverse slope of the inset line; the stated ratio μ0Hc/Jc is 1.3–8 and about 5 at 170 K.

### G-09: μ0Hc(T) values

**Claim (verbatim).** "Temperature dependence of μ0Hc and Ic." (Fig. 4e caption)

**Internal evidence.** Fig. 4e (170 K): 68 ± 3 mT. Fig. 2f (170 K loop crosses zero at ±0.18 ± 0.02 T). A factor of about 2.7. No device identity, sweep rate or current is given that would explain it. The decreasing trend with T is not in question.

**Literature.** None.

**Alternatives.** A different device or heating from a larger read current.

**Standard practice.** State the device per figure (P-9). (P-8)

**Strongest reading.** H_c and J_c fall with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2f, 4e
- **Would settle it:** Identify the devices, or show both measurements on one.
- **Summary:** Fig. 4e gives 68 mT at 170 K, while the 170 K loop in Fig. 2f has about 180 mT.

### G-10: 6000-pulse endurance

**Check.** Fig. 4h shows two stable normalized levels over 6000 pulses at 170 K. The narrower statement "the switched Hall state cycles without visible degradation" is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h
- **Would settle it:** Absolute R_xy values and many more cycles.
- **Summary:** The Hall signal is stable over 6000 pulses; that it is the Néel vector is the open point of G-02, and 6000 cycles is a small endurance test.

### G-11: Efficient spin-orbit torque

**Claim (verbatim).** "delivers efficient spin-orbit torque" (Abstract)

**Internal evidence.** J_c ≈ 1.4e7 A/cm^2 at 170 K, under uniform-current assumption, with partial switching. No second-harmonic, ST-FMR or loop-shift measurement. The efficiency argument rests on G-08.

**Literature.** Ratio comparisons in [C-001].

**Alternatives.** Thermal assistance lowers J_c.

**Standard practice.** Quantify the damping-like torque. (P-2, P-12)

**Strongest reading.** Spin-orbit switching at current densities of order 10^7 A/cm^2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,e; G-08
- **Would settle it:** Harmonic Hall measurement of the torque.
- **Summary:** Switching at about 1.4e7 A/cm^2 is shown; no torque efficiency is measured and the figure of merit used is wrong.

## Group G summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: G-02
- Registry changes made in this phase: none
