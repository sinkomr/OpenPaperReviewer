# Group C: Thermal conductivity (TDTR)

### C-01: fits "confirm the reliability" of the model and κ values

**Claim (verbatim).** "The experimental data exhibit excellent agreement with the theoretical model, confirming the reliability of the adopted heat transport model and the extracted thermal conductivity values." (p. 10–11)

**Internal evidence.** Fig. 6 shows fit lines that follow the data in all four panels. For the 82 and 199 nm films (panels a, b) the data at delays below ~500 ps scatter by roughly ±0.02–0.04 in ratio, similar to the whole change between curves at neighbouring temperatures, and the fit lines of different temperatures overlap. Fit parameters and their sensitivities are not given. A curve that follows the data shows that some parameter set describes the signal, not that κ is determined, if κ and an interface conductance are correlated.

**Literature.** Not needed beyond A-05.

**Alternatives.** Degeneracy between κ and the transducer/film or film/substrate interface conductance, especially for 82–200 nm films (C-04).

**Standard practice.** Report sensitivities and show κ is not correlated with other fitted parameters (P-24, P-9, P-10).

**Strongest reading.** The model describes the TDTR signal for each film; reliability of the extracted κ rests on the unlisted inputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 11
- **Would settle it:** the table of fit parameters and sensitivities, and a fit to the thinnest film with the interface conductances free.
- **Summary:** fits track the data; that does not establish the κ values without the fit inputs.

### C-02: electronic κ is "minimal"

**Claim (verbatim).** "the electronic contribution to total thermal conductivity is minimal" (p. 11)

**Internal evidence.** The paper gives the Wiedemann–Franz law but no number. Calculation, κ_e = LσT with L = 2.44×10⁻⁸ W Ω K⁻² (degenerate limit) and σ from Fig. 4: 82 nm at 300 K, 33×10³ S/m gives 0.24 W m⁻¹ K⁻¹, 12% of κ (2.1); 82 nm at 600 K, 0.22 W m⁻¹ K⁻¹, 22% of κ (1.0); 616 nm at 300 K, 0.25, 9% of κ; 199 nm at 600 K, 0.16, 13%. With L = 1.5×10⁻⁸ (non-degenerate limit) the shares are 5–13%.

**Alternatives / Literature.** None needed. [51] was not opened.

**Strongest reading.** κ_e is 5–22% of κ; phonons carry most of the heat, as the text goes on to say, but "minimal" understates it for the thin films at high T, and κ_e was not subtracted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 7, p. 11; calculation above
- **Would settle it:** κ_e from measured σ, with a stated Lorenz number, subtracted from κ in Fig. 7.
- **Summary:** by Wiedemann–Franz κ_e is 5–22% of κ, so phonon-dominated holds, "minimal" does not for 82 nm at 600 K.

### C-03: κ lower than the comparator and falling with thickness

**Claim (verbatim).** "the thermal conductivity of the films is significantly lower than the bulk value and decreases markedly with reduced film thickness." (p. 11)

**Internal evidence.** Fig. 7 (±0.05, error bars 6–11%, taken as one standard deviation since the paper does not say). Against the comparator (3.3 at 300 K, 2.3 at 400, 1.7 at 500, 1.3 at 600): the 82 nm film is lower by 36%, 35%, 24%, 23%; the 199 nm film by 24%, 22%, 12%, 8%. The 616 and 813 nm films are 12–15% below it at 300 K but within error of it at 500–600 K (e.g. 813 nm: 1.4 ± 0.13 against 1.3 at 600 K). Thickness trend, 82 against 813 nm: 2.1 against 2.9 at 300 K (difference about 2.2 combined error bars), 1.5 against 2.1 at 400 K (2.1), 1.3 against 1.6 at 500 K (1.7), 1.0 against 1.4 at 600 K (2.7). The comparator has no error bars. Neither the direction of the measurement (cross-plane for standard TDTR; in-plane for S and σ in ZEM-3) nor the comparator's direction is stated.

**Literature.** The comparator matches the unalloyed SnS crystal of [32] [C-001]; Ag-doped SnS in [8] has κ < 0.45 W m⁻¹ K⁻¹ at 873 K [C-004, abstract], so "the bulk value" depends on which sample.

**Alternatives.** Interface thermal resistance in the TDTR stack (C-04); anisotropy: a cross-plane κ of a columnar polycrystal compared with another direction of a crystal; different stoichiometry.

**Standard practice.** κ from a like-for-like reference in the same direction, with uncertainties on both sides (P-6, P-25, P-28).

**Strongest reading.** The thinnest two films have lower κ than the plotted curve at all T by 8–36%, and κ falls with thickness at about 2 combined error bars at each T; the thick films equal the curve above ~500 K.

**Defence pass (Phase 7).** The authors could reply that the paper itself narrows the sentence on p. 13 ("their thermal conductivity approaches the limit of bulk materials" for the 616 and 813 nm films). That passage confirms the narrower form above and does not remove the need to narrow the headline sentence, which is written for "the films". Headline claim with a narrower form that stands: Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, p. 12; C-001
- **Would settle it:** κ of the same films in one stated direction with the substrate and interface conductances determined, plus a like-for-like bulk reference.
- **Summary:** lower κ holds for the 82/199 nm films and the thickness trend is ~2σ, but the thick films match the curve above 500 K.

### C-04: boundary scattering as the cause of the thickness trend

**Claim (verbatim).** "This phenomenon is mainly attributed to the classical phonon size effect: as thickness decreases, boundary scattering of phonons is enhanced due to the polycrystalline nature of the films" (p. 11)

**Internal evidence.** No grain size is measured and no interface conductance is reported. Calculation: if the measured κ is an effective value, κ_eff = t/(t/κ_int + R), with R the series resistance of the two interfaces. Taking κ_int = 3.3 W m⁻¹ K⁻¹ (the comparator's value at 300 K) and R = 1.5×10⁻⁸ m² K W⁻¹ (conductance 67 MW m⁻² K⁻¹), the model gives 2.06, 2.64, 3.05 and 3.11 for 82, 199, 616, 813 nm, against 2.1 ± 0.2, 2.5 ± 0.25, 2.8 ± 0.3, 2.9 ± 0.3 measured: all four inside the error bars. κ_int = 2.9 with R = 1.0×10⁻⁸ (100 MW m⁻² K⁻¹) also fits. Sensitivity: κ_int = 3.3 with R = 1.0×10⁻⁸ does not fit 82 and 199 nm (2.35, 2.83), so only a limited region of (κ_int, R) works. The conductance needed is a commonly seen scale for a metal transducer on a semiconductor (reviewer's recollection, not verified in this run); the paper reports no interface conductance.

**Literature.** [52] concerns in-plane κ of columnar-grained films [C-003, abstract opened]. The titles of [53] and [54] in the records (a quasi-one-dimensional ZrTe3 crystal; thermal conduction in classical low-dimensional lattices) suggest they do not concern boundary scattering in polycrystalline films; they were not opened.

**Alternatives.** Interface resistance as above; grain boundaries inside the film (in-plane grain size is ~100 nm in Fig. 1a, b, so thickness and grain size may both change); the thin films may differ in composition. Nothing in the paper separates these.

**Standard practice.** Fit κ, the heat capacity and the interface conductances with sensitivities, or measure a thickness series with the same transducer thickness and interfaces (P-24, P-8).

**Reply the authors could make.** The paper gives a quantitative reason on p. 12: most heat is carried by phonons of 10–300 nm mean free path [56], the 82 nm film is below that range, and the 616 and 813 nm films are well above it. That makes boundary scattering plausible and fits the thick films approaching the curve. It does not separate it from interface resistance (the same trend), and its numbers rest on [56], which could not be read (C-05).

**Strongest reading.** κ measured by TDTR decreases with thickness; phonon boundary scattering is one possible cause, an interface-resistance contribution is another.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 7, p. 11; calculation above; C-003
- **Would settle it:** TDTR fits with the Al/SnS and SnS/substrate conductances determined independently (for example from a thickness series, or a frequency-dependent measurement), and grain size from XRD or TEM.
- **Summary:** the trend is observed, but a constant interface resistance of ~1–1.5×10⁻⁸ m² K W⁻¹ reproduces it, and the paper does not separate the two.

### C-05: 70–80% of κ from phonons with MFP < 200 nm

**Claim (verbatim).** "approximately 70%—80% of the thermal conductivity of SnS is contributed by phonons with mean free paths less than 200 nm." (p. 12)

**Internal evidence.** Taken from [56], which is a study of monolayer, bilayer and bulk SnS according to its record title [C-009]. The paper does not say whether the number is for bulk SnS, which direction, which temperature range, or whether the source calculates it or quotes it.

**Literature.** [56] could not be opened beyond its bibliographic record in this run [C-009]. Cumulative-κ results depend on direction, on doping and on the calculation's anharmonic model.

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** The cited work should be checked for the quantity, regime and direction used (P-14).

**Strongest reading.** Unknown; the claim is carried by one source I could not read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12; C-009 (metadata only)
- **Would settle it:** the cumulative κ against mean free path in [56] for bulk SnS, stated direction and temperature.
- **Summary:** the number comes from one source that could not be read beyond its record.

### C-06: κ decreases with T

**Check.** Fig. 7: all four film curves fall monotonically from 300 to 600 K (by 52–54%), as does the comparator (by 61%). The explanation (Umklapp scattering ∝ 1/T) is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** every κ curve falls with T.

### C-07: electrical and thermal transport "partially decoupled"

**Claim (verbatim).** "This suggests that electrical and thermal transport can be partially decoupled at the nanoscale" (p. 11)

**Internal evidence.** The preceding sentence says that "electrical performance is not compromised to the same extent, as evidenced by the power factor results (Figure 5)". Check with Figs. 5 and 7, 82 nm against 813 nm: at 300 K, PF 23.3 against 34.5 (−32%) while κ is 2.1 against 2.9 (−28%); at 600 K PF 13.8 against 21.0 (−34%) and κ 1.0 against 1.4 (−29%). The relative decline of PF is as large as that of κ. What is true is that σ itself does not change with thickness within ±1×10³ S/m (Fig. 4) while κ does (if the κ trend is real, C-04), and that S falls with thinning.

**Alternatives.** An apparent decoupling produced by interface resistance in κ (C-04).

**Strongest reading.** σ is independent of thickness over 82–813 nm while κ falls; PF falls by as much as κ, so no net decoupling benefit is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 4, 5, 7, p. 11
- **Would settle it:** ZT with uncertainty for the thinnest film against a thick film of equal carrier concentration.
- **Summary:** σ is thickness-independent while κ falls, but PF falls as much as κ, so the premise sentence is not borne out by Figs. 5 and 7.

### C-08: thick-film κ close to bulk

**Check.** Fig. 7: 616 and 813 nm films give 2.8 and 2.9 against 3.3 at 300 K (−15 to −12%), 1.6 against 1.7 at 500 K, 1.3 and 1.4 against 1.3 at 600 K, within the error bars from 450 K up. Statement holds, with the earlier note (C-03) that this sits uneasily with "significantly lower than the bulk value".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 7 shows 616 and 813 nm κ within 15% of the curve and within error above 450 K.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
