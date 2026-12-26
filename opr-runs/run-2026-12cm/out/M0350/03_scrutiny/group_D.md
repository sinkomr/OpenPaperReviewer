# Group D: Work function

### D-01: FERS analysis gives Φs as intercept

**Claim (verbatim).** "Thus, a linear fit of Vn versus n − 1/4 2/3 yields Φs as the intercept, enabling to map the local work-function [71, 72, 73, 45]." (§2.4, p. 5)

**Internal evidence.** Eq. 1 holds for a fixed field F. The Fig. 5 caption says "The feedback was opened at V = 2000 mV, I = 200 pA". If the sweep to 8 V was at constant height, F rises with bias and the slope differs for each n, so the intercept is biased. A rough estimate by this review (F proportional to V + Φtip − Φs, Φtip = 4.5 to 5.5 eV, matched to the valley n = 1 and 3 peaks read from Fig. 5b) gives Φs about 0.3–0.4 eV above the constant-field fit; the constant-field form fits the three peaks somewhat better, so the caption may instead misdescribe the acquisition.

**Literature.** Comparable work records FERs with the feedback closed at constant current [C-003, C-002].

**Alternatives.** Closed-loop acquisition with a wrong caption.

**Standard practice.** Constant-current z(V) with the FER, and z(V) shown (P-13).

**Strongest reading.** The method is standard if the feedback was closed. As described, its condition is not met. The same estimate indicates that a 0.1 nm height difference at constant height would shift the valley intercept upward by only about 0.015 eV, opposite to the observed contrast, so the modulation is not at risk.

**Authors' best reply.** The caption wording is loose and the sweep was closed-loop; sharp resonances up to 8 V (Fig. 5b) make that likely. Either way the abstract and §3 use only the lateral variation, and §2.4 (p. 6) calls its size a lower bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 5 caption; C-003
- **Would settle it:** A statement of the feedback state during the sweep, with z(V); if open, a refit with a bias-dependent field or new closed-loop data.
- **Summary:** The caption's feedback statement conflicts with the constant-field formula; absolute values need clarification, the lateral contrast stands.

### D-02: average 4689(11) meV

**Claim (verbatim).** "Including peaks n = 1 − 3 in Equation 1 yields an average work function of Φavg = 4689(11) meV for h-BN/Pt(110)." (§2.4, p. 5)

**Internal evidence.** The 30 values digitized from Fig. 5c have mean 4681 meV, standard deviation 54 meV and standard error 10 meV. §4 says the stated uncertainties are standard deviations; 11 meV matches a standard error instead. The region assignment is not stated: taking the 10–15 lowest or highest points gives standard deviations of about 18–29 meV, compatible with the quoted 20 meV (valley) but above the 14 meV (hill).

**Literature.** Not applicable.

**Alternatives.** The average may include spectra not plotted, which would not reconcile the text "line spectra shown in Figure 5c" (§4).

**Standard practice.** State the estimator and N (P-2, P-11).

**Strongest reading.** Mean near 4.68–4.69 eV with a fit-and-analysis-dependent absolute value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c, §4
- **Would settle it:** The tabulated Φs values, the region assignment and the estimator.
- **Summary:** The quoted uncertainty is not the standard deviation the methods describe.

### D-03: agreement with PES

**Claim (verbatim).** "This value is in excellent agreement with Φavg = 4720 meV for h-BN/Pt(110) obtained by PES [39]." (§2.4, p. 5)

**Internal evidence.** The numbers differ by 31 meV. The absolute FERS value depends on the field condition (D-01) and image potential, so the closeness does not calibrate it.

**Literature.** Ref. 39 not opened; the PES value is unchecked.

**Alternatives.** Fortuitous agreement.

**Standard practice.** An error budget for absolute FERS values (P-3).

**Strongest reading.** The two numbers are close.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.4
- **Would settle it:** D-01 resolved, and a systematic uncertainty on the FERS value.
- **Summary:** Numerically close, but the FERS systematic error is unquantified.

### D-04: spatially modulated work function

**Check.** Fig. 5c shows Φs following the moiré over two periods, lower at valleys, with a difference of about 0.10 eV when recomputed from digitized points (reported 110(25) meV). The paper states reproduction with other tips. The absolute values carry the caveat of D-01, which does not reverse the contrast.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A moiré-periodic modulation of about 0.1 eV is visible and recomputes.

### D-05: 1.3 eV reduction against clean Pt

**Claim (verbatim).** "Compared to clean Pt(110), the work function is reduced by ∆Φavg ≈ 1300 meV on h-BN/Pt(110)." (§2.4, p. 5)

**Internal evidence.** In Fig. S5, not available. The paper calls the value qualitative.

**Literature.** It differs from the cited PES value of 760 meV.

**Alternatives.** Image-potential shift of the first resonance, as the paper says.

**Standard practice.** Higher-order peaks on both surfaces.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.4
- **Would settle it:** Fig. S5.
- **Summary:** Evidence is in unsupplied Fig. S5; the paper itself flags it as qualitative.

### D-06: Cu(111) modulations of 50 and 300 meV

**Claim (verbatim).** "the weakly corrugated monolayer on Cu(111) (dcorr = 0.06 nm) shows local work function modulations between ∆Φmod ≈ 50 meV [32] and ∆Φmod ≈ 300 meV [32, 28, 34]" (§2.4, p. 5)

**Internal evidence.** Imported values.

**Literature.** Ref. 32 [C-003] reports 148 ± 17 meV from FER and 86 ± 16 meV from KPFM, and a 0.6 Å corrugation. The article text read contains neither 50 meV nor 300 meV for the work function. Refs. 28 and 34 were not opened.

**Alternatives.** The endpoints may come from refs. 28 or 34, or from earlier work; both values of ref. 32 lie inside the quoted range.

**Standard practice.** Quote each source's values.

**Strongest reading.** Cu(111) shows modulations of order 0.1 eV (86–148 meV in ref. 32) at a corrugation of 0.06 nm. The endpoints are not shown, and ref. 32 should not be cited for them. By the same FER method, Cu(111) (148 meV) is comparable to the 110 meV here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: §2.4
- **Would settle it:** Page references in refs. 32, 28, 34 for the 50 and 300 meV values.
- **Summary:** Ref. 32 reports 86 and 148 meV, not the 50 or 300 meV endpoints attributed to it.

### D-07: Ir(111) modulation of 400 meV

**Claim (verbatim).** "For the strongly corrugated h-BN/Ir(111)(dcorr = 0.15 nm [36]) a modulation of ∆Φmod ≈ 400 meV has been observed [37]." (§2.4, p. 5)

**Internal evidence.** Imported values.

**Literature.** Ref. 37 [C-002, read as arXiv:1404.7371v2] states an observed modulation of roughly 0.5 eV. Its second FER peak moves from about 6.2 V to 6.6–6.7 V, and its computed potential spans about 4.2 to 4.6 eV, so 0.4 eV is within its data but is not the value it states. It calls the system one with weak topographic corrugation (about 0.4 Å); the 0.15 nm is attributed to ref. 36, not opened.

**Alternatives.** The published version of ref. 37 could give a different number.

**Standard practice.** Quote the source's value and note the disagreement on corrugation.

**Strongest reading.** Ir(111) has a modulation of about 0.4–0.5 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: §2.4
- **Would settle it:** The passage of ref. 37 giving 400 meV.
- **Summary:** The source states roughly 0.5 eV; 0.4 eV is only the low end of its data.

### D-08: low FERS value from distance dependence

**Claim (verbatim).** "The low apparent work function modulation obtained on h-BN/Pt(110) by FERS can be attributed to the distance dependence of the electrostatic potential." (§2.4, p. 5)

**Internal evidence.** DFT: 315 meV at z = 0.42 nm, 127 meV at 0.78 nm (Fig. S6 not available; Fig. 6 shows the decay). The FER classical turning point and tip height were not measured, and tip lateral averaging is also invoked.

**Literature.** Ref. 37 [C-002] notes that FER probes an area of order 100 Å².

**Alternatives.** Lateral averaging by the tip; fitting bias (D-01).

**Standard practice.** Report z during FER and compare at that height (P-13).

**Strongest reading.** Distance smoothing and lateral averaging plausibly reduce the FERS value; their shares are not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, §2.4
- **Would settle it:** Measured z during FER and a convolved DFT potential at that height.
- **Summary:** A plausible mechanism, not quantitatively tied to the measurement height.

### D-09: FERS value is a lower bound

**Check.** Both lateral averaging and decay of the potential with height reduce the apparent contrast (Fig. 6), so the FERS modulation is expected to understate the near-surface one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the smoothing shown in Fig. 6.

### D-10: 300 meV from the conduction-band onset

**Claim (verbatim).** "From the dI/dV data in Figure 3 one infers a work function corrugation ∆Φmod of ≈ 300 meV." (§2.4, p. 6)

**Internal evidence.** Equals the onset difference (B-07), assuming the onset follows the vacuum level one to one. No onset criterion or uncertainty.

**Literature.** Refs. 62, 37 are cited for this assumption; ref. 37 [C-002] finds bands shifting with registry and discusses hybridization as well.

**Alternatives.** Site-dependent hybridization or band renormalization of h-BN states; voltage drop across the tip gap.

**Standard practice.** An independent near-surface measure such as KPFM (P-7).

**Strongest reading.** An estimate of about 0.3 eV under a rigid-alignment assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** KPFM mapping of the same moiré.
- **Summary:** Rests on an assumption that the onset shift equals the work-function shift.

### D-11: DFT reproduces both values

**Claim (verbatim).** "The calculations thus reproduce qualitatively both the modulation of 300 meV obtained at small tip-sample distances (conduction band onset shifts) as well as the value of 110(25) meV determined at larger tip-sample distances (FERS)." (§2.4, p. 6)

**Internal evidence.** DFT values 315 and 127 meV at two chosen heights, neither measured. The sign and the decrease with height are reproduced.

**Literature.** Not applicable.

**Alternatives.** Any modulation between 315 meV and zero is found at some height.

**Standard practice.** Compare at measured heights.

**Strongest reading.** Magnitudes are compatible with the computed potential at plausible heights.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.4, Fig. 6
- **Would settle it:** Measured tip heights for both methods.
- **Summary:** Agreement depends on the heights chosen.

## Group D summary

- Verdicts: 2 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
