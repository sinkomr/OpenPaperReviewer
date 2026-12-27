# Group D: Layer-resolved hot carriers

### D-01: Layer selectivity at the Dirac cones

**Claim (verbatim).** "the twist separates the largely layer-polarized Dirac cones in momentum space, providing direct layer selectivity" (Abstract; p. 3)

**Internal evidence.** K_b and K_t are 0.267 Å^-1 apart at 9° (my recomputation), and the cones are hybridised only near the crossing at m (0.134 Å^-1 away); at the Dirac points the states are largely single-layer, as in tBLG at large angle (consistent with [6], not opened). Fig. 1b shows two separate contours with different intensity, Fig. 3 and Fig. 7 show the two ROIs. The paper does say excitation from the vHs band is "also visible, but … far removed from the Dirac points". Not stated: the perpendicular acceptance σ⊥ (the finite-slit model uses it but its value is not given), and the k_x range accepted at each ROI. Leakage of one layer's signal into the other's ROI would reduce, not create, a difference between the layers.

**Alternatives.** Cross-talk between the layers' Fermi edges; it would reduce the apparent asymmetry.

**Standard practice.** Same ROI size and energy range for both (the paper states this, p. 6).

**Strongest reading.** The K_b and K_t ROIs sample predominantly the bottom and top layer's cone states respectively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 3, Fig. 7
- **Summary:** At 9° the cones are separated by 0.27 Å^-1 and only weakly hybridised there; σ⊥ is not stated.

### D-02: Two extraction models give consistent results

**Check.** Fig. 9b (simple Fermi-edge) gives T_e = 1640 ± 57 K at 50 fs (the layer is not stated; the value matches the top layer's peak in Fig. 4) with χ² = 0.149, 4 times the pre-t0 value (0.039), and the text admits "additional intensity" above E_F near peak excitation; Fig. 10 (finite slit) gives 1954 ± 38 K for the same delay (matching Fig. 11's top curve at ≈ 1950 K). The finite-slit model raises the top peak by 19% and the bottom peak from ≈ 2500 K to ≈ 2850 K (Fig. 11, ±100 K), the ratio bottom/top being 1.52 versus 1.46. So the layer ordering and the ratio survive, but the absolute peak T_e carries a model-dependent systematic of about ±15–20%, larger than the quoted fit errors (±38–57 K). The paper discloses both; neither fits the spectra at peak well (the Fig. 10 χ² at 50 fs is 0.05 vs 0.149 for the simple model, the better one). The distribution at 50 fs need not be thermal, which the "bump" above E_F suggests.

**Literature.** [31] (C-003) states that determination of T_e is "not a straightforward task" and introduces the method; the paper follows it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, 10, 11, Appendix p. 7–8; C-003
- **Would settle it:** peak T_e quoted with a model systematic.
- **Summary:** Both models give the same ordering and ratio; absolute peak values differ by ≈ 15–20%.

### D-03: Peak T_e ≈ 2500 K (bottom) versus ≈ 1640 K (top)

**Claim (verbatim).** "the bottom layer reaches a substantially higher peak temperature than the top layer, that is ≈ 2500 K compared with ≈ 1640 K" (Abstract; p. 4)

**Internal evidence.** Fig. 4 (300 dpi crop): bottom peak ≈ 2500 ± 100 K, top peak ≈ 1550–1640 K. The traces differ by about 900 K at the peak, about 8 times the combined stated fit errors (≈ ±115 K), and across several consecutive points. Fig. 11 (finite slit) gives ≈ 2850 and ≈ 1950 K, a difference of ≈ 900 K again. Fig. 13 (bare QFMLG) shows ≈ 2400 K and Fig. 11 ≈ 2500 K. The asymmetry is therefore robust to the extraction model, and it is large relative to the stated errors. Limits: one island, one fluence, one set of delays (P-18); the effective T_e at 50 fs is for a not-yet-thermal distribution; the reference QFMLG region has its own doping.

**Alternatives.** Extraction artefacts specific to one ROI (different k range, background). Both ROIs have the same range by construction (p. 6).

**Strongest reading.** The effective Fermi-edge temperature at about 50 fs is 1.5 times higher in the bottom layer than in the top layer, in both analysis models, on this island.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, 11, 13
- **Summary:** The ≈ 900 K difference is far above the fit errors and survives a second extraction model; one island.

### D-04: Similar subsequent cooling

**Check.** In Fig. 4 the excess over the 300 K base falls for the bottom layer from ≈ 2200 K to ≈ 1100 K at 0.3 ps and ≈ 450 K at 1 ps (50%, 20%) and for the top from ≈ 1340 K to ≈ 600 K and ≈ 300 K (45%, 22%) (readings ±50 K): the same fractional decay. The fitted λ1 differs (0.20 vs 0.33, 65%) but the paper says the parameters are strongly correlated and the differences insignificant, without giving uncertainties. In absolute terms the traces differ for 0.3–1.5 ps (bottom higher by 200–300 K at about 1 ps), as expected from the higher starting value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Appendix p. 9
- **Summary:** The fractional decay of the excess T_e is about the same in both layers.

### D-05: Equal excitation expected

**Check.** The two layers sit 3.4 Å apart under a 1.6 eV, s-polarised pump at 10° incidence; their absorption should be equal within a few percent (2.3% per layer [32], recorded unverified; Pauli blocking is negligible at 0.8 eV). Evidence that the reference is sound: the bottom layer of the island reaches the same peak T_e as bare QFMLG (Fig. 13, ≈ 2400 K, versus ≈ 2500 K; Fig. 11, ≈ 2500 vs ≈ 2850 K), i.e. the bottom layer is not under-excited. The paper does not make this comparison in the text. A caveat: near-resonant absorption at the 9° vHs (about 1.7 eV by my estimate ħv_F·K·θ) could shift weight between the layers; it is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 11, Fig. 13
- **Summary:** Equal excitation is the right baseline; the bare-QFMLG trace supports it for the bottom layer.

### D-06: The asymmetry points to ultrafast interlayer redistribution of energy

**Claim (verbatim).** "The asymmetry therefore points to an ultrafast redistribution of the deposited electronic energy between the two layers." (Abstract; p. 4)

**Internal evidence.** The inference is by elimination: equal excitation expected (D-05), unequal T_e observed (D-03), so energy moved. The paper states that the data cannot tell the two apart: such redistribution "would be indistinguishable from a layer-dependent excitation strength in our model", i.e. the fit parameter β differs by a factor 2 (E-04). Three things count against "redistribution". (1) Energy bookkeeping. If T_e³ scales with the electronic energy (undoped graphene: U = 2.3(kT)³/(ħv_F)²; heavier doping weakens it; I use it as an order-of-magnitude assumption), the top layer holds (1640/2400)³ ≈ 0.32 of the bare-QFMLG energy at peak, a loss of ≈ 0.68; the bottom holds (2500/2400)³ ≈ 1.13, a gain of ≈ 0.13 (finite-slit model: top (1950/2500)³ ≈ 0.47, bottom (2850/2500)³ ≈ 1.48, a loss of 0.53 and a gain of 0.48). So in the paper's main analysis only about 20% of the top layer's missing energy shows up in the bottom layer; the bookkeeping closes only in the finite-slit model. (2) The reference is the bottom layer ≈ bare QFMLG, i.e. the anomaly is a deficit in the top layer. (3) Alternative sinks: energy removed from the top layer to the lattice or other channels, or non-equal initial absorption in the hybridised vHs region, are not excluded; no carrier-number or energy-resolved interlayer-transfer measurement is shown (e.g. extra occupation in the bottom cone at the delays where the top is under-heated).

**Literature.** [33], [34] report ultrafast charge and energy transfer in van der Waals heterostructures (record-level checks only for [33]; [34] not checked); they involve different materials (type-II heterojunctions, [33] abstract; a WSe2/graphene stack, [34] abstract), not a homobilayer with a 30 meV offset.

**Alternatives.** Layer-dependent absorption; sinking of top-layer energy in the transferred film (polymer residue, air interface); initial non-thermal differences between the layers.

**Standard practice.** A mechanism claim of this type calls for a test that varies the putative cause: layers of equal doping, reversed or tuned field, fluence dependence (P-5, P-6, P-7, P-11).

**Strongest reading.** The layers behave as if the top layer received about half of the effective excitation strength of the bottom layer (β 4.4 vs 2.2 × 10^-7), the difference being set during excitation and thermalisation (D-09). Whether that arises from redistribution or from unequal initial excitation is open, as the paper itself states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4, 11, 13; Appendix p. 9
- **Would settle it:** the same measurement on an island with equal-doped layers and with a changed field direction (e.g. different substrate doping), plus a fluence series.
- **Summary:** A layer-dependent effective excitation is established; "redistribution between layers" is not, and in the main analysis the bare-QFMLG comparison shows only about a fifth of the matching gain.

### D-07: Built-in field of order 0.1 V/nm

**Check.** ΔV = 30 mV over 3.4 Å gives 0.088 V/nm (recomputed); with the 11 meV uncertainty on the offset, 0.056–0.12 V/nm. The paper calls it "an order-of-magnitude estimate". Equilibrium requires equal electrochemical potential, so the potential difference between the layers equals the difference of chemical potentials relative to the Dirac points; the estimate is therefore consistent. Interlayer screening is neglected (not material at this accuracy).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Appendix p. 6 (Eq. 3)
- **Summary:** 0.088 V/nm recomputed; of order 0.1 V/nm with a ±35% uncertainty.

### D-08: The field can bias interlayer transfer on an ultrafast time scale

**Claim (verbatim).** "this field can bias interlayer transfer and thereby redistribute energy on an ultrafast time scale" (p. 4)

**Internal evidence.** Asserted; there is no calculation and no measurement of transfer. Scales: the bias is ΔV = 30 mV, the carriers carry up to 0.8 eV, and kT_e = 0.13–0.22 eV; for transfer governed by detailed balance the forward/backward ratio is e^(30 meV/kT_e) = 1.15–1.26 (T_e = 2500–1500 K), far from the factor ≈ 2 that D-06 needs unless the transfer is strongly non-thermal. The needed energy is small against the absorbed energy (electronic energy at peak ≈ 8 mJ/m² at 2500 K against ≈ 170 mJ/m² absorbed per layer), so energy is no obstacle. But a static bias drives electrons one way and holes the other, which both move net charge in the same direction. With ≈ 0.5 eV per transferred electron (my assumption), moving the bottom layer's gain (main analysis, ≈ 1 mJ/m²) takes ≈ 1 × 10^12 cm^-2 and builds ΔV = σd/ε0 ≈ 0.07 V; moving the top layer's deficit (≈ 5 mJ/m²) takes ≈ 6 × 10^12 cm^-2 and ≈ 0.4 V. That is 2.5–13 times the built-in 0.03 V and would cancel the bias quickly. Energy transfer without net charge (as in [34]) would avoid this, but is not driven by the field. [33] is a MoS2/WS2 type-II junction and [34] a WSe2/graphene stack (abstracts only).

**Alternatives.** See D-06.

**Strongest reading.** A 30 meV field is a possible but unquantified driver; nothing in the paper shows it is sufficient.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: p. 4; Appendix p. 6
- **Would settle it:** a calculation of transfer at 9° in the measured field, or a doping/field dependence on a second island.
- **Summary:** No calculation; a 30 meV bias against kT_e of 0.13–0.22 eV looks too weak for the required factor of two.

### D-09: Asymmetry established during excitation and thermalisation

**Check.** The fitted cooling parameters are similar (λ2 0.012/0.015, R 0.025/0.030, w 76/86 fs; λ1 0.20/0.33) and β differs by 2. The authors state that the parameters are "strongly correlated" and give no uncertainties, so "nearly identical" cannot be assessed. The statement is a fit result under that model, and a reasonable reading of Fig. 4 (D-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix p. 9; Fig. 4
- **Would settle it:** parameter uncertainties and a profile of the fit χ² against β ratio.
- **Summary:** The fit differs in β only, but parameter uncertainties are not given.

### D-10: Persisting transfer would change the decay shapes

**Check.** The model has no interlayer term ("No explicit interlayer coupling term is required"), and no fit with such a term is shown to be worse. Fig. 4 shows the bottom-layer data above the fit at 0.7–1 ps by about 100 K, so persistent transfer from the top layer is not excluded at that level. The statement is plausible as an argument, not shown by a comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Appendix p. 9
- **Summary:** Argued, not tested by a fit with an interlayer term.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (Counting: D-01, D-03, D-04, D-05, D-07 Supported; D-02, D-06, D-09, D-10 Partially Supported; D-08 Unsupported.)
- Claims that other groups depend on: D-03, D-06 (E-01, E-02)
- Registry changes made in this phase: none
