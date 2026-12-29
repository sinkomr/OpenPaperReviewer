# Group A: Design model and feasible region

"Re-implementation" below means Eqs. 1–11 coded from the paper's text and run for this review; "vector data" means values read from the figure's vector paths.

### A-01: the scan itself

**Check.** Eqs. 1–11 and Fig. 1b show the scan described. With the stated equations and ε = 0.008/0.021, the re-implementation reproduces the hold times along the plotted 160–240 h contours to within about 2.6 h (1 %). The grid step is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The described two-parameter scan reproduces the plotted hold-time contours to about 1 %.

### A-02: integrated G10 conductivity

**Check.** No reference is given. The NIST page could not be reached [C-007]; a log-polynomial with coefficients written from recollection, integrated from 77 to 295.15 K, gives 139.079 W/m against the quoted 139.08. The agreement makes the value very likely right, but the source itself was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed value matches; coefficients were not checked against the NIST page.

### A-03: fitted emissivities

**Check.** A one-parameter refit to the first 40 h of the vector data gives ε_side = 0.0082 and ε_bottom = 0.0205 (ratio 2.5), matching the quoted 0.008 and 0.021 within their rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An independent refit returns the quoted values.

### A-04: where the mass limit crosses 550 mm

**Claim (verbatim).** "At that radius, the 3.85 kg mass-proxy boundary intersected at r = 0.361." (Sec. 3.1)

**Internal evidence.** The plotted boundary passes through (39.1 mm, 0.361), so text and figure agree. M_model needs the G10 volumes of the outer wall, end plates, shoulder and bottom (Eq. 4), and none of those dimensions is given; only the 2 mm body and neck walls and δ_R = 25 mm are. Fitting an assumed assembly (outer annulus, two outer end plates, bottom and shoulder of equal plate thickness) to the plotted line reproduces it within 2 g with an outer wall of 3.9 mm and plates of 5.5 mm. These two numbers are this review's inference under that assumed assembly, not the paper's.

**Literature.** None needed.

**Alternatives.** The boundary could come from any of several assemblies; the paper does not let a reader tell which.

**Standard practice.** A constraint said to set the design needs all its inputs (P-1, P-8). The line is very sensitive to them: with a 2 mm outer wall and the plate thickness chosen to keep the crossing at (39.1, 0.361), the line would run from r = 0.12 at R = 30 mm to r = 0.58 at 50 mm, against 0.337–0.405 plotted.

**Strongest reading.** The figure shows a mass line crossing 550 mm at r ≈ 0.36 for some undisclosed set of G10 dimensions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, Eq. 4; paper: Fig. 1b
- **Would settle it:** the list of G10 component dimensions entering Eq. 4.
- **Summary:** The mass line that fixes the design point uses wall and plate thicknesses the paper does not give.

### A-05: the longest feasible point sits at the corner

**Claim (verbatim).** "The longest-duration feasible grid point lay adjacent to the 3.85 kg and 550 mm constraint intersection" (Abstract)

**Internal evidence.** Re-implemented with the plotted mass line, the maximum over R ≥ 39.1 mm is at the corner (225 h nominal). It stays at the corner when conduction is scaled by 0.2, 0.67 (idealised vapour cooling) or 2, and when ε_bottom = ε_side.

**Literature.** None needed.

**Alternatives.** A level-independent radiation term or a different mass line could move values; the mass line is taken as given here (A-04).

**Standard practice.** The grid step is not stated; this does not affect the statement.

**Strongest reading.** As written, given the plotted constraints.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Re-implementation puts the feasible maximum at the corner under all variants tried.

### A-06: origin of the two limits

**Claim (verbatim).** "The two constraint limits originate from instrument-level requirements of the target compact HTS-SQUID magnetometer platform." (Sec. 2.2)

**Internal evidence.** Reasons are given in words (bed clearance, one-person handling, mount payload); no requirement document or numbers behind 3.85 kg and 550 mm. The reference Dewar does not meet either limit as computed from the paper's own numbers: 2.558 kg empty + 1.318 kg LN2 = 3.876 kg, and Eq. 1 at R = 39 mm gives L = 551.8 mm. The excesses are 0.7 % and 0.3 %. The intersection (R = 39.1 mm, r = 0.361) is also essentially the reference geometry (39 mm, 200/552 = 0.362). The paper does not say whether the vessel or the limits came first.

**Literature.** None needed.

**Alternatives.** M_model omits hardware, so it is not meant to equal the weighed mass; the weighed total is nonetheless the quantity a handling limit would apply to.

**Standard practice.** State the requirement and its source (P-7).

**Strongest reading.** The limits are declared design inputs; their origin is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; paper: Sec. 2.4; paper: Eq. 1
- **Would settle it:** the requirement values and the as-built outer dimensions and mass of the reference Dewar.
- **Summary:** The numerical limits are undocumented, and the reference vessel slightly exceeds both.

### A-07: no reserve at the intersection

**Check.** True by construction of a point on both constraint lines. The alternatives with margin are shown in Fig. 1b but not quantified; in the re-implementation, moving 1 mm up in R and 0.03 up in r costs about 7 h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the definition of the point.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: none
