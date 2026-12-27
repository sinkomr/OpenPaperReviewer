# Review of "Customized spin spirals in ferromagnetic thin films"

| | |
|---|---|
| Paper | arXiv:2609.05383, version v1 (4 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page fetched in this run: no correction, retraction or expression of concern; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review; the run was automated and the intake question was not asked) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper deposits a 100 nm Fe film between two obliquely deposited boundaries whose easy axes are crossed (a Pt template at the bottom, a rotated OID Fe layer at the top). It reports, by polarized neutron reflectometry (PNR) on one sample and nuclear forward scattering (NFS) on a Pt-wedge sample with a ⁵⁷Fe probe layer, that the magnetisation direction rotates with depth after the field is removed, and that the profile changes with the bottom Pt thickness. What holds: a remanent depth-dependent twist of the layer-averaged in-plane magnetisation of roughly 40–70° is observed at room temperature (finite spin-flip PNR signal, depth-dependent NFS beat patterns), the OID reference-film anisotropies are well shown, and the Table 1 totals recompute. What does not hold as written: the twist is not shown to be caused by the crossed anisotropies (no control stack), its stability and lateral uniformity were not tested, the PNR and NFS profiles are model-based with fit-only errors, and the claimed independent, tunable control of the profile rests on one wedge sample in which the top coupling itself changed with the bottom Pt thickness. The single most important reason is the missing control and replication behind the causal and tunability claims.

**In plain language.** The authors grew a thin iron film with a built-in "twist" in its magnetic direction between its bottom and top surfaces, and used neutrons and synchrotron X-rays to see how the magnetic direction changes through the film. The measurements do show that the direction changes with depth after the magnetising field is switched off. They do not show that the two built-in preferred directions are what cause this, that the state is stable, or that its shape can be dialled in predictably, because there is no comparison film without the second preferred direction and each result rests on a single sample.

## 2. What the paper establishes

- OID produces and tunes an in-plane easy axis in thin Fe films on Pt (A-01, A-02, A-03, A-06 as a rough monotone trend).
- At room temperature the remanent PNR state of the 100 nm film has a finite spin-flip signal (B-03), and the high-field state is aligned with the field (B-01); the PNR moment agrees with the SQUID value, 1.3 μB/Fe (B-02).
- Probe-layer NFS is a standard depth-selective method (C-01) and the NFS beat patterns change with depth at remanence in all three Pt regions (C-04, in the narrower form given there). The total rotation over the probed ≈ 60 nm recomputes from Table 1: 50.4 ± 2.5° (thin), 57.7 ± 2.6° (centre), 40.8 ± 1.9° (thick), and the top end angle is ≈ 18–20° lower in the thick-Pt region (D-10).
- PNR and NFS qualitatively agree that a remanent depth-dependent twist exists (D-06), and the energy of such a twist is of the order 10³ J/m³ (E-02, order-of-magnitude check).
- The approach is new as a single-film experimental version of earlier simulations (ref. 18) and low-temperature multilayer work (ref. 15) (E-01, narrowly).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Causation, stability and lateral uniformity of the "stabilized" spiral are not tested (D-01, D-02, E-01)

The paper observes a remanent depth-dependent twist after saturation along one direction (NFS at remanence; PNR at 0.5 mT). It claims that the two crossed OID anisotropies "design and stabilize" it (abstract; p. 10: "the crossed surface anisotropies not only stabilize a spin spiral at remanence"). No control stack (without the top OID layer, with parallel axes, or without the Pt template) was measured; the axes were not measured on the finished 100 nm stack (A-07); each specimen was measured after one field history with no retention or field-cycling test, whereas the theory it builds on describes the zero-field helix as a "metastable state" (a local energy minimum reached after a field sequence, reported there as stable without a field) [C-001]; and lateral uniformity was not checked. The remanent PNR moment is ≈ 0.6 of the high-field value (Fig. 4d against 4i), and the SQUID remanence of the same sample is also ≈ 0.6 (Fig. S3a), whereas a laterally uniform twist keeps the per-layer moment at its saturated value (PNR) and leaves the SQUID projection near 0.9 (B-05; SQUID field orientation not stated), so a laterally averaged domain state is not excluded. What stands: a remanent twist exists (D-06). The novelty claim (E-01) holds as an experimental single-film realisation, but "stabilizing and tailoring" is limited to what D-01 and D-04 show. To resolve it: NFS or PNR on control stacks, a domain-sensitive probe (off-specular PNR, Kerr microscopy) and a retention test.

#### I-2: The depth profiles are model-based with unquantified systematics, so "precise and direct" is not shown (D-03)

The PNR profile is a uniform-pitch model with constant |m|, fitted without stated χ², resolution or parameter uncertainties, with only three of four channels fitted (B-04; the text says four); the paper itself says the exact profile depends on the model assumed (p. 7). The quoted 68° agrees within about 1σ with my reading of Fig. 4i (≈ 62 ± 6°), but no PNR uncertainty is given (B-05, Minor). The NFS angles come from a fit with nine natFe layers in a background spiral that was fixed from the centre-Pt extremes and started from the PNR result, a fixed out-of-plane angle of 1.8° (C-06) although the SI points to an out-of-plane contribution, and a depth scale that is not calibrated in the paper (C-07: 4.1 against 5.5 nm/mm). The errors quoted (0.7–2.4°) are fit-only. PNR and NFS were also applied to different samples (axes 100° and 90°, fields at 35° and 5°, different caps and SQUID moments), so they do not cross-check one profile. What stands: both methods show a twist and Table 1 gives the fitted angles. To resolve it: fits with free angles and alternative backgrounds, an error budget, and both methods on one specimen.

#### I-3: Tunability and independence of the two anisotropies rest on one wedge, with fit-only errors and a coupled top boundary (D-04, D-05)

Tuning is shown by one Pt wedge with three regions. The total rotation is non-monotone in Pt thickness (50.4, 57.7, 40.8° from thin to thick); only the thick region differs clearly (thick against centre 5.3σ, thin against thick 3.0σ), while centre against thin is 2.0σ fit-only (C-05, Minor on its own: the totals recompute from Table 1). The PNR sample, nominally equal to the centre region, differs by ≈ 10° in total twist (D-07), as large as the claimed tuning. The paper's own discussion reports that the top-end angle falls by ≈ 18–20° in the thick-Pt region and attributes it to a change of the top anisotropy (D-10, D-11), so the two anisotropies were not independent, and the top strength was never varied on purpose (D-05). Direction was not varied in the spiral samples (100° in PNR, 90° in NFS, different samples; D-04), and the micromagnetic model is not compared with the measured profiles (D-08, E-02). What stands: the bottom anisotropy of reference films is tunable (A-06) and the profile in the thick-Pt region differs from the others. To resolve it: replicate wedges, a series of relative angles and top strengths, and a model that predicts the profiles.

## 4. Minor and cosmetic points

- B-05 (Partially Supported, Minor after Phase 7): the ≈ 68° agrees with Fig. 4i within reading error (≈ 62 ± 6°) and the paper states the model dependence (p. 7); no uncertainty or χ² is given, and the 40% moment drop is carried by I-1.
- C-05 (Partially Supported, Minor after Phase 7): the totals 42°, 57°, 51° recompute from Table 1 (within 1.5°); fit-only errors, one wedge and a 2σ centre-versus-thin ordering are caveats on a quantity that the paper reports descriptively (pp. 9–10); the tunability consequences are in I-3.
- B-04 (Contradicted, Minor): Sec. 2.2 says four polarisation channels were fitted; Methods says R+−, R++ and R−− only.
- A-04, A-05, A-07: the imprint mechanism is not imaged on Fe; the top Ku has no data; Ms = 1.7 × 10^6 A/m is used for Ku and the simulation while the same films give 1.3 μB/Fe (≈ 1.0 × 10^6 A/m), which would scale Ku by ≈ 0.6; the simulation uses 6.5/8.0 × 10^4 J/m3 against the text's 3.8/5.25 × 10^4.
- C-04: the thin-Pt data show a step (75.8° to 34.5° between adjacent positions, ≈ 14 nm apart), not a gradual rotation; the thick-Pt angles are not monotone near the bottom.
- C-02: the ≈ 1° NFS accuracy comes from a monograph I could not open; the paper's own errors reach 2.4°.
- D-08, D-09, D-11, D-12: the mechanism (exchange, anisotropy, magnetostatic competition), the "most nearly uniform" centre profile and the correlated-roughness explanation are hedged but not tested; the tabulated slopes do not single out the centre region.
- E-02 to E-04: the 1.3 kJ/m³ is of the right order; the 7 kJ/m³ comes from anisotropies 8–76 times those measured; applications are untested, and the cited theory concerns integer-twist or hard/soft/hard helices [C-001, C-003]; the observed twist is partial (≈ 40–70°).
- Text and record details: in-text citation numbers for refs. 8–18 do not match the list (e.g. "Fust et al.16" is list no. 15); "less pronounced/not detectable? (d)" is a placeholder (SI p. 15); the Fig. 2 caption calls 1.8 nm an amplitude, the SI an RMS roughness; the thin-Pt step is 3.4 mm, Methods says 2.5 mm; NFS saturation field is "5° relative to the TEA" in the text and "along the BEA" in Methods; ANSTO PNR time is acknowledged without data; no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: a standard review.

## 6. References

Opened in this run (and re-opened by the Phase 7 checker): ref. 18 (Dzemiantsova et al., simulation of a zero-field helix in a soft layer between hard layers with different anisotropy, metastable and field-history dependent; supports its use, and shows that the OID route, energy storage and FMR-filter ideas originate there) [C-001]; ref. 15 (Fust et al.; Dy-Fe helices by PNR at 15 K; supports) [C-002]; ref. 9 (arXiv abstract only; integer-twist helices; supports the statement, but the regime differs from the partial twists measured) [C-003]. Not reached: ref. 14 (record only) [C-004]; ref. 40 (monograph, quoted for the ≈ 1° accuracy) [C-005]. Checklist benchmarks Blundell and Bland, Vansteenkiste et al., Hellman et al. and Causer et al. were confirmed as bibliographic records only [C-006 to C-009] and are unverified. Other outside sources the review names (the OID works of refs. 23, 24, 28, the roughness and wall-length references 31–34, Cullity, JCGM 100, Wilkinson et al., Munafò et al.) were not opened [C-010 to C-018].

## 7. Methods

Topic 1 (preparation): reference-film MOKE/AFM sound; finished-stack anisotropy not measured. Topic 2 (PNR): clear spin-flip signal; no uncertainties, imposed uniform model, moment reduction unexplained. Topic 3 (NFS): well designed (isotope-selective, three regions in one run, 15% natFe background consistent with the stack); analysis constrained and uncalibrated. Topic 4: the two specimens differ materially. Topic 5: no control. Topic 6: no replicates. Topic 7: simulation inputs differ from measurements. Topic 8: no data statement.

## 8. What would settle the open questions

Smallest set for the Major findings (marked *):
1. * A control stack without the top OID layer (or with parallel axes) measured by NFS or PNR, and a lateral-domain probe or off-specular PNR on the remanent state (I-1).
2. * Replicate wedge samples with an error budget including the background spiral, the fixed out-of-plane angle and the depth calibration, and free-θ fits (I-2, I-3).
3. All four PNR channels fitted with a free-angle and a laterally averaged domain model, with χ² and parameter uncertainties (I-2).
4. PNR and NFS on one specimen, and a SQUID or MOKE of the finished stacks along both axes with Ms from the same data (I-2, A-05, A-07).
5. A series with several relative axis angles and top strengths, and a micromagnetic model with measured inputs that reproduces the profiles (I-3, D-08).
6. A retention and field-cycling test of the remanent state (I-1).
7. Deposited raw data and fit models.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: design and stabilize vertical spin spirals at room temperature and zero field | established in part: a remanent twist is observed; causation, stability and lateral uniformity are not |
| D-02: crossed anisotropies stabilize a spiral and control its profile | established in part |
| D-03: PNR and NFS give precise and direct determination | established in part: model-based, fit-only errors |
| D-04: anisotropies tunable in direction and strength, control of range and profile | established in part: bottom strength on one wedge |
| D-05: anisotropies independently serve as design parameters | established in part: top coupling changed with the bottom Pt thickness |
| E-01: novel fabrication approach for stabilizing and tailoring spirals | established in part: novel as an experimental single-film version |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No in-plane anisotropy at normal incidence | 1 | Supported | none | High |
| A-02 | Easy axis perpendicular to the deposition direction at θ = 80° | 1 | Supported | none | High |
| A-03 | Pt template forms elongated columns with a wavy surface | 1 | Supported | none | High |
| A-04 | Pt morphology is transferred to Fe and imprints the easy axis | 2 | Partially Supported | Minor | Medium |
| A-05 | Ku values of the bottom and top boundaries | 2 | Partially Supported | Minor | Medium |
| A-06 | Linear Ku increase with Pt thickness; waviness governs anisotropy | 1 | Partially Supported | Minor | Medium |
| A-07 | A 100 nm Fe film with crossed top and bottom easy axes | 2 | Partially Supported | Minor | Medium |
| B-01 | High-field state is aligned with the field, small deviations at the interfaces | 1 | Supported | none | Medium |
| B-02 | 1.3 μB per Fe atom from PNR and SQUID at 110 mT | 1 | Supported | none | Medium |
| B-03 | Finite spin-flip signal at remanence | 1 | Supported | none | High |
| B-04 | Four polarisation channels were fitted | 1 | Contradicted | Minor | High |
| B-05 | Opening angle of about 68° from the uniform-pitch model | 2 | Partially Supported | Minor | Medium |
| B-06 | Lower film near the BEA, rotating toward the TEA without reaching it | 2 | Partially Supported | Minor | Medium |
| B-07 | The 0.5 mT guide field does not move the magnetisation | 1 | Supported | none | Medium |
| C-01 | A ⁵⁷Fe probe layer gives a depth view of the spiral | 1 | Supported | none | High |
| C-02 | NFS orientation accuracy of about 1° | 1 | Partially Supported | Minor | Low |
| C-03 | The ⁵⁷Fe layer does not change the magnetic state | 1 | Supported | none | Medium |
| C-04 | Beat patterns change with depth, indicating a gradual rotation | 2 | Partially Supported | Minor | Medium |
| C-05 | Total rotation angles of 42°, 57°, 51° | 2 | Partially Supported | Minor | Medium |
| C-06 | Out-of-plane angle fixed at 1.8° | 2 | Unsupported | Minor | Medium |
| C-07 | The diagonal probe layer maps lateral position to depth | 2 | Partially Supported | Minor | Medium |
| D-01 | OID is used to design and stabilise vertical spin spirals at room temperature and zero field | 2 | Partially Supported | Major | Medium |
| D-02 | Crossed anisotropies stabilise a remanent spiral and control its profile | 2 | Partially Supported | Major | Medium |
| D-03 | PNR plus NFS give a precise and direct determination of the spin configuration | 2 | Partially Supported | Major | Medium |
| D-04 | Direction and strength are tunable, giving control over angular range and profile | 2 | Partially Supported | Major | Medium |
| D-05 | Surface anisotropies independently serve as design parameters | 2 | Partially Supported | Major | High |
| D-06 | PNR and NFS together give consistent evidence for a remanent depth-dependent spiral | 2 | Supported | none | Medium |
| D-07 | PNR and thick-Pt NFS profiles are comparable; the spiral is sensitive to the exact sample | 2 | Partially Supported | Minor | Medium |
| D-08 | Profile differences understood as exchange, anisotropy and magnetostatic competition | 2 | Unsupported | Minor | Medium |
| D-09 | Stronger bottom anisotropy gives stronger fixation and a smaller initial rotation angle | 2 | Partially Supported | Minor | Medium |
| D-10 | The top rotation angle changes strongly with the bottom Pt thickness | 2 | Supported | none | Medium |
| D-11 | The reduced top coupling could be due to correlated roughness | 2 | Unsupported | Minor | Medium |
| D-12 | The centre-Pt region has the most nearly uniform rotation | 2 | Unsupported | Minor | Medium |
| E-01 | A novel fabrication approach for stabilising and tailoring spirals | 2 | Partially Supported | Major | Medium |
| E-02 | Micromagnetic stored energy density of about 1.3 kJ/m³ for a 50° spiral | 2 | Partially Supported | Minor | Medium |
| E-03 | Wider spiral states could store about 7 kJ/m³ | 2 | Unsupported | Minor | Medium |
| E-04 | Potential applications: energy storage, sensors, FMR filters | 2 | Unsupported | Minor | High |
| E-05 | The approach avoids multilayers, cryogenics and DMI | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dzemiantsova, Meier, Röhlsberger, Sci. Rep. 5, 16153 (2015) | full_text | confirmed |
| C-002 | Fust et al., Sci. Rep. 6, 33986 (2016) | full_text | confirmed |
| C-003 | Vedmedenko and Altwein, arXiv:1312.4342 (PRL 112, 017206, 2014) | abstract | confirmed |
| C-004 | Röhlsberger et al., PRL 89, 237201 (2002) | metadata | unverified |
| C-005 | Röhlsberger, Nuclear Condensed Matter Physics with Synchrotron Radiation (2004) | none | unverified |
| C-006 | Blundell and Bland, PRB 46, 3391 (1992) | metadata | unverified |
| C-007 | Vansteenkiste et al., AIP Advances 4, 107133 (2014) | metadata | unverified |
| C-008 | Hellman et al., Rev. Mod. Phys. 89, 025006 (2017) | metadata | unverified |
| C-009 | Causer et al., Phys. Status Solidi RRL 17 (2023) | metadata | unverified |
| C-010 | Willing et al., ACS Appl. Mater. Interfaces 13, 32343 (2021) (ref. 24) | none | unverified |
| C-011 | Schlage et al., Adv. Funct. Mater. 26, 7423 (2016) (ref. 28) | none | unverified |
| C-012 | Bubendorff et al., Europhys. Lett. 75, 119 (2006) (ref. 23) | none | unverified |
| C-013 | Schlömann 1970; Liedke et al. 2013; Arranz et al. 2014 (refs. 31–33) | none | unverified |
| C-014 | Thiaville et al., EPL 100 (2012) (ref. 34) | none | unverified |
| C-015 | Cullity and Graham, Introduction to Magnetic Materials (2011) | none | unverified |
| C-016 | JCGM 100:2008 | none | unverified |
| C-017 | Wilkinson et al., Sci. Data 3, 160018 (2016) | metadata | unverified |
| C-018 | Munafò et al., Nat. Hum. Behav. 1, 0021 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Only refs. 18, 15 and 9 were opened (the last at abstract level). Ref. 14 and the monograph (ref. 40) were not read; all other references, including OID refs. 19–28 and 31–35, were not opened. The novelty claim (E-01) was judged against the cited works only, with no wider literature search.
- Raw PNR and NFS data, the GenX and NEXUS models and the XRR calibration are not supplied, so fits, depth scale and uncertainties could not be re-derived. Values read from plots (Fig. 4d, 4i, Fig. S2d, Fig. S3) have reading uncertainties of ≈ 5–10% of the axis range.
- The finished-stack anisotropies and the lateral domain state are not in the paper and could not be assessed.
- Web access was available; the record lookup covers only references with a Crossref-resolvable identifier.
