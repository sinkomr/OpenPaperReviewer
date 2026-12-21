# Review of "Interfacial Orbital Rashba Edelstein Effect Identified in CoO/Cu/Pt Trilayers"

| | |
|---|---|
| Paper | arXiv:2610.34292, version v1 (25 October 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-20) |
| Review | standard; started 2026-12-20, finished 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angular-dependent transverse magnetoresistance of epitaxial CoO(5 nm)/Cu(t)/Pt(2 nm) stacks for eight Cu thicknesses at 200 K and 11 T. It claims that the signal changes sign with Cu thickness, that this separates a spin contribution from the Pt and an orbital contribution from the Cu, and that the orbital current comes solely from an orbital Rashba-Edelstein effect at the CoO/Cu interface, caused by Cu-O bonds there; it adds that the capped stack is reproducible and stable at ambient conditions and needs no spin-orbit coupling. The observations hold: the raw scans show the sign change clearly, and the 6 nm trilayer reproduces, in sign, shape and size, the signal earlier found in naturally oxidised CoO/Cu*, so a naturally oxidised Cu surface is not needed for that signal. The attribution does not hold as written. The CoO/Cu interface is reached by elimination, with no stack that isolates it, no measurement of bonding, and an analysis of the thickness dependence that the paper's own numbers do not bear out. The most important single reason is that every sample showing the signal contains the same four candidates (CoO/Cu interface, Cu volume, Cu/Pt interface, Pt), and only the oxidised surface is removed by experiment.

**In plain language.** The authors stack a magnetic oxide, copper and a thin platinum cap, and watch how the electrical resistance changes as a strong magnetic field is turned. With enough copper the signal flips sign and looks just like one they had seen before in copper left to oxidise in air, which shows that the air-formed oxide was not the cause. They conclude that the cause is the contact between copper and the oxide underneath, through chemical bonds between copper and oxygen. That is a reasonable candidate, and an earlier study by another group points the same way, but this paper does not test it directly: no sample has the contact removed or changed, and no measurement looks at the bonds.

## 2. What the paper establishes

- **The observation (B-01, B-07, B-08, B-09; headline B-01).** Raw transverse scans for all eight thicknesses, in both sweep directions, show a gradual evolution in which the sinusoidal part passes through zero near 3 nm and the hysteretic part changes sense once Cu is inserted. Showing every raw scan is what makes this checkable.
- **Two contributions (D-01, D-11; headline D-11).** The sign change requires two contributions of opposite sign. The Cu-free end member reproduces the published spin Hall magnetoresistance of CoO/Pt (B-04, B-05), and the thick-Cu end members reproduce the CoO/Cu* signal that Ref. [21] assigns to orbital magnetoresistance.
- **The match with CoO/Cu* (B-10, B-11).** Read against the preprint of Ref. [21], the hysteretic amplitude is 0.257% here against 0.25% there, and the ratio of sinusoidal to hysteretic amplitude read from the raw scan in Fig. 2(d) is 2.3 ± 0.25 against 2.2 ± 0.2, at the same temperature and field (the amplitudes plotted in Fig. 3 give 2.8). Together with the EELS profile, this shows that the signal does not require a naturally oxidised Cu surface. This is the paper's most solid new result.
- **A clean Néel-vector signal at 3 nm Cu (C-02).** At 200 K and 11 T the non-hysteretic part cancels at 3 nm, leaving a square-wave signal that switches with the Néel vector.
- **Structure (A-01, A-02, A-05, A-06, A-08).** For the samples examined, XRR shows smooth layers, the Cu is epitaxial and relaxed on CoO (−15% against an expected −14.2%), and the 1.3 nm dislocation spacing equals the 1.28 nm expected from the lattice constants. No oxide layer is resolved in the Cu or at Cu/Pt in the lamella examined.
- **Measurement practice (B-03).** Current reversal with settling delay and averaging is standard and fully described.
- **Arithmetic (C-03, C-04).** The current-division numbers follow from the stated model inputs.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The source and mechanism are inferred by elimination, without a control stack or a bonding-sensitive measurement (D-06, D-08, D-09, D-10, E-02)

The paper concludes that the orbital current arises "solely" from an orbital Rashba-Edelstein effect at the CoO/Cu interface, "due to the presence of the Cu–O bonds" (abstract; p. 10). The experiments remove one candidate: the naturally oxidised Cu surface, by capping (A-04, A-08). Every sample that shows the signal still contains the CoO/Cu interface, the Cu volume, the Cu/Pt interface and the Pt. The Cu volume is set aside by citation (D-05); the cited experiment (C-003) is a null result for 3 nm of unoxidised Cu on Pt in a garnet stack, and the cited calculation (C-002) treats an oxygen monolayer on a free Cu(111) surface, not a CoO/Cu interface. The Cu/Pt interface and a possible orbital Hall current from the Pt (C-008) are not discussed; the paper's own 25 nm sample, where the model leaves 0.7% of the current in Pt and the signal is still 73% of the 6 nm value, weighs against both, as does the equal signal of the Pt-free CoO/Cu* stack of Ref. [21], but nothing weighs against the Cu itself or a thickness-dependent efficiency. On bonding there is no measurement at all: the only chemical data are EELS composition profiles at about 1.3 nm resolution, presented to show that no significant oxidation is seen (A-07), and the conclusion that the "experimental results point to" Cu-O bonds (D-10) has nothing behind it. "Large orbital currents" and "efficient sources" (E-02) are not quantified; the paper reports a magnetoresistance ratio.

The attribution is plausible. An independent study (C-004, the paper's Ref. [36]) reached the same location from torque measurements on SiN-capped Cu/CoO/Co with control stacks that removed the Cu and the CoO in turn. The present paper cites that work only in passing and contains no equivalent control. What is established is narrower: natural surface oxidation is not the origin of the signal, and the CoO/Cu interface is a candidate consistent with the data.

What would resolve it: the same measurement on CoO/Cu capped in situ by an insulator without spin-orbit coupling, on CoO/thin spacer/Cu/Pt, and on Cu/Pt on a non-magnetic oxide; and fine-structure spectroscopy (Cu L2,3, O K) across the interface.

#### I-2: The separation of spin and orbital contributions is qualitative, and the amplitudes do not follow the current division it relies on (C-06, C-07, D-02)

The abstract says the thickness series disentangles spin and orbital contributions (D-02). No decomposition is made: there is no model relating amplitude to current share, no fit, and no value for either contribution at any thickness. The one quantitative link offered is that the signal grows as more current flows in the Cu and saturates at 6 nm because nearly all of it does (C-06, C-07). The paper's own numbers do not bear this out. Its model puts 82%, 89% and 94% of the current in the Cu at 3, 4 and 6 nm. Fig. 3 gives, at 4 nm, 39% of the 6 nm hysteretic amplitude (0.99 against 2.57 × 10⁻³) and 4% of the sinusoidal one (0.29 against 7.12 × 10⁻³). Partial cancellation by the Pt contribution cannot explain the shortfall: with all the current in the Pt (0 nm) the two amplitudes are 0.00 and +0.12 × 10⁻³. "Saturation" rests on two points, 6 and 25 nm, that differ by about 26%. The one sample inside the step, 5 nm, appears in Fig. S1 and not in Fig. 3. The longitudinal resistances that would give the real current division were measured and are not reported, and the extraction of the amplitudes is not described.

Two outside comparisons sharpen this. In the uncapped CoO/Cu* series of Ref. [21] (C-001) the amplitude is flat from 3.7 to 5.5 nm (at 150 K); here it rises 2.6-fold from 4 to 6 nm, so the Pt-capped 3-4 nm samples give about a third of the Cu* value at similar nominal thickness. And for an interfacial orbital magnetoresistance, the cited Py/Cu* work (C-010) describes a ratio that stays constant and then falls with thickness; here it rises steeply and then falls by only about a quarter between 6 and 25 nm while the model's sheet conductance grows 8.6-fold.

A related, lesser point (D-04, Minor): "the measured signal is dominated by the OMR" holds only for the hysteretic part. The larger part of the signal at 6 nm is the sinusoidal one, which the paper itself calls "the component unrelated to the Néel vector orientation" (p. 8; also p. 6) and which Ref. [21] describes as likely "an artifact due to MR contributions from the Cu layer" that grows with field (C-001). The paper has one field and no reference sample without CoO, the two standard ways of deciding this (C-006).

What is established: two regimes of opposite sign, Pt-like without Cu and CoO/Cu*-like for 6 nm Cu and more. What would resolve the rest: measured sheet resistances for all trilayers, the 5 nm point and more thicknesses, the field dependence of both components, and a Cu/Pt reference on bare MgO.

#### I-3: Device-level statements in the abstract are not tested (E-01, E-03)

The abstract states that the trilayer "enables reproducible and stable orbital-current generation at ambient conditions" (E-01). Each thickness is one sample; no repeat device, growth or scan is reported; nothing is measured over time or after storage; and all transport is at 200 K and 11 T. It also states that the platform "does not require relativistic spin–orbit coupling" (E-03), while every sample contains a Pt layer; the paper itself says only that the Pt "could be substituted" (p. 10). What is established is that the signal is obtained without relying on natural oxidation, and that its sign, its persistence at 25 nm and its equality with the Pt-free CoO/Cu* signal make it unlikely that the Pt produces it.

What would resolve it: repeat devices and growths, a re-measurement after weeks in air, a scan near room temperature, and a stack capped by a material without strong spin-orbit coupling.

## 4. Minor and cosmetic points

- B-02: the abstract reports changes in the longitudinal component; no longitudinal data are shown.
- A-03: comparability of all samples rests on XRR for two and STEM for one; the 1-3 nm Cu layers are not characterized.
- A-04: roughness does not by itself confirm passivation; the Cu signal (5-6 at.%) at 17.5 nm outside the Pt peak and the oxygen at 17.5-20 nm in Fig. S2(b) are unexplained; Fig. 1(c) labels the Pt region −10%, between relaxed Pt and Cu.
- A-07: the EELS result is for one unidentified lamella at about 1.3 nm resolution.
- C-03: the current shares are model values with a mixed parameter set (ℓPt from a fit that used a different bulk resistivity; room-temperature bulk values for a 200 K measurement) and no uncertainty; with the measured Pt resistivity they are 78% and 92%.
- C-05: the shares are called lower estimates, but the measured Pt resistivity is below the model value.
- D-03, E-06: the novelty statements do not mention that Ref. [36] reported an orbital torque from a capped, unoxidised Cu/CoO interface.
- D-04: "dominated by the OMR" holds for the hysteretic part only; the paper itself says that the sinusoidal part is unrelated to the Néel vector (pp. 6, 8), and its abstract and Conclusion do not rest on that part (see I-2).
- D-05, D-07: Refs. [17] and [22] support weaker statements than those attached to them; Ref. [22] is for oxygen on a free Cu(111) surface.
- E-04: replacing the Pt cap is proposed, not tested.
- B-08, B-09, C-01: Fig. 3 lacks the 5 nm sample; the growth of the hysteretic amplitude holds for the normalised quantity, while the raw resistance change falls with thickness; R̄xx is not defined.
- Cosmetic: the last panel of Fig. S1 is labelled "d)" and a stray "f)" appears; "Cupper" in Fig. S2; "colossal" on p. 10; SI-2 is headed "Additional SMR measurements"; Refs. [25], [26], [31], [38] lack article numbers.
- No data-availability statement.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

All 38 references with an identifier have matching bibliographic records. Eleven were examined more closely.

- [21] (C-001; arXiv preprint read, not the journal version): supports the comparison with CoO/Cu* and the statement about the sinusoidal background; it does not support counting the sinusoidal part as orbital magnetoresistance, and its thickness series is flat where the present one is steep. Supports in part.
- [22] (C-002): theory for an oxygen monolayer on Cu(111); not a CoO/Cu interface. Supports in part.
- [17] (C-003): a null result for 3 nm of unoxidised Cu on Pt; not a general statement about pure Cu. Supports in part.
- [36] (C-004): cited for something it does not examine (a Cu/Pt interface); its main result, an orbital torque from a SiN-capped Cu/CoO interface with controls, corroborates the paper's attribution and predates it. Supports in part.
- [29] (C-005): supports the CoO/Pt reference. Its Crossref record lists a correction that could not be read.
- [39] (C-007): the 10 nm Pt mean free path is one member of a fitted parameter set the paper does not otherwise use. Supports in part.
- [16] (C-010), [30] (C-006), [12] (C-008), [33] (C-009, abstract only): support their use as background; [16] and [30] supply the benchmarks used in this review for thickness dependence and for a reference without the antiferromagnet.
- [38] (C-011): the publisher's site could not be reached; only the abstract was read (through OpenAlex), and it does not give the 39 nm the paper cites. Unverified. No verdict depends on it.

## 7. Methods

- Sample series and structure: sound for the samples shown; only two of eight have XRR and one has microscopy.
- Angular scans: a standard, well-described measurement with raw data for every sample; one field, one temperature, no sample without CoO.
- Amplitude extraction and normalisation: not described; R̄xx not given; 5 nm sample missing from Fig. 3.
- Current division: correct arithmetic on an unvalidated model; the measured trilayer resistances are not reported. A low-confidence reading of Figs. 3 and S1 suggests the film resistance drops about five-fold between 4 and 6 nm against 1.9-fold in the model; this is flagged for checking and not used for any verdict.
- Controls: end members serve as references for two contributions; no stack isolates the CoO/Cu interface.
- EELS: adequate for "no oxide layer resolved at about 1.3 nm"; not a probe of bonding.
- Replication and stability: one sample per thickness; error bars are reading noise.
- Availability: raw scans are shown as figures; no numerical data or resistance values.

## 8. What would settle the open questions

There are no Critical findings. In order of how much each would decide:

1. Control stacks measured the same way: CoO/Cu capped in situ by an insulator without spin-orbit coupling; CoO/thin non-oxide spacer/Cu/Pt; Cu/Pt on a non-magnetic oxide (I-1, I-3).
2. Measured sheet resistances at 200 K for every trilayer and the CoO/Pt reference, the 5 nm point and further thicknesses between 4 and 25 nm, with Fig. 3 replotted against measured Cu current share and compared with an explicit interfacial and volume model (I-2).
3. Field dependence of both signal components across the spin-flop field, and the same scan on Cu(6)/Pt(2) on MgO without CoO (I-2).
4. Fine-structure spectroscopy (Cu L2,3, O K) at atomic resolution across the CoO/Cu interface, on an identified sample (I-1).
5. Repeat devices and growths, re-measurement after storage in air, and a scan near room temperature (I-3).
6. A description of the amplitude extraction and a data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: transverse ADMR changes systematically with Cu thickness, with a sign inversion | established |
| D-11: both orbital and spin Hall MR contribute | established |
| D-02: the thickness series disentangles spin and orbital contributions | established in part |
| D-08: large orbital currents originate from the interfacial OREE due to Cu-O bonds at CoO/Cu | established in part |
| D-09: the orbital angular momentum is generated solely by the OREE at the CoO/Cu interface | established in part |
| E-01: reproducible and stable orbital-current generation at ambient conditions | established in part |
| E-02: Cu-oxide interfaces identified as efficient sources; mechanism clarified | established in part |
| E-03: a platform that needs no spin-orbit coupling or orbital-spin interconversion | established in part |

For each claim established in part, the part that stands is stated in its scrutiny block; in short, natural surface oxidation is excluded as the origin of the signal, and the rest is inferred.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stack and thickness series | 1 | Supported | none | High |
| A-02 | Roughness below 0.4 nm from XRR | 1 | Supported | none | Medium |
| A-03 | All samples comparable in interface quality | 1 | Partially Supported | Minor | Medium |
| A-04 | Pt cap passivates the Cu | 2 | Partially Supported | Minor | Medium |
| A-05 | Epitaxial CoO on MgO and Cu on CoO | 1 | Supported | none | High |
| A-06 | Misfit dislocations every 1.3 nm | 1 | Supported | none | High |
| A-07 | No significant oxidation at CoO/Cu | 2 | Partially Supported | Minor | High |
| A-08 | No CuO layer at Cu/Pt | 1 | Supported | none | Medium |
| B-01 | Transverse signal changes, with sign inversion | 1 | Supported | none | High |
| B-02 | Longitudinal signal changes | 1 | Unsupported | Minor | High |
| B-03 | Current reversal removes thermal contributions | 1 | Supported | none | High |
| B-04 | 11 T exceeds the spin-flop field | 1 | Supported | none | High |
| B-05 | CoO/Pt shows the known hysteretic component | 1 | Supported | none | High |
| B-06 | Sinusoidal background not tied to the Néel vector [21] | 1 | Supported | none | High |
| B-07 | Maximum at 0 nm, flat at 3 nm, minimum at 6 nm | 1 | Supported | none | High |
| B-08 | Sinusoidal amplitude falls, vanishes, grows negative | 1 | Supported | none | Medium |
| B-09 | Hysteretic component reverses and grows | 1 | Supported | none | Medium |
| B-10 | Trilayer signal matches CoO/Cu* of Ref. [21] | 2 | Supported | none | Medium |
| B-11 | Comparable absolute change; slightly lower Rxx | 1 | Supported | none | Medium |
| C-01 | Both amplitudes increase up to 6 nm | 1 | Supported | none | Medium |
| C-02 | Sinusoidal component tuned to zero at 2-3 nm | 2 | Supported | none | Medium |
| C-03 | Current shares of 82% and 94% in Cu | 2 | Partially Supported | Minor | Medium |
| C-04 | Measured resistivities within about 20% of model | 1 | Supported | none | High |
| C-05 | The Cu shares are lower estimates | 1 | Unsupported | Minor | Medium |
| C-06 | Saturation shows current is in Cu; supports estimates | 2 | Unsupported | Major | Medium |
| C-07 | Trend agrees with the current-share hypothesis | 2 | Partially Supported | Major | Medium |
| D-01 | Two superposed contributions | 1 | Supported | none | High |
| D-02 | Spin and orbital contributions disentangled | 2 | Partially Supported | Major | Medium |
| D-03 | Shown without intended oxidation, unlike previous work | 2 | Partially Supported | Minor | Medium |
| D-04 | Measured signal dominated by the OMR | 2 | Partially Supported | Minor | Medium |
| D-05 | No large orbital current in pure Cu, only with oxygen | 2 | Partially Supported | Minor | Medium |
| D-06 | O-Cu bonds suffice for a large orbital current via OREE | 2 | Unsupported | Major | Medium |
| D-07 | In line with theory for oxygen at CoO/Cu | 2 | Partially Supported | Minor | High |
| D-08 | Orbital currents from interfacial OREE due to Cu-O bonds | 2 | Partially Supported | Major | Medium |
| D-09 | Solely the OREE at the CoO/Cu interface | 2 | Partially Supported | Major | Medium |
| D-10 | Results point to Cu-O chemical bonds | 2 | Unsupported | Major | High |
| D-11 | Both orbital and spin Hall MR contribute | 2 | Supported | none | Medium |
| E-01 | Reproducible and stable at ambient conditions | 2 | Partially Supported | Major | High |
| E-02 | Efficient sources identified; mechanism clarified | 2 | Partially Supported | Major | Medium |
| E-03 | Platform without spin-orbit coupling | 2 | Partially Supported | Major | Medium |
| E-04 | Pt cap could be replaced by any inexpensive material | 2 | Partially Supported | Minor | Medium |
| E-05 | Ref. [21] demonstrated direct orbital coupling | 1 | Supported | none | Medium |
| E-06 | Role of the CoO/Cu interface is an open question | 1 | Partially Supported | Minor | Medium |

Counts: 21 Supported, 17 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severities: 0 Critical, 10 Major, 12 Minor.

## Appendix B: Sources

| Citation id | Source | Access | Status | Read at | Used for |
|---|---|---|---|---|---|
| C-001 | C. Schmitt et al., Orbital magnetoresistance in the antiferromagnet CoO driven by dynamic orbital angular momentum, Science 393, 76 (2026); read as arXiv:2603.06425v1 (doi:10.1126/science.adw1808) | full_text | confirmed | https://arxiv.org/abs/2603.06425v1 (arXiv preprint) | A-08, B-04, B-06, B-10, B-11, C-02, C-06, C-07, D-02, D-03, D-04, D-08, D-11, E-01, E-03, E-05, E-06; checklist; methods |
| C-002 | D. Go et al., Orbital Rashba effect in a surface-oxidized Cu film, Phys. Rev. B 103, L121113 (2021) (doi:10.1103/PhysRevB.103.L121113) | full_text | confirmed | https://arxiv.org/abs/2011.08601 (arXiv version) | D-05, D-06, D-07, D-08 |
| C-003 | S. Ding et al., Harnessing Orbital-to-Spin Conversion of Interfacial Orbital Currents for Efficient Spin-Orbit Torques, Phys. Rev. Lett. 125, 177201 (2020) (doi:10.1103/PhysRevLett.125.177201) | full_text | confirmed | https://arxiv.org/abs/2006.03649 (arXiv version) | D-05, D-08, D-09; checklist; methods |
| C-004 | S. Ding et al., Generation, transmission, and conversion of orbital torque by an antiferromagnetic insulator, Nat. Commun. 16, 9239 (2025) (doi:10.1038/s41467-025-64273-6) | full_text | confirmed | https://www.nature.com/articles/s41467-025-64273-6 | A-07, A-08, D-03, D-06, D-08, D-09, D-10, E-02, E-03, E-04, E-06; checklist; methods |
| C-005 | L. Baldrati et al., Efficient spin torques in antiferromagnetic CoO/Pt quantified by comparing field- and current-induced switching, Phys. Rev. Lett. 125, 077201 (2020) (doi:10.1103/PhysRevLett.125.077201) | full_text | confirmed | https://arxiv.org/abs/2003.05923 (arXiv version) | B-01, B-04, B-05, B-06, D-11 |
| C-006 | L. Baldrati et al., Full angular dependence of the spin Hall and ordinary magnetoresistance in epitaxial antiferromagnetic NiO(001)/Pt thin films, Phys. Rev. B 98, 024422 (2018) (doi:10.1103/PhysRevB.98.024422) | full_text | confirmed | https://arxiv.org/abs/1709.00910 (arXiv version) | D-02, D-04; checklist; methods |
| C-007 | S. Dushenko et al., Tunable inverse spin Hall effect in nanometer-thick platinum films by ionic gating, Nat. Commun. 9, 3118 (2018) (doi:10.1038/s41467-018-05611-9) | full_text | confirmed | https://www.nature.com/articles/s41467-018-05611-9 | C-03; methods |
| C-008 | T. Tanaka et al., Intrinsic spin Hall effect and orbital Hall effect in 4d and 5d transition metals, Phys. Rev. B 77, 165117 (2008) (doi:10.1103/PhysRevB.77.165117) | full_text | confirmed | https://arxiv.org/abs/0711.1263 (arXiv version) | D-06, D-08 |
| C-009 | M. Grzybowski et al., Antiferromagnetic hysteresis above the spin-flop field, Phys. Rev. B 107, L060403 (2023) (doi:10.1103/PhysRevB.107.L060403) | abstract | confirmed | https://arxiv.org/abs/2109.00093 (arXiv version) | B-05 |
| C-010 | S. Ding et al., Observation of the Orbital Rashba-Edelstein Magnetoresistance, Phys. Rev. Lett. 128, 067201 (2022) (doi:10.1103/PhysRevLett.128.067201) | full_text | confirmed | https://arxiv.org/abs/2105.04495 (arXiv version) | C-06, C-07; checklist; methods |
| C-011 | D. Gall, Electron mean free path in elemental metals, J. Appl. Phys. 119, 085101 (2016) (doi:10.1063/1.4942216) | abstract | unverified | https://api.openalex.org/works/https://doi.org/10.1063/1.4942216 (abstract only; it does not give the value cited) | C-03 |

Every source is also used in `04_references/` and in this synthesis. Supporting quotations and what each source reports are in `04_references/`; the quotation recorded for each source is in `citations.json`.

## Appendix C: Limits of this review

- Ref. [21], the paper's key comparison, was read as its arXiv preprint (v1), which has a different title and author list from the published record; the journal version and its supplementary material could not be opened. Statements here about Ref. [21] are statements about the preprint.
- The publisher sites of the American Physical Society, the American Institute of Physics and Science refused connections. Refs. [12], [16], [17], [22], [29], [30] were read as arXiv versions; Ref. [33] only as an abstract; Ref. [38] only as an abstract that does not contain the value cited from it (unverified).
- The correction listed on the Crossref record of Ref. [29] was not read.
- Ref. [37] (handbook) has no identifier and was not checked; Refs. [34] and [35] were checked as records only.
- Values were read from figures, with the uncertainties stated; no numerical data are available. The amplitude extraction behind Fig. 3 is not described, so comparisons between Fig. 3 and the raw scans assume the procedure illustrated in the preprint of Ref. [21].
- Lattice constants used for the misfit and dislocation checks (Cu 0.3615 nm, Pt 0.3924 nm) are standard values recalled, not looked up in this run; the MgO and CoO values appear in the preprint of Ref. [21].
- The estimate of the ordinary magnetoresistance of Cu under D-04 is an order-of-magnitude calculation from a free-electron mobility; it is not a measurement.
- No person has checked this review.
