# Review of "Andreev-reflection spectroscopy of SrPt3P single crystals"

| | |
|---|---|
| Paper | arXiv:2610.19851v1 (journal reference APL Materials 14, 101103 (2026), doi:10.1063/5.0354116) |
| Notices on the paper | none found on the arXiv page or in the DOI record |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports point-contact Andreev-reflection spectra of SrPt3P and concludes that the gap is a single isotropic s-wave gap with BCS-like temperature dependence, Δ(0) = 1.88 ± 0.08 meV and 2Δ/kBTc = 5.2 ± 0.2, and that a proposed nodal gap is disfavoured. The measurement and the s-wave fit hold up: an independent refit of the 4.37 K spectrum of one contact reproduces the paper's parameters. The exclusion of nodal symmetry goes further than the evidence. Only two current-injection directions were compared, although the direction is unknown, and in the review's calculation a third direction brings the same nodal gap close to the data. The statement that the absence of a zero-bias peak excludes sign-changing gaps conflicts with the paper's own simulation.

**In plain language.** The researchers pressed tiny metal contacts onto a superconductor and measured how current flows, to learn the size and shape of its "energy gap". The size they find is convincing for the spots they measured, all on essentially one crystal. The claim that the gap has no directional zeros is less secure, because the direction in which current entered the crystal was not known and not all directions were checked.

## 2. What the paper establishes

- The crystal shows a bulk transition near 8.6 K (A-01), and the contacts lose their Andreev signal within about 0.2 K of it.
- The four contacts shown have symmetric conductance maxima, a zero-bias minimum and finite-bias dips that move with contact resistance (B-01, B-02). A current-driven resistance in the contact accounts for the dips and their temperature dependence (B-03).
- A single s-wave BTK gap describes the low-bias data of the two higher-resistance contacts (C-01). The review's refit of PC2 at 4.37 K gives Δ = 1.75–1.77 meV, Γ = 0.42–0.43 meV, Z = 0.36 over three fit windows, matching the paper.
- Δ(T) is BCS-like in PC2 and nearly so in PC1 (C-02). For these contacts Δ(0) ≈ 1.88 meV (C-03) and the ratio is about 5 or more, well into strong coupling (C-04).
- Including the dips in the model leaves Δ(T) of PC2 essentially unchanged, a useful check on the normalization and fit window.
- The paper states that the transport regime cannot be estimated (A-05) and sees no second gap (D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The nodal gap is not excluded by these data (D-01, D-02, D-03)

**What the paper says.** The spectra "clearly favor" isotropic s-wave over the nodal form Ω[sinθ − 0.45 cos 2φ] of ref. [13], which "would lead to wider spectra than those observed"; and the lack of a zero-bias peak "excludes nodal symmetries with a change of sign".

**What is wrong.**

1. Fig. 8 compares one parameter set (Ω = 2.5 meV, Γ = 0.12 meV, Z = 0.33) for two directions, the interface normal along x or z. The paper states that the injection direction is unknown (p.2).
2. In the review's calculation (3D BTK, PC2 data taken from the figure's vector paths, |V| ≤ 2.5 mV, Ω, Γ, Z free), the rms residual is 0.0052 for x and 0.0055 for z, against 0.0008 for s-wave, which supports the paper for those two. For a normal along y it is 0.0016, with Ω = 1.60 meV, Γ = 0.42 meV and Z = 0.33, nearly the s-wave broadening and barrier. The data's own left–right asymmetry is 0.0014. s-wave still fits best, by a margin too small to decide the symmetry. The lattice is tetragonal (a = b) while this gap form treats the two in-plane axes differently, so x and y are both in-plane facet directions the paper had to test.
3. The order parameter plotted in Fig. 8 changes sign, yet both its curves show a zero-bias minimum and no zero-bias peak. So the missing peak cannot exclude sign-changing gaps in general.

The paper says the unknown direction makes anisotropy harder to observe (p.2) and that stronger evidence needs well-oriented facets (p.10). Its conclusions nevertheless call the nodal form incompatible and sign-changing nodal gaps excluded.

**Limits of the calculation.** One direction per contact, spherical Fermi surface, coefficient fixed at 0.45, one temperature, one contact. A soft contact may average over directions, which was not modelled. PC1 and PC2 giving similar gaps could argue against direction dependence, but their facets are not stated. The calculation does not show that the gap is nodal.

**What would resolve it.** Contacts on oriented ab and c faces, or at least free-parameter fits of the nodal form over all directions, for PC1 and PC2 and several temperatures; and restricting the zero-bias-peak sentence to the cases where a peak is predicted.

## 4. Minor and cosmetic points

- **Sample basis and error bar (C-07).** PC1–PC3 are on one crystal and Δ(0) rests on PC1 and PC2; "single crystals" suggests more. The ±0.08 meV is the half-width of a band between two curves, not a propagated uncertainty. The abstract quotes Tc = 8.6 K but the ratio 5.2 uses 8.4 K (with 8.6 K it is 5.07).
- **PC1 TcA (A-02).** 8.50 ± 0.05 K in Fig. 2 and 8.35 ± 0.05 K in Fig. 5b (apparently the midpoint of the 8.3 and 8.4 K band curves), where a non-zero gap is plotted at 8.41 K.
- **Dip onset (C-06, A-04).** With Eq. 3 and Fig. 7b, the fitted contact resistance starts at about 2.4 mV at 4.37 K and 0.3 mV at 8.12 K (review estimate), the latter below Δ/e. Its effect on Δ is small. Plot the fitted R_M(V) and give B and the terms of ref. [21] that were left out.
- **"Proof" of intrinsic values (C-05).** Two contacts agreeing to about 0.1 meV supports, but does not prove, independence from dips.
- **Unshown data (B-05, B-04).** The phonon feature rests on −d²I/dV² curves that are not shown; the "phonon bottleneck" regime is not demonstrated. The Au-tip control measurements are also not shown.
- **Gap increase with Pd (E-02).** The preprint of ref. [11] reports no gap increase; the published text was not reached.
- **Nodal form description.** The introduction says point nodes, the conclusions a line node along z, and the Fig. 8 caption cites ref. [11] where ref. [13] is meant. For the printed formula the zeros are the curves sinθ = 0.45 cos 2φ through the poles.
- **Wording and labels.** Ref. [6] calls its data consistent with s-wave, not a confirmation. Fig. 1a's M/H axis should read emu g⁻¹ Oe⁻¹. Ref. [41] is dated 1991; its DOI record says 1992.
- **Scaling argument (B-03).** A fixed critical current density in a single orifice does not by itself make the dip voltage rise with contact resistance.

## 6. References

The sources read support their use for the earlier gap values (refs. [1], [5]), the theory statements ([8], [9]), crystal growth ([12]), the critical-current model ([21]) and the mean free path ([34]). Ref. [13] proposes point nodes, so the conclusions' "line node along the z axis" is not its wording. Ref. [6] supports s-wave only as consistency. Ref. [11] could not be judged. Most were read as arXiv preprints.

## 7. Methods

- **Contacts:** regime argued from diagnostics and the limitation stated; number of contacts and selection rule missing.
- **Normalization and window:** robust at 4.37 K; the narrowing with temperature has no stated rule.
- **Dips:** the two analyses agree; the fitted series resistance is not reported.
- **Uncertainty:** no combined budget; no between-crystal spread.
- **Symmetry test:** too few directions and unstated parameter choice; the main gap.
- **Availability:** data on request; no code.

## 8. What would settle the open questions

1. Fit the nodal form with free parameters over all injection directions (smallest step for I-1; existing data).
2. Measure on oriented faces.
3. Add contacts on further crystals and give an error budget.
4. Report R_M(V), the second-derivative spectra and the Au-tip data.
5. Deposit the spectra and fitting code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: symmetric maxima and zero-bias minimum | established |
| B-03: dips from a resistive transition in the contact | established |
| C-01: single s-wave gap fits high-resistance contacts | established |
| C-02: BCS-like Δ(T) | established |
| C-03: Δ(0) = 1.88 ± 0.08 meV (analysed contacts) | established |
| C-04: 2Δ/kBTc = 5.2 ± 0.2 | established |
| D-02: isotropic favoured over nodal | established in part |
| D-03: nodal form incompatible | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk transition at 8.60 K | 1 | Supported | none | High |
| A-02 | Contact Tc matches bulk Tc | 1 | Partially Supported | Minor | High |
| A-03 | Γ < Δ up to 8.2 K | 1 | Supported | none | High |
| A-04 | Voltage is the excess energy | 2 | Partially Supported | Minor | Medium |
| A-05 | Regime cannot be estimated from resistance | 1 | Supported | none | High |
| B-01 | Maxima and zero-bias minimum | 1 | Supported | none | High |
| B-02 | Dip voltage rises with resistance | 1 | Supported | none | High |
| B-03 | Dips from resistive transition | 2 | Supported | none | Medium |
| B-04 | Phonon-bottleneck regime above dips | 2 | Partially Supported | Minor | Medium |
| B-05 | Phonon-mode feature at 6 mV | 2 | Unsupported | Minor | Medium |
| C-01 | s-wave fit | 2 | Supported | none | High |
| C-02 | BCS-like Δ(T) | 2 | Supported | none | Medium |
| C-03 | Δ(0) = 1.88 ± 0.08 meV | 2 | Supported | none | Medium |
| C-04 | Ratio 5.2 ± 0.2 | 2 | Supported | none | Medium |
| C-05 | PC1 proves values intrinsic | 2 | Partially Supported | Minor | High |
| C-06 | Dips always far above the gap | 2 | Partially Supported | Minor | Medium |
| C-07 | Gap of SrPt3P single crystals | 2 | Partially Supported | Minor | High |
| D-01 | No zero-bias peak excludes sign change | 2 | Contradicted | Major | High |
| D-02 | Isotropic favoured over nodal | 2 | Partially Supported | Major | Medium |
| D-03 | Nodal form too wide to be compatible | 2 | Partially Supported | Major | Medium |
| D-04 | No sign of multiple gaps | 1 | Supported | none | High |
| E-01 | Earlier gap values | 1 | Supported | none | Medium |
| E-02 | Pd doping raises the gap | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takayama 2012 | full_text | confirmed |
| C-002 | Daghero 2023 | full_text | confirmed |
| C-003 | Khasanov 2014 | full_text | confirmed |
| C-004 | Cho 2022 | full_text | confirmed |
| C-005 | Subedi 2013 | full_text | confirmed |
| C-006 | Shiroka 2015 | full_text | confirmed |
| C-007 | Hu 2016 (preprint only) | full_text | unverified |
| C-008 | Zhigadlo 2016 | full_text | confirmed |
| C-009 | Horie 2022 | full_text | confirmed |
| C-011 | Chen 2012 | full_text | confirmed |
| C-012 | Kang 2013 | full_text | confirmed |
| C-013 | Kashiwaya and Tanaka 2000 | metadata | unverified |
| C-014 | Sheet 2004 | metadata | unverified |
| C-015 | Daghero and Gonnelli 2010 | metadata | unverified |
| C-016 | Tanaka and Kashiwaya 1995 | metadata | unverified |

## Appendix C: Limits of this review

- The published APL Materials version was not opened.
- No raw data or code; one spectrum was recovered from the vector paths of Fig. 8. The review's BTK code reproduces the paper's s-wave curve closely (rms 0.0005) and its nodal curves approximately (rms 0.003, a nearly constant offset that does not change the result).
- The code is not included in this folder; its model and settings are given in 05_methods.md, Topic 5.
- Most sources were read as arXiv preprints. Refs. [11] (published), [15], [18], [19], [23]–[29], [39] were not read.
- References without a DOI ([29], [32], [46]) were not checked.
