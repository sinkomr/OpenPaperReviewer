# Review of "Signatures of Kitaev quantum spin liquid states in α−RuCl3 revealed by nitrogen-vacancy spin-noise spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.33085, v1 (24 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the relaxation time T1 of shallow nitrogen-vacancy (NV) centres in diamond under exfoliated α-RuCl3 flakes (8, 95 and 150 nm) from 4.3 to 250 K. It reports that T1 under the flakes decreases on cooling below ~100 K, that under the two thick flakes the relaxation becomes two-component below ~50 K, and it presents these as signatures of Kitaev quantum-spin-liquid physics (fractionalized Majorana and Z2-flux excitations). The measurements are shown in full (raw curves for every temperature) and establish that the flakes add GHz-frequency relaxation that grows on cooling and is stronger at the lower probe frequency, and that thick flakes produce a strongly heterogeneous relaxation. What does not hold is the link to Kitaev physics: it rests only on a coincidence of temperature scales with other probes, without a model, a control material or a measurement that would differ between fractionalized and conventional fluctuations, and the paper's own temperature assignments are inconsistent with the Kitaev-model theory it cites. The single most important reason: no measured property of the NV signal is shown to be specific to a Kitaev spin liquid (F-06, G-01).

**In plain language.** The authors put thin flakes of a magnetic material, α-RuCl3, on a diamond sensor and watched how quickly tiny quantum sensors in the diamond lose their spin orientation as the temperature drops. Under the flakes, the sensors lose it faster below roughly 60–100 K, which shows that the flakes produce more magnetic "noise" when cold. The paper says this is a sign of an exotic quantum state, but the same kind of noise increase is expected from ordinary magnetic behaviour, and nothing in the measurements tells the two apart.

## 2. What the paper establishes

- **Raw data in full.** Every T1 curve and fit is shown for every temperature, flake and field (Figs. S4–S11), with an off-flake control at 9.59 mT (Fig. S6). This makes the review's own recomputations possible (Methods Topic 8).
- **The flakes add relaxation that grows on cooling (B-05, Supported).** Using the printed T1 values, the flake-induced rate under the 8 nm flake is ~0.01–0.03 ms⁻¹ between ~180 and ~70 K and rises to ~0.13 ms⁻¹ at 10 K. The same qualitative drop of T1 appears under all three flakes.
- **Background-dominated relaxation at high temperature (B-01, B-02, Supported).** Above ~180 K, on- and off-flake T1 coincide.
- **Frequency dependence (C-01, C-02, Supported).** Above 160 K, T1 is longer at 27.86 mT than at 9.59 mT; below ~80 K the order reverses and the separation grows on cooling, so relaxation is faster at the lower probe frequency (≈2.09 vs ≈2.60 GHz).
- **Two-component relaxation under thick flakes (D-02, Supported; D-04 Supported).** A fast (tens of µs) and a slow (ms) decay are visible by eye in the raw curves under the 95 and 150 nm flakes at ≤ 45 K, preceded by a fall of the stretching exponent η from ~0.75 to ~0.35 between ~100 and 50 K.
- **Flake thicknesses (A-01)** are documented by AFM profiles.
- **Several literature statements are accurate:** the neutron continuum to ~20 meV and 120 K (F-02), and the T-linear magnetic specific heat for 50 K ≲ T ≲ 100 K reported by Do et al. (F-04).

## 3. Main problems

### 3.1 Critical

**Kitaev fractionalization is not shown by the NV data (F-06, F-07, G-01).** The attribution of the T1 decrease to "the emergence of low-energy fractionalized excitations", to "itinerant Majorana fermions and thermally excited ℤ2 gauge fluxes", and to "the GHz-frequency extension of the magnetic continuum observed in Raman and neutron scattering" rests on the observation that the decrease begins at a temperature similar to features seen by other probes (pp.4–5, 9). Against this:

- No quantity is modelled. The theory proposals the paper cites single out the dependence of 1/T1 on probe frequency, temperature and NV–sample distance as the diagnostic of fractionalized excitations [C-009]; none of these dependences is analysed, though two frequencies and three thicknesses were measured.
- In the Kitaev-model calculations the paper cites, low-frequency spin fluctuations (the regime NV T1 probes) begin to grow below TH ≈ 0.375 J and grow at "very different T scales" from the inelastic continuum [C-006]. With the paper's |K| ≈ 8 meV, TH ≈ 35 K, well below the ~60–100 K where the NV signal grows; the paper meanwhile uses TH for its 50 K feature and |K| itself for the 100 K feature (F-05, F-11).
- The neutron continuum is "almost independent of temperature up to around 100 K" [C-003], so neutron data do not show the increase in spectral weight below 100 K that p.4 cites them for; only the Raman weight increases [C-002].
- Growing low-frequency spin noise on cooling toward an ordering transition (TN ≈ 7–14 K) is expected from ordinary short-range correlations; even Kitaev theory has the nearest-neighbour part of 1/T1 increasing gradually above TH [C-006]. No control material or test separates the two.

What would resolve it: distance- (thickness-) and frequency-resolved flake-induced rates Γ_ex(T), compared quantitatively with Kitaev-model and conventional-paramagnet predictions, ideally with a non-Kitaev van der Waals antiferromagnet measured identically.

### 3.2 Major

**The "~100 K" onset and the raw-T1 analysis (B-04, B-06, F-05).** The paper interprets raw T1, saying its temperature dependence "is governed by the variation in the noise spectral density of α−RuCl3" (p.4). Its own off-flake control changes four-fold (2.95 → 13.1 ms) over the range, so this is contradicted by its own data (B-06). Recomputing the flake-induced rate from the printed values gives a small, flat contribution from ~180 to ~70 K and growth below ~60 K; a distinct onset at 100 K is not resolved (B-04). The "consistency" with |K| ≈ 8 meV (93 K) is therefore with a loosely defined scale, within a quoted |K| range (5–15 meV) that would match almost any onset between ~60 and ~170 K (F-05).

**The two-component relaxation: thickness and origin (D-03, D-06, D-07, F-13).** The contrast is between one 8 nm flake and two thick flakes on different spots, so thickness is confounded with contact, coverage and position. The paper attributes the two components to "an increasingly heterogeneous magnetic-noise environment in the thicker α−RuCl3 flakes" and to "heterogeneous low-temperature magnetic dynamics". An ordinary alternative is not excluded: a fixed spread of NV–flake coupling (part of the 23 µm laser spot uncovered, bubbles under a stiff flake, edges) becomes visible as two components once the flake's noise grows on cooling. The slow-component T1 (5–15 ms) matches the off-flake T1 (8–13 ms), as this alternative predicts. The fast time constant (8–100 µs) lies at the first sampled delay (~10 µs), and the 50 K "onset" is where the fit model was switched; η falls continuously from ~100 K (Methods Topic 2). The link to the Kitaev crossover TH and the specific-heat bump (F-10, F-11) inherits these problems.

**The ~160 K feature (E-04).** The T1 "anomaly" near 160 K is a change of slope that occurs in the off-flake control too (Fig. S6), and the bulk susceptibility feature it is matched with coincides with the known structural transition, which the cited source attributes the 165 K anomaly to [C-001] (E-03). The claim of "an intrinsic magnetic origin" is unsupported.

**"Local, non-invasive probe" (G-03).** The measurement is an NV ensemble under a 23 µm beam with no map or stated collection volume, and the local temperature under a ~38 mW beam on an absorbing flake is not checked. What is shown is that ensemble NV relaxometry detects temperature- and frequency-dependent excess relaxation from the flakes.

## 4. Minor and cosmetic points

- The "pronounced dips near ~14 K and ~7 K" are one ~2σ dip at 8–9 K; 7 K is a local maximum and nothing is resolved at 13–14 K (B-07, B-08).
- The off-flake T1 does not "continue to increase" below 160 K; it is nearly flat from 175 to 30 K (B-03).
- Field-dependence attribution lacks an off-flake control at 27.86 mT (C-03); the 20 K maximum at 27.86 mT is ~2σ (C-04).
- Charge-state contribution is dismissed by argument only (A-04); the NV–NV spacing assumes an unstated ~1% yield (A-03).
- Raman source ties the 100 K change to onset of in-plane spin correlations, not to JK/kB (F-03); Fano line shapes do not signify metallicity in α-RuCl3 (F-09).
- Refs. [57] and [58] do not contain the "intermediate-temperature fractionalized regime" statement they are cited for (F-08).
- The NMR 1/T1 enhancement below TH in [64] is attributed there to thermally excited fluxes "despite the saturation of equal-time correlations", not to progressively correlated spins (F-12).
- Flake-3 field given as 27.66 mT (main text, Fig. 4) and 22.66 mT (Note S2, Fig. S11).
- Eq. 4 centres the filter on the zero-field frequency and sums over both transitions; only f− at ~2.1–2.6 GHz is used.
- "Figure S14" does not exist; "inset of Fig 3a" on p.8 should be Fig. 4a; Fig. S11 gives T1_f = 4.61 ± 6.94 µs at 15 K; the 4.3 K T1_s = 15.12 ms of Fig. S7 is not shown in Figs. 3c/S8.
- Ref. 23 is attached to the authors' own observation (p.8); duplicated "21,21" citation (p.2).
- Bulk χ: sample, orientation, Curie–Weiss fit range and protocol not stated (E-02).
- Data available only on request.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Eight references were read in depth (`04_references/`).

- Supports: Nasu et al. 2015 [65] (thermal fractionalization) [C-005].
- Supports in part: Do et al. 2017 [23] — accurate for the specific heat (F-04, F-10), but attributes the ~165 K anomaly to a structural transition and puts TH ≈ 100 K with |JK| = 16.5 meV [C-001]; Sandilands et al. 2015 [27] — continuum weight grows below 100 K, JK ≈ 8 meV, but the 100 K ↔ JK/kB link is the paper's [C-002]; Banerjee et al. 2017 [7] — supports the continuum to 120 K but reports it nearly temperature independent to ~100 K [C-003]; Yoshitake et al. 2016 [64] — prediction quoted correctly, mechanism not [C-006].
- Does not support: Yang et al. 2023 [57] and Koitzsch et al. 2026 [58], cited for the fractionalized regime [C-007, C-008].
- Could not access: Sandilands et al. 2016 [63], abstract only [C-004].
- All 69 reference records match their DOIs or arXiv identifiers; no notices were found.
- Relevant uncited work: Nasu et al., Nat. Phys. 12, 912 (2016), which analyses the temperature dependence of the α-RuCl3 Raman continuum as fermionic [C-010].

## 7. Methods

- Baseline (Topic 1): an off-flake control exists, but the analysis uses raw T1 instead of the flake-induced rate; this moves the apparent onset and makes the ~160 K feature common to the control.
- Fitting (Topic 2): raw curves show a real fast fraction under thick flakes; model switch, unreported amplitudes and a fast constant at the sampling floor limit what can be inferred quantitatively.
- Samples (Topic 3): AFM thickness sound; coverage of the probed spot and flake–diamond contact not shown.
- Temperature (Topic 4): local temperature under the laser not checked.
- Replication (Topic 5): one sweep per flake and field, one flake per thickness; fit errors understate point-to-point scatter; large trends reproduce across flakes.
- Consistency (Topic 6): several labelling and value discrepancies, mostly cosmetic.
- Bulk χ (Topic 7): no protocol; coincides with the structural transition.
- Availability (Topic 8): raw curves shown; data on request only.

## 8. What would settle the open questions

1. **[Resolves Critical]** Flake-induced rate Γ_ex(T) (with an off-flake reference beside each flake, at each field) measured versus NV–sample distance or flake thickness and versus frequency, compared quantitatively with Kitaev-model and conventional-paramagnet predictions (F-06, F-07, G-01).
2. **[Resolves Critical]** The same measurement on a non-Kitaev layered antiferromagnet (control material) under identical conditions.
3. A T1 map, or a spot series away from the flake edge, under a thick flake at 10 K, with the collection volume stated (D-06, D-07).
4. Delay grids starting ≤ 1 µs, reported amplitudes, residuals and a model-comparison criterion at each temperature (D-02, D-05, F-10).
5. Repeat sweeps (4–20 K; 140–200 K, cooling and warming) and a second flake per thickness (B-07, E-01, D-03).
6. Local temperature from the NV zero-field splitting under the T1 laser power (G-03).
7. A single, sourced value of |K| used consistently for all temperature assignments (F-05, F-11).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: Title — signatures of Kitaev QSL states revealed by NV noise | not established |
| B-04: pronounced decrease in T1 below ~100 K near the flakes | established in part |
| B-05: indicating enhanced GHz magnetic fluctuations from the flake | established |
| F-05: temperature scale consistent with Kitaev ~8 meV | established in part |
| F-06: emergence of low-energy fractionalized excitations; Majoranas and Z2 fluxes | not established |
| F-07: NV signal is the GHz extension of the Raman/neutron continuum | not established |
| D-03: thick flakes bi-exponential, thin flake and off-flake single, below 50 K | established in part |
| D-06: increasingly heterogeneous magnetic-noise environment | established in part |
| G-03: establishes NV noise spectroscopy as a local, non-invasive probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flake thicknesses 8, 95, 150 nm | 1 | Supported | | High |
| A-02 | Field shifts f− to probe frequencies | 1 | Supported | | High |
| A-03 | ~30 nm NV spacing; cross-relaxation unlikely | 1 | Partially Supported | Minor | Medium |
| A-04 | Charge-state contribution less likely | 2 | Unsupported | Minor | Medium |
| B-01 | On/off alike 250–160 K | 1 | Supported | | High |
| B-02 | High-T relaxation from diamond background | 1 | Supported | | Medium |
| B-03 | Divergence below 160 K; on-flake plateau | 2 | Partially Supported | Minor | High |
| B-04 | Pronounced T1 decrease below ~100 K | 2 | Partially Supported | Major | High |
| B-05 | Enhanced GHz magnetic noise from flake | 2 | Supported | | Medium |
| B-06 | T1's T-dependence governed by flake PSD | 2 | Contradicted | Major | High |
| B-07 | Dips near ~14 K and ~7 K | 2 | Partially Supported | Minor | High |
| B-08 | Signatures of magnetic transitions | 2 | Partially Supported | Minor | Medium |
| B-09 | 160 K divergence from structural change | 2 | Partially Supported | Minor | Medium |
| C-01 | Longer T1 at higher field above 160 K | 1 | Supported | | High |
| C-02 | Field bifurcation below ~100 K | 2 | Supported | | Medium |
| C-03 | More spectral weight at lower frequency | 2 | Partially Supported | Minor | Medium |
| C-04 | Non-monotonic T1 at higher field | 1 | Partially Supported | Minor | Medium |
| D-01 | Thicker flake, shorter T1 | 1 | Partially Supported | Minor | Medium |
| D-02 | Two-component decay below ~50 K | 2 | Supported | | High |
| D-03 | Thick flakes bi-exponential vs thin/off single | 2 | Partially Supported | Major | Medium |
| D-04 | η falls from ~0.8 to ~0.37 | 1 | Supported | | High |
| D-05 | Fast component falls; slow rises then falls | 1 | Partially Supported | Minor | Medium |
| D-06 | Heterogeneous magnetic-noise environment | 2 | Partially Supported | Major | Medium |
| D-07 | Evidence for heterogeneous magnetic dynamics | 2 | Unsupported | Major | Medium |
| E-01 | Distinct T1 change near ~160 K | 2 | Partially Supported | Minor | High |
| E-02 | Bulk χ deviates in same range | 1 | Supported | | Medium |
| E-03 | Short-range magnetic correlations | 2 | Unsupported | Minor | Medium |
| E-04 | Intrinsic magnetic origin of T1 anomaly | 2 | Unsupported | Major | High |
| F-01 | α-RuCl3 Kitaev QSL candidate | 1 | Supported | | High |
| F-02 | Neutron continuum to ~20 meV, ~120 K | 1 | Supported | | High |
| F-03 | Raman continuum to 100 K; JK ~8 meV ~93 K | 1 | Partially Supported | Minor | High |
| F-04 | Linear magnetic C between 50 and 100 K | 2 | Supported | | High |
| F-05 | T scale consistent with Kitaev ~8 meV | 2 | Partially Supported | Major | High |
| F-06 | Emergence of fractionalized excitations | 3 | Unsupported | Critical | High |
| F-07 | GHz extension of Raman/neutron continuum | 3 | Unsupported | Critical | High |
| F-08 | Intermediate fractionalized regime [57,58] | 2 | Partially Supported | Minor | High |
| F-09 | Fano line signifies metallicity | 1 | Partially Supported | Minor | Medium |
| F-10 | C bump below 50 K matches bi-exp onset | 2 | Partially Supported | Minor | Medium |
| F-11 | 50 K consistent with TH ≈ 0.375|K| | 2 | Unsupported | Minor | Medium |
| F-12 | Kitaev theory: NMR 1/T1 rises below TH | 1 | Partially Supported | Minor | High |
| F-13 | Bi-exp onset relates to Kitaev regime change | 2 | Unsupported | Major | Medium |
| G-01 | Title: signatures of Kitaev QSL | 3 | Unsupported | Critical | High |
| G-02 | Local non-invasive QSL evidence missing | 1 | Supported | | Low |
| G-03 | Establishes local non-invasive probe | 2 | Partially Supported | Major | Medium |
| G-04 | Route to atomically thin QSL candidates | 1 | Supported | | Medium |

Totals: 15 Supported, 20 Partially Supported, 9 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Do et al., Nat. Phys. 13, 1079 (2017) [23] | full_text | confirmed |
| C-002 | Sandilands et al., PRL 114, 147201 (2015) [27] | full_text | confirmed |
| C-003 | Banerjee et al., Science 356, 1055 (2017) [7] | full_text | confirmed |
| C-004 | Sandilands et al., PRB 94, 195156 (2016) [63] | abstract | confirmed |
| C-005 | Nasu, Udagawa & Motome, PRB 92, 115122 (2015) [65] | full_text | confirmed |
| C-006 | Yoshitake, Nasu & Motome, PRL 117, 157203 (2016) [64] | full_text | confirmed |
| C-007 | Yang et al., PRB 108, L041406 (2023) [57] | full_text | confirmed |
| C-008 | Koitzsch et al., npj Quantum Mater. 11, 77 (2026) [58] | full_text | confirmed |
| C-009 | Chatterjee, Rodriguez-Nieva & Demler, PRB 99, 104425 (2019) [44] | full_text | confirmed |
| C-010 | Nasu et al., Nat. Phys. 12, 912 (2016) (not cited by the paper) | full_text | confirmed |

Paper references mentioned in claim blocks only by their record (checked by `verify_citations.py`, not opened) are listed in `citations.json` as unverified; no verdict rests on them.

## Appendix C: Limits of this review

- The published versions of Do et al. [23] and Banerjee et al. [7] were not readable beyond their abstracts; their arXiv preprints were read instead, and differences from the published text are possible.
- Sandilands et al. 2016 [63] was reached only at abstract level; the TH ≈ 0.375|K| statement attributed to it could not be checked there.
- Paper references [10]–[14], [43], [52]–[56], [60]–[62] were checked only as bibliographic records.
- No literature search for prior local probes of QSL behaviour was made (G-02, Low confidence).
- The underlying data are available only on request; all recomputations used values printed in the figures.
- The review ran in a single agent; no sub-agents were available in this session.
