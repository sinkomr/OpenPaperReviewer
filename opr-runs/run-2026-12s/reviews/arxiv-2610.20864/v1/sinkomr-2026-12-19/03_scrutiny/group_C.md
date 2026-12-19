# Group C: Electrical resistivity and the electron contribution

### C-01: Resistivity range and no grain-size dependence

**Claim (verbatim).** "Room-temperature electrical resistivity values were in the range of 151.9 to 177.0 µΩ cm and likewise showed no grain-size dependence." (Abstract)

**Internal evidence.** Fig. 6a (read, ±1 µΩ cm): 151.9 (9.3 µm), 177.0 (13.3), 176.5 (18.7), 160.3 (21.5), 160.7 (28.8). The range matches the text. The pattern is non-monotonic: Spearman ρ = 0.1 (ranks of ρ: 1, 5, 4, 2, 3 against ranks 1-5 of grain size), no trend. Between-specimen scatter is 6.7% (SD) and the range is 15% of the mean. The error bars are not explained and differ by more than a factor of 20 (≲ ±0.5 µΩ cm for S1750 and S1900, about ±11-12 for S1800 and S1850, about ±6.5 for S1950); the Methods say each specimen was measured at three currents and in several lead configurations, but not what the bars show. The resistivity of the nominally equivalent specimen in Ref. [10] (1950 °C, same batching; ≈120 µΩ cm against 160.7 here, C-002) differs by about 34%, more than the whole range here; whether this is specimen variability or measurement reproducibility is not discussed.

**Literature.** Ref. [10] (C-002) is the only comparison; another HEC, (Hf,Ta,Zr,Nb)C, has 80.9 µΩ cm at room temperature (Ref. [12] abstract, C-012).

**Alternatives.** Any trend smaller than the 15% between-specimen scatter could be hidden; resistivity values also depend on composition/defect content (A-05), which co-varies with temperature.

**Standard practice.** Van der Pauw with thickness measured, repeated at several currents is standard (P-5); no specimen thickness is given and no uncertainty is derived (P-3).

**Strongest reading.** Resistivity of five specimens is 152-177 µΩ cm and shows no monotonic trend with grain size; differences of up to 16% between specimens are not explained by grain size.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a (p. 20); C-002
- **Summary:** The values match Fig. 6a and show a non-monotonic pattern with Spearman ρ ≈ 0.1.

### C-02: Electron fraction of 58-68%

**Claim (verbatim).** "The electron contribution to room-temperature thermal conductivity was estimated to be approximately 58-68% of total thermal conductivity as estimated using the Wiedemann-Franz law and the theoretical Lorenz number." (Abstract)

**Internal evidence.** I recomputed κe = L T/ρ with L = 2.44 × 10⁻⁸ W Ω K⁻², T = 298 K and the Fig. 6a resistivities: 4.79, 4.11, 4.12, 4.54, 4.53 W/m K (the text's 4-5 and Fig. 6b agree). Dividing by the plotted κtot (7.05, 7.07, 6.75, 7.10, 7.25) gives 68%, 58%, 61%, 64%, 62%: the stated 58-68% follows from the inputs. The Conclusions say "60 to 70%" for the same quantity (p. 21); the abstract and p. 19 say 58-68%. The percentages inherit (i) the unquantified Cp uncertainty (B-02: with Cp 12% higher the fractions become 52-61%, still above one half); (ii) the assumption that L equals the free-electron value, which the paper states (pp. 10, 19) and which is only a first approximation: deviations of tens of per cent from it are known for non-degenerate and scattering-dependent cases (Kim et al., C-008, abstract). The error bars of κph add κtot and κe uncertainties linearly (p. 10).

**Literature.** Ref. [13] (abstract, C-006) finds 41-52% electron fractions for five other HECs; Ref. [10] (C-002) finds ≈65-88% for its specimens, including ≈88% for the specimen processed like S1950, whose κ (≈7.2 W/m K at 40 °C, read from its Fig. 4b) is the same as S1950's; the difference comes from the resistivity (≈120 against 160.7 µΩ cm). The split is therefore sensitive to the resistivity measurement.

**Alternatives.** The fraction depends on L; in a material with mean free path near the lattice spacing L may differ from L0, in either direction.

**Standard practice.** Report the fraction with the uncertainty from Cp, L and ρ (P-4, P-25); not done.

**Strongest reading.** Under L = L0 and the Neumann-Kopp Cp, electrons carry 58-68% of the heat at about 25 °C; the percentage is uncertain by roughly ±10 points, and a majority electronic share holds for the Cp spread and L within about ±20%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; Eq. (2); p. 10; C-002; C-008
- **Would settle it:** The fraction with an uncertainty from Cp, L (e.g. a Seebeck measurement) and ρ.
- **Summary:** The 58-68% follows from the inputs but has an unquantified uncertainty from Cp and L.

### C-03: Neither electron nor phonon contribution depends on grain size

**Check.** κe (4.1-4.8 W/m K, 17% range) follows ρ (see C-01) and κph (2.2-2.9 W/m K) is the difference; neither is monotonic in grain size (κph: 2.2, 2.9, 2.6, 2.5, 2.7). κph carries the combined uncertainties of κtot and κe (p. 10) and a 30% range for the five values is larger than its error bars of ±0.1-0.3, i.e. the specimen-to-specimen variation is larger than the measurement repeatability, as for ρ. "Not dependent" is again "no trend resolved". The claim is as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** κe and κph are non-monotonic in grain size within their scatter, as stated.

### C-04: Differences reflect defect state, not grain size

**Claim (verbatim).** "these differences likely reflect specimen-to-specimen variability in defect states and local chemistry (including possible light-element content and short-range inhomogeneity), rather than a direct grain size effect." (p. 19)

**Internal evidence.** The pattern of ρ against grain size (C-01) is non-monotonic, so the 16% differences are not a simple function of grain size. No measurement of defect state is presented: carbon, oxygen, vacancy content and local chemistry are not quantified (pp. 13, 20). The paper's own lattice parameter (Table 1) shows a specimen-to-specimen change that is monotonic in sintering temperature, which the text does not discuss.

**Literature.** Ref. [9] (C-001) documents temperature-dependent Ta partitioning and a lattice-parameter trend across these specimens, and states that carbon and oxygen were not measured; Ref. [10] (C-002) reports 120-137 µΩ cm for specimens with 0.1-5.4 vol% excess carbon, so resistivity in this system responds to processing by tens of per cent.

**Alternatives.** Measurement variability (the 34% difference from Ref. [10]'s specimen with the same nominal processing may be this); contact or thickness errors.

**Standard practice.** To attribute differences to defects, vary or measure them (P-7).

**Strongest reading.** The resistivity differences are not a function of grain size; their cause is not measured here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; Table 1; C-001; C-002
- **Would settle it:** Carbon and oxygen analysis and Ta partition for each specimen, plotted against ρ.
- **Summary:** ρ is not a function of grain size, but its attribution to defects is untested and hedged ("likely").

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
