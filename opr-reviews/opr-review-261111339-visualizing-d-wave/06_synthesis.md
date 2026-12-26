# Review of "Visualizing d-wave pairing symmetry at the atomic scale in a cuprate high-Tc superconductor by Josephson tunneling"

| | |
|---|---|
| Paper | arXiv:2611.11339, version v1 (8 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses scanning Josephson tunnelling microscopy with a Pb-coated (s-wave) tip on optimally doped Bi-2223 at ~0.1 K and reports that the Cooper-pair (Josephson) signal is present above the O sites of the buried CuO2 plane and nearly absent above Cu sites and plaquette centres, the pattern a published Wannier-function theory (ref. 25) predicts for an s-wave tip on a d-wave superconductor. What holds: the Josephson nature of the signal, a large intra-unit-cell contrast between the positions labelled O and those labelled Cu/hollow in three fields of view and one map, the control showing that gap magnitudes do not vary enough to explain it, and the qualitative match with the theory (C-01, C-02, D-04, E-05). What holds only in narrower form: the "vanishing along the diagonals" (shown in one ~1.5 nm map, unquantified), the conclusion that this is atomic-scale evidence for d-wave pairing, and the claim that SJTM is thereby established as a general pairing-symmetry probe (C-03, E-06, F-01). The single most important reason is that the near-zero signal is not quantified against a noise floor and is not tested against setpoint or tip variation, so the evidence is characteristic of d-wave pairing but does not exclude non-symmetry explanations or bound an s-wave component.

**In plain language.** The authors used a microscope tip made of an ordinary superconductor to measure how easily pairs of electrons tunnel into a copper-oxide superconductor, atom by atom. Pairs tunnelled readily above oxygen atoms and hardly at all above copper atoms and the centres between them, which is the fingerprint theory predicts for the "d-wave" pairing long believed to occur in these materials. The data shown support that picture, but they come from a few very small areas with one tip, and the "almost zero" signal is not measured precisely, so the result is strong suggestive evidence rather than a decisive test.

## 2. What the paper establishes

- **The tip and the Josephson signal (B-01 to B-07).** The Pb tip is well characterized on a Pb film: SIS spectra, gJ ∝ GN², uniform Josephson signal along a line, and photon-assisted side peaks matching a 2.7 mm tip (27.8 GHz recomputed against 27.9 GHz stated). On Bi-2223 the zero-bias peak with negative flanks and the finite-bias current extrema are the standard phase-diffusive Josephson signature [C-005], [C-006], and Im ∝ gJ (Fig. 2f). The uniform signal on Pb (ED Fig. 2) is a useful null: this kind of tip does not by itself create atomic-scale Josephson contrast.
- **A large intra-unit-cell modulation (C-01).** All 13 spectra at positions labelled O show a 10–16 nS zero-bias peak; the 14 at Cu and hollow positions show none above ~±1 nS (Fig. 3, ED Figs 3–4). The Fig. 4 map (pixel pitch ~0.038 nm, confirmed) shows bright spots on the O sublattice of the overlaid lattice (C-02).
- **Gap variation does not explain it (D-01 to D-04).** Gap maps vary by ~2 % (recomputed consistent with the stated means) and site-averaged quasiparticle spectra are indistinguishable at the three site types; a 2 % gap change would change gJ by ~4 %, not an order of magnitude.
- **The theory is correctly applied (E-01 to E-05).** The symmetry argument that Ic vanishes on the diagonal mirror lines of an ideal d-wave crystal is correct, and ref. 25 (opened in full) does predict the O-site maximum and Cu-site zero [C-001]. Among simple pairing symmetries only dx²−y² gives this pattern; an s-wave component would put signal above Cu.
- **Characterization (A-02 to A-05).** Supermodulation, two-gap spectra and gap values agree with earlier STM on OPT Bi-2223 [C-003], [C-004].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The "vanishing along the diagonals" is shown narrowly and not quantified (C-03).** The near-zero signal is shown at 14 point positions in three ~1.6 nm fields and along one marked diagonal in a single 1.51 × 1.17 nm map; no Cu/O ratio, noise floor or line profile is given (Fig. 3, Fig. 4; Topic 4). From the figures the gJ ratio is below about 0.1, which bounds Ic at Cu sites to about a third of the O value; the paper states no bound. In Fig. 4b some moderately bright pixels lie within ~0.08 nm of the marked diagonal, and the O-site intensities vary by a factor of two or more, which the model does not predict (E-05). Resolution: larger maps with line profiles across all diagonals and a quantified contrast with its noise floor.

**M2. The d-wave conclusion lacks setpoint, tip and registration controls (E-06; Topics 2, 3, 6).** All Josephson data use a constant-current setpoint inside the sample gap (±7 mV, 4 nA), without setpoint variation or RN normalization as used in SJTM pair-density imaging [C-008]. Ref. 25 predicts the quasiparticle LDOS to peak near Cu [C-001], so feedback would hold the tip farther away there, reducing the pair signal for reasons other than symmetry; ED Fig. 6 (different tip, 150 mV setpoint) limits but does not remove this. Only one tip condition is reported, and how the Cu/O/hollow positions were registered is not described (in Fig. 3a the lattice is not clearly resolved and marker spacings deviate by 10–25 % from the lattice). The strongest replies available from the paper (suppression also at hollow sites; full O sublattice in Fig. 4; uniform Pb control) make these alternatives unlikely to produce the whole pattern, which is why the claim stands in part. Resolution: the Fig. 3 measurement at two or three setpoints and with a second tip, or an Ic RN map, with the registration procedure stated.

**M3. "Establish SJTM as a powerful approach … for unconventional superconductors" (F-01).** One compound of already-known symmetry, plus an s-wave Pb null, is a promising demonstration, not establishment for unconventional superconductors generally. The supporting preprint (ref. 23) shares authors, is unrefereed, and describes its own main result as "consistent with" d-wave [C-002].

## 4. Minor and cosmetic points

- A-01: "optimally doped" is asserted; no Tc or doping measurement of the crystal is reported (gap values agree with ref. 26's OPT sample [C-003]).
- C-05: "demonstrating that our observations are reliable" rests on two further small fields, apparently with the same tip and crystal; the number of tips, cleaves and fields is not stated. ED Fig. 3a markers cluster around a dark topographic depression that is not commented on; ref. 25 predicts that impurities make Ic non-zero above nearby Cu sites [C-001].
- F-02: ref. 23 is described as having "demonstrated" the capability; it is a recent preprint that frames its main result as "consistent with".
- B-04: gJ ∝ GN² is shown on Pb but not on Bi-2223; the Iset values of the Fig. 2 curves are not listed.
- No uncertainties on Δ1, Δ2, Δtip or ν0 (A-04, B-02).
- Fig. 5 is a schematic; no calculation for Bi-2223 or the experimental tip height is shown (E-05).
- The term "symmetry-enforced" (E-03) holds for an ideal tetragonal crystal; orthorhombicity, supermodulation and defects in Bi-2223 break the symmetry weakly and are not discussed.
- Uncited relevant work: atomic-scale electron-pair (Josephson) STM imaging in Bi-2212 by O'Mahony et al., PNAS 2022 [C-022].
- Data available only on request (Topic 7).
- D-05 (cosmetic): ED Fig. 6 caption calls Cu sites "blue"; the plot shows them in yellow.
- Cosmetic typos: "hase been" (p. 2), "signals at be detected" (p. 3), "These leads to" (p. 8), "refection" (Fig. 5 caption).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All six deep-dive references were read in full (as arXiv versions). Ref. 25 (Choubey & Hirschfeld) supports every use the paper makes of it; the O-site maximum it predicts was computed for Bi-2212 with a point tip and is applied to Bi-2223 qualitatively [C-001]. Ref. 23 supports in part: it is a preprint from an overlapping author group whose main claim is "consistent with" d-wave, cited as having "demonstrated" the capability; it also reports the same O-site pattern on Bi-2212 [C-002]. Refs 26 and 27 support the two-gap comparison and fitting method [C-003], [C-004]. Refs 13 and 15 support the phase-diffusive regime and Ic² scaling [C-005], [C-006]. Motivation references 2, 4–12 were checked at abstract level and support their statements [C-010]–[C-019]. All 31 references with identifiers matched their bibliographic records; none carries a notice.

## 7. Methods

Sound: tip preparation and calibration on Pb, including an s-wave null (Topic 1); gap extraction and the gap-variation control (Topic 5). Gaps: no setpoint variation or RN normalization (Topic 2); lattice registration undocumented (Topic 3); no quantified contrast, noise floor or counts of fields, tips and cleaves (Topic 4); one crystal, no Tc, one tip condition (Topic 6); data on request only (Topic 7).

## 8. What would settle the open questions

1. A Josephson map over several nm with the O-site and Cu/hollow-site gJ (or Im) averages, their standard errors and the noise floor, and line profiles across all diagonals (settles M1 and bounds any s-wave admixture).
2. The site-resolved measurement repeated at two or three setpoints, or an Ic RN map with RN measured at each pixel as in ref. 17 (settles the setpoint alternative in M2).
3. The same measurement with a second, independently prepared Pb tip, and the number of tips, cleaves and fields stated (M2, C-05).
4. A description of the lattice registration with its uncertainty (M2).
5. gJ versus GN² on Bi-2223 (B-04).
6. A Tc measurement of the crystal (A-01).

No finding is Critical, so no smallest set for Critical findings is needed; items 1 and 2 address the two Major findings on the observation and its interpretation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: pronounced intra-unit-cell modulation of the Josephson signal | established |
| C-02: distinct Josephson signal above O sites | established |
| C-03: signal nearly vanishes along Cu-plaquette diagonals incl. Cu and hollow sites | established in part |
| D-04: gap variations do not explain the contrast | established |
| E-05: pattern agrees with the s-wave-tip/d-wave theory | established |
| E-06: atomic-scale real-space evidence for d-wave pairing in OPT Bi-2223 | established in part |
| F-01: establishes SJTM as a powerful approach for unconventional superconductors | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal is optimally doped | 1 | Partially Supported | Minor | Medium |
| A-02 | Supermodulation ~2.6 nm | 1 | Supported | none | High |
| A-03 | Two-gap feature as in earlier work | 1 | Supported | none | High |
| A-04 | Δ1 = 43.8, Δ2 = 52.8 meV | 1 | Supported | none | Medium |
| A-05 | Bi-2223 has highest Tc in BSCCO family | 1 | Supported | none | High |
| B-01 | Tip calibrated on Pb, high quality | 1 | Supported | none | High |
| B-02 | Δtip = 1.41 meV | 1 | Supported | none | High |
| B-03 | Phase-diffusive regime | 1 | Supported | none | High |
| B-04 | gJ and Im on Bi-2223 are Josephson | 2 | Supported | none | Medium |
| B-05 | Im ∝ gJ | 1 | Supported | none | High |
| B-06 | gJ, Im ∝ Ic² | 1 | Supported | none | High |
| B-07 | ν0 = 27.9 GHz matches 2.7 mm tip | 1 | Supported | none | High |
| C-01 | Pronounced intra-unit-cell modulation | 2 | Supported | none | High |
| C-02 | Distinct signal above O sites | 2 | Supported | none | Medium |
| C-03 | Nearly vanishes along diagonals, Cu and hollow sites | 2 | Partially Supported | Major | Medium |
| C-04 | Cu under Bi, O under Bi–Bi midpoints | 1 | Supported | none | High |
| C-05 | Reproduced in other regions, reliable | 2 | Partially Supported | Minor | Medium |
| D-01 | Gap s.d. 0.869/0.780 meV (1.98/1.48 %) | 1 | Supported | none | High |
| D-02 | Small spatial gap variation | 1 | Supported | none | High |
| D-03 | Site-averaged spectra similar | 1 | Supported | none | Medium |
| D-04 | Gap variation does not explain contrast | 2 | Supported | none | High |
| D-05 | ED Fig. 6 caption "Cu sites (blue)" | 1 | Contradicted | Cosmetic | High |
| E-01 | Ic(r) formula following ref. 25 | 2 | Supported | none | Medium |
| E-02 | γ(k), |Wk(r)|² invariant | 1 | Supported | none | Medium |
| E-03 | Ic vanishes on diagonal mirror lines | 1 | Supported | none | High |
| E-04 | Theory predicts max |Ic| above O | 2 | Supported | none | High |
| E-05 | Pattern agrees with theory | 2 | Supported | none | Medium |
| E-06 | Real-space evidence for d-wave in Bi-2223 | 2 | Partially Supported | Major | Medium |
| F-01 | Establishes SJTM for unconventional SCs | 2 | Partially Supported | Major | Medium |
| F-02 | Ref. 23 "has demonstrated" capability | 2 | Partially Supported | Minor | High |
| F-03 | Cuprates widely considered d-wave | 1 | Supported | none | High |
| F-04 | Phase-sensitive tests demonstrated d-wave | 1 | Supported | none | High |
| F-05 | Finite c-axis Pb/cuprate Josephson currents | 1 | Supported | none | High |
| F-06 | Twist junctions question s-wave component | 1 | Supported | none | High |

Totals: 27 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choubey & Hirschfeld, PRB 110, 184519 (2024) [ref. 25] | full_text | confirmed |
| C-002 | Wei et al., arXiv:2610.38421 (2026) [ref. 23] | full_text | confirmed |
| C-003 | Zou et al., PRL 124, 047003 (2020) [ref. 26] | full_text | confirmed |
| C-004 | Hao et al., PRL 125, 237005 (2020) [ref. 27] | full_text | confirmed |
| C-005 | Naaman et al., PRL 87, 097004 (2001) [ref. 13] | full_text | confirmed |
| C-006 | Jäck et al., PRB 93, 020504 (2016) [ref. 15] | full_text | confirmed |
| C-007 | Kimura et al., PRL 101, 037002 (2008) [ref. 14] | abstract | confirmed |
| C-008 | Hamidian et al., Nature 532, 343 (2016) [ref. 17] | full_text | confirmed |
| C-009 | Wang et al., Science 381, 227 (2023) [ref. 24] | abstract | confirmed |
| C-010 | Sun et al., PRL 72, 2267 (1994) [ref. 7] | abstract | confirmed |
| C-011 | Kouznetsov et al., PRL 79, 3050 (1997) [ref. 8] | abstract | confirmed |
| C-012 | Mößle & Kleiner, PRB 59, 4486 (1999) [ref. 9] | abstract | confirmed |
| C-013 | Zhu et al., PRX 11, 031011 (2021) [ref. 10] | abstract | confirmed |
| C-014 | Wang et al., Nat. Commun. 14, 5201 (2023) [ref. 11] | abstract | confirmed |
| C-015 | Zhu et al., PRB 108, 174508 (2023) [ref. 12] | abstract | confirmed |
| C-016 | Tsuei & Kirtley, RMP 72, 969 (2000) [ref. 2] | abstract | confirmed |
| C-017 | Wollman et al., PRL 71, 2134 (1993) [ref. 5] | abstract | confirmed |
| C-018 | Tsuei et al., PRL 73, 593 (1994) [ref. 6] | abstract | confirmed |
| C-019 | Van Harlingen, RMP 67, 515 (1995) [ref. 4] | abstract | confirmed |
| C-020 | Choubey et al., PRB 96, 174523 (2017) [ref. 31] | abstract | confirmed |
| C-021 | Jäck et al., APL 106, 013109 (2015) [ref. 32] | abstract | confirmed |
| C-022 | O'Mahony et al., PNAS 119, e2207449119 (2022) [not cited by the paper] | abstract | confirmed |

## Appendix C: Limits of this review

- Refs 25, 23, 26, 27, 13, 15 and 17 were read as their arXiv versions, not the published versions; ref. 23's supplementary figures (setpoint and second-tip checks for Fe(Te,Se)) were not opened. The supplement of ref. 25 (analytical proof) was not opened.
- Motivation and context references (2, 4–12, 14, 24, 31, 32) and the uncited O'Mahony et al. were read at abstract level only. Ref. 3 and refs 16, 18–22, 28–30 were not opened beyond their records (ref. 28 has no identifier and was not checked); no verdict depends on them.
- All figure readings (marker spacings, intensity variation among O sites, pixel pitch, noise levels) were made on renderings of the PDF at 100–300 dpi; the raw data are available only on request and were not examined.
- No phase was run without web access. The run had no tool for spawning sub-agents, so every phase, including verification, was done in one context.
