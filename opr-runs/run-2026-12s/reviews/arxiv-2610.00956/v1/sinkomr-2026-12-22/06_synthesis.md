# Review of "Hydrogen plasma-assisted atomic layer epitaxy of superconducting titanium nitride"

| | |
|---|---|
| Paper | arXiv:2610.00956v1 |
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

The paper grows TiN on c-plane sapphire by ALD with a H2 plasma step and reports oriented, twinned films that superconduct at 2.2 K, with L_K = 15 pH/sq and ξ = 14.6 nm. The oriented epitaxy, twinning, Tc and the derived transport numbers largely hold. The claim that the H2 plasma step suppresses impurities is not tested: there is no film without the step and no carbon measurement. Several structural and purity statements go further than the data, and the quoted crystal coherence lengths are about 2.4 times what the plotted peak widths give.

**In plain language.** The team made a thin superconducting film whose crystals line up with the sapphire underneath. They say a hydrogen plasma step keeps it clean, but they did not compare with a film made without it. The film superconducts at a lower temperature than comparable films reported by others, which the paper does not discuss.

## 2. What the paper establishes

- An oriented (111) fcc TiN film on sapphire with two twin variants (A-01, B-01, B-02, B-03, B-05); thickness 42.9 nm (B-11).
- Superconductivity at 2.2 K (C-01), L_K of about 14-15 pH/sq as a BCS estimate (C-04, C-05), type II with linear Hc2 near Tc (C-06, C-07), ξ(0) near 15 nm (C-09), D ≈ 1.2 cm²/s and l ≈ 0.5 nm (C-10, C-12). D agrees between the Einstein relation and the Hc2 slope, a useful internal check.
- Surface oxide on air-exposed TiN, partly removed by sputtering, with a metallic TiN response beneath (D-01, D-02, D-04, D-07).
- One recipe gives ordered superconducting TiN (E-02); the Bloch-Grüneisen description of R(T) holds (C-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No test that the H2 plasma step suppresses impurities (A-02)

The abstract says the step is used to suppress precursor-derived impurities, and p. 4 names carbon. No film without the step is shown, no carbon spectrum or content appears, and oxygen is still seen after sputtering (Fig. 3f). Ref. 33, cited for the effect, could not be read, and it could not measure these films. What stands is that the step was included with that purpose and that films grown with the cycle are oriented and superconducting; the other headline results do not depend on the attribution. A with/without comparison with quantified C, O and H would settle it.

#### I-2: Crystal coherence length and its match to ξ (B-09, C-14)

With D = 2πK/Δq and K = 0.9, the quoted 14.9-19.5 nm need widths of 0.29-0.38 nm^-1. Fig. 1a shows about 0.70-0.90 nm^-1 (measured on the embedded figure image, ±0.15), giving about 6-8 nm (B-09, confidence Medium: unshown cuts might be narrower). Geometric broadening could make the true length larger, though an estimate of the footprint term alone does not close the gap. "Comparable" survives only as same order of magnitude (C-14). Tabulated widths and the instrumental resolution would settle it.

#### I-3: Depth reach of the X-ray data and order at the interface (B-04, B-06, B-07)

The stated α = 0.28° is at or slightly below the critical angle computed for TiN at 1.34 Å (0.283-0.290°, optical constants from XrayDB [C-014]). The estimated intensity depth is about 8-11 nm of 43 nm, rising to 25-32 nm at 0.30°; the result is very sensitive to the angle. Figure S2 was not supplied. Orientational order is shown (narrower B-06); interface order is not (B-07).

#### I-4: Hydrogen, oxygen and stoichiometry (B-12, B-13, D-05, D-06)

One SLD 4.7% below theory can be H (about 3.6 at.%), N vacancies, O on N sites (up to about 8%) or porosity, so it does not show stoichiometry (B-12, a Minor finding: the paper only suggests it, p. 7) and bounds H only if nothing else acts (B-13). TEY reaches about 10 nm with no detection limit, XPS about 1.4 nm, and there is no depth profile (D-05, D-06). Established: no distinct oxide features near the surface after sputtering, and reflectometry consistent with at most a few percent H. ERDA or SIMS profiles would settle it.

#### I-5: Comparison with other TiN films and fitness for quantum circuits (E-01, E-03)

Tc = 2.2 K is well below 4.05 K at 49.8 nm [C-001] and 4.35 K near 40 nm [C-002] in ALD films, and about 3.8 K in a 100 nm sputtered film [C-003]. The higher L_K follows mainly from this low Tc. The paper does not discuss it. No microwave loss is measured, so suitability for cryogenic quantum technology is untested.

## 4. Minor and cosmetic points

- Printed ξ0 formula has an extra Tc and wrong dimensions (C-08).
- The dirty-limit check uses no GL prefactor; with it ξ = 12.8 nm (C-11).
- RRR 1.11 matches one sputtered study that itself calls it small (C-03).
- Orientation sentence is garbled; quoted azimuthal angles sit 1.6-4.4° above cubic values (B-08).
- "Lower limit of ~15 nm" follows "upper limit" without reasoning (B-10).
- H-induced core-level shifts rest on works on RuO2, Ti-H and GaN (D-03).
- A single scattering length density does not show stoichiometry (B-12).
- "Decoupled" order and disorder is not tested (C-13); efficiency gain and nm control are not shown (A-03, A-04).
- Hc2 data extrapolate to about 2.37 K against Tc = 2.2 K, and 1.50 T at 0.55 K exceeds the estimated Hc2(0) = 1.46 T (C-01, C-09).
- "Base pressor", "plamsa", "loffe-Regel", N(E_F) called carrier concentration, ρ called conductivity.

## 6. References

Refs 28 and 41 support their Tc values; ref. 28 supports the L_K comparison; ref. 41 gave no L_K that was found. Ref. 40 (a 100 nm sputtered film) supports the RRR comparison only in part. Ref. 42 supports the method but not the printed formula. Refs 44-46 do not concern TiN (abstracts). Ref. 33 was not read.

## 7. Methods

GIWAXS identifies phase, orientation and twins soundly; widths and probe depth are the weak points. Reflectometry gives a sound thickness but not composition. Spectroscopy shows surface oxide but lacks carbon, quantification and depth. Transport curves are shown and mostly recompute, without criteria or uncertainties. There is no control, sample count, supplement or data statement.

## 8. What would settle the open questions

1. Films with and without the H2 plasma step, with C, O, H depth profiles (SIMS or ERDA). This resolves I-1.
2. Peak-width table with instrumental resolution; incidence-angle series or Figure S2.
3. Cross-sectional STEM of the interface.
4. Tc against composition, with a comparison table.
5. Resonator internal quality factor.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial superconducting TiN | established |
| B-03: twinned discrete domains | established |
| B-06: minimal long-range disorder | established in part |
| B-13: no substantial hydrogen | established in part |
| D-06: negligible oxygen throughout | established in part |
| C-01: Tc 2.2 K | established |
| C-04: L_K 15 pH/sq | established |
| C-09: ξ 14.6 nm | established |
| C-14: ξ comparable to crystal coherence length | established in part |
| E-02: route to ordered TiN epitaxy | established |
| E-03: suitable for cryogenic quantum technologies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | epitaxial superconducting TiN | 2 | Supported | none | High |
| A-02 | H2 plasma suppresses impurities | 2 | Unsupported | Major | High |
| A-03 | nm-resolution thickness control | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | plasma sequence enhances reaction | 2 | Unsupported | Minor | High |
| B-01 | fcc Bragg peaks | 1 | Supported | none | High |
| B-02 | lattice parameter | 1 | Supported | none | High |
| B-03 | twinned domains | 1 | Supported | none | High |
| B-04 | probing the full thickness | 1 | Unsupported | Major | Medium |
| B-05 | discrete spots, coherent epitaxy | 2 | Supported | none | Medium |
| B-06 | minimal long-range disorder | 2 | Partially Supported | Major | Medium |
| B-07 | interface order | 2 | Unsupported | Major | Medium |
| B-08 | orientation relationship | 1 | Partially Supported | Minor | Medium |
| B-09 | crystal coherence length values | 1 | Contradicted | Major | Medium |
| B-10 | CCL as size limit | 1 | Unsupported | Minor | Medium |
| B-11 | film thickness | 1 | Supported | none | Medium |
| B-12 | stoichiometry from SLD | 2 | Unsupported | Minor | High |
| B-13 | no substantial hydrogen | 2 | Partially Supported | Major | Medium |
| C-01 | Tc | 1 | Supported | none | High |
| C-02 | Bloch-Grüneisen | 1 | Supported | none | Medium |
| C-03 | RRR comparison | 1 | Partially Supported | Minor | High |
| C-04 | kinetic inductance value | 1 | Supported | none | Medium |
| C-05 | L_K against ALD TiN | 1 | Supported | none | Medium |
| C-06 | type II | 1 | Supported | none | Medium |
| C-07 | Hc2 linear near Tc | 1 | Supported | none | High |
| C-08 | printed GL formula | 1 | Contradicted | Minor | High |
| C-09 | coherence length value | 1 | Supported | none | Medium |
| C-10 | diffusion constant | 1 | Supported | none | Medium |
| C-11 | dirty-limit self-consistency | 1 | Partially Supported | Minor | High |
| C-12 | mean free path, Ioffe-Regel | 1 | Supported | none | Medium |
| C-13 | order and disorder decoupled | 2 | Partially Supported | Minor | Medium |
| C-14 | ξ comparable to CCL | 2 | Partially Supported | Major | Medium |
| D-01 | as-introduced oxide | 1 | Supported | none | High |
| D-02 | sputtering reduces oxide | 1 | Supported | none | High |
| D-03 | H-induced surface shifts | 2 | Unsupported | Minor | Medium |
| D-04 | band bending excluded | 1 | Supported | none | High |
| D-05 | oxygen confined to surface | 2 | Unsupported | Major | Medium |
| D-06 | negligible oxygen throughout | 2 | Partially Supported | Major | High |
| D-07 | unoxidised TiN beneath | 1 | Supported | none | Medium |
| E-01 | favourable transport properties | 2 | Partially Supported | Major | High |
| E-02 | route to ordered epitaxy | 2 | Supported | none | Medium |
| E-03 | suitability for quantum technologies | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shearrow et al., ref. 28 | full_text | confirmed |
| C-002 | Femi-Oyetoro et al., ref. 41 | full_text | confirmed |
| C-003 | Gao et al., ref. 40 | full_text | confirmed |
| C-004 | Takiguchi et al., ref. 42 | full_text | confirmed |
| C-005 | Jiang et al., ref. 33 | metadata | unverified |
| C-006 | Zhang et al., ref. 43 | abstract | confirmed |
| C-007 | Knapp et al., ref. 44 | abstract | confirmed |
| C-008 | Billeter et al., ref. 45 | abstract | confirmed |
| C-009 | Lymperakis et al., ref. 46 | abstract | confirmed |
| C-010 | Triestram and Polfus, ref. 38 | abstract | confirmed |
| C-011 | Guasco et al., ref. 39 | abstract | confirmed |
| C-012 | Smilgies, ref. 37 | abstract | confirmed |
| C-013 | Chen et al., ref. 47 | abstract | confirmed |
| C-014 | XrayDB (optical constants, added in Phase 7) | full_text | confirmed |

Checklist benchmarks from the method's cards (not used as evidence for any verdict) are not listed.

## Appendix C: Limits of this review

Supplementary figures, section and fit tables were not available. Ref. 33 was not read. Refs 37-39, 43-47 were read as abstracts only. NIST and Europe PMC hosts were not reachable; the X-ray optical constants come from the XrayDB package. Peak widths and Hc2 points were read from figures. No raw data are available. Most other references were not record-checked.
