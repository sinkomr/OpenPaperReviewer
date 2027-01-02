# Review of "Quantum metric quadrupoles in elemental bismuth thin films"

| | |
|---|---|
| Paper | arXiv:2607.25725v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available.

## 1. Summary

The paper argues that third-order transport in centrosymmetric materials is set by quantum metric quadrupoles, and reports a third-harmonic voltage in a polycrystalline bismuth film as experimental support, attributed to surface states. The symmetry argument that a longitudinal third-order current survives polycrystalline averaging holds, and a roughly cubic 3ω voltage is measured from 283 to 333 K. The attribution is not established. The measurement is one narrow Hall bar on a poorly conducting polyimide foil at one frequency, and a standard estimate of resistive self-heating gives a 3ω voltage at least as large as the one observed, with the same sign and temperature dependence. The stated argument for surface dominance (σ3 follows the electron density "precisely") disagrees with the paper's own figures, and the carrier densities used in it are inconsistent with the measured conductivity by a factor of about five.

**In plain language.** The authors see a small distortion of the voltage when they drive current through a thin bismuth film and say it reveals a subtle quantum property of the electrons. Warming of the film by the current itself would produce a distortion of about the same kind and size, and the paper does not test for this. Several of the supporting numbers also do not agree with one another.

## 2. What the paper establishes

- A-04: the stated bulk Dirac and surface Rashba models each give a finite longitudinal quadrupole (checked by direct integration).
- A-05: a longitudinal third-order current does not average to zero over randomly oriented grains; A-07: an isotropic model gives no transverse response.
- A-03: the geometric term scales with τ and the Drude term with τ³.
- B-01, B-02: polycrystalline films with partial (111) texture whose conductivity rises with temperature.
- C-05: a longitudinal 3ω voltage on one device at 283-333 K; C-02, C-04: transverse signals indistinguishable from zero.
- D-07, E-04, E-05: general statements about bismuth and linear bands.

Well done as shown: four-terminal harmonic detection with the transverse channel recorded, a 1ω linearity check, and an optical relaxation-time measurement whose limited frequency range is stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The third harmonic is not shown to be a quantum-metric signal (D-01, E-01)

**Calculation.** A current at ω heats the film at 2ω; because the resistance falls with temperature (β ≈ −2.8×10⁻³ K⁻¹, from Fig. 3c), this produces a 3ω voltage V3ω = ½βV1ωΔT2ω [C-004]. The measured V3ω/V1ω = 2.5×10⁻⁴ needs only a temperature oscillation of 0.18 K. For the strip read from Fig. 3a (about 34 × 1.9 µm) on Kapton, a line-source thermal impedance gives 130-740 µV at 74 µA against 40 µV measured.

Assumptions and sensitivity: Kapton conductivity 0.12-0.4 W/mK and heat capacity 1.55×10⁶ J/m³K (not checked against a source in this review); the signal scales roughly as 1/κ and changes by two between rms and peak current; a finite-length strip under varnish gives 60-680 µV; film and lead conduction lower it somewhat more. Every case tried exceeds the measured value.

The temperature dependence is the one heating gives: V3/V1³ follows β/R ∝ dσ/dT, constant because σ(T) is linear (Fig. 2e); from Fig. 3, R(3)/R(1)³ is constant to about ±1.5% over 283-333 K. Consequently σ3 ∝ σ, which is what is observed. This does not prove the signal is thermal. It means the data shown cannot tell.

The thermal origin would be ruled out if the signal is unchanged on a Si/SiO2 or sapphire substrate and independent of frequency. A thermal signal would drop strongly on the better substrate, vary logarithmically with frequency and have a small out-of-phase part. The authors recorded the out-of-phase voltage but do not report it. The earlier heating estimate in ref [15] is for a Si substrate at 787 Hz [C-001]. With the attribution open, no precision diagnostic (E-01) is demonstrated.

![Third harmonic voltage and coefficient](figures/fig3de_third_harmonic.png)

*What to look at: the low-current points in (d) sit above the cubic curve; (e) is the coefficient whose temperature dependence follows dσ/dT. From Fig. 3(d,e) of Burgos Atencia et al., arXiv:2607.25725v1; cropped.*

#### I-2: Surface dominance is not shown (D-02, D-03)

Fig. 3(f) rises 9% from 283 to 323 K; n in Fig. 2(g) rises 23% (D-03). σ3 instead follows the linear conductivity. A bulk electron density also does not measure surface states. No thickness or surface-treatment study of the 3ω signal is shown. A 3ω thickness series after removing heating would settle it.

### 3.2 Major

#### I-3: Carrier densities and mobilities conflict with the conductivity (B-03)

The paper's two-band formula at zero field gives σ = q(nμ + pν) = 4.1×10³ S/cm at 300 K; Fig. 2(e) shows 776 S/cm (factor 4.9-6.3 over 270-325 K). The 12 T fit was made on a film on Si/SiO2; which film Fig. 2(e) shows is not stated. A same-recipe film on Si/SiO2 in ref [15] has about 710 S/cm [C-001]. Either the numbers or the film identity need correction.

#### I-4: Theory comparison does not test the origin (D-04, D-05, D-06)

The Fig. 3(g) parameters give a Rashba energy of 0.16 meV (k_BT = 26 meV) and n0 = 1.4×10⁹ cm⁻², so the quoted 10⁻⁶ Am/V³ corresponds to about 3×10⁸ cm⁻², a density not measured. The model curve covers zero to above 9×10⁻⁶, so agreement is a matter of choosing the density. A small Drude term inside the model does not exclude heating or disorder terms, and a mobility-independent σ3/σ (data not supplied) is also expected from heating.

#### I-5: The surface conductance depends on one omitted point (B-06)

Through the 20, 40 and 80 nm points the intercept is 1.8 kΩ⁻¹; with the 160 nm point included it is 0.9 kΩ⁻¹. No reason for leaving it off is given.

![Relaxation time and total conductance against thickness](figures/fig2ij_thickness.png)

*What to look at: the 160 nm conductance lies well above the line; the 40 nm τ stands apart. From Fig. 2(i,j) of Burgos Atencia et al., arXiv:2607.25725v1; cropped.*

#### I-6: The novelty statement is contradicted (A-01)

The paper's own ref [30] derives third-order transport from the band-normalized quantum metric quadrupole and says it can be finite in nonmagnetic, centrosymmetric systems [C-008]. The same quantity (Berry-connection polarizability) underlies earlier theory [C-002] and Cd3As2 experiments [C-003].

#### I-7: "Governed by" quantum metric quadrupoles holds only in a regime (A-02)

The τ-linear term is a quantum-metric quadrupole [C-008], but it governs the response only where it exceeds the τ³ Drude and disorder terms. The paper's own statement of this regime (small Dirac gap, p. 3) rests on the supplement.

#### I-8: Broadband and terahertz claims have no data here (C-06, E-02)

Only 37.5 Hz data are shown. Third-harmonic generation at terahertz frequencies in Bi films was reported in [15], where it is attributed to other surface-state nonlinearities [C-001].

## 4. Minor and cosmetic points

- A-06: the contrast with "all zero-field nonlinear transport signatures" is contradicted by the second-order transverse voltages in polycrystalline Bi films of ref [15] [C-001]; the survival argument (A-05) does not depend on it.
- B-04: the transport τ ≈ 11 fs assumes m* = 0.1 me; harmonic averaging of the masses quoted would give about 0.3 fs.
- B-05: τ is not thickness-independent (26.8 ± 3.5 fs at 40 nm against 11.8 ± 1.4 fs at 160 nm).
- B-07: a thickness extrapolation does not show cooperation of bulk and surface states.
- C-01: a linear 1ω curve cannot exclude contact nonlinearity at the 10⁻⁴ level.
- C-03: the 3ω signal leaves the cubic law below about 25 µA.
- E-03: the single-crystal values compared with are not named.
- Fig. 3(c) axis reads Ω; Fig. 3(b) shows it is kΩ.
- Panel citations "Fig. 2(c)" (SEM) and "Fig. 2(b)" (Rashba bands) point to the wrong panels; Fig. 1 caption and panel disagree on σ_x;yyy against σ_y;xxx; the Fig. 3(b) caption writes I_y;x.

## 6. References

[15] supports the use made of it on p. 3, and also bears against the abstract's contrast statement. [29] supports a quantum-metric quadrupole response in part (altermagnets, another symmetry class). [30] supports it for nonmagnetic centrosymmetric systems, and so also counts against the abstract's novelty statement. [44] supports the classification of Bi; its two publisher corrections were not opened. [48]-[50] were not read. [51] was checked as a record only.

## 7. Methods

Harmonic detection is set up in a standard way (four terminals, both channels, shielding), but lacks thermal, frequency, substrate and source-distortion controls. Magnetotransport parameters fail a zero-field consistency check. The thickness analysis omits a point. THz harmonic data are absent. There are no replicate devices; data are on request only.

## 8. What would settle the open questions

The first two would resolve the Critical findings.

1. Repeat the 3ω measurement on the same Hall-bar pattern on Si/SiO2 or sapphire.
2. Sweep frequency and report in- and out-of-phase parts, with two channel widths.
3. Measure 3ω against thickness and surface treatment.
4. Publish the two-band fits with zero-field σ for each film, and state which film each panel shows.
5. Supply the derivations, the Rashba parameters with a 300 K evaluation, and the THz data.
6. Include all thickness points, with replicates.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: third-order transport governed by QMQs | established in part |
| A-04: bulk and surface origins of QMQs | established |
| A-05: persists in polycrystalline films | established |
| C-05: third harmonic up to room temperature | established |
| C-06: broadband | not established |
| D-01: measurements validate the quantum-metric footprint | not established |
| D-02: surface dominated | not established |
| E-01: high-precision diagnostic | not established |
| E-02: efficient up to terahertz | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | quantum metric in centrosymmetric non-magnets "entirely elusive" | 2 | Contradicted | Major | High |
| A-02 | third-order transport governed by QMQs | 2 | Partially Supported | Major | Medium |
| A-03 | τ scaling of the two terms | 1 | Supported | none | High |
| A-04 | bulk non-Abelian and surface Abelian origins | 2 | Supported | none | Medium |
| A-05 | current survives polycrystalline averaging | 2 | Supported | none | High |
| A-06 | contrast with all zero-field nonlinear signatures | 2 | Contradicted | Minor | High |
| A-07 | no third-order transverse response | 1 | Supported | none | High |
| B-01 | grain structure and (111) texture | 1 | Supported | none | Medium |
| B-02 | conductivity increases with temperature | 1 | Supported | none | High |
| B-03 | electron and hole densities from two-band fit | 2 | Contradicted | Major | High |
| B-04 | two consistent relaxation times near 11-12 fs | 1 | Partially Supported | Minor | Medium |
| B-05 | τ independent of thickness | 2 | Contradicted | Minor | High |
| B-06 | surface conductance 1.81 per kilohm | 2 | Unsupported | Major | High |
| B-07 | cooperative bulk and surface roles | 2 | Unsupported | Minor | Medium |
| C-01 | ohmic 1ω rules out Schottky barriers | 1 | Partially Supported | Minor | Medium |
| C-02 | 1ω transverse much smaller than longitudinal | 1 | Supported | none | Medium |
| C-03 | cubic current dependence of the 3ω voltage | 1 | Partially Supported | Minor | High |
| C-04 | transverse 3ω much smaller than longitudinal | 1 | Supported | none | Medium |
| C-05 | third harmonic observed up to room temperature | 1 | Supported | none | High |
| C-06 | broadband third harmonic | 2 | Cannot Evaluate | Major | High |
| D-01 | measurements validate the quantum-metric footprint | 3 | Unsupported | Critical | High |
| D-02 | transport completely dominated by surface states | 3 | Unsupported | Critical | High |
| D-03 | σ3 follows the electron density precisely | 2 | Contradicted | Major | Medium |
| D-04 | model value close to the data and above bulk estimate | 3 | Unsupported | Major | High |
| D-05 | mobility independence implies geometric origin | 3 | Unsupported | Major | Medium |
| D-06 | Drude term four orders below, confirming geometry | 3 | Unsupported | Major | Medium |
| D-07 | Rashba surface states expected on Bi | 1 | Supported | none | Medium |
| E-01 | third-order transport as high-precision diagnostic | 3 | Unsupported | Critical | High |
| E-02 | response efficient up to the terahertz range | 2 | Cannot Evaluate | Major | High |
| E-03 | conductivity comparable to single-crystal transverse values | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | practical advantages of bismuth | 1 | Supported | none | Medium |
| E-05 | QMQs expected in all linearly dispersing materials | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Makushko et al., Nat. Electron. 7, 207 (2024) | full text (preprint) | confirmed |
| C-002 | Liu et al., arXiv:2106.04931 | full text | confirmed |
| C-003 | Zhao et al., arXiv:2312.01263 | full text | confirmed |
| C-004 | Henriques et al., arXiv:2504.21820 | full text | confirmed |
| C-005 | Mishonov et al., arXiv:cond-mat/0109478 | full text | confirmed |
| C-006 | Schindler et al., Nat. Phys. 14, 918 (2018) | full text (preprint) | confirmed |
| C-007 | Fang et al., Phys. Rev. Lett. 133, 106701 (2024) | full text (preprint) | confirmed |
| C-008 | Mandal et al., Phys. Rev. B 110, 195131 (2024) | full text (preprint) | corrected |

## Appendix C: Limits of this review

- Supplementary Material not supplied; no arXiv ancillary files; no published version found.
- Sources C-001, C-006, C-007, C-008 read as preprints only; the two publisher corrections to C-006 were not opened.
- Refs [43], [48], [49], [50], [51] not read (no finding rests on them); publisher and datasheet hosts refused by the network (MDPI, DuPont, NIST). The Kapton thermal values are the reviewer's assumption.
- Values read from figures carry reading uncertainty of a few per cent; Hall-bar dimensions were measured from Fig. 3(a).
- Raw data not available.
