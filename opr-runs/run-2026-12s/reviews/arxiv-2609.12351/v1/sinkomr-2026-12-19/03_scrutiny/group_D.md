# Group D: Specific heat and derived quantities

### D-01: Pristine gamma

**Check.** γ = 113 mJ mol-1 K-2 against reported values of 105 (quoted from earlier work in [C-001] and, as "105 mJ/mol K2", in the paper's own Introduction, p. 3), 108.4 (quoted for the undoped compound in [C-002]) and 117.1 (a single-crystal study, [C-003], opened in full); 113 is 7.6 % above 105, 4.2 % above 108.4 and 3.5 % below 117.1, so it lies inside the spread. Units are per mole of formula unit Rh17S15 (32 atoms).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with three earlier values within about 8 %.

### D-02: Gamma rises to 312 mJ mol-1 K-2

**Claim (verbatim).** "γ reaches a maximum value of 312 mJ mol-1 K-2, nearly three times larger than that of the parent compound." (p. 8)

**Internal evidence.** Fig. 2h gives γ = 0.113, 0.12, 0.20, 0.218, 0.222, 0.312 J mol-1 K-2 (±0.005) for x = 0 to 0.67. The values come from a three-parameter fit (γT + βT^3 + δT^5) to C(T) over windows of about 2-10 K (x ≤ 0.48) and 2-15 K (x = 0.67) read from Fig. 2g (the stated windows are in the SI). In Fig. 2g the x = 0.67 data lie below the fit line over 2-6 K. The spin-glass freezing temperature of x = 0.67 is 7.0 K, inside the fitted window; for x = 0.27-0.48 Tf = 2.7-3.2 K lies at the window's lower edge. Fit uncertainties are not stated in the text.

**Literature.** The earlier Fe-substitution study [C-002] fitted a sample with about one Fe per formula unit to the same three-term form, found C/T not linear in T^2 below 14 K with "a rapid reduction of entropy below 6 K" which the authors there attributed to spin-glass-like order, and obtained γ = 223 mJ/mol K^2 and Θ_D = 378 K; the present Fe-doped values (γ up to 312, Θ_D falling to 420 K) follow the same pattern. That work also found reduced γ for the non-magnetic substituents (Pd, Ni, Ir, Se), so the increase is specific to Fe.

**Alternatives.** A spin-glass heat capacity, which is linear in T below Tf and is included in the fitted "γ": an order-of-magnitude estimate for x = 0.67 with 0.67 Fe per f.u. of spin 1/2 gives a magnetic entropy 0.67 R ln 2 = 3.9 J mol-1 K-1; spread linearly over 0 to 2-3 Tf = 14-21 K this is C/T ≈ 0.18-0.28 J mol-1 K-2, equal to the excess of γ over the parent (0.199 J mol-1 K-2). For x = 0.27 the estimate (0.19-0.29) exceeds the excess (0.087). The assumptions (spin 1/2, all Fe moments freezing, linear entropy release) are uncertain by a factor of about 2-3, which does not change the conclusion that the size is the same. A changed lattice term (Θ_D falls from 472 K to 420 K), correlated with γ and δ in the fit, can also change γ.

**Standard practice.** Fit C/T in a window that excludes the freezing region, with uncertainties; show the field dependence of C/T; compare with a non-magnetic substituent (P-23). None is shown.

**Strongest reading.** The coefficient of the linear-in-T term in a 2-15 K fit rises from 113 to about 312 mJ mol-1 K-2 across the series. Its electronic origin is not separated from a spin-glass contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g,h, p. 8; C-002
- **Would settle it:** C/T versus T down to 0.3 K with magnetic-field dependence, and subtraction of the magnetic entropy by comparison with a non-magnetic substituent.
- **Summary:** The apparent γ increases; the same size of increase is expected from spin-glass entropy, so an electronic mass enhancement is not shown.

### D-03: Effective mass of 45 m0

**Claim (verbatim).** "At x = 0.67, m* is enhanced to 45 m0" (p. 8)

**Internal evidence.** The formula is not written out; the cited works ([19], [24], [45]) use a single-band free-electron relation, m* ∝ γ / n^(1/3). With Z = 2 f.u. per cell and the Hall-based n_e (C-03) I obtain m* = 31, 31 and 49 m0 for x = 0, 0.27, 0.67 against the printed 28, 31 and 45: the numbers are reproduced to about 10 %. Because m* depends on n_e^(-1/3), a five-fold jump in n_e between x = 0.10 and 0.27 cancels almost all of the 1.77-fold increase of γ, and the printed m* rises only from 28 to 31 m0 over that step. The "enhancement" to 45 m0 therefore comes from the γ increase of D-02 (including its magnetic part) and the plateau value of n_e.

**Literature.** [19] derives m* for the pristine compound the same way [C-001] (n_s = 4.16 × 10^20 cm^-3).

**Alternatives.** A multiband Fermi surface (Fig. 1b shows two bands at E_F) makes a single (n, m*) pair a model parameter, not an effective mass.

**Standard practice.** State the formula, the volume per formula unit and the uncertainty; use a measure that does not rely on a Hall number in a multiband metal (quantum oscillations or the DOS mass with a stated band count) (P-25).

**Strongest reading.** Applying a one-band relation to the fitted γ and the Hall slope gives a nominal mass that increases from 28 to 45 m0; the nominal mass is not an effective mass of the quasiparticles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: p. 8, Fig. 2h; calculation (Phase 7 log)
- **Would settle it:** quantum-oscillation effective masses, or a multiband analysis of the Hall data.
- **Summary:** The printed m* follows from γ and n_e, both of which are unsettled (D-02, C-03).

### D-04: Second only to LiV2O4

**Claim (verbatim).** "γ reaches 312 mJ mol-1K-2, second only to the well-documented d-electron heavy-fermion material LiV2O4." (abstract)

**Internal evidence.** The only comparison offered is LiV2O4, γ = 420 mJ mol-1 K-2 [46]; no table of other d-electron compounds is given. The value of 312 is the fit result of D-02.

**Literature.** The abstract of [46] (opened via its bibliographic abstract, [C-004]) gives γ ≈ 0.42 J mol-1 K-2 for LiV2O4 at 1 K, "exceptionally large for a transition metal compound": the number is correct. It is per mole of LiV2O4, a formula unit of 7 atoms with 2 V. The Rh17S15 formula unit has 32 atoms, 17 Rh. Per atom, 312/32 = 9.8 and 420/7 = 60 mJ mol-1 K-2; per transition-metal atom, 312/17 = 18 and 420/2 = 210. On a per-atom or per-metal-atom basis the Rh compound is a factor of 6-11 below LiV2O4. Other d-electron heavy-mass systems cited by the paper ([9], layered ruthenates, [C-007] abstract opened) are not compared and the abstract gives no γ value.

**Alternatives.** The rank order changes with the normalisation, and a per-formula-unit ranking among compounds with different numbers of atoms per formula unit is not a ranking of mass enhancement. "Among all d-electron heavy fermions" is a universal claim without a survey.

**Standard practice.** Compare γ per mole of the relevant transition-metal atom or per atom, in a table with sources (P-24).

**Strongest reading.** The fitted γ for x = 0.67 is 312 mJ per mole of Rh17S15 formula unit (D-02 caveat), below LiV2O4's 420 per mole of its formula unit; a ranking among all d-electron heavy fermions is not shown, and per atom the Rh compound is much lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 8; C-004
- **Would settle it:** a table of γ per mole of transition-metal atom for the d-electron heavy-fermion compounds, with sources.
- **Summary:** Both numbers are right per formula unit, but the ranking depends on the unit and no survey backs "second only".

### D-05: Comparable to f-electron heavy fermions

**Check.** γ = 200 mJ mol-1 K-2 at x = 0.27 is called "comparable" to f-electron heavy fermions without values. The value is per 32-atom formula unit (D-04) and carries the D-02 caveat. The citation set ([7]-[9], [42]) does not give a list of f-electron γ values; I recall values from a few hundred to over a thousand mJ mol-1 K-2 for Ce compounds, which I have not verified here, so it is at best at the low end.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** D-02
- **Summary:** Large per formula unit; "comparable" is not quantified.

### D-06: Heat-capacity jump vanishes

**Check.** Fig. 2g: the jump at Tc is clear for x = 0 and 0.10 (about 4-4.5 K) and absent for x ≥ 0.27. For x ≥ 0.27 the onset Tc is 1.85-2.0 K, at or below the 2 K lower edge of the data, so a missing jump says nothing about bulk superconductivity in those samples; the main text offers no thermodynamic evidence for it (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The observation is as stated and uninformative for the doped samples since their Tc is at the window edge.

### D-07: Electron-phonon coupling follows Tc

**Claim (verbatim).** "As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc (Fig. 2c)." (p. 8)

**Check.** Recomputing eq. 3 (μ* = 0.13) with Θ_D = 472 K and Tc = 5.3 K gives λ = 0.574, as in Fig. 2i (about 0.57). λ in eq. 3 is a monotonic function of Θ_D/Tc, so a fall of Tc at roughly constant Θ_D lowers λ by construction; "mirroring" is a restatement of the Tc trend and is not independent evidence about electron-phonon coupling. In Fig. 2i λ steps from 0.555 (x = 0.10) to 0.465 (x = 0.27) and then stays flat to x = 0.48, as Tc does; it is not gradual. The onset Tc and the assumed μ* enter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2i; calculation (Phase 7 log)
- **Summary:** The trend follows from the formula and is a step, not gradual.

### D-08: Uemura plot

**Claim (verbatim).** "Notably, it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime, suggesting that the superconductivity in this system may be unconventional." (p. 8)

**Internal evidence.** Fig. 2j shows five stars (T_F about 100-350 K, Tc about 2-5 K) inside the shaded band between T_c = T_B and T_c = 10^-3 T_F. I recomputed T_F from eq. 4 with the plotted (n_e, m*): 89 K (x = 0), 251 K (x = 0.27), 171 K (x = 0.67), in line with the plot. x = 0.67 has no ambient Tc and cannot be a star, so "x ≤ 0.67" is wrong at its upper end. T_F uses the Hall n_e and the one-band m*, both unsettled (C-03, D-03). The position in the plot is a statement about Tc/T_F, which separates low-carrier-density superconductors from elemental metals but does not identify a pairing mechanism.

**Literature.** [48], [49] define the plot for cuprates and related superconductors.

**Alternatives.** A low carrier density, or a Tc/T_F ratio of about 10^-2, is also found for superconductors whose pairing is not attributed to magnetic fluctuations.

**Strongest reading.** Using the one-band T_F, the superconducting samples lie at Tc/T_F of about 10^-2, far above the conventional-metal line; this is typical of unconventional pairing but not diagnostic of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03, D-03
- **Basis:** paper: Fig. 2j; calculation (Phase 7 log)
- **Summary:** The points sit in the band; inputs are unsettled, x = 0.67 is not plotted, and the plot is not diagnostic.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (C-06, D-03, D-04), D-03 (D-08)
- Registry changes made in this phase: none
