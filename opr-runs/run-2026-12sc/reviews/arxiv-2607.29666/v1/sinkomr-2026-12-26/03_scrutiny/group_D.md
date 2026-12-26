# Phase 3: Group D, Coupled system

### D-01: Strong coupling shown

**Claim (verbatim).** "Here, we demonstrate a release-free phononic crystal cavity strongly coupled to a high-impedance microwave resonator" (Abstract; VI, Fig. 5)

**Internal evidence.** Splitting of about 60 MHz against linewidths near 5 MHz. Other weaker features (upper right, lower left) show further modes not in the model; they do not affect the main crossing.

**Literature.** None needed.

**Alternatives.** A second microwave mode or box mode would also split a line, but the tunable branch meets a field-independent frequency equal to the expected mechanical mode, and reference EMCs resonate there. No EMC-free resonator trace is shown (P-6).

**Standard practice.** P-6 optional; P-12: splitting plus circuit estimate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** A clear avoided crossing, about twelve linewidths wide, in Fig. 5.

### D-02: Coupling rate 30 MHz

**Claim (verbatim).** "with an electromechanical coupling rate gem/(2π) ≈ 30 MHz" (Abstract; VI)

**Internal evidence.** Reviewer check: peak positions digitised from the 600 dpi render (67 points on both branches) and fitted to f± = (fµ(I)+fm)/2 ± sqrt(((fµ(I)−fm)/2)² + g²), fµ(I) = f0(1−k(I−I0)²): g/2π = 30.6 MHz, fm = 5.198 GHz, f0 = 5.270 GHz, rms residual 0.55 MHz. The point-resampling scatter is 0.2 MHz and does not include reading systematics.

**Literature.** None needed.

**Alternatives.** None that changes the value.

**Standard practice.** P-3: no uncertainty quoted; optional here given the margin.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Reviewer digitisation and two-mode fit of Fig. 5 gives 30.6 MHz (rms 0.55 MHz).

### D-03: Coupling exceeds both losses

**Claim (verbatim).** "that exceeds both the mechanical and microwave loss rates" (Abstract; VI)

**Internal evidence.** κ/2π = 5.27 GHz/1100 = 4.8 MHz; γ/2π = 5.20 GHz/1200 = 4.3 MHz. Reviewer-read linewidths along the Fig. 5 branches are 4.7 to 7 MHz, consistent within the reading error of a colour map. Note: Qm = 1200 is six to eight times below the standalone devices' 7e3 to 1e4, and the paper does not discuss this.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-3.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. VI; paper: Table I
- **Summary:** κ/2π = 4.8 MHz and γ/2π = 4.3 MHz from the quoted Q, against g/2π = 30 MHz.

### D-04: Cooperativity 180

**Claim (verbatim).** "leading to a cooperativity up to C ≈ 180 on resonance" (Abstract; VI)

**Internal evidence.** 4 g²/(κ γ) with g = 30, κ = 4.79, γ = 4.33 MHz gives 174; with 30.6 MHz, 181. For a fixed sum κ+γ (the crossing linewidth) C is smallest when κ = γ, so uncertainty in the split does not lower it much; a wider crossing linewidth would. 'Up to' describes a single measurement.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-3, P-4: no uncertainty; C scales as 1/(κγ), so 20% errors in each give about 30%.

**Strongest reading.** C of order 150 to 200.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Summary:** 4 × 30²/(4.8 × 4.3) = 174 to 180; one device, no uncertainty.

### D-05: Independent estimate agrees

**Claim (verbatim).** "This value is in close agreement with the value predicted from the circuit model and independently characterized reference EMCs, confirming the consistency of the fitted electromechanical coupling strength" (App. F)

**Internal evidence.** γc/2π = 18 kHz, Z0 = 50 Ω, and the stated bare Cµ = 10.1 fF plus CIDT = 3.3 fF (App. F defines Cµ,tot as the sum) give gem/2π = 32.7 MHz, matching the quoted 33 MHz. The reference data are not shown.

**Literature.** The formula follows the lumped-circuit treatment cited as [38, 39] (C-003, C-009).

**Alternatives.** A γc in error by a factor of 2 moves the estimate by 1.4; Sec. V reports room-temperature and cryogenic γc differing two- to four-fold.

**Standard practice.** P-26.

**Strongest reading.** Agreement in order of magnitude, within roughly a factor of 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. F; paper: Sec. V
- **Would settle it:** The reference-device spectra with a calibrated γc.
- **Summary:** The arithmetic gives 33 MHz, but from an unshown, uncalibrated room-temperature γc of a kind the paper finds changes two- to four-fold between setups.

### D-06: Transmission model equation

**Claim (verbatim).** "we fit the transmission at every current to (App. F) S21(ω) = 1 − |κc| / (κ + 2i(ω − ωµ) + 2g²em/(γ + 2i(ω − ωm)))" (Sec. VI; App. F)

**Internal evidence.** From App. F: b = i g a/(iΔm+γ/2), so a[iΔµ+κ/2+g²/(iΔm+γ/2)] = drive. Multiplying by 2: κ+2iΔµ+4g²/(γ+2iΔm). Lossless poles of the printed form are at splitting √2 g = 42 MHz for g = 30 MHz. The reviewer's fit (D-02) shows that 60 MHz splitting is 2g, so the reported g is right and the printed formula is a typographical error, unless the fit code used it, which would contradict g = 30 MHz. The Hamiltonian's extra '+ c.c.' also double-counts.

**Literature.** Standard input-output theory; no outside source needed.

**Alternatives.** None.

**Standard practice.** P-25.

**Strongest reading.** The reported g is consistent with the correct expression.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. F; paper: Fig. 5
- **Would settle it:** Correct the equation and confirm the code used 4g².
- **Summary:** Solving the paper's own equations of motion gives 4g², not 2g²; as printed, g = 30 MHz would give a 42 MHz splitting, not the 60 MHz of Fig. 5.

### D-07: Dashed lines described as simulated

**Claim (verbatim).** "Dotted lines mark the simulated bare microwave (red) and mechanical (green) resonance frequencies" (Fig. 5 caption)

**Internal evidence.** App. E's electromagnetic simulation gives fµ = 5.44 GHz, 3% above the measured resonance, while the Fig. 5 red line starts at 5.270 GHz (Table I fµ) and follows the reviewer's fit. Fig. 12 uses 'simulated' for a response 'calculated from the fitted model parameters'.

**Literature.** None.

**Alternatives.** 'Simulated' in the Fig. 5 caption can be read as in Fig. 12: computed from the fitted model.

**Standard practice.** P-17.

**Strongest reading.** The lines are the bare frequencies of the fitted model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 12 caption; paper: App. E; paper: Table I
- **Would settle it:** Saying 'bare frequencies from the fitted model'.
- **Summary:** The lines match the fitted bare frequencies, not App. E's 5.44 GHz simulation; 'simulated' is used loosely, as in Fig. 12.

### D-08: Loading of the resonator

**Claim (verbatim).** "its internal quality factor falls to Qµ,i = 1200, from Qµ,i = 75000 for bare high-impedance resonators on the same chip" (Sec. VII)

**Internal evidence.** No spectrum, count or power for the 75 000 value. App. E's simulated bare value is 1e5.

**Literature.** None.

**Alternatives.** Different drive power or resonator geometry.

**Standard practice.** P-6: this is the natural control and its data are missing.

**Strongest reading.** The coupled resonator has Qµ,i ≈ 1200.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VII
- **Would settle it:** The bare-resonator traces and fits.
- **Summary:** No bare-resonator measurement is shown.

### D-09: Parasitic modes add loss

**Claim (verbatim).** "We hypothesize several contributions: a background of parasitic EMC modes that each open a decay channel into the resonator (App. E)" (Sec. VII)

**Internal evidence.** Fig. 11d: simulated loaded Qi 4e2 to 6e3 against 1e5 bare. The imaginary density used is not given.

**Literature.** [37] (C-014, unverified) is cited for this mechanism.

**Alternatives.** Dielectric loss of the film or interfaces, quasiparticles.

**Standard practice.** P-7.

**Strongest reading.** A plausible contributor, stated as a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E, Fig. 11d
- **Would settle it:** Qµ,i of a resonator loaded by electrodes of equal capacitance without the released crystal.
- **Summary:** Simulation shows the channel can exist, with an assumed material loss that is not stated; not isolated experimentally.

### D-10: Purcell-like decay

**Claim (verbatim).** "a Purcell-like decay κµ,p = γm g²em/Δ² induced by the strong coupling to the main mechanical mode" (Sec. VII)

**Internal evidence.** The two-mode fit separates the bare κ from the main-mode hybridisation through g and γ, so decay through that mode is not counted in Qµ,i = 1200. At the zero-current detuning of 70 MHz, γ g²/Δ² = 4.3 × (30/70)² = 0.8 MHz, against κi/2π = 4.4 MHz, so even uncorrected it would be a minor part.

**Literature.** None.

**Alternatives.** Other modes with their own g.

**Standard practice.** P-25.

**Strongest reading.** It affects the dressed linewidth near the crossing, not the fitted bare loss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. F; paper: Sec. VII
- **Would settle it:** State at which detuning Qµ,i is defined and budget the terms.
- **Summary:** The main-mode coupling is already in the fit, so it is not part of the bare Qµ,i; no estimate is given.

### D-11: Disordered film

**Claim (verbatim).** "and a more disordered superconducting film from the extended fabrication process. The last raises microwave loss but also the kinetic inductance" (Sec. VII)

**Internal evidence.** No Tc, resistivity or Lk comparison between bare and integrated chips.

**Literature.** None.

**Alternatives.** Contamination or interface loss from the added steps without any change of disorder.

**Standard practice.** P-6.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VII
- **Would settle it:** Lk and Qi of resonators with and without the extra process steps.
- **Summary:** No film measurement or comparison of kinetic inductance is shown.

### D-12: Trimming electrodes

**Claim (verbatim).** "trimming the electrodes should remove most of it while leaving the coupling intact (App. J)" (Sec. VI)

**Internal evidence.** The 2 fF of passive capacitance (3.3 − 1.3 fF) is taken to raise loss. Fig. 16a has no microwave-loss quantity. App. J also says extra periods improve robustness to disorder.

**Literature.** None.

**Alternatives.** The loss may come from mechanical modes of the active region, which trimming leaves.

**Standard practice.** P-13.

**Strongest reading.** γc and radiation Q saturate after about five periods in simulation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. J, Fig. 16a
- **Would settle it:** Simulated EMC admittance background, then measured Qµ,i, against electrode count.
- **Summary:** App. J simulates saturation of γc with electrode periods, not the microwave loss of a trimmed device.

### D-13: Projection above 100 MHz

**Claim (verbatim).** "scaling from the highest external coupling rates γc/(2π) = 198 kHz measured on sapphire projects gem/(2π) above 100 MHz for this architecture" (Sec. VI, VII)

**Internal evidence.** sqrt(2π × 198e3/(4 × 50 × 13.4e-15))/2π = 108 MHz. No sapphire coupled device exists. If γc is off by a factor of 2, g is off by 1.4 (76 to 150 MHz). The sapphire substrate would change Cµ and CIDT.

**Literature.** [38] (C-003).

**Alternatives.** None.

**Standard practice.** P-4.

**Strongest reading.** A projection of order 100 MHz under the stated scaling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; paper: App. F
- **Would settle it:** A coupled device on sapphire.
- **Summary:** The arithmetic gives 108 MHz, but from an uncalibrated sapphire value and a silicon-chip capacitance.

### D-14: Geometry factor

**Claim (verbatim).** "Lg 0.2 nH σg 1.9 sq" (Table I)

**Internal evidence.** Fig. 11c puts the crossing near Lk = 40 pH/sq; 64 nH/40 pH = 1600 squares. The entry is probably 1.9e3 sq (34 pH/sq).

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-16.

**Strongest reading.** A unit or prefix slip.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 11c
- **Would settle it:** Correct the table.
- **Summary:** 64 nH with a sheet inductance of order 40 pH per square needs about 1.6e3 squares, not 1.9.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
