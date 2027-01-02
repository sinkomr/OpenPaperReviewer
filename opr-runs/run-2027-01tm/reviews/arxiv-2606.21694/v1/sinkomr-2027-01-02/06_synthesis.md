# Review of "Quantum oscillations and Dirac dispersion in tunable kagome lattice Lu1−yYy(Nb1−xTax)6Sn6"

| | |
|---|---|
| Paper | arXiv:2606.21694v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports crystal growth of Lu1−yYy(Nb1−xTax)6Sn6, the suppression of the CDW by Y, and quantum oscillations across the series, and reads the effective masses as Dirac carriers that become massive at small Fermi surfaces. The crystal data, the oscillations, the shrinking of the frequencies with Y and Ta and the CDW onset at the Lu end hold up. The Dirac-to-massive crossover does not: its flat part comes from Ta-substituted samples measured by resistance, its rising part from Lu/Y samples measured by magnetization, and neither set tunes carriers within one band. Separately, the plotted oscillation data give α masses below the tabulated ones (0.22, 0.21, 0.20 me against 0.249, 0.237, 0.257). The main reason for the downgrade is that composition-to-composition differences are treated as one band's dispersion.

**In plain language.** The authors made a family of metal crystals and measured tiny oscillations in their resistance and magnetism, which reveal how electrons move. Those measurements largely look real. The conclusion that the electrons change from light-like to ordinary particles is not shown by them. Some of the electron "weights" also come out lower when recalculated from the paper's own graphs.

## 2. What the paper establishes

- Crystals of the series with XRD compositions and cell volumes (A-01, A-02, A-03).
- Lower in-plane than c-axis resistivity in the Y(Nb,Ta) crystals (B-01).
- Y substitution suppresses the CDW: onset 71, 59, 56 K and none by nominal y = 0.15; the Lu value agrees with earlier work (C-01, C-04).
- Quantum oscillations along the Ta series (resistance) and Y series (magnetization), with matching frequencies and a π offset where both exist (D-01, B-07).
- Fermi-surface pockets shrink with Y and with Ta; the α frequency is linear in Ta content (D-02, D-03).
- The α mass rises from the Y end to the Lu end (E-02).

My global fits of the plotted data recover the tabulated frequencies closely, so the frequency analysis of the strong orbits is sound.

## 3. Main problems

### 3.1 Critical

#### I-1: The relativistic-to-massive crossover is not shown (F-04)

The constant-mass branch below 125 T is the SdH Ta series; the rising branch is the dHvA Y/Lu series (Fig. 9b). At y = 1, x = 0.01 the two methods give 0.249 and 0.298 me for the same composition and frequency (0.219 and 0.237 me in a refit). Nb and Ta are isovalent, so no carriers are "removed", and Sec. IV proposes that Ta enlarges the gap Δ, which means the three points do not share one dispersion. A refit of Fig. 5 gives 0.219, 0.208, 0.197 me at 127, 107, 83 T: not constant, though the change is small. What would resolve it: one composition family, one method, a wide frequency range, and a fit of m² = (ħkF/vF)² + (Δ/vF²)².

### 3.2 Major

#### I-2: Tabulated masses do not follow from the plotted data (E-01)

Calculation from the figures' vector data. All four Table II masses reproduce Fig. 6(b) only if x/sinh x is evaluated at B = 12.3–12.6 T. A 5–14 T window corresponds to 7.4 T (mean 1/B) or 9.5 T (midpoint). For x = 0.64 my Fourier analysis reproduces Fig. 6(b) point by point, and a simulation puts the field it weights at 9.8 T. A global fit that needs no choice of B gives α = 0.219, 0.208, 0.197 and β = 0.134 me, about 12–23 % below Table II, with a systematic uncertainty of about ±0.02 me. Fig. 9(b) dHvA α masses are also above a refit of Fig. 7 (0.24, 0.31, 0.32, 0.34 against 0.30, 0.33, 0.39, 0.41). The authors may have information not in the figures, such as a different field window; stating B and releasing the data would settle it.

#### I-3: The m–kF scaling does not by itself show Dirac dispersion (E-03, F-01, F-02, F-03)

The rising α masses belong to four different compounds. The paper argues that Y/Lu substitution adds no carriers and instead changes band slopes, which removes the premise of the RhSb3 method it adopts [C-002] (there, one compound at different carrier densities; in graphene, one gated device [C-006]). The correlation (roughly m ∝ √F) is compatible with a linear band, and ARPES shows massive Dirac points at K in the parent compound, well below the Fermi level [C-011], but a parabolic band with composition-dependent curvature fits as well. Hence "fully incompatible with a parabolic band" is unsupported and vF = 2.46×10⁵ m/s is not a band velocity (the same construction on refitted masses and frequencies gives (3.4 ± 0.6)×10⁵ m/s).

#### I-4: The abrupt Fermi-surface jump at CDW onset rests on two points without shown analysis (D-05)

The 35 T step lies between y = 0.15 (178 T) and 0.10 (213 T). Neither sample has ΔM data, spectra or uncertainties; their 4–7 T traces show only faint ripples (Fig. 4b), and y = 0.10 is a strongly disordered batch. The larger α orbit in the y ≤ 0.05 CDW samples is shown.

#### I-5: Minimal disorder is stated too strongly (B-02)

Table II Dingle temperatures rise from 1.73 to 4.00 K with x (refit: about 2 to 5 K). ρ(300 K)/ρ(2 K) is about 1.4–1.5 for y = 0.10 and y = 0, x = 0.08, against 7–8 for the best batches.

## 4. Minor and cosmetic points

- The conclusion calls the crystals clean without noting that quality varies by batch, as Sec. III does (B-03).
- A first-order boundary along y is not shown; the first-order transition of LuNb6Sn6 is from earlier heat-capacity work [C-001] (C-05).
- The Berry phases (−0.30, +0.22, −0.14, −0.19 cycle) do not identify Dirac bands and depend on an assumed δ (E-05).
- vF from the inset of Fig. 9(b) is not established as a band velocity (F-03).
- Table II Berry phases have the opposite sign to the convention of Refs. [52] and [56] (E-04).
- "Change in F appears minimal from y = 1.00 to 0.25" conflicts with Fig. 9(a): α rises 125 → 172 T (D-04).
- Ref. [60] keeps charge order at 6 % Cr and loses it near 10 %, not at "a few percent" (C-06).
- The y labels are nominal and probably low (A-05); the Ta-foil explanation is untested (A-04).
- The resistance-ratio trend with Lu is not monotonic (B-04); no Kohler plot is shown (B-05); quadratic MR does not imply trivial bands (B-06).
- y = 0.10 CDW onset rests on a broad minimum (C-02); the Ta effect on the CDW is tested only to x = 0.08 (C-03).
- FFT heights do not measure density-of-states transfer (D-06); the K-pocket assignment is untested (D-07); the V-analogue comparison matches poorly (D-08).
- The Ta spin–orbit explanation has no calculation behind it (F-05).
- Cosmetic: Ref. [77] page should be 197, not 66; Ref. [22] volume "-1"; typos such as "torward", "apgaped" for "a gapped", "Lifshitz-Kosevish".

## 5. Concerns raised at intake

None; standard review. The intake question was not asked because the run was automated.

## 6. References

Refs. [37], [51], [63], [48], [59], [77] support their use. [56], [52], [54], [33] support it in part. [60] supports only a higher Cr threshold. [65], [66] and [76] were read as abstracts only.

## 7. Methods

XRD is sound. CDW onsets at y = 0 and 0.05 are well located. Frequencies of strong orbits reproduce. Gaps: the field used in the mass fits is unstated (and the window appears to differ between samples), background subtraction is unspecified, y is mostly unmeasured, Berry-phase assumptions are untested, and no data statement is given.

## 8. What would settle the open questions

1. Masses with a stated field or a global LK fit, for all samples, with data released (resolves I-2 and much of I-3). **Needed for the Critical finding.**
2. One composition family tuned through a wide frequency range, by one method (I-1, I-3). **Needed for the Critical finding.**
3. High-field dHvA with spectra and measured y for y = 0.10 and 0.15 (I-4).
4. RRR and TD for several crystals per composition (I-5, B-03).
5. Heat capacity or diffraction across y (C-05); Hall and angle-dependent data (E-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: high-quality crystals with extended c length | established |
| B-02: tunable with minimal disorder | established in part |
| C-01: CDW suppressed by Y | established |
| D-01: oscillations through the series | established |
| D-02: Fermi surfaces shrink with substitution | established |
| D-05: abrupt FS increase at CDW onset | established in part |
| E-03: m scales with F | established in part |
| F-01: scaling suggests Dirac-like dispersion | established in part |
| F-04: crossover to massive carriers | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD compositions and cell size | 1 | Supported | none | High |
| A-02 | Ta barely changes the cell | 1 | Supported | none | High |
| A-03 | Crystal quality and length | 1 | Supported | none | Medium |
| A-04 | Origin of the Ta-content difference | 2 | Unsupported | Minor | Medium |
| A-05 | Nominal y labels | 2 | Partially Supported | Minor | High |
| B-01 | Transport anisotropy | 1 | Supported | none | High |
| B-02 | Minimal impact of disorder | 2 | Partially Supported | Major | High |
| B-03 | Crystals are clean semimetals | 2 | Partially Supported | Minor | Medium |
| B-04 | Lu raises the resistance ratio | 1 | Partially Supported | Minor | High |
| B-05 | Kohler consistency and disorder | 2 | Unsupported | Minor | Medium |
| B-06 | Quadratic MR implies trivial bands | 2 | Unsupported | Minor | Medium |
| B-07 | SdH and dHvA agree, π out of phase | 1 | Supported | none | High |
| C-01 | CDW suppressed by Y | 2 | Supported | none | Medium |
| C-02 | CDW emerges at y = 0.10 | 2 | Partially Supported | Minor | Medium |
| C-03 | Ta barely affects the CDW | 2 | Partially Supported | Minor | High |
| C-04 | Tc comparable with Ref. 37 | 1 | Supported | none | High |
| C-05 | Tunable through a first-order CDW instability | 2 | Partially Supported | Minor | Medium |
| C-06 | Cr contrast in ScV6Sn6 | 1 | Partially Supported | Minor | High |
| D-01 | Oscillations through the series | 1 | Supported | none | High |
| D-02 | Fermi surfaces shrink with substitution | 2 | Supported | none | High |
| D-03 | Fα linear in Ta | 1 | Supported | none | High |
| D-04 | Little change from y = 1 to 0.25 | 1 | Partially Supported | Minor | Medium |
| D-05 | Abrupt increase at CDW onset | 2 | Partially Supported | Major | Medium |
| D-06 | Density of states moves from α to γ | 2 | Unsupported | Minor | Medium |
| D-07 | K-point pockets as origin | 2 | Partially Supported | Minor | Medium |
| D-08 | Match with V-based analogues | 1 | Partially Supported | Minor | Medium |
| E-01 | SdH effective masses | 2 | Contradicted | Major | High |
| E-02 | α mass grows with Lu | 2 | Supported | none | High |
| E-03 | m scales with F | 2 | Partially Supported | Major | High |
| E-04 | Nonzero Berry phases | 2 | Partially Supported | Minor | Medium |
| E-05 | Berry phases indicate Dirac bands | 2 | Unsupported | Minor | Medium |
| F-01 | Scaling suggests Dirac-like dispersion | 3 | Partially Supported | Major | Medium |
| F-02 | Incompatible with a parabolic band | 3 | Unsupported | Major | High |
| F-03 | Fermi velocity | 2 | Unsupported | Minor | Medium |
| F-04 | Crossover to massive carriers | 3 | Unsupported | Critical | High |
| F-05 | Ta shrinks pockets through spin–orbit gap | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ortiz et al. [37] | full_text | confirmed |
| C-002 | Wang et al. [56] | full_text | confirmed |
| C-003 | Lee et al. [60] | full_text | confirmed |
| C-004 | Zheng et al. [52] | full_text | confirmed |
| C-005 | Alexandradinata and Glazman [54] | full_text | confirmed |
| C-006 | Novoselov et al. [77] | full_text | confirmed |
| C-007 | Phillips et al. [65] | abstract | confirmed |
| C-008 | Shtefiienko et al. [66] | abstract | confirmed |
| C-009 | Shi et al. [76] | abstract | confirmed |
| C-010 | Yang et al. [51] | full_text | confirmed |
| C-011 | Lou et al. [63] | full_text | confirmed |
| C-012 | Meier et al. [48] | full_text | confirmed |
| C-013 | DeStefano et al. [59] | full_text | confirmed |
| C-014 | Pokharel et al. [33] | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [65], [66], [76]: abstracts only (no open copy found for [65] and [76]; [66] publisher copy refused with HTTP 403). Findings using them are Minor.
- Other sources were read as arXiv preprints where noted; published versions were not opened except [60].
- Background references were not record-checked.
- No raw data: the reanalysis uses points read from vector figures (Figs. 5–7). Fig. 4 is raster.
- The refit assumes the LK form of the paper; it does not include Zeeman damping or harmonics.
