# Group C: Josephson effect

### C-01: Critical current density about 17 A/cm²

**Claim (verbatim).** "the NbN/AlN/NbN trilayers exhibit coherent Josephson tunneling with critical current densities of ∼17 A cm−2" (abstract; p.6; Table S1)

**Internal evidence.** Table S1's Ic is taken from the 'knee-current' of the quasiparticle branch (p.6), not from the supercurrent; the conversion is not stated (3 µm: 12.87 A/cm² is 0.91 µA, while Fig. 2(c) marks a knee of 1.5 µA). The abstract gives no 'inferred' label, although p.4, p.6 and Fig. 2(c,d) show the distinction. The measured switching current of the 3 µm junction is 0.15–0.16 µA (Figs. 2(d), 6), i.e. 0.15e-6 A / 7.07e-8 cm² = 2.1 A/cm², against 12.9 A/cm² in the table; the AB estimate (1.12 µA) is 15.9 A/cm². Fig. 4(a) shows zero-bias spikes of at most about ±1.8 µA on any junction, ≤2.3 A/cm² if that is the 10 µm device, whose table value (17.4) means 13.7 µA. Fig. S6(a) supercurrents for 5 µm (≈0.2 and ≈0.65 µA) give 1–3.5 A/cm². The stated ≈2 % branch asymmetry holds for the average; single junctions reach 5–8 %.

**Literature.** Inferring Ic as (π/4) × the gap current is used when Ic cannot be measured, and is then said to be inferred [C-004].

**Alternatives.** A true Ic near the AB value hidden by premature switching is possible (C-03) but not shown.

**Standard practice.** Ic from the supercurrent, or an explicit 'inferred from the quasiparticle step' label (P-13).

**Strongest reading.** A current scale of order 17 A/cm² follows from the quasiparticle branch; the measured supercurrent density is about 2 A/cm².

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6, Figs. 2(d), 4(a), 6, Table S1
- **Would settle it:** Tabulate measured switching and retrapping currents for every junction beside the inferred values.
- **Summary:** 17 A/cm² is inferred from the quasiparticle knee; the measured supercurrent is about 7–8 times smaller.

### C-02: IcRN agrees with Ambegaokar–Baratoff

**Claim (verbatim).** "We experimentally obtain a characteristic voltage Ic RN = 2.87 ± 0.45 mV, in good agreement with the theoretical Ambegaokar–Baratoff value Ic RN = (π/4)Vg ≈ 2.91 mV [44]." (p.6; abstract (∼2.5 mV); Table S1)

**Internal evidence.** The Ic here is the knee current, a property of the quasiparticle branch, which scales with Vg/RN by construction; comparing it with (π/4)Vg does not test Josephson coupling. The measured Isw RN is 0.15 µA × 2587 Ω = 0.39 mV (0.41 mV with 0.16 µA). Three Table S1 entries (3.38, 3.20, 2.96 mV) exceed the AB value for their own Vg, which a measured SIS Ic should not do at low temperature. The table average is 2.87 mV (recomputed) while the abstract says ∼2.5 mV.

**Literature.** Good NbN/AlN/NbN junctions show measured IcRN ≈ 3.2–3.5 mV [C-005, C-003].

**Alternatives.** Noise-suppressed switching would explain a low measured value but does not turn the knee current into a measurement.

**Standard practice.** Measured Ic, or the value labelled as theoretical.

**Strongest reading.** The only measured product shown is about 0.4 mV for one junction; 2.5–2.9 mV is an inference from the normal-state branch.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.1, p.4, p.6, Table S1
- **Would settle it:** Measure Ic with calibrated filtering, or switching statistics against temperature, and report IswRN.
- **Summary:** The quoted IcRN is not a supercurrent measurement; the measured product is ~0.4 mV.

### C-03: Suppressed switching current explained by noise

**Claim (verbatim).** "The experimentally observed switching current is nearly an order of magnitude smaller, consistent with premature switching driven by phase fluctuations and noise in the electromagnetic environment of the junction" (p.4)

**Internal evidence.** Arithmetic of Eq. (1) is right (1.126 µA; ratio 7.5). But EJ/kB = Φ0 Ic/(2π kB) = 27 K for 1.12 µA, far above the 18 mK bath, so thermal escape would need an effective noise temperature of roughly 2 K (estimate: washboard barrier at Isw/Ic = 0.13 is about 1.6 EJ ≈ 43 K; with C ≈ 0.13 pF and a 10 Hz escape rate, ΔU/kBT ≈ 22). No switching histogram, temperature or filtering dependence is shown; the lines carry a 2 MHz low-pass at the mixing chamber.

**Literature.** Refs. [45]–[47] were not opened. The paper words this as 'consistent with'; that wording does not supply the missing test.

**Alternatives.** A supercurrent truly smaller than AB (inhomogeneous or partly pair-breaking barrier; subgap leakage) would give the same observation.

**Standard practice.** The alternative needs a measurement (P-8).

**Strongest reading.** Premature switching is possible; it is not shown to account for a factor of 7.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4, p.8
- **Would settle it:** Switching-current distribution against temperature, or a test junction of known Ic on the same lines.
- **Summary:** No measurement distinguishes noise-suppressed switching from a smaller true Ic.

### C-04: Hysteretic current-biased characteristic

**Claim (verbatim).** "At B = 0, Fig. 6(a) shows hysteretic switching between the superconducting and resistive branches, with a maximum switching current of approximately Ic (0) ≈ 0.16 µA." (p.7; Fig. 6(a))

**Internal evidence.** Trace and retrace differ plainly near zero current; switching at about 0.13–0.14 µA in the shown sweep. The junction is not named in the figure or text.

**Literature.** No outside source needed.

**Alternatives.** Heating could give hysteresis, but the currents here are small.

**Standard practice.** Junction identity should be stated (note).

**Strongest reading.** The measured junction is hysteretic with switching current near 0.15 µA.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Summary:** Hysteresis is visible.

### C-05: Underdamped SIS Josephson behaviour

**Claim (verbatim).** "Hysteretic current–voltage characteristics and Fraunhofer current modulation with magnetic-field establish underdamped SIS Josephson behavior." (abstract)

**Internal evidence.** Three independent signatures are present: a gap step, hysteresis and a supercurrent that is modulated by field with repeated lobes. The modulation is not the ideal pattern (C-06), which affects uniformity rather than the existence of Josephson coupling.

**Literature.** These are the usual signatures, as in [C-002, C-005].

**Alternatives.** A SQUID-like or filamentary parallel path would also modulate and switch; it would still be Josephson coupling, but not uniform tunnelling.

**Standard practice.** Met for existence of an SIS-like underdamped junction.

**Strongest reading.** At least one junction is an underdamped, leaky, SIS-like Josephson junction with a non-ideal field pattern.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(c), 6(a,b)
- **Summary:** Gap step, hysteresis and field modulation are all observed.

### C-06: Field pattern follows the Airy envelope

**Claim (verbatim).** "The measured switching current follows the expected Bessel-like envelope, exhibiting a central lobe together with multiple higher-order side lobes, confirming Josephson transport across the full junction area." (p.7; Fig. 6(b))

**Internal evidence.** Read from Fig. 6(b): central maximum 0.157 µA; first side maxima ≈0.084 µA (ratio 0.54, ±0.03) against 0.13 for Eq. (2); the next lobe out (beyond ±19 mT) ≥0.25 against 0.065 for the second Airy side lobe; minima at ±7.3 and ±19 mT against curve zeros at ±7.7 and ±14 mT; the first minima do not reach zero. The dashed Airy curve in the figure itself lies far below the side lobes. Only the central lobe follows it. SI S6 says the pattern 'deviates from the ideal Fraunhofer response'.

**Literature.** Side lobes this large are a standard sign of non-uniform critical current density (textbook relation, not checked here).

**Alternatives.** Edge-peaked or filamentary current can give high side lobes and lifted minima. SI S6 also names thin-film screening and a tilted field; neither is quantified, so the cause is open. Either way the pattern does not show uniform transport over the area.

**Standard practice.** A current-density reconstruction, or patterns from more junctions.

**Strongest reading.** The switching current is modulated by field; only the central lobe matches Eq. (2).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6(b), Eq. (2), SI S6
- **Would settle it:** Inverse Fourier reconstruction of Jc(x) with measured patterns for two field directions.
- **Summary:** Side lobes are about four times the Airy prediction and the second minimum is displaced.

### C-07: Fitted magnetic thickness and radius

**Claim (verbatim).** "we obtain quite reasonable effective magnetic thickness of deff ≈ 0.14 µm and an effective junction radius of R ≈ 1.17 µm." (p.7)

**Internal evidence.** Eq. (2) depends on field only through Φ = B·2R·deff, so a fit to the central lobe fixes the product (here giving Φ0 at about 6.3 mT), not R and deff separately. R = 1.17 µm differs from the lithographic 1.5 µm and no constraint is stated. No comparison value for deff is given to support 'quite reasonable'.

**Literature.** No source needed.

**Alternatives.** Any pair with the same product fits equally.

**Standard practice.** An independent R (SEM) or a stated constraint, and uncertainties.

**Strongest reading.** The product R·deff ≈ 0.16 µm² reproduces the central lobe.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 6(b)
- **Would settle it:** State what fixed R, or quote only the product.
- **Summary:** One lobe cannot determine both parameters.

### C-08: Field applied perpendicular to the junction

**Claim (verbatim).** "Fraunhofer oscillations of the critial supercurrent with magnetic field perpendicular to the junction" (p.7)

**Internal evidence.** For Φ = B·2R·deff in Eqs. (2) and the fit, the field must lie in the junction plane. SI S6 speaks of 'misalignment between the applied field and the junction plane', implying an in-plane nominal field. The methods give no magnet or orientation.

**Literature.** No source needed.

**Alternatives.** If the field really was normal to the plane, the Airy analysis does not apply and the pattern is a thin-film screening problem.

**Standard practice.** Orientation must be stated in methods.

**Strongest reading.** A field was swept; its orientation is stated inconsistently.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, SI S6, Eq. (2)
- **Would settle it:** State the field direction relative to the substrate.
- **Summary:** Text and SI imply different orientations.

### C-09: Coherent tunnelling through about 4.5 nm of AlN

**Claim (verbatim).** "Despite an AlN barrier thickness ∼4.5 nm, the NbN/AlN/NbN trilayers exhibit coherent Josephson tunneling" (abstract)

**Internal evidence.** Josephson coupling across the trilayer is shown (C-05). That the current crosses the full 4.5 nm is not: the barrier thickness varies (Fig. 3(e)), subgap leakage and MAR-like structure point to high-transparency regions (the paper says so, p.6 and SI S3), the field pattern is non-ideal, and the RA decay length is very long (D-04). The paper itself raises barrier transparency and a polarization explanation (p.3–4, labelled unproven) and unresolved thickness non-uniformity (p.7), but the abstract and p.7 still state coherent tunnelling through the barrier.

**Literature.** Sputtered NbN/AlN/NbN shows Jc ∝ exp(−9.84 d/nm), 1.13 A/cm² already at 2.09 nm [C-003]. Extrapolated to 4.5 nm that is about 6e-11 A/cm²; growth and AlN phase differ, so this is an order-of-magnitude guide only.

**Alternatives.** Current through thin spots, pinholes or defect states is the ordinary explanation and is not excluded.

**Standard practice.** A claim of this size needs a test that separates uniform tunnelling from localized paths: area scaling of the supercurrent, and Jc against measured thickness.

**Strongest reading.** The nominally 4.5 nm trilayer supports a Josephson supercurrent; its path through the barrier is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e), SI S3; C-003
- **Would settle it:** Measured Isw against area and against STEM-measured thickness, with Fraunhofer patterns that show uniform current.
- **Summary:** Coupling is shown; uniform tunnelling through the full nominal thickness is not.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
