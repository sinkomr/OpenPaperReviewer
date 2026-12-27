# Group E: Novelty, energy storage and significance

### E-01: A novel fabrication approach for stabilising and tailoring spirals

**Claim (verbatim).** "Here, we present a novel fabrication approach for stabilizing and tailoring vertical spin-spiral profiles at room temperature and zero field in polycrystalline magnetic thin films using sequential oblique incidence deposition (OID)." (Sec. 1, p. 2)

**Internal evidence.** The approach (Pt template plus normal-incidence Fe plus rotated OID Fe top layer, Fig. 3) is new as a single-film experimental realisation relative to the works the introduction cites: the exchange-spring bilayer [15 in text], Dy-Fe multilayers at low temperature [C-002], and the trilayer theory [C-001]. The idea of a zero-field helix in a soft layer bounded by layers of different anisotropy, with OID used to set the relative angle of the boundaries between 0° and 90°, was already proposed in the simulations of ref. 18 [C-001, same group], so the novelty is the experimental, single-film version. "Stabilizing" and "tailoring" are what D-01 and D-04 find only partly shown (a remanent twist was observed; causation, stability and independent tuning not shown), and the zero-field state is called "metastable" in ref. 18 (a local energy minimum reached after a field sequence, reported there as stable without a field). A literature search for other prior work was not done beyond the cited references (refs. 24, 28 on OID spin-structured multilayers were not opened).

**Literature.** Ref. 18 theory and ref. 15 low-temperature experiment confirmed by abstract and text read in this run [C-001, C-002]. The in-text numbers for these references do not match the list (Phase 1).

**Alternatives.** Not applicable (novelty).

**Standard practice.** Place the approach against its closest prior art with the differences stated; done in the introduction.

**Strongest reading.** Realising two crossed OID anisotropies at the boundaries of one Fe film and observing a remanent twist in it is new relative to the cited works; stabilising and tailoring profiles are shown in the limited form of D-01 and D-04.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. 1 pp. 2–3; Figs. 4–7; C-001, C-002
- **Would settle it:** the control and tunability experiments asked for in D-01 and D-04; a systematic search for prior OID work on single-film twisted states.
- **Summary:** Novelty as an experimental single-film realisation holds; "stabilizing and tailoring" is only partly shown (D-01, D-04).

### E-02: Micromagnetic stored energy density of about 1.3 kJ/m³ for a 50° spiral

**Claim (verbatim).** "For the experimentally realized spin spirals, micromagnetic simulations give a stored energy density of approximately 1.3 kJ m−3 for a rotation angle of about 50o" (Sec. 3, p. 10)

**Internal evidence.** The simulation (SI p. 18) uses 100 × 1 nm cells, A = 10^-11 J/m, Ms = 1.7 × 10^6 A/m, Ku(interior) = 0 and surface layers of 3.5 nm with 6.5 × 10^4 (top) and 8.0 × 10^4 J/m3 (bottom). These differ from the text's measured values (3.8 and 5.25 × 10^4, A-05), the Ms differs from the measured 1.3 μB/Fe (B-02), and the surface layers are an assumption. The "energy stored" is quoted "with respect to the 0° spiral", which is not defined for a film with crossed axes. No simulated profile is compared with Fig. 7 or Fig. 4. Order-of-magnitude check: a uniform twist of 50° (0.87 rad) over 100 nm costs A(Δφ/d)² = 10^-11 × (0.87/10^-7)² = 7.6 × 10^2 J/m³, so 1.3 × 10^3 J/m³ with surface terms is the right order. It is 7 × 10^-4 of ½μ0Ms² = 1.8 × 10^6 J/m³ (calculation). The energy was not measured.

**Literature.** Ref. 18 quotes "a few kJ/m3" for its structure [C-001]; the micromagnetic code is MicroMagnum (SI ref. 3, not opened; code validation not discussed [C-007, metadata only for the standard MuMax3 paper]).

**Alternatives.** Not applicable.

**Standard practice.** Use measured inputs, define the reference state, compare the simulated and measured profile (P-27, P-15).

**Strongest reading.** A simulation with assumed surface anisotropy gives an energy above the uniform state of order 10³ J/m³ for a ≈ 50° twist; this is the correct order of magnitude and tiny compared with ½μ0Ms².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 18, Table 2; calculation in this block; C-001
- **Would settle it:** a simulation with the measured inputs and a reference state defined, compared with the measured profiles.
- **Summary:** The order of magnitude is right; inputs differ from the measurements, the reference state is undefined and the result is not compared with data.

### E-03: Wider spiral states could store about 7 kJ/m³

**Claim (verbatim).** "The same simulations predict that switching between wider spiral states (e.g. with opening angles between 20o and 160o), could increase the stored energy density to approximately 7 kJ m−3." (Sec. 3, pp. 10–11)

**Internal evidence.** SI Table 2 uses Ku = 5.0 × 10^5 (top) and 4.0 × 10^6 J/m3 (bottom) for α = 160°/20°, about 8–13 times (top: 5.0 × 10^5 against 3.8–6.6 × 10^4) and 60–76 times (bottom: 4.0 × 10^6 against 5.25–6.6 × 10^4) the anisotropies measured here, and a crossed angle of 160° that was never made. "Switching" between the two states was neither simulated as a process nor measured. The sentence is hedged ("could").

**Literature.** As E-02.

**Alternatives.** Not applicable.

**Standard practice.** Inputs within the range realised experimentally.

**Strongest reading.** A simulation with anisotropies 8–76 times those realised gives a larger energy; nothing in the paper shows that such anisotropies are attainable by OID.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Table 2, p. 18
- **Would settle it:** OID-made films with the large anisotropies and the 160° geometry, or a simulation restricted to the measured Ku range.
- **Summary:** The 7 kJ/m³ comes from simulation inputs far beyond measured anisotropies.

### E-04: Potential applications: energy storage, sensors, FMR filters

**Claim (verbatim).** "Potential applications include nanoscale energy-storage devices, magnetic sensors, and ferromagnetic-resonance filters, advancing all-spin-based device engineering in general." (Abstract)

**Internal evidence.** Asserted without evidence. No sensing or FMR measurement is shown, and the stored energy (E-02) is 7 × 10^-4 of ½μ0Ms². The energy-storage and FMR-filter ideas come from ref. 18's simulation [C-001] and from integer-twist helices in ref. 9 [C-003], while the twists measured here are partial (≈ 40–70°); the paper's states are not the integer-twist helices of ref. 9. The wording "Potential" hedges the claim.

**Literature.** Ref. 18 and ref. 9 propose these ideas theoretically [C-001, C-003].

**Alternatives.** Not applicable.

**Standard practice.** An outlook sentence needs no evidence if stated as such.

**Strongest reading.** The twisted films are of possible interest for the applications named in earlier theory; no property relevant to them is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; SI p. 18; C-001, C-003
- **Would settle it:** measured energy storage (e.g. a thermodynamic or field-cycling measurement) or an FMR spectrum of the twisted state compared with the uniform state.
- **Summary:** The applications are not tested, and the cited theory concerns integer-twist or hard/soft/hard helices.

### E-05: The approach avoids multilayers, cryogenics and DMI

**Check.** The magnetic part is one Fe film (92 + 8 nm) on a Pt template, measured at room temperature, so chemically distinct magnetic multilayers and cryogenic conditions are indeed not used. The Pt template and the substrate-rotation step are extra requirements. The phrase "avoids the need for" Dzyaloshinskii–Moriya interaction is a design statement: no DMI is invoked. A Pt/Fe interface carries DMI in general and the unequal R+− and R−+ (Methods p. 11) could point to a handed twist, which is not examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One Fe film at room temperature is used and no DMI is invoked; interface DMI is not excluded.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
