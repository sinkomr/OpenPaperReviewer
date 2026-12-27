# Phase 3, Group E: Weak antilocalization analysis

Re-read for this group: Sec. III.B (pp. 7-8), Eq. (2), Fig. 4 and Fig. 5 (zoomed), Supplementary Fig. S8, the texts of references [55] (C-006), [56] (C-007), [57] (C-008) and the abstracts of [45] (C-019) and [43] (C-013). Quantities recomputed: the prefactor α from the plotted Δσ, characteristic lengths from the fitted fields, mean free paths and the characteristic field B_e, and the exponent of l_φ(T) read from the plotted fit curves.

### E-01: Sharp linear dip near zero field in low-temperature MR

**Check.** Fig. 4(b) and 4(c) (22.3 and 32.5 nm) show V-shaped, linear-in-|B| cusps over about 1 to 2 T at 2 to 12 K, and Fig. 4(d) (41.2 nm) at 10 to 30 K; the 11.4 nm curve at 2 K in Fig. 4(a) is rounded, so the feature is film and temperature dependent. As an observation of a low-field cusp it holds. It is linear in |B|, not the square-root or logarithmic form of a weak antilocalization cusp, and it is large (tens of percent); what it is caused by is the subject of E-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: A pronounced weak antilocalization effect

**Claim (verbatim).** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract; Sec. III.B, pp. 7-8; Fig. 4, Fig. 5(a); Conclusions)

**Internal evidence.** (1) Magnitude: weak antilocalization changes the sheet conductance by about e²/(πh) = 1.2e-5 S per channel. For the 11.4 nm film (about 32 S per square at 2 K, from ρ0 in Table S1) that is a relative change of about 4e-7, whereas the cusp of Fig. 4 is tens of percent. The fit reaches this size only with a prefactor α of about 1e6 (E-03). (2) Diffusive condition: the Hikami-Larkin-Nagaoka form needs the elastic mean free path l_e far below l_φ and fields far below B_e = ħ/(4e·l_e²). The paper's own numbers give l_e of 250 to 285 nm for the fitted 2DEG (n about 3e13 cm-2, µ about 3000) and 4 to 23 µm for the film (ρ0 and n = 2e21 cm-3), so B_e is 2 to 3 mT or less, while the fit runs from 0 to 5 T and returns l_φ of about 30 to 35 nm, below l_e. (3) Dimensionality: the 2D form needs l_φ above the thickness; for the 22.3 nm film l_φ falls below it above about 15 K (Fig. 5(e)). (4) No test of WAL is given: no field-angle dependence, no fit restricted to low field, no uncertainties.

**Literature.** [57] states that its use of the model is valid because the field is "much smaller than the Be ... of the order of 100 T" [C-008]; [56] checked that the diffusive regime holds up to 4 T for LAO/STO [C-007], whose mean free path is a few nanometres. Both express the correction in units of e²/(πh) with a prefactor of order one. [45] gives the theory for two-dimensional systems (abstract only, C-019). [43] attributes a V-shaped linear MR of SrNbO3/STO to a mobility-driven mechanism [C-013].

**Alternatives.** Classical orbital magnetoresistance of a channel with µB near 1 (µ about 4000 cm² V-1 s-1 at a few tesla), linear MR from mobility fluctuations or compensated carriers [C-013], electron-electron interaction corrections, and a multi-channel superposition. The paper does not separate them.

**Standard practice.** Fit the sub-0.3 T magnetoconductance in units of e²/(πh) with an order-one prefactor, show the angular dependence, and check that l_e is below l_φ (P-23, P-24, P-27, P-3).

**Strongest reading.** A low-field cusp exists in several films at low temperature (E-01); its identification with weak antilocalization is not established, and the analysis puts the "quantum" correction at the scale of the classical magnetoconductance.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), Eq. (2), pp. 8-9; Fig. S8, p. 23; C-007; C-006
- **Would settle it:** Low-field (below 0.3 T) magnetoconductance in units of e2/(pi h), with angle dependence, fitted with an order-unity prefactor.

### E-03: A prefactor of about 1e6 said to be common in 3D conductors

**Claim (verbatim).** "We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (Sec. III.B, p. 8; Eq. (2))

**Internal evidence.** The needed prefactor can be recomputed from Fig. 5(a). With Δσ about -500 S/µm at 5 T for the 22.3 nm film and e²/(πh·t) = 5.5e-4 S/µm, α = 9e5; for the 11.4 nm film (Fig. S8(a): Δσ about -2.75e3 S/µm at 5 T, about 90 % of its zero-field conductivity) α = 2.5e6. So the fitted α only restates that Δσ is of classical size, 45 % of the zero-field conductivity for the 22.3 nm film. A film of 22 nm has about 55 unit cells; if every cell layer were an independent two-dimensional channel, α could not exceed about 55, five orders below the fitted value. The sentence gives no source for "commonly observed".

**Literature.** [56] and [30] express Δσ in units of e²/(πh) with the prefactor fixed at order one [C-007, C-002]; [55] reports fields and lengths from the same form [C-006]. I found no source in which a prefactor of 1e6 is physical.

**Alternatives.** The fit absorbs a classical or non-WAL contribution into α (together with the quadratic term D·B²), and the other parameters (B_φ, B_SO) then carry no quantum-interference meaning.

**Standard practice.** Report α, which should be about 1/2 per channel in 2D, with its uncertainty, and treat a value far from one as evidence that the model does not apply (P-7, P-8, P-16, P-23, P-24).

**Strongest reading.** The fit needs α of about 1e6, which is the size of the classical conductance change; it does not describe quantum interference.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), Eq. (2), p. 8-9; Fig. S8(a), p. 23; C-007; C-006
- **Would settle it:** The cited case where such a prefactor arises, with its derivation, or a fit with prefactor near one on the sub-0.3 T range.

### E-04: The HLN expression fits all curves below 50 K

**Claim (verbatim).** "The complete expression accurately fits the experimental MC data at all temperatures below 50 K, as highlighted in Fig. 5(a)." (Sec. III.B, p. 8; Fig. 5(a); Fig. S8)

**Internal evidence.** Fig. 5(a) overlays the fit on the 22.3 nm film at 2 to 50 K over 0 to 5 T, and Fig. S8 gives 11.4, 32.5 and 41.2 nm; the curves follow smooth, monotonic falls of up to 500 S/µm. Four free parameters (α, B_φ, B_SO and D) fit smooth monotonic curves easily; on a 500 S/µm scale the sub-0.5 T region, where weak antilocalization would live, is a few percent of the axis. No residuals, fit range rationale, parameter covariance or uncertainties are given (P-3, P-10, P-21, P-22), and B_φ and B_SO show the fit instability of E-07.

**Literature.** [45] gives the formula [C-019]; the fits in [55] and [56] are in the diffusive range with fixed prefactors [C-006, C-007].

**Alternatives.** Any smooth sub-linear field dependence would be fitted equally well by four parameters, including the classical orbital magnetoconductance.

**Standard practice.** Show residuals, restrict to the low-field window, give uncertainties and compare with a model without the quantum terms (P-3, P-10, P-21, P-22).

**Strongest reading.** The expression follows the plotted curves; whether it describes the cusp, which is the quantity of interest, cannot be judged from what is shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), p. 9; Fig. S8, p. 23
- **Would settle it:** Residuals, parameter uncertainties and fits over sub-0.3 T and 0-5 T ranges compared.

### E-05: Fitted fields said to match LAO/STO values

**Check.** The fitted B_SO of 1 to 10 T and B_φ of 0.1 to 4 T are read correctly from Fig. 5(b) and 5(c). [55] reports B_SO of 0.35 to 0.65 T and B_φ of 0.15 to 0.25 T for LAO/STO [C-006], and the quoted LAO/STO ranges and the "1.5 K" belong to [56] [C-007]. The paper's B_SO therefore extends above the LAO/STO values, and the numbers come from a fit with a prefactor of 1e6 over a field range outside the diffusive limit (E-02, E-03), so the comparison of numbers carries little weight (P-14, P-16, P-24).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-008; paper: Fig. 5(b), 5(c), p. 9
- **Would settle it:** A table of the compared fields, with the sources, temperatures and fit forms.

### E-06: Spin-orbit field exceeds the dephasing field below 50 K

**Check.** From Fig. 5(b) and 5(c), B_SO is about 1.2 T at 2 K against B_φ of 0.15 to 0.2 T, a ratio of 6 to 8, and about 2 to 3 at 20 to 30 K; at 50 K the ratio is 0.4 to 1.4 (B_φ 1.8 to 3.8 T, B_SO 1.6 to 2.7 T), so "below 50 K" holds for T below 50 K but not at it. The numerical statement is right; the physical conclusion that spin-orbit scattering dominates needs a valid weak-antilocalization fit (E-03).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 5(b), 5(c), p. 9
- **Would settle it:** A valid weak-antilocalization fit (see E-02 and E-03) giving B_SO and B_phi with uncertainties.

### E-07: Spin-orbit field roughly temperature independent

**Check.** B_SO stays between 1.2 and 2.7 T in all four films except for two spikes: 10.1 T (11.4 nm, 12 K) and 5.1 T (32.5 nm, 12 K), a factor up to 8 above the neighbouring values; the 22.3 and 41.2 nm films are flat. The description "apart from an anomalous rise near 10 K" is fair for these two, and [55] reports a temperature-independent B_SO for LAO/STO [C-006]. Spikes where B_φ is also scattered are typical of a poorly determined fit, so the values are not independent measurements of a physical field.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(c), p. 9; C-006
- **Would settle it:** Repeated measurements of the 7-12 K anomaly and fit uncertainties.

### E-08: Phase-coherence length of about 35 nm at 10 K

**Check.** The relation l = (ħ/4eB)^(1/2) applied to the fitted B_φ gives 35, 32, 29 and 34 nm at 10 K and 11, 6.6, 8.5 and 9.7 nm at 50 K for 11.4, 22.3, 32.5 and 41.2 nm, as plotted in Fig. 5(e). The values match the text, the text's "comparable to the 22-nm film thickness" is 1.5 times it, and as physical coherence lengths they inherit the problems of E-02 and E-03 (P-3, P-16). The fitted l_φ is also far below the mean free path implied by the paper's own transport (E-02).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 5(b), 5(e), p. 9
- **Would settle it:** Coherence lengths from a valid fit, with uncertainties, for each film.

### E-09: Coherence length above thickness taken as proof of quality

**Check.** The phase-coherence length is set by inelastic scattering and rises on cooling; it exceeds the 22 nm thickness only below about 15 K (Fig. 5(e)). It is not a measure of "structural and electronic quality", and in a very clean metal (RRR near 3900, l_e of micrometres) a coherence length of 30 nm below the mean free path signals that the diffusive model does not apply, not that the film is exceptional (P-7, P-11).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(e), p. 9
- **Would settle it:** Coherence length against a controlled series of defect density.

### E-10: Exponent p = 1/2 for the temperature dependence of l_φ

**Check.** In Fig. 5(e) the fitted curves, labelled "~T^-0.5", fall from about 34 to 37 nm at 10 K to about 9.5 to 11 nm at 50 K for the 41.2 and 11.4 nm films and from 33 to 8 nm for the 22.3 nm film: factors of 3.4 to 4.1, an exponent of about 0.75 to 0.9, whereas T^-0.5 gives a factor 2.2 (15 nm at 50 K). The 30 K points (15 to 17 nm) also sit on the steeper curves. The stated exponent is contradicted by the paper's own plotted fits; an exponent near 3/4 is what 3D electron-electron dephasing gives, and l_φ is below the film thickness above about 15 K (P-15, P-17, P-22).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(e), p. 9
- **Would settle it:** Fit of l_phi(T) on logarithmic axes with the exponent and its uncertainty.

### E-11: Electron-electron scattering as the dephasing mechanism

**Check.** For two-dimensional electron-electron dephasing B_φ rises linearly in T and l_φ falls as T^-1/2 [C-006]; this is what the stated p = 1/2 would mean. The fitted B_φ rises 10 to 24 times from 10 to 50 K (a five-fold rise in T), steeper than linear, and E-10 shows the plotted exponent is not 1/2, so the assignment to e-e dephasing is not shown (the review of [58], abstract only, C-021, adds nothing specific). Above 15 K the film is in a 3D regime where the exponents differ (P-7, P-23).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-10
- **Basis:** C-021; C-006; C-003
- **Would settle it:** B_phi(T) from a valid fit, tested against the linear and the other power laws.

## Group E summary

- Verdicts: 1 Supported, 6 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
