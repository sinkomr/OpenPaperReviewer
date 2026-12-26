# Group E: Spin-wave modelling and exchange couplings

### E-01: Twin domains averaged with equal weight

**Claim (verbatim).** "Pr4 Ni3 O10 also contains two orthogonal structural-twin domains that contribute to spatially averaged x-ray measurements" ... "we therefore calculate the nominal (H, H) response as an equalweight incoherent average of the two twins" (p. 5)

**Internal evidence.** Eq. (S8) and Fig. S18: for a representative parameter set the twin-averaged response has an upper branch near 60 meV close to H = -0.31 that carries weight only in the (H,-H) twin, so "the observed second magnetic branch near the SDW wave vector thus requires contributions from both twins" (S17). The populations are assumed equal; nothing in the paper measures them, and no scan in the (H,-H,L) plane is shown to test it (only (H,H,L) and (H,0,L) were measured, S8).

**Literature.** Ref. 43 [C-005] shows, in Pr4Ni3O10, two orthogonal domains with a domain-selected ARPES spot of about 15 x 15 micrometres, so domains are separable at that scale; it gives no populations. Ref. 31 [C-001] tested equal populations for LNO-1313 by measuring both the (H,H) and (H,-H) dispersions ("consistent with our hypothesis of equally populated structural twin domains") and stated similar populations for La4Ni3O10.

**Alternatives.** Unequal populations in the illuminated area (spot size not given), which would change the weight of the upper branch and could shift the fitted J2, J3 and, through the (H,H,L) L-scan, Jz; no sensitivity to it is shown.

**Standard practice.** Free the domain fraction in the fit, or measure (H,-H,L) (P-10, P-27, P-29).

**Strongest reading.** Two orthogonal domains are present in Pr4Ni3O10 crystals and must be averaged in a spatially averaged measurement; equal weight is an assumption that is tested in the cited work for other compounds and not for this crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S8, Fig. S18, S17, S8; C-005; C-001
- **Would settle it:** the fit repeated with the domain fraction free, or an (H,-H,L) scan on the same spot.
- **Summary:** Twinning is real; the equal-weight assumption is untested here and enters the fit near the SDW vector.

### E-02: J3 constrained to keep the SDW wave vector at 0.31

**Check.** From Eq. (S10) the stationarity condition d/d(delta) of J(delta,delta) = 0 gives J1 + 2 J2 cos(2 pi delta) + 4 J3 cos(2 pi delta) = 0 (Eq. S11), so J3 = -J1/(4 cos(2 pi delta)) - J2/2 = 0.67912 J1 - 0.5 J2 at delta = 0.31 (re-derived; coefficient 0.6791 confirmed). With the fitted J1 = 15.7 and J2 = 1.7 meV it gives J3 = 9.81 meV (printed 9.8). Beyond stationarity, I evaluated the single-layer exchange energy J(h,k) of Eq. (S9) on a grid at the fitted J1, J2, J3: the global minimum is at (0.31, 0.31) (J = -50.8 meV), so the constraint selects the true classical minimum for the fitted parameters. The values quoted for J3 in Figs. S18-S20 (10.189 meV at J2 = 0; the other entries follow from 10.187) differ in the third decimal, a cosmetic inconsistency (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The constraint is correctly derived and the fitted parameters place the classical minimum at (0.31,0.31).

### E-03: Fitted J1, J2, J3 and Jz

**Claim (verbatim).** "A simultaneous fit to the two nominal in-plane scans and two fixed-q∥ L scans gives J1 = 15.7(3) meV, J2 = 1.7(3) meV, J3 = 9.8(1) meV, and Jz = 15.8(6) meV." (p. 5)

**Internal evidence.** Eq. (S12) (S20): the uncertainties are "one-standard-deviation estimates from the local least-squares fit" and "do not include systematic uncertainties associated with the assumed magnetic model or data treatment". J3 is not independent: with independent errors of 0.3 meV on J1 and J2 the constraint would imply about 0.25 meV on J3, not 0.1, so the J1-J2 covariance is not negligible and is not given. The fit is to elastic-subtracted maps over 0-200 meV with a linear intensity scale; whether the MIR continuum and multimagnon component are removed from them is not stated. No chi-square or residual map is shown. The model-to-model spread of Jz is 14.8-21.4 meV (E-10) against the quoted +/- 0.6.

**Literature.** Ref. 34 [C-002], same model class for La4Ni3O10: SJ1 = 15.7 +/- 1.2, SJ3 = 10.8 +/- 0.8, SJz = 22.3 +/- 5.5 meV, with uncertainties 2-9 times the quoted Pr ones.

**Alternatives.** Parameter degeneracy (J1-J2-J3 trade-offs are visible in Fig. S19), the twin weights (E-01), and a spiral classical state used for an amplitude-modulated SDW.

**Standard practice.** Covariance or profile likelihood, residuals, and sensitivity to the fitting window and twin weight (P-3, P-4, P-10, P-21, P-27). The paper states the systematic limitation itself (S20).

**Strongest reading.** Within the stated model and its constraint, the four values are the best-fit parameters; their quoted statistical uncertainties understate the uncertainty of the exchange couplings, which the model-to-model spread puts at several meV for Jz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S12, S20, Figs. S19-S20, S23; C-002; C-009
- **Would settle it:** the full covariance matrix, residuals, and the fit repeated for a range of twin weights and fit windows.
- **Summary:** The fit values are as reported for the model; the quoted errors are statistical only and J3 is constrained, as the paper states.

### E-04: The calculation reproduces dispersion and relative intensities

**Claim (verbatim).** "The calculated response [Figs. 4(e)–(h)] reproduces both the magnetic-excitation dispersion and the relative intensity distribution along both in-plane and out-of-plane trajectories." (p. 5)

**Internal evidence.** Fig. 4 (300 dpi): along (H,0) the calculation's dominant band rises from about 45 meV at H = -0.1 to about 65-75 meV beyond H = -0.25, matching the data points (45 to 75 to 65 meV). Along (H,H) the calculated upper band peaks near 90 meV at H = -0.17 where the fitted points peak at about 83 meV, and the data show two branches near H = -0.31 that the calculation does not display as separate lines (the calculated map saturates there). The L scans: the calculated weight moves from about 70 to about 50-55 meV between L = 2 and 3.5, matching the data. The colour scales differ (data 0-1.1, calculation 0-0.3) and the calculation is linearly rescaled, so only relative intensity distributions are compared, by eye. No residual, chi-square or per-cut scale factors are given (P-10, P-17, P-22).

**Literature.** The same qualitative level of agreement is reported in Refs. 31, 34, 35 for La4Ni3O10.

**Alternatives.** Other parameter sets and models also reproduce the dispersion at this resolution (E-10), so agreement shows consistency, not uniqueness.

**Strongest reading.** The calculation is qualitatively consistent with the dispersion and the intensity trends in all four cuts; the agreement is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, S20
- **Would settle it:** residual maps and a goodness-of-fit value for each of the four cuts.
- **Summary:** The model and the data agree qualitatively in all four cuts; no quantitative measure is given.

### E-05: A sizable interlayer exchange comparable to the leading in-plane interactions

**Claim (verbatim).** "An effective spin-wave analysis yields a sizable intra-trilayer exchange coupling, comparable to the leading in-plane interactions" (Abstract; p. 5)

**Internal evidence.** Four route-independent results: the LSWT fit Jz = 15.8(6) meV against J1 = 15.7(3) and J3 = 9.8(1) (E-03); the 3x3 dimer fit Jz = 14.8 meV (profile 14.1-15.6) against J1 = 19.1, J3 = 8.2; the stripe-dimer fit Jz = 21.4 meV against J1 = 17.9, J3 = 4.5; and the qualitative 13x13 dimer comparison favouring 15 among 5, 15 and 30 meV (S21-S24). Fig. S20 shows that at J1 = 15 meV, changing Jz from 5 to 30 meV moves the dominant (H,0) feature from about 50-60 to 80-90 meV and redistributes weight along L, so the data are sensitive to Jz at this level; the measured (H,0) band at about 65-75 meV lies between. "Jz" is the effective coupling between the two outer layers across the nonmagnetic inner layer, as the paper states (S16). Order of magnitude: an interlayer coupling of the order of 15-20 meV between S = 1 moments gives a dimer-like splitting of order Jz, consistent with weight and energy changes of tens of meV across L.

**Literature.** La4Ni3O10 values of SJz = 22.3 +/- 5.5 (Ref. 34 [C-002]), SJ_perp about 20 (Ref. 35 [C-003]) and Jc' = 22(1) meV (Ref. 31 [C-001]) are of the same order, and Ref. 31 says the trilayer lies in an "intermediate-coupling regime", so all three views agree on the scale.

**Alternatives.** A different model with a smaller Jz and larger J1 or a different J2/J3 balance; the J1-Jz trade-off is not shown by a profile, and the twin weights (E-01) are assumed. The three model classes agree on 15-21 meV, which argues against a pure model artefact; the Gaussian smearing (30 meV) vs the 45-85 meV band limits what the energies alone can fix, but the L-dependent weight constrains Jz.

**Standard practice.** An independent determination (e.g., a second technique) is absent; the exchange parameters are model-dependent effective values (the paper says so, p. 6) (P-4, P-12, P-14, P-27).

**Strongest reading.** In effective spin models of three kinds the coupling between the outer layers is 15-21 meV, of the same size as the nearest-neighbour in-plane coupling (16-19 meV) and larger than J3 (4.5-10 meV). That is what "sizable" and "comparable" mean as written; the specific value is model dependent by several meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. S12, Figs. S20-S23, S20-S24; C-001; C-002; C-003
- **Summary:** Three model classes give Jz of 15-21 meV against J1 of 16-19 meV, and the data are visibly sensitive to Jz.

### E-06: Jz comparable to, and slightly larger than, J1

**Claim (verbatim).** "the effective coupling Jz is comparable to, and slightly larger than, the nearest-neighbor in-plane coupling J1" (p. 5)

**Check.** Jz - J1 = 15.8 - 15.7 = 0.1 meV with a combined statistical uncertainty of about 0.7 meV, so the two are equal within error; "comparable" holds, "slightly larger" is not established. In the other models the sign of the difference changes: Jz is below J1 in the 3x3 dimer fit (14.8 against 19.1) and above in the stripe model (21.4 against 17.9). The paper's own model-to-model spread (several meV) exceeds the difference (P-3, P-16, P-20).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. S12, S21-S24
- **Summary:** Jz and J1 are equal within error; "slightly larger" is not established and flips sign between models.

### E-07: Large Jz consistent with the 3dz2-r2 - O 2pz hybridization seen in XAS

**Claim (verbatim).** "This unusually large out-of-plane interaction is consistent with the strong Ni 3d3z2 −r2 –O 2pz hybridization resolved via XAS, suggesting that the substantial participation of this out-of-plane orbital channel supports magnetic coupling across the trilayer." (p. 5)

**Internal evidence.** B-06 shows polarization-dependent spectra that distinguish an out-of-plane channel but do not measure its hybridization strength; there is no calculation or fit linking that hybridization to Jz. The model's Jz is an effective parameter "after integrating out the middle-layer electronic states" (S16), and the paper says the metallic state means charge and itinerant effects may contribute (p. 6).

**Literature.** Refs. 31, 34, 35 and 13 describe the 3dz2-r2-based interlayer coupling as the likely origin (some from calculation); Refs. 34, 35 [C-002, C-003] describe the La4Ni3O10 SDW as itinerant, i.e. driven by Fermi-surface nesting, in which case Jz is not a superexchange of a single orbital channel.

**Alternatives.** An itinerant or nesting origin of the interlayer response; superexchange through other orbitals (3dx2-y2 via the inner layer); direct hopping. The paper itself acknowledges the itinerant possibility (p. 6).

**Standard practice.** A calculation connecting the measured orbital character to the exchange (DFT-based estimate of the interlayer superexchange), or a comparison across compounds with different apical-oxygen geometry (P-7, P-13).

**Strongest reading.** An out-of-plane orbital channel exists and Jz is sizable; the mechanism connecting them is plausible and untested here. The hedged wording ("consistent with", "suggesting") says no more than this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, S16, p. 6; C-002; C-003
- **Would settle it:** a calculation of the interlayer superexchange from the measured electronic structure, compared with Jz.
- **Summary:** An out-of-plane channel is seen and Jz is sizable; the causal link between them is not tested.

### E-08: Comparison with square-planar R4Ni3O8

**Claim (verbatim).** "The importance of this pathway is reinforced by comparison with square-planar R4 Ni3 O8 , where the absence of apical oxygen suppresses out-of-plane hybridization and the dominant magnetic exchange remains within the NiO2 planes" (p. 5)

**Internal evidence.** None beyond the citation.

**Literature.** Ref. 28 [C-007] (La4Ni3O8): "near-neighbor exchange of J = 69(4) meV" in plane; the interlayer coupling is not measured: "we anticipate that the interlayer coupling will be of order 10 meV, below our energy resolution". So the source supports in-plane dominance; the small out-of-plane coupling is assumed there and not attributed to the absent apical oxygen. R4Ni3O8 also has a different Ni filling (d8.67 against d7.33 here) and structure.

**Alternatives.** The difference in filling and magnetic structure between R4Ni3O8 and R4Ni3O10, not the apical oxygen alone.

**Standard practice.** A comparison that isolates one variable, or a calculation (P-7, P-28).

**Strongest reading.** In R4Ni3O8 in-plane exchange dominates and interlayer coupling is not resolved; this is compatible with, but does not establish, an apical-oxygen role in Jz of Pr4Ni3O10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-007
- **Would settle it:** a measured interlayer coupling in R4Ni3O8, or a calculation separating the effect of apical oxygen from that of filling.
- **Summary:** The cited work shows in-plane dominance and an assumed small interlayer coupling in a compound that differs in more than the apical oxygen.

### E-09: Intermediate-coupling regime

**Check.** Jz/J1 of about 1 is far from the strong-dimer and weak-coupling limits where the two expansions are controlled; Ref. 31 [C-001] makes the same point for La4Ni3O10 ("neither an expansion about ordered moments ... nor a strong-dimer expansion is fully controlled") and the paper states the limitation openly and tests it with the dimer models (S20-S24). I did not open Refs. 44 and 45 (bilayer Heisenberg model studies) cited for the general statement. This is a statement of a limit of the method, not of a result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An accurate and openly stated limitation, consistent with Ref. 31.

### E-10: Alternative descriptions give Jz of about 15-21 meV

**Claim (verbatim).** "These alternative descriptions yield Jz ≃ 15–21 meV, comparable to the leading in-plane interactions and consistent with the linear-spin-wave result." (p. 6)

**Internal evidence.** S21-S24: the 3x3 dimer supercell (delta = 1/3 against 0.31) gives J1 = 19.1, J2 = 2.5, J3 = 8.2, Jz = 14.8 meV from an "approximate" least-squares optimization with a profile range of 14.1-15.6 meV; the paper notes the 1/3 versus 0.31 mismatch "can bias" the parameters. The 13x13 supercell (delta = 4/13) was computed only for Jz = 5, 15 and 30 meV with J1 = 15, J2 = 0 and J3 fixed, "qualitative", with the in-plane parameters not re-optimized; the choice of 15 is the best of three. The stripe-dimer model gives J1 = 17.9, J3 = 4.5, Jz = 21.4 meV with J2a = J2b = 0 imposed. So two fitted values (14.8 and 21.4) and one qualitative comparison; the range 15-21 is the spread of these.

**Literature.** The stripe-dimer parameters for Pr4Ni3O10 (J1 = 17.9, J3 = 4.5, Jz = 21.4) are close to Ref. 31's [C-001] values for La4Ni3O10 (J1 = 16(1), J3 = 5.0(5), Jc' = 22(1)) from the same model.

**Alternatives.** The three descriptions share the same data and twin assumption, and J2 = 0 in two of three, so agreement is partly built in.

**Standard practice.** A fit with free parameters in each model class and a common figure of merit (P-4, P-10, P-12, P-21, P-27, P-28).

**Strongest reading.** Two further fitted models give 14.8 and 21.4 meV and a third agrees qualitatively with about 15 meV, so Jz of order 15-21 meV does not depend on one model; the three are not independent and the 13x13 result is not a fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S21-S24, Eq. S13, Figs. S21-S23; C-001
- **Would settle it:** the 13x13 model fitted with free parameters and compared with the others by one figure of merit.
- **Summary:** Two fitted models give 14.8 and 21.4 meV; the third value is a best-of-three qualitative choice.

## Group E summary

- Verdicts: 3 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05, E-10 (F group)
- Registry changes made in this phase: none
