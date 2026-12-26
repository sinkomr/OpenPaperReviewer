# Review of "Pelletization Pressure Engineering of the Superconducting Properties of Fluorine-Doped PrFeAsO"

| | |
|---|---|
| Paper | arXiv:2611.10083, version v1 (6 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked; no published version listed) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent on 2026-12-17 (07_verification.md). Every outside source the review relies on was opened, at the access level stated in Appendix B; [37], [38], [13], [28] and the three reference-list records were read as abstracts only. The supplementary material (Figs. Z1-Z14, Tables ZT1-ZT3, Sections A-B) was not available (Appendix C).

## 1. Summary

The paper presses one batch of PrFeAsO0.7F0.3 precursor at seven pressures (174-1131 MPa), reacts every pellet in the same two-step sealed-tube schedule, and reports that the sample pressed at 870 MPa (S5) has the best combination of onset Tc (about 44 K), density (about 54 %), RRR and high-field effective Jc, with a lattice-parameter and fluorine (EDX) trend that it reads as a fluorine-incorporation effect. The measurements themselves are mostly reproduced by the figures: S5 is first on onset and magnetic Tc, density, RRR and 3-8 T Jc, and S7 (1131 MPa) is clearly worse. What does not stand as written: the series has one sample per pressure, so differences of 1-2 K (and the S5-S6 difference) are not separated from scatter; the second pressing in step 2 is part of the variable; the lattice-parameter changes are 0.05 % and irregular (minimum at 1044 MPa, no monotonic trend in V); the fluorine-incorporation mechanism has no phase-specific measurement; the secondary-phase evidence is in unsupplied material; and the claim that S5's Jc is "approximately an order of magnitude" above S1 and S2 is contradicted by the paper's own Figs. 8b and 9c (1.4-3 times). The main reason is the absence of replicates, set against an earlier batch of the same group and composition that reached 48 K at about 20 MPa.

**In plain language.** The authors pressed seven pellets of an iron-based superconductor with different forces before baking them, and found that the one pressed at a middle force looked best. The data do show that the pellets differ, and the highest-force pellet is clearly poorer. But there is only one pellet at each force, so it is not shown that the force, rather than ordinary pellet-to-pellet variation, caused the differences, and the explanation in terms of more fluorine entering the crystal is not measured. One comparison in the text, a ten-fold improvement in current-carrying ability, is about two- to three-fold in the paper's own plots.

## 2. What the paper establishes

- Structure and phases (B-01): all seven samples are predominantly tetragonal Pr1111 with weak PrOF and FeAs reflections (Fig. 2a, b).
- Density (B-09, A-03): relative density rises from 37.6 % (S1) to 54.2 % (S5) and falls to 48.5 % (S7) (Fig. 1); all samples are porous (38-54 %).
- EDX trend (B-05): the EDX fluorine signal rises from about 0.12 to 0.20 across the series, which the paper correctly treats as a comparative indicator only.
- Transition (D-01, D-02, D-03, D-09): Tc,onset is 44.0-44.2 K for S5, 4.5 K above S1 and 6 K above S7; the response is non-monotonic in pressure; the S5 transition (2.6 K) is far narrower than that of S1 (7.4 K); and S5 leads on most measures among the seven samples, with S6 close.
- Magnetotransport (E-01, E-02, E-04, E-06): the Hc2 and Hirr slopes and the S5-over-S6 ordering of the effective activation energy (1.5-1.6 times) reproduce from Figs. 6c and 7c; the paper cautions that the slopes are not an Hc2(0) and that U0 is an effective quantity.
- Jc (F-01, F-02, F-04, F-07, F-08): S5 has the highest effective magnetic Jc above about 3 T (about 100 A/cm^2 at 6-8 T); S6 is higher at low fields; S7 is at the level of S1 and S2.
- Interpretation (A-04, G-03): no pressure acts during heating, and density, composition and phase content vary together so that their contributions cannot be separated; the paper says so.
- Methods done well: one precursor batch and one thermal schedule for all samples; sealed Ta and quartz tubes; the same measurements and the same 60 K background correction applied to all seven samples; the paper separates "effective" Jc and "effective" U0 from intrinsic pinning and declines to assign Hc2(0) from a 9 T range.

## 3. Main problems

### 3.1 Critical

No Critical findings.

### 3.2 Major

#### I-1: One sample per pressure; pressure effect not separated from scatter, the second pressing and batch effects (G-01, D-08)

The paper describes one pellet at each pressure, with no replicate and no stated scatter (Sec. II, p. 6; Q-2 of the extraction). Neighbouring samples differ irregularly: Tc,onset dips from 42.3 K (S3) to 41.0 K (S4), and dT goes 2.5, 4.7, 2.6 K for S3-S5 (Fig. 5c, d), which is the size of the S5-S6 differences (0.6 K in Tc,onset). The only reproducibility check mentioned (Fig. Z8, S5 and S7 resistance) was not supplied. The "deterioration" above S5 (D-08) is clear for a single sample at 1131 MPa (S7: Tc,onset -6.3 K, dT 5.2 K, lower RRR and Jc) and mixed for S6 (1044 MPa), whose Tc,onset is 0.6 K lower, dT equal, low-field Jc higher and lattice parameter a the smallest of the series. The step-2 re-pressing at the same pressure (A-01) means that the "initial compacted state" of the Introduction, erased by regrinding, is not what carries the effect; and the same group's earlier batch of the same nominal composition (C-001) reached Tc,onset 48.3 K at about 20 MPa and C-002 reports 47 K, above every sample here, so the series shows no gain over low-pressure pressing. The narrower statement that stands: within this batch, the seven single samples differ in density, Tc and dT in a pattern that is partly systematic; whether pressure causes it is not shown. Resolution: two or three independent samples at each of several pressures, a stated scatter, and a series in which only the first or only the second pressing is varied.

#### I-2: Lattice-parameter changes are smaller and less regular than stated (B-04)

From Fig. 2c-e: a falls by about 0.002 A (0.05 %, 4-5 error bars) from S1/S2 to S5/S6 with a reversal at S4, and is smallest at S6 (1044 MPa), not at about 900 MPa; a of S7 (3.9770 A) is within one combined error bar of S1/S2 (3.9764 A); V has no monotonic decrease (S3, S5 and S6 equal at 135.75 A^3, S4 back at 135.96) and only S7 is clearly higher; c varies by 0.013 A (0.15 %), more than a, with error bars of 0.001 A, so the quoted errors do not capture the scatter, and the text's inference that changes are "more pronounced in the ab plane" is not shown. No internal standard is mentioned; a specimen displacement of 0.1 mm could shift a by about 0.004 A. Resolution: an internal standard or refined displacement, with uncertainties that include between-sample scatter.

#### I-3: The fluorine-incorporation mechanism has no phase-specific measurement (B-06)

The Conclusion suggests that more fluorine in the Pr1111 lattice "may have contributed" to the Tc rise. The evidence is a rising EDX fluorine signal and a falling a up to S5. But a, V and c do not follow x_act (S4: x_act 0.154 with higher a, V, c than S3; S6, S7: higher x_act with flat or rising a); on the scale of C-002 (optimum Tc 47 K at actual x = 0.15, solubility limit 0.22), S4 should be at the Tc maximum and S5-S7 beyond it; EDX cannot separate PrOF from the main phase (the paper says so); no second probe of fluorine (WDS, EPMA, NMR) is given; oxygen vacancies (C-004), fluorine loss in the sealed tube and density effects are not excluded; and the paper states that contributions "cannot be separated". The paper's wording is hedged and the direction is consistent; the mechanism is a hypothesis. Resolution: phase-resolved fluorine on S1, S5 and S7, and an a(x) calibration on the same route.

#### I-4: The secondary-phase evidence is in material that was not supplied (B-02)

The statements that PrOF is constant to S6 and rises in S7, and that FeAs rises (B-02, B-03), rest on supplementary Fig. Z1 and Table ZT2, which were not available; Fig. 2a shows the reflections but no fractions can be read. These fractions underlie the abstract's "increased secondary-phase contributions" (D-08) and the fluorine-partition proposal (B-07, Unsupported: one sample, and S6 above 1000 MPa shows no change). Resolution: the Rietveld fractions with uncertainties for all seven patterns.

## 4. Minor and cosmetic points

- The Jc comparison with S1 and S2 is overstated (F-03, Contradicted, Minor after Phase 7): the text says S5's Jc is "approximately an order of magnitude higher" than S1 and S2, "based on the reported orders of magnitude", while Figs. 8b and 9c give ratios of 2.0 and 2.8 at the peak, 2.2 and 3.1 at 0.5 T, 1.4 and 2.1 at 6 T and about 1.6 and 2.3 at 8 T. A density normalisation (Jc per unit relative density, approximate) removes the S5 advantage over S1 and S3 at 6 T (about 1.8 for each), consistent with the paper's own statement that the effective Jc reflects the current-carrying network. The Abstract and Conclusion say only "a favorable effective magnetic critical current density at high fields" (F-01), which stands; the order-of-magnitude sentence needs correcting to a factor of about 1.4-3. Resolution: tabulated Jc with uncertainties, and Jc per unit superconducting volume.
- Overstatements in the text against the figures: "5-6 K" (4.5 K, D-01); S1-S3 x_act "~0.13" (0.113-0.128); "apparent saturation" of x_act at S7 (0.193 to 0.200 is still rising within error); progressive narrowing of dT and increasing RRR (D-04, D-05: stepwise and flat respectively); two-step ZFC "absent" in S3-S7 (S7 shows it, D-06); Tc,mag of S2 is 38.0 K in the text and 38.4 K in Fig. 9b (D-07); the loops are described to 9 T and plotted to 8 T; XRD range 10-90 degrees against 20-60 degrees plotted; the abstract places the lattice minimum at about 900 MPa while Fig. 2c, 9a put it at 1044 MPa.
- The abstract omits that the pellets were re-pressed at the same pressure in step 2 (A-01), and gives 38-54 % relative densities no absolute context.
- The conclusions on S5 as "most favorable" rest on criteria that change the S5/S6 order: at the 90 % criterion of Fig. 6c, S6 (45.6 K) is above S5 (44.5 K); by the ZFC midpoint (Fig. 8a), S6 and S3 are above S5 (D-07, D-09).
- Hc2 slopes of -14.9 and -14.2 T/K (E-01) describe the 90 % criterion at the field-independent top of the transition; a WHH extrapolation would give about 450 T against a Pauli limit near 81 T. The paper assigns no Hc2(0), which is the right choice.
- The Arrhenius fits (E-04, E-06) cover rho/rho55K 0.75-0.22 and the high-field exponent uses three points (for S6 the plotted 7-9 T points give about 0.9 against the stated 0.77); S5 and S6 were chosen "because they exhibit relatively sharp superconducting transitions" although S3 is as narrow.
- Raman: the shifts are 1-2 cm^-1 and only the Fe(B1g) mode moves in the sign C-001 associates with fluorine (C-03).
- Figure details: points in Fig. 2c-e are offset from the tick positions; the guide curve of Fig. 1 does not pass through S5; the normal-state curves of S3 and S6 coincide in Fig. 5a (not a duplicate: the low-temperature data differ in Fig. 5b); S7 has a large positive FC signal in Fig. 8a.
- Citations: Ref. [28] gives the title of an Appl. Phys. Lett. paper with a Phys. Rev. Lett. volume and year (the record for that volume has a different title); [4] year 2020 against the record's 2021; [30] first author is Kaciulis in the record; [15] page "214" is incomplete; [41] concerns PrFeAsO0.8F0.2 but is cited for 0.7/0.3 (F-06); [31] and [8] do not discuss density or connectivity (B-11); [38] is cited for porous current paths and its abstract (read) is a theory of Pauli paramagnetism that does not address them (E-07); [37] gives no slope values in its abstract (E-03).
- Text addressed to a reviewer or to an AI system: none found.

## 5. Concerns raised at intake

None (standard review).

## 6. References

- Supports: [6] (full text; 6.3 T/K, optimum at x 0.3-0.4, Jc order 10^3) and [13] (abstract) in the uses checked (A-05, A-06, E-02).
- Supports: [16] also (full text; an intermediate optimum at 0.5 GPa with less impurity and a smaller cell in Sm1111, but with very small effects) for B-10.
- Support in part: [7] (full text; fluorine-lattice-Tc relation, but by WDS and a different route), [41] (full text; Jc order 10^3 for PrFeAsO0.8F0.2).
- Do not support: [8] and [31] (full texts read; neither discusses density or intergrain connectivity), for B-11; [38] (abstract read; a Pauli-paramagnetism theory, nothing on porous current paths), for E-07.
- Could not be read well enough: [37] (abstract only; no slope values), for E-03.
- Context from [6] and [7]: pressed at about 20 MPa and 0.38 GPa respectively, both reached Tc,onset of 47-48 K at the same nominal composition (by different routes), above every sample in this series (I-1).

## 7. Methods

1. Design: one batch, one schedule, sound; one sample per pressure and a second pressing inside the variable, gap.
2. Sealed-tube synthesis: fluorine retention in a crimped Ta tube may depend on pellet porosity; not addressed.
3. XRD and Rietveld: standard; no internal standard; supplementary tables missing; error bars smaller than scatter.
4. EDX fluorine: comparative only, as the paper says; standards, overlap and surface effects are not described.
5. Density and microstructure: final density method clear; no uncertainty; three SEM samples shown.
6. Raman: appropriately called qualitative; calibration and spot statistics not given.
7. Resistive analysis: criteria applied identically; ranking depends on the criterion; Hc2 slope not meaningful as Hc2; TAFF window too high on the transition.
8. Magnetization and Bean Jc: described as effective; porosity not normalised; background loop at high field.
9. Statistics and consistency: error bars on structure only; several text-figure differences.
10. Availability: data on request; supplement not supplied.

## 8. What would settle the open questions

1. Replicate samples (two or three) at several pressures with the scatter reported, and a series that varies only the first or only the second pressing, next to a low-pressure baseline from the same batch. This is the smallest set that would settle I-1; no Critical finding exists.
2. Phase-resolved fluorine (WDS/EPMA on Pr1111 and PrOF grains) with an a(x) calibration on the same route (I-3), and oxygen content.
3. Quantitative Rietveld fractions with uncertainties and an internal standard for the lattice parameters (I-2, I-4).
4. Tabulated Jc(0.5 T) and Jc(6 T) with uncertainties and per unit superconducting volume, with raw loops (F-01, F-03).
5. Tc by several criteria; Hc2 and Hirr for several criteria; U0 from a low-resistivity window with uncertainties for all samples.
6. The supplementary file, and the numerical data behind Figs. 1-9.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: a and V decrease to about 900 MPa then increase | established in part |
| B-05: EDX fluorine content increases with pressure | established |
| B-06: increased fluorine incorporation may have contributed to the Tc rise | established in part |
| B-09: relative density highest at 870 MPa | established |
| D-01: Tc,onset 44.2 K, about 5 K above the lowest-pressure sample | established |
| D-02: non-monotonic dependence on pressure | established |
| D-08: deterioration at higher pressure with larger a, more secondary phase and lower density | established in part |
| D-09: S5 has the most favorable overall properties | established |
| F-01: favorable effective magnetic Jc at high fields | established |
| G-01: pelletization pressure established as a relevant processing parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pressing and the "identical" two-step process | 1 | Partially Supported | Minor | High |
| A-02 | One precursor batch | 1 | Supported | none | Medium |
| A-03 | Relative density determination | 1 | Supported | none | Medium |
| A-04 | Pressure only for cold pelletization | 1 | Supported | none | High |
| A-05 | Phase diagram of Pr1111 from Ref. [6] | 1 | Supported | none | Medium |
| A-06 | Pressure dependence of Tc in PrFeAsO0.6Fy | 1 | Supported | none | Medium |
| B-01 | Tetragonal P4/nmm main phase | 1 | Supported | none | High |
| B-02 | PrOF fraction constant to S6, higher in S7 | 2 | Cannot Evaluate | Major | Low |
| B-03 | FeAs fraction rises with pressure | 2 | Cannot Evaluate | Minor | Low |
| B-04 | Lattice parameter a and volume V against pressure | 2 | Partially Supported | Major | High |
| B-05 | EDX-derived fluorine content rises with pressure | 2 | Supported | none | Medium |
| B-06 | Fluorine incorporation "may have contributed" to the Tc rise | 2 | Partially Supported | Major | Medium |
| B-07 | Fluorine moves into PrOF above about 1000 MPa | 2 | Unsupported | Minor | Medium |
| B-08 | a and V against x_act follow Ref. [6] | 1 | Cannot Evaluate | Minor | Low |
| B-09 | Relative density maximum at S5 | 1 | Supported | none | Medium |
| B-10 | "A similar result" in high-pressure Sm1111 | 1 | Supported | none | Medium |
| B-11 | Density and connectivity cited to [31] and [8] | 1 | Unsupported | Minor | High |
| C-01 | S5 has the most compact microstructure | 1 | Partially Supported | Minor | Medium |
| C-02 | Only modest Raman variations | 1 | Supported | none | High |
| C-03 | Raman as complementary evidence of changed local chemistry | 2 | Partially Supported | Minor | Medium |
| D-01 | Tc,onset of S5 and the rise over S1 | 2 | Supported | none | Medium |
| D-02 | Non-monotonic dependence on pressure | 2 | Supported | none | Medium |
| D-03 | A narrower transition | 1 | Supported | none | Medium |
| D-04 | Progressive narrowing from S1 to S5 | 1 | Partially Supported | Minor | High |
| D-05 | RRR rises from S1 to S5 | 1 | Partially Supported | Minor | High |
| D-06 | Two-step magnetic transition fades from S3 on | 1 | Partially Supported | Minor | Medium |
| D-07 | Magnetic Tc rises to S5 | 1 | Partially Supported | Minor | Medium |
| D-08 | Deterioration above S5 with larger a, more secondary phase, lower density | 2 | Partially Supported | Major | Medium |
| D-09 | S5 has the most favorable overall properties | 2 | Supported | none | Medium |
| E-01 | Slopes of Hc2 and Hirr near Tc | 2 | Supported | none | Medium |
| E-02 | Slopes larger than the 6.3 T/K of Ref. [6] | 1 | Supported | none | High |
| E-03 | Similar steep slopes in F-doped Sm1111 crystals [37] | 1 | Cannot Evaluate | Minor | Low |
| E-04 | S5 has higher activation energy U0 than S6 | 2 | Supported | none | Medium |
| E-05 | "Relatively large" TAFF activation energy | 2 | Partially Supported | Minor | Medium |
| E-06 | Exponents eta1 and eta2 for S5 | 2 | Supported | none | Medium |
| E-07 | Heterogeneity disrupting current paths [38] | 1 | Unsupported | Minor | Medium |
| F-01 | A favorable effective magnetic Jc at high fields | 2 | Supported | none | Medium |
| F-02 | S5 best over most of the field range | 1 | Supported | none | Medium |
| F-03 | "An order of magnitude" above S1 and S2 | 1 | Contradicted | Minor | High |
| F-04 | Maximum Jc of order 10^3 A/cm^2 | 1 | Supported | none | Medium |
| F-05 | Higher effective Jc attributed to the current-carrying network | 2 | Partially Supported | Minor | Medium |
| F-06 | Jc comparable to earlier PrFeAsO0.7F0.3 values | 1 | Partially Supported | Minor | Medium |
| F-07 | S7 has strongly suppressed Jc | 1 | Supported | none | High |
| F-08 | S6 comparable to S5 at low field, falls faster | 1 | Supported | none | High |
| G-01 | Pelletization pressure as a relevant processing parameter | 2 | Partially Supported | Major | Medium |
| G-02 | Correlations, not an intrinsic pressure effect | 2 | Partially Supported | Minor | Medium |
| G-03 | Coupled influences cannot be separated | 1 | Supported | none | High |
| G-04 | Relevance to other iron-based superconductors | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Singh et al., Electronic phase diagram and enhanced superconductivity in fluorine-doped PrFeAsO1-xFx, J. Alloys Compd. 1072, 188942 (2026); arXiv:2602.07481 (Ref. [6]) | full_text | confirmed |
| C-002 | C. R. Rotundu et al., Phase diagram of the PrFeAsO1-xFx superconductor, Phys. Rev. B 80, 144517 (2009); arXiv:0907.1308 (Ref. [7]) | full_text | confirmed |
| C-003 | J. Zhao et al., Lattice and magnetic structures of PrFeAsO, PrFeAsO0.85F0.15, and PrFeAsO0.85, Phys. Rev. B 78, 132504 (2008); arXiv:0807.4872 (Ref. [8]) | full_text | confirmed |
| C-004 | D. Bhoi, P. Mandal, P. Choudhury, Normal-state transport properties of PrFeAsO1-xFy superconductor, Physica C 468, 2275 (2008); arXiv:0807.3833 (Ref. [31]) | full_text | confirmed |
| C-005 | M. Azam et al., High-pressure growth effects on the superconducting properties of Sm-based oxypnictide superconductors, Ceram. Int. 51, 13734 (2025); arXiv:2412.20837 (Ref. [16]) | full_text | corrected |
| C-006 | R. S. Meena et al., Electrical and Magnetic Behaviour of PrFeAsO0.8F0.2 superconductors, J. Supercond. Nov. Magn. 27, 687 (2014); arXiv:1308.3557 (Ref. [41]) | full_text | confirmed |
| C-007 | S. Arumugam et al., Effect of pressure on normal and superconducting state properties of iron based superconductor PrFeAsO0.6Fy, Sci. Rep. 7, 11731 (2017) (Ref. [13]) | abstract | confirmed |
| C-008 | M. Fujioka et al., The effect of exceptionally high fluorine doping on the anisotropy of single crystalline SmFeAsO1-xFx, Appl. Phys. Lett. 105, 102602 (2014) (Ref. [37]) | abstract | confirmed |
| C-009 | K. Maki, Effect of Pauli Paramagnetism on Magnetic Properties of High-Field Superconductors, Phys. Rev. 148, 362 (1966) (Ref. [38]) | abstract | confirmed |
| C-010 | T. T. M. Palstra et al., Appl. Phys. Lett. 54, 763 (1989) and Phys. Rev. Lett. 61, 1662 (1988) (Ref. [28]; records and abstracts) | abstract | confirmed |
| C-011 | S. J. Singh and M. I. Sturza, Crystals 12, 20 (2021) (Ref. [4]; record and abstract, for the year) | abstract | confirmed |
| C-012 | N. D. Zhigadlo et al., Phys. Rev. B 86, 214509 (2012) (Ref. [15]; record and abstract, for the page number) | abstract | confirmed |
| C-013 | S. Kaciulis et al., Surf. Interface Anal. 42, 692 (2010) (Ref. [30]; record and abstract, for the first author) | abstract | confirmed |

Statuses as set in Phase 7 (07_verification.md). C-005 was re-read in Phase 7 and its use corrected (B-10); C-009 and C-010 were opened in Phase 7.

## Appendix C: Limits of this review

- Supplementary material was not supplied and was not found (arXiv ancillary listing empty, no published version listed): Sections A-B, Tables ZT1-ZT3 and Figures Z1-Z14. Claims B-02, B-03 and B-08 are Cannot Evaluate for that reason; the evidence for D-08, F-01 and G-01 is partly there.
- References not opened beyond their records: [1]-[3], [5], [9]-[12], [14], [17]-[27], [29], [32]-[36], [39], [40], [42]. Of these, [21] and [22] (precedents for pelletization-pressure studies), [27] (Bean) and [36] (WHH) are method or framing references whose use was not checked; the review rests no statement on them. Refs. [13], [37] and [38] were reached as abstracts only; [28], [4], [15] and [30] as records and abstracts, for the bibliographic points made about them.
- All values from figures were read from rendered pages with the stated reading uncertainties; no raw data were available. The per-density normalisation of Jc is an approximate estimate by the reviewer (assumes the current-carrying cross-section scales with density).
- No independent re-analysis of the spectra, patterns or loops was possible.
- Phase 7 was done by a separate agent; its log is 07_verification.md. Three figure readings (S6 values in Fig. 7c) were corrected in that phase.
