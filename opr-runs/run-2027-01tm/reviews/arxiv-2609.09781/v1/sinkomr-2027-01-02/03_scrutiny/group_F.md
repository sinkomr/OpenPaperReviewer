# Group F: Mechanism

### F-01: Disorder mechanism set aside

**Check.** The Parish-Littlewood mechanism concerns strongly inhomogeneous conductors [C-009]; ρ0 = 0.139 µΩ cm and RRR 467 make that unlikely here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-009
- **Summary:** A very clean crystal is a reasonable argument against disorder-driven linear MR.

### F-02: Compensation set aside

**Claim (verbatim).** "this scenario is unlikely to apply to the present system, as our Hall effect analysis reveals a hole-dominated Hall response" (Sec. III)

**Internal evidence.** The argument is that the Hall response is hole-dominated. No two-band fit or densities are given. Electron-like states appear in Fig. 8.

**Literature.** CrP, cited by the paper, is nearly compensated with about 3×10²¹ cm⁻³ carriers and has large non-saturating, quadratic MR [C-008].

**Alternatives.** Partial compensation with unequal mobilities, open orbits, and sharp Fermi-surface features in a multiband metal can all give large, near-linear MR with a positive Hall slope. At n ≈ 10²² cm⁻³ and ρ0 = 0.139 µΩ cm the mean mobility 1/(neρ0) is 0.45 m² V⁻¹ s⁻¹, so µB ≈ 7 at 15 T (about 1 if the 6×10²² cm⁻³ of F-03 is used): sizeable orbital MR is possible without a quantum mechanism.

**Standard practice.** A simultaneous ρxx, ρxy multiband fit and angle dependence of the MR (P-5, P-17).

**Defence.** Sec. III gives a second argument beside the Hall sign: two-carrier compensation generally gives quadratic magnetoresistance, as in CrP and WTe₂, whereas the measured high-field curve is linear (Fig. 6a). Together these disfavour the compensation scenario as the paper names it. They do not exclude other multiband or open-orbit behaviour, which is taken up under F-07.

**Strongest reading.** Near-exact compensation of the CrP kind is disfavoured by the linear field dependence and the positive Hall slope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-008
- **Would settle it:** Multiband fit of σxx and σxy, and MR against field angle.
- **Summary:** Simple compensation is disfavoured; wider multiband or open-orbit transport is not excluded.

### F-03: Carrier density

**Check.** A single-carrier estimate from ρxy ≈ 0.05 µΩ cm at 5 T and 90 K (Fig. 7c) gives n = B/(eρxy) = 6×10²² cm⁻³, the same order. R0 values should be listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The order of magnitude is consistent with the Hall data shown.

### F-04: Estimated critical fields

**Claim (verbatim).** "due to the very small Fermi pocket, the FM2 phase, which emerges above approximately 4.5 T, is expected to readily access the extreme quantum-limit regime, as the estimated critical fields are µ0 H c ≈ 2.56 T and 3.15 T" (Sec. III, Table IV)

**Internal evidence.** Table IV follows from Eq. 10: the ratios reproduce, and the printed values correspond to γ ≈ 0.01. The paper says it assumes the γ of CrAs. Niu et al. state γ ∈ [0,1] cannot be determined, and their "≈4 T" with 3.7 meV is reproduced at both ends because their fitted m and velocity change with γ [C-001]. At γ = 1 the paper’s own inputs give H_c(0) = 20.8, 7.3 and 5.4 T for SCR, FAN, FM2 (22.6, 8.7, 6.6 T at 4 K).

**Literature.** [C-001].

**Alternatives.** Not a claim with an alternative explanation; it is an estimate whose range is much wider than stated.

**Standard practice.** Carry the range of γ and the uncertainties of m*, v and E_F − E_c (P-2, P-16). H_c ∝ (E_F − E_c)^1.5, so a 2 meV DFT error changes it about 2.5-fold.

**Strongest reading.** For γ near 0 the formula gives 2.6 T for FM2 at 0 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 10, Table IV; C-001
- **Would settle it:** Measured quantum-oscillation frequency and phase for the pocket in place of borrowed γ and DFT energies.
- **Summary:** The quoted fields take the lowest end of an undetermined phase factor.

### F-05: Why FAN is not linear

**Check.** The estimate 3.5 T rises to 7.3 T at γ = 1, above the whole FAN window, so even the premise that FAN reaches the limit is open. Coexisting scattering is offered without a test, and α_mag is largest at 5 T in FM2, not in FAN (Table III).

**Defence.** Sec. III offers this with "may be attributed" and argues the FM2 case separately. Removing the explanation leaves the other conclusions as written, and the difficulty it points to is counted under F-06 and F-07: Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table III, Table IV; C-001
- **Would settle it:** A quantitative model of FAN-phase MR with measured scattering rates.
- **Summary:** The explanation is untested and the cited α_mag data do not single out FAN.

### F-06: Access to the extreme quantum limit

**Claim (verbatim).** "Our analysis indicates that the resulting small Fermi pocket can access the extreme quantum-limit regime at experimentally accessible fields" (Abstract)

**Internal evidence.** Abrikosov’s regime, as Eq. 9 states it, needs n0 ≪ (eB/ħ)^{3/2} = 2×10¹⁷ cm⁻³ at 2.56 T and 3×10¹⁸ cm⁻³ at 15 T, and kT ≪ ħeB/m*. No pocket density is given (estimate under E-05: 6×10¹⁶ to 3×10¹⁸ cm⁻³) and no quantum oscillation identifying the pocket is analysed. At 4 K the thermal condition is met at 5.5 T (0.34 against 1.0 meV), but the linear slope persists at 20 K, where kT = 1.7 meV exceeds ħeB/m* = 1.0 meV at 5.5 T with m* = 0.62 m_e.

**Literature.** Niu et al. made a similar argument for CrAs with a transition field fitted to data [C-001]; no such fit is made here. Campbell et al. found Abrikosov’s picture inapplicable to FeP where the semi-Dirac point is far from E_F [C-005].

**Alternatives.** Linear MR above 5 T may come from classical multiband or open-orbit transport, or reduced scattering effects; none is excluded.

**Standard practice.** Show the pocket, its density, its oscillation frequency, and the temperature dependence of the onset field of linearity (P-16).

**Defence.** The claim is hedged ("can access"), and Eq. 10 with the paper's inputs gives at most 6.6 T for FM2 and 8.7 T for FAN at 4 K over the whole range of γ, well below 15 T. That is accepted: the free phase factor alone does not defeat the claim (it does narrow F-04). What is missing is the object the estimate is about. No closed pocket, density or oscillation frequency is shown (E-05), and the energy comes from DFT without stated SOC or convergence.

**Strongest reading.** If the DFT branch forms a closed pocket with the calculated energy, fields below about 7 T would put it in its lowest level in FM2 at low T.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Eqs. 9-10, Table IV, Fig. 6a; C-001
- **Would settle it:** Shubnikov-de Haas analysis giving the pocket density and Landau index against field.
- **Summary:** The field estimate rests on a pocket that is not shown to exist or measured.

### F-07: LPMR explained by Abrikosov theory

**Claim (verbatim).** "providing a microscopic framework for the observed LPMR within Abrikosov’s quantum magnetoresistance theory." (Abstract)

**Internal evidence.** Eq. 8 gives ρxx = N_i µ0H/(πn0²e) and R = 1/(n0 e) for a conductor whose carriers are all in the lowest level. With n0 ≤ 3×10¹⁸ cm⁻³ that R would give ρxy ≥ 10³ µΩ cm at 5 T; measured ρxy is below 0.5 µΩ cm at all temperatures. So the theory can apply only to a minority pocket in parallel with about 10²² cm⁻³ other carriers, a fraction of order 3×10⁻⁴ or less. The paper gives no two-channel estimate showing that such a pocket can govern ρxx up to an 800 % change, nor any mobility for it.

**Literature.** Niu et al. needed the other sheets to be strongly scattered by magnetic fluctuations for their pocket to dominate [C-001]; the present paper says such scattering is suppressed in FM2. Abrikosov’s paper was not opened [C-011].

**Alternatives.** Orbital MR of the majority carriers with µB of about 1 to 7 at 15 T, depending on the density used (see F-02).

**Standard practice.** A conductivity-sum estimate, pocket mobility and a test of Eq. 8 (ρ ∝ N_i, independence of T) (P-16, P-17).

**Defence.** Sec. III states that a small pocket can coexist with a large Fermi surface, as argued for CrAs, and offers a "framework" rather than a fit. Coexistence is possible; that the small pocket sets the measured ρxx is the step not shown.

**Strongest reading.** The Abrikosov mechanism remains a hypothesis to be tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-06
- **Basis:** paper: Eqs. 8-9, Fig. 7, Table III; C-001
- **Would settle it:** Measure the pocket’s density and mobility and show that a two-channel conductivity sum reproduces ρxx and ρxy.
- **Summary:** A tiny pocket is not shown to control the resistance of a metal with about 10²² carriers per cm³.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06
- Registry changes made in this phase: none
