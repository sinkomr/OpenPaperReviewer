# Review of "Disorder-driven competing magnetic interactions and glassy magnetic behavior in quaternary Heusler alloy FeRuMnGe"

| | |
|---|---|
| Paper | arXiv:2609.02506v1 (main text and supplementary information) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports arc-melted FeRuMnGe as a disordered Heusler alloy that orders ferromagnetically near 161 K and freezes into a cluster glass near 73 K, with DFT said to explain this through disorder. The measurements show a disordered cubic alloy with a ferromagnetic-like magnetisation and a frequency-dependent loss peak near 73 K. The quantitative glass analysis does not stand: the Vogel-Fulcher temperature of 75 K lies above every measured freezing temperature, and the reported numbers are the slope and intercept of a fit against the wrong variable. The power-law exponent depends on a glass temperature (72.4 K) that differs from the stated one (71.7 K) and that the data do not fix, so the exponent and attempt time are not established. The calculated moment of the disordered cell (5.77 muB/f.u.) is 3.5 times the measured 1.64, although the text calls the agreement close.

**In plain language.** The material does show signs of sluggish, glass-like magnetism. Several of the numbers used to describe it were obtained incorrectly. The computer model predicts a much stronger magnet than was measured. The link between atomic disorder and the magnetism has not been demonstrated, because disorder was never varied or measured.

## 2. What the paper establishes

- A cubic Heusler phase with no visible unindexed reflections (A-01), with a missing (111) line that points to antisite mixing (A-03, in narrowed form).
- DFT: Y-I is the lowest of three ordered arrangements (B-01); the ordered phase is nearly half-metallic (B-02); the computed disordered cell is metallic (B-03); simulated B2 patterns behave as stated (A-04).
- Zero-field-cooled and field-cooled curves split below about 75 K (C-01); a transition near 160-170 K (C-03) with positive Arrott slopes (C-10); curvature above it (C-05).
- A loss peak that moves up with frequency, with S about 0.0065, between canonical and cluster values and nearer the canonical ones (D-01, D-02, D-03).
- A Vogel-Fulcher T0 that stays non-zero after a refit, indicating some interaction (D-06, in narrowed form).

Raw ac curves and three ordered-structure energies are shown, which makes these results checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: Vogel-Fulcher analysis (D-05)
T0 = 75 K exceeds all T_f (72.55-73.42 K). Fig. 5(d) is plotted against log10(τ/τ0) instead of its reciprocal; a linear fit against that variable returns exactly -0.49 and 75.3. Refitting Eq. 11 gives Ea/kB about 31 K (25-44 K for τ0 from 3e-9 to 1e-10 s) and T0 about 70 K. What was built on the reported values falls with them: the ratio "150" (D-06, Major; a ratio near 2 still indicates some interaction), the Tholence value 0.002 (D-07, Minor; the refitted 0.03 is of the order of the cited 0.06 [C-002]), and the comparison of activation energies and cluster sizes across compounds (E-04, Minor).

#### I-2: Power-law fit uses a different glass temperature from the one stated (D-04)
The abscissae of Fig. 5(c) correspond to T_g = 72.40 K, not 71.7 K. With 72.4 K, zν = 2.17; with 71.7 K, zν = 5.7 and τ0 = 1e-14 s. The 71.7 K may be a starting estimate, but the paper does not say so, and six points over 0.9 K do not fix T_g, so neither exponent nor attempt time is established.

#### I-3: Theory and experiment do not agree (C-14)
Calculated moments are 2.96 (ordered) and 5.77 muB/f.u. (50 % disorder); measured is 1.64 at 5 T. The experiment has one sample, so it observes no enhancement. Attributing the shortfall to glassiness is not quantified.

#### I-4: No demonstrated link between disorder and magnetic state (E-02, E-06; E-01 is Major)
Disorder is not measured or varied for FeRuMnGe. Comparison with Si and Ga compounds changes chemistry and lattice together; no Si calculation is shown. The statement that Ge is the most disordered of the three is not shown: the neutron refinement of FeRuMnGa finds mixing on every site [C-001]. The Si values are unverified [C-005].

### 3.2 Major

#### I-5: Cluster-glass classification (D-08, D-06)
With I-1 and I-2 removing the quantitative arguments, and S = 0.0065 nearer the canonical values (CuMn 0.005) than the 0.017 of a cited cluster glass [C-002] (D-03, Minor), glass-like dynamics remain but the cluster assignment is open. Memory, field dependence and lower frequencies would test it.

#### I-6: Relaxation data against the stated protocol (D-09)
After zero-field cooling and applying 10 Oe, M should rise; it falls. About 10 emu/g at 10 Oe is some 40 times the demagnetisation-limited value for a compact specimen (calculation: 3 H/(4 pi rho), rho = 9.25 g/cm3, gives 0.26 emu/g). The stated 1e6 s wait and duration conflict with a 14 000 s record.

#### I-7: Heat capacity and long-range order (C-07, C-09)
No anomaly appears at T_f or at the claimed ordering temperature, so the absence cannot support short-range order. Magnetometry supports a spontaneous magnetisation, not the range of the order. The SI also concludes there is no long-range order, against the main text (C-08, Minor).

#### I-8: Exchange couplings (B-07)
Competing couplings already exist in the ordered cell, so disorder modifies them rather than creating competition. Related Minor points: apart from one Fe-Fe pair near 95 meV at about 2.46 A (shorter than the 2.95 A ideal Fe-Fe separation for these swaps), disordered total couplings are smaller than ordered ones (B-06); Fe-Fe control of the magnetism is not shown (B-08).

#### I-9: Magnetisation units (C-11)
Fig. 7 shows 0.61 emu/g at 5 T, which is 0.031 muB/f.u.; 1.64 muB/f.u. needs 32 emu/g. Fig. 4(b) gives 1.79 muB/f.u. at 1 T (field-cooled), above the quoted 5 T value. The magnitude is probably right and the normalisation or label wrong.

#### I-10: Disorder type from XRD (A-03)
A vanishing (111) mainly establishes Fe-Ru mixing; Mn-Ge mixing changes this line by only about 13 %. No occupancies are refined.

## 4. Minor and cosmetic points
- A-02: a fully ordered site list is quoted alongside B2 disorder, and the fitted curve seems to keep a (111) peak.
- A-05: Mn 29.5 at.% is about 18 % above stoichiometry.
- B-04, B-05: SI swap types differ from the inferred disorder; no summed couplings.
- B-06, B-08: enhanced exchange and Fe-Fe control are overstated (I-8).
- B-09: ordered Fe moment is +0.149 in Table S2 and negative in Fig. 7(a).
- C-02, C-13: splitting and high-field slope have other ordinary causes.
- C-04: narrow Curie-Weiss window; unstated offset in Fig. 4(c).
- C-06: the "Debye fit" exceeds 3nR.
- C-08: the SI statement on long-range order should be withdrawn or reconciled.
- C-12: coercivity reads nearer 500 Oe.
- D-01: chi'' maxima about 1 K above the fitted T_f; chi' has no cusp.
- D-03, D-07: S is nearer canonical values; the Tholence value should be about 0.03.
- E-03, E-04, E-05: trend drawn with schematic loops; cluster sizes not measured; ref. [20] abstract does not address ordering.
- Text defines τ = 2π/ν but the plotted data use τ = 1/(2πν); Fig. 4 caption names panels (e), (f) that do not exist and calls (d) an inverse susceptibility; SI calls the Cp figure "Fig. S1".

## 6. References
[12] supports the Ga numbers but not the disorder ranking [C-001]. [34] contradicts the Tholence comparison [C-002]. The abstract of [20] does not address an ordering tendency and the full text was not read [C-004]. [9] was not accessible, so Si values are unverified [C-005]. The form of the Vogel-Fulcher law was checked against a review [C-003].

## 7. Methods
Sound: ordered-structure DFT energetics, presentation of raw ac and Arrott data. Gaps: no refinement statistics or occupancies; magnetisation normalisation; dynamic-scaling fits; relaxation protocol; heat-capacity model; single disorder configurations; no data statement.

## 8. What would settle the open questions
Smallest set for the Critical findings:
1. Refit Fig. 5(c) and 5(d) in the correct variables with stated T_g and uncertainties; extend to below 1 Hz (I-1, I-2).
2. Compute several disordered configurations including competing spin alignments and compare with a correctly normalised M(H) (I-3).
3. Measure disorder in samples with different annealing and correlate with the magnetic response (I-4).

Then: neutron diffraction (long-range order and site occupancy), memory experiments, corrected relaxation protocol and heat-capacity analysis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: B2 disorder with Fe-Ru and Mn-Ge mixing | established in part |
| B-03: disorder gives a metallic state (DFT) | established |
| B-07: disorder leads to competing exchange | established in part |
| C-07: no Cp signature supports short-range glass | established in part |
| C-09: long-range order coexisting with glass | established in part |
| C-11: 1.64 muB/f.u. at 5 T | established in part |
| C-14: theory and experiment agree | contradicted |
| D-04: power-law parameters | not established |
| D-05: Vogel-Fulcher parameters | contradicted |
| D-06: strong intercluster interaction | established in part |
| D-08: cluster-glass classification | established in part |
| D-09: relaxation corroborates glassiness | established in part |
| E-02: disorder drives AFM to FM across the series | not established |
| E-06: direct disorder-exchange-glass correlation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase | 1 | Supported | none | Medium |
| A-02 | site assignment of the refined structure | 2 | Partially Supported | Minor | Medium |
| A-03 | B2 disorder with Fe-Ru and Mn-Ge mixing | 2 | Partially Supported | Major | Medium |
| A-04 | 50 % B2 simulation matches the pattern | 1 | Supported | none | Medium |
| A-05 | near-stoichiometry from EDX | 1 | Partially Supported | Minor | Medium |
| B-01 | Y-I ground state and lattice constant | 1 | Supported | none | High |
| B-02 | ordered phase nearly half-metallic | 1 | Supported | none | Medium |
| B-03 | disorder gives a fully metallic state | 2 | Supported | none | Medium |
| B-04 | gradual loss of half-metallicity with disorder | 2 | Partially Supported | Minor | Medium |
| B-05 | FM dominance in the ordered phase | 1 | Partially Supported | Minor | Medium |
| B-06 | disorder enhances exchange magnitude | 2 | Partially Supported | Minor | Medium |
| B-07 | disorder leads to competing exchange | 2 | Partially Supported | Major | High |
| B-08 | Fe-Fe interaction controls the magnetism | 2 | Unsupported | Minor | Medium |
| B-09 | Fe moment turns on with 50 % disorder | 2 | Partially Supported | Minor | High |
| C-01 | ZFC-FC separation below 75 K | 1 | Supported | none | High |
| C-02 | irreversibility shows competing interactions | 2 | Partially Supported | Minor | Medium |
| C-03 | Curie temperature near 161 K | 1 | Supported | none | Medium |
| C-04 | Curie-Weiss parameters | 1 | Partially Supported | Minor | Medium |
| C-05 | short-range correlations above TC | 1 | Supported | none | Medium |
| C-06 | Debye description of heat capacity | 1 | Contradicted | Minor | High |
| C-07 | no Cp signature supports short-range glassiness | 2 | Partially Supported | Major | Medium |
| C-08 | SI denies long-range order | 2 | Unsupported | Minor | High |
| C-09 | long-range order coexisting with glass | 2 | Partially Supported | Major | Medium |
| C-10 | second-order transition | 1 | Supported | none | Medium |
| C-11 | maximum magnetisation 1.64 muB/f.u. | 1 | Partially Supported | Major | Medium |
| C-12 | coercivity 400 Oe | 1 | Partially Supported | Minor | Medium |
| C-13 | non-saturation shows competition | 2 | Partially Supported | Minor | Medium |
| C-14 | theory and experiment agree | 3 | Contradicted | Critical | High |
| D-01 | frequency-dependent chi double-prime peak | 2 | Partially Supported | Minor | Medium |
| D-02 | Mydosh parameter value | 1 | Supported | none | Medium |
| D-03 | S places system at canonical/cluster boundary | 2 | Partially Supported | Minor | Medium |
| D-04 | power-law fit parameters | 2 | Unsupported | Critical | High |
| D-05 | Vogel-Fulcher parameters | 2 | Contradicted | Critical | High |
| D-06 | strong intercluster interaction | 2 | Partially Supported | Major | High |
| D-07 | Tholence criterion value | 2 | Contradicted | Minor | High |
| D-08 | classification as cluster glass | 2 | Partially Supported | Major | Medium |
| D-09 | stretched-exponential relaxation | 2 | Partially Supported | Major | Medium |
| E-01 | FeRuMnGe most disordered in series | 2 | Unsupported | Major | Medium |
| E-02 | disorder drives AFM to FM across series | 3 | Unsupported | Critical | High |
| E-03 | coercivity and magnetisation trends | 1 | Partially Supported | Minor | Low |
| E-04 | small activation energies mean small clusters | 2 | Unsupported | Minor | High |
| E-05 | Ga for Ge increases ordering | 1 | Cannot Evaluate | Minor | Low |
| E-06 | direct correlation established | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gupta et al., FeRuMnGa (2023) | full_text | confirmed |
| C-002 | Bag et al., Cr0.5Fe0.5Ga (2018) | full_text | confirmed |
| C-003 | Vincent and Dupuis, spin-glass review (2017) | full_text | confirmed |
| C-004 | Varaprasad et al. (2010) | abstract | confirmed |
| C-005 | Panda et al., FeRuMnSi (2026) | metadata | unverified |

## Appendix C: Limits of this review
- Values read from figures; no raw data. T_f values are read from Fig. 5(d) (about +/- 0.02 K).
- Ref. [9] not accessible; refs. [55], [56], [57] not opened.
- DFT was not rerun; no structure files.
- Ad hoc DFT item rests on unverified judgement.
