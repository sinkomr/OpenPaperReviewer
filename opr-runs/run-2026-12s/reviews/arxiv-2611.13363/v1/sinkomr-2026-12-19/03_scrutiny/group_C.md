# Group C: Re O2 edge

### C-01: Blueshift of the ~45 eV feature

**Check.** Fig. 2b (read at enlarged scale, ±0.1 eV): at 0.07 ps the experiment has maxima at ≈44.9 and ≈46.1 eV; at 1.7 ps one maximum at ≈46.3 eV with a shoulder near 45 eV and lower overall amplitude. The SVD reconstruction (Fig. S2c) shows the same drift. The text describes the 45 eV band as "shifting"; the data are equally described by the lower-energy component decaying faster than the one near 46.3 eV (this is taken up in C-05 and C-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Spectral weight moves from ≈45 eV to ≈46.3 eV as the amplitude falls (Figs. 2a, 2b, S2c).

### C-02: BSE agreement at 0.07 ps

**Claim (verbatim).** "This theoretical assignment agrees well with experimental spectra immediately following photoexcitation" (p. 6)

**Internal evidence.** Fig. 2b: the theory curve (Eh = 3.1 eV, Ee = 2.0 eV) has its lower peak at ≈44.0 eV and a minimum at ≈44.9 eV; the experiment has a maximum at ≈44.9 eV (the dashed "VB" line) and no minimum there. The lower-energy peak positions therefore differ by ≈0.9 eV (44.9 − 44.0), and where the theory has a trough the data have a peak. The upper peak (≈45.9 theory, ≈46.1 experiment), the falling edge near 46.5–47 and the dip near 48 eV are reproduced within about 0.2–0.4 eV. Curves are normalised and offset arbitrarily ("Normalized Intensity (a.u.)"); no quantitative misfit measure is given. The Se-edge ground-state comparison (Fig. S3b) also shows structure the theory misses (see D-01).

**Literature.** BSE core-level methods [30–33] are established for ground-state spectra; their excited-state state-filling extension is the authors' own [33], opened in Phase 7: its state-filling calculations modify "the valence and conduction band occupations ... at the band edges" and were validated on transition-metal oxides, not on a layered cluster semiconductor [C-014]; [32] was read at abstract level [C-015].

**Alternatives.** Missing physics in a state-filling-only model: carrier-density-dependent screening and band-gap renormalisation (C-08), broadening, lattice heating, polaron formation [C-001, C-003, C-004].

**Standard practice.** A quantitative comparison with defined scaling (P-20, P-26).

**Strongest reading.** The envelope (positive band between ≈44 and 46.5 eV, steep fall, negative dip near 48 eV) is reproduced qualitatively; the fine structure is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, p. 6
- **Would settle it:** a quantitative misfit between theory and experiment with the scaling stated.
- **Summary:** Envelope matches; the 44 eV region disagrees by ≈0.9 eV and in sign of curvature.

### C-03: Positive band is hole state filling

**Claim (verbatim).** "the increased absorption between ~44–46.5 eV is primarily due to the photoexcited hole population in the VBs" (p. 6)

**Internal evidence.** The BSE holes-only spectra (Fig. 2c top, S4a) give positive bands near 44 and 46 eV whose weights vary with the hole cutoff; the electron-only spectra (Fig. 2c bottom) are negative or near zero between 44 and 47 eV. The state-filling picture is the standard first-order reading [C-004]. The same 46 eV band is assigned to band-gap renormalisation by the SVD (C-08), so the 44–46.5 eV window may contain more than hole filling.

**Literature.** [34] supports state filling in Si but also states that the charged bands interact, causing "broadening and band gap renormalization" [C-004]; [35] reports a blue shift from screening of the core exciton [C-003].

**Alternatives.** Core-exciton screening (blue shift), band-gap renormalisation (red shift), lattice heating, polaron formation, all of which are density dependent and are absent from the BSE model; the paper does not test any by a fluence series.

**Standard practice.** Fluence dependence of the amplitudes and shifts (P-6, P-24).

**Strongest reading.** Hole state filling is the main contributor to the positive band in the BSE comparison; other contributions are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c, S4; C-003, C-004
- **Would settle it:** pump-fluence series of the Re O2 spectra.
- **Summary:** Hole filling is the leading contribution; density-dependent effects are not excluded.

### C-04: Negative band is electron blocking

**Claim (verbatim).** "the decrease in absorption from ~46.5–49 eV is well described by photoexcited electrons occupying CBs and blocking XUV transitions" (p. 6)

**Internal evidence.** In the electron-only BSE series (Fig. 2c bottom, S4b) the response between 44 and 47 eV is near zero for all cutoffs; the negative features appear at ≥47.5 eV and below ≈43 eV. The experimental dip is centred at ≈48.0 eV (Fig. 2b), but the steep falling edge from 46.3 to 47.5 eV is part of the hole spectrum in the model. The measured window ends at 49 eV, truncating the electron-sensitive region. The claim therefore holds for the feature near 48 eV only.

**Literature.** As C-03.

**Alternatives.** Hole-feature lineshape change and shifts at the falling edge; BGR (C-08).

**Standard practice.** Show the experimental region above 49 eV, where the electron response is largest in the model.

**Strongest reading.** The dip near 48 eV is consistent with electron blocking; the 46.5–47.5 eV falling edge is not an electron feature in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c, S4b
- **Would settle it:** extend the XUV window above 49 eV.
- **Summary:** Only the ≈48 eV dip, not the whole 46.5–49 eV range, is an electron feature in the model.

### C-05: Holes thermalize, electrons do not

**Claim (verbatim).** "significant thermalization of holes at the Re O2 edge following photoexcitation, but minimal thermalization of electrons." (pp. 6–7)

**Internal evidence.** The hole half is reasonable: the 44.9 eV band decays on ≈0.8 ps (Fig. 2d) and the BSE reproduces a lower-energy loss of weight when the hole cutoff is lowered (Fig. 2c top). The electron half rests on one fixed electron cutoff (2.0 eV, the colour code in Fig. 2c reads yellow, not orange as in the caption) that was not varied: the electron-only curves differ between cutoffs mainly below 43 eV and above 47.5 eV (Fig. S4b), at the edges of the window. The SVD says the electron+BGR components are an order of magnitude weaker (largest features +5.6 × 10^-5 at ≈44.7 eV and −8.4 × 10^-5 at ≈46.5 eV against ≈1.1 × 10^-3 for component 1: ratio ≈0.05–0.08; Fig. S2a,b), so a modest electron shift would sit near the noise (pre-time-zero scatter in Fig. 4a is ≈0.7 × 10^-4, read from six points). "Minimal thermalization" therefore means no electron energy relaxation was resolved by the data. Text and caption disagree on the 1.7 ps cutoffs (text: Ee and Eh both 2.0 eV, p. 6; caption: electrons 2.0, holes 1.5 eV, p. 5). The paper says the dip near 47.8 eV "does not shift spectrally or experience a decrease in amplitude" (p. 5), which would be direct evidence; its own Fig. S2a does not bear it out: the dip sits in component 1 at a fixed 47.97 eV (a rank-one component cannot move) and falls from −2.4 to −1.5 × 10^-4 between 0.07 and 1.5 ps (−38%, the same fraction as the hole band), which carrier loss explains as well as an absence of relaxation.

**Literature.** Strong exciton–acoustic-polaron coupling and band flattening at room temperature in this material [C-001, C-006] are ordinary reasons for little spectral change in carrier energy distributions; carrier loss by Auger recombination in Re6Se8Cl2 [C-007] and screening-driven shifts [C-003] are not discussed.

**Alternatives.** Low sensitivity to electrons (≈5–8% amplitude); excess energy held by holes; polaron formation; carrier loss, which also lowers the amplitudes with τ ≈ 1 ps at a density of ≈1 pair per cell.

**Standard practice.** Test the electron cutoff as a free parameter at each time and quantify the fit (P-20, P-21, P-26).

**Strongest reading.** At the Re edge the hole-sensitive signal evolves as if holes cool toward the band edge; no electron relaxation is resolved at the sensitivity of the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c, S2, S4; pp. 5–6; C-001, C-007
- **Would settle it:** global fit of the delay-resolved spectra with free Ee(t), Eh(t), amplitude and a shift, with uncertainties, plus a pump-fluence series.
- **Summary:** Hole cooling is plausible; "minimal electron thermalization" means unresolved, from a fixed, untested cutoff.

### C-06: Time constant and shift

**Claim (verbatim).** "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV (Fig. 2d)." (p. 7)

**Internal evidence.** Fig. 2d shows the ΔOD averaged over ≈44–45 eV: a rise to ≈9 × 10^-4 within ≈0.15 ps and a decay with τ = 0.8 ± 0.2 ps to a plateau of ≈2.7 × 10^-4 (the trace ends at ≈1.85 ps, about 2τ). It is an intensity trace, not a peak position; the 0.4 eV shift is not displayed in any figure. The two peaks in Fig. 2b differ by ≈1.4 eV (46.3 − 44.9), so the 0.4 eV value cannot be derived from what is shown. The meaning of "±" (fit standard error?), the fit function and the window choice are not given. A decay of this window can arise from a shift, from amplitude loss or from carrier loss.

**Literature.** None specific.

**Alternatives.** Carrier recombination (C-007), differential decay of two overlapping bands.

**Standard practice.** Report the fit function, fit range and parameter uncertainties, and track peak position versus time (P-3, P-10).

**Strongest reading.** The 44–45 eV signal decays with τ ≈ 0.8 ps (uncertainty definition not given); the 0.4 eV shift is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 7
- **Would settle it:** peak position and width versus delay with uncertainties, and the fit function.
- **Summary:** The 0.8 ps decay is shown; the quoted 0.4 eV shift is not.

### C-07: SVD component 1

**Claim (verbatim).** "The first component is best described by hole thermalization in the VBs, as demonstrated by our BSE theory in Figure 2c (top)." (p. 7)

**Internal evidence.** Fig. S2a shows component 1 at four delays. Read from the panel (±0.03): the ratio of its heights at ≈45.2 and ≈46.3 eV is 0.86, 0.86, 0.87 and 0.85 at 0.07, 0.35, 0.90 and 1.5 ps, i.e. identical shape, falling amplitude (11 → 6.8 × 10^-4 at 46.3 eV). That is expected: a single SVD component has one fixed spectrum multiplied by a time-dependent weight. A change of line shape, which is what hole thermalization produces in the BSE (the ≈44 eV peak disappears as Eh is lowered, Fig. 2c top), cannot be carried by one component. Component 1 can therefore describe hole state filling and its decay, not thermalization. Its peaks (≈45.2 and ≈46.3 eV) also do not coincide with those of the BSE hole curves (≈44.0 and ≈46.0 eV). Component 1 also holds the negative feature at 47.97 eV (−2.4 × 10^-4 at 0.07 ps, a fixed −0.22 times the 46.3 eV peak), so it is not a pure hole spectrum. No singular values, variance explained or time-dependent weights are shown (SI Note 3). Severity re-rated in Phase 7: the paper's hole-thermalization conclusion rests on the lineouts and BSE of Figs. 2a–2c (p. 5, "The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases in amplitude"; p. 7, "well described by BSE theory modeling hole thermalization"), which do not need the SVD, so rewording this sentence leaves that conclusion standing; the SVD decomposition as a headline is judged under G-01 and C-08.

**Literature.** No source is cited for this assignment; [39] shows a fuller SVD/Fourier analysis with a justified component count [C-002].

**Alternatives.** A rotation of the first two components would mix shift and amplitude; the SVD basis is not unique for physical species.

**Standard practice.** Show singular values, weights V(t) and residuals, and justify the number of components (P-8, P-25).

**Strongest reading.** Component 1 is a hole-like state-filling spectrum whose weight decays; thermalization is carried by the remaining components or a nonlinear model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a, Fig. 2c, p. 7; C-002
- **Would settle it:** singular values, V(t) of all components, and a constrained fit separating amplitude, shift and width.
- **Summary:** A single SVD component has fixed shape, so it cannot represent a thermalization-driven line-shape change.

### C-08: Band-gap renormalisation at 46.5 eV

**Claim (verbatim).** "SVD reveals that BGR is observed around ~46.5 eV" (p. 7)

**Internal evidence.** The assignment rests on component 3 (Fig. S2b), plotted only as a weighted average with component 2 (weights not stated): a dispersive feature, positive at ≈44.7 eV and negative (−8 × 10^-5 at 0.07 ps) at ≈46.5 eV, ≈5–8% of component 1. Fig. 2a labels "BGR" on a band that is positive in ΔOD, whereas the S2b feature at 46.5 eV is negative; the sign is not reconciled. The BSE (state filling only, no BGR) already gives a main peak near 46 eV (Fig. 2c, S4a), so the 46.5 eV region has a non-BGR explanation; and a dispersive derivative-like feature is what a small shift or reshaping of the main band would produce. No BSE calculation with a reduced gap is shown.

**Literature.** [35] is cited for the mechanism [C-003]; the opened source reports carrier-induced screening of the core exciton, a blue shift, and a negligible (≈4 meV) renormalisation of the transition energy, with no statement on band-gap renormalisation or red shift in its text. [34] mentions renormalisation in Si [C-004].

**Alternatives.** Line-shape change of the hole band, core-exciton screening, lattice-induced edge shifts (the oscillating edge shift in Te [C-002]), heating.

**Standard practice.** A calculation or a control that distinguishes a gap shift from filling (P-7, P-24, P-25).

**Strongest reading.** A weak dispersive component accompanies the main band; its identification as band-gap renormalisation is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2c, S2b, p. 7; C-003
- **Would settle it:** BSE spectra for a reduced-gap ground state and a fluence series of the 46.5 eV feature.
- **Summary:** The BGR label has no calculation behind it and conflicts with the sign and with the state-filling peak at 46 eV.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05, C-07
- Registry changes made in this phase: none
