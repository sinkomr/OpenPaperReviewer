# Phase 3: Group E

### E-01: RF critical temperatures

**Claim (verbatim).** "we extract RF critical temperatures of TCRF = 0.30 K for PtSiGe and TCRF = 0.33 K for Nb-PtSiGe" (Sec. III C, Fig. 4(b))

**Internal evidence.** Fig. 4(b) uses A_QP = 0.1 for both films, with 1/Q_QP = sinh(x) K0(x) exp(-D0/kT) / A_QP, x = hf/2kT, so a prefactor of 10. In the released notebook A_QP, Tc and 1/Q_other are typed constants passed to a plotting function; no fit and no uncertainties were found [C-008]. PtSiGe: the aged resonator at 7.49 GHz (the text says f_r = 7.3 GHz). Nb-PtSiGe: the plotted 4.708 GHz points are from the aged chip; the deposit also holds sweeps at other frequencies, which rise alike.

**Literature.** The model is that of [34]. Its authors report that Tc and the quasiparticle amplitude were correlated and could not be separated with their data [C-001]. Its Eqs. (13)-(15) give the thermal conductivity used below [C-001].

**Alternatives.** For Z = A(s1+i s2)^g with -1 <= g < 0, 1/Q = alpha R/X <= alpha s1/s2, with kinetic fraction alpha <= 1. For hf << D0, s1/s2 = (4/pi) exp(-D0/kT) sinh(x) K0(x), so 1/A_QP <= 4 alpha/pi <= 1.27. Here hf/D0 is 0.4 to 1.2; numerical Mattis-Bardeen integrals give s1/s2 up to 1.5 times this form, so 10 is still at least about five times too large. Frequency shifts of 10 % and 8.7 % (Fig. 5) give alpha about 0.19 and 0.17 (estimate). Solving the 53 and 58 mK points with the paper's backgrounds gives Tc of 0.17-0.18 K (PtSiGe) and 0.20-0.22 K (Nb-PtSiGe) with that alpha, and 0.22-0.24 K and 0.26-0.27 K at alpha = 1; the paper's prefactor returns its 0.30 and 0.33 K. Fitting prefactor, Tc and background (within 10 %) freely gives 0.13-0.22 K and 0.17-0.21 K with prefactors 0.06-1.0.

**Standard practice.** Fit with uncertainties and a physical prefactor (P-14, P-15).

**Strongest reading.** The authors could call A_QP phenomenological, as the model's source fits it; a Mattis-Bardeen Tc cannot then be read off with it preset. Both films show thermally activated loss with a gap well below that of the DC Tc, more so at physical prefactors. The values 0.30 and 0.33 K are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III C, Fig. 4(b), Fig. 5; C-001; C-008
- **Would settle it:** Fit Tc with alpha fixed from the measured frequency shift (or fitted jointly to Qi(T) and df(T)) and quote uncertainties.
- **Summary:** Tc values follow from a hand-set, unphysically large quasiparticle prefactor.

### E-02: Temperature dependence and gap inhomogeneity

**Claim (verbatim).** "The temperature dependence of the microwave loss is consistent with gap inhomogeneity in both superconducting films." (Abstract; Sec. III C)

**Internal evidence.** Fig. 4(b) plots five temperatures (15 to 58 mK) for one resonator per film; the rise appears in the top two or three. PtSiGe has one swept resonator, on the aged chip (7.49 GHz). For Nb-PtSiGe the deposit also holds sweeps of the aged 5.15 and 5.58 GHz resonators, and of three scans the README calls duplicates; all rise similarly [C-008]. Three sparse 90 mK points, not plotted, scatter between drive powers. The paper does not say the films were aged, and compares with DC Tc of films measured separately. A DC Tc of 0.54 K or 1.5 K predicts negligible thermal quasiparticle loss at 58 mK (exp(-D0/kT) about 1e-7 or less), so the rise does require low-energy excitations.

**Literature.** The model is from [34] [C-001].

**Alternatives.** Other causes of a rise with temperature: local heating or poor thermalization of a pressed chip, temperature dependence of normal inclusions, or a broadened density of states (which the paper names). The sensor alone or with Nb over the same sweep is not shown.

**Standard practice.** A control sweep with the Nb/Si target and a frequency-shift fit (P-4, P-5).

**Strongest reading.** Sec. III C already allows 'another broadened/subgap resonance'. The aged films' loss rises as an excitation scale well below the DC gap would give, reproduced across resonators for Nb-PtSiGe. It is not shown for the films as prepared, and aging changed the bare film's loss several-fold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, Sec. III C, Fig. 4(b); C-008; C-001
- **Would settle it:** Sweeps of as-grown PtSiGe and Nb-PtSiGe on several resonators, with a Nb/Si control sweep and frequency-shift data.
- **Summary:** Sweeps are of aged films, one PtSiGe resonator, with no control sweep; the aging is not stated.

### E-03: Kinetic inductance of the films

**Claim (verbatim).** "We determine kinetic inductances of L□ K = (3.8 ± 0.2) pH/□ and L□ K = (3.0 ± 0.2) pH/□ from the flip-chip method for PtSiGe and Nb-PtSiGe, respectively." (Sec. III D)

**Internal evidence.** Flip-chip 3.8±0.2 and 3.0±0.2 pH/sq; App. E's transport estimates are 6.1 and 5.6, so the flip-chip values are 38 and 46 % lower, many times the quoted uncertainty. The main text compares only NbN (6.9±1.1 against 7.7). App. E caveats the transport values: R of PtSiGe was measured 10 months after growth and rescaled, R of Nb-PtSiGe on an irregular piece. It does not discuss the disagreement. The ±0.2 reflects the frequency bands of Fig. 5, not spacing or simulation.

**Literature.** No external source needed.

**Alternatives.** Either the transport estimate (gap from DC Tc, R from another piece) or the frequency-shift model is off. A smaller RF gap (E-01) would raise the BCS estimate and widen the gap between them.

**Standard practice.** Calibration with a second reference of low L_K, propagated spacing uncertainty (P-2, P-10).

**Strongest reading.** Values of a few pH/sq, calibrated on NbN. The App. E caveats mean the transport numbers cannot show the flip-chip values wrong; the quoted uncertainty is still too small. No other conclusion of the paper uses these values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D, App. E, Fig. 5
- **Would settle it:** Fabricate a resonator of each film, or measure R just above Tc on the measured chips, and propagate spacing uncertainty.
- **Summary:** Quoted uncertainties omit systematics; App. E's rough transport estimates are 40 to 46 % higher, undiscussed.

### E-04: NbN calibration

**Check.** 6.9±1.1 against 7.7 pH/sq agrees within one uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agreement within stated uncertainty.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
