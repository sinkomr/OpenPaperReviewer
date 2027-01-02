# Review of "Heat transfer between two individual molecules"

| | |
|---|---|
| Paper | arXiv:2612.20762v1 (M. Musavinezhad, V. Sandoghdar, A. Shkarin) |
| Notices on the paper | none found (arXiv page: no correction or withdrawal) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses the telegraph switching of two-level systems (TLS) next to one DBT molecule in anthracene as a thermometer near 2 K, and watches that thermometer while other molecules are driven. The thermometry under chromium-laser heating is well shown: about 7 mK/√Hz, with a floor below 1 mK. The remote and self-drive effects are also clearly seen. A nearby molecule's excitation raises the TLS rate along its resonance line (Fig. 3A), and self-drive raises the two rates in a ratio far from the thermal one (Fig. 4B) and independently of base temperature (Fig. 4A). What is not established is that the remote effect is heat transfer. The paper's own heat power is far too small to warm the sensor by the tens of mK on the Fig. 3B axis, and its own decay length for high-energy phonons (about 20 nm) is much shorter than the 100–800 nm used.

**In plain language.** The authors built a very sensitive thermometer out of a single molecule, and that part holds up. Lighting up a second molecule nearby does change what the first one reads. The paper has not shown that this change is caused by heat travelling between them rather than by some other influence.

## 2. What the paper establishes

Claims judged Supported: A-01, A-02, A-04, A-06, B-01, B-02, B-03, B-06, B-07, B-09, C-02, C-03, C-09, C-13, C-14, D-02, D-03, E-02.

A stable TLS-coupled DBT molecule is a mK-resolution thermometer for equilibrium temperature changes near 2 K (B-01 to B-03, B-06, B-07, B-09), with noise followed against integration time. Driving another molecule changes that thermometer's switching rate, following the driven molecule's resonance (C-03), which works as a built-in off-resonance control. The added rate falls with lateral distance. Driving the sensor molecule itself switches its TLSs in a clearly non-thermal way (D-02, D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The remote effect is not shown to be heat (C-08)

Calculation: a heater of at most 2.6 pW at 100 nm gives, ballistically, an equivalent rise of about 85 µK in a Debye solid with v = 2 km/s at 2 K, against about 47 mK on the Fig. 3B axis: a factor of about 500 (250–1000 for v from 3 to 1.5 km/s). The estimate assumes no trapping of phonons in the crystal. So the Fig. 3B axis is not a temperature (C-05, listed under minor points). Surviving high-frequency phonons could still drive the TLS, but so could couplings that are not heat (excitation-induced electric or strain fields, emitted light). None is tested, and only the slow TLS is reported for the eight heaters. The attowatt figure is V times the added switching rate, an energy turnover, not a measured flow. What would resolve it: the fast/slow rate ratio for distant heaters.

#### I-2: Non-equilibrium evidence is local (D-06, D-05)

Fig. 4 concerns the readout molecule acting on its own TLSs. It shows a non-thermal drive well (D-03, D-04). It does not show propagation, and it does not separate phonons from direct excitation-induced switching through the molecule–TLS coupling. What would resolve it: added rates per excitation against the vibrational energy deposited, and the fast/slow ratio against heater distance.

#### I-3: Mapping and priority (C-12)

"To our knowledge, these results represent the first direct mapping of the nanoscale heat propagation from a point-like heat source" (p. 4) rests on C-08. SQUID-on-tip thermal imaging of phonon emission from single atomic defects (arXiv:1710.01486, C-005) is an earlier nanoscale point-source measurement. A narrower claim, for single molecules as source and sensor, may hold; this review did not search far enough to say.

## 4. Minor and cosmetic points

- The Fig. 3B temperature axis is at most an equivalent temperature; the stated power cannot produce it (C-05).
- "3 pW at saturation" does not follow from the paper's inputs: a 40 MHz lifetime-limited line and a 34 % heat fraction give about 11 pW. 3 pW and 5 aW correspond to the largest drive in Fig. 3B (C-06, C-07).
- The fast-TLS rates in Fig. 4B are about 0.6–0.7 of those in Fig. 2D at the same slow rate, without explanation (D-04).
- The 6–34 % heat fraction comes from DBT in para-dichlorobenzene, which reports 70 ± 20 % quantum efficiency (C-01).
- V×r is called absorbed power (B-10, C-07).
- "Limited in sensitivity" does not fit SQUID-on-tip, below 1 µK/√Hz at 4.2 K (B-05). The order-of-magnitude advantage holds against reference 3 and is not shown against reference 4 (B-04).
- 5 ms resolution is a phase bin of a signal averaged for about 1000 s per bin (B-08).
- The exponent -1.5 ± 0.1 reproduces (-1.50 ± 0.11 from a reading of Fig. 3D) but uses lateral distances; random depth offsets up to ±150 nm would give about -1.66 (C-11).
- Antibunching data, the TLS fraction, the localization method and the excitation-rate calibration are not shown (A-03, A-05, C-04, C-10, E-01). Data are plots only (E-03).
- The lifetime and velocity behind the 20 nm estimate could not be checked (D-01).
- The interleave period of 2 µs equals the fast-TLS switching time; the stated aim of avoiding several transitions per window holds only for the slow TLS.

## 6. References

Reference 3 supports its use. Reference 4 supports it in part: it is less sensitive, but a margin above ten is not established. Reference 36 supports it in part (other host, wider range). Reference 8 does not support "limited in sensitivity". References 34, 39 and 40 were read as abstracts, which do not show the lifetime or velocity used; reference 38 was not read.

## 7. Methods

The equilibrium calibration (Fig. 2D) does not transfer to non-thermal driving, so a rate change from a molecular heater cannot be read as a temperature. There is no methods section: the excitation-rate calibration, g2 fit model, error bars and localization procedure are not described.

## 8. What would settle the open questions

1. Fast and slow rates for each distant heater. A ratio near 20 would indicate ordinary heating, near 0.65 the same process as self-drive. It costs little if the data exist.
2. A control that separates heat from excitation-state coupling, such as pumping a vibronic line, or a cut between heater and sensor.
3. A corrected saturation estimate, V×r described as energy turnover, the methods and the raw data.
4. Title and abstract worded as "remote excitation-induced TLS switching" unless the carrier is shown.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: molecular sensor with mK sensitivity | established |
| C-02: femtowatt-scale heat generation (computed, not measured) | established |
| C-03: TLS rate follows the heater resonance | established |
| C-08: attowatt-scale heat transfer to the sensor | established in part |
| D-06: non-equilibrium character of heat propagation | established in part |

## Appendix A: Verdict for every claim

Counts over 39 claims: 18 Supported, 13 Partially Supported, 3 Unsupported, 2 Contradicted, 3 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nanoprinted DBT-doped anthracene crystal | 1 | Supported | none | Medium |
| A-02 | Negligible absorption by crystal and substrate | 1 | Supported | none | Medium |
| A-03 | Up to 50 % of DBT coupled to TLSs | 2 | Unsupported | Minor | High |
| A-04 | Spectrum stable over hours | 1 | Supported | none | High |
| A-05 | g2(0) below 0.5 | 1 | Cannot Evaluate | Minor | High |
| A-06 | Bi-exponential g2 from two TLSs | 1 | Supported | none | Medium |
| B-01 | Arrhenius switching rates | 1 | Supported | none | High |
| B-02 | Barriers of 30 K and 40 K | 1 | Supported | none | High |
| B-03 | Sensor with mK sensitivity | 2 | Supported | none | High |
| B-04 | Over ten times better than single-emitter thermometers | 2 | Partially Supported | Minor | Medium |
| B-05 | Other techniques are limited | 2 | Partially Supported | Minor | High |
| B-06 | 45 mK modulation | 1 | Supported | none | High |
| B-07 | Noise of 7 mK/√Hz | 2 | Supported | none | High |
| B-08 | 1.4 mK resolved with 5 ms resolution | 2 | Partially Supported | Minor | High |
| B-09 | Sub-mK precision | 2 | Supported | none | High |
| B-10 | About 10 aW absorbed by a TLS | 2 | Partially Supported | Minor | High |
| C-01 | 6–34 % of absorbed power becomes heat | 2 | Partially Supported | Minor | High |
| C-02 | Femtowatt-scale heat per molecule | 2 | Supported | none | Medium |
| C-03 | TLS rate follows heater resonance | 2 | Supported | none | High |
| C-04 | β ≈ 3.5e-4 | 2 | Partially Supported | Minor | Medium |
| C-05 | Temperature rise deduced from the rate | 3 | Contradicted | Minor | Medium |
| C-06 | 3 pW heat at saturation | 2 | Contradicted | Minor | Medium |
| C-07 | About 5 aW absorbed by the TLS | 2 | Partially Supported | Minor | High |
| C-08 | Attowatt heat transfer to the sensor | 3 | Partially Supported | Major | Medium |
| C-09 | Noise floor 150 fW, 0.2 aW | 2 | Supported | none | Medium |
| C-10 | 10 nm localization | 2 | Cannot Evaluate | Minor | High |
| C-11 | β ∝ d^-1.5 | 3 | Partially Supported | Minor | Medium |
| C-12 | First mapping of heat from a point source | 3 | Unsupported | Major | Medium |
| C-13 | Fourier law implies n = −1 | 1 | Supported | none | High |
| C-14 | Shortened phonon mean free path | 2 | Supported | none | Medium |
| D-01 | Decay length of about 20 nm | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | Rate follows excited-state population | 1 | Supported | none | High |
| D-03 | Molecular drive independent of base temperature | 2 | Supported | none | High |
| D-04 | Fast/slow ratio 0.65 against 20 | 2 | Partially Supported | Minor | High |
| D-05 | High-energy phonons make rates comparable | 3 | Unsupported | Major | Medium |
| D-06 | Non-equilibrium heat propagation revealed | 3 | Partially Supported | Major | Medium |
| E-01 | Molecules mapped with nm resolution | 2 | Partially Supported | Minor | Medium |
| E-02 | Platform as a gateway | 1 | Supported | none | Medium |
| E-03 | All data are in the main text | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Chen et al., doi:10.1021/acsphotonics.2c01622 | full_text | confirmed |
| C-002 | V. Esteso et al., doi:10.1103/prxquantum.4.040314 | full_text | confirmed |
| C-003 | M. Musavinezhad et al., doi:10.1021/acs.jpcb.3c01755 | full_text | confirmed |
| C-004 | D. Halbertal et al., arXiv:1609.01487 | full_text | confirmed |
| C-005 | D. Halbertal et al., arXiv:1710.01486 | full_text | confirmed |
| C-006 | G. Chen, doi:10.1115/1.2822665 | abstract | confirmed |
| C-007 | J. R. Hill et al., doi:10.1063/1.454175 | abstract | unverified |
| C-008 | A. A. L. Nicolet et al., doi:10.1002/cphc.200700091 | abstract | confirmed |
| C-009 | R. C. Dye and C. J. Eckhardt, doi:10.1063/1.456002 | abstract | unverified |
| C-010 | T. Kamencek and E. Zojer, doi:10.1039/d1tc04708f | abstract | unverified |
| C-011 | B. Gurlek and D. Wang, doi:10.1103/physrevresearch.7.021001 | full_text | confirmed |
| C-012 | C. Clear et al., doi:10.1103/physrevlett.124.153602 | full_text | confirmed |
| C-013 | V. Benderskii et al., doi:10.1016/0038-1098(74)91352-0 | metadata | unverified |
| C-014 | A. Zumbusch et al., doi:10.1103/physrevlett.70.3584 | abstract | confirmed |

## Appendix C: Limits of this review

No supplementary material exists and there is no methods section. Values from plots were read by eye from high-resolution renders. References 34, 37, 39, 40 and 21 were read as abstracts only and reference 38 not at all, so the 20 nm, mean-free-path and velocity statements are not fully checked. Other sources were read as arXiv versions. Background references were not checked. The search for prior work was brief, so no statement is made that the remote-switching result is or is not new.
