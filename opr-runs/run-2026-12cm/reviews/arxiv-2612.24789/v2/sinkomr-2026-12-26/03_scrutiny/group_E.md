# Phase 3: Group E: Pinning and uniformity

### E-01: Pinning 98.40(3) % over about 7000 sites

**Claim (verbatim).** "we measure a pinning fidelity of 98.40(3) % per 1 s exposure across a region of about 7000 lattice sites" (Abstract)

**Internal evidence.** Fig. 3(c) and Fig. S4. The region (6729 sites) is chosen where the pinning fidelity is within one point of the central value, so the quoted average is over a region selected by the quantity averaged. The radial profile in Fig. S4(c) is flat at about 0.98 to 0.99 out to 46 sites and falls beyond 50, so a modest change of threshold would move the region edge, not the plateau value.

**Literature.** No outside source is needed.

**Alternatives.** Reconstruction errors lower, not raise, the apparent pinning. Identical errors in all exposures would not affect it.

**Standard practice.** Bootstrap over shots; one error bar, statistical only (P-3). The region definition is disclosed (P-7).

**Strongest reading.** As written, for dilute samples.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), Fig. S4
- **Summary:** Flat radial profile supports the value and the region size.

### E-02: Loss 0.83 % and hopping 0.77 % per exposure

**Claim (verbatim).** "Over this region we find a pinning fidelity of 98.40(3) % per exposure, the remainder divided between loss at 0.83(3) % and hopping at 0.77(2) %" (Sec. III B)

**Internal evidence.** These are counts of changed sites, so they include reconstruction errors. The paper's own numbers: loss + 2×hop = 2.37 % (equal to δ(1) = 2.35 % after normalisation), while the fit of SI S.V C gives the physical change rate p = 2.01(5) %. The difference, 0.36 %, is twice the reconstruction error rate of 0.18 %. If errors split evenly into false disappearances and appearances, about 0.18 of the 0.77 % "hopping" is spurious, giving a physical hop rate near 0.6 % and pinning near 98.6 % (calculation from the paper's numbers).

**Literature.** No outside source is needed.

**Alternatives.** Spurious hops from misreads, quantified above.

**Standard practice.** Rates should be quoted as apparent, or corrected with the measured F (P-15).

**Strongest reading.** The apparent rates are as quoted; the physical hop rate is lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S.V B-C
- **Would settle it:** Loss and hop rates corrected with the fitted reconstruction error.
- **Summary:** Apparent hop rate includes reconstruction errors that the SI itself quantifies.

### E-03: 89.7 % on initial site at exposure 8

**Check.** Read as written, "still on their initial site in the eighth" differs from the SI definition, "stayed on their initial site in every exposure up to it". 0.984^7 = 0.893. The SI definition is the one plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III B; SI S.V B
- **Would settle it:** Align the wording with the SI definition.
- **Summary:** Main-text wording differs from the SI definition of the plotted fraction.

### E-04: Near-magic tilt makes the shift nearly uniform

**Check.** Lis et al. find a first-order magic condition at about 17° for this transition in 759 nm tweezers [C-003]; the group's earlier work used the same idea for 174Yb at another angle [C-006]. The calculation for this lattice is not shown, and operation is at 15°; the plateau in Fig. S4 and the contrast with Fig. 4(c) support near-uniformity (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. S4
- **Summary:** Established magic angle plus an observed large uniform region.

### E-05: 15° gives highest pinning

**Check.** No scan over field angle is shown (P-7). Nothing else depends on 15° being the exact optimum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Plot of pinning fidelity and region size against field angle.
- **Summary:** The angle scan is asserted, not shown.

### E-06: Near-uniform shift maximises pinning everywhere

**Claim (verbatim).** "In this near-magic condition, the calculated light shift is nearly uniform across the cloud, so a single optical pumping frequency can maximize the pinning fidelity everywhere." (Sec. IV)

**Internal evidence.** Atoms are visible over the cloud (Fig. 1(c)), but Fig. S4(c) shows the near-magic pinning fidelity falling from about 0.98 to 0.97, 0.93, 0.84 and 0.74 at 50, 54, 58 and 62 sites, and Fig. S4(a) shows red sites outside the ellipse.

**Literature.** No outside source is needed.

**Alternatives.** The fall-off may come from the Gaussian envelopes of the lattice (≈40 µm waist) and Raman beams, or from residual shift at 15° against 17°; none is separated.

**Standard practice.** State the region over which "everywhere" holds (P-11).

**Strongest reading.** Pinning is uniform over about 7000 sites, not over the whole cloud; the sentence's "everywhere" is too broad.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(a,c)
- **Would settle it:** Calculated light-shift map at 15° compared with the radial fall-off.
- **Summary:** The paper's own radial profile falls beyond about 50 sites.

### E-07: Non-magic region of about 700 sites

**Check.** Fig. S4(b,c): 664 sites, plateau 0.945 to 0.967 and a sharp fall at 22 sites. The SI statement that fidelity falls one point below the central value at the edge does not visibly hold here (0.948 at 18 sites against 0.945 at the centre), which does not affect the numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(b,c)
- **Summary:** Values agree with Fig. S4 within reading error.

### E-08: Factor of ten attributed to the near-magic condition

**Claim (verbatim).** "This quantifies the benefit of the near-magic condition" (Sec. IV)

**Internal evidence.** The two runs differ in more than the field angle: all lattice polarizations rotated, molasses instead of RSC plus CSC after preparation, 50 ms MOT load against 60 to 150 ms, slightly different trap frequencies and a different network trained partly on simulations.

**Literature.** No outside source is needed.

**Alternatives.** The ring images at three optical-pumping frequencies (Fig. 4(c)) and the molasses control showing atoms across the lattice show that the light shift limits the cooled region. They support the mechanism; the exact factor may carry the other differences. Only the 90° orientation is compared.

**Standard practice.** Vary only the field angle at fixed polarization (P-6).

**Strongest reading.** The light shift limits the region in this non-magic configuration to far below the near-magic one; the factor of ten is for that one configuration pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, SI S.I
- **Would settle it:** Region size against field angle with all other settings fixed.
- **Summary:** Mechanism shown; the two configurations differ in several settings.

### E-09: Cooling follows contours of light shift

**Check.** Fig. 4(c) shows a filled centre, then growing rings as δ rises, as expected for an elliptical light-shift profile. A 1.6 MHz span over the rings is about 9 linewidths of 182 kHz; "tens of linewidths" across the larger lattice region follows by extrapolating a roughly quadratic profile.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** Rings move outward with detuning as predicted.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-07
- Registry changes made in this phase: none
