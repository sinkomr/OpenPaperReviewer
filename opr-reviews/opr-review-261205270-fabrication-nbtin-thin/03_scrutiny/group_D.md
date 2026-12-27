# Group D: Vacancy-type defects (PALS, DBS)

Re-read before this group: §2 PAS paragraph; §3 pp. 8–10; Figs. 4 and 5 at native resolution. Values read from Fig. 5 at 6 keV, in order 5.0, 7.0, 9.0 × 10⁻³, 1.0, 1.5, 1.8 × 10⁻² mbar: S ≈ 0.519, 0.520, 0.529, 0.530, 0.539, 0.541; W ≈ 0.0866, 0.0873, 0.0843, 0.0842, 0.0791, 0.0789; τ1 ≈ 0.177, 0.190, 0.196, 0.207, 0.217, 0.231 ns; I1 ≈ 88, 92, 80, 74, 55, 51 %; τ2 ≈ 0.30, 0.33, 0.47, 0.45, 0.45, 0.42 ns; I2 ≈ 12, 9, 20, 26, 45, 49 %; τav ≈ 0.19, 0.20, 0.25, 0.27, 0.32, 0.32 ns.

### D-01: τav increases with deposition pressure

**Check.** Fig. 4(a) shows six depth profiles, ordered by pressure over the whole 2–18 keV range. At 6 keV the spread runs from ~0.19 to ~0.32 ns, far larger than the error bars, which are ≤0.01 ns at 6 keV (Fig. 5(g)). The 5.0 and 7.0 × 10⁻³ mbar films nearly coincide, as do 1.5 and 1.8 × 10⁻² mbar, so the increase comes in steps, but it is monotonic. As a consistency check, τav ≈ τ1I1 + τ2I2 recomputed from the read values gives ≈0.19, 0.20, 0.25, 0.27, 0.32, 0.32 ns, matching Fig. 5(g). The 7.0 × 10⁻³ mbar profile has very large error bars at 8–12 keV, which is not explained (P-20), but it does not affect the 6 keV comparison. One film per pressure (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: S increases with deposition pressure

**Check.** Fig. 4(b) and Fig. 5(a) show S at 6 keV rising from ~0.519 to ~0.541 in three clusters: (5.0, 7.0 × 10⁻³), (9.0 × 10⁻³, 1.0 × 10⁻²) and (1.5, 1.8 × 10⁻² mbar). The plateaus between 3 and 12 keV are flat and well separated. The S and W energy windows are not stated (P-14), but the comparison within one series on one spectrometer is internally valid. Reading the rise as an increase in "effective defect concentration" is hedged, and it is the standard reading of S when the defect type does not change (but see D-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: S up, W down: no major change in local defect chemistry

**Claim (verbatim).** "This inverse behaviour indicates an increasing concentration and/or size of open-volume defects, without a major change in the local defect chemistry. The latter is concluded based on a general inverse relation between both parameters [41]." (§3, p. 9)

**Internal evidence.** Opposite trends in S and W occur whenever annihilation with core electrons decreases, whatever the defect type. No S–W plot is shown (AH-2). Using the values read from Fig. 5(a, b), the local slope ΔW/ΔS between neighbouring films ranges from about −0.1 to −0.54, against a least-squares slope of −0.39. Residuals reach ~9 × 10⁻⁴ in W, which is larger than the plotted W error bars appear to be. Given the reading precision, this does not prove that the trajectory bends. It does show that no single line has been demonstrated. The paper's own PALS results describe two defect populations whose lifetimes and intensities change differently (τ2 jumps from ~0.33 to ~0.47 ns between 7.0 and 9.0 × 10⁻³ mbar). With such a mixture, S–W points are generally not expected to stay on one line.

**Literature.** Ref. [41], opened in full, uses the criterion that "if there is single type of defect, the W-S plot will be a straight line passing through the point" of the defect-free reference (W_b, S_b), and draws its conclusions from fitted slopes of such plots with a defect-free reference [C-002]. The paper applies the conclusion of [41] without the test that [41] uses. The positron review by Tuomisto and Makkonen (abstract read) states that combining experimental and theoretical methods "allows for detailed identification of the defects and their chemical surroundings" [C-007]; a chemical-surroundings conclusion is thus an identification result, not a by-product of opposite S and W trends.

**Alternatives.** A change in the mix of defect types (vacancies vs vacancy clusters, metal vs N sublattice, decoration by O) would also move S up and W down.

**Standard practice.** An S–W plot including a bulk reference point, with uncertainties and a linearity test, is the standard basis for a same-defect-type statement (AH-2).

**Strongest reading.** S rises and W falls with pressure. Whether the defect chemistry stays the same is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3 p. 9, Fig. 5(a, b); C-002
- **Would settle it:** An S–W plot of all six films with uncertainties and a reference point for defect-free NbTiN, tested for linearity.

### D-04: τ1 near the monovacancy range at low pressure, larger at high pressure

**Claim (verbatim).** "At low deposition pressures, τ1 lies close to the monovacancy range [12] ... With increasing pressure, τ1 shifts above the monovacancy range, indicating that the smaller defect component also becomes larger." (§3, p. 9)

**Internal evidence.** Fig. 5(c) shows τ1 rising from ~0.177 ns, inside the grey V1 band (~0.175–0.19 ns), to ~0.231 ns, at the V5 line. The rise is monotonic and large compared with the error bars. Reading τ1 as the lifetime of a defect of a given size needs two things. First, a trapping model in which τ1 is a defect state and not a reduced bulk component: that requires near-saturation trapping or an explicit trapping-model analysis (AH-1). Second, the calculated lifetimes for V1…V15 in NbTiN (AH-3). The paper gives neither: no bulk lifetime of NbTiN, no fit quality, no time resolution, no component correlations (P-38–P-42, AH-5). It defers all of these to [12]. The thresholds, the caption says, depend "on the model parametrisation method".

**Literature.** The full text of [12] could not be reached from this environment, so the thresholds and the trapping analysis could not be checked [C-001]. Tuomisto and Makkonen describe combining experiment with calculated lifetimes to identify defects [C-007].

**Alternatives.** If trapping is not saturated, a rising τ1 can come from a changing balance between bulk annihilation and trapping, not from larger defects. Fitted τ1 and τ2 are also correlated, so part of the change in τ1 may be absorbed from τ2 (P-39). A shift in composition (A-01) would change the bulk lifetime and the vacancy lifetimes too.

**Standard practice.** A defect-size assignment normally states the bulk lifetime, the trapping model, the fit statistics and the calculated reference lifetimes (AH-1, AH-3, AH-5).

**Strongest reading.** The shorter fitted lifetime component lengthens from ~0.18 to ~0.23 ns. Reading it as defects growing from monovacancy size is plausible but depends on a model this paper does not present.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §3 p. 9, Fig. 5(c, d) and caption; C-001
- **Would settle it:** The bulk lifetime of NbTiN and the trapping-model analysis (with fit χ², time resolution and τ1–τ2 correlations) for these spectra.

### D-05: I2 rises strongly; τ2 stays high

**Check.** Fig. 5(f) shows I2 ≈ 12, 9, 20, 26, 45, 49 %, a fourfold rise with one dip at 7.0 × 10⁻³ mbar. Fig. 5(e) shows τ2 ≈ 0.30, 0.33 ns at low pressure and 0.42–0.47 ns above 9 × 10⁻³ mbar, with the non-monotonic behaviour stated honestly in the text. As observations of fitted parameters, both are plainly shown. Their physical reading is D-06 and D-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Larger defects are vacancy clusters located most likely at grain boundaries

**Claim (verbatim).** "The τ2 component (Fig. 5(e)) represents larger open-volume defects, such as vacancy clusters, located most likely at grain boundaries, similarly to τ1 related defects." (§3, p. 9)

**Internal evidence.** No measurement locates the defects. The argument is that the SEM and AFM images show "certain irregularities" (p. 9) and more distinct columns at high pressure (B-02). That is consistent with open volume at column boundaries, which is plausible for zone-1-like growth [C-006]. But the crystallite size reportedly *doubles* with pressure (C-05), which would reduce the grain-boundary area per volume if the coherence length tracked the grain size. The paper does not address this tension. τ2 values of 0.42–0.47 ns, above the V15 line, are typical of large open volumes, but large voids also exist inside grains.

**Literature.** No source cited for the location.

**Alternatives.** Vacancy clusters inside the grains; voids between columns that are not grain boundaries in the crystallographic sense; open volume associated with N-sublattice disorder.

**Standard practice.** Locating defects normally uses TEM of the column boundaries, positron diffusion-length analysis, or a comparison of samples with controlled grain size (P-9, P-11).

**Strongest reading.** A larger-open-volume component grows in weight with pressure. Its location is not established. The claim is hedged ("most likely"), but the abstract and conclusion carry it forward as an association with grain boundaries.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3 p. 9; Fig. 1; §3 p. 8 (crystallite size)
- **Would settle it:** Cross-sectional TEM of the high-pressure film imaging open volume at column boundaries, or PAS on films of controlled grain size.

### D-07: Larger or possibly more concentrated vacancy-type defects

**Claim (verbatim).** "both the average positron lifetime (τav) and S-parameter increase with deposition pressure, indicating the formation of larger or possibly more concentrated vacancy-type defects" (Abstract)

**Internal evidence.** Two observables from two separate instruments (PALS at MePS, DBS at SPONSOR) rise together (D-01, D-02). The component analysis shows the long-lifetime fraction I2 quadrupling (D-05). τav of 0.25–0.32 ns at high pressure is well above monovacancy values in the paper's own scale (Fig. 5(c)), so the high-pressure films do contain more open volume per annihilation site. The statement is hedged: "larger or possibly more concentrated". Both techniques use the same positron probe (P-11), so they are not fully independent, but that is unavoidable for this claim.

**Literature.** Positron annihilation is the standard probe of vacancy-type defects [C-007]; reading τav and S as measures of open volume is the conventional use.

**Alternatives.** (1) Substrate or surface contribution: excluded at 6 keV (A-05). (2) A change in the bulk lifetime from composition (A-01). In the reviewer's judgement (not checked against a source in this run), a plausible shift in Ti/Nb or N content would change τ_bulk by far less than the observed ~130 ps rise, so it is unlikely to explain the trend. (3) Positronium or surface states in open porosity at column boundaries would also raise τav and S. That is still open volume, consistent with the claim.

**Standard practice.** Met for the hedged form, given AH-1/AH-3 for the finer assignments (D-04).

**Strongest reading.** The claim as written: open-volume defects become larger and/or more numerous with pressure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: Conclusion: higher open-volume defect concentration

**Claim (verbatim).** "Increasing the pressure changed the films from compact, (200)-oriented structures to more pronounced columnar films with dominant (111) texture, reduced compressive stress, and higher open-volume defect concentration." (Conclusion; the defect part)

**Internal evidence.** The Introduction itself says τav reflects "defect size convoluted with defect concentration" (p. 3). The abstract hedges ("larger or possibly more concentrated"). The Conclusion states *concentration* flatly, and its next sentence speaks of an inverse correlation with "average size" (E-05). Neither τav nor S separates size from concentration without a trapping-model analysis (AH-1), which is not presented. The rise of I2 does show a growing fraction of positrons annihilating at large open volumes. That is evidence for more trapping at large defects, but it is not a defect concentration.

**Literature.** As D-07 [C-007].

**Alternatives.** Larger defects at constant number would also raise τav and S.

**Standard practice.** Trapping rates or concentrations from a trapping model, with the bulk lifetime (AH-1).

**Strongest reading.** Larger and/or more numerous open-volume defects (D-07). Concentration alone is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §1 p. 3 (τav definition); Abstract; §4
- **Would settle it:** Trapping-model analysis giving trapping rates (concentrations) for each component.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-07 (E-02, E-03, E-05); D-06 (E-04)
- Registry changes made in this phase: none
