# Group E: Critical current

### E-01: Jc peaks at Bm and shoulders at 2Bm

**Check.** Fig. 6a (40 ki/spot bridge, B ∥ c) shows a peak at 0.207 T on each curve from 10 to 25 K and a step or shoulder at 0.414 T from 7.5 to 25 K. At 20 K Jc rises from about 0.04 at the local minimum to 0.077 ± 0.003 MA/cm² at Bm, with Jc(0) = 0.105 ± 0.005 MA/cm². Jc recomputed from the stated geometry and the Ic of Fig. 4b: 3.4 mA / (98 µm × 49 nm) = 7.1 × 10^4 A/cm² = 0.071 MA/cm², 8% below the plotted 0.077, inside the "approximately 49 nm" thickness. The data are for one bridge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a, Fig. 4b
- **Summary:** Fig. 6a shows Jc peaks at 0.207 T and shoulders at 0.414 T; the Jc scale reproduces from Ic and the geometry within 8%.

### E-02: Sharp peaks between 15 and 30 K

**Check.** In Fig. 6b the normalised peaks at Bm are visible and narrow for the curves from 15 to 30 K (at 20 K Jc(B)/Jc(0) rises from about 0.40 to 0.75 within about 0.05 T), and shrink in absolute terms at 30 K (Jc below 0.005 MA/cm², Fig. 6a). "Strong commensurability effects" matches the size of the relative rise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** Fig. 6b shows narrow peaks at Bm from 15 to 30 K with a rise of about a factor 1.9 at 20 K.

### E-03: Enhancement of pinning strength by commensurability

**Claim (verbatim).** "The graph illustrates the pronounced enhancement of pinning strength arising from the commensurability between the vortices and the CD array." (Sec. II.D, p. 5; Fig. 7)

**Internal evidence.** Fig. 7 compares Jc(Bm)/Jc(0) with the value at 0.1 T (below Bm) and 0.3 T (above). Read values (±0.02): at 7.5 K 0.91, 0.93 and 0.80; at 20 K 0.755, 0.39 and 0.26; at 25 K 0.60, 0.15 and 0.085. So the matching value exceeds both off-matching values from about 12 K up, by a factor of 1.9 to 2.9 at 20 K and 4 at 25 K; below about 10 K the value at 0.1 T is equal to or higher than at Bm (0.93 against 0.91 at 7.5 K). The comparison is within one patterned bridge and the denominator is that bridge's own Jc(0): there is no unirradiated bridge, so the net effect of irradiation on Jc is not shown (Q-3), and Jc(Bm) is below Jc(0) at every temperature, as the peak sits on a falling background.

**Alternatives.** The monotonic decay of Jc(B) alone gives lower values at 0.1 T and 0.3 T than at 0; the matching peak is read against that background, as Fig. 6 shows.

**Standard practice.** P-6: an enhancement is normally stated against the unpatterned film.

**Strongest reading.** Above about 12 K the matching field has a critical current 2 to 4 times those at 0.1 T and 0.3 T on the same bridge; below 10 K there is none by this measure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7
- **Would settle it:** Jc(B) of an unirradiated bridge from the same chip, on the same axes.
- **Summary:** The enhancement over 0.1 T and 0.3 T holds above about 12 K; below 10 K it does not, and the reference is the same patterned bridge.

### E-04: Plateau in Ic(α) at Bm, comparable to the intrinsic peak

**Claim (verbatim).** "At the matching field, Ic (α) exhibits a plateau in the vicinity of α = 0◦ , which is indicative of enhanced vortex-line stiffness, and attains a magnitude comparable to that of the pronounced intrinsic peak at α = 90◦" (Sec. II.D, p. 5; Fig. 4b)

**Internal evidence.** Fig. 4b (20 K): Ic is 3.4 ± 0.1 mA from about -3° to 6°, falls to about 1.7 mA near 50° and has a maximum of 4.4 ± 0.1 mA at 91°, so the magnitude is 77% of the intrinsic peak, "comparable" to within the stated sense. The plateau is the same flat region as in R(α) (C-02): over α ≤ 8° the c-axis component Bm cos α changes by 1%, inside the width of the matching peak, so the plateau is what the B cos α scaling gives. "Enhanced vortex-line stiffness" is one reading and is not tested.

**Alternatives.** Dip or peak width in B cos α (C-02).

**Standard practice.** P-8.

**Strongest reading.** At Bm the critical current at the c axis is 77% of the intrinsic peak at 90°, with a plateau over a few degrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 5c
- **Would settle it:** Ic(α) at a field off the matching condition on the same bridge, showing whether the plateau is specific to Bm.
- **Summary:** The plateau and the 3.4 to 4.4 mA comparison read correctly; "stiffness" is not separated from the width of the matching peak.

### E-05: Ic collapses in B* and corroborates R

**Claim (verbatim).** "Upon rescaling the applied field to the effective magnetic field B ∗ , all datasets collapse onto a single curve [Fig. 5(d)] using the same anisotropy parameter γ = 12. These results independently corroborate the magnetoresistivity measurements"

**Internal evidence.** Fig. 5c shows Ic maxima at 0.207, about 0.21, 0.24, 0.28, 0.41 and 0.75 T (± 0.02) for α = 0° to 75°, i.e. at Bm / cos α, with heights falling from 3.4 to about 3.0 mA. In Fig. 5d the six curves lie on each other, including the second-order feature at B* = 0.41 T. This is a different observable, measured at a different temperature (20 K against 33 K), so it is a real second line of evidence for the c-axis scaling. It is on the same bridge and the same γ = 12 is reused, so it does not determine γ independently (D-03).

**Alternatives.** Same as D-03; no new one.

**Standard practice.** P-13, P-19: a second observable; shown.

**Strongest reading.** The claim as written for one bridge, with the qualification that γ is reused.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-d
- **Summary:** Ic maxima follow Bm / cos α and collapse in B*, a second observable at 20 K; γ is reused, not re-determined.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05 (D-03, D-04)
- Registry changes made in this phase: none
