# Phase 3: Group E, Strange-metal anisotropy

### E-01: R(T) is linear within

**Check.** v1 ED Fig. 8b shows residuals within ±0.5 % for 110–300 K, with small systematic curvature. An upturn sits below about 100 K, so the linear range ends well above Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; v1 ED Fig. 8b
- **Summary:** R(T) is linear within 0.5 % from 110 to 300 K at all angles.

### E-02: A1 is a clean twofold function,

**Check.** Fig. 3c and v1 ED Fig. 8c agree. For a linear response in a plane, a form a − b cos 2(ϕ − ϕ0) is what a rank-2 resistivity tensor gives; the twofold shape therefore follows for any anisotropy, intrinsic or from disorder.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; v1 ED Fig. 8c
- **Summary:** A1 is a clean twofold function, 3.17–3.54 Ω/K, stable against the fit window.

### E-03: As a description of the two angular curves this

**Check.** v1 ED Fig. 8e gives r = −0.975 at 12 shared directions; "phase stiffness" means 2TBKT/π (B-05). Fig. 4e plots many more than 12 points, so some A1 or TBKT values there are interpolated or symmetry repeats; this is not stated.

**Literature.** Not applicable.

**Alternatives.** If X = a + b cos 2ϕ and Y = c + d cos 2ϕ, Y is exactly linear in X. The linearity carries no information beyond the shared axis and period, and the 12 points are not independent.

**Standard practice.** P-10.

**Strongest reading.** The two quantities share a twofold axis with opposite sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e; v1 ED Fig. 8e
- **Summary:** As a description of the two angular curves this holds; a linear relation is automatic for two twofold functions on the same axis.

### E-04: There is no linear anticorrelation, but Ic depends systematically on

**Claim (verbatim).** "whereas no analogous correspondence exists with depairing" (Abstract; Fig. 4f)

**Internal evidence.** Fig. 4f shows Ic,0 about 650 µA at the smallest A1, 820 µA in the middle and 710–740 µA at the largest: a smooth arch. Its caption says "no clear correlation".

**Recomputed.** Digitised Ic at 2–8 K correlates with −cos 2ϕ, the shape of A1, with Pearson r = 0.49–0.52.

**Literature.** Not applicable.

**Alternatives.** A fourfold function cos 4ϕ = 2cos² 2ϕ − 1 is a parabola in cos 2ϕ, so zero linear correlation with A1 is guaranteed for the fourfold part and says nothing about coupling. The remaining twofold part of Ic rises with A1.

**Standard practice.** P-10 is not met.

**Reply open to the authors.** "Analogous" means a shared axis with a linear anticorrelation, and Ic shows none (Fig. 4f). That much stands. But Ic's twofold part, comparable in size to its fourfold part (35–39 against 45–61 µA), does share the axis, so the inference that the normal state acts on stiffness only (p. 6) needs narrowing.

**Strongest reading.** Ic does not show the same linear anticorrelation; it has a fourfold part, which cannot correlate linearly with a twofold quantity, and a twofold part that correlates with A1 with the opposite sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f; v1 ED Fig. 7i
- **Would settle it:** Decompose Ic and A1 into harmonics and compare like harmonics, after removing the device-geometry contribution.
- **Summary:** There is no linear anticorrelation, but Ic is not unrelated to A1: it traces an arch, and its twofold part rises with A1 (r about +0.5).

### E-05: A shared axis between two transport anisotropies in one device does

**Claim (verbatim).** "Here we show that the normal-state strange metallicity selectively imprints its anisotropy on phase stiffness rather than pairing amplitude, thereby decoupling their in-plane symmetries." (Abstract)

**Internal evidence.** The support is E-03 and E-04. Fig. 3e shows Tc,onset, which the paper reads as the pairing side, following A1 on the same normalised line as Tc,0 and TBKT; only its amplitude is small.

**Literature.** An earlier study of other infinite-layer nickelates and a cuprate found the superconducting stiffness axis decoupled from the normal-state anisotropy axis [C-003], the opposite of an imprint from the normal state. The paper cites it without noting this.

**Alternatives.** A common cause: anisotropic disorder, step edges, strain or percolation would set A1 and the low-current transition together. No tuning experiment varies the strange metal while holding the rest fixed.

**Standard practice.** P-4, P-7: one device, one technique, no control.

**Strongest reading.** In this device the high-temperature resistivity anisotropy and the low-current transition anisotropy share an axis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05, C-03
- **Basis:** paper: Fig. 3e, 4f; C-003
- **Would settle it:** Several devices and compositions showing that the stiffness axis follows the A1 axis when the latter is rotated or tuned, with a non-transport probe of the gap.
- **Summary:** A shared axis between two transport anisotropies in one device does not show causation; neither the stiffness nor the pairing side of the selectivity is established.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
