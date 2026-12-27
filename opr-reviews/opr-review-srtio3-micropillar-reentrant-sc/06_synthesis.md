# Review of "Reentrant Superconductivity in Strontium Titanate Micropillars Under Elastic Stress"

| | |
|---|---|
| Paper | arXiv:2611.36638, version v1 (26 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presses a scanning-SQUID chip onto a 6 μm-wide Nb-doped SrTiO3 micropillar at 13–424 mK. It reports that the local diamagnetic (AC susceptibility) signal first falls and then rises to several times its zero-stress value as the stress grows to ~0.1 GPa. It interprets this as a 90° tetragonal-domain reorientation that first compresses and then stretches the c-axis, and argues that this supports quantum-critical ferroelectric pairing models and reconciles earlier conflicting compression experiments. The measurement is real and novel, and a titanium control pillar does not show the effect (B-10, D-01, F-11). But the first branch begins at contact, while the measured stress is near zero, and is not separated from contact heating or a background shift (B-04). The size of the second branch is hard to reconcile with a change of the pillar's own superfluid density (B-06). And no measurement establishes the pillar's crystal orientation or domain state (E-04, E-05). The theoretical conclusions (F-04, F-05) therefore rest on an interpretation that the data allow but do not single out. The most important reason: the c-axis direction, which decides every step of the argument, is neither measured nor stated.

**In plain language.** The authors squeezed a tiny pillar of a superconducting crystal with a sensitive magnetic sensor and saw the superconducting signal drop and then grow strongly. They explain this by the crystal's internal structure flipping direction under pressure, and say this backs one theory of why the material superconducts. The measurement is new and interesting. But the drop could come from simply touching the pillar, nobody checked which way the crystal structure points, and only one pillar was measured, so the explanation and the theory conclusions are not yet established.

## 2. What the paper establishes

- **A working technique.** A FIB-milled SrTiO3 micropillar (A-01) was loaded repeatedly by a scanning-SQUID chip on a force-sensing cantilever at millikelvin temperatures, with simultaneous susceptibility and force recorded, and was undamaged afterwards (A-02). The contact geometry, with the pillar top on the flat Si inside the pickup loop, avoids electrical shorts. This combination is a genuine methodological step (F-11, in narrower form).
- **The raw observation.** In one pillar, at every temperature with a signal, the diamagnetic signal turns back towards zero at contact and later rises to 2.4–4.4 times its pre-contact value (B-01, B-03, B-05, B-08). The full sweeps are shown (Fig. 2), not only extracted values.
- **A resolved signal at 405 mK under load.** Under ~0.1 GPa a diamagnetic signal is resolved at 405 mK, where none is seen at zero stress (C-03, narrower form); the zero-stress onset is between 380 and 405 mK (C-01).
- **A useful control.** A Ti micropillar loaded the same way shows only 5–20% changes (D-01, D-02), so the SQUID, field coil and cantilever loading alone do not produce several-fold changes for a metallic superconducting pillar up to ~40 MPa (D-03, narrower form).
- **Step-like force at low load.** The SrTiO3 stress trace shows sudden steps that the Ti trace does not (E-01).
- Correct imports: carrier concentration from [37] (A-05); domain alignment perpendicular to [001] compression in bulk SrTiO3 (E-07, direction only); the order of magnitude of the strain (A-04).

## 3. Main problems

### 3.1 Critical

**3.1.1 The support for quantum-critical ferroelectric models is not established (F-04; also F-01, F-02, E-04).**
The chain is: the signal reduction is a stress-induced superconducting suppression; the c-axis starts along the pillar axis; it rotates 90° under load; c-axis compression lowers and c-axis tension raises Tc in soft-mode models. None of the first three links is measured. The pillar's crystallographic orientation is not stated anywhere (pp. 3–4), and there is no domain measurement; Fig. 4b is a schematic chosen to fit the data. The cited theory does not provide a definite sign for uniaxial compression: Dunnett et al. state that "both decreases and increases in Tc under uniaxial compressive strains are possible" [C-002], and Edge et al. contain no strain analysis [C-001] (F-02, F-03). The data therefore do not discriminate the quantum-critical models from the other mechanisms the paper lists. *Resolve by:* stating and measuring the pillar orientation, measuring the domain state under load (e.g. micro-Laue or Raman), and comparing ΔTc per unit c-axis strain with a model prediction.

**3.1.2 The reconciliation of earlier compression experiments is a hypothesis (F-05; also F-06, F-07, F-09).**
The paper states that the dimensions of Pfeiffer's samples are unknown (p. 11), and no earlier sample's domain state is known. A bulk crystal of the same composition (2 × 0.2 × 10 mm3) already showed a Tc decrease followed by a relative maximum under [001] compression, which its authors attributed to a stress-induced polar transition [C-003]. Bulk SrTiO3 at 2 K reorients completely under [001] stress [C-006], which runs against the premise that bulk samples cannot. With one pillar and one carrier concentration, the paper cannot test size dependence or set aside the carrier-concentration explanation. *Resolve by:* a series of pillars and bars of different sizes cut from one crystal, measured under the same protocol.

### 3.2 Major

**3.2.1 The low-stress "suppression" coincides with contact and is not separated from contact effects (B-04, B-10, C-02, F-01).**
In Fig. 2 the signal turns back at ~3.6–3.8 V, while the stress trace stays at zero until ~4.3–4.5 V. At 247–328 mK the "low stress" value is positive (Fig. 4a), which a superconductor cannot produce, so the zero reference shifts at contact by a few Φ0/A, comparable to the whole zero-stress signal near Tc. The suppression is largest near Tc. The Ti control also shows a contact dip of the same sign that grows towards its Tc (D-02). A metallic Ti pillar conducts heat far better than lightly doped SrTiO3, so the control limits but does not rule out contact heating (D-03). The low-stress Tc of ~250 mK cannot be extracted from these offset, non-monotonic minima (C-02). *Resolve by:* load–unload cycles, the dependence of the reduction on field-coil excitation, and a temperature log during contact.

**3.2.2 The size of the high-stress enhancement is not explained by the pillar alone (B-06, A-07, C-04).**
At 13–48 mK (T/Tc ≤ 0.13) the signal rises by a factor of 2.9–4.0. For a 3 μm-radius cylinder with the penetration depth of Nb:SrTiO3 (870 nm at optimal doping, larger at lower doping [C-010]), the screened fraction is roughly 0.3–0.5, so even an infinite superfluid density would raise the pillar's own signal only by a factor of about 2–3.6. The approach curve of the SrTiO3 sample grows over several volts, unlike the abrupt Ti approach, which suggests significant coupling to the superconducting base and crystal around the pillar (A-07). No coupling model, unloading data or second pillar is shown. *Resolve by:* a mutual-inductance model of the pillar geometry, a reference measurement over the base, and load–unload sweeps.

**3.2.3 The domain-reorientation interpretation is plausible but not singled out (E-05, E-02, E-04, E-06).**
Stress-driven 90° switching is well documented in SrTiO3 [C-006], and the force steps in Fig. S1 are of a plausible size (a full switch of a 12 μm pillar would shorten it by ~7 nm). But stick–slip at the contact, heating, coupling changes and a stress-induced polar instability [C-003] all remain open, and none is tested by a measurement. The initial single-domain state with c along the pillar axis is assumed (E-04). Generalizing to "small SrTiO3 samples" (E-06) rests on one pillar. *Resolve by:* hysteretic load–unload switching on pillars of two orientations, with a structural probe.

**3.2.4 The exclusion of a stress-induced ferroelectric transition is inconclusive (F-14, F-13).**
The features occur at nominal stresses about half the cited ~100 MPa critical stress. The stress is uncalibrated in the text (A-03). It is a nominal stress over the whole cross-section, and local contact stress may be higher. The 100 MPa value from [91] could not be checked (abstract only). The text gives different stress ranges for the same features (p. 6 vs p. 12). *Resolve by:* calibrated stress with uncertainty, and a polarization or dielectric probe.

**3.2.5 The control and the technique claims are narrower than stated (D-03, D-07, F-11, F-12).**
The Ti pillar is tapered, reached ~40 MPa rather than ~100 MPa, and couples differently to the SQUID. "Huge" strains and structural homogeneity are not demonstrated: the strain is ≲0.1% (≈0.04% with E ≈ 270 GPa [C-009]), and the paper's own model involves mixed-domain states.

**3.2.6 Theory citations overstated (F-02).** See 3.1.1: neither [4] nor [11] gives the definite c-axis sign the text attributes to them.

## 4. Minor and cosmetic points

- Stress calibration (spring constant, area, uncertainty) not reported (A-03).
- Thermometer, its calibration and the sample temperature during contact not reported (A-06).
- Fig. 4a does not match Fig. 2 at 247 and 282 mK: for example 282 mK end point ≈ −90 Φ0/A in Fig. 2 (after the x2 factor) vs ≈ −117 in Fig. 4a (C-05).
- "70-100%" (text) vs "80% ... typical" (caption); "400%" (text) vs "300-400%" (caption), and whether "400%" means a factor of 4 or 5 (B-03, B-07).
- The linear high-stress regime is seen only at 13–153 mK (B-09).
- The Fig. 3 caption calls 586 mK "above Tc", but a step is still visible there (D-06); the Ti pillar's Tc is not measured.
- hcp Ti is not direction-independent by symmetry; "not ... any dependence on stress direction" is too strong (D-04).
- Domain-wall mobility at millikelvin temperatures is not shown by the cited abstracts (E-09: 10–140 K).
- [41] concerns plastic deformation and is not an example of elastic c-axis compression (F-10).
- The p. 7 text says the local minima are in "Fig. 1"; Fig. 2 is meant.
- References [2] and [25] are the same paper.
- Ref. [79] (dislocation plasticity of micropillars) is cited for PZT domain mobility near free surfaces; only its record was reached (C-014), so this possible misplacement is flagged for the authors to check.
- Uchic et al. [45] is cited for a "superelastic microstructure known as a micropillar"; the record (title on size effects in plasticity) suggests it is a general micropillar reference (record only, C-015).
- The orientation of the pillar axis, FIB surface damage, and the field-coil excitation are not stated (Topics 1–2 of the methods).

## 5. Concerns raised at intake

None: standard review.

## 6. References

Deep-dives were written for [4], [11], [37], [39], [41], [65], [66], [72] and [91].

- **Supports:** [37] Herrera & Sochnikov (full text): same carrier concentration; non-monotonic Tc under [001] compression, a relative and not absolute enhancement, attributed to a polar transition [C-003].
- **Supports in part:** [4] Edge et al. (full text): QC principle, but no strain analysis [C-001]. [11] Dunnett et al. (full text): uniform strain behaves as stated, but uniaxial compression can go either way [C-002]. [66] Chang (abstract): c-perpendicular domains under [001] stress; magnitude unchecked [C-006]. [72] Li et al. (abstract): 90° switching in BaTiO3 micropillars; initial alignment unchecked [C-007]. [91] Uwe & Sakudo (abstract): stress-induced ferroelectricity; critical stress unchecked [C-008]. [41] Hameed et al. (full text): plastic, not elastic, compression [C-009].
- **Could not access:** [39] Pfeiffer & Schooley 1970 [C-004] and [65] Müller et al. 1970 [C-005] (records only). Statements about Pfeiffer's samples HR33/Nb20 and about the 0.3 mm vs several-mm size effect are therefore unverified.
- **Notice:** [4] has an erratum (Phys. Rev. Lett. 117, 219901 (2016)) [C-013]; its text could not be read.
- Records of all 92 references were checked; all exist as cited (Phase 1), apart from the duplicate [2]/[25].

## 7. Methods

- *SQUID susceptometry* (Topic 1): the contact geometry is cleverly arranged, but there are no excitation details and no coupling model; the pillar's share of the signal is unknown.
- *Sample preparation* (Topic 2): fabrication and post-mortem SEM are clearly reported; crystal orientation and FIB damage are not.
- *Stress and strain* (Topic 3): the principle is sound; calibration and unloading are missing; E is underestimated by ~2.7x relative to ~270 GPa [C-009].
- *Thermometry and heating* (Topic 4): no thermometer, log or heating test, with the pulse tube off and the chip in contact.
- *Controls* (Topic 5): the Ti control is well chosen but imperfectly matched in geometry, stress range and thermal conductance.
- *Processing and consistency* (Topic 6): raw sweeps are shown, which is good. The zero reference shifts at contact, extrema are taken in unstable regions, and several text/figure values do not agree.
- *Replication* (Topic 7): one pillar, one loading sweep per temperature, no uncertainties.
- *Availability* (Topic 8): raw data only on request.

## 8. What would settle the open questions

Most decisive first. Items marked * are the smallest set that would resolve the Critical findings.

1. *State and measure the pillar's crystallographic orientation and its domain state at zero and high load (Laue/micro-Laue, Raman or polarized light) (E-04, E-05, F-04).
2. *Load–unload cycles at several temperatures on this pillar and on at least one more, including one of a different orientation; the domain model predicts a different sequence for a different orientation (B-10, E-02, E-05, F-05).
3. *A size series of pillars and bars from one crystal under the same protocol (F-05, F-06, F-07).
4. The dependence of the contact-induced reduction on field-coil excitation, plus a temperature log during contact (B-04, D-03).
5. A mutual-inductance model of the pillar and a reference measurement over the base, to convert the signal into λ and to separate pillar from surroundings (A-07, B-06, C-04).
6. Calibrated stress with uncertainties (A-03, F-14).
7. Temperature sweeps at fixed load to define Tc under stress (C-02, C-03).
8. A quantitative comparison of ΔTc per unit c-axis strain with the soft-mode model (F-02, F-04).
9. Raw data and the extraction rule for Fig. 4a (C-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-10: susceptibility first suppressed at low stress, then enhanced at high stress | established in part |
| B-06: superconducting state enhanced at high stress (~10–100 MPa) | established in part |
| D-03: Ti control rules out loop deformation and contact heating | established in part |
| E-05: reentrant behaviour suggests a domain reorientation | established in part |
| F-04: behaviour strongly supports quantum critical ferroelectric models | not established |
| F-05: explains previous contradictory experiments | not established |
| F-11: technique provides a unique set of advantages | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | progressive steps of lower beam currents (15 nA to 24 pA) until a vertical,… | 1 | Supported | none | High |
| A-02 | After our scanning SQUID experiment compressed the pillar many times, the pillar shows no… | 1 | Supported | none | High |
| A-03 | The capacitance signal (displacement of the flexible cantilever) was used to calculate the force… | 1 | Partially Supported | Minor | Medium |
| A-04 | because the maximum stress achieved in this experiment is on the order of 0.1… | 1 | Supported | none | Medium |
| A-05 | The carrier concentration of this sample was 6.4×1019 cm-3 [37]. | 1 | Supported | none | Medium |
| A-06 | The temperature of the sample stage remained stable for around 3 minutes after the… | 1 | Supported | none | Medium |
| A-07 | This susceptibility signal represents the superconducting strength of the material comprising the pillar. | 2 | Partially Supported | Major | Medium |
| B-01 | The susceptibility signal is reduced (in amplitude) immediately after contact and continues decreasing for… | 2 | Supported | none | High |
| B-02 | This corresponds to a stress range of ~0 MPa to ~5 MPa, see Fig.… | 1 | Supported | none | Medium |
| B-03 | For one temperature, 153 mK, the susceptibility amplitude was only reduced by 35%, but… | 1 | Supported | none | Medium |
| B-04 | This decrease in the susceptibility amplitude indicates that the superconducting state in the pillar… | 2 | Unsupported | Major | Medium |
| B-05 | For every temperature it eventually exceeded its zero-stress value | 2 | Supported | none | High |
| B-06 | which shows that the superconducting state in the pillar at high stress (~10 MPa… | 3 | Partially Supported | Major | Medium |
| B-07 | At our highest stresses of around 100 MPa, an enhancement of 400% compared to… | 1 | Partially Supported | Cosmetic | Medium |
| B-08 | For all temperatures, the susceptibility signal in this region is unstable. | 1 | Supported | none | High |
| B-09 | As stress increases further, susceptibility typically saturates, changing from a dramatically steep but somewhat… | 1 | Partially Supported | Minor | Medium |
| B-10 | Our results reveal two distinct behaviors of the AC susceptibility under compressive stress, wherein… | 2 | Partially Supported | Major | Medium |
| C-01 | Under zero stress, we see a typical [24] superconducting critical temperature of ~380 mK. | 1 | Supported | none | Medium |
| C-02 | Under a small amount of compressive stress (blue line in Fig. 4a), the critical… | 2 | Unsupported | Major | Medium |
| C-03 | Under high compressive stress (red line in Fig. 4a), the critical temperature is enhanced… | 2 | Partially Supported | Major | Medium |
| C-04 | not only is the superconducting strength (i.e., superfluid density) reduced at low stress and… | 3 | Unsupported | Minor | Medium |
| C-05 | The susceptibilities at key extrema from Fig. 2 are plotted here against temperature. | 1 | Partially Supported | Minor | Medium |
| D-01 | Our results on the Ti micropillar (Fig. 3) show only small effects of susceptibility… | 1 | Supported | none | High |
| D-02 | The decrease of the amplitude is about ~5% of the total amplitude for lower… | 1 | Supported | none | Medium |
| D-03 | Importantly, we did not observe any features in our measurements in the Ti control… | 2 | Partially Supported | Major | Medium |
| D-04 | Thus, its superconducting state is not expected to have any dependence on stress direction,… | 1 | Partially Supported | Minor | Medium |
| D-05 | Pressures in our experimental setup were too low to induce the α-ω structural phase… | 1 | Supported | none | Medium |
| D-06 | Each subplot is a different temperature, with the lowest temperature on the top left… | 1 | Unsupported | Minor | Medium |
| D-07 | A different micropillar made of titanium was fabricated and measured identically as a control… | 1 | Partially Supported | Minor | High |
| E-01 | A zoomed-in view of a typical SrTi0.996Nb0.004O3 stress curve from Fig. 2 shows a… | 1 | Supported | none | High |
| E-02 | that is indicative of sizable tetragonal domains suddenly reorienting. | 2 | Unsupported | Major | Medium |
| E-03 | In addition, the suppression of the superconducting state is unstable, which is expected if… | 2 | Unsupported | Minor | Medium |
| E-04 | Under a 90-degree domain reorientation, the pillar would have an initial zero-stress state that… | 2 | Unsupported | Major | High |
| E-05 | This reentrant superconductivity suggests that the micropillar experiences a domain reorientation | 3 | Partially Supported | Major | Medium |
| E-06 | Our results on our SrTi0.996Nb0.004O3 micropillar suggest that tetragonal domains in small SrTiO3 samples… | 3 | Unsupported | Major | High |
| E-07 | when SrTiO3 is compressed with dozens of MPa they will align with their c-axes… | 1 | Supported | none | Medium |
| E-08 | including simulations on micropillars that reveal an initial domain alignment parallel to the pillar… | 1 | Cannot Evaluate | Minor | Medium |
| E-09 | They are mobile even at low temperatures [59,64] | 1 | Partially Supported | Minor | Medium |
| F-01 | Thus, the suppression of the superconducting state that we observe in this stress range… | 2 | Unsupported | Major | Medium |
| F-02 | these models predict that c-axis compressive strain will stiffen the ferroelectric TO phonon mode,… | 1 | Partially Supported | Major | High |
| F-03 | A major challenge that quantum critical models of superconductivity have faced is matching results… | 1 | Partially Supported | Minor | High |
| F-04 | Overall, the susceptibility behavior strongly supports quantum critical ferroelectric models of superconductivity in SrTiO3… | 3 | Unsupported | Critical | Medium |
| F-05 | and explains previous contradictory experiments in the context of strain-tuning within the quantum critical… | 3 | Unsupported | Critical | Medium |
| F-06 | This manuscript shows that compressed mesoscopic samples, conversely, will ultimately enhance the superconducting state… | 3 | Unsupported | Major | High |
| F-07 | When considering sample size and domain mobility, past experiments on compressed SrTiO3 present a… | 2 | Unsupported | Minor | Medium |
| F-08 | Our sample has a carrier concentration of 6.4×1019 cm-3, which is the same as… | 1 | Supported | none | Medium |
| F-09 | The results presented in this manuscript challenge the notion that changing the carrier concentration… | 2 | Unsupported | Minor | High |
| F-10 | some experiments show an enhancement in the critical temperature [39,41], others a suppression [42],… | 1 | Partially Supported | Minor | Medium |
| F-11 | In addition, our newly developed technique provides a unique set of advantages for future… | 2 | Partially Supported | Major | Medium |
| F-12 | Structurally homogenous samples and huge, continuous strains are accessible with the technique presented in… | 2 | Unsupported | Minor | High |
| F-13 | in our experiment it achieved a maximum of ~100 MPa of stress. This is… | 1 | Cannot Evaluate | Minor | Medium |
| F-14 | the pressures at which the suppression (~0-10 MPa) and sharp enhancement (~10-50 MPa) occur… | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. M. Edge, Y. Kedem, U. Aschauer, N. A. Spaldin, A. V. Balatsky, Quantum Critical Origin of the Superconducting Dome in SrTiO3, Phys. Rev. Lett. 115, 247002 (2015) | full_text | confirmed |
| C-002 | K. Dunnett, A. Narayan, N. A. Spaldin, A. V. Balatsky, Strain and ferroelectric soft-mode induced superconductivity in strontium titanate, Phys. Rev. B 97, 144506 (2018) | full_text | confirmed |
| C-003 | C. Herrera and I. Sochnikov, A Local Maximum in the Superconducting Transition Temperature of Nb-Doped Strontium Titanate Under Uniaxial Compressive Stress, J. Supercond. Nov. Magn. 33, 191 (2020) | full_text | confirmed |
| C-004 | E. R. Pfeiffer and J. F. Schooley, Effect of stress on the superconducting transition temperature of SrTiO3, J. Low Temp. Phys. 2, 333 (1970) | metadata | unverified |
| C-005 | K. A. Müller, W. Berlinger, M. Capizzi, H. Gränicher, Monodomain strontium titanate, Solid State Commun. 8, 549 (1970) | metadata | unverified |
| C-006 | T. S. Chang, Domain structure of SrTiO3 under uniaxial stresses, J. Appl. Phys. 43, 3591 (1972) | abstract | confirmed |
| C-007 | Y. Li et al., Superelastic oxide micropillars enabled by surface tension-modulated 90° domain switching with excellent fatigue resistance, Proc. Natl. Acad. Sci. U.S.A. 118, e2025255118 (2021) | abstract | confirmed |
| C-008 | H. Uwe and T. Sakudo, Stress-induced ferroelectricity and soft phonon modes in SrTiO3, Phys. Rev. B 13, 271 (1976) | abstract | confirmed |
| C-009 | S. Hameed et al., Enhanced superconductivity and ferroelectric quantum criticality in plastically deformed strontium titanate, Nat. Mater. 21, 54 (2022) | full_text | confirmed |
| C-010 | C. Collignon, B. Fauqué, A. Cavanna, U. Gennser, D. Mailly, K. Behnia, Superfluid density and carrier concentration across a superconducting dome: The case of strontium titanate, Phys. Rev. B 96, 224506 (2017) | full_text | confirmed |
| C-011 | E. R. Pfeiffer and J. F. Schooley, Effect of Stress on the Superconductive Transition Temperature of Strontium Titanate, Phys. Rev. Lett. 19, 783 (1967) | abstract | confirmed |
| C-012 | A. V. Kityk, W. Schranz, P. Sondergeld, D. Havlik, E. K. H. Salje, J. F. Scott, Low-frequency superelasticity and nonlinear elastic behavior of SrTiO3 crystals, Phys. Rev. B 61, 946 (2000) | abstract | confirmed |
| C-013 | J. M. Edge, Y. Kedem, U. Aschauer, N. A. Spaldin, A. V. Balatsky, Erratum: Quantum Critical Origin of the Superconducting Dome in SrTiO3 [Phys. Rev. Lett. 115, 247002 (2015)], Phys. Rev. Lett. 117, 219901 (2016) | metadata | unverified |
| C-014 | J. A. El-Awady, M. Wen, N. M. Ghoniem, The role of the weakest-link mechanism in controlling the plasticity of micropillars, J. Mech. Phys. Solids 57, 32 (2009) | metadata | unverified |
| C-015 | M. D. Uchic, D. M. Dimiduk, J. N. Florando, W. D. Nix, Sample Dimensions Influence Strength and Crystal Plasticity, Science 305, 986 (2004) | metadata | unverified |
| C-016 | L. A. Giannuzzi and F. A. Stevie, A review of focused ion beam milling techniques for TEM specimen preparation, Micron 30, 197 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- Full texts of [39] Pfeiffer & Schooley (1970) and [65] Müller et al. (1970) could not be reached (records only); statements about Pfeiffer's samples and about size-dependent domain mechanics rest on them and are unverified.
- [66], [72], [91], [42], [64] were read as abstracts only; the stress magnitudes in [65,66], the initial-alignment detail in [72] (E-08) and the critical stress in [91] (F-13) are unchecked.
- The erratum to [4] could not be read.
- No raw data were available; values were read from rendered figures (±2–3 Φ0/A at the x1 scale), which limits C-05 and the ratio checks.
- The screening estimate in B-06 uses a uniform-axial-field cylinder model; the real field-coil geometry is nonuniform. It is an order-of-magnitude argument.
- Thermal-conductivity comparisons between Ti and Nb:SrTiO3 (D-03) are qualitative; no source on these values was opened.
- The Supplementary Information (Fig. S1) was supplied in the PDF; nothing referred to was missing.
- No sub-agent tool was available; the whole review, including Phase 7, was done in one agent context (see `07_verification.md`).
