# Group C

### C-01: Non-Lorentzian shape

**Check.** Fig. 3B shows the tails of the data falling well below the Stoof-Nazarov Lorentzian on both sides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data are visibly narrower in the tails than the Lorentzian.

### C-02: Condition quoted for Eq. 1

**Check.** Stoof-Nazarov requires a bias large compared with t, the dot-lead broadenings, detuning and kT (with strong Coulomb blockade); it does not require Γ < kT. The review by van der Wiel et al. states the line shape is the intrinsic Lorentzian, not averaged by the reservoir Fermi distribution, and applies it with a rate of about 10 µeV at 34 mK, kT ≈ 3 µeV [C-003]. Γ ≪ kT is a common definition of sequential tunneling for a single thermally broadened dot, but it is not the condition for Eq. 1. In this data set the large-bias condition is what fails: eV_DS = 0.66 meV against detunings of ±1 meV (P-12).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. 3 caption
- **Would settle it:** Restating the validity condition as eV_DS much larger than t, Γ and the detuning.
- **Summary:** The sequential (Stoof-Nazarov) regime needs large bias, not Γ smaller than kT.

### C-03: Stoof-Nazarov estimate

**Claim (verbatim).** "we can estimate an interdot coupling energy of 𝑡=0.22 meV, as well as dot-lead tunnel coupling energies of Γ𝑅 =0.44 meV and Γ𝐿 ≫ Γ𝑅" (Results, p. 10; Eq. 1)

**Internal evidence.** With Eq. 1 as printed, t = 0.22 and Γ_R = 0.44 meV give a peak of (e/h) × 0.147 meV = 5.68 nA and a half width of 0.381 meV, matching the purple curve.

**Literature.** Eq. 1 copies Eq. 15 of van der Wiel et al. [C-003], which writes rates against ΔE/h. Read with Γ and t as level widths in meV, as in Eqs. 2-4, the golden-rule current is (t²Γ_R/(Γ_R²/4)) × e/ħ at resonance for small t, so the prefactor is e/ħ, 2π times larger (ħ = h/2π); the large-bias integral of Eqs. 2-3 gives the same limit.

**Alternatives.** With e/ħ, the published peak and width are reproduced instead by (t, Γ_R) ≈ (0.27, 0.047) or (0.068, 0.74) meV for Γ_L much larger than Γ_R. A current calibration error is not testable from the paper.

**Standard practice.** The meaning of each Γ (rate or energy width) should be fixed once and used in both models (P-12). The paper itself says the fit is poor and uses it only for a right-side estimate.

**Strongest reading.** The values are the output of Eq. 1 as printed, in a unit convention that differs from that of the later fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Eqs. 2-3; C-003
- **Would settle it:** Refit with a stated definition of Γ and t.
- **Summary:** Eq. 1 with Γ and t as energy widths needs e/ħ; the quoted values then change.

### C-04: Current formula

**Check.** Eq. 3 is printed with 2e/ħ ∫dω/2π, i.e. a spin factor of 2, and Eq. 4 with 2e/h, although the paper states that it uses a spinless theory (p. 11). Evaluating Eq. 3 numerically with the quoted t = 0.30, Γ_L = 0.04, Γ_R = 0.28 meV, V = 0.66 mV, T = 280 mK and μ_L,R = ±eV/2 about ε_avg gives about 12.2 nA at zero detuning; the data and green curve are at 5.8 nA. Half of it, 6.1 nA, matches, so the fit used the spinless (e/h) form (P-10, P-13). The remark that a factor of 4 in the current "can be absorbed in the Γ's" (p. 11) does not reconcile the printed prefactor with the quoted Γ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3-4, p. 11, Fig. 3B
- **Would settle it:** Correct the prefactor, and give μ_L, μ_R and T used.
- **Summary:** Eqs. 3 and 4 as printed give twice the plotted current for the quoted parameters.

### C-05: Fit quality

**Check.** The green curve follows the data over ±1 meV, far better than the purple one. My independent implementation (spinless, V = 0.66 mV symmetric about ε_avg = 0, free detuning offset) returns t = 0.29, Γ = 0.036 and 0.284 meV on the digitized points (rms 0.17 nA); fitted to the digitized green curve it gives the same values with a window centre of 0.000 meV (rms 0.005 nA). Small systematic residuals remain (data above the curve near -0.7 meV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The model curve describes the data well, and an independent fit reproduces it.

### C-06: Beyond sequential tunneling

**Claim (verbatim).** "this approach remains valid for Γ𝐿 , Γ𝑅 > 𝑘 𝐵𝑇, thereby extending beyond the sequential tunneling limit and enabling physical insights into open DQD systems through a quantitative determination of the interdot coupling energy" (Results, p. 10)

**Internal evidence.** The Meir-Wingreen form for non-interacting levels is valid for any Γ/kT. But its sharp tails here come from the finite bias window: with the same equations at 20 mV bias the best fit to Fig. 3B has rms 0.46 nA, against 0.17 nA with V = 0.66 mV.

**Literature.** A non-interacting model omits the interdot Coulomb energy, here E_m = 0.60 meV = 2t, and allows both dots to be occupied [C-003].

**Alternatives.** The narrow tails could be a window effect (shown above), a detuning-dependent coupling, or charge-state boundaries. The paper discusses none of these.

**Standard practice.** A transport fit should state the lead potentials and their relation to the gate point, and test parameter uniqueness (P-13, P-14). Neither is done.

**Strongest reading.** A finite-bias non-interacting Landauer model describes the line shape; it goes beyond Eq. 1 in including broadening and the window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2-4, Fig. 3; C-003
- **Would settle it:** Fits of several cuts at several V_DS with common t and Γ.
- **Summary:** The model handles finite bias and broadening, but does not by itself determine t.

### C-07: Tunnel coupling and frequency

**Claim (verbatim).** "The best agreement with theory is obtained for an interdot coupling energy of 𝑡=0.30 ±0.025 meV, corresponding to a resonance frequency of the graphene DQD two-level system 𝑓res = 2𝑡/ℎ =0.145 ±0.012 THz" (Results, p. 11; abstract; conclusion)

**Internal evidence.** The text does not state the lead potentials, but the plotted green curve is reproduced by a 0.66 mV window centred on the cut (rms 0.005 nA), so that is what was used. The data do not require it. With the window centre shifted by ±0.05 or ±0.1 meV, refits of the digitized data are equally good or better, with t = 0.086, 0.18, 0.20 or 0.31 meV (rms 0.10-0.13 nA, against 0.17 nA centred); left free, the centre goes to ±0.09 meV with t = 0.205 (rms 0.095). So placement alone allows t from about 0.09 to 0.31 meV (2t/h 0.04-0.15 THz). A ±10% lever-arm change on detuning moves t little (0.29-0.30).

**Literature.** Another gate region of the same device gave t ∼ 0.15 ± 0.05 meV (p. 7).

**Alternatives.** The authors could reply that the cut is taken at the centre of the triangle separation (p. 9), where a symmetric window is the natural choice. But the two current maxima of Fig. 3C sit at ε_avg = ±0.3 meV, so ε_avg = 0 lies between two charge cycles that a single-level model does not describe, and no argument fixes the window there. t, Γ_L, Γ_R and interdot charging (E_m = 2t here) are otherwise unconstrained.

**Standard practice.** A single line cut fitted with a model holding unstated quantities needs a second constraint (bias dependence, several cuts, or spectroscopy) and a stated error budget (P-2, P-8, P-14). The ± 0.025 meV has no stated origin.

**Strongest reading.** With the window centred on the cut, the data are consistent with t ≈ 0.3 meV (2t/h ≈ 0.145 THz).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, Eqs. 2-4, p. 7
- **Would settle it:** V_DS dependence of the detuning line shape fitted globally, or photon-assisted tunneling at sub-THz frequencies.
- **Summary:** t = 0.30 meV is one of several solutions; the ± 0.025 meV does not cover the model's freedom.

### C-08: Dot-lead couplings

**Claim (verbatim).** "We also extract from the fit the dot-lead tunnel coupling energies of Γ𝐿 =0.04 meV and Γ𝑅 =0.28 meV" (Results, p. 11)

**Internal evidence.** With the window centred, exchanging Γ_L and Γ_R gives an identical fit (rms 0.17 nA both ways), so the data do not say which lead has 0.04 and which 0.28 meV. Shifting the window gives other pairs, e.g. (0.035, 0.19) or (0.08, 0.68) meV. The paper also says a factor of 4 is absorbed in the Γ's (p. 11), so they are effective values.

**Literature.** Eq. 1 estimate on the same data gave Γ_L much larger than Γ_R, the opposite ordering.

**Alternatives.** As for C-07.

**Standard practice.** Uniqueness and uncertainties of fitted rates should be reported (P-14). Neither is.

**Strongest reading.** The fit needs lead broadenings of a few hundredths to a few tenths of meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, p. 10-11
- **Would settle it:** Independent barrier tuning (V_ΓL, V_ΓR) with refits, or bias-dependent data.
- **Summary:** The assignment and values of the two lead couplings are not determined by the fit.

### C-09: Inelastic tunneling

**Check.** The statement is hedged. It rests on the tail agreement, which is produced largely by the bias window (C-06), and the data lie above the model near -0.7 meV in Fig. 3B. Inelastic current was not otherwise tested, for example against V_DS or temperature (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Would settle it:** Residual analysis with an inelastic term, or temperature and bias dependence.
- **Summary:** The fit does not require an inelastic term, but it cannot bound one.

### C-10: Width of the average-energy cut

**Check.** In Fig. 3C the bar labelled E_m + 2t spans -0.6 to +0.6 meV across the whole peak at half height: 1.2 meV is the full width. The half width at half maximum is about 0.65-0.7 meV. No derivation is given for the relation, and with t taken from the fit of Fig. 3B it is not an independent test.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3C, pp. 12-13
- **Would settle it:** Say full width and derive or model the trace.
- **Summary:** Fig. 3C shows 1.2 meV is the full width, not the half width.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08
- Registry changes made in this phase: none
