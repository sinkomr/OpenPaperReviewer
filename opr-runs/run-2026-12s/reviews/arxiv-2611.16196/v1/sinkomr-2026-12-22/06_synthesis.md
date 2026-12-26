# Review of "Evidence of anisotropic surface state residual loss in UTe2 amid isotropic low-energy excitations"

| | |
|---|---|
| Paper | arXiv:2611.16196v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports microwave surface impedance of two CVT and two MSF UTe2 crystals over many cavity modes, and finds that the low-temperature exponents of λ(T) and Rs(T) are near 2 with no strong dependence on current direction, while the residual loss varies with direction. The exponent results largely stand: no large directional anisotropy is seen, and independent axis-resolved work agrees. The residual-loss pattern is weaker than stated, and nothing in the paper shows that the loss comes from surface states. That attribution, carried by the title, is the main problem. Two smaller errors also need fixing: Table I disagrees with Fig. 2a for one data set, and the universal line-nodal benchmark is about three times too large.

**In plain language.** The authors measured how a superconductor, UTe2, absorbs microwaves along different directions. The way its behaviour changes with temperature looks much the same in all directions, and that finding is reasonably solid. How much it absorbs near absolute zero does differ between measurements, but the pattern is less clear than described, and the experiment cannot tell whether the absorption happens at special surface states.

## 2. What the paper establishes

- Surface impedance for many modes on MSF and CVT crystals, including one crystal re-mounted in three orientations (A-01, A-02).
- For most modes the exponents of λ(T) and Rs(T) are similar (B-01) and show no large dependence on the estimated current direction (B-03); their similarity plausibly reflects a common origin (B-06).
- σ1 falls below Tc in typical modes (A-06), and the enhanced-σ1 modes overlap the high-loss region (C-07); a monotonic σ1 rise had been seen earlier (C-10).
- Exponent outliers do not coincide with high loss (C-06).
- The low-temperature resistivity fits follow the data at the plotted scale (A-07).
- Over all modes the exponents cluster near 2 (B-02).
- Literature statements and comparison values check out (D-05, E-03, E-04, E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The surface-state origin of the residual loss is not shown (D-04)

No measurement or calculation separates surface from bulk loss. Every microwave loss measurement samples a penetration depth below the surface, so this does not by itself point to surface states. The body offers the idea only as "could possibly indicate" and "conceivable" (Sec. III, IV). Damaged or oxidised surfaces (the CVT crystals were polished, the MSF crystals scraped), disorder, bulk nodal quasiparticles and calibration error are open. Resolution: residual loss against surface-to-volume ratio or controlled surface treatment on one batch, with a quantitative surface-state prediction; or a title that says anisotropic residual loss.

### 3.2 Major

#### I-2: The anisotropy and its arc are not established at the stated strength (C-01, C-02, C-08, A-04)

Fig. 3 does show a broad trend: modes with little c-axis weight are low, and high values occur at larger w_c. But only of order ten modes exceed about 10 Ω ps², CVT B39 points read low next to much higher sample-28 and B40 points at similar weights, and no R0 uncertainties are given. The "arc" is a hand-drawn arrow over sparse points; a linear sum of axis losses cannot peak in the interior of the triangle, and no other mixing model is given. The geometry factor G is fitted together with the weights, and for the MSF samples ρ_a and ρ_b are nearly equal at low temperature (computed from Table II), so a/b weights are weakly constrained. In the normal-state comparison (Fig. 5), ρeff is fixed by the fit, so it cannot exclude a calibration origin. Resolution: Q(Tc)/Q0 (independent of G) on the triangle; per-mode G, w_i and R0 with covariances; sample-resolved maps; a fit against a linear model; refits with perturbed resistivity inputs.

#### I-3: The single-node-pair exclusion needs a composite model and a surface-state caveat (D-01)

Mixed-direction Δλ is dominated at low T by the T² part, so many composite modes near α = 2 are expected even for one node pair; the paper's counting argument omits this. The data still disfavour a bulk-only single pair through modes with one weight near zero and through axis-resolved work. But the paper's own preferred reference (Wu et al.) finds that surface states give T² terms in both orientations computed for a single Weyl pair, so the exclusion holds only without them. Resolution: forward-model composite α for each gap structure, with and without surface terms.

#### I-4: A preference for Weyl superconductivity is not demonstrated (D-07)

No competing state is modelled. The cited prediction is a polarisation-dependent loss tied to one node axis, evaluated in a model where absorption far below the gap is small; it does not produce an interior arc. Recent tunnelling work concludes a non-chiral state. Weyl superconductivity remains a possibility, as the abstract words it.

## 4. Minor and cosmetic points

- **Table I disagrees with Fig. 2a (B-04).** Table I gives α = 1.36 ± 0.47 for sample 28 (a) and 1.44 ± 0.50 for sample 28 aggregate, but the corresponding red points in Fig. 2a centre near 2 (marker pixels in the inset: median about 2.0, mean about 2.1, ±0.2). Recompute the table from the plotted values and state mode counts.
- **The line-nodal benchmark is too large by π (C-05).** Durst and Lee, Eq. 3.11, gives σ00 = ħ/(πΔµ0λ²) and R0 = µ0ω²λħ/(2πΔ). With Δ = 0.29 meV and λ = 1.5 µm: σ00 ≈ 0.26 µΩ⁻¹ m⁻¹, R0 ≈ 2.7 mΩ at 10 GHz, R0/ω² ≈ 0.68 Ω ps², against the printed 8.4 mΩ and 2.1 Ω ps². The same form appears in Ref. [31]. Fig. 3's mark and Fig. 6b's plane need the same correction.
- The added loss-magnitude argument against line nodes is not established: it uses that benchmark and ignores current direction relative to the nodes (D-02). Some modes remain below the corrected value, and the exponent argument stands separately.
- No aggregate exponent over all modes is quoted; CVT sample means (about 1.7) sit below 2 (B-02).
- Coverage of weight space is uneven, with many points pinned to edges (A-03).
- The reactance peak "in all of our data" is shown for one mode (A-05).
- TLS evidence covers one mode and not sample-borne TLS (A-08).
- "Openly available" data with no location (A-09).
- α and αR are not "practically equivalent" for 28a and 23B; spread is used as uncertainty of the mean (B-05).
- No plot supports the absence of frequency dependence of R0/ω² (C-03); R0 is not "almost directly" raw (C-04).
- The c-corner ρeff reads about 50% above the dc value (C-09).
- The arguments against strong scattering use RRR of other crystals (D-03).
- Ref. [54] is stated more broadly than it reads on disorder (D-06).
- Ref. [30] reports a 3D pocket, yet is cited for a quasi-2D surface (E-01). Only Ref. [14] of [14, 23, 24] supports B3u + Au (E-02).
- Ref. [29] volume is 15, not 7. Ref. [14] lacks its article number. Figure 3 uses left triangles for both 23B and 28 (a), so they cannot be told apart by shape. The PDF is dated February 2025 although it cites 2026 work.

## 6. References

Refs. [31], [14], [13], [11] and [51] support their uses. Ref. [54] supports the isotropic-exponent statement and supports the disorder statement in part. Refs. [23] and [24] do not support the B3u + Au statement. Ref. [30] supports in part. Ref. [48] was read only as an abstract; the formula was checked against Durst and Lee. Ref. [26] was read only as an abstract.

## 7. Methods

The multimode approach and the three remountings of one crystal give unusual directional coverage, and per-mode exponent error bars are shown. The empty-resonator power study is a useful control. Gaps: unlisted calibration parameters and their errors, resistivity input from other crystals with near-degenerate a and b components, unstated fit windows, no R0 uncertainties, no surface-versus-bulk test, and no data location.

## 8. What would settle the open questions

1. Surface-preparation or size-dependence study of R0 on one batch, with a quantitative surface-state prediction (resolves the Critical finding; smallest set, together with softening the title if not done).
2. Per-mode table of G, X0, w_i, R0, α with covariances; refits with perturbed ρ_i.
3. Recomputed Table I with mode counts.
4. Corrected universal-loss value in Sec. II B, Fig. 3 and Fig. 6b.
5. Composite forward models of α and R0 for candidate gap structures, bulk and surface.
6. A data repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: similar λ and Rs power laws | established |
| B-02: quadratic in aggregate | established |
| B-03: no directional dependence of exponents | established |
| C-01: distinct, systematic residual-loss anisotropy | established in part |
| D-01: inconsistent with a single point-node pair | established in part |
| D-04: surface-state residual loss | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | samples and orientations | 1 | Supported |  | High |
| A-02 | 31 to 130 modes | 1 | Supported |  | Medium |
| A-03 | coverage of weight space | 2 | Partially Supported | Minor | High |
| A-04 | induced-current weights from the resistivity tensor | 2 | Partially Supported | Major | Medium |
| A-05 | reactance peak in all data | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | σ1 falls below Tc | 1 | Supported |  | High |
| A-07 | quadratic low-T resistivity | 1 | Supported |  | Medium |
| A-08 | TLS loss unlikely | 2 | Partially Supported | Minor | Medium |
| A-09 | data openly available | 1 | Unsupported | Minor | High |
| B-01 | similar power laws in λ and Rs | 2 | Supported |  | Medium |
| B-02 | quadratic in aggregate | 2 | Supported |  | Medium |
| B-03 | no dependence on current direction | 2 | Supported |  | Medium |
| B-04 | the 28 aggregate and 28a exponents in Table I | 2 | Contradicted | Minor | Medium |
| B-05 | α and αR practically equivalent | 1 | Partially Supported | Minor | Medium |
| B-06 | common phenomenon | 2 | Supported |  | Medium |
| C-01 | distinct and systematic anisotropy | 3 | Partially Supported | Major | Medium |
| C-02 | arc of large loss | 3 | Unsupported | Major | Medium |
| C-03 | no frequency dependence of R0/ω² | 1 | Cannot Evaluate | Minor | High |
| C-04 | R0 relies almost directly on raw data | 2 | Partially Supported | Minor | High |
| C-05 | universal line-nodal value | 1 | Contradicted | Minor | High |
| C-06 | arc not correlated with exponent outliers | 2 | Supported |  | Medium |
| C-07 | loss and σ1 enhancement share a region | 2 | Supported |  | Medium |
| C-08 | superconducting-state phenomenon, unlike normal loss | 2 | Partially Supported | Major | Medium |
| C-09 | ρeff corner values agree with dc | 2 | Partially Supported | Minor | Medium |
| C-10 | exceptional σ1 also seen earlier | 1 | Supported |  | High |
| D-01 | not a single pair of point nodes | 2 | Partially Supported | Major | Medium |
| D-02 | line nodes unlikely from loss magnitude | 2 | Unsupported | Minor | Medium |
| D-03 | against strong scattering | 2 | Partially Supported | Minor | Medium |
| D-04 | surface-state origin of the residual loss | 3 | Unsupported | Critical | Medium |
| D-05 | Ref. [54] predicts isotropic α = 2 | 2 | Supported |  | Medium |
| D-06 | Ref. [54] predicts zero-temperature loss robust to disorder | 2 | Partially Supported | Minor | Medium |
| D-07 | more consistent with Weyl superconductivity | 3 | Unsupported | Major | Medium |
| E-01 | quasi-2D Fermi surface | 1 | Partially Supported | Minor | Medium |
| E-02 | B3u + Au from magnetic screening | 1 | Partially Supported | Minor | High |
| E-03 | PrOs4Sb12 multidomains | 1 | Supported |  | High |
| E-04 | comparison values in Table I | 1 | Supported |  | High |
| E-05 | zero-energy Andreev peak on (0-11) | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Carlton-Jones et al. (2025) | full_text | confirmed |
| C-002 | A. C. Durst and P. A. Lee et al. (2000) | full_text | confirmed |
| C-003 | T. C. Wu et al. (2021) | full_text | confirmed |
| C-004 | K. Ishihara et al. (2023) | full_text | confirmed |
| C-005 | S. Bae et al. (2021) | full_text | confirmed |
| C-006 | Q. Gu et al. (2025) | full_text | confirmed |
| C-007 | Y. Iguchi et al. (2023) | full_text | confirmed |
| C-008 | S. Kamat et al. (2026) | full_text | confirmed |
| C-009 | A. G. Eaton et al. (2024) | abstract | confirmed |
| C-010 | C. Broyles et al. (2023) | abstract | confirmed |
| C-011 | E. E. M. Chia et al. (2003) | full_text | confirmed |
| C-012 | H. Christiansen et al. (2025) | abstract | confirmed |
| C-013 | P. J. Hirschfeld et al. (1993) | abstract | unverified |

## Appendix C: Limits of this review

- No raw data or per-mode values are available; values from figures were read from raster images (about ±0.2 in α; colour-coded R0/ω² about ±3 Ω ps²). Mode counts were not counted exactly.
- The fit of Eq. A1 was not reproduced; the degeneracy statement follows from Table II alone, and the dominance-of-T² numbers from a stated toy model with equal weights per temperature point.
- Hirschfeld et al. (1993), Eaton, Broyles and Christiansen were read as abstracts only; arXiv versions, not publisher versions, were read for several sources.
- Several introductory references were not opened.
- The benchmark correction uses the bare (no vertex or Fermi-liquid correction) d-wave result.
