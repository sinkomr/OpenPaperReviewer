# Group B: visible second harmonic

### B-01: SHG observed and quadratic

**Check.** Fig. 2a,c show narrow lines at twice the pump energy that move with it. In Fig. 2b the points follow a square law within error bars up to 4.6 mW; the top point (≈4450 ± 700 against ≈5400) falls slightly below (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectra and power dependence establish SHG from the surface region.

### B-02: C3v symmetry

**Claim (verbatim).** "In the visible studies we found the NLO response adheres to the surface point group symmetry C3v of PdTe2" (Sec. V)

**Internal evidence.** Fig. 2e,f show six lobes in both channels, rotated relative to each other, as cos²3φ and sin²3φ require with a synchronously rotated analyser. Lobe amplitudes in (f) depart visibly from the fit.

**Literature.** The same symmetry was reported for PdTe2 surface SHG by heterodyne detection [C-002], where it changes in magnitude with oxidation time in air.

**Alternatives.** A bulk quadrupole contribution also has three-fold symmetry; [C-002] argues for a surface origin from its oxidation dependence. The paper does not test this itself.

**Standard practice.** Fit parameters and residuals are not given (P-10); this does not affect the symmetry assignment.

**Strongest reading.** The SHG away from defects has the angular dependence of a three-fold surface.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Six-lobed co- and cross-polarized patterns match a three-fold surface and agree with earlier PdTe2 work.

### B-03: surface susceptibility values

**Claim (verbatim).** "The second-order nonlinear susceptibility of PdTe2 surface (χ(2) ) was measured using a comparative method with crystalline quartz as a reference sample" (Sec. III.A; Fig. 2d: 4.3–5.0 nm²/V)

**Internal evidence.** Eq. B1 gives a prefactor of 2.8×10^-18 m²/V. The method cited [37] gives, for a sheet against bulk quartz, χ_sheet = χ_q · π NA² f /(4 n k0) · sqrt(I_s/I_q) [C-001, Eq. 3, multiplied by the sheet thickness]. With χ_q = 0.8×10^-12 m/V, NA = 0.95, f = 0.056 [C-003], n = 1.45 and λ = 820 nm:

π × 0.9025 × 0.056 = 0.159 (no units); 4 × 1.45 × (2π / 820×10^-9 m) = 4.44×10^7 m^-1; ratio 3.57×10^-9 m; × 0.8×10^-12 m/V = 2.86×10^-21 m²/V.

The printed prefactor is 2.8×10^-18 m²/V: the same digits, about 1000 times larger (P-11). To give 4.5–5 nm²/V with the printed prefactor needs an intensity ratio R of about 1 (taking n ≈ 2.2 and 1.7, the indices of Eq. B3, for the Fresnel terms); with 2.86×10^-21 it would need R ≈ 10^6. R and the quartz counts are not reported, so it cannot be told whether the prefactor is a misprint or the values are about 1000 times too large.

**Literature.** Heterodyne SHG on PdTe2 at 1.55 eV gives the in-plane element χ_yyy = (−1.3+3.5i)×10^-20 m²/V, magnitude 0.037 nm²/V, for the oxidized surface [C-002]. A normal-incidence co/cross six-lobe measurement probes this element. The value here is about 120 times larger. The same work quotes 4.32 nm²/V for the out-of-plane χ_zzz, which normal incidence barely drives and which gives no six-fold pattern. With the same quartz-referenced method, [C-003] reports sheet values of about 0.2–5×10^-20 m²/V (0.002–0.05 nm²/V) for monolayer MoSe2, MoS2 and WS2, about a hundred times below the PdTe2 value here.

**Alternatives.** Oxidation state, sample quality and the high-NA field components could differ between the two studies (the 0.95 NA objective has a longitudinal field that can drive χ_zzz, but that term would not give the six-lobed pattern of Fig. 2e,f, which has near-zero minima); [C-002] finds oxidation changes the SHG by factors of a few, not a hundred.

**Standard practice.** No R, pulse parameters or meaning of the error bars (P-2, P-3).

**Strongest reading.** SHG is detected; its absolute susceptibility is not established, and as printed is inconsistent with the paper's own method and with [C-002].

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. B1; C-001; C-002; C-003
- **Would settle it:** publish R, the quartz counts and the derivation of Eq. B1, and recompute Fig. 2d.
- **Summary:** Eq. B1's prefactor is about 1000 times the cited method's, and the values are about 120 times the in-plane susceptibility measured earlier on PdTe2.

### B-04: comparison with 2D materials

**Claim (verbatim).** "The optical second-order nonlinear surface susceptibility that we report is similar to, and in some cases surpasses, the second-order nonlinear susceptibility sheet of symmetry-broken two-dimensional materials" (App. B)

**Internal evidence.** Table I puts PdTe2 at 5.0 nm²/V.

**Literature.** WS2 5.9 follows from d_eff = 4.46 nm/V × 2 × 0.65 nm [C-008]. MoS2 3.3 matches the CVD sample of [C-009] (5×10^-9 m/V × 0.65 nm); the same source reports about 10^-7 m/V (≈65 nm²/V) for exfoliated flakes, which the table omits. WSe2 0.07 matches [C-010]. The other entries were not opened.

**Alternatives.** Not applicable.

**Standard practice.** Values at different wavelengths and on or off resonance are compared without comment.

**Strongest reading.** None until the PdTe2 value is corrected (B-03). If it is 1000 times smaller, PdTe2 lies far below the TMD monolayers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Table I, Eq. B1; C-001; C-008
- **Would settle it:** the corrected PdTe2 value, set beside values at matched wavelength.
- **Summary:** The ranking rests on a PdTe2 value that does not follow from the cited method.

### B-05: resonant SHG from surface states

**Claim (verbatim).** "We find that buried conduction and valence topological surface states of PdTe2 lead to resonant optical second-harmonic generation." (Abstract)

**Internal evidence.** The only spectral data are Fig. 2d, SHG energy 2.70–3.06 eV. The values are 4.28 to 4.99 nm²/V with error bars of 0.05 to 0.75. A constant (weighted mean 4.56) gives χ² = 18.4 for 11 degrees of freedom, about 7% probability of a larger value by chance, on error bars read from the figure. The total spread is 15% of the mean. There is no maximum with two flanks: the highest point is next to the edge at 3.02 eV. Fig. 1f is a labelled schematic; no measured or calculated band energies are given. Fig. 7l, from the defect study, shows SHG/I² falling about 25-fold from 2.6 to 3.0 eV, with no peak near 3 eV (P-13).

**Literature.** ARPES on PdTe2 locates a surface Dirac point about 1.75 eV below E_F [C-011]; it does not measure the unoccupied partner the resonance needs. [C-002] used a single pump energy. The precedent cited does not show this effect (B-06).

**Alternatives.** A smooth dependence from bulk interband transitions, dispersion of the refractive index entering Eq. B1, and wavelength dependence of pulse length or focus would each give a slow variation. None is tested.

**Standard practice.** A resonance claim needs a peak with flanks, energies of the initial and final states, and a link to the states (for instance doping or surface treatment).

**Strongest reading.** SHG efficiency is nearly constant, perhaps rising slightly, between 2.70 and 3.06 eV.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 1f, Fig. 7l
- **Would settle it:** SHG spectroscopy over roughly 2.2–3.6 eV with fixed pulse parameters showing a peak, plus surface-state energies from two-photon photoemission or calculation.
- **Summary:** The measured spectrum is flat within a narrow window; no resonance or surface-state energy is shown.

### B-06: precedent in topological insulators

**Claim (verbatim).** "Such an enhancement between buried conduction and valence band Dirac points has previously been witnessed in topological insulator photogalvanic effect studies" (Sec. V, Ref. [13])

**Internal evidence.** None; a cited statement.

**Literature.** The cited study of (Bi,Sb)2Te3 attributes the helicity-dependent photocurrent to transitions between surface states and bulk bands. On transitions between the two Dirac cones it says their contribution would contradict the observed gate dependence [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The source mentions such transitions as a possibility that should exist, and then argues they do not explain its data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** a source that observes a Dirac-to-Dirac resonance.
- **Summary:** The cited paper argues against the Dirac-to-Dirac explanation it is cited for.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
