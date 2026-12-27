# Group E: Charging simulation

### E-01: Occupied DOS alone

**Claim (verbatim).** "This treatment enables the charge density to be calculated from the occupied DOS alone." (SM p. 1)

**Internal evidence.** Eq. (3) replaces the unoccupied-state term by a constant ρ_CNL, the hole density at which the Fermi level sits at the charge neutrality level, so that ρ = 0 when E_F = CNL; the zero crossing of σ(φ) is thus set by the CNL value by construction (Fig. 5a shows it at 5.5 eV). Two inputs are not given: ρ_CNL and ε_r. The measured D_o is the density of states that were occupied when measured; the equation uses it as a total DOS for the Fermi–Dirac factor (1 − f), which holds for states below the Fermi level but not for states above it (here the occupied states extend 2.6 eV above the substrate Fermi level in the annealed film, B-06, so they are out of equilibrium). The paper then substitutes the post-irradiation occupied DOS as a stand-in for initially empty states (p. 5).

**Literature.** The framework is Ref. 15 (same group, TechRxiv; abstract only, C-013: the same group's simulation of contact charging from a measured DOS, for polyethylene; the CNL derivation is not in the abstract) with the model of Ref. S2 (Oehzelt et al., record only). I could not check the CNL method against its source.

**Alternatives and practice.** An equivalent treatment would state the unoccupied-state assumption and show the result is robust to it (P-28).

**Strongest reading.** A formally closed calculation is possible with the CNL device; its validity for a measured out-of-equilibrium occupied DOS is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SM p. 1; C-013 abstract only
- **Would settle it:** Ref. 15's derivation and a test of the result against a different assumed unoccupied DOS.
- **Summary:** Formally closed; assumptions behind using a non-equilibrium occupied DOS are not shown, and the source was read at abstract level only.

### E-02: Simulation reproduces the charging behavior

**Claim (verbatim).** "Charging simulations based on the experimentally measured in-gap DOS approximately reproduced the previously reported charging behavior" (Abstract)

**Internal evidence.** Fig. 5(a), read at 400 dpi. Simulated σ: −3.3 mC m⁻² at φ = 3.6 eV, 0 at 5.5 eV, +5.8 mC m⁻² at 6.8 eV. Experimental points of Ref. 26: eight points between 3.8 and 5.15 eV, with σ between −0.5 and −0.1 mC m⁻² (± 0.05). The text says the two "differed substantially in absolute charge density" and multiplies the data by seven. After scaling the points lie close to the simulated curve from 3.8 to 5.1 eV; slopes are similar (simulation about −3.2 at 3.8 eV to −1.0 at 5.0 eV, scaled data −3.4 to −0.8). The scatter is not small: the point at 4.8 eV (−2.7) is 1.2 mC m⁻² more negative than the 4.2 and 4.3 eV points (−1.5) although it is at higher φ. No data exist above 5.2 eV, where the simulation is strongly asymmetric, so half of the simulated curve is untested. The zero crossing is not tested either, as the data end at −0.1 to −0.2 mC m⁻² near 5.1 eV and the CNL is an input. No fit statistic is given. The dashed straight line drawn through the scaled data is not described.

The factor 7 is smaller than the spread of the paper's own inputs. At 4.0 eV the DOS of Fig. 3 is about 10¹⁶ (200 V), 3 × 10¹⁵ (100 V), 10¹⁵ (annealed) and 2 × 10¹³ cm⁻³ eV⁻¹ (pristine), so the DOS used differs from the annealed one by about 10 and from the pristine one by about 500. If σ scales as D^½, as it does for a screened interface with a flat DOS (assumption; the real DOS is steep, so this is an order-of-magnitude estimate only), the simulated σ would change by about 3 (annealed input) or 22 (pristine input). The simulated magnitude would then be 2.3 times above the data, or 3 times below them, instead of 7 above. The absolute disagreement is thus smaller than the sensitivity to which of the paper's own spectra is used, and the choice of the 200 V spectrum is justified only as accounting for "initially empty states" (p. 5), although 100 V and 200 V differ, so the filling is not saturated. The sample state behind the 200 V spectrum (annealed or not) is not stated, and the experiments of Ref. 26 are contacts in an ambient (not stated here; Ref. 26 unread, C-012).

**Literature.** Ref. 26 was reached as a record only (C-012); the eight points cannot be checked against the source. The CNL value of 5.5 eV is attributed to Ref. 25, whose abstract (C-007) says band offsets were calculated "using the method of charge neutrality levels", but does not give a value for SiO₂, so I could not confirm 5.5 eV.

**Alternatives.** Any monotonic DOS that gives a negative σ below the CNL and an approximate slope would match after one rescaling. No second DOS (flat, pristine) is shown to fail the same comparison.

**Standard practice.** An unscaled comparison, a sensitivity to the input DOS, a fit statistic, data on both sides of the CNL (P-21, P-22, P-28, P-29).

**Strongest reading.** With one multiplicative constant, the simulated σ(φ) has the sign and approximately the slope of the literature data for φ = 3.8–5.2 eV; the magnitude disagrees by 7; the positive branch and the zero crossing are untested; the agreement is not shown to depend on the measured DOS being right.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-07
- **Basis:** paper: Fig. 5(a), p. 5, Fig. 3
- **Would settle it:** The simulation repeated with the annealed, pristine and 100 V DOS with no rescaling, and data for metals with φ > 5.5 eV.
- **Summary:** One free factor, one half of the curve, and the input DOS choice moves the result by more than the discrepancy.

### E-03: Scaled data agree with the simulation

**Check.** "Agreed reasonably" is a fair description of Fig. 5(a) by eye for 3.8–5.2 eV after the factor 7 (E-02). "Indicating that the in-gap DOS can capture the observed charging trend" is hedged ("can") and holds as compatibility, not as discrimination: the comparison has one free scale, a fixed zero, no data above the zero and no rival DOS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** As E-02.
- **Summary:** Agreement is visible; it does not discriminate between inputs.

### E-04: Penetration depth

**Check.** Fig. 5(b): the profiles decay with an e-folding length of about 10 nm (e.g. φ = 5.7 eV, ρ from 0.074 at the surface to about 0.03 mC m⁻² nm⁻¹ at 10 nm). Their integral agrees with σ of Fig. 5(a): about 0.7 mC m⁻² for φ = 5.7 eV against σ ≈ +0.7, and about −0.54 against −0.58 for φ = 5.3 eV (± 0.08, digitised at 400 dpi in Phase 7), so the two panels are consistent within about 10 %. The tails reach 40–50 nm, so a "penetration depth" depends on the definition. Consistency with a "~30 nm upper limit" (Ref. 26, unread, C-012) is a weak test, since any depth below 30 nm passes. The depth scales as D^(−½) (same assumption as in E-02), so a factor 10 uncertainty in the DOS changes it by 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5(b); C-012 record only
- **Would settle it:** The 30 nm value from the text of Ref. 26, and the depth for the other input DOS.
- **Summary:** The model depth of about 10 nm is internally consistent; the comparison source was not read and the test is weak.

### E-05: Charge concentrated near the surface

**Claim (verbatim).** "showed that the accumulated charge was concentrated near the surface" (Abstract)

**Internal evidence.** In the simulation the charge sits within about 10 nm (e-folding) of the contact in a 100-nm film (Fig. 5b), which is concentrated near the surface for that input. The result follows from screening in a uniform bulk DOS and a thermal-equilibrium Poisson solution, not from states that are located at the surface; the depth would be set by the DOS magnitude. With the estimate of E-02 (depth ∝ D^(−½); assumption), a DOS 500 times lower, as the pristine film's is at 4 eV, would lengthen it by about 20 times to a length larger than the film. The conclusion is therefore not robust to the input spectrum that the paper chose, by an estimate that is only of order of magnitude.

**Literature.** The paper cites an upper limit of about 30 nm for Mg/SiO₂ (Ref. 26, not read), which, if correct, is independent support for a near-surface location.

**Alternatives.** None needed beyond the sensitivity above.

**Phase 7 defence pass.** The authors can answer from the paper: Fig. 5(b) gives the depth for the spectrum they chose (e-folding about 10 nm, confirmed by digitising the figure), and p. 5 compares it with a ~30 nm upper limit from Ref. 26. The claim as written is that the simulation showed it, and it does, for that input; the dependence of the depth on the input DOS (D^(−½), an assumption) is a robustness note, carried by E-02, and the pristine spectrum is not an input that the paper's own reasoning calls for. The step from "near the surface" to "in-gap states near the surface" is carried by F-04 (Major). Verdict raised from Partially Supported to Supported (severity none), confidence kept Low because Ref. 26 was not read. Passage: p. 5, "The estimated charge penetration depth was approximately 10 nm", and Fig. 5(b).

**Strongest reading.** For the 200 V DOS in an equilibrium model, the transferred charge lies mainly within about 10–30 nm of the contact; whether this holds for other states of the film, and whether it implies surface states, is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 5(b), Fig. 3
- **Would settle it:** The depth profile for the annealed and pristine DOS.
- **Summary:** Fig. 5(b) shows the charge within about 10 nm of the contact for the chosen input; dependence on the input DOS is untested (a note, carried by E-02).

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (E-05 changed to Supported in Phase 7)
- Claims that other groups depend on: E-01, E-02, E-05
- Registry changes made in this phase: none
