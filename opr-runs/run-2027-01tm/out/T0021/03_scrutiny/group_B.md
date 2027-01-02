# Group B: Measurements

### B-01: Spontaneous magnetization

**Check.** Fig. 2B shows M(0) ≈ ±0.005 µB per f.u. (one Co per f.u.) and loop closure near 2.7 T. The earlier report gives 0.009 µB/Co and reversal at 3 T [C-001]; the text says "in accord", which holds to within a factor of two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B; C-001
- **Summary:** Read from Fig. 2B; order of magnitude agrees with the earlier report.

### B-02: Anti-symmetrization removes misalignment and heating

**Claim (verbatim).** "Here, the anti-symmetrization is performed independently for |B|-increasing and |B|-decreasing processes, which eliminates contributions from extrinsic origins, such as contact misalignment and heating effect." (Materials and Methods, p.14)

**Internal evidence.** The processing is stated. No raw trace is shown, so the size of the removed part is unknown.

**Literature.** Avci et al. [C-005] show that a Joule-heating gradient produces, through the anomalous Nernst effect, a second-harmonic voltage with the same magnetization parity as the sought signal, which has to be separated independently.

**Alternatives.** Offsets that do not change with the domain are removed. In an ideal crystal of point group 32' a Seebeck voltage along z cannot be odd in the order: the two domains are related by a twofold rotation perpendicular to z, which leaves the zz component unchanged (my symmetry argument). A transverse anomalous Nernst voltage (gradient across the lamella, field along x or y) is allowed, and reaches the longitudinal contacts if they are offset sideways; strain or contacts can also lower the symmetry. Such a term would scale as j², vanish above TN2 and survive anti-symmetrization.

**Order of magnitude (estimate).** Dissipation is ρj²V ≈ (1.2e-6 Ω m)(1e7 A/m²)²(2e-16 m³) ≈ 2e-8 W. With an assumed heat-sinking conductance of 1e-6 to 1e-4 W/K, ΔT ≈ 0.2 to 20 mK. The signal is ≈ 2e-4 V/m × 10 µm ≈ 2 nV (see B-04). For an offset comparable to the thickness and the whole ΔT across it, an order-odd Nernst coefficient of at least ≈ 0.1 to 10 µV/K would be needed, more if the offset is smaller. The upper end is implausibly large for such a term; the lower end (weak heat sinking) is not excluded.

**Standard practice.** Raw data and a thermal check (P-6, P-10).

**Strongest reading.** Anti-symmetrization removes domain-independent offsets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Materials and Methods; C-005
- **Would settle it:** Raw 2ω loops, and a frequency, contact-pair and heat-sinking comparison bounding the order-odd Nernst voltage.
- **Summary:** It removes parts even in field history, not a heating-driven voltage that reverses with the domain, such as a transverse Nernst pickup.

### B-03: Flat linear resistivity

**Check.** Fig. 2C reads ≈ 117 µΩ cm with a step of about 1 µΩ cm or less near ±4.4 T. The quoted ratio is evidently the fractional change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** Fig. 2C is flat at about 117 µΩ cm with a sub-percent step.

### B-04: Zero-field non-reciprocity along [001]

**Claim (verbatim).** "Nonlinear resistivity measurements reveal the non-reciprocal nature of electron transport along the [001] direction at zero field." (Abstract; Fig. 2D)

**Internal evidence.** Fig. 2D shows ρ2ω ≈ ±2.0 nΩ cm at B = 0, reversing near ±2.4 T, with noise of about ±0.1. Fig. 3A shows proportionality to j0, Fig. 3B the loop at four temperatures below TN2 and none at 35 K.

**Size.** ρ2ω j0 = (2e-11 Ω m)(1e7 A/m²) = 2e-4 V/m, hence about 2 nV over a 10 µm probe spacing (spacing estimated from the Fig. 2E scale bar), on about 120 µV first harmonic (ratio 1.7e-5). This is small but measurable by lock-in.

**Alternatives.** Contact misalignment mixing of the Hall or linear voltage appears at 1ω, not 2ω. Domain-independent heating offsets are removed (B-02). A pickup of an order-odd transverse Nernst voltage is not tested; the small dissipated power limits it (B-02). A contact or interface rectification that reverses with the domain is not addressed.

**Standard practice.** A second device, a second contact pair, frequency dependence and an orthogonal current direction are not in the main text (P-3, P-7); the supplement, not supplied, was referred to only for transitions, current dependence and Phase II. These are notes, not grounds to lower the verdict.

**Strongest reading.** As claimed: a zero-field, domain-odd, current-linear longitudinal non-reciprocal signal in the device measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2D, 3A, 3B, 3D
- **Summary:** A square, domain-odd second-harmonic loop, linear in current and absent above the non-coplanar transition; one geometry shown.

### B-05: Field switching follows the magnetization

**Check.** ρ2ω reverses near ±2.4 T and M(B) closes between about 2.5 and 3 T; both are remanent. M is from a bulk crystal and ρ2ω from a lamella, so exact agreement of fields is not expected; the claim of coincidence holds within that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B, 2D
- **Summary:** Remanent signs reverse near the field where the magnetization loop closes.

### B-06: Field independence

**Check.** At 10 K (Fig. 2D) the plateaus are flat within noise. In Fig. 3B the 8 K curve reads |ρ2ω| ≈ 3.0 nΩ cm near zero field and ≈ 2.3 ± 0.2 at ±7 T. The narrower statement "constant at 10 K within noise" holds. The conclusion that it does not follow M (C-04) is unaffected, since |ρ2ω| falls while |M| rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B, 8 K
- **Would settle it:** State the field dependence at 8 K, including across the transition near 4 T.
- **Summary:** True at 10 K; at 8 K the magnitude falls by about a quarter between low field and 7 T.

### B-07: Linearity in current density

**Check.** Reading Fig. 3A, Δρ2ω/j0 = 1.8, 2.6, 2.05, 2.1, 2.2 nΩ cm per 1e7 A/m² at the five currents; all are compatible with one slope of about 2.1 given the bars (the 0.67 point is about 1.5 bars high). Linearity does not separate intrinsic from heating terms, both ∝ j.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Summary:** Five points fit a line through the origin within their error bars.

### B-08: Signal only in the non-coplanar phase

**Claim (verbatim).** "spontaneous non-reciprocal response is observable only in the non-coplanar antiferromagnetic phase (T < TN2 ), and not observable in the collinear antiferromagnetic phase (TN1 > T > TN2 ) or paramagnetic phase (T > TN1 )" (Results, p.7; Fig. 3D)

**Internal evidence.** Fig. 3D reads 0.28 ± 0.09 nΩ cm at 25 K (above the stated TN2 = 24 K) and 0.18 ± 0.09 at 40 K, against 3.05 at 8 K. Error bars are not defined. Its dashed "TN1" line sits near 34.7 ± 0.5 K, not the 38 K of the text, and "TN2" near 25 K. Only one point lies above 38 K.

**Literature.** 38 K matches the earlier reports [C-001, C-002], so the marker appears to be the misplaced item.

**Alternatives.** A small residual offset would explain the non-zero points; no loop or sign reversal is visible at 35 K in Fig. 3B or above TN2 in Fig. 3C.

**Strongest reading.** Above TN2 no switching signal is resolved and any zero-field value is below about 0.3 nΩ cm, roughly a tenth of the 8 K value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D
- **Would settle it:** Define the error bars, give more points above TN2, and reconcile the TN1 marker.
- **Summary:** Strongly suppressed above TN2, but two points are about two to three bars from zero; the TN1 marker disagrees with the text.

### B-09: Monotonic growth on cooling

**Check.** The points rise monotonically on cooling from 25 to 8 K within their bars. Nothing is shown below 8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Summary:** Monotonic within error bars from 25 K down to 8 K, the lowest point.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
