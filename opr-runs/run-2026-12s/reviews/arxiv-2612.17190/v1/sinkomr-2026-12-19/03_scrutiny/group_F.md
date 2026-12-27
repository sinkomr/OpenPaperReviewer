# Group F: Suppression of Tc and the lattice

### F-01: Neither fluctuations nor homogeneous disorder account for the Tc reduction

**Check.** Fluctuations: E-01, E-02 (Tc shifts of order 1 mK). Disorder: δTc/Tc ≈ (r/6) ln³[ħ/(kBTcτ)] with r = e²R□/(2π²ħ). Recomputed r = 1.2×10⁻⁴ for R□ = 10 Ω; with τ = 10⁻¹⁵ s, ln³ ≈ 549 (Phase 7: ln = 8.19) and δTc/Tc ≈ 1.1% as stated; if only the V layer carried the current (R_V up to 2.8 R□) the estimate would be up to 3%. The formula is the one printed in S8 of the paper; its source [18] (C-017) was not read beyond its bibliographic record, so the formula is not checked against the source. "Homogeneous disorder" is here the Coulomb-repulsion term; disorder that changes the phonon spectrum or adds interstitial impurities is part of what the paper calls changes of the V layer itself, which it does not exclude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two named mechanisms are far too small, recomputed; other disorder effects remain among the "remaining possible causes".

### F-02: Eq. (7) values

**Check.** ln(1.13 × 380/5.4) = 4.376. 122 Å: η = 1: 0.96 × (48/122) × 4.376 = 1.653 → Tc = 5.4 e^−1.653 = 1.03 K; 90 Å: 0.96 × (47/90) × 4.376 = 2.194 → 0.60 K. Inverting for the measured Tc: ln(5.4/3.189) = 0.527 → η = 0.319; ln(5.4/2.125) = 0.933 → η = 0.425. All as stated (1.0, 0.6 K; 0.32, 0.43). The form of Eq. (7) follows from a derivation of the Cooper limit with an averaged coupling (see C-005 note). The inputs θ_D = 380 K and N_Pd/N_V = 0.96 come from the textbook [6], which could not be opened; the high-purity V specimen of [50] (C-008) has θ_D = 382 ± 10 K and γ = 9.82 mJ/mol K² (6% above the value used). Tc0 = 5.4 K matches [50].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Every number of the quoted passage recomputes from Eq. (7).

### F-03: The Pd proximity effect would account for the thicker film's Tc

**Claim (verbatim).** "If the uncapped V had the bulk Tc, the proximity effect of the Pd cap would account for the Tc of the thicker film." (Abstract)

**Internal evidence.** F-02: with η = 0.32 the 122 Å Tc is reproduced. η is fitted to this one point, so reproducing it is not a test. The paper gives reasons for η < 1: d_V/ξS = 0.86 (recomputed 12.2/14.3 = 0.85), so the Cooper limit (both layers ≪ coherence length) is not met, and an interface resistance (qualitative, C-004 abstract). It does not compute η from independent parameters (interface transparency, the Pd coherence length), and Pd, a strongly exchange-enhanced metal, is treated as an ordinary normal metal with its specific-heat DOS. The condition "if the uncapped V had the bulk Tc" is the assumption; the paper states that the η values "depend on the assumed Tc0 of uncapped V" (Sec. IV) and does not measure Tc0. The conclusions (Sec. V, p. 8), not the abstract, say "with about one third of the Cooper-limit coupling", which discloses the parameter; the abstract states only the conditional.

**Literature.** [15] (C-005), [17] (C-004): the theory supports an η below 1 qualitatively (abstract level).

**Alternatives.** A lower Tc0 (strain, defects, hydrogen) with η nearer 1; any combination of the two fits the single data point (F-10).

**Standard practice.** Fix η from an independent measurement (an uncapped film, or the same V thickness with a different cap) (P-27).

**Strongest reading.** If Tc0 were 5.4 K, a coupling factor of 0.32 (one third of the Cooper limit) would reproduce the 122 Å Tc; the value of η is a fit and is not independently justified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** As a conditional with the fitted η disclosed, it holds; it is a consistency statement, not a test.

### F-04: Additional suppression of Tc in the 90 Å film

**Claim (verbatim).** "The thinner film has an additional suppression of Tc, together with an out-of-plane expansion of its V lattice beyond the elastic prediction." (Abstract)

**Internal evidence.** With η = 0.32 and the Table I thicknesses, Eq. (7) gives 2.68 K for the 90 Å film (measured 2.125 K, 0.55 K lower) and 2.16 K for the 75 Å film (measured < 1.9 K); the inverse-thickness law gives 2.4 K (0.3 K above measured) (S8). So two films, 90 and 75 Å, fall below a thickness-independent-η extrapolation; the 49 and 58 Å films are consistent with either reading. The size is model-dependent (0.3–0.6 K), as the paper says. The uncertainties of d_V (±1 Å: ±1.1%) and d_Pd (±1 Å: ±2%) change the 90 Å prediction by under 0.1 K. The expansion is A-03. The 'additional' baseline is a constant η, which is not what the paper expects: Sec. IV says "A coupling that increases with decreasing dV is expected as dV/ξS decreases toward the Cooper limit". With η = 0.43 for the 90 Å film, the 75, 58 and 49 Å films are all predicted below 1.9 K, as observed. The statement as written is relative to the fit to the 122 Å film.

**Literature.** C-004, C-005 (abstract level).

**Alternatives.** A thickness-dependent proximity coupling (ordinary Cooper-limit physics) or a lower Tc0 of the V layer (strain, defects, hydrogen). The paper presents both (F-10).

**Standard practice.** More than two superconducting thicknesses, and Tc measured below 1.9 K (the paper says so).

**Strongest reading.** Against a thickness-independent coupling fitted to the 122 Å film, the 90 Å film and the non-superconducting 75 Å film have lower Tc by 0.3–0.6 K, and the 90 Å film's c exceeds the elastic prediction; cause not established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two films fall below the constant-η extrapolation, by a model-dependent 0.3–0.6 K; the baseline is stated.

### F-05: The lattice-volume change is an order of magnitude too small

**Claim (verbatim).** "From the pressure dependence of Tc in bulk V [10], we estimate a change of about 0.1 K for this volume change [29], an order of magnitude less than required." (Sec. IV, p. 7)

**Check.** ΔV/V = 0.6% (recomputed in Phase 7: −0.89% for c = 3.099 Å versus −1.49% for c = 3.080 Å, difference 0.60%); with B = 157 GPa [51] P ≈ 0.94 GPa; with dTc/dP = 0.1 K/GPa (C-007: average over 0–120 GPa), ΔTc ≈ 0.09 K. The "required" change is the 1.0 K lower Tc0 (5.4 → 4.4 K) given η = 0.32, so the ratio is about 10. The estimate rests on an average coefficient over a 120 GPa range for a ~1 GPa change, on a hydrostatic response, and on coherent films with an unmeasured in-plane parameter (all stated in Sec. IV). Biaxial strain could give a larger effect; the paper says so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The low-pressure and uniaxial/biaxial strain dependence of Tc for V, or Tc of coherent films of equal thickness on different substrates.
- **Basis:** paper: Sec. IV, S8; C-007
- **Summary:** Numbers recompute; the exclusion of a lattice contribution is for the hydrostatic average only, as the text states.

### F-06: RRR decreases monotonically with the excess expansion

**Check.** Table I, excess c − 3.078 Å and RRR: 0.002 → 5.8; 0.011 → 4.6; 0.021 → 3.2; 0.059 → 2.3; 0.124 → 2.0. Monotonic in all five (ranks are perfectly anticorrelated; a rank test with five points gives p = 2/120 = 0.017 two-sided). The ordering by thickness is not monotonic (RRR: 49 Å 2.3, 58 Å 4.6, 75 Å 2.0, 90 Å 3.2, 122 Å 5.8), which the paper notes. Five films, one each; the RRR is that of the bilayer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ordering is exact in Table I; it is five data points, and the paper makes no causal claim from it alone.

### F-07: No hydrogen by NRA in a 73 Å film

**Claim (verbatim).** "Hydrogen dissolved in V would produce both, because it expands the lattice and scatters electrons, but no hydrogen was found by nuclear reaction analysis in a 73 Å film of this series [1]." (Sec. IV, p. 7)

**Internal evidence.** Asserted from Ref. [1], which was not reached (C-018). The film is called 73 Å, but Table I has no 73 Å film (the closest is 75(1) Å, which is a film that does not superconduct above 1.9 K and is not one of the two measured). The detection limit is not given and the two measured films are not said to have been analysed. As an argument, the sentence suggests hydrogen is not the cause of the excess expansion in the 90 Å film; for that film it is untested.

**Alternatives.** Hydrogen uptake (V absorbs it readily and the Pd cap catalyses its dissociation) differing from film to film; oxygen or nitrogen interstitials, which also expand the lattice and scatter electrons.

**Strongest reading.** One film of the series, not one of the two measured, is reported in the thesis to contain no detectable hydrogen; the statement cannot be checked here and does not cover the measured films.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** NRA (with detection limit) on the two measured films.
- **Basis:** C-018; paper: Sec. IV, p. 7 (73 Å not in Table I)
- **Summary:** The evidence is in an inaccessible thesis, for a film not in Table I.

### F-08: The higher R□ of the 90 Å film comes mostly from its V layer

**Check.** R□(90)/R□(122) = 3.22 = ρ ratio × thickness ratio (122/90 = 1.356) → ρ ratio = 2.37 with no Pd correction, i.e. ln 2.37/ln 3.22 = 74% of the increase is resistivity (paper: 2.4). With maximum parallel conduction (R_Pd = 15.7 Ω) R_V is 2.75 R□ and 1.25 R□ and the ratio is 5.4. The Pd bound comes from the 49 Å bilayer and is applied to the other caps (47–48 Å), as the paper says. If the Pd resistivity of the caps differed from film to film by tens of percent the bound would change modestly; the statement is "mostly", so the conclusion holds. Geometric factors enter the ratio through the different F values (2.385, 2.194), tested by the diagonal rows (ratio 2.1–2.9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The V-resistivity ratio of 2.4–5.4 (2.1–2.9 diagonal) recomputes and exceeds the thickness ratio 1.36.

### F-09: No sign of a stronger coupling to Pd in the effective density of states

**Check.** d* = N□/N_V = 1/(R□ e² D N_V): recomputed 2.35×10⁴⁰ J⁻¹m⁻² → 13.3 nm and 1.12×10⁴⁰ → 6.3 nm, as stated (0.70 d_V for the 90 Å film; 1.00 d_V with the diagonal row; 13.3 = 1.09 d_V and 16.2 = 1.33 d_V for the 122 Å film). Pd participation would raise d* toward d_V + d_Pd (13.7 nm for the 90 Å film). The measured d* is below that for both rows, so no extra weight appears. The result is an absence statement with a 30% geometric uncertainty comparable to the effect sought, and the paper notes this and that the quantity belongs to the bilayer. d* for the 90 Å film is below d_V, which the single-layer dirty-limit relation does not explain (Q-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** d* values recompute; the sensitivity (30%) and the bilayer caveat are stated by the paper.

### F-10: Stronger coupling and lower Tc0 fit equally well

**Check.** True of the data: with free η(d_V) or free Tc0 the two superconducting films and three upper limits are fit equally (S8; F-04 recomputations). The sentence is a statement of underdetermination.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two superconducting films and three upper limits do not separate two free parameters.

### F-11: Tc of thinner layers falls faster than the cap's proximity effect alone predicts

**Claim (verbatim).** "...the Tc of thinner V layers decreases faster than predicted for the proximity effect of the cap alone." (Sec. V, p. 8)

**Internal evidence.** The "prediction" is Eq. (7) with a thickness-independent η fitted to the 122 Å film (Sec. IV). The paper states in the same section that a coupling that rises as d_V falls is expected and can account for the extra suppression (F-10), and that is itself the proximity effect of the cap. As written, "the proximity effect of the cap alone" is therefore not excluded as the cause. What stands is the narrower statement in F-04: faster than a constant-coupling extrapolation, which the paper itself words in Sec. IV, p. 7: "The measured Tc thus decreases faster with thickness than predicted for a constant coupling with the bulk Tc0." The Conclusions sentence is a short form of that statement; it stays Partially Supported (Minor) because the short form drops "constant coupling". The sentence is a conclusion about "thinner V layers" in general, based on two films.

**Strongest reading.** Tc of the 90 and 75 Å films falls faster than a constant-coupling proximity model predicts; whether a thickness-dependent proximity coupling suffices is not decided.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** An independent determination of η(d_V), or Tc of films with different caps on the same V.
- **Basis:** paper: Sec. IV ("A coupling that increases with decreasing dV is expected"), Sec. V (F-10)
- **Summary:** The conclusion's wording ("cap alone") conflicts with the paper's own statement of what is not decided.

### F-12: Tc of the 122 Å film is more than twice that of aluminium

**Check.** 3.189/1.2 K = 2.7 for bulk Al (1.2 K, a standard value recalled by the reviewer, not cited by the paper and not opened in this run; a search for an abstract stating it found none). Holds for any Al Tc below 1.59 K. Phase 7 lowered the confidence from High to Medium because the aluminium value rests on recollection, not on a source opened in this run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 3.19 K is 2.7 times the 1.2 K of bulk aluminium (a recalled standard value).

## Group F summary

- Verdicts: 9 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-04 (F-10, F-11)
- Registry changes made in this phase: none
