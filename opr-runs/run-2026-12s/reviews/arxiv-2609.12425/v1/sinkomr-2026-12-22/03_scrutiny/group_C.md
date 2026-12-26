# Group C: Time-resolved reflectivity and SDW

### C-01: coincident relaxation-time peak

**Claim (verbatim).** "time-resolved reflectivity shows a coincident peak in the electronic relaxation time" (Abstract; Sec. II, Fig. 2(a))

**Internal evidence.** τ is shown at about 4, 50, 100, 147, 175, 203 and 246 K; the 147 K value (4.0 ± 0.3 ps) exceeds its neighbours (1.75, 2.0 ps) well beyond the bars. The peak position is therefore known only to lie between 100 and 175 K. A second rise to 2.9 ps at 246 K is not discussed. Raw traces are in the unavailable SI.

**Literature.** Not needed for the observation.

**Alternatives.** Temperature offset from the pump. Calculation: 450 μJ/cm² on an 8 μm spot is 0.23 nJ per pulse and 18 mW average at 80 MHz. Steady heating on Ge, ΔT ≈ P_abs/(π κ a) with a = 4 μm, P_abs ≈ 5–11 mW and κ ≈ 60–200 W m⁻¹ K⁻¹ (assumed), is about 2–15 K. Transient heating of the film, ΔT ≈ A F/(C d) with absorptance A = 0.1–0.4 (assumed), C ≈ 2.7 J cm⁻³ K⁻¹ (Dulong–Petit) and d = 11 nm, is about 15–60 K before heat leaves the film. The nominal 147 K is the cryostat setting, not the probed temperature. A substrate contribution (P-17) and the fit model (Eq. 1 has no phase or instrument-response term) are further uncertainties.

**Standard practice.** Dense temperature points around the anomaly and a fluence series (P-15, P-16); the cited UNiGa5 study used about 1 μJ/cm² [C-005].

**Strongest reading.** In one series on the supported film, the fitted decay time is longest at the 147 K setting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); paper: Sec. V
- **Would settle it:** Points every 5–10 K from 100 to 200 K at several low fluences, with heating estimated.
- **Summary:** One elevated point at 147 K in a seven-temperature series on a pumped spot; coincidence with 141 K is good only to tens of kelvin.

### C-02: TR-R suited to films and membranes

**Claim (verbatim).** "optical time-resolved reflectivity, which is well suited to few-nanometer-thick films and membranes" (Sec. II)

**Internal evidence.** Sec. III and Sec. I name the supported film; Sec. V says the beams were focused "onto the flake", which leaves unclear what was probed. The 800 nm probe can reach the Ge under an 11 nm metal film; no bare graphene/Ge reference is shown.

**Literature.** Pump-probe is established for bottleneck studies of bulk compounds [C-005, C-007].

**Alternatives.** Substrate carriers and phonons contributing to the transient.

**Standard practice.** A substrate-only trace at the same temperatures.

**Strongest reading.** The method was applied to this supported film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Sec. V
- **Would settle it:** A bare graphene/Ge reference and a measurement on a released membrane.
- **Summary:** Used on a supported film only; no membrane trace and no substrate separation is shown.

### C-03: optical fingerprint for films and membranes

**Claim (verbatim).** "establishes an optical fingerprint compatible with the small magnetic volumes of ultrathin films and membranes, where neutron diffraction is challenging" (Sec. III)

**Internal evidence.** No membrane was measured optically. A fingerprint needs specificity: no sample known to lack SDW order (for example a canted film as in [7], or bare substrate) is measured.

**Literature.** Decay-time slowing also occurs at gaps of other origin [C-005].

**Alternatives.** Any phase change that alters electronic scattering; substrate response; heating.

**Standard practice.** A null control (P-5) and a second sample.

**Strongest reading.** Pump-probe shows a temperature-dependent decay time in an 11 nm supported MnPtGa film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); paper: Sec. III
- **Would settle it:** The same measurement on a membrane and on a non-SDW reference film.
- **Summary:** A decay-time maximum in one supported film is shown; that it fingerprints SDW order, or works on membranes, is not.

### C-04: consistent with a bottleneck

**Check.** UNiGa5 shows a sharp rise of τ at TN with a Rothwarf–Taylor description [C-005]; [C-006] and [C-007] concern density-wave compounds (abstracts; [C-007] frames its slow process as a bottleneck involving magnons). A single elevated point cannot show the quasi-divergence those analyses use, so this is compatibility, not identification.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007
- **Summary:** Cited works link slower relaxation to density-wave gaps; the statement claims only consistency.

### C-05: SDW produces a bottleneck

**Check.** A general mechanism supported by the cited class of work; it says what an SDW can do, not that one is present.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-007
- **Summary:** Gap-induced bottlenecks in density-wave systems are established.

### C-06: data favor SDW over k = 0 reorientation

**Claim (verbatim).** "The coincident magnetic and relaxation-time anomalies therefore favor an SDW-containing state over a purely orientational k = 0 spin reorientation" (Sec. II)

**Internal evidence.** The argument is that an SDW naturally gives a bottleneck; the paper concedes that "spin reorientation can also modify electronic scattering" and offers no criterion that separates the two. The same trace rises to 2.9 ps at 246 K, near the ferromagnetic onset where no SDW is proposed, so a longer τ near a magnetic change is not specific here. No gap signature (amplitude change, fluence dependence, temperature law) is analysed.

**Literature.** Bulk MnPtGa has a canted+SDW state below 148 K [C-001]; sapphire films were reported canted below 160 K [C-002]. Either is possible for this film.

**Alternatives.** Slowing near a reorientation; a change in spin-fluctuation or spin-lattice scattering; substrate; pump heating (C-01). None is tested.

**Standard practice.** Modulated order is identified by scattering, or at least by an optical signature with controls (P-6).

**Strongest reading.** The film's anomalies are compatible with an SDW-containing state, among other possibilities. "Putative" is appropriate; "favor ... over" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); C-001; C-002
- **Would settle it:** Resonant soft x-ray or neutron diffraction for satellites on the film, or a controlled comparison with a known k = 0 film.
- **Summary:** The data allow an SDW but do not discriminate it from a k = 0 reorientation or other causes.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
