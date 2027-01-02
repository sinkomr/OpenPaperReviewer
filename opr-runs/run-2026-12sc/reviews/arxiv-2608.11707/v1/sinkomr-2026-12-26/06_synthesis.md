# Review of "Thickness-Driven Superconductor-Insulator Transition in (Cu,C)-1234 and Proximity-Induced Superconductivity Recovery in (Cu,C)-1234/YBCO Heterostructure"

| | |
|---|---|
| Paper | arXiv:2608.11707v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows (Cu,C)-1234 films on their own and on YBCO, reports that an 18 nm film on LaAlO3 is insulating-like, and reports that the same nominal thickness on YBCO shows zero resistance. The growth of an oriented bilayer and the loss of superconductivity in one 18 nm film are shown. The recovery of superconductivity in the (Cu,C)-1234 layer is not. The main reason is the measurement circuit: one voltage probe sits on the top film above YBCO and the other on bare YBCO, so once the YBCO superconducts the circuit is expected to read zero whatever the top film does.

**In plain language.** The study stacks a very thin material on top of a good superconductor and finds no resistance. The way the wires are attached would give that result even if the thin top material did not superconduct at all. So the data do not yet show that the bottom layer revived the top one. A test with a known non-superconducting top layer would show whether the wiring alone gives zero; showing a revival needs a probe of the top layer itself.

## 2. What the paper establishes

- A nominal thickness series was grown (A-01). The single films are oriented with the expected XRD reflections (A-02). STEM shows an ordered interface between an a-axis top film and c-axis YBCO, with a square 0.38 nm net in the top film (A-04).
- A separately grown set of films gives Tc0 of 80 K, 91 K and 90 K (B-01). Another bilayer keeps zero resistance to about 66 K at 9 T (B-04).
- In single films, Tc0 falls and resistance rises from 188 to 87 to 18 nm (C-02); the 18 nm film has no transition down to 40 K and dR/dT < 0.
- Through the "interface" circuit, S1 to S3 reach zero at 67.5, 60.0 and 62.3 K (D-01), and S3 and S4 do reach zero (D-02).
- The shadow-mask layout, with reference arms on the same substrate, is a useful design for comparisons within one growth run.

## 3. Main problems

### 3.1 Critical

#### I-1: The circuit does not show superconductivity in the top film (B-02, B-06, D-03, D-04, F-05)

In Figs. 1e and 4c, I3+ and V3+ are on the top (Cu,C)-1234 square and V3- and I3- on bare YBCO. Below the YBCO transition the current drops into the YBCO near I3+, little flows in the top film near V3+, and V3+ reads the YBCO potential beneath it. Zero voltage then follows for any top film, insulating included, as long as the YBCO under and between the voltage probes is superconducting. This rests on circuit reasoning, not on a measurement. The paper's own Fig. 3a supports it: with all probes on the top film of a bilayer (thickness not stated), the curve is linear with Tc0 90 K, like YBCO, and unlike single (Cu,C)-1234 (saturating, 80 K). The bilayer circuits reach zero only at 60 to 67.5 K, below the 78 K of the YBCO arm in Fig. 3d. That does not rescue the claim (B-06: arms on one substrate share a growth run, but the circuits give no direct test of proximity): an overlayer in parallel cannot make a superconducting path resistive, so it indicates that the YBCO in these paths differs from that arm. Two further points leave the question open: the film grown on YBCO need not be the same material as the 18 nm film grown on LaAlO3, and only one post-growth YBCO curve (Fig. 3d) is shown for four bilayers. The recovery, its attribution to proximity and the conclusion about interface engineering therefore do not stand on the data shown. **What would resolve it:** the same circuit with an insulating control overlayer (to show what the wiring alone gives); a geometry in which supercurrent must run through the top film alone; or a local probe (tunnelling gap, screening) of the top film.

#### I-2: The mechanism has no measurement behind it (E-01, E-02)

Localized pairs, a phase reference supplied by YBCO and degraded pairing at 1.2 nm are not probed. Ref. [29], cited for the phase reference, is a theory of a field-tuned transition in a single film (abstract read). No coherence length is given. The isolated 1.2 nm film is not shown. **What would resolve it:** a gap and phase-stiffness measurement on the insulating film and on the bilayer.

### 3.2 Major

#### I-3: The SIT and its critical thickness (C-04, C-05)

One film each at 188, 87 and 18 nm; the 18 nm data stop at 40 K. These show that superconductivity is lost somewhere between 87 and 18 nm in films made this way. They do not fix a critical thickness "of approximately 18 nm", and, given the reported sensitivity to CO2 and growth position (p. 8), do not isolate thickness as the cause. **Resolve with** films at intermediate thickness, a repeated 18 nm film, and data to 2 K.

#### I-4: Disorder as the driver (C-07)

If contact geometry is equal, R(300 K) times thickness is about 16.9 and 17.4 kΩ·nm at 188 and 87 nm: the resistivity is unchanged while Tc0 falls by 13.5 K (the 188 nm trace had a connection problem, p. 8, so this is weak either way). At 18 nm it is about 166 kΩ·nm. A strongly more resistive thin film is shown; a gradual, thickness-induced rise in disorder is not.

#### I-5: The 1.2 nm sample (D-06)

The S4 circuit reaches zero at 18.7 K, but its resistance also rises on cooling above 87 K, unlike S1 to S3. A 1.2 nm overlayer cannot by itself do that to a path through 150 nm of metallic YBCO, so the S4 YBCO or contacts probably differ (a hypothesis; the S4 YBCO arm would test it).

#### I-6: Supporting arguments (D-07, E-03)

A non-monotonic Tc0 of one sample each does not exclude anything, and a negative dR/dT does not show localized Cooper pairs.

## 4. Minor and cosmetic points

- C-06: at 40 K the resistance is 34.5 kΩ, finite, and the curve is neither exponential in T nor singly activated.
- C-01: the 188 nm trace is noisy and scatters between about 0 and 10 Ω below the marked 73.5 K.
- D-05: no superposition model supports "independent layers".
- B-03: no resistivity, so the MIR comparison is untested. C-03: disorder is one of several readings of the low Tc0.
- B-05: the (Cu,C)-1234 reference arm is on LaAlO3, not on YBCO. A-03, A-05: XRD cannot isolate the top film in the bilayer; the SEM thickness is not stated.
- F-01, F-02: ref. [15]'s abstract reports LSCO films superconducting down to 2 unit cells, against the 10 nm SIT cited from it. F-03: the torque result is ref. [18], not [16]. F-04: novelty not checked.
- References [2]-[9], [18], [21], [33] have no numbered citation found in the text; ref. [26] has a wrong page. Fig. 5 says 88 nm. "4.5 m" target distance (p. 5) is presumably 4.5 cm. A sentence on p. 12 ends at "inconsistent with". Fig. 5 draws grains that shrink with thickness with no grain-size data.

## 6. References

Refs. [14] (full text) and [23] (abstract) support their use. [15] contradicts the SIT statement and supports the other in part. [29] does not support the phase-reference use. [24], [19] and [22] support in part. [18] supports the statement printed with [16]; [16] was not readable. Cuprate proximity and bilayer work not cited includes Bozovic et al. (2004) and Yuli et al. (2008), read as abstracts.

## 7. Methods

Sound: shadow-mask reference arms; STEM evidence of an ordered interface; clean R(T) for most samples. Gaps: the voltage probes do not isolate the layer in question; one sample per thickness; no geometry, current, Tc criterion or uncertainties; thin films lack identified structural data; data only on request.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. The V3 circuit with an insulating control overlayer of the same thickness on YBCO.
2. A probe of the top film alone (tunnelling or a geometry without a YBCO bypass) for 18 nm on YBCO.
3. YBCO arm curves for S1 to S4.
4. Films between 18 and 87 nm to 2 K, with repeats; resistivity from measured geometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: nominal bilayer series fabricated | established |
| C-04: thickness-driven SIT | established in part |
| C-05: critical thickness about 18 nm | established in part |
| C-07: disorder breaks superconductivity | established in part |
| D-03: superconductivity re-established on YBCO | not established |
| D-04: recovery by proximity | not established |
| D-06: strong suppression at 1.2 nm | established in part |
| E-01: YBCO as phase reference | not established |
| E-02: pair breaking at 1.2 nm | not established |
| F-05: interface engineering route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layer series | 1 | Supported | none | Medium |
| A-02 | Single-film phase quality | 1 | Supported | none | Medium |
| A-03 | Bilayer quality | 2 | Partially Supported | Minor | Medium |
| A-04 | Top-layer lattice spacing | 1 | Supported | none | Medium |
| A-05 | Surface continuity | 1 | Partially Supported | Minor | Medium |
| B-01 | Reference Tc0 values | 1 | Supported | none | High |
| B-02 | What the interface circuit measures | 2 | Partially Supported | Major | High |
| B-03 | Resistivity saturation | 2 | Unsupported | Minor | Medium |
| B-04 | Field dependence | 1 | Supported | none | High |
| B-05 | Degradation in the multi-step process | 2 | Partially Supported | Minor | Medium |
| B-06 | Comparability of the three circuits | 2 | Partially Supported | Major | High |
| C-01 | 188 nm against 87 nm | 1 | Partially Supported | Minor | Medium |
| C-02 | Trend with thickness | 1 | Supported | none | Medium |
| C-03 | Disorder in the 188 nm film | 2 | Partially Supported | Minor | Medium |
| C-04 | Thickness-driven SIT | 2 | Partially Supported | Major | Medium |
| C-05 | Critical thickness | 2 | Partially Supported | Major | High |
| C-06 | Form of the insulating curve | 2 | Contradicted | Minor | Medium |
| C-07 | Disorder as the cause | 3 | Partially Supported | Major | Medium |
| D-01 | Bilayer Tc0 values | 1 | Supported | none | High |
| D-02 | Circuit reaches zero resistance | 2 | Supported | none | High |
| D-03 | Recovery (abstract) | 3 | Unsupported | Critical | High |
| D-04 | Recovery by proximity | 3 | Unsupported | Critical | High |
| D-05 | Independent layers in S1 and S2 | 2 | Unsupported | Minor | Medium |
| D-06 | Suppression at 1.2 nm | 2 | Partially Supported | Major | High |
| D-07 | Argument against simple injection | 3 | Unsupported | Major | Medium |
| E-01 | Phase-reference mechanism | 3 | Unsupported | Critical | High |
| E-02 | Pair breaking at 1.2 nm | 3 | Unsupported | Critical | High |
| E-03 | Localized pairs in the insulator | 3 | Unsupported | Major | High |
| F-01 | LSCO thickness dependence | 1 | Partially Supported | Minor | Medium |
| F-02 | Cited 10 nm SIT in LSCO | 2 | Contradicted | Minor | Medium |
| F-03 | Torque result citation | 1 | Partially Supported | Cosmetic | High |
| F-04 | Novelty | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Interface engineering | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ran F, Chen P, Li D, et al. Ultrathin Limit on the Anisotropic Superconductivity of Single-Layered Cuprate Fil | abstract | confirmed |
| C-002 | Duan T, Hao J, Chu H, et al. Preparation and superconducting properties of the (Cu,C)Ba2Ca3Cu4O11+y films with | abstract | confirmed |
| C-003 | Fisher MPA. Quantum phase transitions in disordered two-dimensional superconductors. Phys Rev Lett 1990;65:923 | abstract | confirmed |
| C-004 | Farrell DE, Rice JP, Ginsberg DM, et al. Experimental Evidence of a Dimensional Crossover in Y1Ba2Cu3O7-δ. Phy | abstract | confirmed |
| C-005 | Goldman AM, Sarkar T, Das Sarma S, el al. Superconductor–insulator transitions in the two-dimensional limit. P | metadata | unverified |
| C-006 | Poniatowski NR, Tarapada Sarkar, Sankar Das Sarma, et al. Resistivity saturation in an electron-doped cuprate. | full_text | confirmed |
| C-007 | Yu Y, Ma L, Cai P, et al. High-temperature superconductivity in monolayer Bi2Sr2CaCu2O8+δ. Nature 2019;575:156 | full_text | confirmed |
| C-008 | Salafranca J, Okamoto S. Unconventional Proximity Effect and Inverse Spin-Switch Behavior in a Model Manganite | full_text | confirmed |
| C-009 | Wang Y, Guan X, Dai S, et al. Current–voltage characteristic of Bi2223 multifilamentary tapes in parallel conn | abstract | confirmed |
| C-010 | Bozovic, Logvenov, Verhoeven et al., Giant Proximity Effect in Cuprate Superconductors, Phys. Rev. Lett. 93, 1 | abstract | confirmed |
| C-011 | Yuli, Asulin, Millo et al., Enhancement of the Superconducting Transition Temperature of La2-xSrxCuO4 Bilayers | abstract | confirmed |
| C-012 | Takagi H, Batlogg B, Kao HL, et al. Systematic evolution of temperature-dependent resistivity in La2−xSrxCuO4. | abstract | confirmed |

## Appendix C: Limits of this review

No supplementary material exists. Raw data were not available. Refs. [15], [18], [22], [23], [29] and the two uncited works were read as abstracts only; [16] only as a record; [14], [19], [24] as open preprints or manuscripts. Refs. [1]-[13], [17], [20], [21], [25]-[28], [30]-[33] were not read for content ([20] abstract only). The central finding is circuit reasoning from the paper's figures; contact resistances, probe impedance and exact mask geometry are unknown. A probe voltage could differ from the YBCO potential if significant current flowed in the top film near V3+, which is not expected once YBCO superconducts.
