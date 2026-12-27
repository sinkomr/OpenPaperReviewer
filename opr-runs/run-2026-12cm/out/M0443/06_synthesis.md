# Review of "Pyroelectric Harvesting from Steady Heat Sources via Active Piezoelectric Thermal Switching"

| | |
|---|---|
| Paper | arXiv:2611.29928, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a PZT/Si cantilever that is driven to touch a hot and a cold plate in turn, so that the same PZT film both moves the beam and produces pyroelectric current on a separate electrode. At low frequency the device works: at 5 Hz a heating-dependent current far above the heater-off signal is seen, and it is still detectable at a 5 K plate difference. The high-frequency claims are not established. The pyroelectric current is the difference between a pad electrode and an unmatched reference electrode. The paper scales the reference by 1.45 in the temperature-difference figure and not in the frequency sweep, and uses no phase information. Depending on that choice, the current above 10 Hz falls, stays flat or keeps rising. The comparison figure also plots an operating point (5 K, about 110 Hz) that was not measured, no electrical power is reported, and the thermal-interface explanation is plausible but not isolated.

**In plain language.** A tiny vibrating beam carries heat back and forth and makes a small electric current from the temperature changes. This is shown convincingly when it vibrates a few times per second. At a hundred times per second the signal is mostly or partly due to the vibration itself, and the paper does not show how much comes from heat. It also does not show how much usable power is produced.

## 2. What the paper establishes

- One patterned PZT film serves as actuator and converter (A-01), in a described cantilever stack (A-02).
- The plate temperature difference is set by heater power (A-03). The film's pyroelectric coefficient, measured directly against bias, is about 110–124 µC m⁻² K⁻¹ with the loop shifted to negative voltage (A-04, A-05; A-06 in part).
- At 5 Hz the extra current with the heater on is mainly pyroelectric (B-02). The heater-off trace and the padless reference electrode are useful controls built into the design.
- An excess is detected at 5 K and 5 Hz (B-05), and the 1 Hz current has the expected order of size (B-07).
- The current falls far below the ideal full-swing estimate as frequency rises; this holds under any treatment of the piezoelectric part (C-04).
- The simulation shows the expected slowing with contact resistance (D-01).
- The context statements on thermoelectric scaling, average power and prior cycling frequencies hold as far as checked (E-01, E-02, E-03, E-06, E-07).

Verdict counts: 16 Supported, 16 Partially Supported, none Unsupported, Contradicted or Cannot Evaluate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The pyroelectric current is not separated well enough, above all at high frequency (B-01, C-01, C-02)

Fig. 4b plots "Piezoelectric × 1.45", and the 1 Hz value is reduced from 11.25 to 10.25 nA, about what that factor would remove. Fig. 4c and the 10 Hz value in the text use the reference unscaled. The paper does not say how the factor was obtained. It matches the heater-off point of Fig. 4b (pad about 11.5 nA, reference about 7.9 nA), so it has support at 5 Hz; nothing shows what it is at other frequencies. A fit to the Fig. 4a traces gives 1.34, so the value also depends on how amplitude is taken. At 110 Hz the pad and reference currents are 287 and 192 nA, a ratio of 1.49. Applying the paper's own factor leaves about 9 nA instead of 95 nA, and the result moves by about 1.9 nA for each 0.01 in the factor.

Amplitude subtraction also assumes the two currents are in phase. Pyroelectric current is in quadrature with temperature [C-013], so thermal lag shifts it relative to the piezoelectric current. If they were 90° apart at high frequency, the same data would give about 69 nA at 110 Hz, rising and levelling off. So these data neither show nor rule out a pyroelectric current at 110 Hz.

![Four treatments of the Fig. 4c data](figures/frequency_treatments.png)

*Pyroelectric current inferred from the same Fig. 4c points under four treatments; they agree to within a few nA only at the lowest frequencies. Redrawn from values read off Fig. 4c of Usami et al., arXiv:2611.29928v1; the scaling and phase treatments are the reviewer's.*

**What stands:** separation with an empirical factor at low frequency, and a signal that rises from 1 to about 10 Hz. **What would resolve it:** heater-off and heater-on waveforms of both electrodes, referenced to the drive, at each frequency, subtracted as waveforms.

#### I-2: Fig. 1 shows an operating point that was not measured (E-04)

The "This work" star is at about 5 K and 110 Hz. The 5 K measurement is at 5 Hz (Fig. 4b); the 110 Hz measurement is at 30 K (Fig. 4c). The abstract lists the two limits separately, but the figure joins them. Replotting measured points still places the device at low ΔT and higher frequency than the plotted systems.

#### I-3: "Energy harvesting" is shown as current only (E-05)

No load, voltage, power, energy per cycle or drive consumption is reported. An order-of-magnitude estimate with assumed capacitances and loss tangent (speculative) gives sub-nanowatt output at 10 Hz against microwatts of drive loss. The inputs are guesses, so this is a reason to measure, not a finding about the device. What stands is pyroelectric current generation from a steady source.

#### I-4: The thermal-interface limit is plausible but not isolated (D-04)

The paper notes that the contact conditions, including duration, are uncertain, but its abstract and conclusions state the result without that caveat. The suppression is real and a thin stack's thermal time constant would be set by the contact. But the contact resistance is a free parameter, contact time and stroke are not measured, and no simulated frequency response is compared with data. A measurement of film temperature or contact time against frequency, or a changed interface that moves the roll-off, would decide it.

## 4. Minor and cosmetic points

- A-06: Π data stop at +25 V although +30 V is stated; the bias seen by the sense pad is not given.
- B-03: the 0.5 K residual difference can supply only a small part of the heater-off mismatch.
- B-04: the excess rises faster than linearly with ΔT (0.40 to 0.82 nA/K), unlike Eqs. (2)–(3).
- B-06: the 1 Hz value is 80% of the estimate; pad area A (back-calculated about 1.18 mm²) and uncertainties are not stated.
- C-03: the 10 Hz value lacks the pad correction used at 1 Hz (about 30 nA, 76% below, with it).
- C-05: a rising current is not clean evidence of fast thermal response.
- D-02: at Rth,c = 1000 mm² K W⁻¹ the plotted step is 87% complete at 50 ms.
- D-03: the agreement with simulation is qualitative; contact time and resistance are degenerate.
- D-05: better contact is a reasonable recommendation that follows from D-04.
- E-08: the guideline is qualitative and output power is unmeasured; "new route" should be set against an earlier cantilever concept [C-004], from which piezoelectric drive by the converting film differs.

## 6. References

References [1], [2], [6], [8], [9], [10] and [11] support their use as checked (several from abstracts; [11] as a preprint). [5] supports the large-ΔT statement; its plotted point in Fig. 1 could not be checked. [12] supports its hedged use for a different material. [7] could not be read, and [3] was checked only as a record. [4] was read as an abstract.

## 7. Methods

- **Separation:** good layout and a heater-off control; factor and phase treatment are the main gap.
- **Pyroelectric coefficient:** direct method, sound; uncertainty and sense-pad bias missing.
- **Film temperature and contact:** neither measured.
- **Simulation:** sensible trend and time scale; inputs not stated, no overlay.
- **Uncertainty and data:** no error bars, repeats, instrument description or data statement.
- **Harvesting metrics:** none.

## 8. What would settle the open questions

1. Phase-referenced heater-off and heater-on waveforms of both electrodes at 1–110 Hz. *(Resolves I-1.)*
2. A measurement at 5 K and 110 Hz, or a corrected Fig. 1. *(I-2.)*
3. Power into a matched load and drive power. *(I-3.)*
4. Contact time or film temperature against frequency, plus a periodic-contact simulation over the data. *(I-4.)*
5. Swap hot and cold plates; the pyroelectric phase should invert.

No finding is Critical; items 1–4 address the four Major issues.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: one film drives and converts | established |
| B-01: dual electrodes separate the currents | established in part |
| B-05: detection down to 5 K | established |
| C-01: demonstrated up to 110 Hz | established in part |
| C-02: signal grows over 1–110 Hz | established in part |
| D-04: interface heat transfer is a key limit | established in part |
| E-04: Fig. 1 operating point | established in part |
| E-05: pyroelectric energy harvesting demonstrated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | One PZT layer drives and converts | 1 | Supported |  | High |
| A-02 | Layer stack | 1 | Supported |  | High |
| A-03 | ΔT linear in heater power | 1 | Supported |  | High |
| A-04 | Switching and imprint | 1 | Supported |  | High |
| A-05 | Large as-grown coefficient | 1 | Supported |  | Medium |
| A-06 | Average Π of −115 | 1 | Partially Supported | Minor | Medium |
| A-07 | Dielectric contribution | 1 | Supported |  | Medium |
| B-01 | Dual electrodes separate the two currents | 2 | Partially Supported | Major | High |
| B-02 | Excess current at 5 Hz is mainly pyroelectric | 2 | Supported |  | Medium |
| B-03 | Two causes of the heater-off mismatch | 1 | Partially Supported | Minor | Medium |
| B-04 | Signal increases with ΔT as expected | 1 | Partially Supported | Minor | High |
| B-05 | Operation detected at 5 K | 2 | Supported |  | Medium |
| B-06 | 1 Hz value agrees with calculation | 2 | Partially Supported | Minor | Medium |
| B-07 | Device works as designed at 1 Hz | 1 | Supported |  | Medium |
| C-01 | Demonstrated up to 110 Hz | 2 | Partially Supported | Major | Medium |
| C-02 | Signal grows with frequency, 1–110 Hz | 2 | Partially Supported | Major | Medium |
| C-03 | 36.48 nA at 10 Hz, 70% below calculation | 1 | Partially Supported | Minor | High |
| C-04 | Current falls below Eq. (2) at higher frequency | 1 | Supported |  | High |
| C-05 | Consistent with fast thermal response | 1 | Partially Supported | Minor | Medium |
| D-01 | Higher contact resistance slows the rise | 1 | Supported |  | High |
| D-02 | Incomplete relaxation above 1000 | 2 | Partially Supported | Minor | High |
| D-03 | Suppression consistent with R ~ 10³ or higher | 2 | Partially Supported | Minor | Medium |
| D-04 | Interface heat transfer is a key limit | 2 | Partially Supported | Major | Medium |
| D-05 | Better contact is essential for more power | 1 | Partially Supported | Minor | Medium |
| E-01 | Prior systems about 1 Hz or lower | 2 | Supported |  | Medium |
| E-02 | Passive systems need tens of K | 1 | Supported |  | Medium |
| E-03 | High-frequency operation not yet demonstrated | 2 | Supported |  | Low |
| E-04 | Fig. 1 places this work at 5 K and ~110 Hz | 2 | Partially Supported | Major | High |
| E-05 | Demonstrates pyroelectric energy harvesting | 2 | Partially Supported | Major | Medium |
| E-06 | Thermoelectric power scales as ΔT² | 1 | Supported |  | High |
| E-07 | Power rises with frequency at fixed energy per cycle | 1 | Supported |  | High |
| E-08 | New route and design guideline | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dhawan et al. (2020) | full_text | confirmed |
| C-002 | Lheritier et al. (2022) | full_text | confirmed |
| C-003 | Xue et al. (2017) | metadata | unverified |
| C-004 | Hunter et al. (2012) | abstract | confirmed |
| C-005 | Ravindran et al. (2011) | abstract | confirmed |
| C-006 | Saito et al. (2014) | abstract | confirmed |
| C-007 | Cha and Ju (2013) | metadata | unverified |
| C-008 | Zou et al. (2024) | full_text | confirmed |
| C-009 | Pandya et al. (2017) | abstract | confirmed |
| C-010 | Usami et al. (2025) | abstract | confirmed |
| C-011 | Usami et al. (2025) | full_text | confirmed |
| C-012 | Usami (2026) | abstract | confirmed |
| C-013 | Garn and Sharp (1982) | abstract | confirmed |
| C-014 | Sebald (2009) | abstract | corrected |

## Appendix C: Limits of this review

- No supplementary material or data exist to check; all currents were read from figures (about ±1 nA), and the Fig. 4a fits are the reviewer's, with residuals of 0.3–1.9 nA.
- [7] and [3] were not read. [4], [5], [6], [9], [10], [12], and the two added sources C-013 and C-014 were read as abstracts only.
- [11] was read as a preprint. The J-STAGE and DSpace copies were not reachable from this environment.
- The resonance, electrical power and film heat-capacity numbers use assumed material properties.
- The search for prior high-frequency harvesting was limited.
