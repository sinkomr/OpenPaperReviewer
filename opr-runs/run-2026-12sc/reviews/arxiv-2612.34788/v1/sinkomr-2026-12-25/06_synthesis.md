# Review of "Thermoelectric limits to the detection of nonreciprocal charge transport in YBa2Cu3O7−δ Tesla valves"

| | |
|---|---|
| Paper | arXiv:2612.34788, v1 |
| Notices on the paper | none found on the arXiv page, 2026-12-25 |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplemental Material that the paper refers to was not available, so claims that rest on it could not be judged.

## 1. Summary

The paper measures whether YBCO Tesla-valve nanostructures at about 100 K conduct differently in the two current directions, and at what level such a difference can be resolved. The resolution analysis holds: removing a bath-temperature term takes out a spurious slope, the remaining drift is 0.04–0.3 mV, and the estimated inertial voltage is far below that. A 10 nm single-valve device shows an asymmetry of up to 0.5 mV. Its thermoelectric origin is plausible but less firmly shown than the text says: the simulation assumes its inhomogeneity, and the geometry test compares one device with one other. A smaller signal in a 75 nm, 50 nm valve is said to be confined to the valve geometry, but the bridge control stops (7.3 MA/cm²) about where that signal leaves its drift band (about 7.2), so it is not shown to be special to the valve. The single most important reason for caution is that the attribution rests on few devices and no direct test of the mechanism.

**In plain language.** The authors looked for a one-way electrical effect in tiny superconductor-material channels shaped like a Tesla valve. They found no sign of the fluid-like electron flow such a shape is meant to reveal. A small one-way voltage that they did see is probably caused by uneven heating, but that explanation has not yet been tested directly.

## 2. What the paper establishes

- The quadratic rise of resistance with current is Joule heating (B-01), and the extracted thermal boundary conductance follows from the data (B-02).
- On the 220 nm, 50 nm valve, subtracting a separately measured bath-temperature term removes a slope that would otherwise look like nonreciprocity (B-03). Showing the raw and corrected data together makes this visible.
- The drift-limited resolution is 0.04–0.3 mV, of order 10⁻⁴ of the voltage (B-04). The 75 nm bridge shows nothing above its drift (C-01).
- One 10 nm valve shows up to 0.5 mV of asymmetry (C-03). A uniform device would give none (D-01).
- The Reynolds number, momentum-relaxation ratio and Bernoulli estimates recompute, and the inertial voltage is of order 1 µV (E-02, E-03, E-05, F-06).
- No signal requires hydrodynamic flow (F-05), and Sec. IV C gives useful guidance for other experiments (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Not every measured trend is positively accounted for (F-01)

The abstract says the measurements are accounted for without hydrodynamic flow. The 75 nm, 50 nm valve in Fig. 4 has a smooth trend, close to linear in current, that passes its own drift band (about 0.036 mV) above about 7.2 MA/cm², reaching about 0.047 mV near 9 MA/cm². The paper says it exceeds the drift, but does not model it: a bath-temperature term is linear in current and a thermoelectric voltage quadratic, the data are already bath-corrected, and no uncorrected trace is shown. The strongest reply is that the inertial estimate (Sec. IV B, at most about 1 µV) excludes flow as its source; that supports the narrower statement that hydrodynamic flow is not required, not that the signal has been explained. Repeats on the valve and bridge at matched current, with raw traces, would decide it.

#### I-2: The thermoelectric attribution is plausible, not established (D-03, F-02, F-03)

The simulation inserts a doping step (6.81 to 6.70 and 6.75) at one injection point and obtains a voltage of the observed order. The films are described as slightly overdoped, but in YBCO crystals Tc peaks near x = 0.9 in YBa2Cu3O6+x (oxygen content about 6.9) [C-001], so the baseline lies on the underdoped side, and the thermopower changes sign near maximum Tc [C-002]. A film's oxygen label need not match a crystal's, and the source of the Seebeck values [C-003] could not be read. No Seebeck or doping measurement on these films is shown, the frequency test the paper proposes is not done, and no simulation is shown for the 50 nm devices. The statement about cuprate nanostructures in general goes beyond one YBCO device. Narrower statement established: thermoelectric voltages are a likely source of the signal in this 10 nm device.

#### I-3: The simulation's agreement with the I–V curve does not validate its temperatures (D-02)

Fig. 5c is an almost straight line that any model with the right low-bias resistance would follow. Comparing the simulated and measured R(J), as in Fig. 2a, would test the heating. The simulated temperatures feed the estimate of the Seebeck variation.

#### I-4: The effect of widening the injection points rests on one pair of devices (D-07)

Fig. 6 shows a much smaller asymmetry in the widened device. No device count is given; the supporting simulation is only in the missing supplement; and the paper says the inhomogeneity that drives the signal cannot be controlled, so two devices could differ for that reason. Several pairs would separate geometry from device variation.

## 4. Minor and cosmetic points

- The 75 nm valve excess over drift is real but small (at most about 0.01 mV beyond the band), and that it is confined to the valve geometry is not shown, since the bridge stops at 7.3 MA/cm² (C-02). The paper calls it slight and rests no conclusion on the confinement.
- J is not defined. Figs. 2 and 5 agree with J = I/(3wt); single-width sections would carry about three times the quoted value (A-02).
- No doping or Tc characterisation supports "slightly overdoped" (A-03). Retained superconductivity of 10 nm devices and two simulation results are only in the supplement (A-04, D-05, E-04).
- 10 nm devices reach about 4.4–5 MA/cm², against 7–9 for 50 nm (A-05).
- The simulated ΔV is about half the measured value at 2–3 MA/cm² and curves more steeply (D-04).
- The factor of "about 7" has a drift-level denominator; pointwise values run from about 4 to 10 (D-06).
- The stronger signal in 10 nm films is put down to oxygen variation without a measurement (D-09). The films were thinned to reduce heating, but the simulated rise is about 30 K, more than the about 11 K inferred for the 50 nm device.
- The velocity in Ref. [47] gives l_MR of 17–19 nm, not 30 nm (E-01). The conclusion is unaffected.
- Cosmetic: "is strongly reduced" is repeated in the abstract; "growths linearly" (p. 4); the Fig. 2c inset axis P/S should be in MW/m², not MW/m²K; "2w-STV" is "2ω-STV" in the Fig. 6 caption.

## 6. References

Records of 64 of the printed entries were matched by script, with no notices; [11], [34], [56], [67] and [69] were not checked, and [5] matched once the right identifier was used. Of those read, [12], [14], [35], [39], [40], [41], [60], [62] and [63] support their use; [40] concerns a superconducting diode effect and is used consistently with that. [47], [50], [51], [58] and [61] support it in part. [48], [49], [52], [53], [54] and [57] could not be judged. For [52]–[54], cited for higher resistivity below 15 nm, the abstracts address other things. A relevant uncited work is Terashima et al. [C-007], a normal-state apparent nonreciprocity in FeSe traced to contact heating and the thermoelectric effect.

## 7. Methods

Polarity reversal with a measured bath-temperature correction is well designed, but raw data are shown for one device. The bridge control (to 7.3 MA/cm²) does not span the range of the valve data in Fig. 4 (to 9.3), there is none for 10 nm films, and device numbers are not given. J is undefined. The uniform-device simulation is a sound null; the nonuniform one depends on assumed inputs. The hydrodynamic estimates recompute. The supplement and data are not posted.

## 8. What would settle the open questions

1. Second-harmonic voltage against frequency across the thermal cutoff on the 10 nm valve (I-2).
2. Several STV and 2w-STV devices from one film (I-2, I-4).
3. Bridge and 75 nm valve measured to the same current, repeated, with raw and corrected traces (I-1).
4. Simulated against measured R(J), and measured doping or Tc for each film, with a parameter sweep (I-2, I-3).
5. Posting the Supplemental Material and the data.

There are no Critical findings; items 1–3 would resolve the main Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Resolution 0.04–0.3 mV, about 1e-4 | established |
| C-03: Asymmetry up to 0.5 mV (10 nm) | established |
| D-03: Thermoelectric simulation gives the observed magnitude | established in part |
| D-07: Asymmetry reduced by widening injection points | established in part |
| E-05: Inertial voltages of order 1 µV or less | established |
| F-01: Measurements accounted for without hydrodynamic flow | established in part |
| F-02: ΔV in YBCO TVs is thermoelectric | established in part |
| F-03: Establishes thermoelectricity as major source | established in part |
| F-05: No evidence for hydrodynamic nonreciprocity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Differential-resistance method | 1 | Supported | none | Medium |
| A-02 | Quoted current densities and their definition | 1 | Partially Supported | Minor | Medium |
| A-03 | Films slightly overdoped | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | 10 nm devices remain superconducting | 1 | Cannot Evaluate | Minor | High |
| A-05 | 10 nm devices reach comparable J | 1 | Partially Supported | Minor | High |
| B-01 | Parabolic R(J) is Joule heating | 1 | Supported | none | High |
| B-02 | Thermal boundary conductance | 1 | Supported | none | Medium |
| B-03 | Uncorrected slope is bath drift | 2 | Supported | none | Medium |
| B-04 | Resolution 0.04–0.3 mV, about 1e-4 | 2 | Supported | none | Medium |
| C-01 | 75 nm bridge shows no asymmetry | 1 | Supported | none | Medium |
| C-02 | 75 nm STV excess is confined to the TV geometry | 2 | Partially Supported | Minor | Medium |
| C-03 | Asymmetry up to 0.5 mV (10 nm) | 1 | Supported | none | High |
| D-01 | Uniform device gives no asymmetry | 1 | Supported | none | High |
| D-02 | I–V agreement validates thermal model | 2 | Unsupported | Major | Medium |
| D-03 | Thermoelectric simulation gives the observed magnitude | 2 | Partially Supported | Major | Medium |
| D-04 | Agreement of simulated and measured ΔV(J) | 1 | Partially Supported | Minor | High |
| D-05 | 2w geometry lowers temperature variation | 2 | Cannot Evaluate | Minor | High |
| D-06 | Factor of about 7 | 2 | Partially Supported | Minor | High |
| D-07 | Asymmetry reduced by widening injection points | 2 | Partially Supported | Major | High |
| D-08 | Effective Seebeck variation | 1 | Supported | none | High |
| D-09 | Why 10 nm devices show more | 2 | Unsupported | Minor | Medium |
| E-01 | Momentum-relaxing mean free path | 1 | Partially Supported | Minor | Medium |
| E-02 | Reynolds number estimate | 2 | Supported | none | Medium |
| E-03 | Momentum-relaxation ratio | 2 | Supported | none | High |
| E-04 | Hydrodynamic simulation values | 2 | Cannot Evaluate | Minor | High |
| E-05 | Inertial voltages of order 1 µV or less | 2 | Supported | none | Medium |
| E-06 | Thermal relaxation time | 1 | Supported | none | Medium |
| F-01 | Measurements accounted for without hydrodynamic flow | 2 | Partially Supported | Major | Medium |
| F-02 | ΔV in YBCO TVs is thermoelectric | 2 | Partially Supported | Major | Medium |
| F-03 | Establishes thermoelectricity as major source | 2 | Partially Supported | Major | Medium |
| F-04 | Framework for other experiments | 1 | Supported | none | Medium |
| F-05 | No evidence for hydrodynamic nonreciprocity | 1 | Supported | none | High |
| F-06 | Required mean free path | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liang, Bonn, Hardy, Evaluation of CuO2 plane hole doping in YBa2Cu3O6+x single crystals, arXiv:cond-mat/0510674 (2005) | full_text | confirmed |
| C-002 | Obertelli, Cooper, Tallon, PRB 46, 14928 (1992), doi:10.1103/physrevb.46.14928 | abstract | confirmed |
| C-003 | Cochrane et al., Physica C 232, 89 (1994), doi:10.1016/0921-4534(94)90297-6 | metadata | unverified |
| C-004 | Borisenko et al., arXiv:cond-mat/0511596; PRL 96, 117004 (2006) | full_text | confirmed |
| C-005 | Nagata et al., arXiv:2409.01715; PRL 134, 236703 (2025) | full_text | confirmed |
| C-006 | Zhang et al., Phys. Rev. Appl. 15, 034084 (2021), doi:10.1103/physrevapplied.15.034084 | abstract | confirmed |
| C-007 | Terashima et al., Apparent nonreciprocal transport in FeSe bulk crystals, arXiv:2502.08928 | full_text | confirmed |
| C-008 | Nguyen et al., arXiv:2103.17222; Nat. Commun. 12, 2884 (2021) | full_text | confirmed |
| C-009 | Gabbana et al., PRL 121, 236602 (2018), doi:10.1103/physrevlett.121.236602 | abstract | confirmed |
| C-010 | Goy et al., arXiv:2303.09286 | full_text | confirmed |
| C-011 | Hui, Oganesyan, Kim, arXiv:2010.00019; PRB 103, 235152 (2021) | full_text | confirmed |
| C-012 | Zaanen, arXiv:1807.10951; SciPost Phys. 6, 061 (2019) | full_text | confirmed |
| C-013 | Sarypov et al., arXiv:2603.16443; PRL 137, 216306 (2026) | full_text | confirmed |
| C-014 | Ramshaw et al., arXiv:1409.3990; Science 348, 317 (2015) | full_text | corrected |
| C-015 | Tang et al., doi:10.1088/0953-2048/13/5/329 (2000) | abstract | confirmed |
| C-016 | Poppe et al., doi:10.1063/1.350535 (1992) | abstract | confirmed |
| C-017 | Gao et al., doi:10.1063/1.115113 (1995) | abstract | confirmed |
| C-018 | Sergeev, doi:10.1103/physrevb.58.r10199 (1998) | abstract | confirmed |
| C-019 | Shi et al., doi:10.1103/physrevb.48.6550 (1993) | abstract | confirmed |
| C-020 | Roschewsky et al., arXiv:1810.05674; PRB 99, 195103 (2019) | abstract | confirmed |
| C-021 | Kelkar et al., doi:10.1016/s0017-9310(96)00279-7 (1997) | metadata | unverified |
| C-022 | Prasher and Phelan, doi:10.1007/bf02767682 (1997) | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material I–VI was not available (not in the arXiv package; no published version found).
- Data and code were not available.
- [57], [48] and [49] were reached only as records; several others only as abstracts. Long full texts were searched and read in the passages relevant to the claim, not end to end.
- Values read from plots carry roughly the uncertainties given in 00_extraction.md.
- The definition of J is inferred from the figures.
- The thermal heat capacity used to check the relaxation time was recollected, not looked up.
