# Review of "Digitally-alloyed magnetic topological insulator nanostructures grown via stencil mask molecular beam epitaxy"

| | |
|---|---|
| Paper | arXiv:2611.18280, version v1 (13 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page fetched 2026-12-18: no correction, retraction or ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6). Phase 7: sub-agent, claude-sonnet-5-5 as inherited; effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Cr-doped (Bi,Sb)2Te3 films by sequential ("digitally alloyed") Bi, Cr, Sb deposition and Te annealing through a Si3N4/SiO2 stencil mask, and measures magnetotransport on Hall bars of nine devices: four Cr contents (x = 0.019–0.06) at 3 µm width, and five widths (3 µm to 100 nm) at x = 0.051. What holds: devices of all widths were made and show ferromagnetic hysteresis in Rxy; the coercive field rises with Cr content (12 to 160 mT at 1.5 K); Rxx(0) scales as 1/W within about ±20 % over a factor 30 in width; Bc varies by 15 % (111–130 mT) with no systematic width dependence down to 100 nm. What does not hold as written: the abstract's "indications that the Fermi energy is located inside the bulk band gap" (the only temperature trend is logarithmic in T, not activated, the gate does not reach neutrality, and the Hall density, if taken at face value, is a bulk-band density), "charge puddles" (a hypothesis, not tested), and, as a caveat of lower weight, the sentence that the EDX analysis eliminates the suspicion that the mask hinders deposition for narrow structures (the EDX comparison covers 1 µm and 5 µm only; for 100–500 nm bars the width dependence of Rxx and Bc, Figs. 7a, 7b, is the better evidence that the deposit is not much reduced). The most important reason is the first: the headline physical inference rests on one ambiguous Rxx(T) curve and a citation that could not be read.

**In plain language.** The authors show that they can grow tiny magnetic topological-insulator bars directly in a vacuum chamber, using a shadow mask, and that the bars behave magnetically as expected, at widths down to 100 nanometres. They also say their data hint that the electrons sit in the "right" energy window for exotic quantum effects. The measurements do not show that: the electrical behaviour fits an ordinary disordered metal as well. The devices also carry far smaller quantum-Hall-type signals than the same group's earlier, conventionally grown films, which the paper does not discuss.

## 2. What the paper establishes

- Hall bars with nominal widths from 3 µm to 100 nm were grown with the shape set by a stencil mask, capped in situ, and measured (A-01; Figs. 2, 7).
- The coercive field at 1.5 K increases monotonically with Cr content, almost linearly, and the temperature at which hysteresis closes rises with it (E-01, E-02, E-06).
- Rxx(0) varies as 1/W within about ±20 % from 3 µm to 100 nm, evidence that the electrically active width follows the mask and that the sheet resistance does not change appreciably with width (F-04), and Bc has no systematic width dependence beyond ≈ 10–15 % (F-03).
- Rxx decreases monotonically with temperature (−11 % between 1.6 and 13.8 K) and the gate response of one 1 µm bar is electron-like and monotonic over ±10 V (C-01, D-01); Bc is independent of gate voltage in that range (D-02).
- The anomalous Hall resistance is below 1 % of h/e² in every device (G-03), and the paper states this limitation itself, along with the caveats on coercivity as a measure of order (C-04, C-05).
- Methods done well: raw Rxx and Rxy curves are shown for every device in the Supplement; the Hall-analysis limitation is acknowledged in the main text; the conclusions on magnetism are worded as "transport signatures".

## 3. Main problems

### 3.1 Critical

No Critical findings.

### 3.2 Major

#### I-1: The Fermi-level position is not determined (G-01)

The abstract reports "indications that the Fermi energy is located inside the bulk band gap". The evidence offered is (i) dRxx/dT < 0 (Fig. 4d), (ii) a monotonic gate response of Rxx(0), 54.7 to 45.8 kΩ between −10 V and +10 V, i.e. 16 % of the −10 V value or 18 % of the zero-gate value (Fig. 5d), (iii) small Rxy. On the figure, the seven points of Fig. 4d are linear in ln T (R = 20.03 − 0.99 ln T kΩ, rms residual 0.017 kΩ, R² = 0.9995; Phase 7 recomputation from the plotted markers), whereas an Arrhenius fit gives an activation energy of ≈ 0.2 K, about four orders of magnitude below the bulk gap of order 0.1–0.3 eV (gap value recalled, not checked). A logarithmic dependence together with the zero-field cusp of Fig. 4a is the usual signature of weak localisation or interaction corrections in a disordered conductor, which needs no gap (standard result, benchmark Lee and Ramakrishnan, not opened, C-009). The gate sweep shows no extremum and no Hall sign change, so neutrality is not reached; the second gated device (Fig. S3b) shows no clear gate dependence. The Hall density, 5–10 × 10^13 cm⁻² (Fig. 6c) and 1–5 × 10^14 cm⁻² (Fig. 7c), is a degenerate bulk-band value (≈ 8 × 10^19 cm⁻³ at 10^14 cm⁻² in 13 nm) unless discounted as puddle-affected, a step the paper takes (E-05) without testing it. The one citation offered for the inference, [28], could not be read (C-07). The paper words the inference as "indications" and ties it to a trend "previously reported for strongly disordered CBST films, where the Fermi energy is located within the bulk band gap [28]" (Sec. III A); that hedge does not answer the finding, because the abstract still offers the gap as the inference to take away, the Hall analysis it would need is itself called unreliable by the paper (p. 6), and the one citation could not be read. The narrower statement that stands: transport is strongly disordered and insulating-like in the sense dR/dT < 0, with the Fermi-level position undetermined. What would resolve it: a gate sweep through the Hall-sign change and Rxx maximum, or an ln-T versus activated analysis with magnetoconductance fits, on the same material.

#### I-2: Charge puddles are inferred, not shown (G-02)

The abstract states that "disorder and charge puddles affect the transport behaviour". Disorder is well supported (Rxx(0) ≈ 20–33 kΩ for 3 µm bars, Fig. S2, and ≈ 0.5 MΩ at 100 nm, AHE 0.2–0.9 % of h/e², ln-T dependence). Puddles are inferred from a small Rxy, "modulations" of Rxy at high field in Fig. 5c (of order ±10 Ω, similar to the noise on other low-signal curves, with no repeat sweep) and the n2d trend with Cr (E-05). The authors' earlier work [15] tests the puddle picture by a Hall sign change and a diverging apparent n2d near neutrality (C-001, opened), which are not seen here; the present trend is also open to changes of Bi:Sb with Cr, secondary phases at x = 0.06 (Fig. S1) and sample-to-sample variation (Rxx(0) of the four set-A bars at 1.5 K is non-monotonic in x: ≈ 20.2, 30.6, 19.7, 32.5 kΩ). The main text does hedge the inference ("hint towards", "A possible explanation", and Hall densities that "might not produce the true value", Secs. III A–C), but the abstract says puddles "affect" the transport and the Conclusion says implications of disorder and charge puddles "are found"; the limitation is not carried into the conclusions, so the finding stays Major. What would resolve it: gate-dependent Hall and Rxx(B) through neutrality, or a local probe.

## 4. Minor and cosmetic points

- B-02, B-03: the Conclusion says the analysis "eliminates the suspicion that the stencil-mask hinders the deposition of materials for narrow structures". The EDX evidence is one overlay of two Cr-Kα spectra from a 1 µm and a 5 µm bar of a sister sample at x ≈ 0.03 (Fig. 3b), compared by eye on raw, unnormalised counts (peak ≈ 50 counts per channel; counting statistics are ≈ ±3–5 % on the peak area, so the limit is the missing normalisation and the 9 % difference in lamella thickness, 12.8 against 14 nm). The 500, 300 and 100 nm bars were not analysed. The authors later use the thinner 1 µm bar to explain a Bc trend (F-02), so the sentence both denies and relies on a hindrance. The conclusion itself is nonetheless supported elsewhere in the paper (Phase 7 defence pass): R·W is 42–60 kΩ·µm for all five widths (Fig. 7b) and Bc, which rises by about 3.4 mT per 0.001 of x (Fig. 6b), is 111–130 mT from 100 nm to 3 µm (Fig. 7a), which bounds any Cr deficit at 100 nm to roughly 7–12 % if Bc depends on x alone. What stands: Cr uptake at 1 µm is similar to that at 5 µm, and the width dependence of Rxx and Bc gives no sign of a large reduction down to 100 nm; the sentence should cite those data and not the EDX. Severity Minor. What would resolve it: quantified Cr/(Bi+Sb) ratios and thicknesses of lamellae from all widths of one growth run.
- A-02 "fully in-situ": the Methods list ex-situ mask removal, etching, contacting and gating; shaping and capping are in situ. A global Al2O3 cap, moreover, is the layer that [16] says prevents high-quality superconductor–TI interfaces (body text of [16], C-002), which is the paper's stated motivation (G-06, C-002).
- A-03: "high quality" has no quality measure (no XRD, RHEED). The same group's co-evaporated films [15] reach an AHE of ≈ 0.5 h/e² (≈ 13 kΩ) at ≈ 2 % Cr with |n2d| ≈ 1–2 × 10^12 cm⁻² at 1.2 K (C-001, Supp. Table III); here the AHE is 62–245 Ω (≈ 0.2–0.9 % of h/e²) and n2d is 5–10 × 10^13 cm⁻², some 30–60 times larger, at a comparable nominal Cr content (the definitions of Cr content may differ). The paper does not compare.
- A-04: the growth trade-offs (1 to 1.25 QL per cycle; anneal temperature) are asserted without data. A-05: compositions rest on RBS reports in a deposit [27] without a printed identifier, not located here.
- C-03: "Between 8 and 10 K Bc vanishes" is bracketed by the data at 7.3 K (≈ 7 mT) and 10.3 K (0). C-04: "marks the transition" is withdrawn by the paper's own next sentences. C-06: "Above 10 K the sample is behaving paramagnetic in Rxy" is not tested; an AHE of ≈ 130 Ω persists at 14 K.
- D-03: gate-independent Bc is compatible with, but does not discriminate, the carrier-independent Van Vleck mechanism; Ye et al. [40], cited by the paper elsewhere, report carrier-mediated order (C-003).
- E-05: the puddle explanation of the n2d trend is untested. F-01/F-02: Bc vs W is not monotonic, and the thickness explanation runs the wrong way for the 1 µm bar and contradicts the small thickness dependence seen in [15]. F-05: n2d spans a factor 5 with no uncertainty. B-05: the TEM/EDX samples are sister samples at x ≈ 0.03, not the measured devices.
- Inconsistencies of labelling: the Fig. 5 device is called "from set B" with x = 0.032 and W = 1 µm, but set B is x = 0.051; the text says temperature series exist for all bars while Fig. S3b has none for 500 nm; "x = 0.6" for 0.06 (p. 8); Rxx is called a "sheet resistance"; Fig. 7b (≈ 494 kΩ at 100 nm) and Fig. S3d (≈ 540–558 kΩ at B ≈ 0) differ by ≈ 10 %.
- G-06: [16] supports in-situ fabrication for S–TI interfaces (C-002, opened); it contains no controlled in-situ versus ex-situ comparison.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Opened in full: [15] (Karthein et al.; supports E-07 and G-08, offers the puddle mechanism, and shows the AHE magnitude and n2d against which the present devices should be read; Phase 7 corrected the temperature and n2d the review had attached to it), [40] (Ye et al.; supports in part the trend with Cr, and reports carrier-mediated ferromagnetism, which the paper does not mention when it infers a Van Vleck mechanism). Also opened in full: [16] (Schüffelgen et al.; supports in-situ S–TI fabrication with transparent interfaces and contains no in-situ versus ex-situ comparison). Abstract only: [41] (Gultom et al.; supports Cr as p-type). Not read, beyond the record and a summary: [28], [12], [13] (the stated basis of the Fermi-level and Van Vleck arguments). All 38 references that carry an identifier match their records; none carries a notice.

## 7. Methods

Growth and mask fabrication are demonstrated by working devices, but growth parameters and quality measures are not given (Topic 1). The sample sets, compositions and device identities contain inconsistencies and rest on an unlocated deposit (Topic 2). TEM/EDX is qualitative and limited in width range (Topic 3). Geometry (L/W) and measurement settings are not stated and n2d has no uncertainty (Topic 4). The step from transport to Fermi-level position and to puddles lacks a discriminating measurement (Topic 5). Magnetic order is inferred from transport only, with candid caveats (Topic 6). One device per condition (Topic 7). Raw curves for every device are in the Supplement; the data deposit has no printed identifier (Topic 8).

## 8. What would settle the open questions

Smallest set for the Major findings: a gate sweep through the Hall-sign change and Rxx maximum on a Hall bar of the same material, with Rxx(T, B) fitted to weak-localisation and activated forms (I-1, I-2). Further: (2) quantified Cr/(Bi+Sb) ratios and thicknesses by EDX/TEM from lamellae of the 500, 300 and 100 nm bars of one run (B-02, B-03); (3) XRD or RHEED of the Hall-bar film and a co-evaporated reference grown with the same cells, with AHE and n2d compared (A-03); (4) magnetisation or AHE-amplitude Tc and a carrier-density series (D-03, C-04, C-06); (5) device table with L, W, t, current, sweep, symmetrisation, n2d fit window and uncertainty, and the deposit DOI (A-05, F-05); (6) replicate devices (F-01, F-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: a method for growing MTI nanostructures by digital alloying with in-situ stencil shaping | established |
| C-05: the FM-to-PM transition in Rxy is observed and discussed | established |
| E-06: Bc and the temperature of vanishing coercivity behave as expected with Cr | established |
| F-03: no significant width dependence of Bc | established (to about 10–15 %, single devices) |
| F-04: Rxx(0) follows 1/W | established (within about ±20 %, L not stated) |
| G-01: indications that EF lies in the bulk gap | established in part (disordered, insulating-like transport; EF position not determined) |
| G-02: disorder and charge puddles affect transport | established in part (disorder shown; puddles hypothesised) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Method of in-situ shaped, digitally alloyed MTI nanostructures | 2 | Supported | — | High |
| A-02 | "Fully in-situ" process | 1 | Partially Supported | Minor | High |
| A-03 | "High quality" films | 2 | Unsupported | Minor | Medium |
| A-04 | Growth-parameter trade-offs | 1 | Unsupported | Minor | Medium |
| A-05 | Composition by RBS | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Precedent for digital alloying | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Quintuple-layer structure | 1 | Supported | — | Medium |
| B-02 | Equal Cr peak heights in a 1 µm and a 5 µm bar | 2 | Partially Supported | Minor | Medium |
| B-03 | Mask does not hinder deposition for narrow structures | 2 | Partially Supported | Minor | Medium |
| B-04 | Thickness 14 nm vs 12.8 nm | 1 | Supported | — | Medium |
| B-05 | TEM and EDX "of two Hall bar devices" | 1 | Partially Supported | Minor | High |
| C-01 | Rxx decreases with temperature | 1 | Supported | — | High |
| C-02 | "Semiconducting behaviour" | 1 | Supported | — | Medium |
| C-03 | Bc vanishes "between 8 and 10 K" | 1 | Partially Supported | Minor | High |
| C-04 | Bc vanishing "marks the transition" | 2 | Unsupported | Minor | High |
| C-05 | Transition "observed and discussed" | 2 | Supported | — | Medium |
| C-06 | "Paramagnetic" above 10 K | 2 | Partially Supported | Minor | Medium |
| C-07 | The Rxx(T) behaviour in the literature, with EF in the gap [28] | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Electrons dominate transport | 1 | Supported | — | Medium |
| D-02 | Bc constant with gate voltage | 1 | Supported | — | High |
| D-03 | Van Vleck mechanism hinted by gate independence | 2 | Partially Supported | Minor | Medium |
| E-01 | Bc increases linearly with Cr content | 1 | Supported | — | Medium |
| E-02 | Bc vanishes at lower T for lower x | 1 | Supported | — | Medium |
| E-03 | Consistent with previous studies | 1 | Supported | — | Low |
| E-04 | n2d increases with Cr content | 1 | Supported | — | Medium |
| E-05 | Charge-puddle explanation of the n2d trend | 2 | Unsupported | Minor | Medium |
| E-06 | Bc and the vanishing temperature behave as expected with Cr | 1 | Supported | — | Medium |
| E-07 | Cr as a p-type dopant | 1 | Supported | — | Medium |
| F-01 | Bc basically constant with a small downward trend | 1 | Partially Supported | Minor | High |
| F-02 | Thickness reduction as the cause of lower Bc | 2 | Unsupported | Minor | Medium |
| F-03 | No significant width dependence of Bc | 1 | Supported | — | Medium |
| F-04 | Rxx(0) follows 1/W | 1 | Supported | — | Medium |
| F-05 | n2d independent of width | 1 | Partially Supported | Minor | Medium |
| G-01 | Indications that the Fermi energy is inside the bulk gap | 2 | Partially Supported | Major | Medium |
| G-02 | Disorder and charge puddles affect the transport | 2 | Partially Supported | Major | Medium |
| G-03 | AHE far from quantised | 1 | Supported | — | High |
| G-04 | Why the AHE is not quantised | 2 | Partially Supported | Minor | Medium |
| G-05 | MTI nanostructures as a quantum-computing platform | 1 | Supported | — | Low |
| G-06 | In-situ processes superior to ex-situ [16] | 2 | Partially Supported | Minor | Medium |
| G-07 | EBL damage to MTIs [17]–[19] | 1 | Supported | — | Low |
| G-08 | AHE at weak magnetisation in [15] | 1 | Supported | — | High |
| G-09 | Narrow nanoribbons in Majorana proposals | 1 | Supported | — | Low |
| G-10 | Embedding in superconducting architectures | 1 | Supported | — | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] Karthein et al., Phys. Rev. Materials 9, 124202 (2025); arXiv:2507.12115 | full_text | corrected |
| C-002 | [16] Schüffelgen et al., Nat. Nanotechnol. 14, 825 (2019) | full_text | confirmed |
| C-003 | [40] Ye et al., Nat. Commun. 6, 8913 (2015) | full_text | confirmed |
| C-004 | [41] Gultom et al., Nanomaterials 14, 157 (2024) | abstract | confirmed |
| C-005 | [28] Guo et al., RSC Adv. 11, 13964 (2021) | abstract (one introductory sentence, no bearing on the statement) | unverified |
| C-006 | [13] Chang et al., Adv. Mater. 25, 1065 (2013) | metadata | unverified |
| C-007 | [12] Kou et al., ACS Nano 7, 9205 (2013) | metadata | unverified |
| C-008 | Chang et al., Science 340, 167 (2013), checklist benchmark P-24 | metadata | unverified |
| C-009 | Lee and Ramakrishnan, Rev. Mod. Phys. 57, 287 (1985), checklist benchmark P-25 | metadata | unverified |
| C-010 | Arrott, Phys. Rev. 108, 1394 (1957), checklist benchmark P-26 | metadata | unverified |
| C-011 | Williams and Carter, Transmission Electron Microscopy (Springer, 2009), checklist benchmark P-28 | metadata | unverified |
| C-012 | Wilkinson et al., Sci. Data 3, 160018 (2016), named in 05_methods Topic 8 | metadata | unverified |
| C-013 | Munafò et al., Nat. Hum. Behav. 1, 0021 (2017), named in 05_methods Topic 8 | metadata | unverified |
| C-014 to C-031 | Paper references [1]–[5], [14], [17]–[25], [34]–[36] on which the Low-confidence Supported or Cannot Evaluate verdicts G-05, G-07, G-09, G-10, A-06 and the puddle citations of G-02 rest; records match (`verify_citations.py`), works not opened (see citations.json) | metadata | unverified |

## Appendix C: Limits of this review

- Not reached: [28], [12], [13] beyond their records and summaries (the publisher hosts were not reachable from the review environment); the benchmark works behind checklist items P-24, P-25, P-26 and P-28 (unverified judgement); the references [1]–[11], [14], [17]–[25], [29]–[38] beyond their records; the data deposit [27] and its RBS reports.
- The values read off figures carry reading uncertainties of ≈ 1–3 % of the axis; they were read from embedded figure images and, for Fig. 7b, a 300 dpi render.
- The gap value of (Bi,Sb)2Te3 used in I-1 and C-02 is recalled, not checked in this run.
- The comparison with ref. [15] is approximate: temperatures (1.5 K here, 1.2 K for the low-Cr set of [15]), thicknesses, and the definition of "Cr concentration" differ.
- No second reviewer; no expert in the field has checked these verdicts.
