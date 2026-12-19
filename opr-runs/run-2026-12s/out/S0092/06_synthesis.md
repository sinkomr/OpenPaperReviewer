# Review of "Characterisation of Superconducting Qubits up to 2 K"

| | |
|---|---|
| Paper | arXiv:2611.40907, v1 (30 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6). Phase 7 sub-agent: Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes Nb/Al/AlOx/Al/Nb multilayer transmons, computes with the Usadel equations that a 10 nm Al layer on 120 nm Nb has a gap of about 85% of the Nb gap, measures one qubit's T1 and T2* (about 2 µs and 2-3 µs at 50 mK) up to 400-450 mK, and shows punchout maps of its readout resonator to 2 K, with a Bose-Einstein-type fit of the dressed resonance to about 1.2 K and a thermal master-equation simulation that reproduces the form. An Al device degrades by 500 mK. The measurements and the calculated gap hold as stated, and the 2 K punchout map does show a power-dependent shift of the size expected from the qubit. One interpretation does not hold and one is not shown. The paper attributes the temperature dependence of the dressed resonance to the third-order Jaynes-Cummings term, although that term is about 1 kHz per photon, the paper's own variant without it still gives the effect, and a solution of the paper's model shows the detuning comes from thermal population of the transmon levels. It also attributes the T1 decrease to quasiparticles, in one hedged sentence, although a thermal-bath term alone fits it and the cited equations are not a T1 model (a minor point: no conclusion rests on it). The most important caveat is that no gap, T_c or qubit population of the fabricated devices is measured above 50 mK.

**In plain language.** The authors built qubits from niobium-based Josephson junctions, which should tolerate higher temperatures than aluminium ones. The qubits themselves were only tested as qubits up to about 0.45 kelvin, where their lifetimes drop to about 1 microsecond; above that, only the response of the attached resonator was recorded, up to 2 kelvin. That response is a real, size-appropriate sign that the qubit is still coupled to the resonator, but it does not show the qubit is usable at those temperatures, since at 2 K it would be nearly half excited. The paper's explanations for the temperature trends, based on quasiparticles and on a higher-order term in the model, are not supported by its own numbers.

## 2. What the paper establishes

- **The calculation and its inputs (B-01, B-03, A-02).** For 120 nm Nb and the stated Al parameters, the Usadel gap of a 10 nm Al layer is ≈ 1175 ± 15 µeV, 84-85% of the Nb gap; an independent thin-film (Cooper-limit) estimate gives 85.5% and 92.2% for 10 nm and 5 nm. The parameter values match the sources I opened. The stack is nominal and the gap of the fabricated devices is not measured. Unverified: the Nb coherence length (Ref. [32], C-009) and the Nb T_c and conductivity (Ref. [31], C-013) were not checked against their sources.
- **Qubit characterisation at 50 mK (C-01, C-02, C-03).** Transitions at 8.755, 8.690 and 8.625 GHz give α = −130 MHz and are mutually consistent; the 1.8 MHz punchout shift follows from g = 73.3 MHz and Δ = 2.98 GHz (it is the state-averaged pull, not the 0.08 MHz state-dependent shift); T1 ≈ 2 µs and T2* ≈ 2-3 µs, with five-run ranges.
- **Temperature dependence of coherence (D-01, D-02).** T1 falls from 1.94 to 1.04 µs and T2* from 2.13 to 0.35 µs between 50 and 400-450 mK, with repeat-based error bars. The T1 curve is reproduced by the model of Ref. [5] with one free parameter.
- **The resonator response to 2 K (E-01, E-02, E-03, E-04, E-06, E-08, H-01).** The punchout maps show a power-dependent resonance shift of ≈ 2 MHz at 2 K (Fig. 5), and the dressed resonance's detuning and inverse Q follow one thermally activated curve to ≈ 1.2 K that is 9-40 times larger than the 0 dBm reference's. A transmon at these parameters accounts for the size of the shift (thermal qubit population times ≈ 0.16 MHz, ≈ 66-100 kHz at 1.2 K against 79 kHz measured).
- **The simulation (F-02, F-03).** The paper's master-equation simulation is reproducible from Table 3 and reproduces the form of the data and the detuning to ≈ 20%.
- **Al reference (G-01).** One Al device shows no dispersive feature at 500 mK in the same cryostat.
- **Honest scope statements (H-04).** At 2 K n_res ≈ 6.7 and a two-level qubit would be ≈ 45% excited; the paper says only that thermal occupation is "substantial".

Methods done well: repeat-based error bars on the coherence data, a reported convergence check for the simulation, a complete parameter table (Table 3), a reference device in the same cryostat, and a stated limit on what the bilayer calculation represents.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The detuning mechanism is assigned to the third-order Jaynes-Cummings term (F-01)

The paper says the dependence "can be understood through the third-order occupation-dependent term in the Jaynes-Cummings Hamiltonian" (pp. 4, 15), together with the occupation factors of the Lindblad operators; the second half holds (F-02), the first does not. The term, derived for a two-level qubit [C-002], is ζ = −g^4/Δ^3 = −1.09 kHz here, about 9 kHz at 1.3 K against 79 ± 2 kHz measured. The paper's own variant without the term "still produces changes" (p. 17), and in my solution of the paper's Table 3 model the detuning is −0.3 kHz at 1.2 K with the transmon's thermal occupation held at its 50 mK value (full Hamiltonian, resonator occupation active) and −96 kHz with the resonator's held instead. The detuning is the thermal population of the transmon levels (state-dependent resonator frequencies 5.77170, 5.77154, 5.77135 GHz for levels 0, 1, 2) times a transmon-specific shift of ≈ 0.08 MHz (g² E_C/(Δ(Δ − E_C)) [C-006]), not g²/Δ. What would resolve it: the paper's variant (2) results plotted against the full model.

## 4. Minor and cosmetic points

- B-02: the 92% figure is for 5 nm Al under 120 nm Nb, while the device's 5 nm layer is under a 50 nm counterelectrode (a Cooper-limit estimate gives ≈ 83%); the paper says the bilayer "rather than ... the complete junction stack" is modelled.
- C-04: "subsequent fabrication iterations have achieved improved coherence times" has no evidence.
- C-05, H-02, H-03, H-05: the title, novelty and promise statements are wider than the quantitative data (qubit properties to 450 mK, dressed-resonance fits to ≈ 1.2 K, one device). The abstract states the actual ranges.
- D-03: the T1 decrease is said to "appear" quasiparticle-dominated, governed by Eqs. (1)-(2) of Ref. [38]; those equations are a quasiparticle density and a charge-parity switching rate, not a T1 model [C-003]; Ref. [5] finds quasiparticle effects in Nb trilayer qubits only above ≈ 1.1 K [C-001]; a one-parameter thermal-bath curve fits the nine points (χ² = 1.7, 8 dof, my digitisation); an Arrhenius term needs ≈ 65 µeV, which is not excluded because in Ref. [38] the activation energy is the gap difference between the electrodes, but the paper reports no parameter. Unsupported but Minor: the hedge is the paper's, and neither the abstract nor Sec. 7 uses the attribution (defence pass, 07_verification.md).
- D-04: the black "Anferov et al." T2* curve lies ≈ 3σ above the data at 200-400 mK; Table 3's parameters with the model of Ref. [5] give T_φ 5-8 times longer than measured; the Bose-Einstein curve is empirical and its parameters are not given.
- E-07, E-09: f_fit cannot be told apart between 5.8 and 9.3 GHz (R² 0.994 against 0.992 on my digitisation); a qubit population is Fermi-Dirac, not bosonic; correlation between detuning and inverse Q does not single out the Kramers-Kronig interpretation.
- F-04: the simulated Δ(1/Q_L) is ≈ 2.4 times the measured one, and the ratio to the detuning is 4.4 against 2.1; not mentioned in the text.
- F-05, F-06: the results of both model variants are not shown (variant (1) is ambiguous); the 4-8 photon figure has no stated calibration, and the simulation drive is 0.01 photons.
- G-02: the Al and Nb devices differ in resonator frequency (7.29 against 5.77 GHz), qubit frequency (4.215 against 8.755 GHz), laboratory and likely resonator material; the 500 mK panel of Fig. 7 has a different window and colour scale.
- Cosmetic: Ref. [13] as printed (author, volume 164, pages 179-204, 2011) does not match the record the DOI points to (Wikus and Niinikoski, vol. 158, pp. 901-921, 2010); the equation numbers cited for Ref. [51] do not match the arXiv version I read; the Fig. 5 colour scales differ between panels.

## 5. Concerns raised at intake

Not applicable: this is a standard review, and the intake question was not asked because the run was automated.

## 6. References

- [5] (C-001): supports the T1 model and the prior-art statement; its quasiparticle statement is the basis of D-03.
- [46] (C-002): the equation is quoted correctly; it holds for a two-level qubit and is small here (I-1).
- [38] (C-003): supports in part; its equations are a quasiparticle density and a parity-switching rate, not a T1 model.
- [22], [23] (C-004, C-005): support the prior-art statements.
- [51] (C-006): the transmon dispersive-shift formulas used here; the cited equation numbers do not match the arXiv version.
- [28], [25] (C-007, C-008): the Table 1 numbers match; [28] fits a finite interface barrier where the paper assumes a clean one.
- [32] (C-009): could not be accessed; the Nb ξ input is unverified.
- [13] (C-010): the printed reference does not match the record behind its DOI (cosmetic). [12] and [13] were not opened, so A-03 rests on a standard result.
- Sources the review did not open: [1]-[4], [6]-[12], [14]-[21], [24], [26], [27], [29]-[31], [33]-[37], [39]-[45], [47]-[50], [52]-[62]; their records match (Crossref), except [13]; [11], [30], [48] and [60] have no identifier in the paper and their records were not checked. [61] carries a correction notice, not relied on.

## 7. Methods

Sound: reading-based error bars from five repeats; a standard circle fit; a transparent calculation whose number I reproduced to within 1% by a simple estimate; a reproducible simulation with a stated convergence check; a reference device in the same cryostat. Gaps: the interface parameter and the actual stack gap are not tested or measured; there is no photon-number or sample-temperature calibration; the 2 K analysis is visual; the reference resonance is at 60 dB higher power; the paper's ablations are not shown; the reference Al device differs in several ways; one device, no repeat; no data or code statement. Details in `05_methods.md`.

## 8. What would settle the open questions

1. The fit parameters of the T1 and T2* curves (gap, quasiparticle density, T1,0, χ, κ) and T1(T) to 1-1.5 K (D-03). Smallest set for D-03.
2. The paper's variant (2) of the simulation, and the model against the data on common axes, plus the ablation that holds the transmon occupation fixed (I-1, F-01). Smallest set for I-1.
3. Circle-fit results of the dressed resonance at 1.4-2 K with uncertainties, and a run with the qubit detuned (Qubit 1 is tunable) or a resonator-only chip (E-01).
4. A measured T_c or tunnelling gap of the stack, R_B and a scan over it, and a calculation for the 50 nm M2 side (B-01, B-02).
5. A photon-number calibration (F-06) and a measurement of the qubit state or sample temperature above 400 mK.
6. An Al-junction qubit with the same resonator material and layout, in the same cooldown (G-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Usadel gap of 85% for 10 nm Al | established (as a calculation, with an assumed interface) |
| C-03: T1 = 1.5-2.5 µs, T2* = 2.0-3.0 µs at 50 mK | established |
| D-01: coherence times tracked to 400 mK | established |
| E-01: identifiable dispersive signature up to 2 K | established |
| E-08: Bose-Einstein-like dependence of detuning and inverse Q | established (over 50 mK to ≈ 1.2 K) |
| F-03: consistent with a driven open-system circuit-QED model | established (form and detuning; the loss is over-predicted) |
| G-01: Al reference degrades by 500 mK | established (one device) |
| H-01: persistence of a coupled microwave response | established (one device) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | nominal junction stack | 1 | Supported | none | Medium |
| A-02 | Al gap and pair-breaking frequency | 1 | Supported | none | High |
| A-03 | cooling power scales as T² | 1 | Supported | none | Medium |
| A-04 | Anferov [22]: 62 µs, 160 mK | 1 | Supported | none | High |
| A-05 | Anferov [5], [23] prior art | 1 | Supported | none | High |
| B-01 | Usadel gap 85% (10 nm Al) | 2 | Supported | none | Medium |
| B-02 | 92% and 85%, "strong proximitisation" | 2 | Partially Supported | Minor | Medium |
| B-03 | gap much larger than bare Al | 1 | Supported | none | Medium |
| C-01 | punchout shift 1.8 MHz | 1 | Supported | none | High |
| C-02 | anharmonicity −130 MHz | 1 | Supported | none | Medium |
| C-03 | T1, T2* at 50 mK | 1 | Supported | none | Medium |
| C-04 | later iterations improved coherence | 1 | Unsupported | Minor | High |
| C-05 | central novelty up to 2 K | 2 | Partially Supported | Minor | Medium |
| D-01 | coherence tracked to 400 mK | 1 | Supported | none | Medium |
| D-02 | T1 fits the model of [5] | 1 | Supported | none | Medium |
| D-03 | T1 decrease is quasiparticle-dominated | 2 | Unsupported | Minor | Medium |
| D-04 | data and fitted models agree | 1 | Partially Supported | Minor | Medium |
| E-01 | identifiable signature to 2 K | 2 | Supported | none | Medium |
| E-02 | separation at 50 mK, 1 K, 1.6 K | 1 | Supported | none | Medium |
| E-03 | decoupled changes 10x smaller | 1 | Supported | none | Medium |
| E-04 | qubit interaction dominates the dressed response | 2 | Supported | none | Medium |
| E-05 | Q drop from Al bondwires | 1 | Supported | none | Medium |
| E-06 | BE fit R² = 0.991, f_fit = 9.3 GHz | 1 | Supported | none | Medium |
| E-07 | follows a bosonic mode | 2 | Partially Supported | Minor | Medium |
| E-08 | BE-like detuning and inverse Q | 1 | Supported | none | Medium |
| E-09 | common causal response (Kramers-Kronig) | 2 | Partially Supported | Minor | Medium |
| F-01 | third-order term explains it | 2 | Contradicted | Major | High |
| F-02 | Lindblad occupations carry the dependence | 1 | Supported | none | Medium |
| F-03 | consistent with a circuit-QED model | 2 | Supported | none | Medium |
| F-04 | simulation reproduces the dominant response | 2 | Partially Supported | Minor | Medium |
| F-05 | both variants still give changes | 1 | Unsupported | Minor | Medium |
| F-06 | 4-8 photons at −60 dBm | 1 | Unsupported | Minor | Medium |
| G-01 | Al reference degrades by 500 mK | 1 | Supported | none | Medium |
| G-02 | consistent with the larger Nb gap | 2 | Partially Supported | Minor | Medium |
| H-01 | persistence of a coupled response | 2 | Supported | none | Medium |
| H-02 | title: qubits up to 2 K | 1 | Partially Supported | Minor | High |
| H-03 | promising for scalable architectures | 2 | Partially Supported | Minor | Medium |
| H-04 | thermal occupation substantial at 2 K | 1 | Supported | none | High |
| H-05 | quantitative foundation | 1 | Partially Supported | Minor | Medium |

Counts: 24 Supported, 10 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Anferov et al., PRX Quantum 5, 030347 (2024) [5] | full_text | confirmed |
| C-002 | Boissonneault et al., Phys. Rev. A 79, 013819 (2009) [46] | full_text | confirmed |
| C-003 | Connolly et al., Phys. Rev. Lett. 132, 217001 (2024) [38] | full_text | confirmed |
| C-004 | Anferov et al., Phys. Rev. Applied 21, 024047 (2024) [22] | full_text | confirmed |
| C-005 | Anferov et al., PRX Quantum 6, 020336 (2025) [23] | full_text | confirmed |
| C-006 | Blais et al., Rev. Mod. Phys. 93, 025005 (2021) [51] | full_text | confirmed |
| C-007 | Brammertz et al., J. Appl. Phys. 90, 355 (2001) [28] (arXiv version) | full_text | confirmed |
| C-008 | Zhao et al., Supercond. Sci. Technol. 31, 015007 (2018) [25] (arXiv version) | full_text | confirmed |
| C-009 | Kushnir et al., J. Appl. Phys. 106, 113917 (2009) [32] | metadata | unverified |
| C-010 | Wikus and Niinikoski, J. Low Temp. Phys. 158, 901 (2010) (record behind [13]) | metadata | unverified |
| C-011 | Wheatley, Vilches and Abel, Physics Physique Fizika 4, 1 (1968) [12] | metadata | unverified |
| C-012 | Zhao et al., J. Low Temp. Phys. 93, 641 (1993) [24] | metadata | unverified |
| C-013 | Zhao, Withington and Thomas, Supercond. Sci. Technol. 36, 105010 (2023) [31] | metadata | unverified |
| C-014 | Lindblad, Commun. Math. Phys. 48, 119 (1976) [47] | metadata | unverified |
| C-015 | Vaaranta et al., Phys. Rev. A 111, 053717 (2025) [49] | metadata | unverified |
| C-016 | Cattaneo et al., New J. Phys. 21, 113045 (2019) [50] | metadata | unverified |
| C-017 | Breuer and Petruccione, The Theory of Open Quantum Systems (2002) [48] | none | unverified |

## Appendix C: Limits of this review

- Ref. [32] (source of the Nb coherence length) could not be accessed; Refs. [12] and [13] (cooling-power scaling), [24] and [26]-[27], [29]-[31] and the Lindblad references [47]-[50] were not opened.
- Refs. [28] and [25] were read in their arXiv versions; I did not confirm that the text equals the journal versions.
- Values read from figures carry reading uncertainties of ≈ 0.03 × 10^-5 (Fig. 6) and ≈ 0.05 µs (Fig. 4); the digitised series are mine.
- The simulation I ran reproduces the paper's model from Table 3 (truncation 8 × 12 for the full model, 6 × 10 for the ablations); variant (2) of the paper (second-order Hamiltonian) was not run.
- The raw data and the simulation script of the paper are not available.
- Whether the five runs of Table 2 and of Fig. 4 are the same is not stated.
