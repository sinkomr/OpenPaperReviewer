# Phase 3: Group E, Pulse amplitude against temperature and heat capacity

### E-01: Rise of peak height

**Check.** Read from Fig. 5: on-KID rises from about 2.4e-7 to 3.4e-5 (×140) and off-KID from about 9e-8 to 7.7e-7 (×9). Ref. [9], whose data the paper reuses, reported the rise [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-002
- **Summary:** The factors match Fig. 5.

### E-02: Not a fixed quasiparticle response

**Claim (verbatim).** "The discrepancy between the data and the constant-δnqp curves at low temperatures is evidence that the sensor is behaving in an unexpected way at low temperatures, where the peak ∆fr /fr is not proportional to the absorbed energy." (Sec. IV.B)

**Internal evidence.** The departure of the data from constant δn_qp is clear. That the cause is the sensor, and not a temperature-dependent delivery of energy or recombination faster than delivery, is argued from later modelling. No amplitude sweep tests proportionality.

**Literature.** The paper cites Ref. [22] for the expected thermal/quasiparticle equivalence; the source was not opened and only its record was confirmed [C-008].

**Alternatives.** Changing fall times (Fig. 19) and pole mixing; readout-power-generated quasiparticles.

**Standard practice.** Amplitude sweep at several temperatures (P-24).

**Strongest reading.** The peak Δf_r/f_r does not follow a fixed δn_qp below about 250 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Peak against LED photon number at 10, 100 and 300 mK.
- **Summary:** The departure is shown; non-proportionality to energy is inferred.

### E-03: Constant temperature rise at low temperature

**Claim (verbatim).** "that the KID response at low temperature can be best described as a constant temperature change across a large range of temperature" (Sec. V)

**Internal evidence.** Fig. 6 left: on-KID ΔT is about 47–49 mK from 110 to 200 mK, but 36–46 mK at 10 mK, 27 mK at 30 mK and 41 mK at 90 mK, a variation of nearly a factor of two below 100 mK. The paper's fit excludes T < 150 mK. The off-KID ΔT falls by a factor of several over the same range. The paper calls the agreement with constant-ΔT lines qualitative (Sec. IV.B), excludes these points openly (Sec. V.A) and adds a Schottky term for them (App. G).

**Literature.** Not reported elsewhere in the sources read.

**Alternatives.** A third term (Fig. 21), or any response that happens to have a broad maximum near 150 mK.

**Standard practice.** A tier-3 reading needs a linearity test and a second device (P-12, P-24).

**Strongest reading.** The on-KID ΔT is flat within about 10% only between roughly 110 and 220 mK; elsewhere below that it stays within about a factor of two, far steadier than Δf_r/f_r, which changes by more than an order of magnitude over the scan.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 left
- **Would settle it:** Energy sweep and a second device.
- **Summary:** Flat only from about 110 to 220 mK; the paper itself calls the agreement qualitative and excludes the excursion.

### E-04: ΔT constant to 280 mK

**Claim (verbatim).** "The temperature dependence of ∆T above 150 mK, which remains constant between 150 mK and 280 mK then decreases with increasing temperature" (Sec. V.A)

**Internal evidence.** Read from Fig. 6 (±2 mK): about 49 mK at 150 mK, 32 mK at 250 mK, 31 mK at 260 mK and 34 mK at 280 mK, a fall of about a third. The paper's own fitted curve also falls over this range.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Text should match figure.

**Strongest reading.** ΔT is roughly constant from 150 to about 210 mK and then falls.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 left
- **Would settle it:** Correcting the range.
- **Summary:** Fig. 6 shows ΔT falling by about a third before 280 mK.

### E-05: Fitted constant heat capacity

**Claim (verbatim).** "We find C0 = 34 µJ/mol/K, equivalently 7.8 eV/ng/mK or 21 meV/µm3 /mK, with an uncertainty of 12%." (Sec. V.A)

**Internal evidence.** Unit conversions recompute: 34e-6 J/mol/K ÷ 26.98 g/mol gives 7.9 eV/ng/mK, and × 2.70 g/cm³ gives 21 meV/µm³/mK. The value is a fit parameter over T ≥ 150 mK with Δ0 and Γ fixed.

**Literature.** Molar mass and density of Al are textbook values.

**Alternatives.** The value depends on the model (0.030 in the three-term fit, Fig. 21) and on assigning it to the inductor volume.

**Standard practice.** No χ² is given.

**Strongest reading.** As a parameter of the two-term fit, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Fit value and conversions are consistent.

### E-06: Absorbed energy

**Claim (verbatim).** "Multiplying by the constant temperature rise of ∆T = 51 mK fitted at intermediate temperatures (T ≥ 145 mK) gives an absorbed energy Eabs = 12.8 ± 1.2 keV." (Sec. V.A)

**Internal evidence.** The product recomputes: 21 meV/µm³/mK × 11,900 µm³ × 51 mK = 12.8 keV. The ± 1.2 keV carries the fit uncertainty only. The paper gives no LED photon number, so there is no independent check. The constant-δn_qp level 3.1×10³ µm⁻³ times Δ0 and V gives about 7 keV (about 14 keV with the factor 2Δ of Sec. V; Eq. D8 counts single quasiparticles).

**Literature.** None.

**Alternatives.** If C0 belongs to a larger or smaller volume than the inductor, E_abs scales with it.

**Standard practice.** Photon-shot-noise or optical calibration of the energy (P-5).

**Strongest reading.** E_abs ≈ 13 keV within the thermal model, with model uncertainty not included.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V.A
- **Would settle it:** Photon-statistics calibration as in Ref. [11].
- **Summary:** Model-dependent value with fit error only and no independent check.

### E-07: TLS as origin of constant term

**Claim (verbatim).** "a population of TLS with a log uniform density of states in the TLS energy ET LS results in a heat capacity constant with temperature" (Sec. V.A; App. G)

**Internal evidence.** Calculation: with n(E) = n1/E, C = k_B n1 ∫ (x/2)² sech²(x/2) dx/x, independent of T. The statement as worded is correct.

**Literature.** The standard tunnelling model gives a uniform density of states and a linear heat capacity [C-007]; Faoro and Ioffe propose ρ ∝ E^µ with small positive µ [C-006]. Neither gives a flat C, so the required population is not the usual one (see E-10).

**Alternatives.** Not applicable to the mathematical statement.

**Standard practice.** See E-10.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. G.2
- **Summary:** The integral is correct for a 1/E density of states.

### E-08: Schottky term dominates below 150 mK

**Claim (verbatim).** "a Schottky anomalous heat capacity that dominates below 150 mK and fits all the data in that regime" (Sec. VI)

**Internal evidence.** In Fig. 21 the Schottky term peaks at about 0.037 mJ/mol/K near 22 mK against C0 ≈ 0.030, and is below 0.02 above about 50 mK. It is the largest term only in roughly 15–35 mK; from 50 to 150 mK C0 dominates. The fit curve does follow the points, with scatter at 10 mK.

**Literature.** Schottky form of a two-level system is standard.

**Alternatives.** Not applicable.

**Standard practice.** Text should match figure.

**Strongest reading.** A three-term fit with a Schottky term near 20 mK follows the data; the term matters below about 100 mK and dominates only near 20 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 21 right; App. G.2
- **Would settle it:** Correcting the sentence.
- **Summary:** Fig. 21 shows it dominating only near 15 to 35 mK.

### E-09: Thermal response, not quasiparticle lifetime

**Claim (verbatim).** "We have also shown in the main text that the response is thermal, and thus this is just the film thermalization time, and not a quasiparticle lifetime." (App. F.5)

**Internal evidence.** The support is the flat ΔT of Fig. 6, which holds only from about 110 to 220 mK (E-03), and a fit with added heat-capacity terms. No measurement separates a thermalised film from non-equilibrium quasiparticles. Two arguments are offered. Sec. V.A shows that a saturating elevated quasiparticle temperature would not produce the observed drop, which removes that one alternative. App. F notes the fast time constant is shorter than the idealised quasiparticle lifetime, which does not by itself establish a thermal state. Sec. V.A also says further work is needed to identify a physical TLS manifestation and to test the model, but Sec. VI presents the added heat capacity as a finding. Above about 250 mK the text elsewhere allows recombination-limited response.

**Literature.** As the paper describes Ref. [22] (not opened), thermal and quasiparticle responses are approximately equivalent in the pair-breaking regime, so agreement there would not select one [C-008].

**Alternatives.** Recombination or trapping rates set by disorder; readout-generated quasiparticles; phonon delivery times; a nonlinear energy-to-signal chain.

**Standard practice.** Linearity in energy, ΔT independent of pulse energy, noise or lifetime measured separately (P-24).

**Strongest reading.** A heat-capacity model with fitted extra terms is one consistent description of the peak heights.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. V.A (offers the alternative as unconfirmed)
- **Would settle it:** Peak and fall time against pulse energy at fixed temperature: a thermal response predicts specific, calculable changes as C(T) varies during a 50 mK excursion.
- **Summary:** 'Thermal' is one consistent description, not a demonstrated mechanism.

### E-10: Plausibility of a TLS reservoir

**Claim (verbatim).** "Such additional heat capacities could be provided by populations of TLS with, respectively, a broad, log-uniform density of states and a narrow, peaked density of states." (Sec. VI)

**Internal evidence.** The paper fits N = 7.4×10⁹ two-level systems at 1.2 GHz. The inductor holds 11,900 µm³ of Al, about 7.2×10¹⁴ atoms, so N is about 10 ppm of the film's atoms in one narrow mode. It gives no estimate of where such a population could sit.

**Literature.** A typical glass TLS density quoted by Yu and Carruzzo is 100 ppm, integrated over energies up to about 10 K [C-007]; standard TLS give C ∝ T, not constant [C-007], and Faoro and Ioffe give a weak power law [C-006].

**Alternatives.** Nuclear or magnetic impurity states, substrate or interface excitations, or a calibration error in ΔT.

**Standard practice.** Order-of-magnitude check against known TLS densities (P-27).

**Strongest reading.** The authors hedge ('could'); the populations are fit constructs without an identified physical source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. G; C-006; C-007
- **Would settle it:** Heat-capacity terms for films of different volume and surface area.
- **Summary:** The required TLS distributions and numbers are not shown to be physical.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
