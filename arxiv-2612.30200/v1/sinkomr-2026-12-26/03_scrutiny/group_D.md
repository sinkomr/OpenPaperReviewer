# Phase 3: Group D: Field dependence, exchange bias and short-range correlations

### D-01: splitting shrinks with field

**Check.** Read from Fig. S7 at 2 K: Δχ = 1.50, 0.72, 0.33, 0.18, 0.087, 0.053, 0.038 (10⁻⁶ µB/Mn/Oe) at 0.1, 0.2, 0.5, 1, 2, 5, 10 kOe. This is true of χ, the quantity named.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3A, S7
- **Summary:** The susceptibility splitting falls from about 1.5 to 0.04×10⁻⁶ between 100 Oe and 1 T.

### D-02: moment vanishes at high field

**Claim (verbatim).** "At high fields, the uncompensated moments δm reduces to virtually zero and the memory function is thus absent" (Magnetic phase diagram, p. 6)

**Internal evidence.** A field-independent moment δm appears in χ = M/H as 2δm/H. From Fig. S7, Δχ·H/2 = 75, 72, 83, 92, 87, 132, 190 (×10⁻⁶ µB/Mn) at 0.1–10 kOe (reading error of Δχ ±0.01 gives ±5 at 1 kOe and ±50 at 10 kOe). The splitting in χ shrinks because the moment difference is divided by H. The paper's own definition (p. 4: low-temperature FC value minus the value just above TN) does not rescue the claim: from 0.2 T up, FC at 2 K lies below χ(TN)·H, so δm so defined is negative (about −70×10⁻⁶ at 0.2 T, −700×10⁻⁶ at 1 T) rather than virtually zero, because it then measures the ordinary antiferromagnetic drop of χ. The same holds for the phase diagram's region III (Fig. 3E).

**Literature.** Sharma et al. found no domain switching in MnTe2 up to 16 T near TN [C-002], consistent with a moment that survives.

**Alternatives.** Part of the high-field difference may have another cause, but no reading of these data gives a vanishing moment.

**Standard practice.** Plot M_FC − M_zfc against H.

**Strongest reading.** The frozen moment is a negligible fraction of M at high field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3A, S7
- **Would settle it:** Plot δm(H) in moment units.
- **Summary:** The moment difference Δχ·H/2 does not fall with field; it is about 70×10⁻⁶ µB at 100 Oe and larger at 1 T.

### D-03: Curie–Weiss deviation from 200 K

**Claim (verbatim).** "At temperatures as high as 200 K, where the long-range AFM is completely absent, the inverse susceptibility χ −1 begins to deviate from the linear Curie–Weiss law" (Magnetic phase diagram, p. 6)

**Internal evidence.** Fig. 3B shows solid above dashed lines by a few per cent near 100 K. The curves for different fields are offset by about 15 % although paramagnetic χ should not depend on field, as a field offset of order −13 Oe at 100 Oe would give. Fit range and parameters are not given.

**Literature.** None.

**Alternatives.** Choice of fit window.

**Standard practice.** State fit range, C and θ (P-9).

**Strongest reading.** χ⁻¹ departs from the fitted line on approaching TN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Would settle it:** Fit parameters and residuals versus T.
- **Summary:** A small upward deviation near TN is visible; its onset temperature depends on an unstated fit.

### D-04: XMCD

**Claim (verbatim).** "clear X-ray magnetic circular dichroism (XMCD) signals are detected by [001]-directed X-ray beam with photon energy tuned to Mn-L2,3 edge, indicating the persistence of a Mn2+-magnetization along [001]" (Magnetic phase diagram, p. 6)

**Internal evidence.** Methods: 'An external magnetic field was applied parallel to the X-ray incident direction.' No field value, no field reversal and no remanent measurement are reported. The signal is larger at 50 K than 150 K. A δm of about 10⁻⁵–10⁻⁴ µB is far below what an L-edge XMCD of this noise level could resolve.

**Literature.** None needed.

**Alternatives.** Paramagnetic (150 K) and antiferromagnetic (50 K) linear response to the applied field.

**Standard practice.** Remanent XMCD at zero field, or field dependence extrapolated to zero (P-16).

**Strongest reading.** Mn carries an induced magnetization in the applied field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods (XMCD), Fig. S8
- **Would settle it:** State the field; measure at remanence with both signs.
- **Summary:** XMCD was taken in an applied field of unstated size, so it shows field-induced magnetization.

### D-05: FM-like short-range correlations

**Claim (verbatim).** "In region I above T_N , the long-range AFM order is absent, and the magnetism is governed by the FM-like SRMC" (Magnetic phase diagram, p. 7)

**Internal evidence.** χ⁻¹ − χ⁻¹Curie is positive (Fig. 3E colour bar, Fig. 3B), so χ is smaller than the Curie–Weiss value. Ferromagnetic clusters would raise χ. The diffuse scattering the text cites persists around [100], the paper's 'magnetic Bragg reflection'; (100) is extinct for the Pa-3 nuclear cell and is the ordering vector of the antiferromagnet, so correlations peaked there are antiferromagnetic.

**Literature.** Ref. [11]'s abstract concerns the ordered structure [C-003]; ref. [10] could not be read [C-011].

**Alternatives.** A dilute FM minority hidden under a dominant AFM response cannot be excluded from χ; it then does not 'govern' the magnetism.

**Standard practice.** Diffuse or small-angle neutron scattering near Q = 0 would test FM correlations.

**Strongest reading.** Short-range antiferromagnetic correlations persist above TN.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B,E; p. 6
- **Would settle it:** Neutron or resonant diffuse scattering at Q ≈ 0.
- **Summary:** The susceptibility lies below Curie–Weiss and the cited diffuse scattering sits at an antiferromagnetic reflection; both indicate antiferromagnetic correlations.

### D-06: low-field hysteresis as sample property

**Claim (verbatim).** "close examination of the low-field region reveals a small hysteresis loop with a finite coercive field and remanent magnetization which are nearly constant with temperature, approximately 30 Oe" (Magnetic phase diagram, p. 6)

**Internal evidence.** The width is the same from 4 to 400 K, above and below TN (Fig. S9A,C). The paper says these values are of the order of δm and "barely exceed the detection limit", but still reads the loops as revealing FM-like clusters.

**Literature.** Trapped flux produces apparent hysteresis of either chirality, approaching 30 Oe in a 7 T MPMS [C-001].

**Alternatives.** Magnet remanence; no reference sample is shown to exclude it.

**Standard practice.** Pd or Dy2O3 standard under the same sequence (P-13).

**Strongest reading.** The set-field loop has a ±30 Oe width of unestablished origin, most plausibly instrumental.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3C, S9; C-001
- **Would settle it:** Same sweep on a Pd standard.
- **Summary:** A temperature-independent ±30 Oe loop in a paramagnet at 400 K is the signature of the magnet's trapped field.

### D-07: remanent magnetization value

**Claim (verbatim).** "remanent magnetization which are nearly constant with temperature, approximately 30 Oe and 3.9 × 10^-5 µB /Mn2+" (Magnetic phase diagram, p. 6)

**Internal evidence.** The 90 K and 200 K branches cross H = 0 at ±6.7±1×10⁻⁶ µB/Mn. 30 Oe × 1.25×10⁻⁶ (Fig. 3A scale) = 3.75×10⁻⁵, so the text is on the other magnetization scale (B-03).

**Literature.** None.

**Alternatives.** Axis scaling error.

**Standard practice.** Consistent units.

**Strongest reading.** The two differ by the factor 5.7.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Would settle it:** Correct the axis or the text.
- **Summary:** Fig. 3C shows an intercept of about 6.7×10⁻⁶, not 3.9×10⁻⁵.

### D-08: loop displacement

**Check.** Fig. 3C: the 10 K branches cross M = 0 near +60 and +115 Oe; Fig. 3D gives about 89 Oe. The number stands; its meaning is D-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3C,D
- **Summary:** The 10 K loop is centred near +90 Oe in set field.

### D-09: exchange-bias interpretation

**Claim (verbatim).** "Such displacement of M(H) hysteresis is a signature of exchange bias commonly found at AFM-FM hetero-interfaces" (Magnetic phase diagram, p. 6)

**Internal evidence.** M(H) is linear to ±3 T (Fig. S9D) plus an offset M0: it crosses zero at H = −M0/χ. With δm = −19×10⁻⁶ (Fig. 1G) and χ(10 K) = 38×10⁻⁶/185 Oe = 0.205×10⁻⁶ (Fig. 3C, same scale), δm/χ = 93 Oe, against HEB ≈ 89 Oe. The 10 K loop itself has its midpoint at H = 0 near −18×10⁻⁶, the same vertical offset. HEB(T)/HEB(0) (0.78 at 46 K, 0.55 at 68 K) follows δm(T)/δm(0) from Fig. 1G (about 0.80 and 0.6), and both vanish at TN. The loop width is unchanged across TN, so no hysteretic FM component appears.

**Literature.** Exchange bias is a shift of the hysteresis loop in antiferromagnet/ferromagnet systems [C-006]; here the only hysteresis is temperature independent (D-06).

**Alternatives.** A rigid vertical offset from any frozen moment, whatever its origin (domains, strain, walls).

**Standard practice.** Show a saturating FM component whose loop is shifted, after subtracting the linear term; test field-cooling dependence (P-15).

**Strongest reading.** Below TN a frozen moment offsets the linear magnetization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1G, 3C, 3D; C-006
- **Would settle it:** Subtract χH from full loops and show whether any saturating, shifted FM loop remains.
- **Summary:** The shift equals δm/χ: a linear M(H) displaced vertically by the frozen moment, with no FM loop that could be biased.

### D-10: spin canting at 14 K

**Claim (verbatim).** "The kink at T_cant ≈ 14 K suggests the occurrence a spin canting" (Magnetic phase diagram, p. 6)

**Internal evidence.** A small step near 13 K appears in zfc-FW curves at 500 Oe and above; FC curves show a small jump near 20 K. The S2 caption's 'clearly shown' anomaly at 14 K is not evident in the plotted ρ(T).

**Literature.** None.

**Alternatives.** Temperature-control or oxygen-related features; a structural or spin-reorientation change.

**Standard practice.** Empty-holder run; heat capacity.

**Strongest reading.** An unexplained low-temperature step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S7, S2
- **Would settle it:** Heat capacity and a blank-holder scan.
- **Summary:** A step in zfc-FW data is visible; nothing identifies it as canting, and Fig. S2 shows no clear feature there.

### D-11: 60 K plateau and literature

**Claim (verbatim).** "the approximate plateau located around 60 K is consistent with similar anomalies observed in thermal transport and Mössbauer spectroscopy" (Magnetic phase diagram, p. 6)

**Internal evidence.** Fig. 3A/S7 zfc-FW curves flatten near 40–60 K.

**Literature.** [C-007], [C-008] abstracts.

**Alternatives.** Wording slip.

**Standard practice.** None.

**Strongest reading.** Anomalies near 60 K are reported in thermal expansion and Mössbauer data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** Change 'thermal transport' to 'thermal expansion'.
- **Summary:** Both works report 60 K anomalies, but ref. 15 is thermal expansion, not thermal transport.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-09
- Registry changes made in this phase: none
