# Review of "Annealing-atmosphere control of paramagnetic defects in ZnO microparticles"

| | |
|---|---|
| Paper | arXiv:2610.33870, v1 (24 Oct 2026) |
| Notices on the paper | none found on the arXiv landing page (2026-12-19); no published version found |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Three outside sources could not be opened beyond their bibliographic record ([11], [12], [13] of the paper: C-006, C-007, C-008). Statements that rest on them are marked unverified; no verdict depends on them for a Contradicted or Critical rating. The paper has no supplementary material and none is referred to.

## 1. Summary

The paper reports continuous-wave X-band EPR spectra, from 5 to 297 K, of commercial 5 µm ZnO powder annealed in N2 and in air (plus the as-received powder and, from an earlier study, an H2-annealed powder), decomposes them into three components per sample, assigns the components to Zn_i, V_O+, a shallow donor (N2) and H_i (air), follows the components' corrected intensities against temperature, and measures the cavity Q. It concludes that the atmosphere "controls" the defect population, their temperature dependence and the electronic response, and that V_O+ grows on warming because electrons move to it from shallower donors. What holds: annealing raises the EPR signal by a large factor; the spectra of the two annealed samples differ; the fitted shallow-donor and H_i components vanish by 40-50 K; the cavity Q falls on warming in both annealed samples and rises in the as-received powder. What does not hold as written: the component identities are inherited from the authors' earlier study, which calls them tentative or debated and decomposes its own N2 spectrum differently; the intensity-against-temperature curves use a Q and Curie normalisation that is not validated and, in the paper's own units, the V_O+ gain between 5 and 50 K is six to seven and a half times the loss of the donors said to feed it; and the attribution to the atmosphere rests on one sample per condition with the air-anneal conditions not given. The single most important reason is the second one: the headline mechanism does not balance in the paper's own numbers.

**In plain language.** The authors heated zinc oxide powder in nitrogen and in air and used a microwave technique that detects unpaired electrons in defects. They found different signals in the two powders and watched how each changed from 5 K to room temperature. Their naming of the defects is borrowed from their earlier work, where it was tentative, and their explanation that electrons hop from shallow defects to deep ones does not add up in their own figure. With one sample per gas and some heating details missing, the paper shows that the two powders differ, not that the gas alone caused it.

## 2. What the paper establishes

- Annealing at high temperature raises the EPR amplitude of the powder by roughly 17-19 times relative to the as-received powder at similar linewidth (B-01, B-02); consistent with the authors' earlier study.
- Both annealed powders show a strong, broad EPR line near g = 1.96 that is resolved into overlapping components. The fitted g-values (Table 1) lie within about 3e-3 of those the authors labelled I1-I4 earlier (V_O+ 1.8-2.6e-3 lower, Zn_i g_par 1.0-1.7e-3 higher, the H_i and shallow-donor values within 3e-4) (B-04, B-06, in part).
- A low-temperature donor-like component is present in each annealed sample and vanishes by 40-50 K (C-02). The fitted Zn_i component varies non-monotonically with temperature (C-03).
- The fitted V_O+ component grows on warming from 5 K to about 50 K in both samples, and this does not depend on the Q correction (C-04, in part).
- The cavity Q falls on warming for both annealed samples and rises for the as-received powder (E-01, E-02); the ordering of Q at 295 K (initial, N2, H2) is consistent with the earlier study and gives a qualitative loss ranking (E-05).
- Methods done well: a high-Q cavity and a clean fused-quartz tube; fourteen temperatures from 5 to 297 K in a single series; the full spectra at every temperature shown in Fig. 2; an empty-tube Q baseline; the N2 procedure (evacuate, backfill, flow) is a sound low-oxygen set-up (A-01); a stated caveat that Table 2 is not a conductivity measurement.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The component identities and the atmosphere-specific labels are inherited, not established (B-03, B-04, B-05)

Table 1 labels one component "shallow donor" (N2) and one "H_i" (air). Their g_av are 1.9553 and 1.9557 (± 0.0005 each), g_perp 1.9560 and 1.9553, equal within the stated uncertainty; they differ only in the sign of the small anisotropy (g_par 1.9540 against 1.9566). In the authors' earlier study [5] the same two labels were also distinguished by linewidth and lineshape (about 0.2 mT Gaussian and 0.1 mT Lorentzian, C-001); this paper gives no linewidth for any component and no lineshape type per component (Sec. 2 says only that Lorentzian and Voigt components were used), and in Fig. 3 the two components both measure about 0.55 mT peak to trough (± 0.1). The "V_O+" g-value is 1.9597 (air) and 1.9605 (N2) against 1.9623 in the H2 sample, a spread 3.7 times the combined stated uncertainty, and Zn_i g_par varies by 1.0 to 1.7e-3 across samples. [5] states that the assignment of lines at g about 1.955-1.964 "remains unclear and is still under debate", gives the V_O+ label of its I1 line as based on theory and coexistence with Zn_i, and calls I4 "tentatively" a motionally averaged donor (C-001). For the N2 sample, [5] reports two components (Zn_i and shallow donor) and no V_O+, whereas the present decomposition has V_O+ dominating the 5 K spectrum; the Q(295 K) values of the N2 and initial samples equal those in [5] and the Fig. 1 scale factors (x329, x19) are close to the intensity ratios there (0.003, 0.06), so the data may be the same, which the paper does not say. The ENDOR identification in [9] (C-002) has no counterpart here. Resolving: linewidths, lineshapes and fit uncertainties for each component; an independent identification (hyperfine or multi-frequency EPR); a statement on reuse of data from [5].

#### I-2: The temperature-dependent intensities are not shown to track populations, and the charge-transfer story does not balance (C-01, C-04, D-02)

DI_corr = DI T Q(297 K)/Q(T) assumes unsaturated, Curie-law, critically coupled lines. None is tested at 0.3768 mW; [5] reports saturation behaviour for this kind of spectrum and non-Curie behaviour of these centers, and lost critical coupling above 80 K for the H2 sample (C-001). The corrections are large (Q falls 3.4 times in N2; T spans 59 times). From the plots at 300 dpi (± 0.15 in DI_corr, ± 150 in Q): in the N2 sample the raw DI at 297 K is 0.69 (0.55-0.87, allowing ± 150 on both Q readings) of its 200 K value while the corrected value rises 1.7 times, so the rise at the highest temperature is made by the Q correction, and the uncorrected DI x T falls from 12.9 (80-100 K) to 8.8 (297 K) in units of the 297 K Q; in the air sample the data end at 200 K, yet the abstract says V_O+ persists to room temperature. The 5-50 K growth of V_O+ (x2.3 in N2 and x5.3 in air before the Q correction, x3.7 and x7.1 after) is robust to the Q correction, but not to saturation relief. In the paper's own units the V_O+ gain between 5 and 50 K (3.75 in N2, 7.05 in air) is about 7.5 and 6 times the loss of the shallow-donor or H_i component (0.5 and 1.2), and the total of the visible centers grows 2.8 and 2.3 times; a closed transfer among observed centers cannot produce this. Counting Zn_i as a source, a balanced window exists in air (15-60 K) but not in N2. Resolving: a power series, DI against T in the linear regime with and without the Q correction, absolute spin numbers, and the air point at 297 K.

#### I-3: Attribution to the annealing atmosphere rests on one sample per condition with the air conditions missing (F-01, F-02, E-03, D-03)

The air-anneal temperature, time and flow are not stated (A-03); one powder per atmosphere was measured and no replicate; the H2 comparison is from a separate study, possibly in a different tube (A-02); no absolute spin concentrations exist (so "redistributes" cannot be told from "changes the concentration", D-03). The temperature dependences of the corresponding centers are of the same kind in both samples (F-02). The Q of the N2 and air samples differs by 20-30% of the N2 value (the air sample is 20-29% lower; N2 is 26-41% higher; except 40-60 K, where the gap is under 10%) against empty-tube scatter of about 5% (standard deviation; ±8% full range), which the paper calls "comparable"; the common fall of Q with temperature is not an atmosphere effect, and the large H2 contrast comes from the earlier study (E-03, C-001). Resolving: air-anneal conditions, duplicate powders per atmosphere in one session, matched fill, and spin standards.

## 4. Minor and cosmetic points

- A-02: sample volumes and packing "comparable" with no numbers; matters for sample-to-sample Q comparisons.
- A-03: air-anneal conditions not given (becomes more serious if they differ from N2's).
- B-06: g-value uncertainty "(5)" is not derived; the frequency is "about 9.4 GHz"; g_av disagrees with the recomputed value by 1e-4 in two rows (Zn_i air, H_i H2).
- B-08: Table 2 lists "Zn_i and V_O+ likely present" for the initial powder though no decomposition is shown; [5] fitted the initial and N2 spectra with Zn_i and shallow donor only (C-001).
- C-02 and D-01: "quenched below approximately 50 K" in the abstract should read "above"; the signal loss could be relaxation broadening, not only ionisation (D-01 Partially Supported; [14] supports the 40 K scale, C-004).
- C-03: the air Zn_i series jumps 1.45 to 4.35 between 10 and 15 K, and the fitted component's width changes from about 1 to 0.2 mT between 5 and 50 K (Fig. 3).
- E-04: "comparable Q" in samples that share two of three centers does not bear on which centers matter.
- F-03: the precursor application is untested.
- F-04: the gap statement overlooks [5] and Sann et al. (C-001, C-005).
- D-04, F-05: references [13] and [11] could not be read (unverified).
- Fig. 5 labels a dimensionless Q "a.u."; Fig. 4b ends at 200 K while Fig. 2b shows 297 K.
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

- [5] (full text, C-001): the g-values and labels are quoted correctly (Supports in part). [5] calls the assignments debated or tentative, reports a two-component N2 spectrum without V_O+, saturation and non-Curie behaviour, and loss of critical coupling above 80 K.
- [9] (abstract, C-002): supports H as a shallow donor identified by ENDOR; does not cover temperature behaviour (Supports in part).
- [14] (abstract, C-004): supports a loss of the shallow paramagnetic state by about 40 K (Supports in part).
- [13] (metadata only, C-006) and [11] (metadata only, C-007): could not be read; unverified. [12] (EasySpin, C-008): record only.
- All 14 records match their DOIs; no corrections or retractions found.
- Not cited but relevant: Sann et al. 2007 (C-005) and Janotti and Van de Walle 2007 (C-003).

## 7. Methods

Sample preparation and the annealing comparison are a gap (air conditions missing, one sample per condition) with a sound N2 procedure. The EPR measurement is competent but at one power for all temperatures (not tested). The spectral decomposition is shown at two temperatures without parameters or uncertainties. The Q and Curie normalisation is unvalidated and large. The Q-factor use is qualitative and appropriately hedged, but the sample-to-sample comparison lacks fill and reproducibility. Calibration and uncertainty are missing. Reuse of the data of [5] is not stated. Data and code are not available. Details are in `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Major findings: (1) a power series of each component at 5, 20, 50 and 100 K, and the DI against T at a linear power with the cavity re-tuned (I-2); (2) a table of linewidths, lineshapes and uncertainties from the fits, and a multi-frequency or ENDOR identification (I-1); (3) the air-anneal conditions and a replicate powder per atmosphere measured in one session with matched fill (I-3). Further: absolute spin numbers with a spin standard; Hall or photo-EPR to account for the electrons in the transfer model; a trace-element and hydrogen analysis of the starting and annealed powders; the air-sample point at 297 K; a statement of which data are reused from [5]; a data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: the additional low-temperature component depends on the atmosphere | established in part |
| B-05: N2 yields Zn_i, V_O+, shallow donor; air yields Zn_i, V_O+, H_i | established in part |
| C-02: shallow-donor and H_i signals are quenched by about 50 K | established |
| C-03: Zn_i non-monotonic | established |
| C-04: V_O+ persists to room temperature and increases | established in part |
| D-02: consistent with charge redistribution involving deep V_O states | established in part |
| E-01: Q decreases with temperature in both annealed samples | established |
| E-03: atmosphere-dependent changes in microwave losses | established in part |
| F-01: the atmosphere controls the paramagnetic defect population | established in part |
| F-02: the atmosphere controls the temperature dependence of donor-related centers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | N2 atmosphere preparation | 1 | Supported | none | Medium |
| A-02 | comparable volumes and packing | 2 | Unsupported | Minor | Medium |
| A-03 | air-annealed sample defined as a sample type | 2 | Partially Supported | Minor | High |
| B-01 | annealing enhances the EPR response | 1 | Supported | none | Medium |
| B-02 | initial powder resembles the N2 sample | 1 | Supported | none | Medium |
| B-03 | the additional low-temperature component depends on the atmosphere | 2 | Partially Supported | Major | Medium |
| B-04 | assignment by comparison with [5] | 2 | Partially Supported | Major | High |
| B-05 | N2 produces Zn_i, V_O+, shallow donor; air produces Zn_i, V_O+, H_i | 2 | Partially Supported | Major | Medium |
| B-06 | Table 1 g-values | 1 | Partially Supported | Minor | Medium |
| B-07 | donor-related defects correlate with n-type conductivity [5] | 1 | Supported | none | Medium |
| B-08 | initial powder "Zn_i and V_O+ likely present" | 1 | Unsupported | Minor | Medium |
| C-01 | normalisation of the double integrals | 2 | Partially Supported | Major | Medium |
| C-02 | shallow-donor and H_i signals quench by about 50 K | 1 | Supported | none | Medium |
| C-03 | Zn_i non-monotonic | 1 | Supported | none | Medium |
| C-04 | V_O+ persists to room temperature and increases with temperature | 2 | Partially Supported | Major | Medium |
| D-01 | quenching is thermal depopulation of weakly localised donors | 1 | Partially Supported | Minor | Medium |
| D-02 | charge redistribution involving deep oxygen-vacancy states | 2 | Partially Supported | Major | Medium |
| D-03 | the atmosphere redistributes the population among donor states | 2 | Unsupported | Major | High |
| D-04 | photoluminescence supports the deep nature of V_O [13] | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Q decreases with temperature in both annealed samples | 1 | Supported | none | High |
| E-02 | Q of the initial powder increases with temperature | 1 | Supported | none | High |
| E-03 | atmosphere-dependent changes in the microwave losses | 2 | Partially Supported | Major | Medium |
| E-04 | microwave response not tied to a single center | 2 | Unsupported | Minor | High |
| E-05 | relative microwave conductivity inferred qualitatively from Q | 1 | Supported | none | Medium |
| F-01 | the annealing atmosphere controls the paramagnetic defect population | 2 | Partially Supported | Major | Medium |
| F-02 | the annealing atmosphere controls the temperature dependence of donor-related centers | 2 | Partially Supported | Major | Medium |
| F-03 | practical use as a precursor for films and coatings | 1 | Unsupported | Minor | High |
| F-04 | little attention to the temperature evolution of individual EPR components | 1 | Partially Supported | Minor | Medium |
| F-05 | [11] reports atmosphere-dependent defects in ZnO nanoparticles | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Savchenko et al., Sci. Rep. 10, 17347 (2020) [paper's ref. 5] | full_text | confirmed |
| C-002 | Hofmann et al., Phys. Rev. Lett. 88, 045504 (2002) [paper's ref. 9] | abstract | confirmed |
| C-003 | Janotti and Van de Walle, Phys. Rev. B 76, 165202 (2007) | abstract | confirmed |
| C-004 | Cox et al., Phys. Rev. Lett. 86, 2601 (2001) [paper's ref. 14] | abstract | confirmed |
| C-005 | Sann et al., Phys. Rev. B 76, 195203 (2007) | abstract | confirmed |
| C-006 | Hofmann et al., Appl. Phys. A 88, 147 (2007) [paper's ref. 13] | metadata | unverified |
| C-007 | Neves et al., Mater. Lett. 400, 139170 (2025) [paper's ref. 11] | metadata | unverified |
| C-008 | Stoll and Schweiger, J. Magn. Reson. 178, 42 (2006) [paper's ref. 12] | metadata | unverified |

## Appendix C: Limits of this review

- Not read: [13] and [11] (metadata only), [12] (record only). Their claims are Cannot Evaluate or unverified. The abstracts of [9], [14], Sann et al. and Janotti and Van de Walle were read, not their full texts; the figures of [5] could not be fetched, so its spectra were not compared with the present ones directly.
- The quotation of the Sann et al. temperature range (5-300 K) is taken from [5]'s description, not from the abstract.
- Values read from plots (Figs. 1, 3, 4, 5) carry the reading uncertainty stated where used (about ± 0.15 in DI_corr, ± 150 in Q, ± 0.1 mT in field); component amplitudes in Fig. 4 have no printed error bars.
- The argument about saturation and the Q correction (C-01) uses general cw-EPR theory that was not checked against an opened source; it is marked as unverified judgement and no verdict rests on it alone (the spin-count and Q-correction arithmetic uses only the paper's figures).
- The paper has no supplementary material and no data; the fits could not be redone.
- No author-level information was looked up.
