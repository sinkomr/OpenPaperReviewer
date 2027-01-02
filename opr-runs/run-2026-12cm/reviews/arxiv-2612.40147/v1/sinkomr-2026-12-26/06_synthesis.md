# Review of "Electrostatic Gating and Contact Effects on Band Alignment and Trion Transfer across Mixed-Dimensional Interfaces"

| | |
|---|---|
| Paper | arXiv:2612.40147v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports PL imaging, PLE and gate-dependent PL on air-suspended CNT/WSe2 heterostructures. The WSe2 emission is partly quenched at a nanotube, the fitted trion fraction there is lower, donor-excited nanotube emission peaks at positive gate voltage, and excitation spectra differ between devices with and without Pt electrodes. The interpretations go further than these observations. The gate measurement is made through the donor, which itself changes with gate voltage; the data contradict the statement that the low-energy CNT peak is largely gate-insensitive; the band-alignment switching is inferred from different single devices; and the electrostatic argument given for it has the opposite sign to the one needed. The most important single reason is that the measurements do not isolate the electrostatic mechanisms that the abstract states.

**In plain language.** The experiments show that a nanotube and an ultrathin semiconductor exchange energy, and that metal contacts near them go along with different behaviour. They do not yet show why. One explanation offered in the text pushes the energy levels the wrong way for the charge it describes.

## 2. What the paper establishes

- A transferred WSe2 flake redshifts the nanotube emission and adds an excitation resonance at the WSe2 exciton (A-01, A-02).
- The WSe2 emission dips by about 28 % at a (9,7) nanotube (B-01), and the fitted trion-to-exciton area ratio is lower there at all four points (B-03).
- A pristine tube's E11 peaks at 0 V (C-01) and the WSe2 transport is hole-type (C-04).
- The (10,5) device without electrodes is resonant, as reported before (D-02).
- A search found no earlier donor-side quenching study (E-01; low confidence).

Plotting all four fit ratios and showing PLE maps with and without electrodes for two chiralities are useful practice.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The gate data do not isolate nanotube charge neutrality or doping (C-02, C-03)

E11 is measured under excitation of the WSe2, so it follows donor supply, transfer and nanotube yield together. The WSe2 goes from heavily hole-doped to depleted between −2 and +2 V (Fig. 3d), where E11 steps up. The reference tube is excited at E22, at a different polarisation. The maximum at +3 V sits on a plateau from 0 to 8 V with no uncertainty. In the paper's favour, E11 also falls from +3 to +9 V, where the transfer curve is flat, so a positive shift is likely; the broad high region leaves its size unlocated. Hole doping of the tube is plausible, not isolated. Resolution: an E22 gate sweep on the heterostructure, with and without electrodes.

#### I-2: The low-energy CNT peak depends on gate voltage, and the trion-origin argument rests on it not doing so (C-06, C-07)

Read from Fig. 3b, the XT area averages 8.6 (s.d. 2.5) from −10 to −2 V and 16.5 (s.d. 4.3) from 0 to +8 V, and correlates with E11 (r = 0.74). E11 changes more (factor 3.0), but a factor of 1.9 is not "largely insensitive". The paper also argues that XT persists at the neutrality point, but neutrality is not located (I-1), and the donor trion deficit comes from another device. The argument that trions form in WSe2 is therefore not established by this paper's data; it remains a reasonable hypothesis from the earlier study [C-001].

#### I-3: For (12,1) the "trion" separation equals the K-exciton sideband separation (A-03)

Fig. 1f: the pristine tube's K sideband lies 0.133 ± 0.005 eV below E11; the peak called XT lies 0.141 ± 0.008 eV below E11 in the heterostructure. Gated air-suspended tubes would put a (12,1) trion near 0.18 eV [C-005], and surfactant-wrapped tubes near 0.13 eV [C-004], so screening by WSe2 decides which applies. XT is stronger relative to E11 (about 0.09 in Fig. 1f, more in Fig. 3b) than the pristine sideband (about 0.035), which counts against a pure sideband without identifying a trion. The earlier study supports trion emission in such structures in general [C-001]. Resolution: excitation and gate dependence that separate the two.

#### I-4: A lower trion fraction does not by itself show faster trion transfer (B-04)

Reduced trion formation at the interface, for example because holes move into the nanotube as the paper argues on p.5, would lower R too; the paper says the WSe2 hole density is relatively unaffected but does not show it. The two fitted trion peaks also differ in centre (about 1.65 and 1.635 eV). Resolution: time-resolved donor PL and constrained fits.

#### I-5: α values and the alignment switch rest on single devices and disagree between figures (D-01, D-05, D-08)

For (12,1) with electrodes, α is about 2.3 from Fig. 1e, about 5 from the data in Fig. 4a, about 10 from the fit drawn there and 12.5 in Fig. 4b. The paper does not say whether Figs. 1e and 4a are the same device; the drawn fit is close to the plotted value but lies well below the E22 data. The direction of the change from the no-electrode value (0.02) survives; the size does not follow. Fig. 4b uses a left axis (0-13) for devices with electrodes and a right axis (0-3.5) for those without. The abstract says alignment switches "between type-I and type-II"; Fig. 4 shows (12,1) going from type-II to resonant and (10,5) from resonant to type-I, on different devices. Trion behaviour is compared in two examples only. Resolution: replicate devices, or one device before and after contacting.

![Excitation spectra of (12,1) heterostructures with electrodes in Fig. 1e and Fig. 4a](figures/alpha_12_1.png)

*What to look at. Left: the red curve near 1.54 eV is about 0.44 of the peak. Right: the (12,1) trace near the same energy is about 0.18, and the drawn fit about 0.10. From Figs. 1e and 4a of Erkılıç et al., arXiv:2612.40147v1; cropped, rescaled and placed side by side for comment.*

#### I-6: The band-shift argument has the wrong sign (D-06)

The text (p.5) says holes move from WSe2 into the nanotube and that this raises the nanotube bands relative to WSe2. A nanotube that gains holes becomes positive relative to WSe2, and since electron energy is −eφ its bands move down. The level diagrams need them to move up. Another route, such as a Pt-WSe2 dipole that lowers the WSe2 bands more, might give the needed sign, but is not argued. Resolution: a charge-consistent electrostatic estimate.

#### I-7: Earlier gate results on the same kind of device are not set against these (E-02)

Reference 11, in its published version, already reports for a gated CNT/WSe2 device under donor excitation a neutrality point moved from 0 to 2.9 V, attributed to doping through WSe2 and its metal contact, and a trion peak largely insensitive to gate voltage [C-001]. The present abstract says these roles remain unclear, and the paper does not say what Fig. 3 adds. The donor imaging and the with/without-electrode comparison do go further.

## 4. Minor and cosmetic points

- A-04: multilayer quenching is in Figure S1, which is not attached.
- B-02: the ± on R is a standard error of four points; not stated. Fit constraints not stated.
- C-05: E11 falls to about a third, not "almost completely".
- C-08: Figs. 3a and 1d, said to be the same device, differ by about 23 meV in both peaks and greatly in count rate.
- D-03: the (10,5) contacted spectrum is consistent with type-I but not specific to it.
- D-04: faint emission at 1.65 eV excitation is visible in Fig. 4e.
- D-07: the distance to the electrodes is not given.
- E-03: priority for contact-induced switching could not be established.
- Fig. 4f repeats the map of Fig. 1d without saying so.
- Fig. 4b plots the no-electrode (12,1) point at about 1.015 eV; Fig. 4e has E11 at 1.046 eV.
- The Pt work function is given as about 5.0 eV without a source for that value or a surface condition.

## 6. References

References 7, 8 and 12 support their use. Reference 31 supports the trion energy for surfactant-wrapped tubes, a different environment. Reference 11 supports trion transfer in general and already contains gate results close to this paper's. All 46 records matched; reference 26 carries a correction that no claim depends on. Preprints were read for 7, 8, 12 and 31; reference 11 was read in its published version and preprint.

## 7. Methods

Imaging and the pristine gate response are clear. Gaps: unstated fit constraints and uncertainties; donor and acceptor gate dependences mixed; single devices; no electrode potential stated during PLE; no supplement or data statement.

## 8. What would settle the open questions

1. Gate sweeps under E22 and EA on one heterostructure, with and without contacts (the first item for I-1 and I-2).
2. One device measured before and after adding a contact, or replicates per chirality, with tabulated α fits (I-5).
3. A charge-consistent band calculation (I-6).
4. Separation of the K sideband from the trion (I-3).
5. Time-resolved donor PL on and off the tube (I-4).
6. A statement of what Fig. 3 adds to reference 11 (I-7).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: low-energy CNT emission is positive trions | established in part |
| B-01: WSe2 emission quenched at the tube | established |
| B-03: trion weight quenched more than exciton | established |
| B-04: more efficient trion transfer | established in part |
| C-02: neutrality point shifted positive | established in part |
| C-03: hole doping of tubes from WSe2 | established in part |
| D-01: electrodes change α by chirality | established in part |
| D-05: contacts switch type-I and type-II | established in part |
| D-08: transfer enhanced or suppressed by chirality | established in part |
| E-02: gating and doping roles were unclear | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Redshift shows close contact | 1 | Supported | none | High |
| A-02 | Excitons transfer from WSe2 | 1 | Supported | none | High |
| A-03 | Low-energy CNT peak is a positive trion | 2 | Partially Supported | Major | Medium |
| A-04 | Multilayer devices quench too | 1 | Cannot Evaluate | Minor | High |
| B-01 | WSe2 PL quenched at the CNT | 1 | Supported | none | High |
| B-02 | R = 0.53 and 0.30 | 1 | Partially Supported | Minor | High |
| B-03 | Trion weight quenched more than exciton | 1 | Supported | none | Medium |
| B-04 | More efficient trion transfer | 2 | Partially Supported | Major | Medium |
| C-01 | Pristine CNT peaks at 0 V | 1 | Supported | none | High |
| C-02 | Neutrality point shifted positive | 2 | Partially Supported | Major | Medium |
| C-03 | CNT hole doping by WSe2 | 2 | Partially Supported | Major | Medium |
| C-04 | WSe2 is p-type | 1 | Supported | none | Medium |
| C-05 | E11 nearly gone when WSe2 is on | 1 | Partially Supported | Minor | High |
| C-06 | XT insensitive to gate | 2 | Contradicted | Major | High |
| C-07 | Trions formed in WSe2 | 2 | Unsupported | Major | Medium |
| C-08 | Same device as Fig. 1 | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Electrodes raise or lower alpha by chirality | 2 | Partially Supported | Major | Medium |
| D-02 | (10,5) without electrodes is resonant | 1 | Supported | none | High |
| D-03 | (10,5) with electrodes is type-I | 2 | Partially Supported | Minor | Medium |
| D-04 | (12,1) without electrodes shows no A resonance | 1 | Partially Supported | Minor | Medium |
| D-05 | Contacts switch type-I and type-II | 3 | Partially Supported | Major | Medium |
| D-06 | Hole transfer raises CNT bands | 2 | Contradicted | Major | High |
| D-07 | Effect reaches away from electrodes | 2 | Partially Supported | Minor | Medium |
| D-08 | Exciton and trion transfer tuned by electrodes | 2 | Partially Supported | Major | Medium |
| E-01 | Donor response unexplored before | 2 | Supported | none | Low |
| E-02 | Gating and doping roles were unclear | 2 | Partially Supported | Major | High |
| E-03 | Contact switching not observed before | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fang et al., ACS Nano 20, 10933 (2026) | full_text (published) | confirmed |
| C-002 | Fang et al., Nat. Commun. 14, 8152 (2023) | full_text (preprint) | confirmed |
| C-003 | Fang et al., Nat. Commun. 15, 2871 (2024) | full_text (preprint) | confirmed |
| C-004 | Matsunaga et al., Phys. Rev. Lett. 106, 037404 (2011) | full_text (preprint) | confirmed |
| C-005 | Yoshida et al., Phys. Rev. B 93, 041402 (2016) | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- Figures S1-S3 were not available.
- References 7, 8, 12 and 31 were read as arXiv preprints; reference 11 was read in its published version (supporting information not opened).
- References 7 and 8 were read in the passages that bear on the claims.
- Values from plots carry the reading errors given; no raw data were available.
- The novelty searches were single web searches.
- References 19, 40 and 43 were not opened; no finding rests on them.
