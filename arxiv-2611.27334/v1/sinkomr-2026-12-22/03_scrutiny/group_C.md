# Phase 3: Group C, crystal-field analysis

### C-01: 97 % pure ground state

**Claim (verbatim).** "yields a ground-state doublet that is ∼ 97% pure" (Abstract; Table V)

**Internal evidence.** Diagonalizing Table IV reproduces Table V (levels 0, 16.16, 32.8, 63.2, 83.8 K; 97.2 % |±7/2⟩; 2.46 µB). A pure |±7/2⟩ doublet has at most gJ × 7/2 = (8/11)(3.5) = 2.55 µB. With the fitted molecular field λc = 1.539 mol/emu, the calculated moment at 2 K along c is 2.50 µB at 9 T and 2.51 µB at 20 T, against 2.90 µB in Fig. 1a and 3.031 µB in Table II. A field along c cannot raise it much: it commutes with Jz, and the |9/2⟩-dominated level it could cross to lies 33 K up, about 67 T away. Two further checks fail. Mean-field theory with these parameters orders where λc χc(T) = 1, at 3.5 K, not 11 K (λ would need to be about 5.2 mol/emu). The fit curves in Fig. 4b do not follow from Table IV (claim C-02).

**Literature.** The inelastic neutron study [50] used measured excitations to fix NdAlSi's scheme [C-005]; no such data exist here.

**Alternatives.** Conduction-electron polarization would have to add 0.4 µB; the paper does not argue for it. A different solution, for example with sizeable B6 terms (set to zero) or a |±9/2⟩-rich ground state, could give a larger moment; this is a hypothesis not tested here. Local m = ±2 terms from mixing lower the purity: adding half of NdAlSi's m = ±2 values gives 95 %, the full values 63 %.

**Standard practice.** Check the solution against unfitted observables and give parameter uncertainties (P-11, P-2).

**Strongest reading.** With D2d imposed and sixth-order terms zero, the quoted parameters give a 97 % |±7/2⟩ doublet as a matter of arithmetic. That doublet does not describe NdGaSi's measured moment.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table IV, Table V, Figs. 1a, 2, 4
- **Would settle it:** Inelastic neutron scattering CEF excitations, and a refit that must reproduce the 2 K saturation moment and the θ anisotropy.
- **Summary:** The fitted ground state allows at most 2.50 µB, below the measured 2.9-3.03 µB.

### C-02: susceptibility fit

**Claim (verbatim).** "Black lines indicate the CEF fit (Eqn. 3)" (Fig. 4 caption, panel (b))

**Internal evidence.** From the 600 dpi crop, the black curves read 115 (c) and 169 (a) mol Oe/emu at 250 K. Table IV with Eq. 3 gives 143 and 156. The difference is a nearly constant susceptibility offset, about +1.7e-3 emu/mol for c and −0.5e-3 for a, at 100, 200 and 250 K. The paper reports no χ0 values, and the axis says χ0 has been subtracted from the data.

**Literature.** [37] reports fitted χ0 of order 1e-4 emu/mol for related compounds [C-006].

**Alternatives.** The curves may include per-axis χ0 terms left out of the text. Then the fit depends on offsets about ten times larger than those in [37], of opposite sign, which absorb most of the high-temperature anisotropy that would otherwise constrain B20.

**Standard practice.** Report every fitted parameter, including χ0 (P-4, P-7).

**Strongest reading.** Some curves, with undisclosed parameters, follow the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Table IV
- **Would settle it:** The full parameter list and code, including χ0 for each axis.
- **Summary:** Table IV with Eq. 3 does not give the plotted curves; unreported offsets of both signs are needed.

### C-03: specific-heat agreement

**Claim (verbatim).** "with a good agreement to the Cm (T ) data" (Sec. IV.A.2)

**Internal evidence.** The calculated curve matches the roughly 6 J/mol K shoulder. At 80 K the data are about 0.4 and the curve 1.0 J/mol K. In Fig. 4a NdGaSi lies below LaGaSi above about 90 K, so the extracted magnetic heat capacity turns negative; no mass correction is described.

**Literature.** My recalculation from Table IV gives 5.7 J/mol K at 11 K, matching the plotted curve.

**Alternatives.** Many level schemes give a similar Schottky shape.

**Standard practice.** A mass-scaled phonon reference (P-4).

**Strongest reading.** The data above TC are compatible with the level scheme within a few J/mol K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4c
- **Would settle it:** A rescaled LaGaSi subtraction with an error band.
- **Summary:** The broad anomaly is reproduced in outline; the subtraction is unreliable at higher temperature.

### C-04: entropy agreement

**Check.** The curves agree visually above 11 K. This tests the level energies only, weakly, and not the wavefunctions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c inset
- **Summary:** The calculated and measured entropy overlap above TC in the inset.

### C-05: 15 K magnetization check

**Claim (verbatim).** "The good agreement between the calculated curve and the experimental data, without any further adjustment, further supports the derived CEF scheme" (Sec. IV.A.2)

**Internal evidence.** Fig. 4d, B∥c: at 9 T the data are 2.48 ± 0.04 µB and the curve 2.29 ± 0.04 µB, and below about 3 T the curve lies above the data. The hard-axis curve fits. My calculation with Table IV and Eq. 7 reproduces the hard-axis curve (1.16 µB) but gives 1.98 µB along c. The data already reach the fitted doublet's maximum at 15 K and 9 T.

**Literature.** None needed.

**Alternatives.** Demagnetization would not remove an 0.2 µB high-field deficit.

**Standard practice.** Agreement judged with residuals (P-11).

**Strongest reading.** The hard-axis magnetization is reproduced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Recalculated curves with code, and residuals.
- **Summary:** At 15 K the plotted curve misses the easy-axis data.

### C-06: all levels within 90 K

**Claim (verbatim).** "saturates at R ln 10 near 100 K, so all five doublets lie within ∼ 90 K" (Sec. IV.A.2)

**Internal evidence.** The inset ends at 80 K at about 18.8 J/mol K, just below R ln 10 = 19.1. The 'near 100 K' region is not plotted, and the subtraction goes negative above 90 K. The model levels do lie within 84 K.

**Literature.** None.

**Alternatives.** Phonon mismatch.

**Standard practice.** Uncertainty on Sm (P-4).

**Strongest reading.** Most of the J = 9/2 entropy is recovered by 80 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** INS excitation energies.
- **Summary:** Entropy near R ln 10 cannot bound the level spread precisely, given the subtraction.

### C-07: B20 from Curie-Weiss

**Claim (verbatim).** "in good agreement with the value of B20 obtained from Eq. 5" (Sec. IV.A.2)

**Internal evidence.** B20 = −0.72 K would need θa − θc = 28.8 × B20 = −21 K; θ values are absent. Using it as the fit's starting point also makes the agreement not independent.

**Literature.** Eq. 5 is attributed to [88], whose record matches; its text was not opened.

**Alternatives.** None.

**Standard practice.** State θa and θc with uncertainties (P-2).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 5
- **Would settle it:** Report θa and θc and the fit range.
- **Summary:** The Curie-Weiss temperatures that enter Eq. 5 are never given.

### C-08: second-crystal fit

**Claim (verbatim).** "The extracted CEF parameters agree well with those obtained for Sample 1" (Sec. IV.A.2)

**Internal evidence.** Asserted; parameters in SI.

**Literature.** None.

**Alternatives.** Same batch and same code would repeat any systematic error.

**Standard practice.** Show both samples (P-9).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV.A.2
- **Would settle it:** The SI.
- **Summary:** Sample 2 data are only in the absent SI.

### C-09: anisotropy ratio

**Claim (verbatim).** "giving ma = mb = 0.13 µB and gc /gab ≈ 19" (Sec. IV.B)

**Internal evidence.** Recomputed: mc = 2.46 µB, ma = 0.129 µB, gc/gab = 19.1. It is a property of the model ground state. The measured hard-axis response is not a direct test of it.

**Literature.** NdAlSi values follow from [50]'s eigenvector [C-005].

**Alternatives.** A different ground state gives a different ratio.

**Standard practice.** Compare with measured g factors (P-7).

**Strongest reading.** The Table IV model has gc/gab of about 19.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Table V; C-005
- **Would settle it:** ESR or INS in field.
- **Summary:** The ratio follows from Table V but describes a doublet the data contradict.

### C-10: accounts for moment and jump

**Claim (verbatim).** "which accounts for the large moment along c, and the sharp FOMT at 7.9 T for B ⊥ c" (Sec. V)

**Internal evidence.** The doublet gives 2.46 µB (2.50 µB with the molecular field at 9 T) against 2.9 µB measured. A vector mean-field calculation at 2 K with Table IV, B along a, gives a smooth rise to 1.58 µB at 9 T with no step; the paper calculates no such curve. Qualitative easy-axis behaviour stands (B-01); the claim that the CEF scheme explains the moment and the jump does not.

**Literature.** None needed.

**Alternatives.** Exchange, spin-flop between canted states, or omitted B6 terms may produce the step.

**Standard practice.** Calculate the 2 K curves (P-11).

**Strongest reading.** The fitted scheme (negative B20; Table V, Sec. IV.B) makes c the easy axis, with a doublet moment of 2.46 µB, most of the measured value. That is a property of the model and not an account of either thing the claim names, the size of the moment or the 7.9 T step.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Table V, Fig. 1a
- **Would settle it:** Calculated 2 K M(B) for both axes against the data.
- **Summary:** The fitted scheme gives neither the measured moment nor a transition at 7.9 T.

### C-11: point-charge explanation

**Claim (verbatim).** "This discrepancy is a known limitation of the point-charge model" (Sec. IV.B)

**Internal evidence.** The B values are free fit parameters (Sec. IV.A), so a point-charge limitation does not enter. Exchange along c is already in Eq. 7 and raises the moment only from 2.46 to 2.50 µB. The paper calls 2.46 'slightly smaller' than 2.9; it is 15 % below, and 19 % below the neutron 3.03 µB.

**Literature.** [37], which the paper cites here, attributes a slight calculated-to-observed moment difference in its own compounds to the use of a simplified CEF model [C-006]. That does not show that this deficit is unavoidable: it follows from the particular doublet obtained, and exchange is already in Eq. 7.

**Alternatives.** A wrong CEF solution is the simplest explanation.

**Standard practice.** Refit with the moment as a constraint (P-6).

**Strongest reading.** The simplified CEF model used here underestimates the moment; the paper states this in Sec. IV.B, but Sec. V then says the scheme accounts for the large moment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.A, IV.B
- **Would settle it:** A refit including the 2 K magnetization.
- **Summary:** The parameters were fitted, not from a point-charge model, and the deficit cannot be closed that way.

### C-12: better constrained fit

**Claim (verbatim).** "makes the fit considerably better constrained" (Sec. IV.A.2)

**Internal evidence.** Three CEF parameters, two λ and unreported χ0; B60 and B64 set to zero without a test. No uncertainties or correlations are given.

**Literature.** [50] fitted nine parameters for NdAlSi with INS data [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Parameter uncertainties (P-2).

**Strongest reading.** The model has fewer free parameters than C2v.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A
- **Would settle it:** Fits with B6 free and their χ².
- **Summary:** Fewer parameters follow from imposing D2d and zeroing B6, not from stronger data.

### C-13: charge-cloud shape

**Check.** With the Stevens factors and Table IV the density is 0.41 along c against 0.22 in the plane. It describes the model doublet; its relevance to NdGaSi is claim C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Eq. 10
- **Summary:** Recalculation from Table IV gives lobes along c, as plotted.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 5 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
