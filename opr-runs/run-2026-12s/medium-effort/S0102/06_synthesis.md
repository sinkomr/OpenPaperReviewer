# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by muSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726, v1 (8 Oct 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, retraction or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field and longitudinal-field µSR on Ba3HoRu2O9 (EMU, 2–100 K, LF to 3000 G) and zero-field µSR on Ba3GdRu2O9 (HIFI, 5–50 K), with muon-site and dipolar-field calculations from the authors' own ML code MEOWN, and concludes that Ho is a "multi-scale inhomogeneous" magnet while Gd is homogeneous, so that the rare-earth ion can "tune" the ground state. The data establish ordering-related transitions near 10 K (Ho) and 15 K (Gd): a large loss of asymmetry and a peak of the relaxation rates, and relaxation that needs two components at all temperatures. They do not establish inhomogeneity: two components persist into the paramagnetic range and are explained by two muon sites on p. 8 of the paper itself; the amplitude-ratio argument is a covariant fit artefact; incomplete decoupling at ≤ 3000 G cannot be told from static fields above 3 kG; the Redfield table is numerically inconsistent with its own equation and figure; and the Gd "narrow static field distribution" is a ≈ 1–3 G Gaussian that measures neither the ordered state nor the 3–5 kG the paper computes. The muon-site calculation is not independent confirmation: its benchmark for these two compounds cites this paper. The most important single reason is that every feature offered as evidence of inhomogeneity has an ordinary explanation that the paper acknowledges but does not test.

**In plain language.** Muons implanted in a magnet act as tiny compasses and report the local field. The authors see that the Ho compound's signal decays in a more complicated way than the Gd compound's, and conclude that Ho is magnetically "patchy". But the Ho signal would also look complicated if muons simply sit in two kinds of position in the crystal, and the two compounds were measured on different instruments, in different ways, so the contrast could partly be experimental. Some of the numbers in the analysis table do not agree with the paper's own figure, and the computer calculation of muon positions is checked against the paper itself.

## 2. What the paper establishes

- A-02, A-03, B-01, B-03, B-04, D-02: Both compounds show a transition-like change in ZF µSR (Ho near 10 K: ≈ 78 % loss of asymmetry, peaks of λ1 ≈ 4.7 and λ2 ≈ 0.69 µs⁻¹; Gd near 15 K: ≈ 70 % loss, peaks of λ and σ), with no oscillation resolved. The Ho spectra are described by two exponentials at all temperatures.
- C-01: LF decoupling in Ho is partial up to the 3000 G maximum, with finite λ1 and λ2 at all fields.
- E-01: Two components are what two inequivalent muon sites would give; the paper's own calculation finds two sites.
- Independent of this paper: [18] (opened) reports K1 order near 50 K and K1/K2 coexistence below 10 K in Ba3HoRu2O9 from neutron diffraction, and the moment values used in the dipole sums match its Table 1 (at 8.1 K).
- Done well: temperature-dependent ZF series with fine temperature steps through TN2 and TN of Gd; spectra and fits are shown for the main data (Figs. 2, 5, 8); α is stated; the possibility that no oscillation is seen because of the pulse width is stated (p. 4); partial covariance of A1 and A2 is acknowledged (p. 8); the muon-site inputs are tied to neutron-derived structures for the Ho compound.

## 3. Main problems

### 3.1 Critical

None. No headline claim was found to fail in every form; the headline claims that fail as written have narrower forms that the evidence supports (listed in section 9).

### 3.2 Major

#### I-1: "Multi-scale inhomogeneous" Ho state rests on features with ordinary alternatives (F-01, B-02, B-08, C-02)

The four characteristics in the abstract do not separate inhomogeneity from ordinary behaviour. (1) Two-component relaxation persists to 100 K, in the paramagnetic range (Fig. 3a,b), and the paper says on p. 8 that two components "naturally" indicate two muon sites (B-02, E-01). (2) The A1/A2 argument (p. 5) treats the ratio as the test for phase coexistence, but the ratio swings between 0.3 and 1.7 at 20–100 K (Fig. 4) where no coexistence is claimed, A1 + A2 stays ≈ 20–22 % while the two exchange (Figs. 3a, 6, 8b), and p. 8 acknowledges the covariance while claiming conclusions do not depend on it (B-08, C-06). The expected ratio (2:1 for Ho, 1:2 for Gd with two 24l sites) is not derived. (3) Incomplete LF decoupling at ≤ 3000 G does not separate persistent dynamics from static fields above 3 kG, in a compound with ≈ 80 % of the ZF asymmetry lost and 0.8–1.7 kG computed fields (C-02). (4) "Broad local-field distributions" were not extracted from any data. The independent evidence that the ordered state is non-uniform is the K1/K2 coexistence from neutron diffraction [18]. What would resolve it: constrained two-site fits with covariance, weak-transverse-field volume fractions across TN2, LF to ≥ 1 T at 2 K.

#### I-2: Redfield table inconsistent with its equation; one τc cannot show distributed timescales (C-03, C-04, C-05)

Eq. 4 with Table I's Hloc and τc gives a zero-field rate of 690, 362, 107, 57 and 47 µs⁻¹ at 5–60 K (γµ = 2π × 135.5 MHz/T), while the plotted fits and data (Fig. 7) have low-field plateaus of 0.62, 0.85, 0.39, 0.31 and 0.27 µs⁻¹; at 5 K the plotted amplitude needs Hloc ≈ 45 G, not 1488 G. Omitting the 2π does not repair it (17.5 µs⁻¹ at 5 K). The decoupling fields, 1/(γµτc) = 0.5–2.2 kG, match the curve shapes, so the amplitude or the units are in doubt. At 50 and 60 K the curves are fixed by the last field point alone. Only λ2 is fitted, with one τc per temperature, which cannot show "distributed spin fluctuation timescales" or inhomogeneity; a finite Hloc at 50–60 K (labelled "Paramagnetic" in Table I) does not show correlations. Resolve with the fit parameters, units and uncertainties, and global fits to both components.

#### I-3: The muon-site calculation does not confirm inhomogeneity or agree with the Gd data (E-03, E-04, E-05)

The calculation yields two static dipolar fields per phase and no distribution, no dynamics and no site energies; the code is unavailable. The computed Gd fields (3.2 and 5.1 kG, p. 9) are described as aligned "perfectly" with the observed Gaussian, whose fitted width is σ ≈ 0.105–0.26 µs⁻¹, i.e. 1.2–3.1 G (σ/γµ), a factor of ~10³ smaller (E-03). The "agreement" with Table I (E-04) is an overlap of 777–1678 G with 1412–1488 G with an Hloc of questionable amplitude (I-2), between a static dipolar field and a fitted "dynamic root-mean-square local field"; the K1 pair differs by 16 %, narrower than the Gd pair (57 %) that the paper calls homogeneous. The method's preprint [35] (opened, C-001) lists these two compounds as benchmarks with this paper as the experimental reference, so for them the validation is circular, and its other benchmark rows deviate from their comparison values by tens of percent up to a factor of ~4.6. The Gd calculation uses the Ho propagation vector with 7.94 µB (the effective, not saturation, moment) and no Gd structure source. The calculation supports kG-scale fields; it cannot confirm coexisting domains. Resolve with powder-averaged distributions, site energies and a Gd structure.

#### I-4: Homogeneous-to-inhomogeneous "tuning" rests on two compounds measured differently, and the mechanism is untested (D-01, F-02, F-03)

Gd was measured only in ZF, on HIFI, 5–50 K, with an 11 % background; Ho on EMU, 2–100 K, with LF and Redfield analysis. The Gd Gaussian width (≈ 1–3 G, nearly the same at 5 and 50 K, Fig. 3d) is not the field distribution of the ordered state; ≈ 70 % of the sample signal is lost (D-01). "Homogeneous" is therefore not tested. A series-wide tuning law from two of more than a dozen members, with the cause attributed to "competing 4d-4f magnetic forces" while no measurement separates that competition from the Ho anisotropy the paper also invokes (p. 10–11), is not shown (F-03). What stands: the two compounds' ZF line shapes and parameter dependences differ. Resolve with identical protocols on both, and intermediate Ln.

#### I-5: The 46 K energy scale is not identified in the µSR data (B-06)

λ1 and λ2 decrease smoothly from 10 K to 100 K (Fig. 3b), with no step or kink at 46 K; the 46 K points in Fig. 3a are single-point excursions. The scale near 46–50 K is known from neutron diffraction [18], which reports no clear anomaly at TN1 in bulk data. Resolve with finer data at 40–60 K and a fit with a defined functional form.

## 4. Minor and cosmetic points

- A-01 (Minor): TN1 = 46 K has no source; [18] gives ~50 K.
- B-05 (Minor): absence of oscillations: both explanations are given by the paper; the computed fields correspond to 10–23 MHz.
- B-07 (Minor): the "2:1" rule is not derived.
- C-06 (Minor, lowered from Major in Phase 7): the claim that the A1/A2 covariance does not matter has no test behind it; the paper states the covariance itself (p. 8) and the amplitude-based conclusions are rated under B-08.
- D-03 (Minor): the Gd 1:2 ratio is a generic powder average and does not test homogeneity.
- E-02 (Minor, Cannot Evaluate): the code and site energies are unavailable.
- F-04 (Minor): "not reported in any d-f coupled magnetic systems" is an unsupported universal negative.
- F-05 (Minor): "novel and cutting-edge" is supported only by the authors' preprint.
- Cosmetic: the fixed-field data (Fig. 8) are cited as "Fig. 7a-c" (pp. 7–8); "several kG" for a 3000 G maximum; "nearly a 2/3 drop" for a measured ≈ 78 % loss; the Table I caption ends in a comma; Fig. 8 is referred to as Fig. 7 in the text.
- No sample characterization, no tabulated uncertainties, no goodness of fit, and different fixed backgrounds per data set; no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question could not be asked because the run was automated.

## 6. References

Two references were read in full text. [18] (Basu et al. 2020, arXiv version): supports in part. The K1/K2 coexistence and the moments used match; it reports TN1 ~ 50 K and gives no µSR-scale inhomogeneity (C-002). [35] (MEOWN): supports in part. The numbers are identical, but its benchmark for these two compounds is this paper (C-001). The other references were not opened: records for [20], [22], [28], [35], [41] were checked against Crossref or arXiv and match (for [22] the arXiv posting year, 2025, differs from the journal year cited); [21], [36], [37], [38], [42]–[46] were not opened, so statements resting on them are unverified.

## 7. Methods

Seven topics (05_methods.md). Sound: instrument and α described; temperature series dense through the transitions; spectra and fits shown; the pulse-width limitation and the A1/A2 covariance are acknowledged. Gaps: component identifiability and constrained fits (Topic 1); different instruments, backgrounds and LF coverage for the two compounds (Topic 2); missing fraction and LF field range (Topic 3); Redfield amplitude inconsistency and missing uncertainties (Topic 4); circular and unavailable muon-site validation (Topic 5); no sample characterization (Topic 6); no data or code availability (Topic 7).

## 8. What would settle the open questions

Most decisive first; the first three are the smallest set that would resolve I-1 and I-4:

1. Weak-transverse-field µSR on both compounds across the transitions: the magnetic volume fraction, which is the direct measure of phase coexistence.
2. LF to ≥ 1 T at 2 K on Ho and the same ZF/LF protocol on Gd, on the same instrument.
3. Global fits with constrained site fractions above TN1 and covariance matrices for the two components.
4. The Redfield fit table with units, γµ and uncertainties, fitted to both components.
5. A powder-averaged field distribution from the calculation, site energies and bond lengths, a Gd structure source, and a calculation with an independent method.
6. A deposit of the raw muon data and the calculation inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: two energy scales near 46 and 10 K identified by µSR | established in part (10 K scale; 46–50 K comes from neutron data) |
| C-05: Redfield analysis confirms strong local fields and distributed timescales | established in part (decoupling scale of order 10³ G; distribution and inhomogeneity not shown) |
| D-01: Gd is a comparatively homogeneous antiferromagnet | established in part (transition at ≈ 15 K; homogeneity untested) |
| E-05: calculations confirm the field distribution arises from coexisting domains at different sites | established in part (kG-scale site fields; no confirmation) |
| F-01: Ho is a multi-scale inhomogeneous state | established in part (complex two-component relaxation, 10 K transition, K1/K2 coexistence from [18]; multi-scale inhomogeneity not shown) |
| F-02: rare-earth ion tunes homogeneous to inhomogeneous | established in part (Ho and Gd differ in ZF line shape on two instruments; series and mechanism not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ba3 HoRu2 O9 shows two successive magnetic orderings, TN 1 = 46 K and … | 1 | Partially Supported | Minor | Medium |
| A-02 | Ba3 GdRu2 O9 consists of Gd3+ (L = 0) S-state ions and shows primarily… | 1 | Supported | none | Medium |
| A-03 | ZF µSR measurements on Ba3 HoRu2 O9 were carried out using the EMU spe… | 1 | Supported | none | Medium |
| B-01 | the ZF asymmetry spectra of Ba3 HoRu2 O9 are well fitted using a two-c… | 1 | Supported | none | Medium |
| B-02 | The fact that these two relaxations remain present throughout the enti… | 2 | Unsupported | Major | Medium |
| B-03 | Fig. 3a shows that both asymmetry components exhibit nearly a 2/3 drop… | 1 | Supported | none | Medium |
| B-04 | The broad maxima observed in both λ1 (T) and λ2 (T) near 10 K further … | 1 | Supported | none | Medium |
| B-05 | … absence of oscillations suggests that the internal fields are broadl… | 1 | Partially Supported | Minor | Medium |
| B-06 | The µSR results identify two characteristic magnetic energy scales nea… | 2 | Partially Supported | Major | Medium |
| B-07 | As the data clearly shows, Ba3 HoRu2 O9 completely violates this rule;… | 2 | Partially Supported | Minor | Medium |
| B-08 | This strong temperature dependence confirms that the signals in the Ho… | 3 | Unsupported | Major | Medium |
| C-01 | However, the decoupling remains incomplete even at the highest applied… | 1 | Supported | none | Medium |
| C-02 | The remaining relaxation, therefore, shows that dynamic magnetic fluct… | 3 | Partially Supported | Major | Medium |
| C-03 | The Redfield analysis clearly reveals (shown in Table 1) that the loca… | 2 | Contradicted | Major | Medium |
| C-04 | Even at 50 and 60 K, the extracted values remain sizeable, around 842 … | 2 | Unsupported | Major | Medium |
| C-05 | Redfield analysis of the LF dependence of the relaxation rate further … | 2 | Partially Supported | Major | Medium |
| C-06 | Importantly, our conclusions are based on the temperature dependence o… | 2 | Unsupported | Minor | Medium |
| D-01 | Ba3 GdRu2 O9 shows a comparatively homogeneous antiferromagnetic groun… | 2 | Partially Supported | Major | Medium |
| D-02 | The exponential relaxation rate displays a pronounced peak near 14.5 K… | 1 | Supported | none | Medium |
| D-03 | It drops smoothly and settles right around 0.5 below its magnetic orde… | 2 | Unsupported | Minor | Medium |
| E-01 | In complex 6H-perovskite structures, the presence of multiple relaxati… | 1 | Supported | none | Medium |
| E-02 | the algorithm identifies two stable muon stopping sites: the first at … | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | This larger and more discrete field scale aligns perfectly with the ho… | 2 | Contradicted | Major | Medium |
| E-04 | The calculated dipolar fields across the coexisting K1 and K2 domains … | 2 | Unsupported | Major | Medium |
| E-05 | … muon site and dipolar field calculations confirm that this broad fie… | 3 | Partially Supported | Major | Medium |
| F-01 | Ba3 HoRu2 O9 exhibits a multi-scale inhomogeneous magnetic state chara… | 3 | Partially Supported | Major | Medium |
| F-02 | Our results establish that varying the rare-earth ion in the Ba3 LnRu2… | 3 | Partially Supported | Major | Medium |
| F-03 | Therefore, the inhomogeneous magnetic state we observe is not just a b… | 3 | Unsupported | Major | High |
| F-04 | Such a unique phenomenon is not reported in any d-f coupled magnetic s… | 2 | Unsupported | Minor | Low |
| F-05 | The integration of machine-learning-assisted algorithms for muon site … | 1 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Pandey et al., MEOWN, arXiv:2609.17063 (2026) | full_text | confirmed |
| C-002 | T. Basu et al., Cooperative Ru(4d)-Ho(4f) magnetic ordering and phase coexistence in Ba3HoRu2O9, Phys. Rev. B 102, 020409 (2020), read as arXiv:2005.10861v2 | full_text | confirmed |
| C-003 | A. D. Hillier et al., Muon spin spectroscopy, Nat. Rev. Methods Primers 2, 4 (2022), doi:10.1038/s43586-021-00089-0 | abstract | unverified |
| C-004 | S. J. Blundell, R. De Renzi, T. Lancaster, F. L. Pratt, Muon Spectroscopy: An Introduction (Oxford University Press, 2021) | none | unverified |
| C-005 | A. Zorko et al., Nat. Commun. 5, 3222 (2014) (paper's [41]) | metadata | unverified |
| C-006 | M. Kumar et al., ACS Appl. Energy Mater. (2026), arXiv:2512.24758 (paper's [22]) | metadata | unverified |
| C-007 | E. Kushwaha et al., Phys. Rev. B 109, 224418 (2024) (paper's [20]) | metadata | unverified |
| C-008 | Y. Doi, Y. Hinatsu, J. Mater. Chem. 12, 1792 (2002) (paper's [21]) | none | unverified |
| C-009 | C. P. Slichter, Principles of Magnetic Resonance, 3rd ed. (1990) (paper's [36]) | none | unverified |

## Appendix C: Limits of this review

- References [21], [36], [37], [38], [42]–[46] and the published PRB versions were not opened. The statements about decoupling, powder averaging and γµ rest on standard muSR practice recalled from the field, with C-003 and C-004 as unverified benchmarks; the γµ value and the numerical consequences in C-03 are calculations that can be checked from the paper's own equation and figure.
- Values from figures are read from enlarged panels with the uncertainties stated in the extraction; no raw data were available.
- The supplementary tables of [18] were not read; only Table 1 of its main text was used.
- The MEOWN preprint was read in part (abstract, benchmark section, Table II, reference list).
- No data or code of the paper were available; no calculation was rerun.
- The pulse width of ISIS is not stated in the paper and was not looked up.
