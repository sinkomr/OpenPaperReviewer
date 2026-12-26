# Review of "Crystal Field-Phonon Coupling in ErFeO3 Single Crystal Via Inelastic Neutron Scattering"

| | |
|---|---|
| Paper | arXiv:2610.23015, version v1 (16 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-22) |
| Review | standard; 2026-12-22 to 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports triple-axis INS on one ErFeO3 crystal around Q = (2, 0, 4) along a transverse and a longitudinal path at 300, 650 and 750 K, compared with DFT phonon dispersions. It concludes that the first two Er3+ CF levels (≈5 and ≈12 meV) hybridize strongly with the acoustic phonons. The claimed signatures are energy renormalization, phonon-like dispersion, linewidth narrowing and intensity enhancement, with spectral weight transferred from phonon to CF at high temperature.

Several things hold. The measurements are clean and the raw scans are shown. The TA and CF assignments at 300 K are sound. The second CF does change with q: a ≈0.6 meV softening at 300 K (q = 0.4–0.5); a narrow line at q ≥ 0.3 versus a broad one at q ≤ 0.2 at high T; a ≈1 meV upshift at longitudinal q = 0.3. These changes are consistent with some CF-phonon interaction.

The stronger conclusions do not hold as written. The paper's own fitted intensities (Fig. 2b) show the high-T CF feature carrying 26–68% of its 300 K weight. That is at or below what thermal depopulation alone predicts (66–80%, calculated from the cited CF scheme), so there is no intensity enhancement or weight transfer. The "phonon-like dispersion" is one ≈0.45 meV step between two points, at about half the TA slope (≈0.5 ± 0.25). The largest energy change (≈1–1.5 meV) is the same at q = 0.1, far from any phonon. It is temperature-driven, and the paper does not separate it from the Fe ordering transition it places near 670 K, between its two high temperatures. No coupling constant is extracted, no anticrossing is resolved, and the magnetic vs phonon origin of the key ≈11 meV peak is untested. The single most important reason is that the data do not distinguish a CF-phonon hybrid from an ordinary phonon branch or a temperature-shifted CF line.

**In plain language.** The authors bounced neutrons off an ErFeO3 crystal to watch two kinds of vibration: the electrons of the erbium ions jumping between energy levels, and the atoms of the lattice vibrating. They argue that at high temperature the two mix strongly. The data do show that one of the electronic signals changes shape and energy with temperature and momentum, which is consistent with some mixing. But the signal does not get stronger, as the paper says it does. Much of the change could come from the iron magnetism switching off near 670 K, and the paper does not test whether the key peak is electronic or vibrational.

## 2. What the paper establishes

- **Sound measurements and baseline assignments.** A single crystal with coherent phonon scattering (A-01). Standard instrument and fit framework (A-02, A-03). Raw scans shown with fits (Figs. 1, 3). The TA phonon branch, with v ≈ 3.4 km/s at 300 K (B-01). The two lowest Er3+ CF levels at ≈5.2 and ≈12.5–12.9 meV at 300 K along both paths, consistent with the cited CF scheme (A-04, B-02, D-03).
- **A 300 K null along the longitudinal path** (D-04): flat CF energies and widths, with an intensity rise consistent with the magnetic form factor.
- **Phonon behaviour as expected.** The low-energy phonon at longitudinal q = 0.1 and the LA phonon near 10 meV at q = 0.2 grow by about the Bose factor at high T (D-05, D-06).
- **q-dependent changes of the second CF** in narrower forms. A ≈0.6 meV softening at 300 K for q = 0.4–0.5 (B-03). At 650/750 K, a line 2–3× narrower and taller at q ≥ 0.3 than at 300 K (B-09), broad at q ≤ 0.2 (B-07), on a path where |Q| changes by < 2%, so population and form factor cannot explain the q dependence (B-10). A ≈0.7–1.3 meV higher energy at longitudinal q = 0.3 than at q = 0.4–0.5 (D-10). At high T the longitudinal first-CF peak loses weight with q, unlike at 300 K (D-11). These are consistent with some CF-phonon interaction (E-08, strongest reading).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Temperature-driven changes are not separated from coupling (E-01, E-03)

The largest change in the paper, the second CF dropping from ≈12.7 to ≈11.4 meV, already appears at transverse q = 0.1–0.2 (Fig. 2a), where the TA lies 6–8 meV below. Those low-q values come from broad fits with error bars of ≈±0.4–0.8 meV, but a drop of ≈0.5–1.7 meV from 300 K is seen at every q where the line is fitted, along both paths (Figs. 2a, 4a). It is a largely q-independent temperature effect. The paper puts Fe ordering "below approximately 670 K" (p. 3), so 650 K (T/T_N ≈ 0.97) and 750 K (above T_N) straddle the transition. The cited CF study reports that the Er3+ levels "are strongly dependent on the internal fields" [C-001]. Losing that field would shift the levels and remove splittings, which would also narrow the lines. The paper does not discuss this, and with three temperatures it cannot separate the two effects. No quantity measuring "coupling" is defined, so the claimed rise to 650 K and "slight suppression" at 750 K (E-03) are not measured; the 650 vs 750 K differences are within error. *Resolve:* scans at fixed q at 5–10 temperatures across T_N, and a non-magnetic reference.

#### I-2: No intensity enhancement or spectral-weight transfer in the paper's own fits (B-05, B-09, C-03, E-04, E-05, E-07)

Calculation from the cited level scheme [C-001]: thermal depopulation should lower the ground-state CF intensity by only ≈20–34% from 300 to 650/750 K. This range is insensitive to the unlisted upper levels (B-05), so "strongly suppress" overstates it. The fitted second-CF intensities at transverse q = 0.3–0.5 (Fig. 2b) are 0.49–0.68 (650 K) and 0.26–0.65 (750 K) of the 300 K values (B-09). That is at or below the thermal expectation, and longitudinally there is no systematic excess (Fig. 4b). The high-T peaks are taller only because they are 2–3× narrower (Fig. 2c). The "re-emergence" (E-04) is therefore a narrowing, not recovered weight. "Intensity enhancement" (E-05) and "intensity borrowing" (C-03) have no excess to explain, and the stated weight transfer to the CF (E-07) is contradicted. Phonon intensities, which would show the other side of any transfer, are not reported. Whether Fig. 2b plots integrated intensity or amplitude is not stated; if amplitude, the integrated weight is lower still. *Resolve:* integrated CF and phonon intensities, corrected for thermal factors, with the quantity defined.

#### I-3: Phonon-like dispersion and hybridization are not shown (B-11, C-01, C-02, C-04, C-05, D-10, E-11)

Along the transverse path at high T, the second CF rises only between q = 0.4 and 0.5 (+0.43/+0.48 meV), is flat or falls from 0.3 to 0.4, and at q = 0.5 has the same energy as at q = 0.1 (Fig. 2a; B-11). Calculation: over the paper's "q > 0.3" region, which is the single step q = 0.4→0.5, its slope is 0.46–0.53 of the TA slope (≈0.5 ± 0.25 from two points), and 0.06–0.21 if q = 0.3 is included. So "a slope comparable to that of the TA phonon" and "phonon-like character" (C-02) are not established. The hybridization conclusion (C-05) follows a conditional avoided-crossing paragraph ("If the observed branches exhibit a clear repulsion…") whose condition is never shown, and no modification of the phonon is reported. Along the longitudinal path the second CF runs 1.2–2 meV above the DFT LA. Only its q = 0.3 point departs from the ≈11 meV high-T level seen everywhere else (D-10). The q = 0.3 departure is suggestive of repulsion at one q, not a dispersion that "closely resembles" the LA. Calculation: simple level repulsion from a branch below would push the CF up, yet at 300 K the CF softens as the TA approaches from below (B-04). The sign needs explaining. Narrowing appears only along the transverse path (Fig. 4c), so "both transverse and longitudinal acoustic phonon branches" (E-11) holds only for energy shifts. *Resolve:* a coupled-mode fit with a coupling constant, at finer q.

#### I-4: Peak identities are assumed, not tested (B-10, D-07, D-11, E-02)

All data come from one zone, (2, 0, 4), at |Q| ≈ 3–4 Å⁻¹, where phonon structure factors are large and the Er3+ form factor is small. There is no polarization analysis. The narrow ≈11 meV peak at high T could be a CF-phonon hybrid or a separate phonon branch: Fig. 5a shows weak calculated branches at 10–13 meV for |q| ≈ 0.3–0.5, and a phonon's Bose factor doubles at high T. Nothing in the paper tests which it is (B-10). The "LA phonon near 3.7 meV" at longitudinal q = 0.1 is also doubtful (D-02, Minor, Section 4). The first-CF shift "upward from approximately 5.3 meV to about 7 meV" at q = 0.3 is a single point of unestablished identity, opposite in sign to repulsion from the LA above it (D-07). The raw scans show the high-T first-CF peak losing weight with q (Fig. 3b,c), but its energy is known at two points only, so a systematic energy variation is not shown (D-11). So the first-CF part of the abstract's renormalization claim is not established (E-02). *Resolve:* the same cuts in a second zone of smaller |Q|, or polarization analysis; finer q steps near longitudinal q = 0.1 and 0.3.

#### I-5: DFT locates the branches but does not test coupling, and is not validated (E-06)

The calculation has no CF or magnetoelastic term. Its transverse branch is ≈2–3 meV (≈60%) above the measured TA at q = 0.1–0.2 and has a maximum and dip absent in the data (Fig. 2a). Its LA disagrees with the assigned LA at q = 0.1. It is used to dismiss phonon intensity near 11–12 meV as "very weak" or "extremely weak", whereas Fig. 5 shows weak branches there (D-08, D-14). It does support the LA assignment near 10 meV at q = 0.2 (D-06). *Resolve:* a calculated-vs-measured phonon table and intensities on the measured scale.

#### I-6: Conclusions outrun the evidence (E-08, E-09)

"Compelling evidence for strong CF-phonon coupling" (E-08) is not supported once I-1 to I-5 are taken into account. What stands is evidence consistent with some interaction of the second CF with nearby lattice modes. The generalization to "rare-earth orthoferrites… over an extended region of reciprocal space" (E-09) rests on one compound, one zone and q-dependent effects confined to q ≈ 0.3–0.5. *Resolve:* the I-2 to I-4 measurements; for E-09, a second orthoferrite.

## 4. Minor and cosmetic points

- B-03: the 300 K softening starts at q = 0.4, not 0.3, and ends at 12.1 meV, not 11.8; the narrowing is within ≈2σ.
- B-04: the downward 300 K shift is opposite to repulsion by the TA branch below; another partner mode is needed.
- B-06: the first CF vanishes along the transverse path but is seen along the longitudinal path at the same temperatures, so population is not the main cause.
- B-07: at q = 0.1–0.2, high T, the fits return a broad component of undiminished weight. The q = 0.2, 650 K transverse scan is listed in the Fig. 1b legend but not shown.
- B-08, D-09: text energies (11.8, 11.4 meV) are 0.25–0.9 meV above the fitted values.
- D-01: says the LA is identified "only" at q = 0.1, but the paper assigns it at q = 0.2 at high T.
- D-02: the "LA phonon near 3.7 meV" at longitudinal q = 0.1 would be slower than the measured TA (calculation: ≈2.8 vs ≈3.4 km/s), ≈3 meV below the paper's DFT LA (≈6.9 meV), and on a convex branch with the q = 0.2 LA at ≈10 meV. Only the hedged "merging" scenario (D-12) uses it.
- D-08, D-14: Fig. 5b shows weak, not "very/extremely weak", phonon intensity at 9–14 meV beyond q ≈ 0.3.
- D-12: the "merging" scenario is hedged and rests on D-02 and D-11.
- D-13: no 300 K first-CF longitudinal intensities are plotted. The transverse 300 K first-CF intensity and width do vary with q, but this is not discussed.
- E-10: an outlook statement too vague to test.
- A-06 (cosmetic): vibronic states in Ho2Sn2O7 and Ho2Ge2O7 are reported in [8]. Refs. [9] (judged from its title; record only, unverified) and [10] (abstract) are magnetic studies of those materials.
- Labelling: the Fig. 4a orange point at q = 0.1 has no legend entry. Fig. 4c's temperature colours are swapped relative to 4a,b. Fig. 5b's axis reads (2+q, 0, 4+2q) against the measured (2−q, 0, 4−2q). Vertical offsets in Figs. 1, 3 are not stated. The open symbol in Fig. 2b (q = 0.2) is unexplained. A q = 0.4, 650 K first-CF point is mentioned but not plotted. Typos: "650k", "transversion", "antimagnetic", "hardly to be seen", and a stray "2" citation on p. 5.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All 25 reference records match their DOIs, and none carries a notice (Phase 1).
- [14] (C-001, arXiv full text) gives calculated Er3+ levels of 5.79 and 13.43 meV, so it supports the cited 5.5/12.5 meV in part. It also reports a strong internal-field dependence of the levels, which the paper does not use and which bears on I-1.
- [12] (C-003, full text) supports its citation and serves as the benchmark of practice: separation by zone and temperature, and a fitted coupling constant.
- [8] (C-002, full text) supports its citation.
- [10] (C-004, abstract) does not support the vibronic statement it is cited for.
- [16] (C-007, abstract) supports its citation for resolution-convoluted fitting.
- [9] (C-005), [2] (C-006) and [15] (C-008) could be reached as records only.

## 7. Methods

- Instrument configuration: Ef and resolution are not stated, which matters for the ≈1.5 meV widths (Topic 1).
- Fit model: undisclosed, and several findings depend on fit choices. The raw scans with fits are a sound feature (Topic 2).
- Magnetic vs nuclear separation: absent; this is the most consequential gap (Topic 3).
- Temperature series: three points straddling T_N, and no thermal-factor calculation. The 300 K data serve as a partial baseline (Topic 4).
- DFT: not validated against the measured phonons. The neutron weighting via Euphonic is appropriate (Topic 5).
- Uncertainties: error bars are plotted, but the text values carry none, and several effects are 1–2σ (Topic 6).
- Labelling inconsistencies (Topic 7).
- No data or code availability statement (Topic 8).

## 8. What would settle the open questions

1. **(Smallest set for the Major findings.)** Repeat the key transverse and longitudinal cuts at an equivalent reduced q in a zone of smaller |Q| (or with polarization analysis), to test whether the narrow ≈11 meV peak follows the Er3+ form factor or |Q|² phonon scaling (I-4, I-2, I-3).
2. **(Smallest set.)** Integrated intensities of CF and phonon peaks at each q and T, with the quantity defined, compared with thermal factors computed from the CF scheme of [14] (I-2).
3. **(Smallest set.)** A temperature series at fixed q across the Fe T_N (≈600–700 K in small steps, plus a lower-T reference), to separate the q-independent level shift and narrowing from q-dependent coupling (I-1).
4. A coupled-mode (magnetoelastic) fit to the TA/LA and second-CF energies at finer q, giving a coupling constant with uncertainty (I-3, I-6).
5. Ef, resolution and the fit model; text values with uncertainties (Topics 1, 2, 6).
6. A calculated-vs-measured phonon comparison and the DFT magnetic state (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: Spectral modifications observed as a consequence of CF-phonon coupling | established in part |
| E-02: Renormalization of first and second CF along both directions | established in part |
| E-03: Coupling effects grow to 650 K, slightly suppressed at 750 K | established in part |
| E-04: Thermally weakened CF peaks re-emerge through interaction with phonons | established in part |
| E-05: Hybridization signatures (renormalization, intensity enhancement, narrowing) | established in part |
| E-06: DFT phonon calculations support the coupling interpretation | established in part |
| E-08: Compelling evidence for strong CF-phonon coupling | established in part |
| E-09: Orthoferrite CF excitations couple strongly over an extended region | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth and Laue check | 1 | Supported | none | Medium |
| A-02 | Taipan configuration | 1 | Supported | none | High |
| A-03 | Resolution-convoluted fitting | 1 | Supported | none | High |
| A-04 | CF energies from earlier work | 1 | Supported | none | High |
| A-05 | DFT phonon method | 1 | Supported | none | High |
| A-06 | Literature on hybrid CF-phonon states in Ho pyrochlores | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | TA phonon assignment | 1 | Supported | none | High |
| B-02 | Two weakly dispersing CF peaks at 300 K | 1 | Supported | none | High |
| B-03 | Softening and narrowing of the second CF at 300 K | 2 | Partially Supported | Minor | Medium |
| B-04 | Second CF interacts with the TA branch at 300 K | 2 | Partially Supported | Minor | Medium |
| B-05 | Thermal population strongly suppresses CF transitions at 650/750 K | 1 | Partially Supported | Major | Medium |
| B-06 | First CF disappears at high T due to thermal effects | 1 | Partially Supported | Minor | Medium |
| B-07 | Second CF hardly seen at q = 0.1–0.2 at high T | 1 | Partially Supported | Minor | Medium |
| B-08 | Well-defined excitation near 11.8 meV at q = 0.3–0.5 | 1 | Partially Supported | Minor | High |
| B-09 | High-T peak sharper and more intense than at 300 K | 2 | Partially Supported | Major | Medium |
| B-10 | Momentum dependence beyond thermal effects, consistent with coupling | 2 | Partially Supported | Major | Medium |
| B-11 | Weak positive dispersion of the second CF at high T | 2 | Partially Supported | Major | Medium |
| C-01 | Dispersion shows strong coupling | 2 | Unsupported | Major | Medium |
| C-02 | CF slope comparable to TA slope | 2 | Unsupported | Major | Medium |
| C-03 | Intensity borrowing and lifetime change | 2 | Unsupported | Major | Medium |
| C-04 | Strong evidence for substantial hybridization | 2 | Unsupported | Major | Medium |
| C-05 | Strong hybridization modifies both CF and phonon | 2 | Unsupported | Major | High |
| D-01 | LA phonon clearly identified only at q = 0.1 | 1 | Partially Supported | Minor | High |
| D-02 | LA phonon near 3.7 meV at q = 0.1 | 1 | Unsupported | Minor | Medium |
| D-03 | Two CF peaks at 5.3 and 12.5 meV at 300 K | 1 | Supported | none | High |
| D-04 | No anomalies at 300 K; weak CF-LA coupling | 1 | Supported | none | Medium |
| D-05 | At q = 0.1 high T, the 12.5 meV CF is absent and the low-energy mode is stronger | 1 | Supported | none | Medium |
| D-06 | The q = 0.2 high-T peak near 10 meV is the LA phonon | 1 | Supported | none | Medium |
| D-07 | At q = 0.3, the first CF shifts to ≈7 meV and the second to ≈12 meV | 2 | Partially Supported | Major | Medium |
| D-08 | The ≈12 meV feature at q = 0.3 is the second CF, as DFT LA intensity is weak | 1 | Partially Supported | Minor | Medium |
| D-09 | At 750 K the second CF softens to ≈11.4 meV and the first CF disappears | 1 | Partially Supported | Minor | High |
| D-10 | The second CF follows the LA dispersion, giving strong evidence of CF-LA coupling | 2 | Partially Supported | Major | Medium |
| D-11 | The first CF's energy and weight vary systematically with q | 2 | Partially Supported | Major | Medium |
| D-12 | First CF merges with the LA near q = 0.1 | 2 | Unsupported | Minor | Medium |
| D-13 | q-independent first-CF intensity at 300 K shows an uncoupled CF | 1 | Unsupported | Minor | Medium |
| D-14 | DFT LA intensity extremely weak near the zone boundary; the 11 meV peak is the second CF | 1 | Partially Supported | Minor | Medium |
| E-01 | Spectral modifications observed as a consequence of CF-phonon coupling | 2 | Partially Supported | Major | Medium |
| E-02 | Renormalization of first and second CF along both directions | 2 | Partially Supported | Major | Medium |
| E-03 | Coupling effects grow to 650 K and are slightly suppressed at 750 K | 2 | Partially Supported | Major | Medium |
| E-04 | Thermally weakened CF peaks re-emerge through interaction with phonons | 2 | Partially Supported | Major | Medium |
| E-05 | Hybridization signatures (energy renormalization, intensity enhancement, narrowing) | 2 | Partially Supported | Major | Medium |
| E-06 | DFT phonon calculations support the coupling interpretation | 1 | Partially Supported | Major | Medium |
| E-07 | Spectral-weight transfer from phonon to CF | 2 | Contradicted | Major | Medium |
| E-08 | Compelling evidence for strong CF-phonon coupling | 2 | Partially Supported | Major | Medium |
| E-09 | Orthoferrite CF excitations couple strongly over an extended region of reciprocal space | 2 | Partially Supported | Major | High |
| E-10 | ErFeO3 established as a model system | 1 | Unsupported | Minor | Medium |
| E-11 | Signatures in both TA and LA branches, more pronounced at high T | 2 | Partially Supported | Major | Medium |

Counts: 11 Supported, 26 Partially Supported, 9 Unsupported, 1 Contradicted, 0 Cannot Evaluate (47 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Deng, Physica B 726, 418310 (2026) [paper's ref. 14], read as arXiv:2505.04976 | full_text | confirmed |
| C-002 | Gaudet et al., PRB 98, 014419 (2018) [ref. 8], read as arXiv:1805.08909 | full_text | confirmed |
| C-003 | Čermák et al., PNAS 116, 6695 (2019) [ref. 12], read as arXiv:1812.01020 | full_text | confirmed |
| C-004 | Zhou et al., PRL 108, 207206 (2012) [ref. 10] | abstract | confirmed |
| C-005 | Matsuhira et al., JPCM 12, L649 (2000) [ref. 9] | metadata | unverified |
| C-006 | Thalmeier & Fulde, PRL 49, 1588 (1982) [ref. 2] | metadata | unverified |
| C-007 | Deng & McIntyre, J. Appl. Cryst. 58, 2149 (2025) [ref. 16] | abstract | confirmed |
| C-008 | Danilkin & Yethiraj, Neutron News 20, 37 (2009) [ref. 15] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists, and none was missing.
- Refs. [2], [9] and [15] were reached as bibliographic records only, and [10] and [16] as abstracts. No verdict rests on the content of the three records-only sources.
- [14] was read in its arXiv preprint version, not the published Physica B version.
- Values were read from figure images (400 dpi crops) with the stated reading uncertainties. Raw data were not available.
- Lattice parameters for |Q| were assumed (a ≈ 5.26 Å, c ≈ 7.59 Å); the paper gives none. The |Q| conclusions (transverse path ⊥ Q, |Q| constant to < 2%) are insensitive to percent-level changes in them.
- The thermal-population estimate uses the five levels listed in [14], with the three unlisted doublets swept from 30 meV to infinity. Its result (20–34% reduction) is a calculation, not a measurement.
- The instrument resolution was not known. The comment on ≈1.5 meV widths being near resolution is a flag for an expert, not a finding.
- Fig. 2b's "intensity" could not be confirmed as integrated or amplitude; the I-2 finding holds under either reading.
