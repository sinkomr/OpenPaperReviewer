# Group E: Interpretation of Tc, T0 and microstructure

Re-read before judging: Figs. 1, 3d, 4, 7, 8 and pp. 4–6 of the text. I digitized Fig. 8 (markers by shape and colour; T0 on a log axis), and compared it with my Fig. 7 marker list.

### E-01: Tc shows no systematic dependence on T0

**Claim (verbatim).** "Despite this strong correlation between T0 and disorder, Tc exhibits no systematic dependence on T0" (Abstract); "No clear dependence of Tc on T0 is observe as samples spanning nearly two orders of magnitude in T0 exhibit comparable values of Tc" (Sec. III)

**Internal evidence.** Fig. 8, digitized:

| Marker (legend power) | n | T0 (K) | Tc (K) |
|---|---|---|---|
| squares (3.29 W/cm²) | 11 | 1.7×10⁻³ – 2.5×10⁻² | 2.2 – 3.5 |
| circles (2.41 W/cm²) | 3 | 0.062, 0.074, 0.103 | 3.80, 3.45, 3.20 |
| triangles (4.39 W/cm²) | 2–3 | 0.105 – 0.125 | 2.19, 2.09 |

Across the whole set, Tc does not vary monotonically with T0, and films spanning about 1.9 decades in T0 have Tc of 2.1–3.8 K. That is the observation, and it is visible. Five things limit it.

1. **Selection.** Every film in Fig. 8 has Tc > 2 K. Fig. 1 shows that in one N2 series, as the resistance upturn grows, Tc falls from about 2.8 K to about 0.1 K (4 sccm), and then to no superconductivity (6 sccm). Films with low or no Tc, where any dependence would show, are excluded or absent. No criterion for inclusion is given (P-21; Q-11).
2. **Within-group trends.** Within the circles and within the triangles, Tc falls as T0 rises (3.80 → 3.20 K over T0 0.062 → 0.103 K). These groups have 2–3 films each, so this is suggestive only.
3. **Confounding by power.** The groups differ in power density, which itself changes Tc and R□. Pooling across groups can hide a dependence within each group (P-20).
4. **Inconsistency with Fig. 7.** Fig. 8 has 11 squares, against 5 in Fig. 7, and its triangles have T0 ≈ 0.1 K, against at most about 0.012 K for Fig. 7 triangles. The legend reads 4.39 W/cm², where Fig. 7 has 4.82 W/cm². The two figures cannot be the same films with the same T0 values (P-15, P-18; Q-10).
5. **No criterion or uncertainty.** The Tc criterion is not stated, and there are no uncertainties on T0 or Tc (P-3, P-8).

**Literature.** Not needed for the observation.

**Alternatives.** A dependence of Tc on disorder that is visible only at larger disorder, i.e. in the excluded films, as Fig. 1 shows.

**Standard practice.** Plot every film, including the non-superconducting ones (as an upper bound on Tc), mark the power groups, and test the dependence within groups.

**Strongest reading.** Among films with Tc above 2 K, Tc ranges over 2.1–3.8 K without a monotonic trend in fitted T0 across power groups. Fig. 1 shows Tc being suppressed in the most resistive films.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 7; Fig. 1
- **Would settle it:** Tc (or its upper bound) against T0 and R□ for every film, with power and N2 flow marked and the same film set as Fig. 7

### E-02: Decoupling between localization and the superconducting energy scale

**Claim (verbatim).** "indicating a decoupling between localization physics and the superconducting energy scale." (Abstract; Sec. III p. 5: "superconductivity is not strongly coupled to electronic localization in normal-state transport")

**Internal evidence.** The claim needs T0 to measure localization. It does not (C-04): with T0 ≤ 0.7 K, the films are not in a hopping regime between 5 and 50 K. What Fig. 8 shows is that, among weakly disordered films, Tc is not ordered by the size of a small resistance upturn (E-01). Where the upturn becomes large, Fig. 1 shows Tc being suppressed and lost, which is coupling, not decoupling.

**Literature.** For non-magnetic disorder in a metal, "superconductivity is almost insensitive to disorder of general kind as long as it does not break the time reversal invariance" [C-002] (Anderson's theorem). Insensitivity of Tc to weak disorder is the expected behaviour in a metal. It is not evidence of decoupling from localization. Suppression of Tc with growing disorder in granular and disordered superconductors near the metal–insulator boundary is discussed in the same review [C-002].

**Alternatives.**
- Anderson insensitivity in a weakly disordered metal [C-002].
- Tc set mainly by composition or phase rather than by the boundary disorder that drives the upturn (P-27).

**Standard practice.** Show that the films are localized (P-23), and include the films that are.

**Strongest reading.** For films in which superconductivity survives above 2 K, Tc is not set by the size of their weak resistance upturn.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04, E-01
- **Basis:** paper: Fig. 1; Fig. 7; Fig. 8; C-001; C-002
- **Would settle it:** evidence of localization (C-04), and Tc for all films across the full R□ range

### E-03: ξ is several times smaller than the column width

**Check.** The paper's column widths run from 20.8 to 33.85 nm (Fig. 3d, my digitization), centred near 25 nm. With ξ = 7 nm the ratio is 3.0–4.8, about 3.6 at 25 nm, and with the WHH or BCS values (5.5, 5.0 nm) it is up to about 6.8. "Several times smaller" holds for any of these. Two notes. ξ is from the unidentified Fig. 4 film, and the width depends on R□, so the ratio for the same film is not given (P-16, P-19; Q-17). Neither ξ nor widths have uncertainties.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Coherence length and column width explain the decoupling

**Claim (verbatim).** "The coherence length extracted from Fig. 4 provides an explanation for this decoupling. … T0 and Tc consequently probe spatially distinct regions of the same film." (Sec. III p. 5; Conclusion)

**Internal evidence.**
- The explanation depends on the decoupling (E-01, partly shown) and on T0 reflecting hopping across inter-column boundaries (C-04, contradicted).
- No measurement locates either quantity in space. There is no boundary-resistance measurement, no column-width–Tc comparison and no T0 against column width.
- Fig. 3d shows that column width and R□ are strongly correlated (r = −0.94). So the interior and the boundary network are not independent variables across these films.
- The paper's own next sentence (E-05) says that "in a granular film the resistive transition marks the onset of phase coherence across the columnar array". The resistive Tc of Fig. 8 would then be set by coupling across the boundaries, the same boundaries said to set T0. The two sentences cannot both hold in the simple form given (P-7, P-12).

**Literature.** In granular superconductors, global superconductivity depends on the coupling between grains as well as on the grain interior; Beloborodov et al. review this [C-002] (this summary of the review is my reading, not a quote).

**Alternatives.**
- Anderson insensitivity of Tc to weak disorder (E-02) [C-002].
- Tc set by composition or phase in the column interior, with T0 set by any weak disorder. That is the authors' picture without the localization reading.

**Standard practice.** Test with a measurement that separates interior and boundary: Tc against column width at fixed R□, and the transition width against R□.

**Strongest reading.** ξ(0) is several times smaller than the column width (E-03), so the columns are large enough to superconduct individually. That is a premise of the explanation, already judged as E-03, not a narrower form of it. The mechanism linking T0 to the boundaries and Tc to the interiors is a proposal that the data do not test. Since this headline explanation does not stand in any narrower form, its severity is Critical.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04, E-01
- **Basis:** paper: Fig. 3d; Fig. 8; Sec. III p. 5; C-002
- **Would settle it:** Tc and transition width against column width and R□ for the same films

### E-05: Field-induced broadening fits the granular picture

**Claim (verbatim).** "This picture is further consistent with the field-induced broadening evident in Fig. 4a, since in a granular film the resistive transition marks the onset of phase coherence across the columnar array rather than the loss of pairing within columns." (Sec. III, p. 5)

**Internal evidence.** Field broadening is present in Fig. 4a (0.25–5 T). Flux-flow dissipation broadens resistive transitions in type-II films generally, granular or not, so the broadening does not distinguish the proposed picture. No comparison with a non-granular film is made, and no broadening analysis (e.g. thermally activated flux flow) is given (P-7). The sentence also conflicts with E-04 (see there).

**Literature.** Not used.

**Alternatives.** Vortex motion in a homogeneous type-II film; inhomogeneous Tc.

**Standard practice.** Analyse the broadening quantitatively and compare films with different column structure.

**Strongest reading.** The broadening does not contradict a granular picture.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Sec. III p. 5
- **Would settle it:** transition width against field for films of different column width

### E-06: Disorder is the primary control parameter

**Claim (verbatim).** "In both cases, disorder emerges as the primary control parameter governing the crossover from metallic to localized transport in these films." (Sec. III, p. 5)

**Internal evidence.** "Disorder" is not measured separately. The paper uses R□ (and T0, which is derived from the same R(T) curves) as the measure of disorder. Composition (N/Zr, oxygen) and phase are not measured. Raising N2 flow changes nitrogen content, and raising growth temperature changes both microstructure and composition. The XRD (111) shift in the most resistive film (≈ 0.3 % in d) is also consistent with a composition change (B-group). There is no "localized" regime (C-04) (P-6, P-12, P-27).

**Literature.** With increasing N2 fraction, reactive-sputtered ZrNx changes "from a nearly stoichiometric ZrN … to mixed phases composited of ZrN and α-ZrNx" [C-010]. In TiNx, "the main electron scattering sites are the grain boundaries and the Ti vacancies for stoichiometric (x=1) and overstoichiometric (x∼1.1) films, respectively" [C-011]. So stoichiometry and phase are well-documented alternatives to "disorder" in nitride films. Resistivities here are about 1–26 mΩ cm, 90–2200 times epitaxial ZrN (12 µΩ cm) [C-013], which is also consistent with a second phase or oxygen.

**Alternatives.** Nitrogen excess, a second (insulating) phase, oxygen incorporation, porosity at boundaries.

**Standard practice.** Measure composition (XPS, RBS or EDS) and oxygen, and phase-resolved XRD (P-27).

**Strongest reading.** Growth conditions that raise R□ also strengthen a low-temperature upturn. What in the film changes is not determined.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2, 6; C-010; C-011; C-013
- **Would settle it:** composition and oxygen content for films across the R□ range

### E-07: T0 scaling confirms disorder-driven localization

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state." (Conclusion, p. 6; title "Disorder-driven transport")

**Internal evidence.**
- The scaling exists (C-09). It cannot confirm localization, for two reasons.
- First, T0 and R□ come from the same R(T) curves. Any film with a higher resistance and a stronger upturn gives both larger values, whatever the mechanism.
- Second, the T0 values lie about 2.5–7.5 orders of magnitude below what Mott hopping requires at these temperatures (C-04).
- "Disorder" is not measured independently of R□ (E-06, A-06).
- The most resistive non-superconducting film (6 sccm, Fig. 1) saturates below about 0.1 K instead of diverging, which argues against an insulating, localized ground state (P-14).

**Literature.** The Mott criterion "Rhop,Mott / ξ > 1" [C-001] fails here at every film and temperature (R_hop/ξ ≤ 0.23). A weak low-temperature upturn of the form σ = a + b ln T occurs in metallic granular films [C-002].

**Alternatives.** Quantum corrections to conductivity in a disordered or granular metal [C-002]; changes in composition or phase (E-06).

**Standard practice.** As for C-04: the Mott criterion, the reduced activation energy, magnetoresistance and R(T → 0) (P-23, P-24).

**Strongest reading.** Films with higher R□ show stronger, but still weak, resistance upturns between 5 and 50 K. Whether these arise from localization is not determined, and the fitted parameters argue against hopping.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04, A-06
- **Basis:** paper: Fig. 1; Fig. 7; Sec. III p. 5; C-001; C-002
- **Would settle it:** the measurements listed under C-04, plus composition (E-06)

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06 (F-04); E-07 (F-03); E-01 (E-02, E-04)
- Registry changes made in this phase: none
