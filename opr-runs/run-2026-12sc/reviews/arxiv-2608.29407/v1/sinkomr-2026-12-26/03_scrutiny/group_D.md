# Group D: Gap symmetry and thickness evolution

### D-01: Bulk gap is anisotropic s-wave

**Check.** [C-006] reports extremely anisotropic, nodeless gaps with a maximum of 2.3 meV; [C-010] finds a gap minimum indistinguishable from zero within 0.2 meV. Clean-crystal line nodes have also been reported [C-012]; a sign-preserving, anisotropic description remains the common one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-010; C-012
- **Summary:** A fair summary of the literature, with a known dissent on nodes.

### D-02: Gap almost entirely d-wave

**Claim (verbatim).** "The fitting further reveals ∆d ≫ ∆s , suggesting the sOP is almost entirely d-wave." (p. 14; ED Fig. 4)

**Internal evidence.** ED Fig. 4d,e fits give Δd about 1.9 to 2.5 meV and Δs about 0.2 to 0.4 meV. Recomputing with the standard 2D-BTK expression [C-001], the gap function on p. 14, T = 1.3 K and the quoted Z, Γ, α gives zero-bias G/GN of 2.6 where the plotted fit reaches about 4.5 (lead d1, Z = 0.78), 2.7 versus 5.5 (d2), 2.7 versus 4.45 (e1) and 2.4 versus 4.9 (e2). For Fig. 5d (Z = 0.5, Γ = 0.2, Δ = 3) it gives 2.3 where the curve reaches about 4.0. No single rescaling of Z reproduces them (Methods Topic 1). The paper notes that absolute peak heights depend on barrier, normalization and effective temperature (p. 17); lowering the temperature to zero still leaves these four curves at 2.5 to 3.3, and the gap components come from the same fits.

**Literature.** [C-001] gives the expression used for the check.

**Alternatives.** The authors' code may use another barrier definition, normalization or extra parameter, described in the Supplementary Information, which was not supplied. That would change the numbers but must then be stated.

**Standard practice.** P-11 fails on the information in the paper. P-2: the origin of the ± values is not stated; P-10: no fit residuals or parameter correlations.

**Strongest reading.** The angle dependence of the zero-bias peak indicates a sign-changing component larger than any s component along some directions. The fitted amplitudes and "almost entirely d-wave" are not verified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4; paper: Fig. 5d; C-001
- **Would settle it:** Release of the BTK code with the exact normalization and the fitted spectra.
- **Summary:** Quoted parameters do not regenerate the plotted fits under the standard formula.

### D-03: Total gap near 2.5 meV

**Claim (verbatim).** "the value of the total gap … determined by the fits is around 2.5 meV, and is nearly independent of Z, Γ and α" (p. 14; ED Fig. 4)

**Internal evidence.** The eight s+d fits give Δd + Δs from 2.16 to 2.85 meV. Fig. 6c gives about 2.45 (31 nm) but 1.6 meV at 80 nm; the sentence concerns the angle-study fits. With Tc between 5.2 K (20 nm, Fig. 6a) and about 6 K (angle devices, p. 15), 2Δ/kBTc = 2×2.5/(0.0862×Tc) is about 10 to 11, far above the bulk value of 4.2 from point contacts [C-003]; the paper does not comment.

**Literature.** Bulk maximum gap 2.3 meV [C-006].

**Alternatives.** A barrier or normalization error in the model (D-02) would shift the fitted gap.

**Standard practice.** P-8.

**Strongest reading.** The fits give totals of about 2.2 to 2.9 meV in the 20 nm devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: ED Fig. 4d,e; paper: Fig. 6a,c; C-003
- **Would settle it:** Independent gap measurement (tunnelling) on a thin flake.
- **Summary:** Fit-dependent value with a very large, unremarked 2Δ/kBTc.

### D-04: Contradicts s± bound-state scenario

**Claim (verbatim).** "the observation of the strongest ZBCP and the absence of coherence peaks at α = 0◦ identify Fe-Se orientation as the gap nodal direction in thin flakes, directly contradicting the s±-wave ABS scenario" (p. 14)

**Internal evidence.** The paper argues that the strongest peak sits on the [100] edge, whereas bulk s± minima lie along Fe-Fe, and that the peak evolves continuously over 0 to 34 degrees (p. 14). The first argument assumes the thin-flake s± anisotropy would keep the bulk orientation, after the paper has argued that the electronic structure changes.

**Literature.** Bulk gap orientation from [C-006] and [C-010]. The fine-tuned inter-band case is treated in Supplementary Section III, not supplied.

**Alternatives.** A sign-changing s state with different anisotropy in the thin limit: exclusion rests on the missing section.

**Standard practice.** P-4.

**Strongest reading.** Angle dependence disfavours an isotropic s± state.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-006
- **Would settle it:** Supplementary Section III, or s± model fits to the angle series.
- **Summary:** The exclusion rests partly on a supplement section that was not supplied.

### D-05: Pure p-wave disfavoured

**Check.** ED Fig. 4d,e shows pronounced peaks on two orthogonal edges, which a single px or py state does not give. Domains or chiral states are not addressed, and the claim is limited to the pure case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4
- **Summary:** Two orthogonal nodal edges argue against px or py.

### D-06: Fitted and SEM angles agree

**Claim (verbatim).** "the reliability of the extracted α was confirmed by the strong agreement between the SEM results and the values extracted from the 2D-BTK fitting" (p. 15; Fig. 5c inset)

**Internal evidence.** SEM: 0, 20, 28, 34 degrees (±2) in Fig. 5b; fits: 0.04, 18.6, 25.7, 31.6. The text gives 26 for the third edge. Differences are at most 2.4 degrees, within the uncertainties.

**Literature.** Not applicable.

**Alternatives.** If the fit was started at or bounded near the SEM value, agreement is not independent; the procedure is not stated.

**Standard practice.** P-9, P-11.

**Strongest reading.** The two angle sets agree; their independence is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5b,c; paper: p. 13
- **Would settle it:** State initial values and bounds for α.
- **Summary:** Numbers agree, independence of the fit is not documented.

### D-07: Zero-bias values within Z = 0.4 to 0.6 curves

**Claim (verbatim).** "zero-bias conductances … lie within reasonable bounds of theoretical curves for 0.4 ≤ Z ≤ 0.6, consistent with typical contact variations" (p. 15; Fig. 5d)

**Internal evidence.** ED Fig. 4 fits for the same data give Z = 0.59 to 0.78 (0.83 for one further contact), mostly above the band. The standard expression [C-001] with Z = 0.4 to 0.6 gives about 2.1 to 2.4 at 0 degrees, while the plotted band spans about 3 to 5; its upper edge at Z = 0.6 is above the ceiling of that expression (about 3.3).

**Literature.** [C-001].

**Alternatives.** A different barrier definition in the authors' code.

**Standard practice.** P-11.

**Strongest reading.** The plotted points lie inside the plotted band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; paper: ED Fig. 4; C-001
- **Would settle it:** The model code.
- **Summary:** The band is inconsistent with the fitted Z values and with the standard formula.

### D-08: Thinner flakes have more d-wave

**Claim (verbatim).** "thinner flakes are characterized by a large d-wave component and a smaller s-wave component" (p. 17; Fig. 6c)

**Internal evidence.** Fig. 6c: (Δs, Δd) = (0.12, 2.33) at 15 nm, (0.65, 1.80) at 31 nm, (0.70, 0.93) at 80 nm, (2.30, 0) near 350 nm. The 31 and 80 nm spectra are not in the main or extended figures. The number of devices per thickness is not stated.

**Literature.** No independent data.

**Alternatives.** A trend in contact quality, broadening or barrier with thickness could move fitted components; the fit cannot be checked (D-02).

**Standard practice.** P-10: replication across devices is not reported.

**Strongest reading.** Within the authors' fits, the d/s ratio falls as thickness rises from 15 to 80 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 6c,d; paper: p. 17
- **Would settle it:** Spectra and fits for every thickness, on several devices.
- **Summary:** A fit-based trend from about one device per thickness, not independently checkable.

### D-09: Crossover from s-dominant to d-dominant

**Claim (verbatim).** "These results support a thickness-driven evolution from a bulk-like s-wave-dominant state toward a d-wave-dominant state in exfoliated FeSe" (p. 17; Fig. 6d)

**Internal evidence.** The thick end has Δd = 0 because no d component is fitted there (stated, p. 17). The intermediate points are the fits of D-08. The paper leaves form and critical thickness open.

**Literature.** Bulk s-dominance agrees with [C-006].

**Alternatives.** The s+d model applied to the thick flake could give a nonzero d weight; this was not tried.

**Standard practice.** P-6.

**Strongest reading.** Thick and thin flakes give qualitatively different spectra; the continuous crossover rests on the fits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 6d; paper: p. 17
- **Would settle it:** Fit all thicknesses with one s+d model and compare.
- **Summary:** Endpoint fixed by model choice and intermediate values unverified.

### D-10: Exfoliation switches pairing symmetry

**Claim (verbatim).** "Exfoliation … switches the superconducting symmetry from bulk s-wave to d-wave-dominant" (Abstract)

**Internal evidence.** Thick flake: broad maxima, G/GN about 1.3 (Fig. 3b). Thin flakes: large zero-bias peaks that depend on edge orientation (Figs. 3, 5). The zero-bias contrast and its angle dependence do not depend on the fits.

**Literature.** Bound states with orientation dependence are the accepted signature of a sign change [C-001].

**Alternatives.** Contact-regime effects (C-01) and processing damage from the Ar plasma on thin flakes are not excluded by a control (the Methods report choosing the plasma dose from a series judged on contact quality, pp. 32-33, not on whether it changes the spectral shape); a thick flake shows no peak, which argues against a purely instrumental origin.

**Standard practice.** P-6: a tier-3 claim resting on one technique, a few thin devices and no phase-sensitive or independent gap probe.

**Strongest reading.** Thin-flake edge spectra are consistent with a sign-changing gap with nodes near [100], unlike the thick flake. "d-wave-dominant" as a switched bulk symmetry is supported, not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 5c; paper: ED Fig. 4; C-001
- **Would settle it:** Scanning tunnelling spectroscopy or a second technique on flakes of the same thickness, and contacts at 45 degrees.
- **Summary:** Strong indication of a sign change in thin-flake edges; not yet established.

### D-11: Angle, field, temperature, model confirm it

**Claim (verbatim).** "The injection angle, field, and temperature dependence, along with theoretical modeling, confirm that exfoliation switches the superconducting symmetry." (Abstract)

**Internal evidence.** Angle: informative (C-08). Field: does not discriminate the suppression mechanism (C-06). Temperature: disappearance at Tc fits any superconducting feature. Modelling: plotted curves not regenerated from quoted parameters (D-02).

**Literature.** [C-001].

**Alternatives.** As for D-10.

**Standard practice.** P-6, P-11.

**Strongest reading.** The angle dependence is the one line that bears on symmetry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Figs. 4-5; paper: ED Fig. 4; C-001
- **Would settle it:** Reproducible fits and an independent symmetry probe.
- **Summary:** Of four lines offered, only the angle dependence tests symmetry.

### D-12: Broadening argues against severe inhomogeneity

**Check.** Fig. 6a,b: Γ 0.13 to 0.4 meV and widths about 0.6 to 1.2 K with no monotonic trend. The wording is limited to "severe macroscopic". Disorder or damage short of that stays open: the 12 nm midpoint of 3.4 K is below the value of about 5.5 K plotted at 13 nm in [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b; C-002
- **Summary:** Supports the limited statement; microscopic disorder is not addressed.

## Group D summary

- Verdicts: 3 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-09, D-10
- Registry changes made in this phase: none
