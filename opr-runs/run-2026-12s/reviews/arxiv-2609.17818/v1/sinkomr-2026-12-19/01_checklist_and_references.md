# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (T1) charge-sensing entropy measurement through a Maxwell relation with electron heating (the paper's headline technique); (T2) interdot tunnel-coupling extraction from the charge-sensor population n_L(ε); (T3) lever-arm and electron-temperature calibration from bias triangles and thermal broadening; (T4) Hubbard-model (Gibbs entropy) calculation. Ad hoc items were written for T1 (five), T2 (one) and T3 (one).

### Core cards (all apply to this empirical paper)

- P-1 [C-AVAILABILITY 1] Are the data behind Figs. 3–5 available, and does the paper say where? Applies: end matter.
- P-2 [C-AVAILABILITY 2] Is the analysis described well enough to rewrite it (tanh fits, subtraction of the neighbouring step, normalisation, integration)? Applies: Supplementary Note 6, Methods.
- P-3 [C-UNCERTAINTY 1] Does each headline quantity (ΔS plateaus and peaks, t_c, T_e, ΔT_e, J) carry an uncertainty? Applies: Figs. 3–5, Fig. 1.
- P-4 [C-UNCERTAINTY 2] Are uncertainties carried into derived quantities (T̄_e from Δθ and α, J from t_c and E_C − E_Cm, α_δ and α_ε from the lever-arm matrix)? Applies: Table S1, p. 7–8.
- P-5 [C-UNCERTAINTY 3] Is the calibration described (lever arms, electron temperature, sensor amplitude and linearity)? Applies: Supplementary Notes 1, 2.
- P-6 [C-CONTROLS 1] Is there a comparison in which the claimed effect should be absent or known (a benchmark with known degeneracy, an unheated trace)? Applies: Fig. 3, Fig. 4(i), Fig. S4.
- P-7 [C-CONTROLS 2] Were theory curves fixed before the comparison, or adjusted to the data (protection against expectation)? Applies: Figs. 4, 5.
- P-8 [C-CONTROLS 3] Is each ordinary alternative to the headline interpretations tested by a measurement (sensor sensitivity mismatch, non-equilibrium population, temperature-dependent background, thermal imbalance)? Applies: pp. 5–10.
- P-9 [C-PROCESSING 1] Is each processing step described (fits, background subtraction, normalisation, averaging, "local minimum" extraction)? Applies: S6, Fig. 5.
- P-10 [C-PROCESSING 2] Are unprocessed data shown next to processed data for the key results? Applies: Figs. 3(b), S5(a), S6(a).
- P-11 [C-PROCESSING 3] Do the features survive reasonable changes in processing (fit window, background form, heating current)? Applies: S6, Fig. 5.
- P-12 [C-EVIDENCE 3] Does each conclusion in the abstract and the Discussion correspond to a result in the body, with the same scope? Applies: abstract, p. 10.
- P-13 [C-EVIDENCE 2] Does more than one independent kind of measurement support each headline claim? Applies: protocol validity, Hubbard-model agreement.
- P-14 [C-EVIDENCE 4] Does any plotted value lie beyond a limit set by theory (an entropy above ln of the number of states)? Applies: Figs. 4, 5, S6.
- P-15 [C-CONSISTENCY 1] Are the same values given everywhere (T̄_e, ΔT_e, t_c, J, number of t_c settings)? Applies: pp. 5–9, Figs., Tables.
- P-16 [C-CONSISTENCY 2] Can the derived numbers be recomputed (J, α_δ, α_ε, ΔT_e, k_B T̄_e)? Applies: Table S1, pp. 7–9.
- P-17 [C-CONSISTENCY 3] Do the figures show what the text says (ln 3, ln 4 plateaus; "approaching ΔS(ε) = k_B ln 4"; broadening)? Applies: Figs. 3–5.
- P-18 [C-CONSISTENCY 4] Where panels are presented as separate measurements, do they show different data (Fig. 4(c) against Fig. 5(a) red; S5 against Fig. 3; S6 against Fig. 5(a))? Applies: Figs. 3–5, S5, S6.
- P-19 [C-STATISTICS 1] Is the number of independent measurements stated (devices, cooldowns, sweeps averaged)? Applies: Methods.
- P-20 [C-STATISTICS 2] Are conclusions based on effect sizes with uncertainties (the size of entropy reductions against scatter)? Applies: pp. 8–10.
- P-21 [C-STATISTICS 3] Are analysis choices disclosed (which traces and ε values are shown, how the minimum is picked, exclusions)? Applies: Fig. 5, S7.
- P-22 [C-STATISTICS 4] Is the scatter of the data what the measurement should give (noise of the points in Fig. 5 against stated noise; no points below the physical lower bound)? Applies: Figs. 3–5.

Dropped: C-EVIDENCE 1 (strength of evidence against size of claim, per tier-3 claim): the registry has no tier-3 claim, so the item has nothing to apply to. Every other core item is kept.

### Ad hoc items

For T1 (charge-sensing entropy through a Maxwell relation). Benchmark sources: Hartman et al., Nat. Phys. 14, 1083 (2018), arXiv:1905.12388; Child et al., Entropy 24, 417 (2022), arXiv:2110.14172; Kealhofer et al., Phys. Rev. Lett. 135, 206303 (2025), arXiv:2508.09481.

- P-23 [ad hoc, T1] Is the temperature step small enough for the finite difference ΔN/ΔT to estimate ∂N/∂T (earlier work used δT of about 20–50 mK around T of 100–600 mK), or is the extracted quantity shown to be insensitive to the step where the entropy varies with temperature? Applies: pp. 6–9, S6. Benchmark: Hartman 2018; Child 2022.
- P-24 [ad hoc, T1] Is a single sensor with unequal sensitivity to the two dots treated (sensor amplitude per dot, normalisation per transition), and is the claimed protocol tested for unequal sensitivities? Applies: Fig. 2, S3, Methods p. 12–13. Benchmark: Kealhofer 2025 (sensitivities that differ for the left and right dot are named as an ingredient of the spurious signal).
- P-25 [ad hoc, T1] Is the heating applied without shifting the dot potentials (chemical potential constant to well below k_B ΔT), and is any temperature imbalance between the two reservoirs excluded at the heating currents used? Applies: Fig. 1(c), S4. Benchmark: Child 2022.
- P-26 [ad hoc, T1] Is equilibrium of the dots with the reservoirs established (tunnel rate against sweep rate, no non-equilibrium triangles such as Pauli blockade)? Applies: S2, Methods p. 12. Benchmark: Kealhofer 2025; Child 2022.
- P-27 [ad hoc, T1] Is the measured entropy compared with a calculation whose temperature, charging energies and lever arms are stated and independently measured? Applies: Figs. 4–5. Benchmark: Hartman 2018; Child 2022.

For T2 (t_c from n_L(ε)). Benchmark: DiCarlo et al., Phys. Rev. Lett. 92, 226801 (2004), ref. 32 of the paper (record checked only: unverified judgement).

- P-28 [ad hoc, T2] Is t_c reported with an uncertainty, and is the regime in which a fit can resolve t_c (t_c ≳ k_B T_e/2) respected? Applies: Fig. 4(b), (e), Fig. 5, S3. Unverified judgement.

For T3 (lever arm and temperature).

- P-29 [ad hoc, T3] Is the thermometry (θ → T_e) validated in the gate configuration and at the temperatures used for the entropy data, with the same lever-arm determination? Applies: S1, S2. Benchmark: Hartman 2018; Child 2022.

## Part B: Reference triage

Record checks come from `verify_citations.py` (Crossref for DOIs, arXiv API for arXiv ids; run 2026-12-19 on all 44 main-text references; the DOIs were found by a bibliographic search on each reference's text, so a match confirms that the record exists as cited and not that the paper cites the right work). Result: 44 of 44 `matches`. The only notice found: a correction notice attached to the record of ref. 42 (Burkard et al., Rev. Mod. Phys. 95, 025003).

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 Hartman et al., Nat. Phys. 14, 1083 (2018) | basis of the method; benchmark (single-dot ΔS = kB ln 2, ln 3) | pp. 3, 5–7; S2, S5 | matches | none found | high |
| 8 Child et al., Entropy 24, 417 (2022) | basis of the method (heating, finite-difference derivative, direct and indirect heating chambers) | pp. 3, 4, 5; S4, S5 | matches | none found | high |
| 23 Kealhofer et al., PRL 135, 206303 (2025) | comparison; sole outside support for "clear discrepancies" and the novelty framing | pp. 3, 5, 6, 8; Methods | matches | none found | high |
| 5 Child et al., PRL 129, 227702 (2022) | basis of the weak-coupling condition and of the charge-transition model | pp. 3, 4, 12; S2 | matches | none found | medium |
| 36 Sheekey et al., arXiv:2605.03876 (2026) | cited for suppression of hybridization with reservoirs | p. 4 | matches (arXiv) | none found | medium |
| 21 van der Wiel et al., Rev. Mod. Phys. 75, 1 (2002) | theoretical basis (Hamiltonian, stability diagram, n_L(ε)) | pp. 3, 4, 7–8, 11 | matches | none found | medium |
| 22 Hanson et al., Rev. Mod. Phys. 79, 1217 (2007) | theoretical basis (singlet–triplet energies, 2√2 t_c) | pp. 3, 7, 9 | matches (DOI 10.1103/RevModPhys.79.1217; a Publisher's Note is the first search hit) | not checked beyond the record | medium |
| 24 Burkard, Loss, DiVincenzo, PRB 59, 2070 (1999) | source of J = 4t_c²/(E_C − E_Cm) | pp. 3, 8, 9 | matches | none found | medium |
| 32 DiCarlo et al., PRL 92, 226801 (2004) | basis of the n_L(ε) fit and of two-sensor charge sensing | pp. 4, 6, 9 | matches | none found | medium |
| 33 van Diepen et al., APL 113, 033101 (2018) | basis of the t_c extraction | pp. 4, 9 | matches | none found | medium |
| 34 Kim et al., J. Korean Phys. Soc. 87, 67 (2025) | source of the lever-arm determination | pp. 4, 5; S1 | matches | none found | medium |
| 37 Endo et al., J. Appl. Phys. 132, 104302 (2022); 38 Riha et al.; 39 Matern et al.; 40 Mittal et al. | support for quadratic heating and for the deviation above 10 nA | p. 5 | match | none found | low |

Background, low priority (all records match, no notices found, unless stated): refs. 1–3, 6, 7, 9–20, 25–31, 35, 41, 43, 44. Ref. 42 (Burkard et al., Rev. Mod. Phys. 95, 025003) carries a correction notice on its record (Crossref lists a correction; its content was not opened); the paper uses it only as one of three sources for the 2√2 t_c splitting of the singlet pair, which is a textbook result also found in refs. 22 and 33, so it is low priority. Refs. 10–12 and 36 are 2026 arXiv preprints; their records exist.

Incomplete or placeholder citations in the text: none found. Every superscript number in the main text and the Supplementary Notes has an entry.

Relevant work the paper does not cite, only where a specific source can be named: none that I can name with enough confidence. Note for Phase 3: ref. 23 is cited for "clear discrepancies" and the paper does not report the explanation that ref. 23 itself gives for them; Phase 4 reads ref. 23.
