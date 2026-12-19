# Group E: Critical-current oscillation and the effective-medium description

Evidence note. In v2 the plot of Ic(H) is replaced by "Ref. [XX]" and "figure26" (pp. 29-32). The plot is in v1 of the same preprint (v1 Fig. 26, T = 4 K, Cu20wt%Nb, Ic/Ic0 from 0 to 200 Oe, 5 Oe steps). Blocks below use v1 Fig. 26 where the v2 claim has no figure, and say so. Values from it are read from an embedded 736 × 583 pixel image, to about ± 0.01 in Ic/Ic0 and ± 2 Oe.

### E-01: Central maximum and a long tail

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail" (Abstract; p. 33)

**Internal evidence.** At 2 K (Fig. 16) the zero-field curve crosses the 10⁻⁷ V criterion at about 0.17 A and the curves for higher field cross at progressively lower current. At 4 K (Fig. 18, left) Ic falls from about 0.16 A at 0 Oe to about 0.095 A at 16 Oe. In v1 Fig. 26, Ic/Ic0 falls to 0.69 at 15 Oe and 0.38 at 40 Oe and then lies between 0.02 and 0.10 up to 200 Oe: a central maximum and a tail. Two things disagree. Fig. 17 (also T = 4 K, Cu20wt%Nb) shows the curves for 1.9-20 Oe superposed with the onset of voltage near 40 mA, with no field dependence, against 160 → 95 mA over 0-16 Oe in Fig. 18. And the curve for 22 Oe in Fig. 18 (right) crosses 10⁻⁷ V near 0.25 A, above Ic(0), although v1 Fig. 26 puts Ic(22 Oe)/Ic0 near 0.55. "Ic(H,T)" is shown at two temperatures only, each at one cooldown.

**Literature.** A monotonic decay from H = 0 followed by a low tail is the usual shape in granular superconductors (C-007 for a granular niobium nitride example, full text).

**Alternatives.** Different samples or cooldowns for Figs. 17 and 18; self-field and heating at 0.1-0.2 A.

**Standard practice.** One dataset per condition, with the V(I) curves behind each Ic and a repeat (P-9, P-18, P-28).

**Strongest reading.** At 2 K and 4 K the critical current of Cu20wt%Nb is largest at zero field and falls to about a tenth of that value by 200 Oe in Figs. 16, 18 and v1 Fig. 26; Fig. 17 shows no such dependence at 4 K and is not reconciled.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 16-18, p. 32; v1 Fig. 26
- **Would settle it:** the Ic(H) plot at several temperatures from one cooldown, with the V(I) curves, and an explanation of Fig. 17.
- **Summary:** A central maximum and a tail are shown at 4 K, but two 4 K datasets of one sample disagree and the T dependence is not shown.

### E-02: Oscillations of period ΔH ≈ 24 Oe

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe" (Abstract; p. 3; Eq. 56; p. 33)

**Internal evidence.** v2 shows no data for this: only the text of pp. 29-32 and Eq. 56. In v1 Fig. 26 the points beyond 55 Oe lie between 0.02 and 0.10 of Ic0, with local maxima near 65 (0.105), 85-90 (≈ 0.08), 110 (≈ 0.085), 135 (≈ 0.085) Oe and minima near 55, 100, 120, 140 Oe. The peak-to-trough amplitude of 0.04-0.08 Ic0 (6-12 mA of 156 mA) is about two to three times the point-to-point scatter (≈ 0.02-0.03) and each maximum rests on one or two points taken 5 Oe apart, so a 24 Oe period is covered by about five points. There are no error bars, no repeat, no sweep in the other direction, and no FFT or fit of a period. The vertical dotted lines at 40, 65, 88, 112, 136 Oe are drawn at a 24 Oe spacing and are not data. The sequence also contains an abrupt drop from 0.29 at 50 Oe to 0.02 at 55 Oe. The criterion, 10⁻⁷ V, is about five times the noise of ± 2 × 10⁻⁸ V of Fig. 18 and the curves of its right panel carry offsets of ≈ 3 × 10⁻⁸ V. The field axis comes from a calibration at zero field (C-006 reports remnant fields of up to 25 Oe).

**Literature.** Oscillations in magnetoresistance of granular NbN nanowires have periods tied to vortex entry and geometry (C-007, full text), which shows that periodic structures in granular samples have other sources.

**Alternatives.** Scatter of a noisy criterion, flux entry or jumps, heating, field-axis error, and a smooth model curve with noise.

**Standard practice.** An oscillation is shown with repeats, both sweep directions, a noise floor and a spectrum (P-10, P-21, P-27, P-28).

**Strongest reading.** Ic(H) at 4 K between 55 and 200 Oe has non-monotonic structure of amplitude about 5 % of Ic(0) whose maxima are spaced by about 24 ± 3 Oe where marked; whether it is reproducible and above noise is not shown. In v2 itself nothing is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 32 (no plot), Eq. 56; v1 Fig. 26; C-006; C-007
- **Would settle it:** Ic(H) on a 1-2 Oe grid, both sweep directions, repeated runs and cooldowns, with error bars and a Fourier analysis.
- **Summary:** The oscillation is a few-point structure of amplitude near the scatter, shown without repeats, and not shown at all in v2.

### E-03: Quantum interference between coupled grains

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract; pp. 29-33)

**Internal evidence.** The attribution rests on Eqs. 57-62: Φ0 = ΔH·⟨a⟩ with ΔH = 24 Oe gives ⟨a⟩ = 8.6 × 10⁻⁹ cm² (recomputed: correct), the equivalent circle has diameter 1.047 μm, called "excellent agreement" by the paper with an SEM spacing of 1.20 μm (E-06). The area at the stated period is about (0.93 μm)². The SEM images in v1 show grains of 3-7 μm and spacings of 5-15 μm; an interference loop of that size would give a period of order 0.1-1 Oe (Φ0 divided by a circle of 5-15 μm diameter: 1.0 to 0.12 Oe), not 24 Oe. A grain spacing of 1.2 μm is itself between grains of Nb in Cu, so the interference path would be a Josephson link across about 1 μm of Cu, which needs proximity coupling over that length. In the diffusive Cu of the evaporated Nb-Cu-Nb links of C-004 (measured D ≈ 0.01 m²/s; effective lengths 0.85-1.8 μm, Thouless energies 2-9 μeV, i.e. 23-105 mK; measured in a dilution refrigerator at about 0.05-0.8 K) the normal-metal length ξ_N = (ħD/2πk_BT)^½ is about 55 nm at 4 K, and exp(-L/ξ_N) for L = 1.2 μm is of order 10⁻¹⁰ (my estimate). In clean Cu the relevant length is ħv_F/2πk_BT, about 0.5 μm at 4 K (my estimate from a textbook Fermi velocity of 1.57 × 10⁶ m/s, not from a source opened in this run), and the suppression would be of order 10⁻¹-10⁻². The paper gives no mean free path or diffusion constant for its Cu (its ρ_Cu = 2.12 × 10⁻⁹ Ω·cm in Eq. 26 would imply a long one, while dissolved Nb shortens it), so the length argument is a flag and not a refutation: at 4 K, kBT is 40-170 times the Thouless energies of C-004, and coupling across 1.2 μm of Cu is much weaker than in those sub-kelvin devices, by a factor between about 10⁻² and 10⁻¹⁰ depending on the Cu purity. The model of Ref. [23] was not accessible. A 3D random array does not have a single loop area, so a clean periodic modulation at one ΔH is not expected from an array with a spread of areas.

**Literature.** C-004; C-007; Ref. [23] not opened. C-007 also proposes Fraunhofer-type interference of intergranular critical currents (ΔH ≈ 1.8Φ0/L²) as one origin of granular magnetoresistance oscillations, which fits the paper's reading in principle; there the oscillations were reproducible in two samples, analysed by FFT, and tested against temperature and field orientation, the tests absent here.

**Alternatives.** Noise and scatter (E-02); flux entry into grains and geometric effects (C-007); a connected Nb network with its own field dependence (C-005, abstract); field-axis error (C-006).

**Standard practice.** Show that the period is independent of temperature and scales with geometry, that the oscillation survives repeats, and exclude other periodicities (P-7, P-27).

**Strongest reading.** If the oscillation (E-02) is real, an area of 8.6 × 10⁻⁹ cm² per flux quantum is a consistent number; nothing else in the paper tests that it is an interference of Josephson links.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Eqs. 57-62, p. 6; v1 Fig. 6; C-004; C-007
- **Would settle it:** the period against temperature, against sample cross-section and against a deliberately varied grain spacing, with the oscillation shown to be reproducible.
- **Summary:** The attribution rests on a few-point feature and a loop area that agrees with only one of the paper's inconsistent size numbers; coupling through 1 μm of Cu at 4 K is weak, and its strength is not stated.

### E-04: Flux gradients destroy phase coherence

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations." (Abstract; p. 33)

**Internal evidence.** Asserted. No phase is measured. In v1 Fig. 26 the structure becomes smaller than its scatter above about 140-200 Oe, where Ic is already below 0.05-0.1 Ic0, which is also what the decay of an envelope would give; and the model curve is not fitted to this region. The paper's own Hc2J = 199.25 Oe is quoted as where the oscillations vanish (p. 32), but that field is a loop feature (B-07).

**Literature.** In granular NbN nanowires the loss of oscillations at higher field is tied to flux entering the grains (C-007).

**Alternatives.** Falling signal-to-noise as Ic falls; flux entering grains.

**Standard practice.** A mechanism for loss of coherence needs more than the loss of a feature (P-7, P-12).

**Strongest reading.** The Ic(H) structure at 4 K is not visible above about 140-200 Oe; the mechanism is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 32; v1 Fig. 26; C-007
- **Would settle it:** the dependence of the loss of oscillations on temperature and on Ic, shown to be distinct from the noise floor.
- **Summary:** The oscillation-like structure fades into scatter above about 140-200 Oe; the randomized phase is asserted.

### E-05: Effective-medium theory describes the results

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current" (Abstract; p. 34)

**Internal evidence.** The description is Eqs. 38-56, from Ref. [23]. The paper says its results are explained "without any change or mathematical adjustment" (p. 29). The fit has free parameters: H1 = Hc1J = 15 Oe, ζ, R/λ_c = 1.5 and λ_j = 0.06 cm (Eqs. 47-52), a prefactor 0.82, and an exponent changed from 1/2 to 2 (Eq. 55) to enlarge the oscillations. R is half the strip width (0.1 cm), not a grain scale, and λ_j = 600 μm is of the order of the sample. In v1 Fig. 26 the model curves miss the data: at 40 Oe they give about 0.25 and 0.21 against 0.38; neither reproduces the drop from 0.29 to 0.02 between 50 and 55 Oe; the solid (exponent 1/2) curve lies 0.03-0.08 above the data at 60-100 Oe and close to them above about 120 Oe; and between 60 and 200 Oe the dotted (exponent 2) curve lies 0.05-0.12 above data of 0.02-0.10. The v2 text has no plot. "Correlated" refers to H1 taken from an M(H) curve at 4 K (E-09) and to field values quoted for the same sample. Ref. [23] could not be opened.

**Literature.** Ref. [23] (Phase 4 file ref_23): not accessible.

**Alternatives.** Any monotonically decaying function with free scale parameters fits a decay of Ic.

**Standard practice.** Fit parameters stated with errors, tested independently, with residuals shown (P-2, P-8, P-10).

**Strongest reading.** A decaying curve with an oscillatory correction is drawn through the data with adjustable parameters; its agreement is qualitative in v1 and not shown in v2.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 29-32, Eqs. 45-55; v1 Fig. 26
- **Would settle it:** the fit with parameters, uncertainties and residuals, with H1 and λ_c measured independently.
- **Summary:** The model has adjustable parameters, was altered to enhance the oscillation, and misses the data in v1 Fig. 26; v2 shows no fit.

### E-06: Junction diameter in "excellent agreement" with SEM

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (p. 33)

**Internal evidence.** The inferred ⟨d⟩ = 1.0475 μm and the SEM ⟨d_m⟩ = 1.20 μm differ by 13 % in length, 24 % in area. They are different quantities: ⟨d⟩ is the diameter of a contact area assumed circular; d_m is a distance between grains. A square cell of 1.2 μm gives ΔH = 14.4 Oe and a circle of the same diameter 18.3 Oe, 25-40 % below 24 Oe. d_m = 1.2 μm is inconsistent with the other numbers of p. 6 (A-04) and with the v1 images (E-03). The comparison depends on ΔH (E-02) which is not established.

**Literature.** Ref. [16] not opened.

**Alternatives.** Not applicable.

**Standard practice.** An independent check needs the same quantity measured two ways with uncertainties (P-4, P-15).

**Strongest reading.** 1.05 and 1.20 μm are numbers of the same order; they are not an independent confirmation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 6, p. 33, Eqs. 57-62; v1 Fig. 6
- **Would settle it:** the SEM statistic with definitions and a period measured on samples of different spacing.
- **Summary:** The agreement is between different quantities, without uncertainties, from inconsistent microstructure numbers.

### E-07: Agreement of the exponent-2 curve

**Claim (verbatim).** "provides a clearer idea of the agreement of the model with our experimental results for the sample Cu20wt%Nb. The line in Ref. [XX] represents this with excellent agreement between the results." (p. 32)

**Internal evidence.** The statement refers to a figure not in v2. In v1 Fig. 26 the dotted curve of Eq. 55 has bumps near 65, 88, 112, 136 Oe placed at the guide lines but sits 0.05-0.12 above the data between 60 and 200 Oe, is below it near 40 Oe, and has no feature matching the 0.02 drop at 55 Oe. Changing the exponent from 1/2 to 2 changes the model of Ref. [23] and is justified only by a clearer picture.

**Literature.** Ref. [23] not opened.

**Alternatives.** Not applicable.

**Standard practice.** State the model that was tested; do not alter it to enhance a feature (P-10).

**Strongest reading.** In v1 the curve has the right qualitative shape (decay with weak bumps) and is not in excellent agreement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 32, Eq. 55; v1 Fig. 26
- **Would settle it:** the residuals of the exponent-1/2 fit.
- **Summary:** The exponent was changed to enlarge the oscillations, and the figure that shows the fit lies off the data.

### E-08: R/λ_c ≈ 1.5 is typical

**Check.** R = L/2 = 0.1 cm is half the strip width, λ_j = 0.06 cm = 600 μm (Eqs. 50-52) and "typical for granular superconductors (mainly based on Nb grain)" has no source. Neither length is a grain-scale quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 31-32, Eqs. 48-52
- **Would settle it:** a reference with typical λ_c for such arrays.
- **Summary:** A ratio used as a fit parameter is called typical without a source.

### E-09: H1 = Hc1J = 15 Oe at 4 K

**Claim (verbatim).** "value measured in the curveM × H ( T =4 K )" (p. 31)

**Internal evidence.** In v1 Fig. 26 (inset) H* ≈ Hc1J ≈ 15 Oe at 4 K. The same sample has Hc1J = 99.93 Oe at 2 K (Fig. 13) and v1 Fig. 25 (inset) has a HcJ(T) line of ≈ 0.3 kOe at 4.2 K, so Hc1J is 15, 100 and 300 Oe by three routes. Some of the spread is temperature (2 K, 4 K, 4.2 K), but the usual 1 - (T/TcJ)² law with TcJ = 7.01 K would take 99.93 Oe at 2 K only to about 73 Oe at 4 K, not 15 Oe, and the 300 Oe line is not defined as Hc1J. The Ic(H) fit depends on H1 (Eq. 46).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 31, Fig. 13; v1 Figs. 25, 26
- **Would settle it:** one definition of Hc1J and its temperature dependence.
- **Summary:** Hc1J takes three different values for one sample at 2-4 K.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
