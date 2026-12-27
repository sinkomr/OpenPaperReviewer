# Phase 3: Group D, Photoemission

### D-01: Pockets conserved to x = 0.2

**Check.** Fig. 3b maps are noisy but show the four-fold intensity pattern for x = 0, 0.1, 0.2; Lev et al. [C-002] give the LSMO topology (electron sphere at Γ, hole cuboids at zone corners).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Pattern is visible, though noisy.

### D-02: x = 0.8 Fermi surface lost

**Check.** The x = 0.8 map in Fig. 3b is featureless and ρ(T) is insulating throughout (Fig. 2a). Data were taken at 200 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the figures.

### D-03: Deep bands dispersive at x = 0.8

**Claim (verbatim).** "the deeper non-bonding 𝑡8- and O 2𝑝 bands retain dispersive character similar of LSMO" (Results p.10; Fig. S6.1)

**Internal evidence.** In Fig. S6.1 (top row) x = 0, 0.1 and 0.2 show bands that bend with k_y between A and X. The x = 0.8 panel shows horizontal bands with no visible k dependence from 1 to 6 eV. The x = 0.8 constant-energy map (0.8–1.8 eV) shows one broad square feature covering the detector window, not the four-pocket periodicity of the other three. The caption says dispersion is "partially conserved" and points to these maps; neither x = 0.8 panel shows it.

**Literature.** No outside source needed.

**Alternatives.** Loss of k contrast could come from surface disorder, charging or an amorphous or compositionally different top layer (ARPES probes about 1 nm; S7 reports Sr and Cr surface enrichment). Any of these would also affect the near-E_F data.

**Standard practice.** EDCs or second-derivative cuts would show any residual dispersion (P-10).

**Strongest reading.** Deep bands disperse for x ≤ 0.2; at x = 0.8 the figure shows horizontal valence features without visible dispersion, and the intense band near 2 eV of x ≤ 0.2 is not evident in this colour map.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6.1, x = 0.8 column
- **Would settle it:** Background-subtracted EDCs/MDCs of the x = 0.8 deep bands at several momenta.
- **Summary:** The x = 0.8 carpet shown has no visible dispersion.

### D-04: Band structure preserved

**Claim (verbatim).** "while the underlying band structure and symmetry are preserved." (Abstract)

**Internal evidence.** Supported by D-01 for x ≤ 0.2. At x = 0.8, the composition that carries the insulating claim, Fig. 3b,c and S6.1 show no dispersion or symmetry (D-02, D-03).

**Literature.** No outside source needed.

**Alternatives.** Surface degradation or charging at x = 0.8.

**Standard practice.** The statement should name the compositions (P-14).

**Strongest reading.** Hole-pocket symmetry and band dispersion are preserved up to x = 0.2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, S6.1
- **Would settle it:** Resolved dispersion at x = 0.4 or 0.8.
- **Summary:** Shown up to x = 0.2 only.

### D-05: Spectral weight grows diffuse

**Check.** Fig. 3c and Table S6.2 show MDC widths rising from x = 0 to 0.2 (0.16 to 0.48 Å⁻¹), and the x = 0.8 cut has no band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Broadening trend is visible.

### D-06: Bandwidth reduction

**Claim (verbatim).** "the overall band width is reduced as the tail of the dispersive feature moves toward the Fermi level" (Results p.10; Fig. 3e)

**Internal evidence.** Fig. 3e gives W_eg ≈ 0.80, 0.75, 0.50 eV with bars of about ±0.25 eV; all three overlap.

**Literature.** No outside source needed.

**Alternatives.** Broadening can move the apparent band bottom.

**Standard practice.** A difference needs to exceed its error (P-21).

**Strongest reading.** A downward trend is suggested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Better-resolved dispersions with a stated definition of the band minimum.
- **Summary:** The change is within the error bars.

### D-07: Doping unchanged

**Claim (verbatim).** "we found only minor differences in hole concentration, as extracted from momentum distribution curves (MDCs)." (Results p.10; Fig. 3e; Table S6.1)

**Internal evidence.** p_h = 0.41±0.08, 0.49±0.11, 0.42±0.13. From Table S6.2, (2k_F)³/(2π/a)³ with a = 3.87 Å gives 0.39, 0.47, 0.41, close to these. Propagating δk_F gives about ±0.12, ±0.15, ±0.19, so changes of the size of the nominal 0.3 holes are barely excluded at x = 0.2. S6 says an electron pocket of radius 0.2 Å⁻¹ gives p_net; that sphere holds (4π/3)(0.2)³/(2π/3.87)³ = 0.008 per cell (spin-polarized), but Table S6.1 subtracts 0.05.

**Literature.** Lev et al. [C-002] support the cuboid-plus-sphere topology.

**Alternatives.** Matrix-element effects and k_z broadening change apparent pocket size.

**Standard practice.** State the electron-pocket arithmetic (P-17).

**Strongest reading.** No change of hole-pocket size is resolved for x ≤ 0.2, within about ±0.15 holes per cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S6.1, S6.2
- **Would settle it:** Recheck p_net and quote propagated errors.
- **Summary:** Unchanged only within large errors; p_net does not follow from the stated radius.

### D-08: Approach to Ioffe–Regel limit

**Claim (verbatim).** "we find that the system approaches the localization limit 𝑘0 ℓ~1 with increasing 𝑥" (Results p.10; Fig. 3f; Table S6.2)

**Internal evidence.** k_F/Δk = 3.69, 2.24, 1.25 recompute from Table S6.2. Fig. S6.3 shows that several MDCs are a single unresolved hump decomposed into two Gaussians, so width and separation trade off. Consistency with transport: ρ = (3 to 6)π²ħ/(e² k_F² ℓ), with ℓ = 1/Δk, gives about 0.6–1.1 mΩ·cm at x = 0 (film: ρ0 = 1.6 mΩ·cm) but only 1.6–3.2 mΩ·cm at x = 0.2, where the film has ρ0 = 0.62 Ω·cm, 200–400 times more. The range is the spin-degeneracy factor.

**Literature.** The criterion that quasiparticle coherence is lost near ℓ ~ interatomic spacing is established [C-001].

**Alternatives.** The surface seen by ARPES (on an LSMO underlayer) may differ from the transport film; or x = 0.2 conducts by percolation through a mostly localized matrix.

**Standard practice.** Resolution and k_z broadening should be removed before comparing with an absolute threshold (P-27); the paper states they were not.

**Strongest reading.** MDC widths grow with x, lowering the apparent k_F ℓ toward 1 by x = 0.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S6.2, Table S3.1, S6
- **Would settle it:** ARPES and transport on the same film stack.
- **Summary:** Trend holds; absolute values are lower bounds that disagree with x = 0.2 transport.

### D-09: Mean free path at x = 0.80

**Claim (verbatim).** "where the disorder length 𝜉*+, contracts to near the unit cell (3.85 Å) which drives the electron mean free path to the Ioffe-Regel limit." (Abstract)

**Internal evidence.** k_F ℓ is measured only at x = 0, 0.1, 0.2; at x = 0.8 there is no band to measure. The 1/x^(1/3) curve in Fig. 3f is a guide drawn to x = 0.8, diverging at x = 0, not a fit with data there.

**Literature.** Ioffe–Regel criterion [C-001].

**Alternatives.** Loss of the quasiparticle band at x = 0.8 (p.10) is what passing the limit would look like, but it could also reflect a gap or surface disorder.

**Standard practice.** A measured value or a transport estimate is needed (P-13).

**Strongest reading.** k_F ℓ = 1.25±0.44 at x = 0.2, consistent with approaching the limit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S6.2, Fig. 3f
- **Would settle it:** An independent mean-free-path estimate at x ≥ 0.4.
- **Summary:** Not measured at x = 0.80.

### D-10: Quadratic soft gap of 350 meV

**Claim (verbatim).** "found to span a region with a width of at least ~350 meV consistent with a soft Coulomb gap." (Results p.11; Fig. 3g, S6.4)

**Internal evidence.** One angle-integrated spectrum at 200 K is fitted. Fig. S6.4 exponents run from about 2.3 to 1.9 with fit range, so the value 2 is not selected by the data. Over the claimed ~350 meV the inset gives 2.3±0.1. No background model, offset or resolution convolution is reported; only some fits reach near E_F, others start at 0.065 eV. The x = 0, 0.1, 0.2 spectra in Fig. 3g and S6.5 also fall smoothly toward E_F and were not fitted. S6 limits the fit to x = 0.8 because the depleted region should be small at x = 0.1 and 0.2 and e_g broadening adds background; that does not remove the need for a control.

**Literature.** ES predicts a parabolic density of states at low energy in 3D [C-003, C-015]; its width is set by the interaction scale. Coulomb gaps seen by ARPES elsewhere have other forms, for example linear in a 2D electron glass [C-010].

**Alternatives.** The rising tail of broadened e_g and t2g bands, a hard or polaronic pseudogap, charging of an insulating film, and surface degradation all give a concave spectrum with little weight at E_F.

**Standard practice.** Test the same fit on metallic x = 0, vary temperature and flux, subtract background (P-28).

**Strongest reading.** (Not marked headline: the abstract's soft-gap statement is D-11.) Spectral weight at E_F is strongly suppressed at x = 0.8, and a power near 2 can describe the tail.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6.4, S6.5; C-003
- **Would settle it:** Temperature- and flux-dependent spectra on x = 0.8 with the identical fit applied to x = 0.
- **Summary:** A power-law tail fit does not identify a Coulomb gap without controls.

### D-11: ARPES localization and soft gap

**Claim (verbatim).** "Angle-resolved photoemission spectroscopy (ARPES) reveals the systematic localization of itinerant 𝑒- quasiparticle states at the Fermi level, consistent with the emergence of a soft Coulomb gap" (Abstract)

**Internal evidence.** Broadening up to x = 0.2 (D-05, D-08) and loss of the band at x = 0.8 (D-02) are shown. The soft-gap form is not diagnostic (D-10). Only four compositions, with a jump from 0.2 to 0.8.

**Literature.** No additional source.

**Alternatives.** Surface disorder, charging, phase separation.

**Standard practice.** Intermediate x = 0.3–0.4 would show where the band disappears.

**Strongest reading.** Quasiparticle features broaden with x and are absent at x = 0.8, where weight at E_F is suppressed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** ARPES at x = 0.3–0.4 and the controls of D-10.
- **Summary:** Broadening and suppression shown; Coulomb-gap origin not.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-11
- Registry changes made in this phase: none
