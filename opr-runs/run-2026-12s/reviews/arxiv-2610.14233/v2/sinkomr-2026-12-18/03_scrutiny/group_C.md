# Group C: Weak antilocalization at T <= 10 K

Fig. 3 re-read at 300 dpi (p. 9); the 200 C, 2.5 K curve (purple) and the 10 K curve (red) of Fig. 3a were digitized from pixel positions (x axis 187 px per tesla, y axis 706 px per e2/h; calibration uncertainty about 3 %, point scatter +-0.01 e2/h). Reference files: `ref_10.md`, `ref_17.md`, `ref_18.md`, `ref_19.md`, `ref_22.md`, `ref_57.md`, `ref_58.md`, `ref_65.md`, `ref_extra_he2011.md`, `ref_extra_ngabonziza.md`.

## Calculations used in this group

1. **Amplitude check of Eq. (1).** Eq. (1) with the reported alpha and L_phi, beta = 0, evaluated with the digamma function (B_phi = hbar/(4 e L_phi^2)):
   - 200 C, 2.5 K: alpha = 1.37 (2alpha = 2.74), L_phi = 123 nm, B_phi = 0.0109 T. Eq. (1): -0.31 (0.1 T), -0.60 (0.25 T), -0.86 (0.5 T), -1.14 (1 T), -1.43 e2/h (2 T). Plotted (digitized): -0.17 (0.1 T), -0.29 (0.25 T), -0.41 (0.5 T), -0.52 (1 T), -0.58 e2/h (2 T). The ratio is 1.8 at 0.1 T, 2.1 at 0.25 T, 2.1 at 0.5 T, 2.2 at 1 T and 2.5 at 2 T. (Phase 7 re-reading of the same curve against the tick marks of the 300 dpi panel, 713 px per e2/h and 188.6 px per tesla: -0.16, -0.30, -0.42, -0.54, -0.60 e2/h at 0.1, 0.25, 0.5, 1, 2 T, so the ratio is 1.9, 2.0, 2.0, 2.1, 2.4; the two readings agree to 0.02 e2/h.)
   - 200 C, 10 K: alpha = 1.18, L_phi = 47 nm (text; Fig. 3d gives about 43 nm), B_phi = 0.0745 T. Eq. (1) gives -0.57 e2/h at 2 T; plotted -0.23: ratio 2.4; ratio 2.0-2.3 at 0.06-0.4 T.
   - Fitting Eq. (1) to the digitized 2.5 K curve (Phase 7 re-fit of an independent digitization of the left branch, 39 points, 0.05-1.95 T; the Phase 3 fit had not converged to the best beta): free alpha, L_phi and beta give alpha = 0.67 (2alpha = 1.34), L_phi = 126 nm, beta = 0.027 e2/h/T^2, rms residual 0.0025 e2/h; the same fit restricted to |B| <= 1 T gives 2alpha = 1.30, L_phi = 129 nm, and the right branch gives 2alpha = 1.29-1.33, L_phi = 127-130 nm. With L_phi fixed at 123 nm and beta free, alpha = 0.69 (2alpha = 1.38). A fit with beta forced to 0 is worse (rms 0.015 e2/h) and gives alpha = 0.52 (2alpha = 1.04), L_phi = 163 nm. At 10 K the same procedure gives alpha = 0.59 (2alpha = 1.18), L_phi = 43 nm, beta = 0.009 e2/h/T^2, rms 0.0004 e2/h. So the fitted L_phi values of the paper (123 nm; 43 nm in Fig. 3d) are reproduced to within 3 %, and the fitted 2alpha is 2.0-2.1 times smaller than the quoted 2.74 and 2.36. The fitted beta of 0.027 e2/h/T^2 is of the order of beta_q = 0.014 e2/h/T^2 from Eq. (2) with L_so = 14 nm, L_e = 8.5 nm (B_SO = 0.84 T, B_e = 2.28 T).
   - The amplitude discrepancy does not depend on beta. Evaluated at B <= 0.3 T, where beta B^2 is at most 0.09 beta, Eq. (1) with the quoted alpha = 1.37 and L_phi = 123 nm gives -0.15, -0.31, -0.43, -0.52, -0.60, -0.66 e2/h at 0.05, 0.1, 0.15, 0.2, 0.25, 0.3 T, against plotted -0.09, -0.16, -0.21, -0.26, -0.30, -0.33 (ratio 1.6-2.0). To close the gap at 0.1 T a beta of about 15 e2/h/T^2 would be needed, which would add +60 e2/h at 2 T. With the quoted alpha and L_phi and the best beta (0.30 e2/h/T^2), the rms residual over 0.05-1.95 T is 0.26 e2/h (maximum 0.37), more than ten times the plot's own point scatter (0.01-0.02 e2/h).
   - Independent check (sub-agent, Phase 4, `ref_19.md`/`ref_65.md`): with the same Eq. (1) and the published figures of [18], [19] and [65], the formula reproduces those papers' plotted fits (same prefactor alpha e^2/(pi h) with Delta-G in e2/h; C-007, C-008, C-009), and for the 100 C film (2alpha = 3.5, L_phi = 134 nm) Eq. (1) gives -1.92 e2/h at 2 T against about -0.9 plotted.
   - Conclusion of the calculation: with the paper's own Eq. (1) and axis units, the plotted curves correspond to alpha a factor of about 2 smaller than the quoted values (2alpha about 1.3 rather than 2.74 for the 200 C film at 2.5 K and about 1.2 rather than 2.36 at 10 K; reading uncertainty about +-10 %; confirmed in Phase 7 by a separate digitization and fit, above, which also reproduces L_phi). Halving the prefactor to alpha e^2/(2 pi h) reproduces the plot (-0.71 and -0.96 e2/h at 2 T for the two films, against about -0.6 and -0.9). The cause is not known (it may be a prefactor convention in the fitting code, a unit conversion, or a plotting convention); it cannot be settled without the data or the fit code.
2. **Transport field and mean free path.** B_tr = hbar/(2 e L_e^2): L_e = 8.5 nm gives B_tr = 4.6 T (agrees with the paper's 4-5 T), so the 2 T field range is 0.43 B_tr, not "well above". From the printed n and mu, L_e = hbar k_F mu/e (free carriers): 3D k_F = (3 pi^2 n)^(1/3) gives 5.2 nm (100 C), 2.5 nm (150 C), 2.3 nm (200 C), B_tr = 12-65 T; with a 2D k_F = sqrt(2 pi n t) (t = 50 nm, spin degenerate) 26.8, 11.9, 10.5 nm, B_tr = 0.5-3 T. Neither route gives the same 8-9 nm for all three films; the formula the paper used is not given.
3. **Sheet conductance and the buffer.** Film plus buffer G = 353 e2/h (100 C), about 100-127 e2/h (150, 200 C) from the printed n, mu and nominal 50 nm. A Taskin-like Bi2Te3 layer ([17], C-011: n = 4x10^19 cm-3, mu about 400 cm2/Vs at 1.5 K for a 36 nm film, about 238 e2/h, scaled to 10 nm about 66 e2/h; scaling is the review's arithmetic and not a measurement of the paper's evaporated buffer) would be about 19-65 % of the measured sheet conductance (66 e2/h against 353, 127 and 102 e2/h for the 100, 150 and 200 C films; corrected in Phase 7 from 16-50 %, which did not follow from these numbers). This is an order-of-magnitude estimate of the buffer's possible parallel share, not a measurement.
4. **Amplitude scale.** DeltaG(2 T) at 10 K, 0.23 e2/h on G = 100 e2/h is 0.23 %, comparable to the 0.2-0.3 % MR of Fig. 5 at 20 K.

### C-01: the cusp is suggestive of weak antilocalization (headline)

**Claim (verbatim).** "The magnetoresistance of all samples at T < 10 K characterized by a cusp centered around zero-field is suggestive of weak antilocalization" (Abstract)

**Internal evidence.** Fig. 3a-c show a sharp cusp in DeltaG at B = 0 for all three films at 2.5-10 K, growing on cooling, with an amplitude of 0.2-0.9 e2/h; the positive low-field MR in Fig. 2b inset (0.9 % at 9 T, 2 K; 0.3 % at 60 K) agrees. This is the standard signature of weak antilocalization. The claim is explicitly hedged ("suggestive of") and does not attribute the effect to surface states.

**Alternatives.** Bulk and buffer WAL, and interaction corrections; each also gives a cusp. They matter for the interpretation in C-06 and C-07, not for this claim.

**Strongest reading.** All three films show a WAL-type cusp at T <= 10 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c, Fig. 2b
- **Summary:** Fig. 3a-c show a WAL-type cusp in all three films, as claimed (hedged).

### C-02: HLN analysis in the strong spin-orbit limit (headline)

**Claim (verbatim).** "interpreted in the framework of the Hikami-Larkin-Nagaoka theory in the strong spin-orbit coupling limit" (Abstract)

**Internal evidence.** The functional form of Eq. (1) is the HLN form and fits the cusp shape of Fig. 3a-c (calculation 1: rms 0.0025 e2/h at 2.5 K and 0.0004 e2/h at 10 K with three free parameters, in the Phase 7 re-fit). Problems: (i) With the reported alpha and L_phi, Eq. (1) gives about twice the plotted DeltaG (calculation 1), so the fit values quoted in the text and Fig. 4a do not follow from Eq. (1) and Fig. 3 as printed; a refit of the plotted curve gives 2alpha of about 1.3 (1.2 at 10 K) and L_phi of 126 nm (43 nm at 10 K), which agree with the quoted L_phi; only alpha is off, by a factor of 2.0-2.1, and the discrepancy is already present at 0.1-0.3 T, where beta cannot affect it (calculation 1). (ii) The fit runs to 2 T with three free parameters (alpha, B_phi, beta), whereas [18], [19] and [65] fit up to 0.2-0.3 T only (C-007, C-008, C-009); the paper's own B_tr of 4-5 T makes 2 T not "well above" (calculation 2), and L_e cannot be reproduced from the printed n and mu. (iii) L_so (11-17 nm) is of the order of L_e (8-9 nm), at the edge of the diffusive condition L_so >> L_e; the source [10] could be read only at abstract level (C-014), so this validity statement rests on the standard form of the theory as the review recalls it and is marked as such. (iv) beta is free, so alpha, L_phi and beta are correlated (calculation 1: L_phi is 126 nm with beta free and 163 nm with beta forced to zero). (v) No uncertainties on alpha or L_phi, no field-angle dependence.

**Literature.** [18] (C-008) separates 2D from 3D WAL by tilting the field and subtracting the in-plane curve, and fits at B sin(theta) <= about 0.2 T; [19] (C-007) fits 0.1-0.3 T with only alpha and L_phi free; [10] was not read in full (C-014). The paper cites [59] and [18,60] for the form it uses.

**Alternatives.** Bulk WAL, WAL from the Bi2Te3 buffer, interaction corrections; none is separated (see C-06, C-07).

**Standard practice.** WAL claims about topological surface states are accompanied by field-angle dependence and fits restricted to the low-field range where the HLN form is valid, with parameter uncertainties (P-26, P-27).

**Strongest reading.** The cusp is described by an HLN-form curve with L_phi of about 126 nm at 2.5 K (the quoted 123 nm is reproduced) and a strong spin-orbit (negative-alpha) form; the quoted alpha (hence 2alpha) is about twice what the printed equation and figure give, while the quoted L_so of 16.54 nm agrees with the beta of the plotted 2.5 K curve (D-04), and the strong-spin-orbit-limit application is not tested for validity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 3a, p. 10; C-007; C-008; C-009
- **Would settle it:** the fit code or the digitized data with alpha, L_phi, beta uncertainties, restricted to |B| <= 0.3 T, plus the field-angle dependence.
- **Summary:** The HLN form fits the cusp shape, but Eq. (1) with the quoted alpha and L_phi gives about twice the plotted amplitude, and the fit runs to 2 T with a free beta.

### C-03: alpha = 0.5 per channel, N = 2alpha

**Check.** [18] uses alpha = -0.5 per symplectic channel with N = 2|alpha| (C-008); [19] uses alpha = +1/2 per valley (C-007). The paper's convention agrees with these two (sign convention differs only). [61] (Suzuura and Ando) was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Summary:** [18] and [19] use the same per-channel alpha of one half.

### C-04: L_e of 8-9 nm and B_tr of 4-5 T, well above 2 T

**Check.** The formula for L_e is not given. A free-carrier estimate from the printed n and mu gives 2.3-5.2 nm (3D) or 10.5-26.8 nm (2D), different for each film, against the paper's single 8-9 nm (calculation 2). The paper's own B_tr of 4-5 T is only about twice the 2 T fit range. The value is not reproducible from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 2e, 2f
- **Would settle it:** the L_e formula and inputs.
- **Summary:** L_e = 8-9 nm for all films is not reproduced from the printed n and mu, and 2 T is only about 0.4 B_tr.

### C-05: the 100 C film has the longest L_phi, 134 nm at 2.5 K

**Check.** Fig. 3d: 100 C about 134 nm, 150 C about 133 nm, 200 C about 123 nm at 2.5 K (reading +-3 nm); the quoted 134 nm and 123 nm agree. The differences between 100 and 150 C are below the reading uncertainty, and no uncertainty on L_phi is stated; the 200 C film differs by 8 %. The absolute value depends on the fit (calculation 1: 126-163 nm for the 200 C film depending on beta), which is dealt with under C-02. As a statement of the plotted values, it holds. The text's "47 nm at 10 K" for the 200 C film is about 43 nm in Fig. 3d and about 40 nm in Fig. 4b.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Fig. 3d shows 134 nm (100 C), about 133 nm (150 C) and 123 nm (200 C) at 2.5 K, differences small and without uncertainties.

### C-06: the 100 C film has the largest 2alpha, about 3.5 (headline)

**Claim (verbatim).** "the 100 °C annealed sample exhibits a significantly higher 2α of approximately 3.5 at the same temperature." (p. 10)

**Internal evidence.** Fig. 4a: 2alpha at 2.5 K is about 3.5 (100 C), 2.84 (150 C), 2.74 (200 C), and the 100 C curve stays above the others to 10 K (3.08 against 2.24-2.36). The ordering is supported by the amplitude of Fig. 3: DeltaG(2 T) is about -0.9 (100 C) against -0.58 (200 C). The absolute values are not: calculation 1 gives 2alpha of about 1.3 for the 200 C film from Eq. (1) and the plot, and the 100 C Eq. (1) amplitude is twice the plotted one. No uncertainty is given, so the difference between 2.74 and 2.84 (and whether 3.5 against 2.8 is "significantly higher") cannot be judged. Second, the meaning of 2alpha as a number of coherent surface channels is not established: the 100 C film has the largest carrier density (5.5x10^20 cm-3), the largest conductance (about 350 e2/h) and a similar thickness, so a larger bulk contribution is expected; a field-angle dependence was not measured; [57] (C-012) finds a 3D bulk residual in SnTe films and that after subtracting it the 2D part gives alpha = 0.51; [58] (C-013) finds the WAL entirely bulk in doped SnTe nanoplates; [18] separates 2D and 3D by tilting (C-008) and finds 2|alpha| of 0.7-1.0. A parallel Bi2Te3 buffer layer is a further channel (calculation 3; [17], C-011: ohmic interface, no separation of the buffer's WAL).

**Literature.** [19] gives 2alpha of 2.2-3.4 at 2 K for 10^20 cm-3 films (C-007), [65] 3.3 at 2 K falling to about 1 at 6-10 K (C-009), [22] 2.8 at 1.6 K (abstract only, C-010), [18] 0.7-1.0 (C-008). The paper's 2.2-3.5 are inside the range of the first three, at 2 K.

**Alternatives.** Bulk WAL; buffer WAL; the prefactor factor of 2 of C-02; different L_phi/alpha correlation.

**Standard practice.** Counting channels from alpha requires 2D character to be shown (field-angle dependence or thickness series), the low-field fit and a stated uncertainty on alpha (P-26, P-27).

**Strongest reading.** The 100 C film has the largest WAL amplitude of the three, and the fitted alpha values quoted (2.2-3.5) are in the range of the literature at 2 K; their value as a number of surface channels is not established, and the quoted absolute values are not reproduced from the plotted data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, c, Fig. 4a, Eq. 1; C-007; C-008; C-009; C-012
- **Would settle it:** the fit values with uncertainties from |B| <= 0.3 T and the angle dependence of the magnetoconductance for each film.
- **Summary:** The 100 C film has the largest WAL amplitude, but the quoted 2alpha is about twice what Eq. (1) and Fig. 3 imply and is not shown to count surface channels.

### C-07: lower disorder gives more independent channels in the 100 C film

**Claim (verbatim).** See the registry (p. 10; Fig. 4a caption).

**Internal evidence.** No measurement of the proposed mechanism is offered (the Hall mobility, below, is the only related quantity). The paper's own narrative gives the 100 C film the lowest structural order (Fig. 1b: multiple orientations) and a Te-rich composition (A-10), yet the text calls it "lower disorder" and the Fig. 4a caption explains the same result by "weaker coupling between the Dirac-valley transport channels"; two different explanations are given for one observation. The Hall mobility is highest in this film (31 against 16 cm2/Vs), which is evidence of lower scattering, but the same film has the highest carrier density, so a larger bulk contribution to alpha is an equally available explanation (C-06). No field-angle data, no thickness series. The one opened source that relates the two quantities reports the opposite trend: in the SnTe films of [19] 2alpha decreases as L_phi increases (its Fig. 4b), which its authors attribute to stronger valley coupling at longer L_phi (C-007), whereas the 100 C film here has both the larger 2alpha and the longer L_phi; that source is a different growth and a different regime, so this is not a contradiction, but it removes the support the sentence might have drawn from the literature.

**Alternatives.** More bulk WAL; smaller share of a parallel buffer channel; a different L_phi/alpha correlation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 2e, 2f, Fig. 4a, p. 10; C-007
- **Would settle it:** field-angle dependence and a thickness series for the three films.
- **Summary:** The "lower disorder" explanation is asserted, conflicts with the paper's own structure and composition data, and has a bulk-contribution alternative; no stated conclusion depends on it.

### C-08: theoretical maximum 2alpha of 8 for two surfaces of four cones

**Check.** [65] states eight channels (|alpha| = 4) for (111) films (C-009), as the paper says. [19] (C-007) states a maximum 2alpha of 4, not 8, at hole densities and Fermi energies like the paper's; the factor 8 holds only for low Fermi energy with no bulk carriers. [66] was not opened. The paper's phrase "SnTe hosts four Dirac cones on each high-symmetry surface" matches [65] for (111) only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-009
- **Summary:** [65] supports 8 for (111); [19] gives 4 at the paper's hole density.

### C-09: the 2alpha values are comparable to those reported for SnTe films

**Check.** At 2 K: [65] 3.3 (C-009), [19] 2.2-3.4 (C-007), [22] 2.8 at 1.6 K (abstract only, C-010): comparable to 2.7-3.5. [65] gives about 1 at 6-10 K (|alpha| of 0.45-0.52) against 2.2-3.1 here at 10 K; [18] gives 0.7-1.0 (C-008). The comparison holds at 2 K only and depends on the prefactor question (C-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008; C-009; C-010
- **Summary:** Comparable at 2 K to [19], [65] and [22]; not at 6-10 K and not to [18].

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (C-01, C-03, C-05 Supported; C-02, C-06, C-08, C-09 Partially Supported; C-04, C-07 Unsupported)
- Claims that other groups depend on: C-02, C-05, C-06
- Registry changes made in this phase: none
