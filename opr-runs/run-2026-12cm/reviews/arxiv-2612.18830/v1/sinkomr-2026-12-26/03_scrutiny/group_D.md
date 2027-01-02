# Group D: adsorption kinetics and relaxation fits

### D-01: diffusion control

**Claim (verbatim).** "During initial adsorption, surface pressures increased approximately proportionally to the square root of time, consistent with diffusion-controlled adsorption" (Results, p. 13)

**Internal evidence.** One example (KBG, 20 °C) shows π against √t from 2 to 18 s (Supp. Fig. 12a); the inset bends. π is already ≈13 mN/m at 2 s, and Ext. Data Fig. 4 shows values up to ≈25 mN/m at 2 s. A line with a large intercept is not proportionality. No k_d, c, t_c or diffusion coefficient is reported for the other curves.

**Literature.** Ref. 5 could not be opened [C-015]. The Ward and Tordai abstract concerns the amount of solute diffusing to the surface and concludes, for the data it analysed, that even fast tension changes were barrier-controlled [C-013]. It does not state a √t law; that short-time law is the reviewer’s background knowledge, not checked here.

**Alternatives.** π = k√t for Γ(t) holds only when π is proportional to Γ, in the dilute limit; at 13–25 mN/m the equation of state is nonlinear, and early adsorption may be over before the first point.

**Standard practice.** Compare fitted slopes with the Ward–Tordai prediction using the known diffusion coefficient from DLS, at lower concentration (P-19).

**Strongest reading.** π rises quickly in the first seconds. Authors’ reply: Eq. 12 allows an intercept and the inset is near-linear for 2–18 s; this does not test transport, though low-temperature curves that start near zero (Ext. Data Fig. 4) may be closer to the dilute limit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 12a; Ext. Data Fig. 4; C-013
- **Would settle it:** Report k_d, c, t_c for all curves and test against Ward–Tordai with the DLS diffusion coefficient.
- **Summary:** π is already high at 2 s and no transport test is made.

### D-02: goodness of fit

**Claim (verbatim).** "The model successfully described temperature-dependent adsorption curves of all six pulses" (Results, p. 13)

**Internal evidence.** The paper shows one residual trace (RMSE 0.088 mN/m, Supp. Fig. 12f). It says R² and RMSE were used to assess fits (p. 32) but gives none for the other 41 protein–temperature combinations, and Fig. 4 shows parameters, not fitted curves.

**Literature.** No outside source needed.

**Alternatives.** A sum of two stretched exponentials with six free values per curve fits most smooth monotonic curves; a low residual would not identify the model.

**Standard practice.** Overlay every fit on data and give R²/RMSE (P-8, P-20). Extended Data Fig. 4 shows late upturns (for example PBG at 60 °C) that need checking.

**Strongest reading.** The example curve is fitted closely.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 12; p. 32
- **Would settle it:** Fit overlays, residuals and RMSE for all 42 curves.
- **Summary:** Only one of the 42 fits is shown.

### D-03: time scales

**Claim (verbatim).** "for all, β-relaxation occurred over tens to hundreds of seconds, whereas α-relaxation occurred over thousands of seconds" (Results, p. 14, Fig. 4a,d)

**Internal evidence.** Fig. 4a,d: ln τ_β 3.6–5.35 (≈37–210 s), ln τ_α 8.2–9.3 (≈3.7×10³–1.1×10⁴ s). Both are bounded by construction: τ_β > 10 s and τ_β < τ_α < 10,800 s (Supp. Table 2). LG at 5 °C sits at the upper bound (ln 10800 = 9.29).

**Literature.** None needed.

**Alternatives.** With a 10,800 s record, a τ_α of several thousand seconds is weakly constrained; a logarithmic or unsaturated tail would also be assigned such a time.

**Standard practice.** Profile likelihood on τ_α, or longer records (P-9, P-20).

**Strongest reading.** The fit, under these bounds, returns two separated time scales.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,d; Supp. Table 2
- **Would settle it:** Refit with bounds removed and with a longer record.
- **Summary:** Values are fit outputs inside imposed bounds, one at the limit.

### D-04: Arrhenius and VFT

**Claim (verbatim).** "a stretched-exponential adsorption model was developed based on fast β-relaxation involving local rearrangements, with an Arrhenius-type temperature dependence of its relaxation time, and slower α-relaxation involving collective structural rearrangements, with Vogel–Fulcher–Tammann (VFT)-like behavior" (Introduction, p. 4)

**Internal evidence.** The fit penalizes departures from Arrhenius and VFT forms, forces both times to fall with temperature and confines T0 to −10…5 °C (pp. 31–32, 62). In Supp. Fig. 12d,e the points lie on the curves with no visible scatter. The KBG VFT values are B = 5.12 K, T0 = 271.13 K: τ_α goes from ≈8.8×10³ s at 5 °C to ≈4.6×10³ s at 60 °C, and only from ≈5.3×10³ to 4.6×10³ s between 20 and 60 °C. D = B/T0 ≈ 0.019 (calculated). The Arrhenius E_act is 6.0 kJ/mol.

**Literature.** Johari and Goldstein report secondary-relaxation activation energies of 5–12 kcal/mol (21–50 kJ/mol) in molecular glasses [C-011]; Cangialosi describes the main relaxation as super-Arrhenius [C-010].

Across Fig. 4a all six τ_α change by at most about 1.25-fold from 20 to 60 °C. E_act differs by protein: from the end points in Fig. 4d it is near zero for PPG, about 6–11 kJ/mol for BBG, KBG and PBG, and about 24 kJ/mol for LG (calculated), so only the last reaches the molecular-glass range.

**Alternatives.** The temperature laws are inputs of the fit. A weakly temperature-dependent kinetic step (transport, barrier crossing) gives similar times; water viscosity, recalled and not checked here, falls about threefold over 5–60 °C.

**Standard practice.** Fit each temperature independently and then test which law describes the times (P-7, P-9, P-16).

**Strongest reading.** The sentence describes how the model was built, and the paper states the constraints (pp. 31–32; Supp. Table 2). That narrower statement holds: a two-mode model with these imposed forms was built and fits the one curve shown. It does not show that the modes are β and α rearrangements or that the data follow these laws, although the Results present the trends as findings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 31–32, 62; Fig. 4a,d; Supp. Fig. 12d,e; C-010; C-011
- **Would settle it:** Unregularized, temperature-by-temperature fits with profile-likelihood uncertainties, compared against Arrhenius for both times.
- **Summary:** The model was built as described, but the β/α identification and temperature laws are not shown; the laws were imposed, and fitted α times barely change above 20 °C.

### D-05: exponent range

**Claim (verbatim).** "Fitted exponents of both relaxation processes were predominantly between 0 and 1, indicating stretched-exponential kinetics" (Results, p. 14, Fig. 4b,e)

**Internal evidence.** Fig. 4b,e: most points lie between 0.5 and 1.0. Exceptions: n_α ≈ 1.25–1.47 at 10 °C for LG, MBG, PPG and 1.39 at 5 °C for PPG; n_β ≈ 1.3, 1.7 (PBG, 50 and 60 °C) and ≈0 (PPG 60 °C, where b = 0).

**Literature.** None needed.

**Alternatives.** Not applicable to the descriptive statement.

**Standard practice.** Bounds 0 < n < 2 were imposed (P-20).

**Strongest reading.** Most fitted exponents are below 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,e
- **Summary:** "Predominantly" matches the plotted values.

### D-06: only exception

**Claim (verbatim).** "The only exception was PPG at 5 and 10 °C, where the α-relaxation exponent approached 1.5." (Results, p. 14)

**Internal evidence.** Fig. 4b (300 dpi): at 10 °C n_α ≈ 1.31 for LG and ≈ 1.25 for MBG, besides PPG ≈ 1.47. LG has a/(a+b) ≈ 0.16 there. Fig. 4e also has PBG n_β ≈ 1.3–1.7 at 50–60 °C.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-12, P-13.

**Strongest reading.** PPG has the largest n_α; LG and MBG also exceed 1 clearly at 10 °C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,e, p. 12
- **Would settle it:** List all exponents above 1 with uncertainties.
- **Summary:** LG and MBG also exceed 1 at 10 °C.

### D-07: glass versus gel from exponents

**Claim (verbatim).** "Such behavior is consistent with a broad distribution of relaxation times and heterogeneous interfacial dynamics characteristic of glass-forming systems, rather than the compressed-exponential relaxation observed in gels" (Results, p. 14)

**Internal evidence.** The inference is: stretched (n < 1) means glass-forming, compressed (n ≈ 1.5) means gel. The fitted function describes the rise of π during adsorption, not a relaxation or correlation function of a formed film.

**Literature.** Compressed exponentials were reported for f(q,τ) of fractal colloidal gels [C-002] and derived for micro-collapsing gels [C-003]; neither says that gels in general are compressed or that stretched kinetics implies a glass. Ref. 29, cited for the n ≈ 1.5 criterion, is a gas-sorption scattering study with no relaxation content [C-001]. The paper’s ref. 12 finds stretched relaxation at protein interfaces and attributes it mainly to momentum transfer between bulk and interface, calling them disordered viscoelastic solids [C-004].

**Alternatives.** Stretched rises also come from parallel adsorption and rearrangement steps, a spread of barriers, electrostatic or steric adsorption barriers, polydisperse mixtures (these are multi-protein extracts) and gel-forming films. None is excluded.

**Standard practice.** A measurement that separates gel from glass, such as interfacial rheology with a gel-point analysis [C-012] or relaxation against waiting time (P-21).

**Strongest reading.** The adsorption curves can be parametrized with mostly sub-unity exponents. Authors’ reply: the sentence says only "consistent with", and ref. 12 links stretched relaxation to structural heterogeneity. Consistency does not exclude a gel, and the Discussion uses the result to support a glass over one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 13; C-001; C-002; C-004
- **Would settle it:** Interfacial shear and dilatational rheology (frequency sweeps during film growth, step-strain at several waiting times) on these films.
- **Summary:** Stretched exponents in an adsorption fit do not distinguish glass from gel.

### D-08: heating and times

**Claim (verbatim).** "Increasing temperature shortened both relaxation times" (Results, p. 14)

**Internal evidence.** Fig. 4a,d show ln τ falling with T, but Supp. Table 2 states that the times were "constrained to decrease monotonically with increasing temperature". For PPG the β time is flat.

**Literature.** None needed.

**Alternatives.** The trend is a property of the fit constraint. Raw curves (Ext. Data Fig. 4) are higher at higher T, which fits faster kinetics or also a higher early plateau.

**Standard practice.** Unconstrained fits (P-9).

**Strongest reading.** π reaches given values sooner at higher temperature in the raw data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Table 2 note, p. 62
- **Would settle it:** Refit without the monotonicity and temperature-law penalties.
- **Summary:** The reported trend was imposed on the fit.

### D-09: alpha share

**Claim (verbatim).** "increased the contribution of slow α-relaxation to the total relaxation amplitude, a/(a + b) (Fig. 4g). This indicates faster collective structural rearrangements at elevated temperatures" (Results, p. 14)

**Internal evidence.** Fig. 4g rises from 10 to 60 °C for most proteins, but falls from 5 to 10 °C, and PBG jumps at 20 °C.

**Literature.** None needed.

**Alternatives.** As T rises π_c at t_c rises and the fast process may move before t_c, shrinking b without any change in collective motion. An amplitude share is not a rate.

**Standard practice.** Propagate t_c uncertainty into a and b (P-20).

**Strongest reading.** Above 10 °C the fitted α share mostly grows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Would settle it:** Sensitivity of a/(a+b) to the choice of t_c.
- **Summary:** The share trend holds above 10 °C; faster collective motion does not follow from it.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
