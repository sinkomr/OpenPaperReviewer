# Review of "Identifying the origin of out-of-plane spin polarization in the noncollinear antiferromagnet Mn3Ge"

| | |
|---|---|
| Paper | arXiv:2603.24029v1 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2603.24029v1) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angle-dependent spin-torque FMR on two single-crystal Mn3Ge/Py devices (kagome plane in the film, and kagome plane containing the film normal) and concludes that the magnetic spin Hall effect (MSHE) and interfacial spin swapping (SSW) both produce the out-of-plane spin polarization, with comparable magnitude. The measurements are usable, and the plotted data reproduce the fitted amplitudes closely. The quoted magnitudes do not follow. The ratios built from the symmetric voltage omit the factor sqrt(1+Meff/Hr), about 3, that the paper's own Eqs. (2),(3) require; the MSHE values rest on equal SSW in two differently oriented devices, which is not tested (the SHE-compensation statement also needs equal SHE); and, with the model as the paper writes it, the four field-like coefficients do not agree with those equalities. The qualitative result that the two devices differ, and that a non-rotating z-like term exists in one of them, stands.

**In plain language.** The authors try to tell apart two causes of a useful kind of "tilted" electron spin current. Their data show the two test devices behave differently, which is interesting. The numbers used to say how large each cause is contain a missing correction and depend on an assumption that is not tested. So the claim that the two causes are about equally strong is not established.

## 2. What the paper establishes

- ST-FMR with full angular scans on two crystal orientations (B-01). The voltage amplitudes are reproducible from the plotted points: a refit of points extracted from the vector Fig. 3 gives the quoted raw ratios to the last digit (D-06 and the raw values behind D-01, D-02, D-05).
- The out-of-plane anti-damping-like sum (D-06) is supported.
- The standard relations used (B-03), the easy-plane picture (B-02) and the Oersted normalisation (B-06).
- Voltage steps below resonance consistent with octupole reversal in the in-plane device (C-01), and a visible polarity asymmetry in the out-of-plane device (C-03).
- A crystalline Mn3Ge layer with a thin interface band and a flat EDX profile in the in-plane device (F-01, F-02, F-04).
- Prior-work statements A-01 and A-02.

## 3. Main problems

### 3.1 Critical

#### I-1: The relative magnitudes of MSHE and SSW are not determined (E-04)

Both MSHE values are the out-of-plane device's z terms minus the in-plane device's SSW term, so they stand only if SSW is the same on two different crystal faces (I-3). Nothing measured here tests that, and without it the MSHE magnitude has no determined value. The missing factor of I-2 changes the numbers but does not by itself rule out "comparable": with equal SSW, SSW comes out about 3 times MSHE from the paper's own subtraction, and about 0.9 to 1.5 times if the in-plane data give the MSHE field-like term (which also needs equal SHE). Resolution: apply the factor, then measure MSHE by octupole reversal within one device.

### 3.2 Major

#### I-2: The sqrt(1+Meff/Hr) factor is missing from the symmetric-voltage ratios (D-01, D-02, D-05)

Eqs. (2),(3), the cited Liu et al. [C-003] and Hazra et al. [C-001] give tau_in/tau_out = (V_S/V_A) sqrt(1+Meff/Hr). The Fig. 3 amplitudes show that the quoted numbers are the bare ratios: 1.375/21.27 = 0.065; -2.549/32.92 = -0.077; -1.944/21.27 = -0.091. With resonance near 1.25 kOe at 11 GHz (Fig. 2) and g between 2.0 and 2.1, the factor is 3.0 (2.9 to 3.3), giving about 0.19, -0.23 and -0.27. Anti-damping z ratios, which come from V_A, are unaffected. Resolution: recompute and report Meff and Hr.

![Plotted ratios, and the same ratios with the factor 3.0 applied to those taken from V_S](figures/ratios.png)

*What to look at: the three V_S-derived bars grow threefold. Redrawn by this review from the values printed in Wu et al., arXiv:2603.24029v1, Fig. 4 and Sec. III; the factor 3.0 is this review's estimate.*

#### I-3: The two-device separation assumes equal SSW, and in places equal SHE (D-07, D-08, D-09, B-04, E-05, E-08, E-09)

Each device gives two angular coefficients for three sources, so symmetry alone cannot separate them (B-04). The paper equates SSW (D-09) across different crystal faces and current-flow directions, with STEM/EDX on the in-plane device only; reading SHE compensation from the two devices (E-05) also equates SHE. The calculated Mn3Ge spin Hall elements for the two geometries are -18 and -115 (hbar/e)(ohm cm)^-1 [C-004], and in Mn3Sn films the z torque changes strongly with current direction [C-001]. Of the four field-like coefficients the paper uses three; the fourth gives MSHE(field-like) = -0.045 +/- 0.007 against -0.014 +/- 0.005 (3.4 sigma). This holds for Eqs. (6),(8) as written: the in-plane data leave a residual (I-6), and if it is modelled as cos 3phi the two estimates agree, while a cos phi term widens the gap. The anti-damping MSHE value (D-08) is the largest device-to-device difference and reproduces arithmetically, but is conditional on the same assumption. The statements that MSHE compensates SHE (E-05), is comparable with it (E-08) and is measured by this comparison (E-09) inherit this. Resolution: octupole reversal in one device, or independent SHE and interface-torque measurements on both faces.

#### I-4: MSHE evidence (C-05, E-01)

The difference between the devices is consistent with MSHE but is also a difference between two lamellae. No torque is measured for both octupole signs, and no thickness series addresses "bulk". The narrower statement that the data are consistent with an octupole-dependent torque stands.

#### I-5: The spin-swapping assignment is by elimination of one alternative (E-02, F-05)

The constant symmetric term in the in-plane device is well resolved and does not rotate with the octupole. A perpendicular rf Oersted field from non-uniform current gives exactly this field-even symmetric signature [C-003]; other interface mechanisms remain [C-008]. Only a composition gradient is tested. Resolution: Cu spacer, interface variation, width and contact-symmetry controls.

#### I-6: Non-torque voltages and residuals are not examined (E-06)

Spin-pumping and resonant-heating Nernst voltages share the ST-FMR angular dependence [C-016]. An octupole-following Nernst voltage would add to exactly the in-plane term assigned to SHE and MSHE. The in-plane symmetric data contain a component of -0.90 +/- 0.18 uV (5 sigma), absent out of plane and not included in Eq. (6). It can be fitted as cos phi or as cos 3phi, and the choice moves the in-plane sin(phi) coefficient from -0.24 to 1.55 uV (0.66 without either). Resolution: transverse ST-FMR, power and frequency dependence.

#### I-7: Summary statements go further than the separation supports (E-03, G-01)

Field-even z-like torques exist and differ between devices; their division into MSHE and SSW, and "disentangles the origins", depend on I-2 to I-5.

## 4. Minor and cosmetic points

- A-03: [26] is a Mn3Sn study and [25] a Mn3Ge study; the text assigns them the other way round.
- A-04: the statement about earlier measurements cites [26] as Mn3Ge work and omits [25] there.
- A-05: [41] attributes its field-like torque to the spin Hall effect, not spin swapping.
- A-06, A-07: the cited theory does not say SSW occurs "only" with low interfacial disorder, and [44] does not state that Mn3Ge has weak spin-orbit coupling.
- B-05: the omitted x-polarized term is small but comparable with the MSHE field-like value.
- C-02: the absent voltage step does not by itself show pinning (it is expected in this Nernst geometry even if the octupole reversed); the full-turn data of Fig. 3c,d show no reversing z torque and should be cited for it.
- C-04: in-plane spectra are nearly antisymmetric in V_A, not in V_S.
- D-03 (cosmetic): +/- 0.05 should read 0.005.
- D-04: the 2% assumption conflicts with the 6.3% found.
- E-07: the SSW term does not suppress the SHE-originating torque; it is a separate term.
- E-10, F-03: "giant" has no benchmark; the link between interface quality and SSW is untested.
- The year of [45] is printed as 2040. [18] has a published correction (doi:10.1038/s41586-019-0907-y, on index notation) [C-017]; it does not affect the background use here.

## 6. References

Support their use: [30] for the SSW statement and equations (though it also shows direction-dependent z torques), [37], [24], [42]. Support in part: [28], [32], [33], [39], [40], [43]. Do not support: [41] (for spin swapping), [44] (for weak spin-orbit coupling), [26] (as Mn3Ge work), [25] (as Mn3Sn work). Could not access well enough: [38] (abstract only; unverified, so what A-04 says about its orientation is open). Brought in by this review: Karimeddiny et al. [C-016].

## 7. Methods

- Torque conversion: factor omitted in V_S ratios.
- Decomposition: dense angular data and good V_A fits; the equalities between devices are untested.
- Non-torque voltages: not estimated.
- Characterisation: useful STEM/EDX of one device.
- Octupole state: shown by steps in the in-plane device, assumed out of plane.
- Uncertainty and availability: fit errors only; one device per orientation shown; no data statement; an offset appears in the fit report embedded in the PDF and not in Eqs. (8),(9).

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) and (2).

1. Recompute the ratios with sqrt(1+Meff/Hr), reporting Meff, Hr, thicknesses and resistances.
2. Reverse the octupole within one device and measure the sign change of the z torques (for example in-plane device at a frequency with resonance below the 0.72 kOe reversal field, about 6 GHz for Meff near 10 kOe, comparing the two octupole states).
3. Measure SHE and interface torques on both crystal faces independently.
4. Transverse ST-FMR and power dependence to isolate heating and pumping voltages.
5. Cu spacer and contact-geometry controls for the constant term.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: distinct angular dependences give clear evidence for bulk MSHE | established in part |
| E-02: order-independent component originates from interfacial SSW | established in part |
| E-03: MSHE and SSW coexist and give rise to the polarization | established in part |
| E-04: their magnitudes are comparable | not established |
| G-01: the study disentangles the origins | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Promising spin-current sources | 1 | Supported | none | Medium |
| A-02 | Reported claim that SSW alone explains Mn3Sn | 1 | Supported | none | High |
| A-03 | Low switching current densities, with references | 1 | Partially Supported | Minor | Medium |
| A-04 | Earlier measurements used only kagome in-plane devices | 1 | Partially Supported | Minor | Medium |
| A-05 | SSW demonstrated in NM/FM heterostructures | 1 | Partially Supported | Minor | High |
| A-06 | When SSW is pronounced | 2 | Partially Supported | Minor | Medium |
| A-07 | Mn3Ge has weak spin-orbit coupling | 2 | Unsupported | Minor | Medium |
| B-01 | Orientation-dependent comparison by ST-FMR | 1 | Supported | none | High |
| B-02 | Easy plane constrains the octupole | 1 | Supported | none | Medium |
| B-03 | Lineshape voltages and torques | 1 | Supported | none | High |
| B-04 | Each contribution identified by symmetry | 2 | Partially Supported | Major | High |
| B-05 | x-polarized torque negligible | 1 | Partially Supported | Minor | Medium |
| B-06 | Reference torque is Oersted | 1 | Supported | none | Medium |
| C-01 | Steps from octupole reversal | 1 | Supported | none | Medium |
| C-02 | Octupole pinned in the out-of-plane device | 2 | Partially Supported | Minor | Medium |
| C-03 | Polarity symmetry of spectra | 1 | Supported | none | High |
| C-04 | In-plane signals identical under both polarities | 1 | Partially Supported | Minor | High |
| C-05 | Comparison implies MSHE | 2 | Partially Supported | Major | Medium |
| D-01 | SHE anti-damping ratio 0.065 | 2 | Contradicted | Major | High |
| D-02 | SSW field-like ratio -0.077 | 2 | Contradicted | Major | High |
| D-03 | SSW anti-damping ratio and uncertainty | 1 | Partially Supported | Cosmetic | High |
| D-04 | MSHE anti-damping assumed 2% | 1 | Contradicted | Minor | High |
| D-05 | Out-of-plane field-like sum -0.091 | 2 | Contradicted | Major | High |
| D-06 | Out-of-plane anti-damping sum -0.073 | 1 | Supported | none | High |
| D-07 | MSHE field-like ratio -0.014 | 2 | Contradicted | Major | High |
| D-08 | MSHE anti-damping ratio -0.063 | 2 | Partially Supported | Major | Medium |
| D-09 | SSW equal in both devices | 2 | Unsupported | Major | High |
| E-01 | Clear evidence for bulk MSHE | 2 | Partially Supported | Major | Medium |
| E-02 | Order-independent component is interfacial SSW | 2 | Partially Supported | Major | Medium |
| E-03 | MSHE and SSW coexist and give rise to the polarization | 2 | Partially Supported | Major | Medium |
| E-04 | Comparable magnitudes | 2 | Unsupported | Critical | Medium |
| E-05 | MSHE partly compensates SHE | 2 | Unsupported | Major | Medium |
| E-06 | All three coexist in the spin torques | 2 | Partially Supported | Major | Medium |
| E-07 | SSW suppresses the SHE torque | 1 | Contradicted | Minor | High |
| E-08 | MSHE comparable to SHE, opposite sign | 2 | Unsupported | Major | Medium |
| E-09 | MSHE magnitude measured by comparing orientations | 2 | Unsupported | Major | Medium |
| E-10 | SSW gives a giant field-like torque | 2 | Partially Supported | Minor | Medium |
| F-01 | Crystalline Mn3Ge with c normal | 1 | Supported | none | Medium |
| F-02 | Thin crystallized interface | 1 | Supported | none | Low |
| F-03 | Interface quality responsible for SSW | 2 | Unsupported | Minor | High |
| F-04 | No composition gradient | 1 | Supported | none | Medium |
| F-05 | Gradient mechanism ruled out, SSW dominant | 2 | Unsupported | Major | High |
| G-01 | Disentangles the origins | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. K. Hazra et al., Generation of out-of-plane polarized spin current by spin swapping, Nat. Commun. 14, 4549 (2023) | full_text | confirmed |
| C-002 | K. Kondou et al., Giant field-like torque by the out-of-plane magnetic spin Hall effect in a topological antiferromagnet, Nat. Commun. 12, 6491 (2021) | full_text | confirmed |
| C-003 | L. Liu, T. Moriyama, D. C. Ralph, R. A. Buhrman, Spin-torque ferromagnetic resonance induced by the spin Hall effect, Phys. Rev. Lett. 106, 036601 (2011) | full_text | confirmed |
| C-004 | Y. Zhang et al., Strong anisotropic anomalous Hall effect and spin Hall effect in the chiral antiferromagnetic compounds Mn3X, Phys. Rev. B 95, 075128 (2017) | full_text | confirmed |
| C-005 | H. B. M. Saidaoui, Y. Otani, A. Manchon, Crossover between spin swapping and Hall effect in disordered systems, Phys. Rev. B 92, 024417 (2015) | full_text | confirmed |
| C-006 | H. B. M. Saidaoui, A. Manchon, Spin-swapping transport and torques in ultrathin magnetic bilayers, Phys. Rev. Lett. 117, 036601 (2016) | full_text | confirmed |
| C-007 | Y. Ou, C.-F. Pai, S. Shi, D. C. Ralph, R. A. Buhrman, Origin of fieldlike spin-orbit torques in heavy metal/ferromagnet/oxide thin film heterostructures, Phys. Rev. B 94, 140414(R) (2016) | full_text | confirmed |
| C-008 | P. Gupta et al., Generation of out-of-plane polarized spin current in (permalloy, Cu)/EuS interfaces, Phys. Rev. B 109, L060405 (2024) | abstract | confirmed |
| C-009 | Kim et al., Huge self-spin swapping effect with asymmetric spin-sink structures, NPG Asia Mater. 17 (2025) | full_text | confirmed |
| C-010 | Kim et al., Evidence for spin swapping from modulation of transverse resistance in magnetic heterostructures with Rashba interface, Appl. Phys. Lett. 116, 122403 (2020) | full_text | confirmed |
| C-011 | S. Hu et al., Efficient perpendicular magnetization switching by a magnetic spin Hall effect in a noncollinear antiferromagnet, Nat. Commun. 13, 4447 (2022) | full_text | confirmed |
| C-012 | C. Cao et al., Unconventional Spin Currents in Noncollinear Antiferromagnet Mn3Ge, Nano Lett. 25, 9477 (2025) | abstract | confirmed |
| C-013 | Z. Zhou et al., Field-free full switching of chiral antiferromagnetic order, Nature 651, 341 (2026) | abstract | confirmed |
| C-014 | X. Wang et al., Spin currents with unusual spin orientations in noncollinear Weyl antiferromagnetic Mn3Sn, Phys. Rev. Mater. 7, 034404 (2023) | abstract | unverified |
| C-015 | H. Narita et al., Effect of sample size on anomalous Nernst effect in chiral antiferromagnetic Mn3Sn devices, Appl. Phys. Lett. 116, 072404 (2020) | abstract | confirmed |
| C-016 | S. Karimeddiny, J. A. Mittelstaedt, R. A. Buhrman, D. C. Ralph, Transverse and longitudinal spin-torque ferromagnetic resonance for improved measurement of spin-orbit torques, Phys. Rev. Applied 14, 024024 (2020) | full_text | confirmed |
| C-017 | Publisher Correction: Magnetic and magnetic inverse spin Hall effects in a non-collinear antiferromagnet, Nature 566, E4 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material or raw data exist for this paper; points were extracted from the vector graphics of Fig. 3.
- Hr was read from Fig. 2 and g assumed 2.0 to 2.1 for the factor of I-2; Meff is not reported.
- Read only as preprints: [37], [44], [32], [33], [41], [24], [43], Karimeddiny et al. Abstract only: [25], [26], [38], [39], [40]. The [38] repository copy was refused by the network policy. The supplementary of [28] and [30] was not opened.
- The DOIs used to check the reference list were assigned by this review; background references were checked for record and notices only.
- The cos phi residual is a least-squares result on extracted points with no point uncertainties; its physical origin is not identified.
