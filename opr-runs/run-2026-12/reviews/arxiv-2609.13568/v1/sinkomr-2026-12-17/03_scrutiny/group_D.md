# Group D: Superconductivity and localisation

Citation ids: C-011 Beloborodov et al., Granular electronic systems (arXiv:cond-mat/0603522v1); C-003 Chen et al. preprint. Values from Fig. 8 are read from the enlarged panel (T0 +-30 %, Tc +-0.05 K).

### D-01: No systematic dependence of Tc on T0

**Claim (verbatim).** "No clear dependence of Tc on T0 is observe as samples spanning nearly two orders of magnitude in T0" (p5; Abstract 6)

**Internal evidence.** Fig. 8 has 16 points. T0 runs from about 0.017 to 0.125 K, a factor of about 7 (0.9 decade), not "nearly two orders of magnitude"; Tc runs from 2.1 to 3.8 K. Within that window the points do not follow a single trend: Tc groups by power density (2.41 W/cm^2: 3.2 to 3.8 K at T0 0.06 to 0.10 K; 4.39 W/cm^2: 2.1 to 2.2 K at T0 0.10 to 0.12 K; 3.29 W/cm^2: 2.2 to 3.5 K across 0.017 to 0.14 K). Four features limit what this shows. (1) Only films with a Tc are plotted. Fig. 7 has films with T0 up to 0.65 K (five films at 2.41 W/cm^2, two at 0.4 to 0.65 K, absent from Fig. 8 where the 2.41 W/cm^2 films have T0 at most 0.1 K); Fig. 1 shows that the films with the largest resistive upturn have Tc below 0.2 K or none. Where Tc falls to zero, T0 is not plotted, so the range in which Tc is suppressed is outside the figure. (2) The populations differ: Fig. 8 has 11, 3 and 2 films at 3.29, 2.41 and 4.39 W/cm^2, Fig. 7 has 5, 5 and 15 films at 3.29, 2.41 and 4.82 W/cm^2, and the 4.39 W/cm^2 value appears nowhere else. (3) Tc is not defined (onset, midpoint, zero) and several films share Tc values of 2.9, 2.3 and 2.2 K, which suggests coarse values. (4) T0 has no uncertainty and its fit window differs between captions (5 to 50 K, 15 to 50 K). For the 2.41 W/cm^2 circles, Tc falls as T0 rises (3.8 to 3.2 K from 0.06 to 0.10 K), which is a dependence within one series.

**Literature.** none needed for the observation.

**Alternatives.** Both T0 and Tc may depend on power and composition separately; the grouping by power density suggests this.

**Standard practice.** The same set of films in both figures, a stated Tc criterion, and the range of the independent variable matched to the claim (P-15, P-18, P-19, P-21).

**Strongest reading.** Among 16 films with a measurable Tc and T0 of about 0.02 to 0.13 K, Tc (2.1 to 3.8 K) shows no clear single-valued dependence on T0 and instead groups by sputtering power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 7; Fig. 1
- **Would settle it:** Tc and T0 for the same films in both figures, with non-superconducting films included and the Tc criterion stated.
- **Summary:** within 16 films spanning less than one decade of T0, Tc shows no clear trend; the films where Tc vanishes are absent.

### D-02: Decoupling of localisation from the superconducting energy scale

**Claim (verbatim).** "indicating a decoupling between localization physics and the superconducting energy scale" (Abstract 6; Conclusion)

**Internal evidence.** The inference needs three things: that T0 measures localisation, that Tc was tested over the range in which localisation changes, and that Tc is the superconducting energy scale. None holds. (1) T0 is not in the VRH regime (C-02), and its link to localisation is unsupported (C-05). (2) The Tc against T0 test covers 0.9 decade of T0 and omits films without a Tc (D-01). (3) Tc from a resistive transition is a global coherence temperature, not the pairing energy; the paper itself says the resistive transition marks "the onset of phase coherence" (D-04). The paper's own Fig. 1 shows Tc falling from about 3 K to below 0.2 K, then to none, as N2 flow raises R(T); the Abstract states this two sentences before (B-01), so Tc is coupled to the same knob as the resistive upturn. The claim therefore lacks a test over the range where Tc changes.

**Literature.** In the granular-film theory reviewed in C-011 (opened, Sec. I), grains with a pairing gap close to the bulk value can sit in an insulating state, and the global transition depends on the Josephson coupling against the charging energy: "Strong Josephson coupling, J >> Ec, suppresses the phase fluctuations leading to the globally coherent superconducting state". That picture separates the gap from the global Tc, but it makes the global Tc depend on the intergrain coupling, the same coupling that sets the transport between columns; it does not predict independence of the resistive Tc from the transport. The preprint of Chen et al. (C-003) finds Tc of ZrNx falling to zero as N-rich films become strongly insulating.

**Alternatives.** Tc and T0 both depend on composition; the sample sets differ between figures; Tc defined differently across films.

**Standard practice.** A tier-3 claim of decoupling needs evidence that excludes the ordinary expectation that stronger localisation lowers Tc, here a test over the full range, with a localisation measure independent of the transport (P-11, P-12).

**Strongest reading.** Among superconducting films with T0 of 0.02 to 0.13 K, Tc does not follow T0 (the observation of D-01, itself only partly supported). That is the narrower form of the claim that the evidence supports. No decoupling of localisation physics from the superconducting energy scale is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, D-01
- **Basis:** paper: Fig. 8; Fig. 1; p5 (D-04 sentence); C-011; C-003
- **Would settle it:** Tc against an independent localisation measure for films from metallic to non-superconducting, including those of Fig. 1.
- **Summary:** only the absence of a Tc-T0 trend among 16 superconducting films is shown; T0 is not a localisation scale and the range excludes films where Tc vanishes. (Phase 7: lowered from Unsupported, Critical.)

### D-03: Pairing in the columns, hopping through the boundaries

**Claim (verbatim).** "Pairing is therefore set by the local environment of the column interior, while hopping transport is governed by the highest-resistance path through the film, namely the intercolumnar boundaries." (p5)

**Internal evidence.** The argument is that xi of 7 nm is smaller than the columnar width of about 25 nm. That ratio shows that a pair fits inside a column; it does not show that Tc is set by the interior, nor that hopping is set by the boundaries. No measurement of boundary resistance, interior resistivity or local Tc is shown. xi has a 5 to 7 nm range (B-10), is derived from a resistive midpoint that the paper itself says marks global phase coherence (D-04), and comes from one film; the "about 25 nm" is not tied to that film (Fig. 3d shows 21 to 34 nm). Grain width changes by 1.6 while R_s changes by 25 (A-09), so the boundary transparency or composition must vary, and the picture does not say how. The explanation is offered for D-01, which is itself only partly supported.

**Literature.** The granular-film review (C-011) supports the general picture of grains with pairing coupled by junctions, but in that picture the global transition depends on the intergrain coupling (see D-02), so Tc and boundary transport would be linked, not independent.

**Alternatives.** Composition varies from film to film and sets both Tc and boundary resistance; percolation through a distribution of Tc; Tc and T0 both depending on power.

**Standard practice.** A mechanism for the absence of a correlation is proposed after the correlation is established; a test is a local probe (conductive AFM, TEM with spectroscopy, scanning SQUID) or a separate series varying column width at fixed composition (P-7, P-12).

**Strongest reading.** xi (5 to 7 nm) is smaller than the columns (about 25 nm), which is compatible with pairing inside a column; the assignment of Tc and of hopping to different regions is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p5; Fig. 3d; Fig. 4; C-011
- **Would settle it:** a series at fixed composition varying column width, or a local probe of the boundary and interior.
- **Summary:** only that xi is below the column width is shown; that Tc and hopping come from different regions is a hypothesis.

### D-04: Resistive transition marks phase coherence

**Check.** For granular films, a resistive transition that marks global phase coherence rather than the loss of pairing is the established picture (C-011, Sec. I). Whether these films are granular in that sense is assumed. Broadening with field (Fig. 4a) is shown by any type-II superconductor through vortex motion and fluctuations, so the observation does not select this picture. If the picture is right, the Hc2 and xi taken from the resistive midpoint (B-05, B-10) are not pairing-breaking quantities, which the paper does not draw out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; p5; C-011
- **Would settle it:** magnetisation or specific-heat Hc2, or the tunnelling gap.
- **Summary:** a standard picture for granular films, applied without a test, and in tension with the use of the resistive midpoint as Hc2.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported (D-01, D-02, D-03, D-04), 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (after Phase 7: D-02 lowered from Unsupported)
- Claims that other groups depend on: D-01 (E-02 indirectly)
- Registry changes made in this phase: none
