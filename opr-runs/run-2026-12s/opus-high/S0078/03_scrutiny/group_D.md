# Group D: Forward modelling (plasma and MD)

Passages re-read: pp. 11–15 (Sec. II C), pp. 26–30 (plasma and plasma-surface methods), SI pp. 4–10. Fig. 7 read from the page image; Fig. 8a read by colour-bar matching on a 300-dpi crop (values in `00_extraction.md`, ±1 contour level ≈ ±20 %).

### D-01: Simulated stoichiometry 1.7 at the centre, 1.25 at the edge

**Check.** Fig. 7a shows x ≈ 1.72 flat to r ≈ 20 mm, falling to ≈ 1.25 at 50 mm, as stated. This is a model output at one condition (5 % O2, 0.5 Pa, V_rf = 250 V); its validity against experiment is judged in D-03 and E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7a shows the stated simulated profile, x ≈ 1.72 to 20 mm falling to ≈1.25 at 50 mm.

### D-02: Ar+ flux and energy profiles

**Check.** Fig. 7b: Γ_Ar+ ≈ 1.2 × 10¹⁸ m⁻² s⁻¹ to r ≈ 20 mm, then a roughly linear fall to ≈ 0.1 × 10¹⁸ (≈ 8 % of the centre value) at 50 mm; "to zero" is approximate. Fig. 7c: 26–28 eV inside 20 mm, ≈ 15–19 eV at the edge. Sanity check: with an Ar+/Si flux ratio of ≈ 1 (p. 13), Γ_Si ≈ 1.2 × 10¹⁸ m⁻² s⁻¹; at n_Si ≈ 2.2 × 10²⁸ m⁻³ for silica this is a growth rate of 1.2 × 10¹⁸ / 2.2 × 10²⁸ ≈ 5.5 × 10⁻¹¹ m/s ≈ 0.055 nm/s, or 1.8–8 nm for 32–145 s, a plausible thickness for these devices (the SI thermal model uses 6 nm films).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7b–c show the stated flux and energy profiles; the implied growth rate gives plausible film thicknesses.

### D-03: Stoichiometry is insensitive to the tenfold rate error

**Claim (verbatim).** "In contrast, the simulated Ar+ ion flux and the SiOx stoichiometry represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation." (p. 13)

**Internal evidence.** The paper states that the simulated SiOx deposition is too low by "approximately one order of magnitude" and attributes this mainly to an underestimated sputtering yield (p. 13). It also states that the film stoichiometry is "governed by the competing mechanism of sputtered Si deposition and oxidation from impinging O atoms … and O+2 ions" (p. 12). On the paper's own description, x depends on the ratio of oxidant flux to Si flux at the substrate. If the Si flux is ten times too small, the simulated oxidant-to-Si ratio is about ten times too large unless the oxidant flux is wrong by the same factor, so the simulated x (≈ 1.72 at the centre) would be biased toward oxidation. The argument for insensitivity is not given, and no measured composition (XPS, RBS, ellipsometry) across the wafer is reported. This matters because the centre value x ≈ 1.7 coincides with the MD threshold x ≈ 1.7 (D-07) on which the forward explanation rests.

**Literature.** The surface-coverage model is of the Berg type ([14]; C-007, record only), in which film composition is set by a flux balance; not opened, so not relied on.

**Alternatives.** A radially uniform rate error would preserve the shape of the profile but not its absolute level; an error that varies with r (the deposition profile is not shown) would change both.

**Standard practice.** P-27: validate the composition profile against a measurement, or show the sensitivity of x to a tenfold change in sputter yield.

**Strongest reading.** The ion flux, being a plasma quantity, may well be less affected; the stoichiometry may preserve its radial shape. Its absolute value, and hence where the wafer crosses x ≈ 1.7, is not shown to be robust.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12 (flux competition), p. 13 (tenfold rate error)
- **Would settle it:** the simulation rerun with the sputter yield scaled to match the measured rate, or a measured x(r) profile
- **Summary:** By the paper's own flux-balance description, a tenfold Si-flux error should bias x; insensitivity is asserted and unvalidated.

### D-04: Electron heating is not the primary origin

**Check.** The SI thermal model deposits one 25 eV electron in one surface cell, an upper bound, and finds relaxation within ≈ 1–10 ps (Fig. S5). The paper itself treats it as an upper-bound estimate. The conclusion follows for single-electron events.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An upper-bound single-electron heating estimate relaxes in picoseconds, supporting the stated conclusion.

### D-05: DB, NBO and V_O densities separated by an order of magnitude each

**Claim (verbatim).** "…occupy systematically distinct density scales, approximately separated by one order of magnitude each." (pp. 13–14)

**Internal evidence.** From Fig. 8a at Γ ratio 1, x = 1.7: n_DB ≈ 9.7, n_NBO ≈ 2.4, n_VO ≈ 0.69 nm⁻³: ratios ≈ 4.0 and ≈ 3.5. At Γ ratio 10⁻³, x = 1.7: 6.9, 0.69, 0.25: ratios 10 and 2.8. Over most of the map the separation is a factor 3–4 (about half a decade), reaching a decade only for DB/NBO at low flux.

**Strongest reading.** The three populations are ordered DB > NBO > V_O, separated by factors of ≈ 3–10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** the plotted values as a table
- **Summary:** Fig. 8a shows DB > NBO > V_O, but separated mostly by factors of 3–4, not a decade each.

### D-06: MD and device-derived V_O ranges are comparable

**Claim (verbatim).** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency" (p. 14)

**Internal evidence.** MD n_VO spans ≈ 0.06–0.9 nm⁻³ (Fig. 8a); the CIC regime values span 0.03–6 nm⁻³ (Fig. 6a); ⟨n_VO⟩ spans ≈ 0.11–1.1 nm⁻³ (Fig. 6b). The ranges overlap within an order of magnitude. At matched conditions the agreement is weaker: the wafer centre (x ≈ 1.7, Γ ratio ≈ 1) gives MD ≈ 0.7 nm⁻³ against ⟨n_VO⟩ ≈ 0.11–0.13, a factor ≈ 6. The paper itself says the CIC values are "effective latent descriptors … rather than direct physical concentrations" (p. 26), and they were chosen to span 10²⁵–10²⁷ m⁻³ by design [C-001], so overlap in range is weak evidence.

**Strongest reading.** MD and the effective CIC densities fall in the same order of magnitude, 0.1–1 nm⁻³.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a, 6b, 8a; p. 26; C-001
- **Would settle it:** the comparison at matched (x, Γ ratio) for centre and edge, with uncertainties
- **Summary:** The ranges overlap within an order of magnitude, but differ ≈6× at the matched wafer-centre condition.

### D-07: Topological transition near x ≈ 1.7

**Claim (verbatim).** "As shown in Figure 8 b), the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes." (p. 14)

**Internal evidence.** Fig. 8b: n_Si-Si/n_Si-O is in the lowest grey band (≈ 0–0.1) for x ≳ 1.65–1.7 at all fluxes and rises steadily to ≈ 0.9 at x = 1.0. That is an onset of Si–Si bonding at x ≈ 1.7, followed by a continuous increase, not a discontinuity. The structures come from one sequential series (each lower-x structure made from the previous one, p. 28), and no replicas are mentioned, so the onset location carries an unknown statistical uncertainty. The Si–Si cutoff of 2.7 Å (p. 29) is generous relative to the Si–Si bond length, which would shift the onset.

**Alternatives.** The onset location depending on the cutoff, the quench rate or the single-series preparation: not tested (P-11, P-28).

**Strongest reading.** In this MD series, Si–Si bonding appears below x ≈ 1.7 and grows continuously with oxygen deficiency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; pp. 28–29
- **Would settle it:** the onset location from several independently prepared series and two bond cutoffs
- **Summary:** Fig. 8b shows an onset of Si–Si bonding near x ≈ 1.7 in one series; "transition between two regimes" is an interpretation of a continuous rise.

### D-08: Simulated density and stress within experimental ranges

**Claim (verbatim).** "For SiO2 -like compositions, the simulated mass density (Figure 8 c) and residual stress (between −53.48 MPa and −456.45 MPa; Supplementary Information) remain within experimentally reported ranges for ion-assisted sputtered silica" (p. 15)

**Internal evidence.** Density 2.20–2.30 g cm⁻³ at x = 2 (Fig. 8c) lies inside the quoted 1.91–2.38 g cm⁻³. Recomputed cell density at x = 2: (1150 × 28.086 + 2300 × 15.999) u × 1.6605 × 10⁻²⁴ g/u / (3.65 × 3.75 × 3.75 × 10⁻²¹ cm³) = 1.147 × 10⁻¹⁹ g / 5.133 × 10⁻²⁰ cm³ = 2.24 g cm⁻³, consistent. For stress, the SI reports that further equilibration changed stress-related quantities by "up to 166.56 %" (SI p. 10), so values quoted to 0.01 MPa are not robust. The stress proxy −(pxx + pyy + pzz)/3 with pzz ≈ 0 equals 2/3 of the in-plane biaxial stress (p. 30); without the factor 3/2 the comparison with measured film stress is off by 50 %, which would put the upper value near −685 MPa, outside the −1 to −440 MPa range quoted. The literature ranges [38], [39] were not opened (unverified) and are wide.

**Strongest reading.** The simulated a-SiO2 density is consistent with sputtered silica; the stress comparison is order-of-magnitude only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c, p. 15, p. 30, SI p. 10
- **Would settle it:** biaxial stress (with the 3/2 factor) from equilibrated configurations, with replica scatter
- **Summary:** Density agrees and the cell density recomputes to 2.24 g/cm³; stress values are not robust (≤167 % change) and the 2/3 proxy factor is not applied.

### D-09: The MD regimes are the atomistic basis of the reconstructed landscapes

**Claim (verbatim).** "These distinct formation mechanisms provide the atomistic basis for the previously reconstructed defect state landscapes and their process-dependent functional variability." (p. 15; Sec. IV p. 18)

**Internal evidence.** Direction agrees: the plasma model gives lower x toward the edge (Fig. 7a), MD gives more V_O and Si–Si bonding at lower x (Fig. 8a, b), and the reconstructed ⟨n_VO⟩ rises toward the edge (Fig. 6b). Size does not. At Γ ratio 1, MD n_VO goes from ≈ 0.69 (x = 1.7) to ≈ 0.86 (x = 1.25), ×1.25; at Γ ratio 0.1, from ≈ 0.37 to ≈ 0.6–0.69, ×1.7–1.9. The reconstructed ⟨n_VO⟩ at 125 W/50 s rises from 0.13 to 1.1 nm⁻³, ×8.5 (×3 with an arithmetic mean, C-08). The edge ion flux falls about tenfold (Fig. 7b); if Γ_Si does not fall as much, the edge sits at lower Γ ratio, where MD gives fewer V_O, so the predicted contrast shrinks further. Three further gaps: the plasma model is run at one condition only (5 % O2, V_rf = 250 V) and has no mapping to the 125 W and 200 W experiments, so the "process-dependent" part (power and time effects, C-11, B-06) has no forward counterpart; MD uses 35 eV ions where the plasma model gives 15–28 eV (D-10); and the absolute x profile is not validated (D-03). The CIC n_VO is not the same quantity as MD n_VO (p. 26).

**Alternatives.** Radial thickness and Cu-loading profiles (C-003), and energetic O− bombardment (C-004), would also produce a centre-to-edge trend; neither is examined (see E-04).

**Standard practice.** P-13, P-27, P-28: a quantitative forward prediction of yields or ⟨n_VO⟩ versus r for both powers.

**Strongest reading.** The forward simulations offer a plausible, directionally consistent mechanism (more oxygen-deficient film toward the edge, hence more V_O and Si–Si bonding) for one process condition; they do not reproduce the size of the reconstructed radial contrast or its power dependence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6b, 7, 8a; pp. 26–27 (one plasma condition); C-003; C-004
- **Would settle it:** plasma simulations at the 125 W and 200 W conditions, combined with MD at the simulated energies, predicting ⟨n_VO⟩(r) quantitatively
- **Summary:** Forward models agree with the reconstruction in direction only: MD V_O varies <2× across the simulated x range against 3–8× reconstructed, and power is not simulated.

### D-10: 35 eV ion energy based on the plasma simulations

**Claim (verbatim).** "Ar ions were inserted at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section." (pp. 28–29)

**Internal evidence.** The plasma simulations report a mean Ar+ energy of 25–27 eV at the centre (≈ 28 eV at 10–20 mm) and ≈ 15–19 eV at the edge (Fig. 7c, p. 12); the SI gives a bulk plasma potential up to ≈ 30 V (SI p. 4), which bounds the sheath energy of a singly charged ion arriving at a grounded substrate at about 30 eV. 35 eV lies above every mean energy the plasma model reports and above that bound. No other quantity from the plasma model (e.g., a high-energy tail) is cited for the choice.

**Strongest reading.** MD was run at a single energy somewhat above the simulated Ar+ mean energies; the defect maps are for 35 eV, not for the radially varying 15–28 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c, p. 12; SI p. 4; Fig. 8 caption
- **Would settle it:** the derivation of 35 eV from the plasma output, or MD rerun at 15 and 27 eV
- **Summary:** The plasma model's own mean Ar+ energies are 15–28 eV, below the 35 eV said to be based on them.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-09 (E-02, E-04)
- Registry changes made in this phase: none
