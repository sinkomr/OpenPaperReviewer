# Group C: Electrical conductivity and power factor

Fig. 4 values (10³ S/m, ±1) at 300 to 600 K in 50 K steps: 82 nm 33, 30, 26, 22, 20, 17.5, 15; 199 nm 31, 29, 25, 22, 18, 13, 11; 616 nm 34, 30, 24, 21.5, 20, 18, 12; 813 nm 35, 31, 25, 22, 21, 17.5, 13; comparison curve 69 at 300 K falling to 17 at 600 K. Fig. 5 values (μW cm⁻¹ K⁻², ±0.4): 82 nm 23.3, 21.9, 19.7, 17.2, 16.1, 14.3, 13.8; 199 nm 29.6, 28.4, 27.6, 26.0, 23.5, 16.4, 15.3; 616 nm 34.6, 32.7, 27.7, 26.5, 29.4, 27.7, 19.8; 813 nm 34.5, 32.5, 29.9, 28.2, 29.8, 25.5, 21.0; comparison curve, interpolated to the same temperatures, about 31, 27.5, 25.5, 23.5, 21, 19, 16.

### C-01: Film conductivity below the bulk curve

**Check.** In Fig. 4 every film point lies below the comparison curve: by a factor of 2 at 300 K (31-35 against 69) and narrowly at 600 K (11-15 against 17). The comparison material is the hole-doped crystal of [32] (B-02), which the ordering does not depend on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Every film point in Fig. 4 lies below the comparison curve, by a factor of 2 at 300 K and narrowly at 600 K.

### C-02: Lower conductivity caused by far lower mobility

**Claim (verbatim).** "The confined grain size and high density of lattice defects in the films cause strong carrier scattering. This results in carrier mobility that is far lower than that of the bulk material, thereby significantly reducing electrical conductivity[30]." (Sec. 3, pp. 8-9; Eq. (5))

**Internal evidence.** Mobility was not measured. Eq. (5), σ = neμ, has two factors, and the paper gives no carrier concentration for the films or the reference. The reference is a hole-doped crystal [C-001], so a lower carrier concentration in the films is the first thing to consider: their higher Seebeck coefficient points that way (B-02).

**Rough check.** For a non-degenerate single band, σ·exp(S/(k_B/e)) is proportional to mobility times the density-of-states factor, with k_B/e = 86.2 μV/K. At 300 K this product is 3.2×10⁴ × exp(310/86.2) = 1.2×10⁶ for a typical film and 6.9×10⁴ × exp(211/86.2) = 8.0×10⁵ for the reference, a ratio of 1.5; for the individual films the ratio is 0.9 (82 nm) to 1.7 (616 nm). On this estimate the films' mobility is comparable to the crystal's, not far lower. The estimate assumes the same band and scattering in both; it is an indication, not a measurement.

**Literature.** [30] concerns Se-doped SnS nanostructures by its record title; not opened.

**Alternatives.** Lower carrier concentration in the films; nothing in the paper excludes it (P-8).

**Standard practice.** Hall measurements separate n from μ (P-29; judgement, no benchmark source opened). The claim needs them.

**Strongest reading.** The films conduct less than the doped crystal; whether through fewer carriers or lower mobility is not determined, and the S-σ pairs suggest fewer carriers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, pp. 8-9 (no mobility or carrier data); Figs. 3-4; C-001
- **Would settle it:** Hall mobility and carrier concentration of the films.
- **Summary:** Mobility was not measured; the films' S and σ taken together suggest lower carrier concentration than the hole-doped reference, not far lower mobility.

### C-03: Conductivity falls with temperature

**Check.** All four film curves and the comparison curve in Fig. 4 fall monotonically from 300 to 600 K (within reading uncertainty). "Metal-like" describes the sign of the slope. The reference attached, [45], is a computational screening study of "cold metals" by its abstract [C-008] and is cited with article number 47 where the record has 78; the observation does not depend on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows σ falling monotonically with temperature for all films and the comparison curve.

### C-04: The fall is caused by phonon scattering of carriers

**Claim (verbatim).** "This occurs because increased temperature intensifies lattice vibrations and enhances phonon scattering. Phonons interact with carriers (electrons or holes) in the material, reducing the mean free path and lowering mobility[46-48]." (Sec. 3, p. 9)

**Internal evidence.** The temperature dependence fits: between 300 and 600 K σ falls by factors of 2.2 (82 nm), 2.8 (199 nm), 2.9 (616 nm) and 2.7 (813 nm), that is as T^-1.1 to T^-1.5, against T^-1.5 for acoustic-phonon-limited mobility at constant carrier concentration. Mobility and carrier concentration were not measured separately, so a falling carrier concentration is not excluded.

**Literature.** [46]-[48] concern Bi2Te3 alloys, Pb-doped SnS and first-principles SnS by their record titles; not opened.

**Alternatives.** Loss of carriers on heating (for example defect compensation or sulfur loss during the run); no heating-and-cooling repeat is reported that would exclude it (P-20).

**Internal tension.** This explanation, which the data fit, sits uneasily with the grain-boundary-barrier picture used for the Seebeck coefficient (B-03, B-08): transport limited by barriers rises with temperature.

**Standard practice.** Temperature-dependent Hall data (P-29).

**Strongest reading.** The power-law fall of σ is consistent with phonon-limited mobility at roughly constant carrier concentration; mobility itself was not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Hall mobility against temperature, with a cooling run.
- **Summary:** σ falls as T^-1.1 to T^-1.5, consistent with phonon-limited mobility, but mobility and carrier concentration were not measured separately.

### C-05: Conductivity values for the 616 and 199 nm films

**Check.** Fig. 4 reads 34 ± 1 and 12 ± 1 (×10³ S/m) for the 616 nm film at 300 and 600 K, and 11 ± 1 for the 199 nm film at 600 K, the lowest film point. These agree with the 34.2, 11.8 and 10.9 quoted. No measurement uncertainty is given (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted conductivities agree with Fig. 4 within reading uncertainty.

### C-06: Power-factor values

**Check.** Fig. 5 reads 13.8 and 15.3 for the 82 and 199 nm films at 600 K and 29.8 for the 813 nm film at 500 K. Recomputing from Figs. 3 and 4 (P-17): 813 nm at 500 K, (377 μV/K)² × 21×10³ S/m = 29.8 μW cm⁻¹ K⁻²; 616 nm at 600 K, (406)² × 11.8×10³ = 19.5 against 19.8 plotted; 616 nm at 300 K, (318)² × 34.2×10³ = 34.6. The plotted power factors follow from the plotted S and σ. The film is called "800 nm" in this sentence and 813 nm elsewhere (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted PF values match Fig. 5 and are reproduced from the plotted S and σ.

### C-07: Power factor of three films above bulk

**Claim (verbatim).** "the PF values of the 199 nm, 616 nm, and 813 nm SnS films are generally higher than those of the bulk material in the 300—600 K range." (Sec. 3, p. 10; Fig. 5)

**Internal evidence.** Ratios to the comparison curve at the seven temperatures: 616 nm 1.12, 1.19, 1.09, 1.13, 1.40, 1.46, 1.24; 813 nm 1.11, 1.18, 1.17, 1.20, 1.42, 1.34, 1.31; 199 nm 0.95, 1.03, 1.08, 1.11, 1.12, 0.86, 0.96. The two thick films are above the curve throughout. The 199 nm film is below it at 300, 550 and 600 K and above it by 3 to 12 % in between. No uncertainty is given for S, σ or PF (P-3); since PF goes as S², a 5 % uncertainty in S alone is 10 % in PF, which covers every 199 nm difference and the thick films' margins below 450 K.

**Literature.** The comparison curve is the hole-doped SnS crystal of [32], whose abstract gives "~30" μW cm⁻¹ K⁻² at 300 K as the starting point of that work [C-001]. The claim therefore says that undoped sputtered polycrystalline films match or exceed (34.6 at 300 K) the power factor of deliberately doped single crystals. That is far outside what is ordinarily expected of such films, and the paper does not remark on it (P-15).

**Alternatives.** For a result this unusual the ordinary explanations need excluding and are not: conduction through or along the substrate (not identified; P-30); the thickness or geometry factor used to convert resistance to conductivity; a phase or composition other than stoichiometric SnS (A-04); single unrepeated runs (P-20).

**Standard practice.** Uncertainties on S and σ, repeat samples, substrate blank, Hall data (P-12, P-21, P-29, P-30).

**Strongest reading.** The plotted power factors of the 616 and 813 nm films lie 9 to 46 % above the comparison curve; the 199 nm film is level with it. Whether these differences exceed the measurement uncertainty, and whether the films' conductivities are intrinsic, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 2 (substrate and uncertainties not given); C-001
- **Would settle it:** S and σ with uncertainties on repeat samples, a bare-substrate measurement, and Hall data.
- **Summary:** The 616 and 813 nm films plot 9-46 % above the comparison curve; the 199 nm film is below it at three of seven temperatures; no uncertainties, and the result is exceptional for undoped films.

### C-08: Seebeck gain from low-dimensionalization outweighs conductivity loss

**Claim (verbatim).** "This indicates that the significant increase in the Seebeck coefficient achieved through low-dimensionalization successfully compensates for, or even exceeds, the loss in electrical conductivity caused by grain boundary scattering." (Sec. 3, p. 10)

**Internal evidence.** As arithmetic, a higher S and lower σ than the reference do combine to a higher PF for the two thick films (C-07). The two causal attributions are not shown. That the Seebeck difference comes "through low-dimensionalization" rests on B-03 and B-04, which are unsupported, and that the conductivity difference comes from grain-boundary scattering rests on C-02, also unsupported. Within the series the trend is the reverse of the claim: the thinnest film has the lowest Seebeck coefficient and the lowest power factor at every temperature (23.3 against 34.5 at 300 K), and the film closest to bulk-like is the best.

**Literature.** [49], [50] concern half-Heusler alloys by their record titles; not opened. The reference curve is a hole-doped crystal [C-001].

**Alternatives.** A lower carrier concentration than the doped reference raises S and lowers σ together and moves PF along the ordinary carrier-concentration curve; nothing excludes this (P-8).

**Standard practice.** A like-for-like reference and carrier data (P-6, P-29).

**Strongest reading.** The thick films have a higher S and lower σ than the doped reference crystal, with a higher product S²σ. The causes are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, B-04
- **Basis:** paper: Figs. 3-5 (thinnest film has lowest S and PF); C-001
- **Would settle it:** S, σ and Hall data for the films and an undoped bulk reference at matched carrier concentration.
- **Summary:** Neither attribution is shown, and within the series the thinnest film has the lowest S and PF, the reverse of a gain from low-dimensionalization.

### C-09: Non-monotonic power factor from competition of S and σ

**Claim (verbatim).** "The non-monotonic evolution of the PF with temperature, characterized by an initial decrease, followed by a recovery, and then a further decline, essentially results from the temperature-dependent competition between the Seebeck coefficient and electrical conductivity." (Sec. 3, pp. 9-10; Fig. 5)

**Internal evidence.** PF = S²σ, so its temperature dependence is by definition the product of a rising S² and a falling σ; that part is arithmetic and holds. The pattern described applies to two of the four films: the 616 nm film recovers from 26.5 to 29.4 (+11 %) and the 813 nm film from 28.2 to 29.8 (+6 %) at 500 K; the 82 and 199 nm films fall monotonically. The recovery is one temperature point per film, of a size that an S uncertainty of 3 to 5 % would cover, and no uncertainties are given (P-3, P-21). It traces to a step in S at 500 K for the 616 nm film (355 to 383) and a flat σ for the 813 nm film (22 to 21).

**Literature.** None needed.

**Alternatives.** Measurement scatter at one temperature (P-20).

**Standard practice.** Uncertainties, and a repeat run, before a single-point feature is interpreted.

**Strongest reading.** For the two thick films PF has a local maximum at 500 K that follows from the plotted S and σ; whether it exceeds measurement scatter is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-5
- **Would settle it:** repeat measurements with uncertainties around 450-550 K.
- **Summary:** True by definition of PF, but the recovery is one point in two of four films (+6 % and +11 %) with no uncertainties.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08
- Registry changes made in this phase: none
