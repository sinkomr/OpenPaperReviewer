# Group B: Harmonic Hall spin-orbit torque

### B-01: Magnetization saturated in plane

**Check.** The first-harmonic traces at the two fields shown coincide, with amplitudes near 0.078 and 0.096 Ω as quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d
- **Summary:** Traces at 0.2 and 0.8 T overlap; other fields are not shown.

### B-02: Second harmonic well fitted by Eq. (2)

**Check.** Fits at 0.2 T and both IrO2-T fits are good. At 0.8 T the IrO2-B data read about −0.07 mΩ at 0° and −0.17 mΩ at 360° against −0.10 mΩ fitted: the trace is not periodic, which suggests drift or a term outside Eq. (2). The points in Fig. 2e still lie close to a line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Show all field traces with residuals, and the source of the term that is not periodic in φ.
- **Summary:** The IrO2-B trace at 0.8 T misses the fit by up to about 0.07 mΩ, comparable to the fitted 0.1 mΩ amplitude.

### B-03: BDL/J for IrO2-B

**Claim (verbatim).** "we determined BDL/J = 0.78 ± 0.01 mT/(1011 Am−2)." (p. 7)

**Internal evidence.** The Fig. 2e slope, about 0.398 mΩ T, divided by RAHE = 5.21 Ω gives BDL = 0.076 mT. With the quoted ratio this implies J = 9.8×10⁹ A/m² in IrO2, or 65 % of the 1.5 mA in a 10 µm × 10 nm cross-section.

**Literature.** Ref. 29 uses ρ = 350 µΩ cm for amorphous IrO2 and assumes 165 µΩ cm for CoFeB [C-003]. Those give an IrO2 fraction near 54 % (calculation), and a measured R that they do not reproduce (predicted about 570 Ω, measured 991 Ω).

**Alternatives.** Different layer resistivities change J, and BDL/J in inverse proportion. Peak versus rms conventions cannot be checked from the text.

**Standard practice.** Resistivities and current fraction stated (P-9); an uncertainty that includes them (P-2). Both needed to support a 1 % error bar.

**Strongest reading.** BDL/J is about 0.8 mT per 10¹¹ A/m², with an uncertainty of order ±20 % from current partition (estimate).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 7; C-003
- **Would settle it:** Report ρ of IrO2 and CoFeB, the current fraction, and repeat devices.
- **Summary:** The slope reproduces, but J depends on unreported resistivities, so ± 0.01 is not the full uncertainty.

### B-04: SOT efficiency of IrO2-B about 0.08

**Claim (verbatim).** "Harmonic Hall measurements yield a SOT efficiency of ~0.08 for the IrO2 bottom sample (IrO2-B)" (Abstract; p. 8)

**Internal evidence.** Eq. (4) with Ms = 814 kA/m, t = 4 nm and BDL/J = 0.78 gives ξDL = 0.077.

**Literature.** Ref. 26 deduces a spin Hall angle of 0.093 for IrO2 on Ni81Fe19 [C-001]; ref. 29 reports 0.089 for CoFeB(3)/amorphous IrO2 under a TiOx cap and a control with no torque from TiOx [C-003].

**Alternatives.** A torque from the CoFeB/TiOx top interface would add to the value; the ref. 29 control argues it is small for a cap. Thermal terms are removed by the 1/(Bext + Bk) intercept.

**Standard practice.** A control without IrO2 in this study (P-3) would be normal; the earlier one is a reasonable substitute. It is optional for the approximate value.

**Strongest reading.** A net damping-like efficiency of about 0.08, approximately as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Eq. (4); C-001; C-003
- **Summary:** The arithmetic reproduces 0.077-0.078 and matches the authors' earlier IrO2 values.

### B-05: Efficiency uncertainty of 0.001

**Check.** ξDL is proportional to Ms·t/J. A 0.2 nm thickness error alone is 5 % (0.004), four times the quoted uncertainty. The central value stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7-8, Eq. (4)
- **Would settle it:** An error budget including Ms, t, J and device-to-device spread.
- **Summary:** ± 0.001 is a fit error; Ms, thickness, current partition and RAHE are not propagated.

### B-06: Damping-like larger than field-like

**Check.** Only RDL+∇T is plotted, and R∇T includes a thermal term much larger than the torque term in IrO2-T, so the comparison cannot be made from the figures.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** A plot of RFL+Oe vs 1/Bext and BFL/J values.
- **Summary:** No field-like values or fits are reported.

### B-07: Same sign of BDL/J in both orders

**Check.** The IrO2-T slope is small (about 0.06 mΩ T on an offset of −0.94 mΩ) but visible above the scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** Both slopes in Fig. 2e are positive; BDL/J = 0.31 ± 0.02 for IrO2-T.

### B-08: Suppressed spin injection in IrO2-T

**Claim (verbatim).** "the results for the IrO2 top sample (IrO2-T) suggest strong suppression of spin injection from IrO2" (Abstract; p. 8, p. 11)

**Internal evidence.** The measured +0.31 is the sum X + S_T, where S_T is the IrO2 spin Hall term (negative) and X an unidentified source. So |S_T| = X − 0.31. Because Ms differs, compare efficiencies (Eq. (4), t = 4 nm): the net value is 0.022 in IrO2-T and 0.077 in IrO2-B. Full transmission equal to IrO2-B would need a second source of about 0.099; strong suppression needs one near 0.022. It is not measured. The paper itself says the IrO2 efficiency cannot be determined for IrO2-T (p. 8).

**Literature.** Reported torques from Ti/CoFeB interfaces range from none [C-007] to an effective angle of −0.014 [C-006]; neither is for oxidized Ti or for this geometry, so they suggest X is small but do not fix it.

**Alternatives.** A large X (CoFeB self-torque with oxidized surface, TiOx underlayer interface) that hides a largely transmitted IrO2 torque. Nothing measured here excludes it; its required size, about 1.3 times the whole IrO2-B efficiency, makes it the less likely reading.

**Standard practice.** A source-free reference (P-3) is the normal way to separate X. The claim needs it.

**Strongest reading.** The IrO2 bulk spin Hall effect does not dominate the net damping-like torque in IrO2-T; reduced injection is likely if the second source is small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 8; C-006; C-007
- **Would settle it:** A TiOx/CoFeB/TiOx-type control grown as IrO2-T but without IrO2 (with the same Ar-O2 exposure), or an IrO2 thickness series in the T order.
- **Summary:** The net torque shows that IrO2 does not dominate it; how much IrO2 spin is blocked depends on an unmeasured second source.

### B-09: Extra torque from CoFeB/TiOx interface

**Claim (verbatim).** "The positive BDL/J observed in IrO2-T may arise from an additional SOT contribution at the CoFeB/TiOx interface, possibly due to the interfacial Rashba–Edelstein effect [43,44]." (p. 8)

**Internal evidence.** Offered with 'may' and 'possibly'. The same kind of interface, mirrored, is present in IrO2-B (TiOx cap), where the paper does not consider it.

**Literature.** Ref. 43 (abstract) concerns spin currents from FM/Ti/CoFeB interfaces through spin-orbit filtering and precession [C-008]. Ref. 44 was not opened. Zhu and Buhrman find no significant damping-like torque from Ti/FeCoB interfaces, Rashba-Edelstein-like effect included [C-007]; others report a small one [C-006]. Ref. 29 found no torque from a TiOx cap [C-003].

**Alternatives.** CoFeB self-torque from its two unlike surfaces; an oxidation-gradient effect; current-induced thermal terms with field dependence.

**Standard practice.** An IrO2-free control (P-3).

**Strongest reading.** Some source other than IrO2 bulk spin Hall effect contributes; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-007; C-008; C-003
- **Would settle it:** The control described under B-08.
- **Summary:** No measurement isolates this source; the cited Ti work concerns other mechanisms and metallic Ti.

### B-10: IrO2 efficiency undeterminable in IrO2-T

**Check.** The data give one slope for two possible contributions of unknown size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8
- **Summary:** Correct: one net number cannot fix two contributions.

### B-11: IrO2-B comparable to IrO2-Ni81Fe19

**Check.** Ref. 27 gives 0.076 to 0.100 for all four of its samples, Pt controls included, and says the IrO2-bottom value is about 22 % above the IrO2-top one, which is about 0.093; its Fig. 5a shows about 0.095 [C-002]. The 0.10 is nearer its Pt-bottom sample. The "24% smaller" on p. 10 uses the same 0.10; from the source it is about 18-20 %. The preprint was read, not the published version.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, p. 10; C-002
- **Would settle it:** Quote the IrO2-bottom value of ref. 27 and recompute the percentage on p. 10.
- **Summary:** 0.078 is comparable to ref. 27, but its preprint shows about 0.093-0.095 for IrO2-bottom, not 0.10.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-08, B-09
- Registry changes made in this phase: none
