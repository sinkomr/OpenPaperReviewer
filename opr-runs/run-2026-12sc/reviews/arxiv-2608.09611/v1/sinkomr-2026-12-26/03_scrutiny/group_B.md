# Group B: Thin-film superconductivity

Recomputed from the Zenodo raw files [C-001]. Criterion used here: B at which R reaches a stated fraction of the normal resistance, median in 10 mT bins (sample b) or Savitzky–Golay 7-point (sample a).

| Sample b, T | R = 0.1 Rn (T) | R = 0.5 Rn (T) | R = 0.9 Rn (T) |
|---|---|---|---|
| 84 mK | 1.76 | 1.92 | 2.19 |
| 250 mK | 1.64 | 1.79 | 2.04 |
| 360 mK | 1.54 | 1.70 | 1.94 |
| 540 mK | 1.46 | 1.62 | 1.85 |
| 1.7 K | 0.51 | 0.65 | 0.88 |

Sample a at 50 mK: R > 1 Ω from 1.50 T; 0.5 Rn at 1.65 T; 0.75 Rn at 1.73 T; 0.9 Rn at 1.82 T.

### B-01: probe current of 1 nA

**Claim (verbatim).** "These measurements were performed by applying a constant source ac current of 1 nA at 7.777 Hz" (p. 2)

**Internal evidence.** Only asserted.

**Literature.** The authors' own archive records 10 nA for sample a (lock-in current 1.0 × 10⁻⁸ A; R equals voltage divided by that current) and about 100 nA for all seven sample b sweeps (variable Iac, a lock-in reading scaled to amperes, 0.99–1.02 × 10⁻⁷ A) [C-001]. The sample a value is a constant written by the acquisition software, not a separate current measurement. The four sample b sweeps at 84–540 mK also record an excitation frequency of 17 Hz, not 7.777 Hz.

**Alternatives.** The recorded conversion to current could be wrong. But the notebook divides the measured voltage by these currents to get the ohms in Fig. 1, so a true current of 1 nA would make the plotted resistances wrong by a factor of 10 or 100. Either the text or the figure's resistance scale is off.

**Standard practice.** P-6. A current dependence of the transition would be good to have.

**Strongest reading.** As recorded, the films were measured with about 10 nA (a) and 100 nA (b).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A corrected methods statement, or the attenuation that turns the recorded currents into 1 nA.
- **Summary:** The archived data and plotted resistances use 10 nA and 100 nA, not 1 nA.

### B-02: sample a critical field 1.7 T at 50 mK

**Claim (verbatim).** See registry (Fig. 1a).

**Internal evidence.** Fig. 1a and the raw data show the field decreasing with temperature. "1.7 T" is between the midpoint (1.65 T) and 0.75 Rn (1.73 T); zero resistance ends at 1.50 T. No criterion is stated.

**Literature.** Not needed.

**Alternatives.** None material.

**Standard practice.** P-10.

**Strongest reading.** Midpoint critical field 1.65 T at 50 mK, falling with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-001
- **Would settle it:** A stated criterion applied to both films.
- **Summary:** The value depends on an unstated criterion; the midpoint is 1.65 T.

### B-03: superconducting at 1 T in plane

**Check.** The inset and raw files for both in-plane axes [C-001] give R = 0 within about ±0.6 Ω up to 1 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Zero resistance to 1 T on both in-plane axes.

### B-04: sample b critical field 1.9 T at 84 mK

**Claim (verbatim).** "Sample b shows superconductivity up to B⊥,c = 1.9 T at 84 mK" (p. 2)

**Internal evidence.** Midpoint 1.92 T from the raw data. At 1.9 T the film has about half its normal resistance; zero resistance ends near 1.65–1.75 T.

**Literature.** A midpoint definition is used by Li et al. [C-002].

**Alternatives.** Heating by the 100 nA current would lower, not raise, the value.

**Standard practice.** P-10: the criterion should be stated. This is a caveat.

**Strongest reading.** The claim as a midpoint critical field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-001; C-002
- **Summary:** Raw data give a midpoint of 1.92 T; zero resistance ends lower.

### B-05: Tc = 1.85 K

**Claim (verbatim).** See registry (Fig. 1b).

**Internal evidence.** There is no R(T) curve; Tc rests on field sweeps at 1.7, 1.85 and 2.0 K. On the notebook's labels R(0 T) is 0 at 1.7 K, about 0.16 Rn at 1.85 K and 0.8 Rn at 2.0 K, so the midpoint is near 1.9 K. The file titles in the archive give the opposite labels to the last two sweeps (the sweep plotted as 1.85 K is titled "T = 2.0K" and the reverse) [C-001]. The notebook's assignment is the physically ordered one; on either, the transition lies between 1.7 and 2.0 K.

**Literature.** Not needed.

**Alternatives.** Temperature error at the 0.1 K level cannot be excluded.

**Standard practice.** P-10: an R(T) curve at zero field.

**Strongest reading.** Tc of about 1.85 K, good to roughly 0.1 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-001
- **Summary:** The approximate value holds; no R(T) curve and file titles disagree with the plot labels.

### B-06: the film with these values is integrated with high-mobility germanium

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** The 1.9 T and 1.85 K come from sample b, "a separate test thin film" on a heterostructure grown on a silicon substrate, measured in other cryostats (p. 2); the archive names its sample "SQ24-2Pt8Ir" and dates it to late 2024, while the device-chip data are from April 2026 [C-001]. The mobility and the junctions are on the germanium-substrate wafer. The film on the device chip (sample a) has a midpoint field of 1.65 T, and its Tc was not measured. The quoted mobility is also slightly above the plotted maximum (C-01).

**Literature.** Not needed.

**Alternatives.** The two films may well be alike; the difference in Rn and Bc shows they are not identical as measured.

**Defence.** The paper says on p. 2 that sample b is a separate test film made by the same process, the Abstract says "up to", and sample b is itself on a Ge/SiGe quantum-well heterostructure, so it is on planar germanium. But the mobility joined to it in the Abstract was measured on a Ge-substrate wafer, and the film on the device chip has a lower field and no measured Tc.

**Standard practice.** P-11.

**Strongest reading.** PtIrSiGe made on the device wafer has a critical field of about 1.65–1.7 T; a separate test film reaches 1.9 T with Tc about 1.85 K; devices on germanium wafers reach mobility about 1.2 × 10⁶.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 2; Fig. 1; C-001
- **Would settle it:** Bc and Tc (R(T)) of the film on the chip that carries the Hall bar or SQUID.
- **Summary:** The headline field and Tc come from a different wafer than the devices and mobility.

### B-07: superconductivity attributed to the alloy

**Check.** A film with Tc near 1.85 K cannot come from elemental Pt or bulk-like Ir at about 0.1 K; germanide and germanosilicide phases of Ir with Tc of 2.6–3.4 K are reported [C-002]. The cited elemental values [C-010, C-011] were not opened. No phase identification (diffraction) is given, so which compound superconducts is open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Elemental Pt and Ir cannot explain the observed Tc.

### B-08: about 1 T in a small PtSiGe device

**Check.** Lakic et al. report 0.90 ± 0.04 T out of plane [C-004]. The 40 nm lead width was not found in the preprint text; the published version was not obtained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The cited device has 0.90 T.

### B-09: breakdown after a 550 °C anneal

**Check.** Data are said to be in the Supplementary Material, which was not supplied, and are not in the archive [C-001].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V; C-001
- **Would settle it:** The 550 °C transport data.
- **Summary:** Evidence not supplied.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
