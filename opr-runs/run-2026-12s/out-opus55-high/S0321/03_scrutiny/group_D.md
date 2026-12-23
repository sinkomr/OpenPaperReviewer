# Group D: Longitudinal observations and interpretation (Sec. III B)

Values read from Figs. 3 and 4 cropped at 400 dpi (00_extraction.md §3). Geometry (calculation, same lattice parameters as group B): along (2−q, 0, 4−2q), |Q| = 3.88, 3.68, 3.47, 3.27, 3.06 Å⁻¹ for q = 0.1…0.5, and the reduced wave vector is |q| = 0.204, 0.408, 0.612, 0.817, 1.021 Å⁻¹. The scan is parallel to Q, so |Q| falls by 25% and the Er3+ magnetic form factor rises along it.

### D-01: LA phonon clearly identified only at q = 0.1

**Claim (verbatim).** "Owing to the rapid decrease in phonon intensity with increasing momentum transfer, the longitudinal acoustic (LA) phonon can be clearly identified only in the q = 0.1 scan." (p. 7)

**Internal evidence.** At 300 K only the q = 0.1 scan shows a strong low-energy peak (Fig. 3a). But at 650/750 K the paper itself assigns the q = 0.2 peak near 10 meV to the LA phonon (p. 8, D-06), so the LA is identified at q = 0.2 as well.

**Strongest reading.** At 300 K the LA is clearly seen only at q = 0.1; at high T it is also assigned at q = 0.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; Sec. III B p. 8 (q = 0.2 assignment)
- **Would settle it:** A statement restricting this sentence to 300 K, or a list of the LA assignments at each q and T.
- **Summary:** True at 300 K, but the paper also assigns an LA peak at q = 0.2 at high T.

### D-02: LA phonon near 3.7 meV at q = 0.1

**Claim (verbatim).** "At q = 0.1, an LA phonon is detected near 3.7 meV and partially overlaps with the first CF excitation." (p. 7)

**Internal evidence.** A peak at ≈4 meV (300 K) and ≈3 meV (650/750 K) is present at q = 0.1 (Fig. 3); Fig. 4a plots it at ≈3.7 meV with no legend entry. Calculation:
(i) The velocity implied is v = E/(ħ|q|) = 3.7 meV / (6.58×10⁻¹³ meV·s × 2.04×10⁹ m⁻¹) ≈ 2.8 km/s. The measured TA gives ≈3.4 km/s (300 K, B-01) and ≈4.5 km/s (650 K), so the assigned LA would be slower than the TA.
(ii) The paper's own DFT LA branch gives ≈6.9 meV at q = 0.1 (Fig. 4a open circles), i.e. ≈5.1 km/s.
(iii) With the paper's LA at ≈10 meV at q = 0.2 (D-06), the rise from q = 0.1 to 0.2 is 1.7× steeper than from 0 to 0.1: a convex branch, unlike an acoustic one.

**Literature.** Not applicable.

**Alternatives.** A transverse mode seen through resolution or misalignment; a low-energy optical mode; a quasielastic or first-CF wing plus a phonon.

**Standard practice.** P-14 (acoustic branches are concave down, and v_LA > v_TA in most oxides), P-28.

**Strongest reading.** A strong low-energy (≈3–4 meV) mode is present at longitudinal q = 0.1. Its assignment as the LA branch is inconsistent with the paper's DFT and with its own q = 0.2 assignment.

**Consequence (Phase 7).** The only conclusion built on this assignment is the hedged "plausible interpretation" that the first CF merges with the LA near q = 0.1 (Sec. III B, p. 8; D-12). The CF-LA conclusions for the second CF rest on the DFT LA at q = 0.3–0.5 (D-10), not on this mode, so they stand as written whatever the mode is.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4a (q = 0.1, 0.2; DFT circles); Fig. 2a (TA at q = 0.1)
- **Would settle it:** A longitudinal scan at q = 0.05–0.15 in finer steps, and a check at an equivalent zone where the LA structure factor differs.
- **Summary:** As LA, the 3.7 meV mode would be slower than the measured TA, ≈3 meV below the DFT LA, and on a convex branch; the assignment does not hold together.

### D-03: Two CF peaks at 5.3 and 12.5 meV at 300 K

**Check.** Fig. 4a (300 K): first CF ≈5.25 meV at all q; second CF 12.9, 12.7, 12.9, 12.8 and 12.5 meV. These agree with the transverse values and with [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4a
- **Summary:** Fitted 300 K energies of ≈5.25 and 12.5–12.9 meV match the stated values.

### D-04: No anomalies at 300 K; weak CF-LA coupling

**Check.** At 300 K the second-CF energies are 12.7–12.9 meV for q = 0.1–0.4 and 12.5 meV at q = 0.5 (Fig. 4a). Widths are 2.7–3.8 meV within error (Fig. 4c). Intensities rise from 1.2k to 2.0k (Fig. 4b), which is the direction the Er3+ form factor goes as |Q| falls from 3.88 to 3.06 Å⁻¹ (calculation, header). The hedged conclusion ("suggest… relatively weak") matches this null.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 (300 K)
- **Summary:** Flat energies and widths at 300 K, with an intensity rise consistent with the form factor, support weak coupling at 300 K.

### D-05: At q = 0.1 high T, the 12.5 meV CF is absent and the low-energy mode is stronger

**Check.** In Fig. 3b,c (q = 0.1) no peak is seen near 12.5 meV. The low-energy peak rises ≈2.4k above background at 650 K against ≈0.9k at 300 K, a ratio of ≈2.7. The Bose factor for a 3.5 meV mode predicts 2.1× (650 K) and 2.4× (750 K) (calculation, n+1 = 1/(1 − e^(−E/k_BT))), so the increase is roughly as expected for a phonon. The observation holds. The mode's identity as LA is judged in D-02, and the peak sits at ≈3 meV rather than 3.7 meV in the raw high-T scans.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c
- **Summary:** At q = 0.1 the 12.5 meV peak vanishes at high T and the low-energy mode grows by about the Bose factor.

### D-06: The q = 0.2 high-T peak near 10 meV is the LA phonon

**Check.** Fig. 4a gives 9.7 (650 K) and 10.1 meV (750 K) at q = 0.2, against a DFT LA of ≈10.5 meV, which agrees within ≈0.5 meV. The increased visibility is consistent with the Bose factor (≈2×). The paper's own D-01 sentence and the D-02 assignment at q = 0.1 are inconsistent with this (see there). The q = 0.2 assignment on its own is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a (q = 0.2)
- **Summary:** The 9.7–10.1 meV peak agrees with the DFT LA energy within ≈0.5 meV and grows as a phonon should.

### D-07: At q = 0.3, the first CF shifts to ≈7 meV and the second to ≈12 meV

**Claim (verbatim).** "At both 650 K and 750 K, the first CF excitation shifts upward from approximately 5.3 meV to about 7 meV. At the same time, the higher-energy excitation moves to around 12 meV." (p. 8)

**Internal evidence.** Peaks are fitted at 6.9–7.0 meV and 12.1–12.3 meV at q = 0.3 (Fig. 4a), and both are visible in Fig. 3b,c. At q = 0.2 the low peak is at 5.3–5.5 meV, so the ≈1.6 meV jump occurs between two q points. That the 7 meV peak is the shifted first CF is assumed, not shown.

**Literature.** CF scheme [C-001]: levels at 5.79 and 13.43 meV (calculated).

**Alternatives.** (i) Calculation: the excited-state transition E₂ − E₁ = 12.2 − 5.3 = 6.9 meV (7.64 meV with the levels of [C-001]), weighted by p₁/p₀ = exp(−E₁/k_BT) = 0.81, 0.91, 0.92 at 300, 650, 750 K; being q-independent it should appear at all q, so this is not decisive. (ii) Calculation: repulsion from the LA above (≈11 meV in DFT at q = 0.3) would push the first CF down, not up. (iii) A phonon near 7 meV.

**Standard practice.** P-23 (origin from Q and T dependence), P-24.

**Strongest reading.** At q = 0.3 and 650/750 K, peaks appear at ≈7 and ≈12.2 meV. The 7 meV peak's identity as a shifted first CF is not established, and an upward shift is opposite to repulsion from the LA above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c; Fig. 4a (q = 0.2, 0.3); C-001
- **Would settle it:** Scans at q = 0.25 and 0.35, and the same q in another zone, to follow the 7 meV peak and test its form-factor dependence.
- **Summary:** Peaks at ≈7 and ≈12.2 meV are seen at q = 0.3; calling the 7 meV peak a shifted first CF is unproven and its upward shift has the wrong sign for LA repulsion.

### D-08: The ≈12 meV feature at q = 0.3 is the second CF, as DFT LA intensity is weak

**Claim (verbatim).** "Based on its energy and evolution, this high energy feature is attributed to the second CF excitation because the intensity contribution of the LA phonon at this q position is expected to be very weak according to the DFT calculations." (p. 8)

**Internal evidence.** The 300 K second CF at q = 0.3 is at 12.9 meV with 1.46k intensity. The high-T feature is at 12.1–12.3 meV with 1.44–1.75k (Fig. 4b), so energy and weight are continuous with the CF, which supports the attribution. The DFT argument is weaker than stated: Fig. 5b at |q| ≈ 0.3 still shows the branch near 11 meV in mid-scale colour (≈4–6 on a 0–10 scale that saturates at |q| < 0.2), not "very weak". The calculated intensity is in arbitrary units and is not compared with the CF intensity.

**Strongest reading.** Energy and intensity continuity with the 300 K CF make the second-CF attribution reasonable. The DFT intensity argument is qualitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b; Fig. 5b
- **Would settle it:** Calculated LA intensity at q = 0.3 on the same scale as the measured counts (Bose factor included).
- **Summary:** The attribution is reasonable on continuity grounds; the "very weak" DFT LA intensity is not borne out by Fig. 5b's colour scale.

### D-09: At 750 K the second CF softens to ≈11.4 meV and the first CF disappears

**Claim (verbatim).** "At 750 K, the peak softens to approximately 11.4 meV, while the first CF excitation becomes strongly suppressed and eventually disappears." (p. 8)

**Internal evidence.** At 750 K Fig. 4a gives 11.1 meV (q = 0.4) and 10.9 meV (q = 0.5). At 650 K it gives 11.6 and 11.0 meV. "11.4" is 0.3–0.5 meV above the 750 K fits, more than the reading uncertainty. No first-CF points are plotted at q = 0.4–0.5, which agrees with the disappearance. The text also says the first CF "can still be identified at q = 0.4 for 650 K" (p. 8), but no such point is plotted in Fig. 4a.

**Strongest reading.** At 750 K the second CF is at 10.9–11.1 meV for q = 0.4–0.5, and the first CF is not fitted there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Sec. III B p. 8
- **Would settle it:** Text values taken from the fits, and the 650 K q = 0.4 first-CF point added to Fig. 4a.
- **Summary:** The fits give 10.9–11.1 meV, not 11.4, and a first-CF point mentioned in the text is not plotted.

### D-10: The second CF follows the LA dispersion, giving strong evidence of CF-LA coupling

**Claim (verbatim).** "The observed CF excitation follows a similar trend, displaying a dispersion that closely resembles the calculated LA branch. The persistence of the CF peak at high q, together with its phonon-like momentum dependence, provides strong evidence that the second CF excitation remains coupled to the LA phonon" (p. 8)

**Internal evidence.** At q = 0.3, 0.4, 0.5 (Fig. 4a): CF 12.3, 11.6, 11.0 meV (650 K) and 12.1, 11.1, 10.9 meV (750 K); DFT LA ≈11.0, 10.4, 9.0 meV. The CF runs parallel to it, 1.2–2 meV above. The q = 0.4–0.5 values (10.9–11.6 meV) equal the high-T transverse second-CF energies at every q, including q = 0.1 where no phonon is near (Fig. 2a), so only the q = 0.3 point (12.1–12.3 meV) stands out. The CF persists at high q at 300 K too (Fig. 4a,b), so persistence is no evidence of coupling.

**Literature.** C-001: internal fields shift the Er3+ levels, relevant to the q-independent drop from ≈12.8 to ≈11 meV.

**Alternatives.** (i) A q-independent, temperature-driven lowering of the second CF (Fe-order change near 670 K, or thermal expansion) with only the q = 0.3 point raised, as repulsion from the DFT LA plateau just below (≈11.0 meV at q = 0.25–0.33) would give: some coupling at one q, not a dispersion following the LA. (ii) Phonon contamination near 11–12 meV at q = 0.3 (D-08).

**Standard practice.** P-25 (model fit), P-30 (internal field).

**Strongest reading.** At 650/750 K the second CF is ≈0.7–1.3 meV higher at q = 0.3 than at q = 0.4–0.5, possibly from CF-LA interaction at q ≈ 0.3; a dispersion that "closely resembles" the LA is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 2a (high-T transverse values); C-001
- **Would settle it:** Longitudinal scans at q = 0.2–0.35 in fine steps at 650/750 K, fitted with a coupled-mode model.
- **Summary:** Only the q = 0.3 point departs from a q-independent high-T level of ≈11 meV; that is suggestive at one q, not a dispersion following the LA.

### D-11: The first CF's energy and weight vary systematically with q

**Claim (verbatim).** "This evolution suggests that the excitation does not behave as an isolated CF transition. Instead, its energy and spectral weight vary systematically with q, consistent with interactions with the LA phonon branch." (p. 8)

**Internal evidence.** At 650/750 K the first CF is plotted at only two q values: 5.3–5.5 meV (q = 0.2) and 6.9–7.0 meV (q = 0.3) (Fig. 4a). The q = 0.4 point at 650 K described in the text is not plotted (D-09). No first-CF intensities are plotted in Fig. 4b, which shows only the second CF. Two points, one of uncertain identity (D-07), cannot show a systematic variation of energy. The raw scans do show a q dependence of weight: at 650/750 K the low-energy peak is clear at q = 0.2, weak at q = 0.3 and absent at q = 0.4–0.5 (Fig. 3b,c), while at 300 K it is seen at every q (Fig. 3a). Along this path |Q| falls with q, so the Er3+ form factor would raise, not lower, the intensity.

**Strongest reading.** At high T the low-energy peak loses weight with increasing q, unlike at 300 K, which is not a form-factor effect. Its energy is known at two points only (≈5.4 meV at q = 0.2, ≈7 meV at q = 0.3), so a systematic energy variation, and the link to the LA, are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** First-CF energies and intensities at every measured q and T, plotted with uncertainties.
- **Summary:** The raw scans show the high-T low-energy peak weakening with q, but its energy is known at two points only, so a systematic energy variation is not shown.

### D-12: First CF merges with the LA near q = 0.1

**Check.** The paper calls this "a plausible interpretation". It needs the LA at ≈3.7 meV at q = 0.1 (D-02, not established) and a systematic evolution (D-11, shown for weight but not for energy). With the DFT LA at ≈6.9 meV at q = 0.1, the branch would cross the first CF (5.3 meV) below q = 0.1. No anticrossing is resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02, D-11
- **Basis:** paper: Fig. 4a
- **Would settle it:** Longitudinal scans at q = 0.025–0.15 resolving the crossing of the LA with the first CF.
- **Summary:** A hedged interpretation resting on an inconsistent LA assignment and two points.

### D-13: q-independent first-CF intensity at 300 K shows an uncoupled CF

**Check.** No first-CF intensities at 300 K are plotted for the longitudinal path (Fig. 4b shows only the second CF), so the statement has no figure behind it. Along the transverse path at 300 K, the first-CF fitted intensity rises from 1.48k to 2.54k and its width from ≈1.7 to 4.1 meV between q = 0.1/0.2 and 0.5 (Fig. 2b,c), with |Q| constant to within 2%. By the paper's own criterion that is an anomaly, and it is not discussed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 2b, 2c (300 K first CF)
- **Would settle it:** The 300 K first-CF longitudinal intensities plotted with uncertainties.
- **Summary:** The baseline is asserted without plotted data, and the transverse 300 K first CF does vary with q.

### D-14: DFT LA intensity extremely weak near the zone boundary; the 11 meV peak is the second CF

**Check.** In Fig. 5b the main branch is saturated (>10 on a 0–10 scale) up to |q| ≈ 0.2. Beyond |q| ≈ 0.3, features at ≈9–14 meV persist to |q| = 0.5 at colour ≈1–4. That is weaker, but not "extremely weak", and the units are arbitrary. Assigning the ≈11 meV peak to the second CF is still reasonable from continuity with the 300 K CF (D-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Fig. 4a
- **Would settle it:** Calculated phonon intensity at q = 0.4–0.5 in counts comparable to Fig. 4b.
- **Summary:** The assignment is reasonable, but Fig. 5b shows weak, not extremely weak, phonon intensity at 9–14 meV near q = 0.5.

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-10, D-11 (E-01, E-02, E-05)
- Registry changes made in this phase: none
