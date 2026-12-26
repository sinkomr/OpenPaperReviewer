# Phase 3: Group A, Devices and the Al-based junction

### A-01: Matched reference junctions

**Claim (verbatim).** "Reference SIsS junctions were fabricated on the same wafer by excluding the ferromagnetic-layer deposition step." (Sec. II)

**Internal evidence.** For Al the reference and Sample A have identical Table I entries (13 µm², RN·A 23 kΩµm²). For Nb a single reference is listed: 13 µm², jc 160 A/cm², RN·A 1.0 kΩµm², against Sample B 100 µm², 30, 3.6 and Sample C 3 µm², 3.5, 1.3. B and C have different interlayers, so at least two wafers exist and one reference cannot share a wafer with both. A barrier RN·A differing 3.6 times is not what removing a 3 nm metal layer would do: the added resistance would be 2.6 kΩµm².

**Literature.** No outside source needed.

**Alternatives.** Different trilayers or oxidations for the Nb reference and for B; nothing in the paper excludes this.

**Standard practice.** A matched control has the same barrier and similar area (P-13). (Checklist: P-4, P-13.)

**Strongest reading.** The Al comparison is matched. The Nb reference is a benchmark from a junction with a different RN·A, not a same-wafer control for Sample B as far as Table I shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Sec. II
- **Would settle it:** State the wafer of each junction and show an SIsS junction from the wafers of B and C.
- **Summary:** Nb reference RN·A and area differ strongly from B.

### A-02: Al SIsFS coincides with reference

**Claim (verbatim).** "In particular, the temperature dependences of the characteristic voltage Ic RN [Fig. 1(b)], the superconducting gap voltage 2∆/e [Fig. 1(c)], and the retrapping-to-critical-current ratio Ir /Ic [Fig. 1(d)] coincide with those measured in the reference SIsS device." (Sec. III)

**Internal evidence.** 2Δ/e overlaps. IcRN read from Fig. 1b is 5-20 % higher in SIsFS below 0.8 K (0.067 vs 0.055 mV at 0.7 K, ±0.002), and Ir/Ic at 1.0 K is 0.73 vs 0.59. No uncertainties or repeat junctions are given for either.

**Literature.** [39] reports Al SIsFS and SIS junctions that are quantitatively consistent [C-002].

**Alternatives.** Junction-to-junction spread, which is not reported.

**Standard practice.** Spread over several junctions (P-9). (Checklist: P-2, P-10.)

**Strongest reading.** Gap voltage coincides; IcRN and Ir/Ic agree to within about 20 %, with no evidence of a ferromagnet-induced suppression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,d; C-002
- **Would settle it:** IcRN and Ir/Ic with error bars from several junction pairs.
- **Summary:** Gap coincides; IcRN and Ir/Ic differ by up to about 20 %.

### A-03: Al devices are SIS-like

**Claim (verbatim).** "While for Al-based devices an SIS-like transport regime is observed" (Abstract)

**Internal evidence.** Sample A matches its same-wafer reference in RN·A, jc, gap voltage and, to about 20 %, in IcRN(T).

**Literature.** [34] and [39] report the same for this group's Al SIsFS junctions, attributing it to a native AlOx at Al/Py [C-001] [C-002].

**Alternatives.** A magnetically dead Py layer would give the same transport; the claim is about transport only, and [56] reports a hysteretic field pattern [C-012].

**Standard practice.** Adequate for a transport statement. (Checklist: P-4.)

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Table I; C-001; C-002
- **Summary:** Al SIsFS transport matches its reference.

### A-04: Ambegaokar-Baratoff dependence

**Claim (verbatim).** "Eq. (8) reduces to the Ambegaokar–Baratoff dependence observed experimentally, with no measurable signature of the ferromagnetic layer [Fig. 1(b)]." (Sec. IV)

**Internal evidence.** With 2Δ/e = 0.39 mV the Ambegaokar-Baratoff value at T=0 is πΔ/2e = 0.31 mV; the measured 0.07 mV is about 23 % of it. The dashed curve is a fit with free amplitude. EJ/kB = ħIc/2ekB is 0.9 K at 10 mK and about 0.4 K at 1 K (Ic = 18 nA), so EJ/kBT < 1 near 1 K.

**Literature.** Thermal fluctuations lower the measured critical current of small junctions [C-011]; [39] reports phase diffusion in Al SIsFS junctions [C-002].

**Alternatives.** Fluctuation- and noise-limited switching current explains both the low value and the shape.

**Standard practice.** EJ compared with kBT (P-12). (Checklist: P-7, P-12.)

**Strongest reading.** The measured switching IcRN follows a rescaled Ambegaokar-Baratoff-like shape, the same as the reference, at about a quarter of the theoretical amplitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b-c; C-011
- **Would settle it:** Switching-distribution analysis giving the fluctuation-free Ic.
- **Summary:** Shape only; amplitude is four times below Ambegaokar-Baratoff.

### A-05: Gap enhancement as a cause

**Claim (verbatim).** "consistent with the combined effect of the thickness-enhanced superconducting gap of the thin Al interlayer and weak effective coupling" (Sec. V)

**Internal evidence.** No computation or measurement shows that the gap enhancement contributes. It is present in the reference too.

**Literature.** With Δ(d) = 180 µeV + a/d and a = 600 µeV·nm [C-007], 30 nm Al has 200 µeV against 182-183 µeV for the thick films, about 10 %. That is small against a Py exchange energy near 200 meV [C-010]. [34] attributes the decoupling to the AlOx layer alone [C-001].

**Alternatives.** Interface decoupling alone accounts for the result.

**Standard practice.** A thickness series or a transparent Al/Py interface. (Checklist: P-5.)

**Strongest reading.** The thin Al film probably has a slightly larger gap; nothing shows this protects it from Py.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-007; C-010
- **Would settle it:** An Al SIsFS junction without the interfacial oxide, or an Al thickness series.
- **Summary:** A 10 % gap increase is not shown to matter; the paper hedges it as one possible mechanism.

### A-06: Weak coupling through interfacial AlOx

**Claim (verbatim).** "Second, a native or processing-induced AlOx layer at the Al/Py interface [60, 61] may transmit exchange correlations only weakly." (Sec. III)

**Internal evidence.** Asserted, hedged with 'may'. No interface characterization is shown.

**Literature.** [61] states that a 0.3 nm native Al2O3 layer on Al eliminates exchange coupling to EuS [C-009], which shows that such an oxide can block exchange, for a magnetic insulator rather than Py. [34] argues for this decoupling at Al/Py in the same junction family [C-001]. The abstract of [60] reports enhanced splitting from EuS in direct contact and does not address an oxide [C-008].

**Alternatives.** A dead Py layer or poor interface from other causes.

**Standard practice.** Cross-section microscopy or interface resistance. (Checklist: P-5.)

**Strongest reading.** A possibility statement, supported by [61] for an Al oxide and by the group's earlier Al/Py data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-001; C-009
- **Would settle it:** Cross-sectional TEM/EELS of the Al/Py interface.
- **Summary:** Hedged mechanism; [61] shows a native Al oxide blocking exchange, [34] argues it for Al/Py.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-05
- Registry changes made in this phase: none
