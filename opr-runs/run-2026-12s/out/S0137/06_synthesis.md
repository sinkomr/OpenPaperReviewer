# Review of "Confirmation of complex non-collinear Fe(II) spin ordering in the iron oxychalcogenide La2O2Fe2OSe2 by broad range 139La-NQR"

| | |
|---|---|
| Paper | arXiv:2610.29635v1 (21 October 2026) |
| Notices on the paper | none found on the arXiv listing opened in this run |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-5; effort: high (phases 0–6); claude-sonnet-5-5; effort: 10 (phase 7, numeric setting shown to the checking sub-agent; no named level) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field 139La NQR spectra of polycrystalline La2O2Fe2OSe2 at six temperatures between 4.2 and 100.4 K, and simulations of the I = 7/2 spectrum with a Zeeman field. Below TN it finds, besides the 9.45 MHz line of the paramagnetic phase, three new lines at 9.9, 13.1 and 16.2 MHz (4.2 K) spaced by νQ = 3.15 MHz whose positions follow the Fe order parameter; it concludes that two La populations exist, one with a field of 1.127(10) T along c and one with almost none, that an EFG modification at La is not needed, and that the structure is the non-collinear one of Fig. 2. The observation, the ladder interpretation, the absence of a substantial EFG change and the two-site model hold (B-02, D-05, E-01, E-02). The conclusion that the paper "confirms" the structure of Fig. 2 holds only as consistency with, and added support for, the two-site hyperfine pattern of the earlier NMR work; the NQR data do not select the Fe moment arrangement (I-1, E-03). The main reason is that the model's field is fitted, not computed from the structure, and no alternative structure is tested.

**In plain language.** The authors listened to the radio-frequency signal of the lanthanum nuclei in an antiferromagnet and found that, below 90 K, a set of new signals appears that are shifted by a magnetic field of about 1.1 tesla at the nucleus, while a second set of nuclei feels almost no field. This supports an earlier picture in which the iron spins form a special non-collinear pattern, and it argues against a competing explanation in which the crystal distorts. The data fit that picture well, but they would fit other spin patterns that give the same two kinds of lanthanum, so "confirmed" is stronger than what the new data alone show.

## 2. What the paper establishes

- Observation (B-01, B-02, B-03): a single 3νQ line at 9.44 MHz above TN; below TN three new lines at kνQ + γB (k = 1, 2, 3) with spacing 3.12–3.17 MHz at five temperatures (my readings from the 300 dpi figure, ±0.07 MHz) and an unshifted line at 9.45 MHz. My own diagonalisation of Eq. (1) gives the ladder at 9.98, 13.12 and 16.27 MHz for 1.127 T.
- Field and model (C-01, C-02, E-02): the field at the high-field site is 1.12–1.13 T at 4.2 K depending on γ (6.06 or 6.0146 MHz/T), and with the Fe hyperfine field of Fig. 5 as scaling function the model reproduces the five measured spectra to 0.04–0.13 MHz. The field agrees with the NMR value of [9] to about 1.5% at 50 K.
- EFG (D-05, E-01): the ratios 1 : 1.32 : 1.63 and the equal spacing exclude an EFG-only origin of the added lines, and bound any EFG change to a few percent of νQ.
- Simulation (D-01, D-02): Vzz ∥ c from symmetry; the quoted insensitivity of the 3νQ line below 100 mT and of the 2νQ splitting below 50 mT reproduce in an independent calculation.
- Literature (F-01, F-02, F-04, F-05): the descriptions of [9] and [17] match those sources.
- Methods done well: a control spectrum above TN, spectra at several temperatures with equal treatment, a reproducible simulation, and the use of earlier published NQR points on the same plot.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Confirmation" of the structure of Fig. 2 goes beyond what the NQR data decide (E-03)

The conclusion "the magnetic structure … is the one shown in Fig. 2" rests on Fig. 3 and Sec. IV. The data give a hyperfine pattern: a field of about 1.1 T parallel to c at one La population and a small one (bounded near 70 mT, D-03) at the other. That excludes single-site structures and an EFG splitting, and adds independent evidence for [9]. But (i) the field at the high-field site is a fitted parameter (B(0) = 1.127 T), not computed from the structure; [9] find the dipole fields reach only about a quarter of the observed value (D-04), so the number carries no structural information beyond the direction ∥ c; (ii) the spacing νQ and the order-parameter shape follow from any field along c that scales with the Fe moment (B-02, C-02); (iii) the Fe moment direction rests on a Mössbauer angle and a calculated EFG axis in [9] (F-02) and the 2-k structure of [16] is favoured on energetic grounds with diffraction fits "indistinguishable" from the collinear model (F-03), although the Fig. 2 caption says "determined by"; (iv) no other structure that gives two inequivalent La sites is tested (the abstract and Sec. IV claim only consistency with the model of [9], and the two-site, B ∥ c pattern does test it; the title and the Summary go further), and the intensity ratio of the two populations (C-03) is not shown. What would resolve it: a calculation of the La field magnitude and direction for each candidate structure compared with 1.127 T and the angle bound; the intensity-corrected line areas; a measurement of the La 1 field (the νQ or 2νQ lines below TN, which the paper itself says are needed).

## 4. Minor and cosmetic points

- A-02: no XRD, SEM or EDX result is shown; the checks are stated only.
- A-03, A-04, B-05: the stated range 2.8–20 MHz has a gap at 3.5–7.5 MHz, the 2.8–3.5 MHz scan was made only at 100.4 K, no 2νQ line (6.29 MHz) is shown, and the abstract refers to "resonances at νQ, 2νQ, and 3νQ" (the new lines are at kνQ + γB).
- B-03, C-03: the unshifted line is "considerably reduced in intensity" but intensities are not stated to be corrected for frequency and temperature response; the equal weight of the two populations is taken from [9] and [17].
- B-04: the text places the 2.8–3.5 MHz scan at 100.4 K and states "No signal has been observed in that frequency regime below TN".
- C-01: B is determined from the observed top line, not "from the absence of peaks above 16.3 MHz"; the value corresponds to γ = 6.0146 MHz/T while Fig. 4 uses 6.06 MHz/T (0.008 T difference, inside ±0.010 T).
- C-06: α = 1.6(4) agrees with 2 but also with 1.5; the Fe order parameter below 25 K is constrained by three points; the PDF text layer of Fig. 5 holds a fit table with reduced χ² of 4 that is not visible in the figure.
- D-03: the stated limit "smaller than 50 mT" follows from the premise "no splitting observable below 50 mT" only in the reversed direction; a null result at 0.1 MHz resolution bounds the field near 70 mT in my calculation.
- D-04: the "factor of approximately 30" is the experimental ratio of [9] (340 against 11.4 mT/µB); the dipole-only ratio there is about 10; the Fig. 2 caption calls the field dipolar while the Summary calls it transferred.
- F-03, G-01, G-02: [16] favours rather than determines the 2-k structure; "spin-ice like" is unexplained; the general statement on NMR plus Mössbauer is shown for the cases in [9].
- F-06: neither cited neutron paper was opened; [14] concerns La2O3FeMnSe2. F-01: [11] concerns La2O3Mn2Se2 (titles from the records).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[9], [16] and [17] were opened in full (arXiv versions). [9] supports the model and the numbers; its "factor 30" is the experimental ratio (D-04). [16] supports the non-collinear structure as favoured, not determined by diffraction (F-03). [17] is described accurately (F-04, F-05); its view that a hyperfine field was excluded rested on the absence of splitting and on the temperature shape, which the wider scan of this paper addresses (D-05). [12], [14], [11] and [18] were checked as records only; [12] and [14] support F-06 but were not read, so that claim is Cannot Evaluate.

## 7. Methods

Positions are measured adequately; intensities, the pulse sequence, the thermometry and the full-range scan coverage are not described (Topics 1 and 2). The simulation is sound and reproduced by me (Topic 3); the model is two-parameter and agrees within about 0.1 MHz, without residuals (Topic 4). Sample characterisation is stated, not shown (Topic 5). The Mössbauer function is used only as an interpolation (Topic 6). The field magnitude is fitted rather than predicted (Topic 7). No data availability statement (Topic 8).

## 8. What would settle the open questions

1. A calculation of the La hyperfine fields (dipolar plus transferred) for the candidate structures, compared with 1.127 T and the angle bound (settles I-1).
2. Intensity-corrected areas of the 9.45 MHz and shifted lines, with the XRD refinement (settles C-03 and the minority-phase alternative).
3. The La 1 lines near 3.15 MHz and 6.3 MHz below TN, and the central La 2 line at 6.8 MHz, the paper's own suggestion.
4. A table of observed and modelled positions with residuals, and the γ used.
5. Deposit the spectra.

The smallest set that would resolve the Major finding: items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: three added lines spaced νQ with order-parameter-like shift | established |
| E-01: no substantial EFG modification at La below TN | established |
| E-02: two La sites with different hyperfine fields model all spectra, including [17] | established |
| E-03: the structure is the one of Fig. 2 | established in part |

No recommendation is given, because none was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis route | 1 | Supported | none | Medium |
| A-02 | Phase purity checked by XRD/SEM/EDX | 1 | Unsupported | Minor | Medium |
| A-03 | Scan 7.5–20 MHz at 4.2–100.4 K | 1 | Partially Supported | Minor | High |
| A-04 | Range 2.8–20 MHz and 4.2–100 K | 1 | Partially Supported | Minor | High |
| B-01 | One 3νQ line above TN | 1 | Supported | none | High |
| B-02 | Three added lines spaced νQ, order-parameter-like shift | 2 | Supported | none | High |
| B-03 | Unshifted line, intensity reduced | 1 | Partially Supported | Minor | Medium |
| B-04 | No signal at 2.8–3.5 MHz below TN | 1 | Unsupported | Minor | Medium |
| B-05 | Resonances at νQ, 2νQ, 3νQ fully consistent | 2 | Partially Supported | Minor | High |
| B-06 | Not all seven lines observed (LC circuit) | 1 | Supported | none | Medium |
| C-01 | Saturation field 1.127(10) T | 1 | Supported | none | Medium |
| C-02 | Two free parameters in the model | 2 | Supported | none | Medium |
| C-03 | Second La position needed | 2 | Partially Supported | Minor | Medium |
| C-04 | Fit values α, β, Tc | 1 | Supported | none | Medium |
| C-05 | β close to 2D Ising | 1 | Supported | none | Medium |
| C-06 | α close to 2 | 1 | Partially Supported | Minor | Medium |
| D-01 | Vzz parallel to c | 1 | Supported | none | High |
| D-02 | No change of 3νQ below 100 mT | 1 | Supported | none | High |
| D-03 | Field below 50 mT | 2 | Partially Supported | Minor | Medium |
| D-04 | Factor 30 from dipole calculations | 1 | Contradicted | Minor | Medium |
| D-05 | Lattice anomalies cannot explain the added peaks | 2 | Supported | none | High |
| E-01 | No substantial EFG modification | 2 | Supported | none | High |
| E-02 | Two-site hyperfine model fits all spectra | 2 | Supported | none | Medium |
| E-03 | Structure is that of Fig. 2 | 2 | Partially Supported | Major | Medium |
| F-01 | Néel order at 90 K | 1 | Supported | none | Medium |
| F-02 | Günther et al. proved in-plane non-collinear order | 2 | Supported | none | Medium |
| F-03 | McCabe et al. support non-collinear order | 1 | Partially Supported | Minor | High |
| F-04 | What Hussain et al. reported | 1 | Supported | none | Medium |
| F-05 | How Hussain et al. interpreted it | 1 | Supported | none | Medium |
| F-06 | Earlier neutron studies concluded collinear order | 1 | Cannot Evaluate | Minor | Low |
| G-01 | Non-collinear, spin-ice like, exchange and anisotropy | 1 | Partially Supported | Minor | Medium |
| G-02 | NMR with Mössbauer separates collinear from non-collinear | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Günther et al., doi:10.1103/PhysRevB.90.184408 | full_text | confirmed |
| C-002 | E. E. McCabe et al., doi:10.1103/PhysRevB.89.100402 | full_text | confirmed |
| C-003 | R. Hussain et al., doi:10.1103/PhysRevB.103.L081105 | full_text | confirmed |
| C-004 | D. G. Free and J. S. O. Evans et al., doi:10.1103/PhysRevB.81.214433 | metadata | unverified |
| C-005 | S. Landsgesell et al., doi:10.1088/0953-8984/25/8/086004 | metadata | unverified |
| C-006 | N. Ni et al., doi:10.1103/PhysRevB.82.214419 | metadata | unverified |
| C-007 | B. Freelon et al., doi:10.1038/s41535-020-00302-5 | metadata | unverified |
| C-008 | H. Lei et al., doi:10.1103/PhysRevB.86.125122 | metadata | unverified |
| C-009 | C.-C. Wei et al., doi:10.1103/PhysRevMaterials.9.024402 | metadata | unverified |
| C-010 | B. Jiang et al., doi:10.1038/s41567-025-02822-y | metadata | unverified |
| C-011 | Y. Yang et al., doi:10.1038/s41467-023-37971-2 | metadata | unverified |
| C-012 | K. Momma and F. Izumi, doi:10.1107/S0021889811038970 | metadata | unverified |
| C-013 | H. Kabbour et al., doi:10.1021/ja711139g | metadata | unverified |

## Appendix C: Limits of this review

- References [12], [14], [11] and [18] were not opened (records only), so F-06 cannot be evaluated and the statements on [11] rest on its title in the record. The other cited references with an identifier ([7], [8], [10], [13], [15], [19]) were checked as records only (C-008 to C-013) and support no finding; [1]–[6] were not looked up.
- The sources [9], [16], [17] were read as arXiv versions (v2, v1, v1), not the journal versions.
- Values from Fig. 3 are my readings of the native raster, with ±0.07 MHz reading uncertainty; the Mössbauer data points of Fig. 5 are not tabulated, so the fit could not be repeated.
- No intensity analysis was possible, because the intensity scale is not stated to be corrected.
- Phase 7 was done in a fresh sub-agent; see `07_verification.md`.
