# Review of "Neutron Spectroscopy Transformed: Deuterated ZIF-8 and Machine-Learned Potentials Catch Nitrogen Threading Its Gates"

| | |
|---|---|
| Paper | arXiv:2611.32739, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper doses nitrogen into deuterated ZIF-8, finds a new INS band near 270 cm−1 that grows with loading, and uses machine-learned potentials to assign it to linkers around four-ring windows held turned by threaded N2. The measurement of the band and of the framework band shifts stands, and the simulations give a concrete, testable assignment. The stronger statements do not: that the band intensity counts threaded molecules, that four potentials reproduce the spectrum band for band, and the account of capture kinetics. The main reason is that the count rests on one potential's intensity calibration and on a link between turning and threading seen only in simulation, with no independent measurement of window occupancy. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** Neutrons show a new vibration appearing as a porous material soaks up nitrogen. Computer simulations suggest it comes from molecules wedged in small windows of the material. The new vibration is real; using it to count the wedged molecules is not yet shown.

## 2. What the paper establishes

- Six nitrogen doses with apparent loadings from the pressure drop (A-01), stated as upper bounds.
- Three framework bands stiffen and one softens with loading (A-02).
- A new component near 270 cm−1 grows to about half the intensity of its region (A-03, A-04), checked with bootstrap, window and starting-value tests.
- Mode character and an exact split of calculated shifts, with a negligible guest dynamic term (C-01, C-02, C-03).
- In the simulations: turned linkers move the 250 cm−1 flex to about 270 cm−1 in four potentials (D-04); below 55 N2 turned rings hold a molecule in the window (E-01); two unbiased threading events at 200 K (E-05) and a metastable threaded minimum (E-06, E-07).
- Deuteration separates the calculated turned-linker intensity from the Zn–N band (D-09).
- Loaded-cell spectra are computed within hours on one GPU (B-03): about an hour for relaxation and force constants, 3.7–6.4 h including MD (S2.2). Counting time per measured state is not given.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The band is not yet a calibrated count of threading (D-05, D-06, D-07)

The calibration share = 0.091 + 0.408 f comes from uMOF-MH only, with 7 cells containing turned linkers; 20 cells without any spread over shares of about 0.06–0.14, highest at the lowest loadings (Fig. S5). The inverted fractions (0.13 at dose 3, 0.60 at dose 6) carry about ±0.1 and the SI calls them illustrative (S4.3); the main text gives them without either, and the abstract says the intensity "directly counts" threading. The simulations cannot test them, since how many rings turn in a simulated cell depends on how it was packed (S5.4). Spectra were recorded at 15 K after each dose, not during uptake. An independent occupancy measurement on the same states would resolve it.

#### I-2: Turning and threading are linked only in simulation, and separate at 55 N2 (E-02, F-02)

The simulated link is strong below 55 N2 (S5.1, S5.2) and two unbiased events turn their rings (S6.4, S6.5). Turned rings in the relaxed cells otherwise arise where packing placed a molecule into a closed window with the framework frozen (S5.4); gradual dosing to 55 N2 turned none (S5.3). At 55 N2 six rings are turned but only 4–5 windows are occupied (Fig. S9b), and this is the only simulated loading that matches the all-turned state inferred at 700 mbar. The spectrum responds to linker angle, so the experiment does not separate turning from threading.

#### I-3: The account of capture kinetics is not established (E-09, E-10, E-11)

Using the band's growth to settle whether threading is favoured presumes the band counts threading. The reviewer's estimate with an assumed attempt rate of 10^12 s−1 and the 200 K barriers of 131–164 meV gives escape times of about 0.4–50 ms at 77 K, so "stays turned" is not shown (assumption-dependent; barriers at 77 K are unknown). Window capture involves at most 6 of about 50 molecules per cell, so it does not explain slower uptake without a kinetic model.

#### I-4: Agreement of the four potentials is narrower than stated (B-01, B-05)

In the loaded state the measured doublet near 558/576 cm−1 is one broad peak in three models and lies near 575/600 cm−1 in the fourth (Fig. 2d); the measured 270 component is dominant while all models keep it weaker than the 250 band. There is no per-band score, the sampling is Γ point only, and the guest region agrees poorly.

#### I-5: Explanation of the shifts (C-06)

Table S4 gives the right sign for most bands and potentials, but not the size. Calculated shifts are as low as 3.0 against 10.3 cm−1 measured, and two potentials give almost no 283 softening.

#### I-6: Scope of the advance (F-01, F-05)

DFT simulation of INS for N2-loaded hydrogenous ZIF-8 already exists [C-002]. The "molecule-by-molecule account of gas uptake" concerns at most six window sites per cell, and the counts use Gaussian fits and an inverted linear calibration.

## 4. Minor and cosmetic points

- C-04: the framework term carries the sign of each measured shift, but guest contact is as large or larger for some bands, and sets the sign of UMA-D4rev's 283 cm−1 band (Table S4).
- E-08: the 77 K extrapolation favours threading at 52 N2 (−40 meV) but not resolvably at 50 N2 (+12 meV; S6.6).
- E-12: exponential dose 4 gained more turned fraction (0.18) than non-exponential dose 5 (0.07); the statement holds only as an average over doses 5 and 6.
- C-05: UMA-D4rev's Zn–N also lengthens in the compared cells; UMA-r2 SCAN+D3 shifts the wrong way at 43 N2 too.
- D-02: some cells outside Fig. S4 have rings in the 23–29° gap.
- D-03: six-ring opening is asserted without data.
- D-08: only one hydrogenous data set is shown.
- E-03: in UMA-D4rev, rings after deletion (28.7°, 29.9°) remain above the 28.6° threshold.
- F-03: the four-ring site is verified only for the high-pressure phase; [20] read as abstract.
- F-04: structural and some spectral effects of N2 were reported before.
- Not a verdict: the abstract does not say the unbiased threading was at 200 K; "eight stages" (abstract) and "six steps" (text) agree only on counting the empty and 700 mbar states.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[14] and [10] support their use. [23] and [27] support in part. [20], [24] and [25] could be read only as abstracts, which do not settle the statements attached to them, including the measured hydrogenous data re-plotted in Fig. S7a. No retraction or correction was reported for any reference; [11] is cited as 2026 and registered as 2025.

## 7. Methods

Fitting tests, disclosed scaling, deletion controls and convergence checks on the umbrella sampling are sound. Gaps: a single dose series without established gauge and volume uncertainties; Γ-point spectra without a numerical score; cell construction that decides which rings turn; no sampling at 77 K for thermodynamics; calculations not publicly deposited.

## 8. What would settle the open questions

1. Diffraction on the same dosed states giving four-ring occupancy and linker angle against the 270 cm−1 share (smallest set for I-1 and I-2).
2. The band and uptake against time after one dose, and a desorption cycle (I-3).
3. The S4.3 calibration repeated with all four potentials and independently built cells, including turned but empty rings.
4. Enhanced sampling at 77 K with molecule exchange.
5. A per-band table of measured and calculated positions and intensities.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: On loading, a previously unobserved band appears at 270 cm−1 and grows gradually through t… | established |
| B-01: all four reproduce the framework spectrum band for band from 200 to 900 cm−1 , empty and l… | established in part |
| B-03: We show that rapid frontier MLIPs remove this bottleneck on both counts, keeping pace with… | established |
| C-06: the simulations explain how each framework band responds to its guests… | established in part |
| D-06: its intensity directly counts the threading over the slow, macroscopic timescale of gas up… | established in part |
| D-09: Deuterating the linkers of ZIF-8 pries apart bands that overlap in the hydrogenous framewo… | established |
| E-02: The simulations trace it to single N2 molecules threaded end-on through four-ring windows,… | established in part |
| E-05: unbiased dynamics catch molecules threading into the windows on their own… | established |
| E-06: the threaded state is a free-energy minimum guarded by barriers of 0.13–0.16 eV on both si… | established |
| E-07: Crowding therefore favours threading… | established |
| F-01: We report a step change in what inelastic neutron scattering (INS) can reveal, by combinin… | established in part |
| F-02: This is the first vibrational signature of the threaded state… | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nitrogen was dosed in six steps into fully deuterated ZIF-8 at 77 K, a… | 1 | Supported | none | High |
| A-02 | Three linker bands, near 250, 550 and 566 cm−1 , stiffen as the guests… | 1 | Supported | none | High |
| A-03 | On loading, a previously unobserved band appears at 270 cm−1 and grows… | 2 | Supported | none | High |
| A-04 | a new band grows at about 270 cm−1 , in the valley between them, until… | 1 | Supported | none | High |
| A-05 | the pressure decays exponentially for the first four doses but not for… | 1 | Supported | none | Medium |
| B-01 | all four reproduce the framework spectrum band for band from 200 to 90… | 2 | Partially Supported | Major | High |
| B-02 | For the empty framework they match the experiment as well as DFT latti… | 1 | Supported | none | Medium |
| B-03 | We show that rapid frontier MLIPs remove this bottleneck on both count… | 2 | Supported | none | Medium |
| B-04 | Agreement is weaker for the broad nitrogen signal at low energy… | 1 | Supported | none | High |
| B-05 | The agreement is itself a stringent validation of frontier MLIPs: beca… | 2 | Partially Supported | Major | Medium |
| C-01 | the stiffening bands are out-of-plane flexes of the linker faces that … | 1 | Supported | none | High |
| C-02 | we split every shift exactly into three parts by changing one ingredie… | 1 | Supported | none | High |
| C-03 | Guest motion barely matters, and the nitrogen pressing on the pore-fac… | 2 | Supported | none | High |
| C-04 | it is the framework itself that decides the direction of each shift… | 2 | Partially Supported | Minor | High |
| C-05 | where the cell expands on loading, the Zn–N bonds lengthen and the 283… | 2 | Partially Supported | Minor | Medium |
| C-06 | the simulations explain how each framework band responds to its guests… | 2 | Partially Supported | Major | High |
| D-01 | the linkers hardly respond to nitrogen up to 30 N2 per cell, where the… | 2 | Supported | none | High |
| D-02 | the four linkers around a four-membered Zn4 window (a four-ring) turn … | 2 | Partially Supported | Minor | High |
| D-03 | the same swing opens the neighbouring six-ring gates… | 2 | Unsupported | Minor | High |
| D-04 | On turned linkers, the 250 cm−1 out-of-plane flex moves up to about 27… | 2 | Supported | none | High |
| D-05 | The intensity of the band is therefore a direct measure of how many ri… | 2 | Partially Supported | Major | High |
| D-06 | its intensity directly counts the threading over the slow, macroscopic… | 3 | Partially Supported | Major | High |
| D-07 | about an eighth of the linkers have turned by the third dose, and more… | 3 | Partially Supported | Major | High |
| D-08 | in a fully turned framework the two bands collapse into one, exactly a… | 2 | Partially Supported | Minor | Medium |
| D-09 | Deuterating the linkers of ZIF-8 pries apart bands that overlap in the… | 2 | Supported | none | Medium |
| E-01 | every turned ring held a molecule in its window at every check (395 of… | 2 | Supported | none | High |
| E-02 | The simulations trace it to single N2 molecules threaded end-on throug… | 3 | Partially Supported | Major | High |
| E-03 | Delete the molecule and the ring snaps back, in all three potentials t… | 2 | Partially Supported | Minor | High |
| E-04 | At 77 K a threaded window is held at 2.7–3.0 Å in free diameter at its… | 1 | Supported | none | High |
| E-05 | unbiased dynamics catch molecules threading into the windows on their … | 2 | Supported | none | Medium |
| E-06 | the threaded state is a free-energy minimum guarded by barriers of 0.1… | 2 | Supported | none | Medium |
| E-07 | Crowding therefore favours threading… | 2 | Supported | none | Medium |
| E-08 | cooling weakens the entropy penalty: extrapolated to 77 K, the balance… | 2 | Partially Supported | Minor | High |
| E-09 | the experiment settles the question: the 270 cm−1 band grows with load… | 2 | Unsupported | Major | High |
| E-10 | Each ring waits for its own threading event and, once threaded, stays … | 3 | Unsupported | Major | Medium |
| E-11 | the slow, window-by-window capture explains why the uptake itself slow… | 3 | Unsupported | Major | High |
| E-12 | why the uptake turns non-exponential in the very doses in which the ba… | 2 | Partially Supported | Minor | High |
| E-13 | The core molecules are the most mobile but stay in their cage; only wa… | 1 | Supported | none | Medium |
| F-01 | We report a step change in what inelastic neutron scattering (INS) can… | 3 | Partially Supported | Major | Medium |
| F-02 | This is the first vibrational signature of the threaded state… | 3 | Partially Supported | Major | Medium |
| F-03 | This is the site located by in situ diffraction at 77 K[20] and by cry… | 2 | Partially Supported | Minor | Medium |
| F-04 | What a molecule in such a window does to the framework, and how it sho… | 2 | Partially Supported | Minor | Medium |
| F-05 | Fast MLIPs and a deuterated sample have turned a neutron spectrum into… | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hobday et al., Understanding the adsorption process in ZIF-8 using high pressure crystallo | full_text | confirmed |
| C-002 | Casco et al., Gate-opening effect in ZIF-8: the first experimental proof using inelastic n | full_text | confirmed |
| C-003 | Armstrong et al., Collective phonon mixing and eigenvector transport under isotope substit | abstract | confirmed |
| C-004 | Jaffrelot Inizan et al., uMOF: A Universal Database, Benchmark, and Machine Learning Inter | full_text | confirmed |
| C-005 | Mor et al., Fine-Tuning of Gate Opening in Hybrid Zeolitic Imidazolate Framework-8: Inelas | abstract | confirmed |
| C-006 | Tian et al., Role of crystal size on swing-effect and adsorption induced structure transit | abstract | confirmed |
| C-007 | Titov et al., Quantum tunneling rotor as a sensitive atomistic probe of guests in a metal- | abstract | confirmed |
| C-008 | Kraß, Huang and Moosavi, MOFSimBench: evaluating universal machine learning interatomic po | abstract | confirmed |
| C-009 | Bahadur et al., Competitive Host-Guest and Guest-Guest Interaction Dependent Flexibility o | abstract | confirmed |

## Appendix C: Limits of this review

- [20], [24], [25], [26] read as abstracts only (publishers refused or repositories blocked); [14] and [11] read as preprints; [27] as a proof copy; [23] read through a sub-agent in Phase 4, its quotation and pressures then checked in the full-text XML.
- The raw INS data, structures and force constants were not analysed; values from figures were read by eye.
- Movie S1 was not used as evidence. No exhaustive priority search was made.
- Phase 7 (a separate context) checked the Major findings against the paper's text, SI and Figs. 1, 2, S5 and S9b.
- The escape-time estimate rests on an assumed attempt rate and on 200 K barriers.
