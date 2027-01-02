# Review of "Tunable flat band on the surface of a rhombohedral kagome ferromagnet"

| | |
|---|---|
| Paper | arXiv:2609.19857v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a small dI/dV peak near the Fermi energy on a cleaved surface of the kagome ferromagnet Fe3Sn2, and identifies it with a flat surface band produced by rhombohedral stacking, seen in slab calculations. The measurements establish the peak, the appearance of extra weight near +1.5 mV as an out-of-plane field rotates the moments, and an upward shift of the peak that continues to ±9 T. They do not by themselves show that the peak is a flat band at the zone corners; that, the interlayer-hopping mechanism and the valley splitting rest on calculation. The most important single gap is that no calculation shown reproduces the shift that continues above saturation, although the abstract says all the field behaviour is reproduced. The v1 PDF also lacks the appendices and supplement it cites, so the methods cannot be checked. No claim was found contradicted, and no headline claim fails in every form.

**In plain language.** A very sensitive microscope found a small bump in the number of available electron states at the surface of a magnetic metal, and the bump moves in a magnetic field. Computer models offer a sensible explanation: electrons that barely move, confined to the top layer. The experiment agrees with that explanation but does not prove it, and one part of the explanation has not been calculated.

## 2. What the paper establishes

- A near-zero-bias peak of a few meV width exists on the studied termination, over three bias ranges (C-01).
- Extra weight near +1.5 mV grows with out-of-plane field up to about 1 T, equally for both signs, and follows the magnetization (E-02, E-04). The in-plane field has a much smaller effect (E-01, E-02).
- The peak moves up by about 2.2 to 2.5 mV from 0 to ±9 T, about 1.6 mV of it above saturation (E-03). The two field laws differ (E-05).
- The slab calculation contains a narrow minority-spin band at K̄ near E_F with strong surface weight (D-01, D-02), which splits between valleys when the moments point along c (F-01).
- The background theory on rhombohedral stacking and Fe3Sn2 nodal lines is consistent with the opened sources (A-03, A-05), and the magnetometry statements with Prodan et al. (A-06, E-04).
- Well done: spin- and surface-resolved calculations; in-plane and both-polarity field controls; setpoints and lock-in amplitudes in the captions; the text states that the assignment is tentative at first and that the shifting-peak picture is qualitative.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The flat-band assignment is inferred from calculation, not measured (D-03, F-03)

A dI/dV peak on one termination does not measure dispersion or momentum. The windowed partial DOS of Fig. 5g,h includes only states near K̄ and K̄′, so reproducing two peaks with it shows compatibility, not that no other state contributes; h1 and h2 are left unexplained. Quasiparticle interference, photoemission, or a termination comparison would test the assignment.

#### I-2: The interlayer-hopping mechanism is not isolated (D-04, H-01)

The mechanism is shown for a simplified uniform ABC model and supported by nodal-line theory [C-005, C-007]. No calculation for Fe3Sn2 scales or removes interlayer hopping or decomposes the band, and the experiment cannot distinguish origins. "Demonstrate experimentally an alternative mechanism" should read as evidence compatible with it. A Wannier or slab calculation with interlayer terms varied would settle it.

#### I-3: Valley splitting as the origin of the fine structure (F-04)

The data show weight appearing near +1.5 mV, where a hump is already present at zero field, as the moments rotate. Valley is not resolved. The calculation offers a consistent explanation; Yin et al. found large magnetization-direction-dependent shifts of a different state on Fe3Sn2 [C-003], so other spin-orbit effects are not excluded.

#### I-4: The field shift: attribution and "all reproduced" (G-05, G-04, G-06)

The slab calculation moves the main peak from −6 to −3 meV when the moments rotate (Fig. 5g,h), but no figure applies a field to a band or DOS and computes the shift that continues above 1 T. Fig. 6e gives orbital moments; the text says they "may explain" the shift. Two further points. (a) The flat band is minority spin, so spin Zeeman alone raises it by 0.058 meV/T (0.52 meV at 9 T), which is not discussed. Between 1 and 9 T the measured slope, averaged over polarities, is 0.197 ± 0.03 meV/T (0.22 by a straight-line fit to all four fields), an effective 3.4 to 3.7 µB, leaving about 2.4 to 2.7 µB beyond spin if E_F stays fixed: an orbital-size contribution is likely, but not tied quantitatively to this band. (b) In Fig. 6e the K̄′ disk is negative on its rim and weakly positive inside, so the sign and size of the DOS-peak shift need the weighted calculation. A similar upward shift, 0.17 meV/T, was reported for a frustrated-kagome flat band in Co3Sn2S2 [C-001], so the shift does not identify a rhombohedral surface band.

#### I-5: Spatial reproducibility is asserted, not shown (C-03)

Two crystals were studied (Sec. II A), but the paper does not say the peak was seen on both; no spectra versus position, counts or second location are shown, and the cited appendix is absent. Line cuts or grids on both crystals would resolve it.

## 4. Minor and cosmetic points

- C-04: peak s is near −3 mV in Fig. 3a,b and −5.1 mV in Fig. 4 at zero field; at 1 T both s and s* are offset by about 2 mV between the figures, with equal separation. The offset is comparable to the 9 T shift. Please explain (location, tip or bias reference).
- E-01: the s* window rises monotonically from 0.869 to 0.895 between B∥ = 0 and 3 T, about a quarter of the B⊥ effect.
- F-02: "closely matches" at the meV level is not supported by a stated DFT energy accuracy.
- B-02, B-03, B-04: the termination and wide-range comparison are qualitative; the Lin et al. spectrum could not be opened; bulk DOS is not shown.
- G-02: Kane-Mele SOC is inactive for in-plane spins in the model, but the cited work reports that Fe3Sn2 goes beyond it [C-003].
- G-08: the bulk orbital signature rests on the missing supplement.
- C-02: h2 looks about as narrow as s in Fig. 4a.
- A-07: 1 T is a saturation field, not a coercive field.
- Fig. 6f label is the inverse of the ratio in the text; "Fig. 4(f)" should be 4(g)/(i) for |M⊥|; "m∥" at the start of Sec. III should be m⊥; momentum axes are k/2π.
- Prior work: ref. [30] reports a flat band near E_F in Fe3Sn2 (abstract) [C-002], and ref. [8] a similar field shift [C-001]; neither is discussed in that light.
- Appendices A, B, the Supplemental Material and a data statement are missing.

## 6. References

Supports: [16], [17], [44], [46] for the statements checked. Supports in part: [29] (the narrow Kane-Mele statement). Could not be read well enough: [30] (abstract only), [48] (not available). Other references were checked for their records only: 50 of 51 match, and the one flagged year is a text-extraction artefact.

## 7. Methods

STS: peak seen across ranges and polarities, but positions, repeats and the energy reference are not given. Processing: normalization and window stated; peak finding not stated and no peak decomposition. Controls: in-plane and reversed fields are good; no bilayer or temperature comparison. Calculations: informative projections, but settings are unavailable, integration is windowed and no field-dependent calculation is shown. Availability: no data or code statement, appendices missing.

## 8. What would settle the open questions

No Critical finding. Most decisive first:

1. Surface DOS versus B⊥ with −m(k)·B and spin Zeeman for the DFT or TB band, against Fig. 4i (I-4).
2. Quasiparticle-interference maps at the peak energy versus B⊥ (I-1, I-3).
3. A slab calculation with interlayer hopping varied (I-2).
4. Spectra along lines, on both crystals and with a second tip, with the energy reference stated (I-5, C-04).
5. Bilayer-termination spectra and B∥ azimuth dependence (I-1, E-01).
6. Appendices, supplement and data release.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: calculated flat band near K̄ at E_F | established (as a calculation) |
| D-02: confined to the surface layer | established (as a calculation) |
| D-03: Fe3Sn2 hosts a flat band, seen as a sharp peak | established in part |
| D-04: flattening by interlayer hopping | established in part |
| E-03: persistent diamagnetic shift | established |
| F-04: fine structure from valley splitting | established in part |
| G-05: shift due to orbital moments | established in part |
| G-06: all reproduced by calculations | established in part |
| H-01: mechanism demonstrated experimentally | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | kagome flat band | 1 | Supported | none | High |
| A-02 | usual explanation | 1 | Supported | none | Medium |
| A-03 | N-layer surface bands | 1 | Supported | none | High |
| A-04 | novelty of surface flat band | 1 | Supported | none | Low |
| A-05 | nodal lines and surface states | 2 | Supported | none | High |
| A-06 | spin reorientation | 1 | Supported | none | High |
| A-07 | wording of the 1 T field | 1 | Partially Supported | Cosmetic | High |
| B-01 | lattice spacing | 1 | Supported | none | Medium |
| B-02 | termination identified by comparison | 1 | Cannot Evaluate | Minor | Low |
| B-03 | wide-range DFT match | 2 | Partially Supported | Minor | Medium |
| B-04 | surface versus bulk origin | 2 | Unsupported | Minor | Medium |
| C-01 | peak s exists | 2 | Supported | none | High |
| C-02 | narrowest feature | 1 | Partially Supported | Minor | Medium |
| C-03 | spatial reproducibility | 2 | Cannot Evaluate | Major | High |
| C-04 | peak energy differs between figures | 1 | Partially Supported | Minor | High |
| D-01 | calculated flat band at K | 2 | Supported | none | Medium |
| D-02 | surface localization | 2 | Supported | none | Medium |
| D-03 | peak taken as a flat band | 2 | Partially Supported | Major | Medium |
| D-04 | mechanism of flattening | 2 | Partially Supported | Major | Medium |
| D-05 | remnant frustrated bands | 1 | Supported | none | Medium |
| E-01 | in-plane field control | 2 | Partially Supported | Minor | Medium |
| E-02 | s* weight follows magnetization | 2 | Supported | none | High |
| E-03 | upward shift of peak s | 2 | Supported | none | Medium |
| E-04 | moment orientation | 1 | Supported | none | High |
| E-05 | two field responses differ | 2 | Supported | none | Medium |
| F-01 | valley splitting in DFT | 2 | Supported | none | Medium |
| F-02 | meV agreement with DFT | 2 | Partially Supported | Minor | Medium |
| F-03 | reproduction taken as confirmation | 2 | Partially Supported | Major | Medium |
| F-04 | s* as valley splitting | 2 | Partially Supported | Major | Medium |
| G-01 | ingredients of the TB model | 2 | Supported | none | Medium |
| G-02 | in-plane SOC approximation | 1 | Partially Supported | Minor | High |
| G-03 | calculated orbital moments | 2 | Supported | none | Medium |
| G-04 | predicted shift from moments | 2 | Partially Supported | Major | Medium |
| G-05 | shift attributed to orbital moments | 2 | Partially Supported | Major | Medium |
| G-06 | calculations said to reproduce all | 2 | Partially Supported | Major | High |
| G-07 | quantum geometry ratio | 2 | Supported | none | Medium |
| G-08 | bulk orbital signatures | 2 | Cannot Evaluate | Minor | Medium |
| H-01 | mechanism demonstrated experimentally | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yin et al. 2019, Nat. Phys. 15, 443 (read as arXiv:1901.04822v2) | full_text | confirmed |
| C-002 | Lin et al. 2018, Phys. Rev. Lett. 121, 096401 | abstract | confirmed |
| C-003 | Yin et al. 2018, Nature 562, 91 (arXiv:1810.00218v1) | full_text | confirmed |
| C-004 | Prodan et al. 2025, Phys. Rev. B 111, 184442 (arXiv:2502.03239v1) | full_text | confirmed |
| C-005 | Fang et al. 2022, Phys. Rev. B 105, 035107 (arXiv:2103.08803v1) | full_text | confirmed |
| C-006 | Koshino and McCann 2009, Phys. Rev. B 80, 165409 (arXiv:0906.4634v1) | full_text | confirmed |
| C-007 | Heikkilä and Volovik 2011, JETP Lett. 93, 59 (arXiv:1011.4185v2) | full_text | confirmed |

The benchmark sources printed on the method's checklist cards were not opened and support no finding; ad hoc items P-9, P-11 and P-12 are unverified judgement.

## Appendix C: Limits of this review

- Appendices A, B and the Supplemental Material were not available; DFT, TB and STM details could not be checked.
- Ref. [30] read as abstract only; its spectrum was not compared.
- Sources read as arXiv versions, not published versions.
- The novelty search (A-04) was two web searches, not a systematic survey. A 2025-26 Chinese Physics B article on Fe3Sn2 seen in search results could not be opened (host blocked) and is not relied on.
- Values read from plots carry the reading uncertainties given. The spin-Zeeman estimate assumes g = 2 and a fixed E_F.
- No raw data were available.
