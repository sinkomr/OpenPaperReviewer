# Group B: Raman study of CrPS4

Values read from plots come from panels cropped at 300 dpi; the fit curves were digitised by colour and calibrated on the axis ticks (reading uncertainty about 0.005 cm⁻¹ for Fig. 2a, b and 0.02 cm⁻¹ for the other panels). Thermal factors use k = 0.695 cm⁻¹/K.

### B-01: CrS6 modes deviate at T*, PS4 modes at TN

**Claim (verbatim).** "It is worth noting that Raman modes related to CrS6 octahedra showed deviation from anharmonic behaviour at T*, whereas modes related to PS4 tetrahedra (A8, A9) showed deviation at TN." (Sec. 3B, p. 5)

**Internal evidence.** In Fig. 2 the statement holds for the six modes selected: B1 and B3 soften on cooling below about 100-120 K (B1 from 85.90 at 120 K to 85.59 at 4 K; B3 from 156.57 to 156.0), A3 rises above its curve below about 120 K, B4 falls below its curve under about 110 K, and A8 and A9 follow their curves down to about 50 K and rise only near and below TN. The softening of B1 and B3 on cooling is visible in the raw points and does not depend on any baseline. Fig. S5 and Table S1 do not bear out the general rule. A5 (266.5 cm⁻¹, "Cr-S octahedra breathing") follows its curve at every temperature, and B6 and A7 follow theirs to within about 0.1 cm⁻¹. A4 and B5 (both "In-plane P-S symmetric motion") and A10 ("P-S tetrahedra breathing") flatten below their curves under about 90-100 K, well above TN.

**Literature.** The mode assignments are taken from [28]; only its abstract was read, which reports an anomaly of "the nominally non-magnetic P-S rocking mode" and does not give the assignments [C-007].

**Alternatives.** The curves are not the stated model with the mode frequency (B-02), so where a deviation begins depends on an empirical baseline. For B1, B3 and A3 the deviation is large against any reasonable baseline; for B4, A4, B5 and A10 it is 0.1-0.2 cm⁻¹ and baseline-dependent.

**Standard practice.** All 19 modes should be classified by one stated criterion (P-20); the selection shown in Fig. 2 is described only as "selected" (P-17).

**Strongest reading.** Several low-frequency modes with Cr motion (B1, B2, B3, A3, B4) show anomalies setting in at about 100-120 K, and the two highest PS4 breathing modes shown in Fig. 2 show them only near TN. The division is not clean: at least one Cr-S breathing mode shows nothing at T*, and three P-S modes deviate well above TN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. S5 (A5, A4, B5, A10); Table S1
- **Would settle it:** A table of Δω(T) for all 19 modes against one physically constrained baseline, with the onset criterion stated.
- **Summary:** True for the six modes in Fig. 2, but Fig. S5 shows a Cr-S breathing mode with no T* anomaly and P-S modes deviating well above TN.

### B-02: Curves are fits of Eqs. 1 and 2

**Claim (verbatim).** "The temperature evolution of the Raman mode position and width is fitted using equations 1 and 2, respectively (solid red line in Figures 2,3 and Figure S5)." (Sec. 3B, p. 5)

**Internal evidence.** Eq. 1 is ω(0) − A[1 + 2/(exp(ħω/2kT) − 1)], the decay of the phonon into two phonons of half its energy. The paper does not define ω in the exponent, give fitted parameters or state a fit range (P-2). If ω is the mode frequency, the curves drawn for the low-frequency modes are not Eq. 1:

- B1 (84.8 cm⁻¹): the thermal factor 2/(exp(61.0 K/T) − 1) is 3.02 at 120 K and 8.54 at 290 K. The red curve falls 0.299 cm⁻¹ between 120 and 290 K (85.898 to 85.599), so A = 0.299/5.52 = 0.054 cm⁻¹ and Eq. 1 then requires a further rise of 0.054 × 3.02 = 0.16 cm⁻¹ between 120 K and 5 K. The red curve rises 0.002 cm⁻¹.
- A least-squares fit of Eq. 1 to the digitised curves with the exponent's ω left free reproduces them (rms 0.0003 to 0.007 cm⁻¹) with ω ≈ 1360 cm⁻¹ for B1, 800 cm⁻¹ for B3 (155 cm⁻¹), 567 cm⁻¹ for A8 (407 cm⁻¹) and 546 cm⁻¹ for A9 (519 cm⁻¹). For B1 and B3 that exceeds the highest phonon in Table S1 (607.6 cm⁻¹), so the curve cannot be read as decay into two real phonons.
- Eq. 2 has one parameter, so Γ(290 K)/Γ(5 K) is fixed at 1 + 2/(exp(ħω/2kT) − 1): 9.5 for B1, 2.15 for A8, 1.76 for A9. The green curves give 1.43/0.57 = 2.5, 5.09/1.81 = 2.8 and 5.38/2.00 = 2.7.

**Literature.** The model is attributed to [45]; its record was confirmed but its text was not opened [C-001], so the meaning of ω there is taken from Eq. 1 as the paper prints it.

**Alternatives.** The curves are consistent with Eq. 1 and a generalised Eq. 2 in which the exponent's frequency (and for the widths a constant term) are free. That is an empirical saturating function, which is a legitimate baseline only if it is said to be one and its fit range is given.

**Standard practice.** P-22: decay channel fixed by the mode, parameters and fit window reported. Not done. P-10: no test of the baseline's sensitivity to the window.

**Strongest reading.** The curves are smooth empirical baselines of the general shape of Eqs. 1 and 2, with more freedom than the equations as printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1, 2 (p. 5); Fig. 2a, b, e, f; Fig. 3a, e, f; Table S1
- **Would settle it:** The fitted parameters, the definition of ω and the fit range for each mode, with the fit repeated for ω fixed at the mode frequency.
- **Summary:** With ω the mode frequency the drawn curves are not Eqs. 1 and 2; they match only with a free frequency of up to about 1360 cm⁻¹, so the baseline is empirical.

### B-03: Deviation below about 130 K and a change at TN

**Claim (verbatim).** "The fit matches well up to 130 K, while a significant deviation from the anharmonic behaviour is observed below ~130 K, along with a sudden change at TN (40 K)." (Sec. 3B, p. 5)

**Internal evidence.** For B1, B3, A3 and B4 (Fig. 2a-d) and B2 (Fig. S5) the points leave the curves at about 100-120 K. For B1 the points above 120 K scatter by up to 0.05 cm⁻¹ around the curve (85.88 at 200 K against a curve at 85.835; 85.72 at 240 K against about 85.76) with error bars of about 0.01, so "matches well" is loose there, but the departure below 120 K is 0.3 cm⁻¹ and monotonic. For A8, A9 (Fig. 2e, f) and A5, A7, B7 (Fig. S5) there is no deviation below 130 K until about 50 K. The change near TN is visible in A3, A8, A9 and in the linewidth of A3 (Fig. 3c). The anomalies have opposite signs in different modes (B1 softens, A3 hardens, A8 is unaffected), which excludes a drift of the wavenumber calibration or of the sample temperature as their cause.

**Literature.** Anomalies at TN are said to agree with [28]; its abstract reports phonon modes "influenced by magnetic ordering in CrPS4" [C-007].

**Alternatives.** The onset temperature is where the data leave a curve that was evidently fitted to the data above it; with points every 10-20 K the onset is known to about ± 15 K. Whether it is 120 or 130 K is not resolved (the text says both).

**Standard practice.** P-3: no uncertainty on T*. P-21: scatter above 120 K exceeds the error bars for B1.

**Strongest reading.** A subset of modes departs from a smooth high-temperature trend below 110 ± 15 K, and several modes change again near TN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. S5
- **Would settle it:** Onset temperatures with uncertainties for each mode, from data taken in 5 K steps between 80 and 160 K.
- **Summary:** Holds for B1, B2, B3, A3 and B4 with an onset of 110 ± 15 K; several other modes deviate only near TN.

### B-04: Spin-phonon coupling up to T* with local lattice distortion

**Claim (verbatim).** "Temperature-dependent Raman spectroscopy reveals spin-phonon coupling persisting up to T* (~120 K), concomitant with local lattice distortion." (Abstract, p. 1)

**Internal evidence.** What the Raman data show is B-03: mode-dependent frequency anomalies of 0.2-0.6 cm⁻¹ (about 0.4% for B1 and B3) and about 4 cm⁻¹ (2%) for A3, setting in near 110 K. Two further steps are needed for the claim. (i) That the anomalies are caused by spin correlations. The only quantitative link offered is Eq. 3, whose order parameter (1 − T/TN)^γ is zero above TN and therefore says nothing about 38-120 K; in Fig. S6 the fitted lines nevertheless run to about 100 K (B-05). No magnetic-field dependence, no comparison with a measured spin correlation function and no lattice-parameter correction is shown. (ii) That a local lattice distortion occurs. The paper contains no structural measurement as a function of temperature; the distortion is inferred from the same Raman anomalies and from the b-axis anomaly reported in [29].

**Literature.** [29] reports that b decreases on warming, "reaching a minimum at 140 K" (arXiv version, full text), and its published abstract says its calculations allow "the impact of spin ordering on the spectral position of Raman transitions in CrPS4 to be explained, as well as the anomalous temperature shifts of some of them" [C-004]. That work therefore confirms the lattice anomaly, attributes it to magnetoelastic coupling, and already links anomalous Raman shifts to the lattice parameters. [59] finds that chain neighbours "remain ferromagnetically correlated to 100 K" [C-005] (full text). Both make the paper's proposal plausible; neither is a measurement on these samples.

**Alternatives.** A lattice (quasi-harmonic) origin: an anomalous thermal expansion of b near 130 K, as the paper itself cites, shifts mode frequencies through the mode Grüneisen parameters with no spin term. A frequency change of 0.4% needs a strain of the order of 0.2-0.4% for a Grüneisen parameter of 1-2; whether the b anomaly is of that size was not checked, and the paper does not address it. Nothing in the paper separates the two origins. The spin origin and the lattice origin may also both be true, with the lattice anomaly itself magnetoelastic; that is the paper's proposal, and it is not tested.

**Standard practice.** P-24: separation of spin and lattice contributions; P-12: one technique carries the claim.

**Strongest reading.** Raman spectroscopy shows mode-selective phonon anomalies setting in at 110 ± 15 K, far above TN, in the temperature range where earlier work reports a lattice anomaly and where another study reports short-range magnetic correlations. That is compatible with spin-phonon coupling above TN; it does not reveal it, and no lattice distortion is measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S5, S6; Eq. 3 (p. 6); Sec. 5 (p. 14); C-004
- **Would settle it:** Temperature-dependent lattice parameters or pair-distribution data on the same crystal, used to subtract the quasi-harmonic shift mode by mode, together with Raman spectra in a magnetic field between TN and T*.
- **Summary:** Phonon anomalies above TN are shown, but their spin origin is not separated from a lattice origin and no lattice distortion is measured.

### B-05: Spin-phonon coupling constants (Table 1)

**Claim (verbatim).** "We calculated the spin-phonon coupling constant and listed it in Table 1 for each Raman mode; the fitting by equation 3 is shown in supplementary Figure S6." (Sec. 3B, p. 6)

**Internal evidence.** Table 1 gives 12 values, without units or uncertainties (P-3), for 12 of the 19 modes; Fig. S6 shows fits for 8. Recomputing −λS² with S = 3/2 and comparing with the lowest-temperature Δω in Fig. S6: B1 −0.24 against −0.31; B3 −0.56 against −0.61; A3 +3.09 against +3.9; B4 −0.14 against −0.18; A8 +0.59 against +0.65; A9 +0.72 against +0.70; A11 −1.69 against −2.1; A6 −1.10 against −0.75 cm⁻¹. Seven agree to 10-30%, which shows the tabulated values are in cm⁻¹ and of the right size; A6 differs by about 45%. Eq. 3 contains TN, but the fitted lines in Fig. S6 reach zero near 100 K for B1, B3, A3, B4, A6 and A11 and near 50-55 K for A8 and A9. The temperature and exponent actually used are not given (P-2). Each Δω also inherits the baseline of B-02 (P-4).

**Literature.** The form is attributed to [49]-[51]; [C-009] is the standard source for Δω = λ⟨Si·Sj⟩, record confirmed, text not opened.

**Alternatives.** A mean-field order parameter that vanishes at 100 K is not the magnetic order parameter of a material with TN = 38 K; the fitted lines are then an empirical description of Δω(T).

**Standard practice.** Units, uncertainties and fit parameters (P-3, P-16).

**Strongest reading.** Table 1 gives, to about 30%, the size of the low-temperature frequency anomaly of each listed mode divided by S².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. S6; Eq. 3
- **Would settle it:** The fitted TN, γ and λ with uncertainties for every mode, and units in Table 1.
- **Summary:** The values reproduce the low-temperature anomalies to about 30%, but the fits use an order-parameter temperature near 100 K, not TN, and carry no units or uncertainties.

### B-06: A3 has the largest coupling constant

**Claim (verbatim).** "Among all active Raman modes, the A3 mode associated with CrS6 octahedral breathing exhibits the largest spin-phonon coupling constant." (Sec. 6, p. 16)

**Internal evidence.** In Table 1 the magnitude for A3 (1.375) is the largest; the next are A11 (0.75) and A6 (0.49). Fig. 2c shows the corresponding anomaly, about +4 cm⁻¹ at 4 K, an order of magnitude larger than for any other mode. Table 1 covers 12 of the 19 "active Raman modes"; A5 and B6, also breathing modes of the octahedra, are not listed, and Fig. S5 shows their anomalies to be below about 0.2 cm⁻¹, so the ranking is unlikely to change. The A3 peak is unusual: its width is 6-10 cm⁻¹ with error bars of about ± 1.5 cm⁻¹ above TN and falls to about 1 cm⁻¹ below TN (Fig. 3c), and A2 lies 9 cm⁻¹ away. How the two peaks were separated is not described (P-8).

**Literature.** None opened for this claim.

**Alternatives.** If the fit of the broad A3 peak exchanges weight with A2 as the temperature changes, part of the apparent 4 cm⁻¹ shift could come from the decomposition.

**Standard practice.** Raw spectra of the 160-190 cm⁻¹ region at several temperatures would show it; Fig. S4 is too small to check.

**Strongest reading.** Of the 12 modes tabulated, A3 has the largest anomaly and the largest tabulated constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Figs. 2c, 3c; Fig. S5
- **Would settle it:** Fitted spectra of the A2/A3 region at each temperature, and constants for all 19 modes.
- **Summary:** A3 has the largest value among the 12 modes tabulated; the remaining 7 are not listed and the fit of the broad A3 peak is not shown.

### B-07: Linewidths of CrS6 modes deviate at T*

**Claim (verbatim).** "The linewidth of Raman modes related to CrS6 octahedral vibrations also showed deviations from anharmonic behaviour (Figure 3) at T*." (Sec. 3B, p. 6)

**Internal evidence.** In Fig. 3 the points for B1 and B3 lie above the green curves below about 110 K (by up to 0.2 cm⁻¹) and those for B4 lie below the curve (by up to 0.3 cm⁻¹); A8 and A9 follow their curves. The widths concerned are 0.56-1.0 cm⁻¹, while the methods give "an overall spectral resolution of ~1 cm-1" (p. 3). Widths at or below the instrumental width are dominated by the instrument unless it has been deconvolved, and no correction is described (P-23). The curves are not Eq. 2 as printed (B-02). The A3 widths scatter between 6 and 10 cm⁻¹ with ± 1.5 cm⁻¹ error bars above TN and show no feature at T*; the clear change in A3 is at TN.

**Literature.** None opened.

**Alternatives.** With widths near the resolution, a deviation of 0.1-0.3 cm⁻¹ from an empirical curve can come from the instrument function, from the fit window of the curve or from the choice of a Lorentzian where a Voigt profile is needed.

**Standard practice.** P-23 and P-22.

**Strongest reading.** For B1, B3 and B4 the plotted widths depart by 0.1-0.3 cm⁻¹ from the drawn curves below about 110 K, with opposite signs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Sec. 2 (Raman, p. 3)
- **Would settle it:** The instrument function measured on a narrow reference line and widths obtained from Voigt fits with it fixed.
- **Summary:** Departures of 0.1-0.3 cm⁻¹ from the drawn curves are plotted, but the widths are at or below the stated 1 cm⁻¹ resolution and the curves are not Eq. 2.

### B-08: No new peaks, so no structural transition

**Check.** Fig. S4 shows the stacked spectra from 4 to 300 K with no additional line appearing, and the 19 modes of Table S1 are tracked continuously in Figs. 2 and S5. The paper words the inference as "suggesting", which is as far as the absence of new Raman lines goes: it argues against a change of translational or point symmetry, and does not exclude a transition that keeps the symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No new line appears between 4 and 300 K, and the paper draws only the hedged conclusion this allows.

### B-09: Raman confirmed an isostructural modification

**Claim (verbatim).** "Our temperature-dependent Raman study confirmed this isostructural modification." (Sec. 5, p. 14)

**Internal evidence.** "This" refers to a "temperature-dependent modification of CrS6 octahedra" inferred from a b-axis minimum near 130 K in [29]. The Raman evidence is the set of anomalies of B-01 and B-03 plus the absence of new modes (B-08). A change of a phonon frequency by 0.4% shows that some force constant changes; it does not show which bond lengths or angles change, or that any do beyond ordinary thermal contraction, and it is equally the signature the paper attributes to spin-phonon coupling at fixed structure. The same data cannot confirm both.

**Literature.** [29] reports from powder X-ray diffraction that b decreases on warming, "reaching a minimum at 140 K", and attributes the anisotropic expansion to "an interplay of magnetostriction, lattice dynamics and/or crystal electric field effects" [C-004] (arXiv version, full text, read in Phase 7). The premise is therefore confirmed, at 140 K where the paper says about 130 K. [29] does not describe a distortion of the CrS6 octahedra.

**Alternatives.** Spin-dependent force constants with no structural change; anharmonic effects beyond the baseline used.

**Standard practice.** A structural statement needs a structural probe as a function of temperature (diffraction refinement of Cr-S distances, EXAFS or pair-distribution analysis) (P-7, P-12). The XAS comparison offered later is assessed under C-07.

**Strongest reading.** The Raman study shows no new modes (B-08) and phonon anomalies setting in at 110 ± 15 K, close to the 140 K minimum of b that [29] measured by diffraction. It is consistent with a symmetry-preserving lattice change in that range and adds a second probe to it; it does not identify a change of the CrS6 octahedra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 (p. 14); Figs. 2, 3, S4; Sec. 2 (no temperature-dependent structural measurement); C-004
- **Would settle it:** Refined Cr-S and Cr-Cr distances against temperature across 80-160 K on these crystals.
- **Summary:** Raman shows no symmetry change and anomalies near the b-axis minimum measured in [29], consistent with an isostructural change; it cannot identify a CrS6 distortion, and the paper has no structural data against temperature.

## Group B summary

- Verdicts: 1 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (baseline, used again in group E), B-04 and B-09 (used by F-01, F-02, C-06)
- Registry changes made in this phase: none
