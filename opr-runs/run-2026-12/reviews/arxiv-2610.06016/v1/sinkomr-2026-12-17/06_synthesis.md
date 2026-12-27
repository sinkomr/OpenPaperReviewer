# Review of "Nonthermal nonlinear many-body excitonic dynamics in high-purity silicon"

| | |
|---|---|
| Paper | arXiv:2610.06016, version v1 (5 October 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-17: no correction, withdrawal or retraction; no later version) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial (Phase 7, by a separate agent, 2026-12-17; see 07_verification.md) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent on 2026-12-17; its log is 07_verification.md. Citation verification is partial: nine sources are confirmed (three in full text, six at abstract level) and seven could not be confirmed (see Appendix B).

## 1. Summary

The paper reports optical-pump, THz-drive third-harmonic generation in a 0.5 mm high-resistivity silicon wafer at room temperature. After pumping with 1.55 eV pulses it finds two third-harmonic components: one that moves with the arrival time of the pump and is broadband and linear in the drive fluence, and one that stays locked to the drive pulse at later delays, is narrow near 1.05 THz, scales as I_f^2.9 and has a maximum at a pump fluence of 12.4 uJ/cm2 followed by a decrease. The observations are clear and are well supported (C-01, B-01, B-04, C-02). The authors read the second component as the third-harmonic response of transient excitons that dissociate in a Mott crossover above a critical density, and the dynamics as nonthermal. That reading is not established: no measurement is specific to excitons, and the maximum of the signal can also come from fluence-dependent screening of the drive and of the emitted harmonic by the photoexcited layer. The abstract's word "nonperturbative" is contradicted by the paper's own statement (p. 3) that the exponent is the perturbative cubic one. The most important reason is that the identification of the signal as excitonic rests entirely on indirect features that a long-lived photoexcited carrier population would also produce.

**In plain language.** The authors shine a short laser pulse on a silicon wafer and then hit it with a strong terahertz pulse, and they measure the radiation that comes back at three times the terahertz frequency. They see a part that moves with the laser pulse and a part that stays put, and the part that stays put is strongest at one laser intensity and weaker above it. They say that part comes from short-lived pairs of electrons and holes bound together (excitons). The measurements themselves look sound, but the paper does not show that the signal comes from excitons, and a change in how the terahertz pulse is absorbed by the excited silicon could give the same pattern.

## 2. What the paper establishes

- A drive-locked narrowband third-harmonic component and a pump-timed broadband one are cleanly separated in the time domain at delays above about 30 ps (B-01, B-02; Fig. 1a). The no-pump null shows that the dark carrier density is below the sensitivity (A-02, Fig. 1a).
- The pump-timed component is linear in the drive fluence over a factor of 9 (B-04), and the drive-locked component has an exponent close to 3 (B-05, 3 +- 0.3 from my readings of Fig. 2b).
- The fluence dependence is nonmonotonic for the drive-locked component, with a maximum near 12 uJ/cm2 (about 3e16 cm^-3 at the surface) and a fall by about two orders of magnitude by 120 uJ/cm2, while the pump-timed component rises and saturates (C-01, C-02; Figs. 3b and 4). This is the paper's strongest result, and it is shown in two sets of data (delays 38.7 ps and 69.4 ps) with traces behind it.
- Several background statements are sound: the 1.55 eV pump cannot reach the direct gap (A-03), third order is the lowest nonzero order (A-04), and 14.7 meV corresponds to 170 K (E-01, arithmetic).
- Methodologically, the paper shows the raw traces next to the integrals, and shows a no-pump control. The density estimate agrees with a simple calculation to about 10% (C-03).

## 3. Main problems

### 3.1 Critical

None. Every headline claim that falls short has a narrower form that the evidence does establish, so its issue sits under Major.

### 3.2 Major

#### I-1: The excitonic and nonthermal character of the drive-locked signal is not measured (D-01, D-03, D-05, E-03)

The assignment of (3f)_E to excitons (D-01) rests on four features: drive-locked timing, spectrum, exponent and density dependence. Timing only shows that the pump came before the drive, so any quasi-static photoexcited state is drive-locked (Fig. 1a). The exponent near 3 is the perturbative third-order value, which any carrier state gives (B-05, B-07). The spectrum is limited by 1 THz filters (B-03). Only the density dependence could discriminate and it has other explanations (I-2). No intraexcitonic 1s-2p absorption, temperature dependence or model of the response in Si is shown; the sources that identify excitons in Si (C-002, C-003) do so by the 12 meV 1s-2p line. The drive-locked signal is still present at 309.5 ps (Fig. 1a), which does not look like a picosecond transient. The "nonthermal" label (D-03) is inferred from the assignment (excitons cannot exist in equilibrium, E-01); no carrier temperature or distribution is measured, and the only opened thermalization source (C-003) is at 30 to 60 K. The comparison with the cryogenic linear THz probe (D-05) cannot show that correlations form earlier, because the two experiments are at different temperatures. The claim that the method can "sensitively track" excitons to picosecond scales (E-03) rests on the same assignment and extracts no time constant. What would resolve it: a 1s-2p absorption or temperature series on the same wafer, an optical-pump THz-probe measurement of the carrier temperature (as in C-003), and a Saha-type estimate of the equilibrium bound fraction at the working densities.

#### I-2: The nonmonotonic density dependence is not separated from drive screening and harmonic absorption (C-05)

The decrease of (3f)_E above 12.4 uJ/cm2 is read as exciton dissociation (a Mott crossover). The decrease starts at 3.3e16 cm^-3, 13 times below the Mott density that the paper quotes (4.4e17, from an extrapolation that is not shown, C-04), and the opened low-temperature source (C-002) finds excitonic correlation persisting through the Mott density. An order-of-magnitude estimate (inputs from recollection, not an opened source) gives a drive field in the photoexcited layer reduced by about 40 to 45% at the maximum and by about 85 to 88% at 3e17, and a plasma frequency of 0.9 to 1.2 THz at the maximum, near the 1.05 THz harmonic; with an I_f^2.9 law either effect can produce a decrease of the size observed. The group's own earlier report (C-001, Fig. 4) shows the drive-frequency peak falling as the pump fluence increases. The paper gives the incident field only. What would resolve it: transmission of the drive and of a probe at 1.05 THz vs pump fluence, THG normalised to the field in the layer, and a thin uniformly excited wafer.

#### I-3: The time-dependence claims have no extracted time scale (D-02, D-04)

The "characteristic time-dependent evolution" and the "formation ... on the picosecond time scale" rest on Fig. 1a (eight delays at one fluence) and Fig. 4 (three delays). No formation or decay time is given. The drive pulse lasts about 30 ps, which limits the delay resolution of a drive-locked signal, and the signal does not visibly decay between 76 and 309.5 ps. The established statement is that the component is absent or hidden to 30.7 ps, is seen at a fixed position from 37.4 ps and persists. What would resolve it: the (3f)_E amplitude against delay at several fluences with fitted times, compared with exciton formation and thermalization times at room temperature.

#### I-4: The abstract says "nonperturbative" for an exponent the paper calls perturbative (B-07)

Page 3 says the excitonic THG has "a nearly perturbative cubic power-law dependence of I_3f proportional to I_f^2.9", and the abstract and conclusion call the same dependence "nonperturbative". In the group's earlier report (C-001), I_3f proportional to I_f^3 is the perturbative law and an exponent of 2.3 is the nonperturbative one. The exponent 2.9 +- 0.1 is itself not checkable from the fit details (B-05). The finding stands in the form "cubic, perturbative". What would resolve it: rewording the abstract and conclusion, or a measurement at higher field that departs from cubic.

## 4. Minor and cosmetic points

- A-05: the SHG null is asserted without any trace or detection limit; A-06: it does not exclude surface contributions to the third-harmonic signal.
- A-07 and D-06: the non-parabolicity mechanism rests on a handbook volume ([18]), and no calculation is shown for bound pairs.
- B-03: "a rich set" of spectral differences rests on one figure at one fluence with filters setting the window.
- B-05: the exponent uncertainty cannot be checked; the lowest exciton point is at the noise level.
- B-06: the pump-timed "THG" is linear in the drive amplitude, so it is a response to a changing conductivity, not harmonic generation (as the group's earlier report describes).
- C-03: the density is a surface value; inputs, uncertainty and depth profile are missing; residual carriers from earlier pulses are not included.
- C-04: the room-temperature Mott density is an extrapolation that is not shown.
- D-07: the trapped-carrier attribution of the negative-delay signal is hedged and has no measurement behind it.
- E-02 (cosmetic): earlier studies were cryogenic (30 K and above), not strictly liquid helium.
- Fig. 2b has more points (8 plasma, 6 exciton) than Fig. 2a has traces (6); the origin is not stated. Delays 37.4 ps (Fig. 1a) and 38.7 ps (Figs. 2, 3) differ without comment.
- No data or code availability statement; no error bars on Figs. 3b and 4.
- Ref. [6] lacks volume and pages; ref. [19] has a corrigendum on its record (title only read).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Five references were read. [22] (full text): supports its use for the method; its convention (I_f^3 is perturbative; the plasma emission is a broadband response to sudden absorption of the drive; the drive peak falls with pump fluence) bears on B-07, B-06 and C-05. [17] (full text): supports in part; it shows a crossover at 30 K with excitons persisting above the Mott density, not the "no excitons above" statement. [16] (full text): supports in part; low-temperature thermalization and exciton formation times of 100 to several hundred ps; not liquid-helium and not room temperature. [15] (abstract only): supports in part; the "at least 50 ps" figure was not located, though [16] describes the same measurements as several hundred ps. [31] (abstract only): could not access the number; the abstract has no density. Phase 7 also read the abstracts of [14], [30], [32], [24] to [27] and [29]: [30] and [24] to [26] and [29] support what they are cited for; the 14.7 meV in [14], the 4.4e17 cm^-3 behind [32] and the statement attached to [27] are not in their abstracts (unverified). Refs. [18], [19] and [20] were not reached beyond their records. Records of 31 of 32 references match; [18] is a book volume and was not looked up. [19] has an erratum on its record, whose content was not opened.

## 7. Methods

- Measurement chain: clean absence of dark THG; no drive-field, filter or detector characterisation; the fundamental in the layer is not measured (Topic 1).
- Processing: raw traces shown; windows and integration band not stated (Topic 2).
- Density: reproducible to about 10% at the surface in my estimate, but depth profile and uncertainty are missing (Topic 3).
- Controls: no-pump null is sound; no exciton-specific control (Topic 4).
- Statistics: large effects are visible without statistics; exponent and times are not (Topic 5).
- Consistency: numbers agree with each other; the word "nonperturbative" does not (Topic 6).
- Availability: no statement (Topic 7).

## 8. What would settle the open questions

The smallest set that would resolve the main problems, most decisive first:
1. The 1s-2p intraexcitonic absorption, or a temperature series, on the same wafer, showing that the drive-locked THG tracks the exciton population (I-1).
2. The transmitted drive and a 1.05 THz probe against pump fluence, and (3f)_E normalised to the field in the layer, ideally on a thin uniformly excited wafer (I-2).
3. A carrier-temperature measurement at the same delays and densities, and an equilibrium bound-fraction estimate (I-1).
4. The (3f)_E amplitude vs delay at several fluences with fitted times (I-3).
5. Reword "nonperturbative" or show a departure from cubic at higher field (I-4).
6. Repeat scans and error bars, the fit details for the exponent, the SHG trace, and the data (Minor points).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Maximum of the excitonic THG at 12.4 uJ/cm2; plasma THG monotonic | established |
| C-05: Dissociation of excitons by screening above a critical density (Mott crossover) | established in part |
| D-01: Assignment of (3f)_P and (3f)_E to plasma and excitons | established in part |
| D-02: Identification of the formation of transient excitonic states on the picosecond time scale | established in part |
| D-03: "Nonthermal" many-body dynamics | established in part |
| D-04: "A characteristic time-dependent evolution" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample | 1 | Supported | none | Medium |
| A-02 | No THG without pump | 1 | Supported | none | Medium |
| A-03 | 1.55 eV cannot excite the direct gap | 1 | Supported | none | High |
| A-04 | Third order is the lowest nonzero order | 1 | Supported | none | High |
| A-05 | No excitonic SHG | 1 | Unsupported | Minor | Medium |
| A-06 | SHG null excludes symmetry-breaking effects | 2 | Unsupported | Minor | Medium |
| A-07 | Non-parabolic bands are crucial for the emission | 1 | Cannot Evaluate | Minor | Low |
| B-01 | A pump-timed component and a drive-locked component | 1 | Supported | none | High |
| B-02 | Separation of the two bursts by less than 8 ps | 1 | Supported | none | Medium |
| B-03 | "A rich set of distinctly different spectral characteristics" | 1 | Partially Supported | Minor | Medium |
| B-04 | Plasma THG is linear in drive fluence | 1 | Supported | none | Medium |
| B-05 | Exciton THG exponent 2.9 +- 0.1 | 1 | Partially Supported | Minor | Medium |
| B-06 | Attribution of the linear plasma response | 2 | Partially Supported | Minor | Medium |
| B-07 | "Nonperturbative nonlinear terahertz response" | 2 | Contradicted | Major | High |
| B-08 | Weak signal at negative delay | 1 | Supported | none | Medium |
| C-01 | Maximum of the excitonic THG at 12.4 uJ/cm2, monotonic plasma THG | 2 | Supported | none | High |
| C-02 | Different fluence dependence at different delays | 1 | Supported | none | High |
| C-03 | Photoexcited density n = 3.3e16 cm^-3 at 12.4 uJ/cm2 (n >= 3e17 at 120) | 1 | Partially Supported | Minor | Medium |
| C-04 | Mott density 4.4e17 cm^-3 at room temperature "not much greater" | 2 | Unsupported | Minor | Medium |
| C-05 | Dissociation of excitons by screening above a critical density (Mott crossover) | 2 | Partially Supported | Major | Medium |
| D-01 | Assignment of (3f)_P and (3f)_E to plasma and excitons | 3 | Partially Supported | Major | Medium |
| D-02 | "Identify the formation of transient excitonic states on the picosecond time scale" | 3 | Partially Supported | Major | Medium |
| D-03 | "Nonthermal" many-body dynamics | 3 | Partially Supported | Major | Medium |
| D-04 | "A characteristic time-dependent evolution" | 2 | Partially Supported | Major | Medium |
| D-05 | Excitonic correlations form before fully bound pairs | 2 | Unsupported | Major | Medium |
| D-06 | Excitonic THG "arises naturally from band nonparabolicity" | 2 | Unsupported | Minor | Medium |
| D-07 | Negative-delay signal attributed to trapped carriers | 1 | Unsupported | Minor | Medium |
| E-01 | Excitons not stable in thermal equilibrium at room temperature | 1 | Supported | none | Medium |
| E-02 | Earlier THz studies at "liquid-helium temperatures" | 1 | Partially Supported | Cosmetic | Medium |
| E-03 | The method "allows us to sensitively track" exciton formation and dissociation to picosecond scales | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Zhu, A. Reinold, P. Pilch, S. Kovalev, J. Heckotter, D. Reiter, M. Bayer, M. Assmann and Z. Wang, Distinct terahertz third-harmonic generation of many-body excitonic states, Phys. Rev. Lett. 134, 196503 (2025) | full text | confirmed |
| C-002 | T. Suzuki and R. Shimano, Exciton Mott transition in Si revealed by terahertz spectroscopy, Phys. Rev. Lett. 109, 046402 (2012) | full text | confirmed |
| C-003 | T. Suzuki and R. Shimano, Cooling dynamics of photoexcited carriers in Si studied using optical pump and terahertz probe spectroscopy, Phys. Rev. B 83, 085207 (2011) | full text | confirmed |
| C-004 | T. Suzuki and R. Shimano, Time-resolved formation of excitons and electron-hole droplets in Si studied using terahertz spectroscopy, Phys. Rev. Lett. 103, 057401 (2009) | abstract | confirmed |
| C-005 | G. B. Norris and K. K. Bajaj, Exciton-plasma Mott transition in Si, Phys. Rev. B 26, 6706 (1982) | abstract | unverified |
| C-006 | K. L. Shaklee and R. E. Nahory, Valley-Orbit Splitting of Free Excitons? The Absorption Edge of Si, Phys. Rev. Lett. 24, 942 (1970) | abstract | unverified |
| C-007 | O. Madelung, U. Rossler and M. Schulz, Landolt-Bornstein, Group III Condensed Matter, Volume 41A1beta (Springer, 2002) | not reached | unverified |
| C-008 | J. Shah, M. Combescot and A. H. Dayem, Investigation of Exciton-Plasma Mott Transition in Si, Phys. Rev. Lett. 38, 1497 (1977) | abstract | confirmed |
| C-009 | F. J. Rogers, H. C. Graboske and D. J. Harwood, Bound eigenstates of the static screened Coulomb potential, Phys. Rev. A 1, 1577 (1970) | abstract | unverified |
| C-010 | F. Meng, M. D. Thomson, Q. ul Islam, B. Klug, A. Pashkin, H. Schneider and H. G. Roskos, Intracavity third-harmonic generation in Si:B pumped by intense terahertz pulses, Phys. Rev. B 102, 075205 (2020) | abstract | confirmed |
| C-011 | F. Meng, F. Walla, Q. ul Islam, A. Pashkin, H. Schneider, C. Jungemann, M. D. Thomson and H. G. Roskos, Importance of valence-band anharmonicity and carrier distribution for third- and fifth-harmonic generation in Si:B pumped with intense terahertz pulses, Phys. Rev. B 106, 075203 (2022) | abstract | confirmed |
| C-012 | F. Meng, F. Walla, S. Kovalev, J.-C. Deinert, I. Ilyakov, M. Chen, A. Ponomaryov, S. G. Pavlov, H.-W. Hubers, N. V. Abrosimov, C. Jungemann, H. G. Roskos and M. D. Thomson, Higher-harmonic generation in boron-doped silicon from band carriers and bound-dopant photoionization, Phys. Rev. Res. 5, 043141 (2023) | abstract | confirmed |
| C-013 | T. Moriyasu, M. Tani, H. Kitahara, T. Furuya, J. Afalla, T. Kohmoto, D. Koide, H. Sato and M. Kumakura, Photocarrier dynamics in thick Si film studied by optical pump-terahertz probe spectroscopy, Opt. Commun. 554, 130139 (2024) | record only | unverified |
| C-014 | G. Li, D. Li, Z. Jin and G. Ma, Photocarriers dynamics in silicon wafer studied with optical-pump terahertz-probe spectroscopy, Opt. Commun. 285, 4102 (2012) | record only | unverified |
| C-015 | E. Butler-Caddle, N. E. Grant, S. L. Pain, J. D. Murphy, K. D. G. I. Jayawardena and J. Lloyd-Hughes, Terahertz photoconductance dynamics of semiconductors from sub-nanosecond to millisecond timescales, Appl. Phys. Lett. 122, 012101 (2023) | abstract | confirmed |
| C-016 | M. Kira and S. Koch, Many-body correlations and excitonic effects in semiconductor spectroscopy, Prog. Quantum Electron. 30, 155 (2006) | abstract | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or is referred to; none was missing.
- Refs. [14], [15], [27], [30], [31], [32], [24] to [26] and [29] were read at abstract level only, [18], [19] and [20] not beyond their records, and none of these is confirmed for the specific figure or number the paper cites it for, except where Appendix B says confirmed. No negative verdict rests on a source that was not opened in full, except that B-07 rests on the paper's own text and on C-001 (full text).
- The order-of-magnitude estimates in C-03, C-05 and D-01 (reflectivity, absorption coefficient, mobilities, effective masses, exciton Bohr radius, an equilibrium bound fraction of order 1%) use values from my recollection, not from an opened source; Phase 7 recomputed the mobility-dependent drive attenuation and the bound fraction and corrected both (07_verification.md). They support the statement that alternatives are not excluded; they are not used for a negative verdict beyond "not shown".
- The values read from figures (Figs. 1a, 1f, 2b, 3b, 4) have reading uncertainty of about 5% of the plotted range, as stated in 00_extraction.md.
- Which face of the wafer is pumped, the spot sizes and the filter responses are not given in the paper; the drive-attenuation estimate assumes the pumped face is the THz-incident face.
- Phase 7 (verification, claims.json, citations.json) was done by a separate agent; the status of each source is in citations.json.
