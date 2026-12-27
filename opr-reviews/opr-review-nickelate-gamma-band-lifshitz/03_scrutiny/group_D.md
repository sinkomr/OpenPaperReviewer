# Group D: Oxygen tuning and transport

Passages re-read: pp. 7–8; Methods pp. 9–10; Fig. 4 (rendered; panel c enlarged); Fig. 1e.

### D-01: O-deficient film not superconducting, metal-to-insulator crossover

**Check.** Fig. 4a shows R/R(300 K) decreasing to a minimum near 30 K and rising steeply below, with no drop. Refs. [32] (C-005) and [36] (C-010) report insulating behaviour of oxygen-deficient compressively strained bilayer-nickelate films, as cited.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-005; C-010

### D-02: The film is oxygen-deficient

**Claim (verbatim).** "Figure 4a presents the normalized temperature-dependent resistance of an oxygen-deficient SLAO-grown LPNO film." (p. 7)

**Internal evidence.** The film was annealed at 5×10⁻⁶ mbar and 150 W instead of 3×10⁻⁵ mbar and 300 W (Methods, p. 10), and its transport (Fig. 4a) and Hall sign (Fig. 4d) differ from the superconducting film. No measurement of oxygen content, vacancy site or c-axis of this film is reported (P-23, P-24); the c-axis matters because it sets which reduced kz 153 eV probes (Topic 1). One film is shown.

**Literature.** Refs. [32] (C-005) and [36] (C-010) show that reduced oxygenation drives such films insulating and turns R_H at 50 K from negative to positive, so the transport is consistent with reduced oxygen.

**Alternatives.** Other consequences of the milder anneal (e.g. incomplete healing of growth defects, different surface termination) could produce similar transport; none is excluded.

**Standard practice.** T-THIN-FILM-GROWTH 4: oxygen content measured on the film. Not done.

**Strongest reading.** The film was annealed under less oxidizing conditions and shows transport typical of under-oxygenated films; that it differs from the superconducting film only in oxygen content, and by how much, is not measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 10; Figs. 4a, 4d; C-005; C-010
- **Would settle it:** an oxygen-sensitive measurement (O K-edge XAS pre-peak, c-axis by XRD) on both SLAO films.

### D-03: β kF nearly unchanged at 103 eV

**Check.** Fig. 4c (103 eV) shows the two β peaks of the SC and O-def films aligned within the dashed guides (≈ ±0.07 Å⁻¹). No values or uncertainties are given, but the near-coincidence is visible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: γ crossings at 153 eV in the O-def film, none in the SC film

**Check.** In Fig. 4c (153 eV, enlarged), the O-def MDC shows two weak shoulders marked γ at k∥ ≈ 0.47 and ≈ 1.2 Å⁻¹, placed symmetrically about the γ′ peak at M̄ (≈ 0.85 Å⁻¹), as a γ pocket around M̄ would give; the SC-film MDC shows no such shoulders. Fig. 4b shows a γ dispersion reaching EF. The shoulders are weak and the fit has several components, but their symmetric placement about M̄ supports the assignment. As an observation at 153 eV it stands. The SLAO 153 eV trace in Fig. 4c is the same measurement shown in Fig. 3g (identical noise), reused as the reference, which is legitimate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Oxygen deficiency shifts γ upward across the same Lifshitz boundary

**Claim (verbatim).** "Oxygen deficiency similarly shifts the γ band upward, tuning it across the same Lifshitz boundary." (Abstract)

**Internal evidence.** At 153 eV the γ band crosses EF in the O-def film and not in the SC film (D-04), with β nearly unchanged (D-03). This is one pair of films at one photon energy. "The same Lifshitz boundary" refers to the 3D boundary of C-12, which is not established as three-dimensional. The O-def film's c-axis is not reported, so it is not known whether 153 eV probes the same reduced kz in both SLAO films (Topic 1). Oxygen content is not measured (D-02).

**Literature.** Removing oxygen donates electrons; a rigid-band shift would move a hole-like band top down, not up. Ref. [40] (C-006), cited by the paper for the mechanism, reports from DFT that with inner-apical vacancies "the dz2 orbital shifts downward, substantially reducing its proportion at the Fermi level", the opposite direction to the observed shift. Ref. [32] (C-005) reports that with oxygen loss "instead of a carrier doping induced band shift, a progressive spectral weight suppression of the low-energy quasiparticle band" (laser ARPES, a different band and cut). The paper does not discuss the direction of the shift relative to these expectations.

**Alternatives.** (i) A different reduced kz at 153 eV if c differs between the two SLAO films; (ii) differences other than oxygen content (D-02); (iii) suppression of the competing γ′ or background in the O-def film making γ visible without a shift. None is excluded.

**Standard practice.** P-5, P-11, P-16, P-23.

**Strongest reading.** In one SLAO film annealed under less oxidizing conditions, γ crosses EF at 153 eV where it does not in the superconducting SLAO film; this is consistent with γ moving up relative to EF, in the opposite direction to what the cited DFT predicts for oxygen vacancies; that oxygen content is the cause, and that the boundary crossed is the same 3D boundary, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-12, D-02
- **Basis:** paper: Figs. 4b, 4c; Methods p. 10; C-005; C-006
- **Would settle it:** oxygen content and c-axis of both SLAO films, and γ band-top energies of both at matched reduced kz.

### D-06: Hall coefficient negative only in the superconducting film

**Check.** Fig. 4d shows R_H(T) from 50 to 200 K: SLAO negative (≈ −0.05 to −0.01 ×10⁻³ cm³ C⁻¹), SLAO(O-def) ≈ +0.02 to +0.03, LAO, STO, LSAT positive (≈ +0.06 to +0.12). Antisymmetrization is stated (Methods); raw ρxy(B), field range and the thickness used for conversion are in Fig. S8 or unstated (P-19, P-20). One film per condition. The sign pattern is clear and agrees with ref. [36] (C-010), which found R_H at 50 K turning from negative to positive on oxygen depletion in compressively strained films. Note that the R_H ordering among the positive films (LAO > STO > LSAT) is not monotonic in strain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-010

### D-07: γ changes accompanied by Hall differences, suggesting a connection to multiband transport

**Claim (verbatim).** "Under both strain and oxygen tuning, γ-band changes are accompanied by pronounced differences in the Hall response, suggesting a connection to multiband transport." (Abstract)

**Internal evidence.** Across five films, the one in which γ does not cross EF at 153 eV (SC SLAO) is the one with negative R_H (D-06, C-05, D-04). The paper's Discussion notes that R_H combines several sheets and their mobilities. The β pocket also changes across the strain series (C-01), so the strain part of the co-occurrence does not single out γ; for the oxygen pair β is nearly unchanged (D-03), which strengthens the γ link there. The wording claims only co-occurrence and a suggested connection.

**Literature.** Ref. [36] (C-010) reports the same oxygen-driven R_H sign change and attributes it to multiband Fermi-surface reconstruction without identifying the band.

**Alternatives.** Changes in β, in scattering or mobility (e.g. disorder from vacancies) could change the sign. The hedged wording allows for this.

**Standard practice.** P-19; a quantitative two-band estimate from the ARPES pocket areas would test the link but is optional for a suggestion.

**Strongest reading.** As written: the sign change co-occurs with the γ changes in both tuning routes, which suggests a connection.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, 4d; C-010

### D-08: Hall sign change "indicating a concomitant reconstruction of multiband transport"

**Claim (verbatim).** "This evolution is accompanied by a sign change in the Hall coefficient, indicating a concomitant reconstruction of multiband transport." (p. 3)

**Internal evidence.** Same evidence as D-07, worded more strongly ("indicating… reconstruction") than the abstract and Discussion ("suggesting a connection"). That multiband transport changes is shown by the sign change; that it is a reconstruction tied to the γ evolution is not separated from β changes or scattering.

**Literature.** C-010 as in D-07.

**Alternatives.** As in D-07.

**Standard practice.** P-8 (conclusions matched to results).

**Strongest reading.** The Hall sign changes together with the γ evolution; its cause is not identified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 4d; Discussion p. 9
- **Would settle it:** a multiband Hall analysis (field-dependent ρxy with two-carrier fits) constrained by the ARPES pocket areas.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
