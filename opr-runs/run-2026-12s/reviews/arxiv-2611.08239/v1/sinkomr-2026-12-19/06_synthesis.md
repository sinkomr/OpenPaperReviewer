# Review of "Experimental Evidence for Type-I Superconductivity in OsB2"

| | |
|---|---|
| Paper | arXiv:2611.08239, v1 (5 Nov 2026) |
| Notices on the paper | none found on the arXiv abstract page; no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports three measurements on OsB2 crystals near Tc = 2.1 K: a positive peak in the ac susceptibility χ′ just below Tc(H) in dc fields of 14–44 Oe (Fig. 1); enhanced specific-heat peaks at the transition in fields of 10–35 Oe on two crystals (Fig. 2); and a shift of about 8 Oe between field-up and field-down C(H) sweeps (Fig. 3). It concludes that OsB2 is a Type-I superconductor, reversing the earlier classification as a low-κ Type-II superconductor. The measurements are real features of the plotted data and they agree with each other on where the transition lies. They are compatible with Type I and with the Type-I calculation of Bekaert et al. (κ = 0.12). They do not establish it, because each is also what a superconductor with κ ≈ 1 would give, and κ ≈ 1–2 is what the earlier polycrystal work [3] found, with a measured penetration depth 14 times the calculated one and a low-temperature critical field above the BCS value (the single-crystal critical-field data plotted in [10] are lower and are read there as Hc). The paper gives no κ, no magnetisation curve, no latent heat, no wide-range Hc(T) and no direct test of the intermediate state. The most important reason is that the data are not used to separate Type I from κ ≈ 1 Type II, which is the one question the paper sets out to answer.

**In plain language.** Superconductors come in two kinds that respond differently to a magnetic field. An older study of this material concluded it was the "type-II" kind, but some of its data looked like the other kind. This paper shows three measurements that look like the "type-I" kind. All three can also be produced by a material sitting just on the type-II side of the boundary, and the field in one measurement appears to be off by several oersted, which is a large fraction of the whole range studied. The results suggest type I without proving it; a magnetisation curve or an image of the magnetic domains would settle it.

## 2. What the paper establishes

- **Samples and geometry (A-01, A-03, A-04).** Crystals with sharp transitions (Fig. 1 width about 0.01–0.02 K) were measured in a geometry with small demagnetisation (N ≈ 0.1 from the stated plate dimensions; the full-screening amplitude is consistent with small N but, with a recalled density, cannot fix it better than about ±0.1). Two crystals were used for specific heat.
- **The observations (C-01, C-02, D-01, D-03, E-01).** A sharp diamagnetic drop at 2.085 K, positive χ′ peaks of +0.7 to +1.3 × 10^-3 cm³/g at Tc(H) for 14–44 Oe, a zero-field specific-heat step at about 2.1 K, in-field C peaks 20% (Xtal1) and 45% (Xtal2) above the zero-field maximum, and an 8 Oe difference between sweep directions at 2.00 K and 1.90 K.
- **A consistent Hc(T) near Tc.** The transition lines in Fig. 1 and Fig. 2 agree (slope about −140 to −160 Oe/K; Hc ≈ 19–21 Oe at 2.00 K and 35 Oe at 1.90 K from Fig. 1), and Fig. 3 gives about 17 and 31 Oe.
- **Background citations (B-01, B-02, E-04).** The earlier classification, its anomalies and the expected supercooling are described as the cited work and standard physics describe them (full text of [3] opened; [4] and [5] not read).
- **Methods done well.** In-plane field for the ac measurement; two crystals from different batches for specific heat, with data shown for both; scatter of the data in keeping with the instrument.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form: each stands in a narrower form that the data support.

### 3.2 Major

#### I-1: The Type-I assignment is not separated from κ ≈ 1 Type II, and the earlier measurements are not addressed (F-01, F-02, F-03, F-05)

The paper presents DPE, specific-heat peaks and hysteresis as "strong, unified evidence" (F-02) and as "establishing" Type I (F-01, abstract), but its own conclusion only says "strongly suggest" (F-05). None of the three signatures gives κ or Hc(0) (Figs. 1–3), no magnetisation curve is shown and the intermediate state is not imaged, which [10] names as the direct proof. Three further points matter. (a) The earlier work [3] (full text opened) measured λ(0) = 0.38 µm on polycrystals against the calculated 27 nm of [10]; the introduction cites [3] for the earlier κ ≈ 1–2 but not for this measured length, and its "deep inside the Type-I regime" (B-05, Minor) uses only the calculation. (b) [3] found critical fields above its BCS Hc(0) (about 420 Oe at 0.5 K against 270 G, unannealed; about 335 Oe at 1 K against 190 G, annealed), read them as Hc2 and obtained κ ≥ 1.08 and κ ≥ 1.2. [10] (full text opened) plots single-crystal critical-field data taken from [4] (not opened), about 120 Oe at T/Tc = 0.5, below those of [3], and reads them as Hc in agreement with its calculation. The paper's own data reach only 1.77 K (Hc up to about 55 Oe), and a parabolic extrapolation gives Hc(0) ≈ 200 Oe, so neither reading is tested. If the low-temperature field of [3] is Hc2 and Hc is the BCS value, κ ≈ 1.1–1.25 (calculation as in [3], ±20%). (c) The three measurements read the same feature (the low-field transition) and each is explained by κ ≈ 1 (I-2 to I-4). What would resolve it is in section 8. The statements about the intermediate state (F-03) follow from I-2 to I-4.

#### I-2: The DPE peak is not shown to be the intermediate state (C-03)

The positive χ′ peaks (Fig. 1) are 11–21% of the full-screening amplitude, about 0.013 K wide at half height and 0.03–0.04 K at the base. An ideal ellipsoid with N ≈ 0.1 (stated dimensions) would give a window of about 20 mK and a peak about 50 times larger; the area under the peak, which does not depend on N, is 30–150 times smaller than the ideal value (calculation, recalled density). Slow or pinned domains can lower the amplitude, so this does not exclude the intermediate state, but the paper makes no comparison, shows no χ″, no field sweep at fixed T and no frequency or amplitude dependence. A weakly pinned superconductor with κ ≈ 1 has a positive dM/dH over its mixed state and so a positive χ′ too. The source [14] for DPE was not opened. What would resolve it: χ′(H), χ″ and frequency series, with M(H).

#### I-3: The specific-heat peaks are not shown to be latent heat (D-04, D-05)

The peaks in Fig. 2 are finite (10.6–11.0 and 15.9–16.6 mJ/mol K), sampled by 3–5 points, and the abstract's "divergent" and "C/T" do not match the figure (C(T)). No latent heat is extracted: L = T Vm Hc|dHc/dT|/4π gives about 1 mJ/mol (0.7–1.3) from the paper's own Hc(T) and a recalled molar volume, whereas the excess area read from the 20 Oe peak in Xtal1 is about 0.2–0.4 mJ/mol. The ratio of the in-field jump to the zero-field jump, 1.5 (Xtal1) and 1.7 (Xtal2), gives κ ≈ 1.0–1.1 for a second-order jump at Hc2 in Ginzburg–Landau theory (recalled result; ±20% on the ratio gives 0.9–1.3). The same formula gives an absolute jump of 5–9 mJ/mol K with the slope of [3] (176–200 Oe/K), near the 6.6 observed in Xtal1, but 3.6–5.1 with the slope of the paper's own transition lines (136–150 Oe/K), and Xtal2 (12) is reproduced by neither, so only the ratio is matched. The zero-field jumps differ by 1.6 between crystals and no γ is given (D-02). The H ∥ c plate has a large demagnetisation factor that the paper does not discuss. What would resolve it: latent heat from the peak areas against the Hc(T) value, with a relaxation analysis valid for a first-order transition.

#### I-4: The hysteresis is not separated from a field offset (E-02, E-03)

At 2.00 K and 1.90 K the up and down windows have similar widths (23 and 27 Oe; 52 and 54 Oe, each ±3) and their centres differ by about 8 Oe (Fig. 3, read from enlarged panels, ±2 Oe). Neither is centred on zero: the mean centres are about −6 and −7 Oe (±1.5), 30–40% of Hc at 2.00 K. The finite-field transitions in Fig. 1 also extrapolate to H = 0 at 2.154 K, 0.07 K above the zero-field Tc, which a linear Hc(T) of slope 136 Oe/K converts to about 9 Oe (±3; of opposite sign to the Fig. 3 offset, and it may partly reflect curvature of Hc(T)). A sweep-direction-dependent field offset gives about the same pattern as supercooling: the Hc(2.00 K) implied by Tc(0) and the Fig. 1 slope (12 Oe) matches the window half-widths of a pure offset, and the one implied by the slope of [3] (15–17 Oe) matches the supercooling reading, so the data cannot decide. The paper gives no field zero, sweep rate, crystal or orientation for Fig. 3, and the sentence names the wrong traversal ("superconducting-to-normal"). What would resolve it: the residual field in each sweep direction and a loop on a Pb or Sn reference.

## 4. Minor and cosmetic points

- A-02: phase purity by XRD is asserted and no pattern is shown. (Minor)
- B-03: the upper Fermi velocity, 9.1 × 10^7 cm/s, is not in [10] (3.7 × 10^5 and 6.5 × 10^5 m/s there); [4] and [11] were not read. (Minor)
- B-05: "deep inside the Type-I regime" rests on the calculation of [10] (κ = 0.12), which the paper presents as theoretical; the measured λ(0) of [3] is not mentioned there (see I-1). (Minor)
- B-04: Eq. (1) with the stated vF and Δ(0) = 1.764 kB Tc gives ξ0 = 244–597 nm, not 133–315 nm (the quoted range implies Δ(0)/kB Tc ≈ 3.2–3.3); [10] gives a single ξ(0) = 229 nm and κ = 0.12. (Minor)
- D-02: ΔC/γTc ≈ 1.2 is quoted without γ; with γ = 1.90 mJ/mol K² from [3] it is 1.1 for Xtal1 and 1.8 for Xtal2. (Minor)
- F-04, F-06: the YbSb2 original report (Zhao et al., arXiv:1202.4772) is not cited and gave κ and magnetisation isotherms alongside DPE; the PdTe2 classification is contested in the literature (abstracts of arXiv:1910.13773 and arXiv:2604.11047); [13] was not found in Crossref. (Minor)
- The Fig. 1 caption states fields to 100 Oe; curves stop at 55 Oe. The normal-state C in Fig. 3 (3.7–3.8 mJ/mol K) is about 15% below that in Fig. 2 (4.2–4.4). The Fig. 3 crystal and orientation are not stated. No uncertainty is given on any quantity. There is no data or code availability statement.
- "Dramatically exceeds" (D-03) describes a 20% rise in Xtal1. Reference [13] was not found in Crossref and [11] is an unpublished report; [8] has a Crossref record (PRB 113, 134529 (2026), "Topology driven magnetic memory of OsB2 surface states").

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

- [3] (full text): supports B-01 and B-02 (1.38, not 1.32, for the annealed jump). It also contains what the paper omits: λ(0) = 0.38 µm, Hc(0) from BCS against the measured field, and the Type-II conclusion.
- [10] (full text): supports κ = 0.12 and ξ = 229 nm, not the quoted ranges or the upper Fermi velocity; it names imaging of the intermediate state as the direct proof. Its Fig. 7 compares the calculated Hc(T) with single-crystal data from [4], not with the data of [3].
- [4], [5], [6], [12], [14] and background refs [1], [2], [7]: confirmed only at record level; [8] too (Crossref record found; DOI 10.1103/l3bd-c4my). [13] was not found in Crossref. [11] is not reachable. [9] was confirmed at the abstract level (a background statement).
- Opened but not cited by the paper: Zhao et al. (YbSb2, abstract), D. Singh et al. and Gupta et al. (PdTe2, abstracts).

## 7. Methods

Sound: in-plane geometry for the ac measurement; two crystals for specific heat; sharp transitions; scatter in keeping with the instruments. Gaps: no field calibration or zero and no sweep protocol (Topic 2), no χ″ or frequency series (Topic 3), no latent-heat analysis and an undiscussed large N for H ∥ c (Topic 4), unstated crystal for Fig. 3 (Topic 5), no κ, M(H) or imaging (Topic 6), no uncertainties (Topic 7), no data availability (Topic 8).

## 8. What would settle the open questions

Smallest set that would resolve I-1 to I-4: items 1 and 2.

1. M(H) at several temperatures on a crystal with H ∥ ab, corrected for demagnetisation, with Hc(T) and Hc2(T) down to well below 1.7 K, to be read against Hc(0) from the specific heat.
2. Imaging or μSR of the intermediate state on the same crystal, as [10] states for the direct proof.
3. The residual field in each sweep direction, and a loop on a Pb or Sn reference; the crystal, orientation and sweep protocol for Fig. 3.
4. Latent heat from the C(T) peak areas against −(T Vm/4π) Hc dHc/dT, with a relaxation analysis valid for a first-order transition; γ and ΔC for each crystal.
5. χ′ and χ″ against dc field at fixed T, frequency and amplitude series.
6. ρ(T) with RRR and the annealing history for each crystal, the XRD pattern, and κ from λ and ξ on these crystals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: DPE peak signals the intermediate state | established in part |
| D-04: field-induced crossover to a divergent first-order transition in C | established in part |
| E-02: hysteresis indicative of supercooling | established in part |
| F-01: evidence establishing OsB2 as a rare Type-I superconductor | established in part |
| F-02: strong, unified evidence for Type I | established in part |
| F-03: DPE, specific heat and hysteresis confirm an intermediate state and first-order transition | established in part |
| F-05: strongly suggests a rare binary Type-I superconductor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals grown by arc melting and Cu-B flux | 1 | Supported | none | Medium |
| A-02 | Phase purity confirmed by powder XRD | 1 | Unsupported | Minor | Medium |
| A-03 | dc field in the ab-plane minimises demagnetisation | 1 | Supported | none | Medium |
| A-04 | Two crystals used for specific heat | 1 | Supported | none | Medium |
| B-01 | Earlier assignment as low-κ Type II (κ ≈ 1–2) | 1 | Supported | none | Medium |
| B-02 | Earlier anomalies: reduced jump, Type-I-like M(H), concave Hc–T | 1 | Supported | none | Medium |
| B-03 | High Fermi velocities 3.71–9.1 × 10^7 cm/s | 1 | Partially Supported | Minor | Low |
| B-04 | ξ0 ≈ 133–315 nm and κ = 0.10–0.24 | 2 | Partially Supported | Minor | Medium |
| B-05 | Theory places OsB2 deep inside the Type-I regime | 2 | Partially Supported | Minor | Medium |
| C-01 | Sharp zero-field drop at Tc ≈ 2.1 K | 1 | Supported | none | High |
| C-02 | Positive χ′ peak below Tc in a dc field | 1 | Supported | none | Medium |
| C-03 | Pronounced DPE peak signals the intermediate state (headline) | 2 | Partially Supported | Major | Medium |
| C-04 | DPE observed in elemental Type-I superconductors [14] | 1 | Supported | none | Low |
| D-01 | Zero-field step at ≈ 2.1 K | 1 | Supported | none | High |
| D-02 | ΔC/γTc ≈ 1.2 at H = 0 | 1 | Partially Supported | Minor | Medium |
| D-03 | In-field peak exceeds the zero-field value | 1 | Supported | none | Medium |
| D-04 | Field-induced crossover to a divergent first-order transition (headline) | 2 | Partially Supported | Major | Medium |
| D-05 | Peaks confirm latent heat of a first-order transition | 2 | Unsupported | Major | Medium |
| E-01 | A clear hysteresis between field-up and field-down sweeps | 1 | Supported | none | Medium |
| E-02 | Hysteresis indicative of supercooling (headline) | 2 | Partially Supported | Major | Medium |
| E-03 | Hysteresis confirms supercooling | 2 | Partially Supported | Major | Medium |
| E-04 | Type-I superconductors show supercooling | 1 | Supported | none | Low |
| F-01 | Evidence establishing OsB2 as a rare Type-I superconductor (headline) | 3 | Partially Supported | Major | Medium |
| F-02 | Strong, unified evidence for Type I (headline) | 3 | Partially Supported | Major | Medium |
| F-03 | Confirms an intermediate state and first-order transition (headline) | 2 | Partially Supported | Major | Medium |
| F-04 | Observations similar to PdTe2 and YbSb2 | 1 | Partially Supported | Minor | Low |
| F-05 | Strongly suggests a rare binary Type-I superconductor (headline) | 2 | Partially Supported | Major | Medium |
| F-06 | Joins a small group of binary Type-I intermetallics | 1 | Partially Supported | Minor | Medium |

Counts: 12 Supported, 14 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severities: 9 Major, 7 Minor, 0 Critical.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Singh et al., PRB 76, 214510 (2007) [3] | full_text | confirmed |
| C-002 | Bekaert et al., PRB 94, 144506 (2016) [10] | full_text | confirmed |
| C-003 | Zhao et al., arXiv:1202.4772 (YbSb2), not cited by the paper | abstract | confirmed |
| C-004 | Leng et al., PRB 100, 224501 (2019) [12] | metadata | unverified |
| C-005 | D. Singh et al., arXiv:1910.13773 (PdTe2) | abstract | confirmed |
| C-006 | Gupta et al., arXiv:2604.11047 (PdTe2) | abstract | confirmed |
| C-007 | Hein and Falge, Phys. Rev. 123, 407 (1961) [14] | metadata | unverified |
| C-008 | Singh et al., PRB 82, 144532 (2010) [4] | metadata | unverified |
| C-009 | Gupta et al., arXiv:2610.26264 [9] | abstract | confirmed |
| C-010 | Suh et al., PRB 76, 144511 (2007) [5] | metadata | unverified |
| C-011 | J. Singh et al., PRB 97, 054506 (2018) [6] | metadata | unverified |
| C-012 | Gao, Wang, Chen, PRB 113, 075115 (2026) [13] | none | unverified |
| C-013 | Bekaert, Milošević, Partoens, Univ. Antwerp report (2015) [11] | none | unverified |
| C-014 | Mehta et al., PRB 113, 134529 (2026) [8] | metadata | unverified |
| C-015 | Bouquet et al., PRL 87, 047001 (2001) [1] | metadata | unverified |
| C-016 | Choi et al., Nature 418, 758 (2002) [2] | metadata | unverified |
| C-017 | Datta et al., J. Phys.: Condens. Matter 32, 315701 (2020) [7] | metadata | unverified |

**Citation verification: partial.** The statements resting on unverified sources are: the upper Fermi velocity and the ξ0 and κ ranges (B-03, B-04; [4], [11] not read); the DPE statement of [14] (C-04, Low confidence); the analogues [12] and [13] (F-04, F-06); the single-crystal critical-field data of [4] as plotted in [10] (I-1). Several steps in this review rest on recalled results with no source opened: the Ginzburg–Landau jump at Hc2 (D-04), the remanent field of a superconducting magnet (E-02), and the molar volume and density from recalled lattice parameters (A-03, D-04, C-03). None of the Major findings rests on these alone: each rests on what is absent from the paper or on [3] and [10], which were opened.

## Appendix C: Limits of this review

- Refs. [4], [5], [6], [12], [14] were confirmed only at record level, as was [8]; [13] was not found; [11] is not reachable. [3] and [10] were read in their arXiv versions, which may differ from the published ones.
- No supplementary material exists. The figures were read from enlarged panels; Fig. 1 is a low-resolution raster (about 166 ppi), so its values are read to about ±0.005 K and ±0.1 × 10^-3 cm³/g, and Fig. 2 and 3 points to ±0.2 mJ/mol K and ±2 Oe.
- Several estimates use recalled lattice parameters (molar volume 16.5 cm³/mol, density 12.8 g/cm³; the demagnetisation factor N ≈ 0.1 comes from the stated dimensions) and recalled textbook results; they are order-of-magnitude checks, uncertain to ±20% or more, and are marked as such where used.
- The remanent-field behaviour of a PPMS magnet at low field is recalled; its source (the manufacturer's note) was not reachable.
- The review did not look up the authors or earlier reviews of this paper.
