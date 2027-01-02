# Phase 3: Group C, Photoresponse measurements

### C-01: Immediate rise and sharp fall

**Claim (verbatim).** "Under light irradiation conditions, the photocurrent, Ip, rises immediately, and drops sharply when it is sheltered." (p. 4, Fig. 2(a))

**Internal evidence.** Each on-period of about 300 s shows a jump of most of the amplitude, then a continuing rise with no clear plateau; each off-period shows a tail.

**Literature.** None needed.

**Alternatives.** Two time constants, for example fast local and slow global heating (hypothesis).

**Standard practice.** Expanded transient with time resolution. (Checklist: P-9, P-11.)

**Strongest reading.** Light switches the current reversibly, with both fast and slow parts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); p. 8
- **Would settle it:** Show one cycle expanded, with the sampling interval.
- **Summary:** The trace shows a fast step followed by a slow creep and tail; the supplement gives 100 s and 75 s, which is not "immediately".

### C-02: Current from about 20 to 55 µA

**Claim (verbatim).** "The photocurrent expectedly increases from ~20 to ~55 µA with the increase in P from 100 to 600 W∙m-2" (p. 4; abstract)

**Internal evidence.** Fig. 2(a) shows an illuminated level of about 20 µA at 100 W/m² and about 54 µA at 600 W/m². Fig. 2(b), which the paper calls net photocurrent, reads 6.9 to 41.0 µA. Calculation: the quoted numbers rise by 2.75 times, the net signal by 5.9 times. Page 4 does define the net photocurrent (Iph = Iilluminated − Idark) apart from Ip, and computes R from it; the abstract gives no such distinction and calls the total "the photocurrent".

**Literature.** None needed.

**Alternatives.** None; this is a labelling of which current is meant.

**Standard practice.** Net photocurrent reported with its dark value (P-6). (Checklist: P-6, P-9.)

**Strongest reading.** The total current under light rises from about 20 to 55 µA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 2(b)
- **Would settle it:** Quote the net photocurrent (6.9 to 41.0 µA) and the dark current separately.
- **Summary:** These are total currents under illumination, including a 12-16 µA dark baseline; the net photocurrent in Fig. 2(b) rises from 7 to 41 µA.

### C-03: Reproducibility at each intensity

**Claim (verbatim).** "The results for both measurements were very close to each other." (p. 4, Fig. 2(a))

**Internal evidence.** Twelve pulses, two per level; the largest difference visible is at 100 W/m² (about 21 against 20 µA).

**Literature.** None needed.

**Alternatives.** Drift common to both cycles would not show.

**Standard practice.** Further devices would be needed for device-to-device reproducibility. (Checklist: P-12.)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The two consecutive cycles agree to about 1-2 µA; this is within-run repeatability on one device.

### C-04: Power-law exponent

**Claim (verbatim).** "the Iph(P) dependence for (Bi3/4Sb1/4)2(Te2/5Se2/5S1/5)3 sample can be fitted with θ≈0.98" (pp. 4-5, Fig. 2(b))

**Internal evidence.** Calculation from digitised points: θ = 0.983 ± 0.012 (standard error, six points). The dashed line is labelled "P_hd", evidently meaning I_ph.

**Literature.** None needed.

**Alternatives.** None for the fit itself.

**Standard practice.** An uncertainty on θ. (Checklist: P-2, P-6.)

**Strongest reading.** Net current is close to linear in intensity over a factor of six.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** A log-log fit to the digitised points gives θ = 0.98 ± 0.01, in agreement.

### C-05: Close to an ideal photodetector

**Claim (verbatim).** "the photodetector based on high-entropy topological insulator (Bi3/4Sb1/4)2(Te2/5Se2/5S1/5)3 behaves very close to ideal photodetector." (p. 5)

**Internal evidence.** The paper states that an ideal photovoltaic detector has θ = 1 and reads θ≈0.98 as near-ideal. The implication runs one way only. The signal also has a slow response and an unmeasured noise floor.

**Literature.** Several photocurrent mechanisms, thermal ones included, give a zero-bias signal [C-001].

**Alternatives.** Small-signal photothermoelectric response.

**Standard practice.** A power law used only for what it discriminates (P-16). (Checklist: P-16.)

**Strongest reading.** Net current is nearly linear in intensity (C-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: pp. 4-5; C-001
- **Would settle it:** Establish the mechanism (D-02), then compare noise-referred performance with its ideal limit.
- **Summary:** Linearity does not identify a photovoltaic process or measure closeness to an ideal detector; a thermal signal is also linear in absorbed power.

### C-06: Rise and decay times

**Claim (verbatim).** "The rise and decay times were estimated to be 100 s and 75 s, respectively." (p. 8)

**Internal evidence.** Calculation from the embedded raster (about 17 s per pixel, so coarse): 10-90 % rise about 35-150 s and fall about 15-150 s across the twelve pulses; most of each step occurs within one pixel. On-periods are about 300 s and the signal is still rising when they end.

**Literature.** None needed.

**Alternatives.** Two-component response.

**Standard practice.** Fits with uncertainties (P-2). (Checklist: P-2, P-6.)

**Strongest reading.** The slow component has a time scale of order 100 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), p. 8
- **Would settle it:** Longer pulses to saturation, finer sampling and fitted time constants.
- **Summary:** Tens of seconds to about 100 s is consistent with the trace, but pulses vary widely, no plateau is reached and no uncertainty or averaging rule is given.

### C-07: Long times mean traps

**Claim (verbatim).** "the calculated long photoresponse times indicate the presence of trap centers, which degrade the photodetector performance." (p. 8)

**Internal evidence.** The trap argument leans on the defect assignment of A-06. Other text says "may indicate", the last paragraph says "indicate".

**Literature.** Trap states can slow photoconductors, and thermal effects give separate photocurrent channels [C-001].

**Alternatives.** Heating and cooling of the flake, glue and substrate; slow offset drift.

**Standard practice.** A test that changes trap occupation or thermal mass (P-5). (Checklist: P-5.)

**Strongest reading.** Trapping is one candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Compare the time constant under light with that under resistive heating, or vary the thermal anchoring of the flake.
- **Summary:** Thermal time constants produce the same slow response and are not considered; no measurement probes traps.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
