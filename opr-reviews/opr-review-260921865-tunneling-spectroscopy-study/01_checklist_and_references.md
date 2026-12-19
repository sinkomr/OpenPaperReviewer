# 01 Checklist and reference triage

No sub-agent tool was available in this run; Part A and Part B were both written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): tunnelling spectra, gap maps, gap extraction. PCT is not STM, but the card's questions on junction condition, energy resolution and gap extraction apply.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Dynes vs Usadel fits, Rs(T) fit, Fig. 13 and Fig. 14 fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one coupon per treatment, comparisons with cavities and with literature.
- `references/checklists/physics/quantum-information/circuit-qed.md` (T-CIRCUIT-QED): Q0 and surface resistance of 3D superconducting resonators (items 4–6 only).
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): PCT at 1.8 K, Δ(T) and Tc in Fig. 6b/7c, cavity Rs(T) at 1.35–4.3 K (items 1, 2, 7).
- `references/checklists/physics/methods/vacuum-surfaces.md` (T-VACUUM-SURFACES): HV bakes, native oxide, air exposure between treatment and PCT (items 1, 5, 6).

Techniques with no card: SRF cavity vertical testing and Eacc/Bpk conversion (partly covered by T-CIRCUIT-QED); point-contact tunnelling as distinct from STM (covered by T-STM-STS as closest). Ad hoc items written below for the SRF side.

Dropped card items: T-STM-STS 6 (tip-induced band bending; Nb is a metal), T-STM-STS 8 scanner calibration of atomic images (no topography is used); T-CIRCUIT-QED 1–3, 7, 8 (planar-resonator and qubit items); T-CRYOGENICS-THERMOMETRY 3–6 (electron temperature in small devices, field, RF heating of wiring); T-VACUUM-SURFACES 2–4, 7, 8 (no surface-science preparation or gas dosing); T-MODEL-FITTING 8 except as it concerns thermal broadening (covered by P-13); C-CONTROLS 2 kept but expected unaddressed; T-REPRODUCIBILITY-ACROSS-SAMPLES 7 (no round robin).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are per-junction spectra and fit parameters available? | C-AVAILABILITY 1 | Tables I–II, Figs. 3–14 |
| P-2 | Is the fitting code or a complete description of the Dynes/Usadel fitting available? | C-AVAILABILITY 2 | Eqs. (1)–(4) |
| P-3 | Do the minigap fractions agree between abstract, text, Table II and Fig. 13? | C-CONSISTENCY 1 | Abstract, pp. 5, 9, 12, Fig. 13 (Q-1, Q-2) |
| P-4 | Can derived numbers (2Δ/kBTc, d from α, d from HB scaling, Γ/Δ from Rres, λ³/2ρN) be recomputed? | C-CONSISTENCY 2 | pp. 7, 12–14 (Q-8, Q-12, Q-13, Q-17) |
| P-5 | Do figures show what the text says (map extents, labels, Fig. 13/14 point identities)? | C-CONSISTENCY 3 | Figs. 3, 8, 13, 14 (Q-4, Q-14, Q-16) |
| P-6 | Are the separate samples' maps genuinely separate data sets? | C-CONSISTENCY 4 | Figs. 3, 4, 8, 10, 12 |
| P-7 | Is there a control in which minigaps should be absent (e.g. fast cooldown, or a coupon with known low hydrogen) and are they absent there? | C-CONTROLS 1 | Hydride attribution, p. 7 |
| P-8 | Was any step taken against expectation bias (blind fitting, fixed minigap criterion)? | C-CONTROLS 2 | Minigap counting |
| P-9 | Are ordinary alternatives to hydride proximity (metallic Nb suboxide NbO, contamination, junction artefacts, EP pits, grain boundaries) tested by measurement? | C-CONTROLS 3 | pp. 7, 12–14 |
| P-10 | Is the tier-3 claim (linear Eonset vs minigap fraction) backed by evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Fig. 13 |
| P-11 | Does more than one independent kind of measurement support the hydride attribution? | C-EVIDENCE 2 | Abstract, Conclusion |
| P-12 | Are conclusions stated no more strongly than the body results ("direct evidence", "establish", "linear relationship")? | C-EVIDENCE 3 | Abstract, p. 12, Conclusion |
| P-13 | Is each processing step from raw dI/dV to Δ, Γ, α described (normalization, temperature, broadening)? | C-PROCESSING 1 | Eqs. (1)–(4) |
| P-14 | Are unprocessed spectra shown for the headline results? | C-PROCESSING 2 | Figs. 2, 6, 7, 9, 11 |
| P-15 | Are minigap fractions robust to the choice of gap threshold (1.3 meV) and fit criterion? | C-PROCESSING 3 | Table II |
| P-16 | Is the number of independent samples per treatment stated, and is a junction or a coupon the unit of replication? | C-STATISTICS 1 | Table II |
| P-17 | Are differences in minigap fraction given with uncertainties (e.g. binomial) and effect sizes? | C-STATISTICS 2 | Abstract, Table II |
| P-18 | Are choices of which scans to report, and how the two scan scales are combined, disclosed? | C-STATISTICS 3 | pp. 4–5, Table II |
| P-19 | Is area-to-area scatter on one sample consistent with the between-treatment differences claimed? | C-STATISTICS 4 | Figs. 3 vs 4 |
| P-20 | Do reported quantities carry uncertainties, and how obtained (Table II ± values)? | C-UNCERTAINTY 1 | Tables I–II |
| P-21 | Are uncertainties propagated into d, the Fig. 13 fit and the Fig. 14 fit? | C-UNCERTAINTY 2 | pp. 12–14 |
| P-22 | Is the temperature of the PCT sample and of the cavity calibrated? | C-UNCERTAINTY 3; T-CRYOGENICS-THERMOMETRY 1–2 | 1.8 K PCT; Rs(T) |
| P-23 | Is what is measured (dI/dV in SIN tunnelling regime) stated and justified as the sample DOS (no Andreev contribution)? | T-STM-STS 1 | Eq. (1) |
| P-24 | Is independence from tip/junction condition shown (junction resistance, repeated junctions, tip changes)? | T-STM-STS 2 | All PCT data |
| P-25 | Is the measured surface (native oxide over Nb) and its representativeness for the RF layer addressed? | T-STM-STS 3 | Intro, Discussion |
| P-26 | Are setpoint / junction resistance and bias range given, and features shown stable to them? | T-STM-STS 4 | PCT methods |
| P-27 | Are temperature and resolution stated and the minigap features resolved at 1.8 K? | T-STM-STS 5 | Figs. 2, 6 |
| P-28 | Is the gap extraction method stated, with fit quality and spread? | T-STM-STS 7 | Figs. 2–12 |
| P-29 | Are the Dynes and Usadel model forms stated in full and the number of Usadel parameters (Γ, ΔD, α, β) matched to what one spectrum can resolve? | T-MODEL-FITTING 1 | Eqs. (2)–(4), Fig. 6 |
| P-30 | Are fitted parameter correlations (α, β, ΔD) reported? | T-MODEL-FITTING 2 | Fig. 6, d estimate |
| P-31 | Are residuals shown and is "better fitted" quantified? | T-MODEL-FITTING 4–5 | Fig. 6a, p. 7 |
| P-32 | Which parameters were fixed (e.g. ξS, NN/NS, Tc of minigap) and how do results change? | T-MODEL-FITTING 6 | Fig. 6b, d estimate |
| P-33 | How were fitted uncertainties obtained (Table I Δ, Rres; Fig. 14 fit)? | T-MODEL-FITTING 7 | Tables I, Fig. 14 |
| P-34 | Does the comparison between coupons and cavities rest on independently prepared, comparable samples, and how many per treatment? | T-REPRODUCIBILITY 1–2 | Table II vs Table I |
| P-35 | Is the variation between EP samples related to a measured property (hydrogen content, EP removal)? | T-REPRODUCIBILITY 3 | p. 9, p. 12 |
| P-36 | Are preparation and handling details (EP parameters, time and storage before PCT, air exposure) reported? | T-REPRODUCIBILITY 4–5; T-VACUUM-SURFACES 5–6 | Methods |
| P-37 | When RF values from other laboratories are used in Figs. 13–14, are differences in conditions and spread between labs considered? | T-REPRODUCIBILITY 6 | Figs. 13–14 |
| P-38 | Are cavity temperature and magnetic shielding/trapped flux described, given Rres comparisons? | T-CIRCUIT-QED 4 | Fig. 1, Table I |
| P-39 | When Rres is attributed to quasiparticle broadening, are other Rres contributions (trapped flux) bounded, and on how many cavities and cooldowns does it rest? | T-CIRCUIT-QED 5 | Eq. (6), Fig. 14 |
| P-40 | Is the model from Q0 to Rs (geometry factor) and from Rs(T) to Δ stated? | T-CIRCUIT-QED 6 | Eq. (5), Fig. 1b |
| P-41 | How long were PCT samples left to equilibrate at 1.8 K and in the 85 K hold? | T-CRYOGENICS-THERMOMETRY 7 | p. 7 |
| P-42 | Are bake pressures stated for the coupons as for the cavities? | T-VACUUM-SURFACES 1 | Section II |
| P-43 | Is the Rs(T) fit form standard: the BCS surface resistance has a prefactor ∝ ω²/T (and a mean-free-path dependence) in front of exp(−Δ/kBT); omitting the 1/T changes the fitted Δ. Benchmark: Gurevich & Kubo, Phys. Rev. B 96, 184515 (2017), Eq. (85) [paper ref. 17], opened in Phase 4 (C-001). | ad hoc | Eq. (5), Table I |
| P-44 | Is the HFQS onset field defined by a stated criterion, and is EMAX of a cavity without HFQS treated as a censored (lower-bound) onset value? Benchmark: Ciovati et al., Phys. Rev. ST Accel. Beams 13, 022002 (2010) [paper ref. 4]; record only, so this item is unverified judgement. | ad hoc | Table I, Fig. 13 |
| P-45 | Is the Bpk/Eacc ratio of the cavity shape stated (4.26 mT per MV/m for TESLA)? Benchmark: Aune et al., Phys. Rev. ST Accel. Beams 3, 092001 (2000), opened in Phase 4 (C-013). | ad hoc | p. 12, Fig. 13 |
| P-46 | Is the cooldown rate through 75–150 K of each cavity and each coupon stated, since hydride formation depends on it? Benchmark: Sung et al., Sci. Rep. 14, 26916 (2024) [paper ref. 12], opened in Phase 4 (C-006), on hydride formation below ~150 K during cooling. | ad hoc | Section II, p. 7 |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 22 references that have or were given an identifier (21 matches; ref. [8] initially not found under a guessed DOI, then found by a Crossref bibliographic search as doi:10.1016/0375-9601(67)90412-4, matching). Refs. [7] and [24] were found in INSPIRE. No correction, expression of concern or retraction notice was reported for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Grassellino et al., arXiv:1806.09824 | Source of a number (two-step bake gradients ~50 MV/m) | Intro p. 1 | matches | none | medium |
| [7] Éozénou et al., LINAC2022 (JACoW-LINAC2022-THPOGE23) | One of two supports for "record accelerating gradients approaching 50 MV m⁻¹" from two-step bake | Intro p. 1 | matches (INSPIRE: "…Gradients Over 40 MV/m Achieved on ESS Single-Cell Cavity") | none | medium (possible citation mismatch, Q-20) |
| [12] Sung et al., Sci. Rep. 14, 26916 (2024) | Main outside support for nanohydrides in Nb and for baking reducing them; underlies the hydride attribution (headline) | Intro pp. 1–2 | matches | none | high |
| [13] Knobloch, AIP Conf. Proc. 671 (2003) | Source of a number (hydride formation 75–130 K); Q-disease background | pp. 1, 7, 8 | matches | none | medium |
| [3] Romanenko, Ph.D. thesis, Cornell (2009) | Source of a number (Q-disease defect size 1–10 µm) and of "irreversible influence of cooling" | pp. 8, 12 | not checked (no identifier) | — | medium |
| [17] Gurevich & Kubo, PRB 96, 184515 (2017) | Theoretical basis of the Usadel model, Eqs. (3)–(4) | p. 3 | matches | none | high |
| [27] Fauchère & Blatter, PRB 56, 14102 (1997) | Theoretical basis of HB ~ Φ0/(6λd) | p. 12 | matches | none | high |
| [28] Barkov et al., PRSTAB 15, 122001 (2012) | Source of numbers (hydride ~100 nm, HB ≈ 10 mT) for the d ≈ 12 nm estimate; Fig. 13 Q-disease point | pp. 13 | matches | none | high |
| [29] Romanenko et al., SUST 26, 035003 (2013) | Same as [28] | p. 13 | matches | none | high |
| [30] Gurevich, SUST 30, 034004 (2017) | Theoretical basis of Eq. (6), Rres vs Γ/Δ (headline H9) | p. 13 | matches | none | high |
| [31] Bonin & Röth, Part. Accel. 40, 59 (1992) | Source of a number (Rres of Q-disease cavity, Fig. 14) | p. 14 | not checked (no identifier) | — | high (only source of the Fig. 14 high point) |
| [5] Visentin, SRF2003 | Source of numbers for Fig. 13; mild-bake introduction | pp. 1, 4, 13 | not checked (no identifier) | — | medium |
| [21] Ciovati, JAP 96, 1591 (2004) | Source of Fig. 13 RF values | pp. 4, 13 | matches | none | medium |
| [22] Khanal & Dhakal, IEEE TAS 33, 3500106 (2023) | Source of Fig. 13 RF values | pp. 4, 13 | matches | none | medium |
| [23] Ciovati, SRF2007 | Source of Fig. 13 RF values | pp. 4, 13 | not checked (no identifier) | — | medium |
| [14] Lechner et al., PR Applied 13, 044044 (2020) | Comparison: spectra not fitted by either model also seen by STM/STS | pp. 2, 7 | matches | none | medium |
| [15] Groll et al., RSI 86, 095111 (2015) | Basis of the PCT method | pp. 2 | matches (DOI 10.1063/1.4931066; the paper gives no DOI) | none | medium |
| [16] Dynes et al., PRL 41, 1509 (1978) | Basis of the Dynes model | p. 2 | matches | none | low (standard) |
| [26] MacVicar, PRB 2, 97 (1970) | Source of a number (Nb gap 1.4–1.6 meV) | p. 4 | matches | none | low |
| [11] Proslier et al., APL 92, 212505 (2008) | Background: magnetic impurities; prior PCT on cavity-grade Nb, relevant to novelty | p. 1 | matches | none | medium (novelty of "first direct evidence") |
| [8] Matricon & Saint-James (1967) | Source of a number (HSH = 1.2 HC) | p. 1 | matches (found by search) | none | low |

Background, low priority (record checked where an identifier exists, all match unless named): [1], [2], [4], [9], [19], [20]; not checked (no identifier): [10], [18], [24] (found in INSPIRE, DOI 10.18429/JACoW-SRF2019-TUP061), [25].

### Incomplete or placeholder citations

- Ref. [11] gives no page or article number ("Appl. Phys. Lett. 92 (21) (2008)").
- The DESY cavity test used for the Fig. 14 point of the 800 °C sample is cited to no reference.
- Fig. 13's "Q-disease" RF point is sourced to "Refs. [5, 21–23, 28–29]" collectively, without saying which reference gives which point.
- Ref. [7] is cited for two-step-bake record gradients, but its record title is about vertical electropolishing of 704 MHz ESS cavities (to be checked in Phase 4).

### Relevant work not cited

- Y. Trenikhina et al., "Nanostructural features degrading the performance of superconducting radio frequency niobium cavities revealed by transmission electron microscopy and electron energy loss spectroscopy", J. Appl. Phys. 117, 154507 (2015), doi:10.1063/1.4918272 (record found via Crossref). A reader would expect it because it reports near-surface nanohydrides in cavity cutouts and their relation to HFQS and baking, which bears directly on the hydride attribution.

### Reading list for Phase 4 (from triage)

High: [12], [17], [27], [28], [29], [30], [31]. Medium, read if reachable: [7], [11], [14].
