# Group C: Unnormalized κσ and the Cu/Ta comparison

### C-01: Cu has the highest κσ

**Check.** Fig. 3a: Cu κσ is ≈2.0e9-1.6e10 from 27 to 118 nm; every other metal is ≤6e8 (Co) at ≥25 nm. The margin (≥4 times at the thinnest Cu point, 27 nm annealed; ≈13 times as-deposited) exceeds the ±45-50% κ uncertainty at 25 nm. The lowest Cu thickness is 27 nm, so "approximately 20 nm" is a small extrapolation. The cause given (high σ and κ) is the definition of the product.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows Cu's κσ 4-25 times above all other metals at ≥27 nm.

### C-02: Cu degrades with thickness and annealing

**Claim (verbatim).** "Cu exhibits the most pronounced reduction in transport performance with decreasing thickness, and annealing further degrades its performance because of defect formation [4]." (p. 3)

**Internal evidence.** Fig. 3a: Cu κσ falls from ≈1.5e10 (110 nm) to ≈5.7e9 (27 nm as-deposited, factor 2.6) and ≈2.0e9 (27 nm annealed, factor 7.5). Fig. 2b: 0.38 and 0.12 against 1.00 at the thickest film. These are the largest falls in the set (others ≥0.71) and far exceed the error bars of [C-001]. The data are those of [C-001], so no new measurement supports this claim.

**Literature.** [C-001] reports lower κ∥ in thinner and in annealed films and attributes the annealing loss to Ta diffusing along Cu grain boundaries and forming TaOx complexes ("defect formation"): the annealing loss is a liner-related effect which the separate series-resistance treatment of Ta (C-03) does not contain. Thickness dependence also reflects grain size in [C-001].

**Alternatives.** The thickness effect combines boundary and grain-boundary scattering; the paper uses one thickness-only model.

**Standard practice.** Done by the earlier study with uncertainties.

**Strongest reading.** Cu κσ falls by a factor 2.6 (as-deposited) to 7.5 (annealed) between ≈110 and 27 nm; annealing makes it worse via grain-boundary Ta oxide.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 2b, 3a; C-001
- **Summary:** Fig. 3a and the Cu study [4] show the large fall of κσ with thickness and annealing.

### C-03: Effect of the Ta liner on Cu

**Claim (verbatim).** "Owing to the relatively low electrical and thermal conductivity of Ta, its inclusion substantially degrades the effective transport performance of Cu, particularly at reduced dimensions where the liner occupies an increasingly large fraction of the interconnect cross section." (p. 3)

**Internal evidence.** SI Eqs S10-S14 combine the Cu and Ta layers "in series" for both electrical and thermal transport but give no L or A_i, nor how κeff and σeff are formed from the series resistances. Fig. 3b (read, factor 1.1) gives κσ/κeffσeff = 5.7e9/1.1e9 ≈ 5.2 (27 nm as-deposited) and 1.5e10/5.5e9 ≈ 2.7 (110 nm). I tried two conventions (calculation; σCu from κσ via WF as [C-001] supports for Cu, 27 nm: σCu ≈ 2.8e7 S/m, κCu ≈ 200 W/m·K; 110 nm: 4.5e7, 330; Ta as in SI Eq. S12): (a) conductors in series through the thickness, κeff = (d_Cu + d_Ta)/(d_Cu/κ_Cu + d_Ta/κ_Ta) and the same for σ: κσ falls by ≈73 at 27 nm and ≈18 at 110 nm; (b) in parallel (current along the line, liner and Cu share the cross-section): by ≈1.23 and ≈1.05. Neither gives 5.2 or 2.7; nor do the two mixed readings (κ in series with σ in parallel, and the reverse), which give ≈9.4 and ≈4.4 at 27 and 110 nm (Phase 7 recomputation). A factor 2.7 at 110 nm cannot come from a 3 nm layer removing 3% of the cross-section. The text's phrase "fraction of the interconnect cross section" describes the parallel geometry, and the quantity measured (in-plane κ, and four-point σ) is in the parallel geometry. With a parallel combination the loss is of order d_Ta/(d_Cu + d_Ta) in each of κ and σ: ≈10% each at 27 nm, ≈20% in κσ. The Cu data were measured on a Ta layer [C-001] and exclude its conductance, so the "measured" Fig. 3a already holds the liner's microstructural effect. The Ta inputs are not independently described (C-05).

**Literature.** [C-001] (Cu on Ta, annealing-induced TaOx). [C-002] notes that liners consume conductor volume.

**Alternatives.** A different geometry (liners on three sides, line aspect ratio) could give a larger loss; none is specified. Defence pass: the authors can answer that Eqs S10-S14 describe current flowing through the liner in series, as at a via; that is the first convention above and gives ≈73 and ≈18, not 5.2 and 2.7. Severity kept: the direction of the headline claim stands, its magnitude is not reproducible.

**Standard practice.** A stack model states geometry, inputs and averaging and is reproducible (P-28, P-9).

**Strongest reading.** A 3 nm Ta liner reduces the effective κσ of Cu, by at least ≈20% at 27 nm and ≈6% at 110 nm from lost cross-section alone; the paper's factor 5.2 and 2.7 cannot be reproduced and its basis is not given.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Eqs S10-S14, Fig. 3a, Fig. 3b, p. 3; C-001
- **Would settle it:** the length, area and averaging used in Eqs S10-S14 and a parallel-geometry calculation for the same inputs.
- **Summary:** The direction is right, but the factors 2.7-5.2 in Fig. 3b follow neither a series nor a parallel stack from the stated inputs.

### C-04: Cu advantage "eliminated"

**Claim (verbatim).** "The impact of a 3 nm Ta adhesion layer is considered for Cu, leading to a reduction in its effective κσ and eliminating its performance advantage at lower thicknesses." (Fig. 3 caption, p. 4)

**Internal evidence.** Fig. 3b (read, factor 1.1): at 27 nm as-deposited Cu with Ta ≈1.1e9; Co ≈4.3e8, Ru ≈2.6e8 (30 nm), Mo ≈2.9e8, Ir ≈2.2e8, W ≈2.7e8. Cu stays 2.5 times above the best alternative. At 27 nm annealed Cu ≈3.6e8, comparable to Mo and below Co. At 43 nm both Cu films (1.6e9, 1.9e9) are above all others, and nothing is shown below 27 nm. So the claim holds for annealed 27 nm Cu only, and rests on the unvalidated magnitude of C-03. Defence pass: the word "eliminating" appears only in this caption; the abstract (p. 1) says "substantially reduced" and p. 3 says the liner "substantially degrades" Cu, and Fig. 3b itself shows what remains. A caption correction leaves every stated conclusion as written (the consequence for E-04 is judged there), so the severity is Minor (rubric test for Minor).

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Captions should match the plotted data (P-18).

**Strongest reading.** With the stated liner treatment the Cu advantage is lost only for annealed 27 nm Cu; as-deposited Cu with Ta remains the highest at all measured thicknesses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 3b
- **Would settle it:** κσ of Cu and the alternatives at 10-20 nm with uncertainties.
- **Summary:** Fig. 3b shows as-deposited Cu with Ta still 2.5 times above Co at 27 nm; only annealed Cu loses the lead.

### C-05: Ta input values

**Check.** The SI gives ρ_Ta = 2.69e-6 Ω·m "corresponding to" σ_Ta = 3.69e5 S/m: 1/2.69e-6 = 3.72e5 (calculation). κ_Ta = L0 σ T with 3.69e5 S/m gives 2.68, with 3.72e5 gives 2.70, not the stated 2.66 W/m·K (L0 = 2.44e-8, T = 298 K). The differences are ≈1% and affect nothing. More relevant: "measured electrical resistivity" is not described (which film, thickness 3 nm or thicker, phase), although a 3 nm Ta layer's resistivity is the dominant input to the series calculation (C-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The Ta values are used without a description of the measurement, and σ and κ are about 1% inconsistent with each other.

### C-06: Ir and W lowest

**Claim (verbatim).** "In contrast, W and Ir show lower κσ values over the investigated thickness range, with Ir exhibiting the lowest transport performance owing to its relatively low electrical conductivity." (p. 3)

**Internal evidence.** Fig. 3c (linear): Ir ≈2.3-2.7e8, W ≈2.2-3.0e8 (20-30 nm only), Ru as-deposited ≈2.7-3.6e8, Mo ≈3.0-3.6e8. At each thickness Ir is lowest or tied, but the spread among Ir, W, Ru as-deposited and Mo is a factor 1.2-1.6, inside the ±45% (25 nm) to ±15-20% (100 nm) κ uncertainty (Fig. S5), so the order is not resolved. The Ir film has a σ equivalent of κ_e = 35 W/m·K at 100 nm (Fig. S5), i.e. ρ ≈ 21 µΩ·cm; bulk Ir is about 5 µΩ·cm (handbook value, recalled), so the low σ belongs to these films, not to Ir. No W film thicker than 30 nm exists.

**Literature.** [C-013] reports 96-122 W/m·K in-plane for epitaxial Ir films of 25-133 nm against 49-61 W/m·K here.

**Alternatives.** Film quality (oxidation, grain size).

**Standard practice.** P-21, P-23.

**Strongest reading.** Ir has the lowest central κσ of the six at ≥25 nm in these films; W, Ru as-deposited, Mo are within uncertainty of it; its low σ is a property of these films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 3a, 3c, S5; C-013
- **Summary:** Ir has the lowest central value but not resolved from W, Mo, Ru as-deposited, and its low σ is film-specific.

### C-07: Effect of annealing on Cu

**Claim (verbatim).** "annealing produces only minor changes in the normalized performance of Cu and Ru" (p. 3)

**Internal evidence.** Fig. 2b: Cu annealed vs as-deposited 0.12 vs 0.38 (27 nm), 0.48 vs 0.43 (43 nm), 0.65 vs 0.82 (57 nm), 0.92 vs 1.00 (110 nm): at 27 nm a factor 3. Fig. 3a gives 2.0e9 against 5.7e9 at 27 nm. The same paragraph earlier says annealing "further degrades its performance" for Cu. Ru as-deposited and annealed overlap in Fig. 2b (true for Ru).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 3a, p. 3
- **Summary:** For Cu the normalized value falls by a factor 3 on annealing at 27 nm, not "minor"; true for Ru.

### C-08: Annealing improves Ru

**Check.** Fig. 3a, 3c: annealed Ru κσ ≈3.8e8 (30 nm), 4.5e8 (50 nm), 5.4e8 (100 nm) against 2.6e8, 3.0e8, 3.5e8 as-deposited, a gain of ≈1.5. The microstructural origin is from the earlier study [C-005] (STEM: larger grains after annealing; longer electron relaxation time), not shown in this paper; "as discussed below" points to a discussion that does not exist.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ≈1.5-fold gain in Fig. 3 is shown; the grain-size origin is in [15], not here, and "discussed below" is dangling.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
