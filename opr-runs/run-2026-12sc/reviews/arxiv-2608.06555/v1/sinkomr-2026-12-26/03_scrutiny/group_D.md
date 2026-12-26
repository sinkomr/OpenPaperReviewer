# Group D: Negative refraction

### D-01: Positive and negative refraction

**Claim (verbatim).** "demonstrate both positive and negative refraction" (Abstract)

**Internal evidence.** Positive refraction is clear (Figs. 2, 3). Below Tc at 13.3-15.3 mT, Fig. S9 J-L show a single strong peak at negative k_x in the covered region, and the fronts in Fig. S8 J-L are visibly tilted the other way. But Fig. S7 E,F, the same device above Tc at 13.3 and 14.3 mT, also show oblique fronts of the same sense in the covered region, weaker and apparently finer; they are not analysed or mentioned. The sign of k_perp comes from assuming k_parallel keeps the incident sign, since a static contrast map cannot tell k from −k. No temperature sweep is shown at these fields.

**Literature.** Negative refraction for this geometry is predicted theoretically in a companion preprint, which is theory and not opened beyond its abstract and introduction; not relied on.

**Alternatives.** Oblique fringes from other modes, edge-excited waves or beating between waves, which occur above Tc too. The below-Tc fronts are stronger and coarser, which favours a superconductor-dependent origin, but the above-Tc control is not compared quantitatively.

**Defence.** Below Tc, Fig. S9 J-L show one dominant peak whose k∥ matches the incident one at three fields (Fig. 4E). A rough Fourier transform of the rendered S7 E,F maps made in Phase 7 finds no single dominant peak and peaks 3-7 times weaker than below Tc, though one component at 14.3 mT has a matching k∥. The paper itself does not analyse S7, the incident peak at these fields is faint, and the model gives a far smaller negative k⊥ than measured (D-03), so the assignment is likely but not closed.

**Standard practice.** Fourier analysis of the above-Tc control at the same fields and a temperature series at 13.3 mT (P-5, P-6, P-16).

**Strongest reading.** Positive refraction is established; below Tc at high field the covered region shows fronts whose k_perp is negative if they are the refracted wave.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4D-E, S7E-F, S8J-L, S9J-L
- **Would settle it:** Temperature series across Tc at 13.3 mT with FFTs: the negative-k_perp peak should move continuously with λ_L and be distinct from the above-Tc structure.
- **Summary:** Negative refraction rests on a mode assignment; above-Tc oblique fringes are not addressed.

### D-02: Sign change with frequency

**Check.** Figs. 4A-C and S8/S9 show the dominant covered-region fronts rotating from positive to negative k_x as field rises and fESR falls. The observation of the fringe orientation is direct; its reading as the refracted wave is D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4A-C, S9
- **Summary:** Fringe orientation flips, visible in maps.

### D-03: Geometric analysis reproduces negative refraction

**Claim (verbatim).** "For the field and frequency of Fig. 4C, this geometric analysis reproduces the observed negative refraction of the spin-wave vector (Fig. 4D)." (Sec. V, p. 5)

**Internal evidence.** In Fig. 4D the model's refracted vector is about (k⊥, k∥) = (−0.08, 0.38) rad/µm. The measured vector at this setting (13.3 mT, 2.38 GHz) is about (−0.72, 0.41) in Fig. 4E and (−0.75, 0.42) in Fig. S9J. The sign agrees; the measured |k⊥| is about nine times the model's. The model's incident vector (0.38, 0.38) also differs from the measured (0.47, 0.39). All values are read from the figures. Fig. 4D uses λ_L = 0.4 µm, which is not fitted to these data (Fig. S2B gives about 0.28 µm at 4.4 K), and states no anisotropy values.

**Literature.** Negative refraction from hyperbolic contours is standard reasoning; ref. [43] is not opened.

**Alternatives.** Another λ_L or anisotropy may close the gap; this was not tested, since the model was not re-implemented.

**Standard practice.** Compare model and measured vectors at the same setting and over all of Fig. 4E (P-4, P-17).

**Defence.** The sentence says negative refraction is reproduced, and a negative k⊥ is. That supports the qualitative mechanism only; the paper shows no quantitative comparison.

**Strongest reading.** The model, with chosen parameters, has a negative-k⊥ solution at the Fig. 4C setting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4D-E; Fig. S9J; Fig. S2B
- **Would settle it:** Overlay predictions on Fig. 4E using one independently fixed λ_L and B_u.
- **Summary:** Model reproduces the sign only: its k⊥ is about −0.08 rad/µm against about −0.72 measured.

### D-04: Group velocity stays positive

**Check.** Follows from the gradient of the computed contour (Fig. 4D) and the requirement that energy leaves the interface; it is a model statement, consistent with signal deep in the covered region. Not measured, and not claimed to be.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D
- **Summary:** Correct consequence of the model.

### D-05: Conservation at all frequencies

**Claim (verbatim).** "For all frequencies, we observe that the component of the wave vector parallel to the interface is conserved, whereas the perpendicular component changes from positive to negative as we lower the frequency" (Sec. V, p. 5; Fig. 4E)

**Internal evidence.** Fig. 4E pairs share k_parallel to about marker size where pairs are identifiable, and k_perp goes from positive to negative at the lowest frequencies. It is not monotonic: at 11.16 mT (Fig. S9H) the marked covered-region peak is near (0.8, 0.53), with larger k_perp than the incident (0.55, 0.52), unlike its neighbours. The 12.2 mT point cannot be determined (Fig. S9I, as stated). No error bars in Fig. 4E.

**Literature.** None needed.

**Alternatives.** Picking a different peak at 11.16 mT would change the trend; several peaks are present.

**Standard practice.** Error bars and a stated selection rule (P-7, P-14, P-16). Since k_parallel is used to fix the sign, peaks should be reported before that choice.

**Strongest reading.** k_parallel agreement holds for the chosen peaks, and the sign of k_perp changes overall, with at least one outlier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E; Fig. S9H
- **Would settle it:** Report all peaks with uncertainties.
- **Summary:** Holds for chosen peaks; one outlier breaks the stated trend.

### D-06: Superconductor tunability enables negative refraction

**Claim (verbatim).** "These results highlight that the tunability of superconductors enables realizing negative refraction or other non-conventional spin-wave optical effects." (Sec. V, p. 5)

**Internal evidence.** In Fig. 4 temperature is fixed at 4.4 K; the sign change is obtained by changing field and frequency. No data show the superconductor being tuned from positive to negative refraction.

**Literature.** None.

**Alternatives.** Field and frequency change the bare dispersion as well.

**Standard practice.** A temperature-driven sign change would show it (P-9).

**Strongest reading.** With the superconductor present, field-frequency tuning reaches a negative-k_perp regime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption
- **Would settle it:** Sweep temperature at fixed field and show the sign change.
- **Summary:** Sign change was tuned by field and frequency, not by the superconductor.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
