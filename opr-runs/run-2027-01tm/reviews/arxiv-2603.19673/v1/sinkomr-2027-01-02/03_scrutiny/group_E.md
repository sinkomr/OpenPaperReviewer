# Phase 3: Group E, Transport re-analysis

### E-01: Curves in Fig. 4b

**Claim (verbatim).** "Calculated equilibrium magnetization angle 𝜃𝑀 (𝜃𝐻 ) obtained using the anisotropy parameters extracted in this work." (Fig. 4b caption)

**Internal evidence.** At theta_H = 0 and 1 T the plotted theta_M is 82 degrees. The minima of F are at 41 degrees (K1-K3) or 50 degrees (K1-K2); 82 degrees is not stationary for either. Any state at theta_H = 0 must satisfy 2 cos theta f'(sin^2 theta) = -H/M. Figure 4c's end points cos theta_M = 0.222 (1 T) and 0.437 (2 T) equal H/(2|K1|) with |K1|/M = 2.25-2.29 T, that is K2 = K3 = 0 (K1-only: 77, 64 degrees at 1, 2 T). The curves also cross theta_M = theta_H near 97 degrees, not 90 (reviewer calculation).

**Literature.** None needed.

**Alternatives.** The curves may use only the extracted K1 (-2.40, error 0.25 T) plus a hysteresis offset (about 5.5 degrees, removed in Fig. 4c). That omits K2 and K3, against the Conclusion's 'resulting K1-K2-K3 parameter set'. A metastable branch cannot help: the other K1-K3 minimum at 1 T is near 123 degrees.

**Standard practice.** P-11 not met.

**Strongest reading.** The curves are those of a simple easy-plane anisotropy of about 4.6 T, with an offset of about 5 degrees.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4c, equation p.4, Fig. 3e
- **Would settle it:** Recompute Fig. 4b,c from Fig. 3e values, or state the parameters actually used.
- **Summary:** The plotted angles are not stationary points of F with the extracted parameters; they match a single K1 of about -2.3 T.

### E-02: Direction of mapping

**Claim (verbatim).** "The resulting curves show non-linear behavior over the full range implying that an apparently narrow angular feature in 𝜃𝐻 can correspond to a substantially broader (and more systematic) dependence when expressed in terms of 𝜃𝑀" (Discussion, p.6)

**Internal evidence.** In Fig. 4b the 1 T curve spans only about 82-108 degrees while theta_H runs 0-180 (slope about 0.14); at 9 T the slope near 90 degrees is about 0.6. Below 1 everywhere near the plane, so theta_M intervals are narrower than theta_H intervals.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-11.

**Strongest reading.** The mapping is non-linear and compresses the near-plane range of theta_M.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Restating the direction of the mapping with dtheta_M/dtheta_H plotted.
- **Summary:** Near the plane dtheta_M/dtheta_H is below 1, so a theta_H feature maps to a narrower theta_M range.

### E-03: Common slope

**Claim (verbatim).** "the data follow an approximately linear trend with a near-plane slope that is essentially field-independent to leading order as close to the in-plane limit (cos 𝜃𝑀 ≃ 0)." (Discussion, p.7; Fig. 4c)

**Internal evidence.** Between cos theta_M 0.05 and 0.3 the slopes are about 41-54. Between 0 and 0.05 they are about 46, 39, 29 and 17 (+/-5) at 1, 2, 3, 5 T, read from the panel. Only the 1 T set is fitted. Data at 7 T (Fig. 4a) are absent. A hysteresis correction, undescribed, places the maximum at zero. The theta_M values are not from the extracted parameters (E-01).

**Literature.** Transport data are from [9] [C-004]; their temperature is not stated here.

**Alternatives.** Any single-K1 mapping near the plane makes cos theta_M = cos theta_H x H/(H+2|K1|), which itself removes part of the field dependence.

**Standard practice.** P-12.

**Strongest reading.** With a uniaxial K1 of about -2.3 T, 1-5 T data have similar slopes over an intermediate range of cos theta_M.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Local slope against cos theta_M for all fields including 7 T, with theta_M from the stated parameters.
- **Summary:** Slopes are similar for cos theta_M 0.05-0.3 but differ severalfold closest to zero; 7 T is omitted and the mapping is not the stated one.

### E-04: Origin of peakiness

**Claim (verbatim).** "much of the apparent peakiness and field dependence in 𝜌(𝜃𝐻 ) stems from the non-linear mapping from 𝜃𝐻 to 𝜃𝑀" (Discussion, p.7)

**Internal evidence.** The 1 T data fall from 9.3 to 0 over cos theta_H 0-1 but over cos theta_M 0-0.22: in the magnetization variable the peak is sharper (slope 48 against about 10). The mapping is less sensitive than theta_H near the plane (E-02), so it broadens features as seen against theta_H.

**Literature.** None needed.

**Alternatives.** Field dependence in theta_H near the plane can follow from dtheta_M/dtheta_H rising with field; that part is consistent.

**Standard practice.** P-12.

**Strongest reading.** Much of the field dependence of the theta_H slope follows from the field dependence of the mapping; the peakiness does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** Comparing angular widths of rho in both variables.
- **Summary:** The mapping accounts for the field dependence of the near-plane slope but not the peakiness, which is sharper in theta_M.

### E-05: Gap expansion

**Claim (verbatim).** "suggests that in this angular range the effective gap can be expanded to leading order as ∆(𝜃𝑀 ) ≃ ∆𝑎𝑏 − 𝐴 cos 𝜃𝑀" (Discussion, p.7)

**Internal evidence.** ln(rho/rho0) at one unstated temperature cannot separate gap from prefactor; the paper says 'suggests' and 'if'.

**Literature.** Gap closing by spin rotation is proposed by [9] (abstract) [C-004].

**Alternatives.** Angle-dependent prefactor or mobility.

**Standard practice.** P-12.

**Strongest reading.** A hypothesis consistent with the near-linear range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7
- **Would settle it:** Temperature dependence of rho at several angles giving the gap against theta_M.
- **Summary:** Activation is assumed and no temperature dependence or temperature value is given.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03, E-04, E-05
- Registry changes made in this phase: none
