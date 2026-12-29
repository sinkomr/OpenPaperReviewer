# Review of "Dark Exciton Dynamics in Rutile TiO2"

| | |
|---|---|
| Paper | arXiv:2612.24594 v3 |
| Notices on the paper | none found (arXiv listing checked) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary figures S1-S8 and Table S1 were not available.

## 1. Summary

The paper reports optical-pump THz-probe spectra of a rutile TiO2 crystal in which, at 3 K, a resonance near 0.55 THz grows over hundreds of picoseconds as the Drude response falls (B-01). It reads this as dark excitons forming from free carriers and models the populations with rate equations. The spectra and kinetics are clearly shown. The interpretation is less secure than stated: the line sits at 2.3 meV while the paper's own quoted 1s-2p gap is about 3 meV (B-02, B-03); the control for ionisation by the 4 kV/cm probe is in a supplement not supplied (B-08); so the unbound and equilibrium-deficit results rest partly on a control not shown (F-01 to F-03). The most important open point is the identity and energetics of the resonance, since the Rydberg energy and the reading of the fractions as exciton fractions depend on it.

**In plain language.** Light creates loose electrons and holes in the crystal, and over a fraction of a billionth of a second many of them appear to pair up. A far-infrared pulse detects both kinds. The pairing signal is real and well displayed, but its energy does not quite match earlier measurements, and some checks that would rule out other explanations were not available.

## 2. What the paper establishes

- The photoconductivity changes from free-carrier-like to a mixture with a resonance near 0.55 THz (B-01), and the resonance fades on warming, becoming unresolvable above about 26 K (E-03, B-05).
- Free-carrier density decays in two stages (D-01); the maximum bound-state density grows roughly linearly with fluence (D-03).
- On the paper's own map (Fig. 4e) the measured fractions lie below the equilibrium values at every temperature, and band masses from two opened sources give a similar curve; this stands subject to I-1 and I-2.
- Kinetic claims about the exciton population (groups D and E) are judged as statements about the fitted resonance population; their reading as excitons rests on I-1.
- Within the rate model, the fitted formation coefficient falls with fluence while the others stay roughly constant, and collisions dominate dissociation early (D-06, D-08). A dissociation term that survives at 3 K is far above the thermal rate expected at the lattice temperature (E-02).
- Near-edge pumping gives a large excitation depth, and the stated density agrees with a photon-budget estimate (C-01).
- At room temperature the carriers should be mostly unbound (F-04). The forbidden character of the 1s state and a roughly 4 meV literature binding energy are supported (A-01, A-03).
- Reporting N/mu instead of assuming a mass is a sound choice, and the bound plus free total is consistent with particle conservation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Identity and energetics of the 0.55 THz line (A-05, B-02, B-03, B-04, B-06, F-05)

0.55 THz is 2.27 meV. The paper states that the 1s-2p gap is about 3 meV (p. 3-4), which is 0.73 THz, and later calls the peak consistent with absorption spectroscopy (p. 6). Line positions quoted in Ref. 25 (3.031 and 3.034 eV, rounded to 1 meV) [C-001] and a 4 meV 1s with 1 meV 2p [C-003] give the same 3 meV; which absorption line is which has been debated [C-002]. The primary absorption papers (Refs. 20, 21) could not be opened. With an isotropic hydrogen model the line gives Ry = 3.03 meV, against about 4 meV in earlier work. A shallow impurity state filled by photocarriers would show similar growth, warming behaviour and screening; the crystal's dopant content and static spectrum are not given. This is an untested hypothesis, not a finding that the assignment is wrong. The line is plausibly the exciton, and the statements stand in the form "a weakly bound internal transition, consistent with 1s-2p". Resolving it: polarisation or magnetic-field dependence of the line, a second crystal of known purity, and static THz spectra at 3 K. It would be falsified as an exciton line if its strength tracked impurity content.

The conclusion that formation, dissociation and trapping govern the bound-exciton population (F-05) rests on the same identification; its rate model follows the trends but misses the exciton maxima by about 10-15%.

#### I-2: The probe-field control and what rests on it (B-08, F-01, F-02, F-03)

The paper gives a peak value of about 4 kV/cm for the transmitted probe field (p. 4). Inside the excited layer that is about 2.2 kV/cm, or about 0.7 kV/cm if the figure is in fact the incident field. A hydrogenic barrier-suppression estimate is 1.9 kV/cm for permittivity 111 [C-003] and 0.8 kV/cm for permittivity 50, so the probe may be near or above the ionisation threshold. THz field ionisation of excitons is a known mechanism, shown theoretically for 2D materials [C-009]. The paper says the effect is slight (Fig. S4), which could not be checked; the visible resonance argues against complete ionisation.

The free-carrier signal at 500 ps (about 40% of pairs) is therefore established only under these probe conditions (F-01), and so is the shortfall of the exciton fraction from equilibrium (F-02) and what is inferred from it (F-03). The equilibrium side is in better shape: with reduced masses of 0.6-0.7 from band masses [C-001, C-003] the Saha value is about 0.4 at 26 K against a measured 0.1, in line with the paper's map. Much heavier masses (about 3) would close the gap near 26 K but not at 3 K, so the masses and binding energy used should be stated. Carriers hotter than the lattice would also be a departure from equilibrium, but not the formation-dissociation one; no carrier temperature is measured. A field series down to low field would settle the main point.

#### I-3: Mott density is not substantiated (C-02)

No criterion, value or screening temperature is given for the line in Fig. 4e (about 7-8e18 cm^-3). Linear scaling puts the highest fluence near 3.9e17 cm^-3. Static-screening estimates at 3 K that allow for degeneracy give 3e16 (permittivity 50) to 1e18 (permittivity 111), and the criterion n^(1/3) a = 0.25 gives 1.6e17 to 1.7e18. The resonance is seen at every fluence, but in Si it survives above the Mott density [C-006]. These estimates do not show that the experiments are above the transition; they show that "well below" needs its inputs.

## 4. Minor and cosmetic points

- A-02: the 2 cm^-1 value could not be checked.
- E-01: a refit of the four values read from Fig. 4b gives 3.4 meV (2.6-4.3) with a constant prefactor but 1.6 meV (0.9-2.5) with the T^(3/2) prefactor that three-dimensional detailed balance implies (textbook relation), so the match with Ry depends on the fit form. Thermal dissociation remains well supported by the size of the rate and the loss of the resonance.
- B-07, B-11, B-12, D-09, E-05: rest only on missing supplementary figures. D-10: the fitted exciton-trapping constant is not reported.
- C-03, C-04: densities at 6.2 and 9.4 uJ/cm^2 (5.0 and 5.4e16) are nearly equal though the fluences differ by 1.5; confirm fluences. Proportionality holds to about 20%.
- D-02: at 0.5 ns the free density reads as 27-35% of initial, not 40%.
- D-04: superlinear growth is expected only well below full conversion.
- D-05: model misses the peaks; say which parameters were shared.
- D-07: screening explanation is untested.
- E-04: scatter exceeds the error bars; "confirms" is too strong, and this fit too depends on the prefactor.
- B-09: excess pump energy is 50-70 meV rather than about 100 meV.
- Text on p. 7 cites Fig. 3c where Fig. 2c is meant.
- Ref. 16 is cited for a Mott transition at low density but reports a very high one in anatase [C-005].

## 6. References

Ref. 25 [C-001] and Ref. 19 [C-007] support their use. Refs. 16 [C-005] and 29 [C-006] support it in part. Refs. 20, 21 and 23, which carry the absorption-spectroscopy comparison, could not be read [C-008, C-010, C-011]. No record mismatch or nonexistent reference was found among identified entries; refs. 2 and 12 carry errata that no claim depends on [C-012, C-013; records only].

## 7. Methods

The complex THz spectra and two-component fits are sound and clearly shown, and the mass-normalised densities avoid an uncertain parameter. Gaps: supplement and fit parameters absent; probe-field and static controls not visible; rate fit sharing unclear; Arrhenius and Saha inputs unstated; fluence consistency between figures.

## 8. What would settle the open questions

1. Probe-field series at 3 K (I-2).
2. Static THz spectrum, second crystal with known impurity content, and polarisation or magnetic-field dependence (I-1).
3. State the Mott criterion and inputs (I-3) and the Saha inputs, and estimate the carrier temperature (I-2).
4. Denser k_d(T) data with a detailed-balance fit (E-01).
5. Post the supplement and confirm fluences.

Items 1 and 2 form the smallest set that would settle the two most consequential issues.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: direct resolution of dark-exciton dynamics | established in part |
| B-01: Drude to Lorentz evolution | established |
| B-02: assignment to 1s-2p | established in part |
| B-04: Rydberg energy 3.1 meV | established in part |
| B-06: spectral weight tracks conversion | established in part |
| F-01: unbound fraction at 3 K | established in part |
| F-02: fractions below equilibrium | established in part |
| F-03: nonequilibrium kinetics governs partitioning | established in part |
| F-05: competing processes set the population | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 1s exciton optically dark | 1 | Supported | none | Medium |
| A-02 | Absorption coefficient 2 cm^-1 | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Binding energy about 4 meV | 1 | Supported | none | Medium |
| A-04 | No prior direct access | 2 | Supported | none | Low |
| A-05 | Direct resolution of dark-exciton dynamics | 2 | Partially Supported | Major | Medium |
| B-01 | Drude to Lorentz evolution | 2 | Supported | none | High |
| B-02 | Assignment to 1s-2p | 2 | Partially Supported | Major | Medium |
| B-03 | Agreement with absorption spectra | 2 | Partially Supported | Major | Medium |
| B-04 | Rydberg energy 3.1 meV | 2 | Partially Supported | Major | Medium |
| B-05 | Resonance lost on warming | 1 | Supported | none | Medium |
| B-06 | Spectral weight tracks conversion | 2 | Partially Supported | Major | Medium |
| B-07 | 4.83 eV pumping and Mott behaviour | 2 | Cannot Evaluate | Minor | High |
| B-08 | Probe effect small | 2 | Cannot Evaluate | Major | Medium |
| B-09 | Pump excess energy | 1 | Partially Supported | Cosmetic | Medium |
| B-10 | Low scattering at 10 ps | 1 | Supported | none | Medium |
| B-11 | Scattering rate versus temperature | 1 | Cannot Evaluate | Minor | High |
| B-12 | Early hot-carrier scattering | 1 | Cannot Evaluate | Minor | High |
| C-01 | Near-edge pumping lowers density | 1 | Supported | none | High |
| C-02 | Well below Mott transition | 2 | Unsupported | Major | Medium |
| C-03 | Fluence and density | 1 | Partially Supported | Minor | Medium |
| C-04 | Density proportional to fluence | 1 | Partially Supported | Minor | High |
| D-01 | Biphasic free-carrier decay | 1 | Supported | none | High |
| D-02 | Exciton maximum at 0.5 ns | 1 | Partially Supported | Cosmetic | Medium |
| D-03 | Exciton maximum linear in fluence | 2 | Supported | none | High |
| D-04 | Superlinear expectation | 1 | Partially Supported | Minor | High |
| D-05 | Model reproduces all traces | 2 | Partially Supported | Minor | High |
| D-06 | Fluence dependence of rate coefficients | 2 | Supported | none | Medium |
| D-07 | Screening suppresses formation | 2 | Unsupported | Minor | Medium |
| D-08 | Collisions dominate early | 1 | Supported | none | Medium |
| D-09 | Trapping seen by transient absorption | 2 | Cannot Evaluate | Minor | High |
| D-10 | Exciton trapping negligible | 1 | Cannot Evaluate | Minor | High |
| E-01 | Arrhenius energy of k_d | 2 | Partially Supported | Minor | Medium |
| E-02 | Non-thermal dissociation at low T | 2 | Supported | none | Medium |
| E-03 | Resonance unresolvable above 26 K | 1 | Supported | none | High |
| E-04 | Thermal quenching fit | 2 | Partially Supported | Minor | Medium |
| E-05 | k_f independent of temperature | 1 | Cannot Evaluate | Minor | High |
| F-01 | Unbound carriers at 3 K | 2 | Partially Supported | Major | Medium |
| F-02 | Fractions below equilibrium | 2 | Partially Supported | Major | Medium |
| F-03 | Nonequilibrium kinetics governs partitioning | 2 | Partially Supported | Major | Medium |
| F-04 | Unbound at room temperature | 1 | Supported | none | High |
| F-05 | Population set by competing processes | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kang and Hybertsen 2010 | full_text | confirmed |
| C-002 | Chiodo et al. 2010 | full_text | confirmed |
| C-003 | Vänskä et al. 2015 | full_text | confirmed |
| C-004 | Kaindl et al. 2008 | full_text | corrected |
| C-005 | Baldini et al. 2020 | full_text | confirmed |
| C-006 | Suzuki and Shimano 2012 | full_text | confirmed |
| C-007 | Dai and Giustino 2024 | full_text | confirmed |
| C-008 | Pascual et al. 1977 | metadata | unverified |
| C-009 | Kamban and Pedersen 2021 | full_text | confirmed |
| C-010 | Pascual et al. 1978 | metadata | unverified |
| C-011 | Camassel et al. 1979 | metadata | unverified |
| C-012 | Erratum to ref. 2 (2006) | metadata | unverified |
| C-013 | Erratum for ref. 12 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- Figs. S1-S8, Table S1 and the supplementary methods were not available (not in the PDF, no arXiv ancillary files, no published version).
- Refs. 20, 21 and 23 were not read: publisher refused automated fetches, one repository copy was blocked by the network policy, no arXiv copy.
- All opened outside sources were read as arXiv versions.
- Values read from figures carry reading uncertainty; refits use four points read from Fig. 4b.
- The estimates for the Bohr radius, ionisation field, Mott density and Saha fraction assume an isotropic hydrogenic exciton.
- The three-dimensional detailed-balance relation used for E-01 and E-02 is a textbook result, not checked against an opened source.
- The novelty statement (A-04) rests on a single search.
