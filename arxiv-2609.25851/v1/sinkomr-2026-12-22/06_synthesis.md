# Review of "Cryogenic Voltage Control of Magnetism in Silicon-Integrated SrTiO3/Fe Heterostructures"

| | |
|---|---|
| Paper | arXiv:2609.25851, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Fe (0.7-4 nm) on 100 nm SrTiO3 on silicon, finds the spin reorientation transition near 0.7-0.8 nm, and reports that a back-gate voltage changes the magnetoresistance and Kerr signals of a 0.8 nm film at cryogenic temperature. The room-temperature anisotropy analysis holds, and a gate dependence of the magnetoresistance peak field is clearly shown. The quantitative and imaging conclusions do not hold as written. The voltage-control coefficient rests on an unsupported pinning factor and on a gate field that ignores an 8.5 nm SiO2 layer visible in the paper's own EDX. The plotted first-principles slope is one tenth of its label. The polar Kerr images are not separated from an electro-optic response of SrTiO3.

**In plain language.** The authors applied a voltage under a very thin iron film and saw its magnetic behaviour change. That change appears real in the electrical measurement. How large the underlying magnetic effect is, what causes it, and whether the microscope pictures show magnetic domains are not yet established.

## 2. What the paper establishes

- An epitaxial, continuous Fe film on SrTiO3/Si (A-01, A-02).
- A linear thickness dependence of the anisotropy with slope matching shape anisotropy, Kint near 1.3-1.4 mJ/m² from magnetometry and FMR, and a 0.8 nm film close to the transition (B-01, B-03, B-07); the anisotropy is lower at 4.2 K (B-06).
- Resistance peaks during reversal (C-01) whose field shifts monotonically and with polarity under gate voltage, by about -12 mT between -7.5 and +7.5 V, in one device (C-03); leakage stated below 100 nA (C-08).
- A clear loss of longitudinal Kerr loop amplitude at -10 V (F-01), darker polar images at -10 V (F-04), and a volatile response (F-06).
- Inhomogeneous magnetic contrast in MFM of a sibling sample (C-06); frozen-out ion migration is a reasonable premise (D-10); the DFT field trend has the stated sign (D-06); the simulated landscape shows pinning (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The VCMA coefficient is not established (D-02, D-01, D-03)

Eq. 4 sets the pinning factor η to 1. The paper's own numbers give η of about 0.2 to 0.3 if Hp measures the barrier, its simulation about 0.2, and its thickness-spread argument 0.25 to 0.5 (D-01). The field E = Vg/100 nm also ignores 8.5 ± 1 nm of SiO2 in series (Fig. 8b). For a SrTiO3 permittivity between 100 and 2700 only 31 % to 2 % of the voltage drops across SrTiO3; the permittivity of this film is not measured (a related film reaches about 2700 [C-001]). Both points raise |ξ|. The authors could therefore call -100 fJ/Vm a floor, but that needs the whole shift to be VCMA and the pinning model to hold, and neither is shown. So the value and its order of magnitude are open, and the comparison with the state of the art cannot be made (D-03) [C-005]. The same series layer also limits what a high SrTiO3 permittivity can gain (D-09, minor). Resolution: C-V of the stack at 6 K and a direct gate-dependent anisotropy measurement.

#### I-2: The polar Kerr images are not shown to be magnetic (F-05)

The Fe signal is referenced to bare SrTiO3, which carries no electrode and therefore no gate field. An electro-optic response of the SrTiO3 under the Fe can survive the subtraction, and thin SrTiO3 of this kind has a large Pockels coefficient at cryogenic temperature [C-001]; voltage-dependent MOKE work removes such a term explicitly [C-006]. The absence of contrast at +10 V and the longitudinal change at -10 V favour the authors' reading but do not test the images. No saturation or field-reversal test is shown. This does not show the contrast is non-magnetic. Resolution: the same imaging on a non-magnetic electrode, and Fe images after opposite saturation.

### 3.2 Major

#### I-3: The first-principles gate comparison is weaker than stated (D-05, D-04)

The fitted lines in Fig. 10b have slopes of about -20 fJ/Vm, not the labelled -195 and -205. The sign still agrees with experiment; the magnitude is five times smaller than the paper's estimate, which is itself unestablished. Resolution: recomputed slopes with released data.

#### I-4: Interfacial VCMA is not separated from other mechanisms (D-07)

No measurement separates interfacial charge from other causes. Related thin SrTiO3 films are ferroelectric and piezoelectric at 5 K [C-001] [C-002]; substrate clamping limits uniform strain here, but local polar regions and charge trapping at the SiO2 are untested. Resolution: gate hysteresis scans, a strain measurement, and a spacer control.

#### I-5: The micromagnetic model agrees only qualitatively (E-02)

Simulated coercive fields are about ±90 mT against ±18 mT measured (Fig. 4b,c). The results section claims qualitative agreement; the conclusion says the model reasonably reproduced the magnetometry.

#### I-6: Text and Fig. 5c disagree at positive voltage (F-03)

Fig. 5c shows the polar signal rising from about 3 to 7.5 at +10 V, while the text says it is slightly reduced. A signal odd in voltage is what a linear electro-optic term would give [C-006].

#### I-7: The headline and application statements are broader than the evidence (G-01, G-02)

Gate control of a magnetic response is shown; quantified changes of the domain structure are not (G-01). Low power, scalability and CMOS process compatibility are not measured (G-02).

## 4. Minor and cosmetic points

- DFT points in Fig. 2a are spin-orbit energies without the shape term in the measured Keff; adding it at 3 monolayers moves 0.86 to about -0.04 mJ/m² [C-010] (B-05). The experimental anisotropy does not depend on it.
- "Purely electronic" is assumed; only ionic motion is argued away (D-08).
- The absent anomalous Hall signal is expected for Fe shunted by Ag and does not identify the scattering mechanism (C-02).
- MFM variance peaks near +100 and -250 mT, is computed from RGB pixel values and is from another sample (C-05).
- The ±10 % change of Kint in the simulation is not tied to the paper's ξ or DFT slope (E-01).
- The 40 % longitudinal Kerr loss at -10 V, with none at -5 V, is threshold-like, unlike the transport shift (F-02).
- SRT: a fit of the plotted points gives 0.76-0.77 nm rather than 0.7 (B-02).
- Ks,Fe/SrTiO3 = 0.6-0.8 mJ/m² is really a lower bound (B-04).
- Rp change is within the leakage bound (C-04). MFM gate effect at remanence is not resolved (C-07).
- FMR broadening at 5 K is attributed without a linewidth (B-08). QCM and EDX thickness differ by 25 % (A-03).
- Fig. 4b labels Rxx curves ±10 V; Fig. 3 data are ±7.5 V with apparently the same peaks.
- Sec. 2.2 writes WIP - WOOP = 2Keff; S2 writes Keff = WOOP - WIP, which matches the signs.
- Fig. 11b Rxy unit reads µΩ; magnitude suggests mΩ.
- Au cap in Sec. 2.1 is absent from Methods; refs [24] and [26] are the same paper; [13] year differs from its record; supplementary numbering in the text does not match the PDF.
- Eq. 6 gives zero uncertainty when Keff = 0.

## 6. References

[54] supports the ferroelectric remark and [68] the high cryogenic permittivity of a related film; both also report effects the paper does not consider [C-001] [C-002]. [29] puts practical electronic VCMA near 100 fJ/Vm [C-005]. [45] supports its use [C-009]. For [57], [56], [60], [67] and [66] only abstracts were reached and the specific numbers or orderings could not be checked [C-003] [C-004] [C-007] [C-008] [C-012]. [38] carries a publisher correction about error-bar sizes that does not affect its background use here [C-011].

## 7. Methods

Growth and the two anisotropy methods are sound. The main gaps are: no capacitance measurement of the gate stack, no electro-optic control, no shape term in the DFT comparison, one transport device with unstated sweep order, image analysis on colour values, simulation parameters without a sensitivity study, and no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) C-V of Fe/SrTiO3/SiO2/Si at 6 K; (2) gate-dependent FMR or hard-axis saturation field giving ΔKeff directly; (3) polar Kerr on a non-magnetic electrode and after opposite saturation.
Then: recomputed Fig. 10b and Fig. 2a DFT points; repeated, randomized gate sweeps on a second device; Vg hysteresis and strain tests; simulations at realistic ΔKint; MFM analysis on raw phase.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial, defined Fe/SrTiO3 interface | established |
| B-03: 0.8 nm film close to the SRT | established |
| C-03: gate shifts Hp with polarity | established |
| D-02: ξ of order -100 fJ/Vm | not established |
| D-04: agreement with first principles in sign and magnitude | established in part |
| D-07: electric-field-controlled interfacial anisotropy | established in part |
| F-05: gate-induced out-of-plane domains imaged | not established |
| G-01: demonstrate and quantify domain-structure control | established in part |
| G-02: excellent candidate for low-power CMOS-friendly devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial stack with defined interface | 1 | Supported | none | Medium |
| A-02 | Continuous sub-nm Fe | 1 | Supported | none | Medium |
| A-03 | Thickness calibration | 1 | Partially Supported | Minor | Medium |
| B-01 | Linear Gradmann trend | 1 | Supported | none | High |
| B-02 | SRT thickness | 1 | Partially Supported | Minor | High |
| B-03 | 0.8 nm sample near SRT | 1 | Supported | none | High |
| B-04 | Fe/SrTiO3 surface anisotropy | 2 | Partially Supported | Minor | Medium |
| B-05 | DFT comparison with Keff·t | 2 | Unsupported | Minor | High |
| B-06 | Anisotropy falls on cooling | 1 | Supported | none | Medium |
| B-07 | FMR interface anisotropy | 1 | Supported | none | High |
| B-08 | Cause of low-temperature FMR broadening | 2 | Unsupported | Minor | Medium |
| C-01 | Resistance peaks | 1 | Supported | none | High |
| C-02 | Scattering mechanism from absent AHE | 2 | Unsupported | Minor | Medium |
| C-03 | Gate shifts Hp with polarity | 2 | Supported | none | Medium |
| C-04 | Gate changes peak height | 2 | Partially Supported | Minor | Medium |
| C-05 | MFM variance reproduces Rxx | 2 | Partially Supported | Minor | Medium |
| C-06 | Inhomogeneous magnetic state | 1 | Supported | none | Medium |
| C-07 | MFM gate effect at remanence | 2 | Unsupported | Minor | Medium |
| C-08 | Leakage bound | 1 | Supported | none | Medium |
| D-01 | Assumption η of order one | 2 | Partially Supported | Major | Medium |
| D-02 | Experimental VCMA coefficient | 2 | Unsupported | Critical | Medium |
| D-03 | Competitive with state of the art | 2 | Unsupported | Major | Medium |
| D-04 | Agreement with first principles | 2 | Partially Supported | Major | High |
| D-05 | DFT VCMA coefficient value | 2 | Contradicted | Major | High |
| D-06 | Sign predicted by DFT | 2 | Supported | none | Medium |
| D-07 | Attribution to interfacial anisotropy | 2 | Partially Supported | Major | Medium |
| D-08 | Purely electronic effect | 2 | Partially Supported | Minor | Medium |
| D-09 | Permittivity advantage in operation | 2 | Partially Supported | Minor | Medium |
| D-10 | Ionic migration excluded | 1 | Supported | none | Medium |
| E-01 | Simulated gate dependence | 2 | Partially Supported | Minor | Medium |
| E-02 | Model reproduces experiments | 2 | Partially Supported | Major | High |
| E-03 | Pinning mechanism | 2 | Supported | none | Low |
| F-01 | Negative gate reduces LMOKE loop | 2 | Supported | none | Medium |
| F-02 | MOKE implies enhanced PMA | 2 | Partially Supported | Minor | Medium |
| F-03 | Positive gate reduces PMOKE | 2 | Contradicted | Major | High |
| F-04 | PMOKE contrast rises at -10 V | 2 | Supported | none | Medium |
| F-05 | Gate-induced out-of-plane domains imaged | 2 | Unsupported | Critical | Medium |
| F-06 | Volatile response | 1 | Supported | none | Medium |
| G-01 | Abstract headline | 2 | Partially Supported | Major | Medium |
| G-02 | Material system for devices | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Ulrich, K. Brahim, A. Boelen et al., Engineering high Pockels coefficients in thin-film strontium titanate for cryogenic quantum electro-optic applications, Science 390, 390 (2025); read as arXiv:2502.14349 | full_text | confirmed |
| C-002 | A. Khalil et al., Cryogenic piezoelectric effects in thin film strontium titanate devices, arXiv:2602.17152 (2026) | full_text | confirmed |
| C-003 | S. Peng et al., Large voltage-controlled magnetic anisotropy in the SrTiO3/Fe/Cu structure, Appl. Phys. Lett. 111, 152403 (2017) | abstract | confirmed |
| C-004 | Y. Wei et al., First-principles investigation of the interface magnetic anisotropy of Fe/SrTiO3, J. Phys.: Condens. Matter 31, 075803 (2019) | abstract | confirmed |
| C-005 | T. Nozaki et al., Recent Progress in the Voltage-Controlled Magnetic Anisotropy Effect and the Challenges Faced in Developing Voltage-Torque MRAM, Micromachines 10, 327 (2019) | full_text | confirmed |
| C-006 | M. Miller, R. Nacke, S. Ilse, G. Schütz, E. Goering, Direct determination of the spin-polarization at buried interfaces using voltage dependent MOKE signals, arXiv:2308.06099 | full_text | confirmed |
| C-007 | J. F. Cochran et al., Anisotropies in ultrathin films of iron grown on silver, J. Phys. Colloques 49, C8-1671 (1988) | abstract | confirmed |
| C-008 | Z. Q. Qiu, J. Pearson, S. D. Bader, Asymmetry of the spin reorientation transition in ultrathin Fe films and wedges grown on Ag(100), Phys. Rev. Lett. 70, 1006 (1993) | abstract | confirmed |
| C-009 | B. F. Vermeulen et al., Electronic voltage control of magnetic anisotropy at room temperature in high-κ SrTiO3/Co/Pt trilayer, Phys. Rev. Materials 4, 114415 (2020) | abstract | confirmed |
| C-010 | M. T. Johnson et al., Magnetic anisotropy in metallic multilayers, Rep. Prog. Phys. 59, 1409 (1996) | abstract | confirmed |
| C-011 | Publisher Correction: Electric-field control of ferromagnetism through oxygen ion gating, Nature Communications (2018) | abstract | confirmed |
| C-012 | Y. Miura, M. Tsujikawa, M. Shirai, A first-principles study on magnetocrystalline anisotropy at interfaces of Fe with non-magnetic metals, J. Appl. Phys. 113, 233908 (2013) | abstract | confirmed |

## Appendix C: Limits of this review

Raw data were not available. Plot values were read by eye from 300-500 dpi crops. Several paper references were reached only as abstracts, and most background references were checked for record only. The SiO2 permittivity (3.9) and the normal Hall coefficient used in estimates are textbook values recalled, not verified against a source in this run. No paper figure was compared pixelwise for duplication.
