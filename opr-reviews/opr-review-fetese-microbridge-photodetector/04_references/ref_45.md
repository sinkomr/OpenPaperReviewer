# Reference [45]: Kerman et al., Appl. Phys. Lett. 88, 111116 (2006)

**Why it is on the reading list.** Main outside support for treating the output-pulse decay as an inductance-and-load-limited reset (B-04) and for the statement that SNSPD pulse amplitude is set by bias and load (D-03).

## 1. Record

Record check: matches (doi:10.1063/1.2183810).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv:physics/0510238v1). Read at: https://arxiv.org/abs/physics/0510238v1.

## 3. What the source reports

- System: NbN nanowire detectors, ≈400 devices of various areas.
- Method: output pulses with a calibrated amplifier chain (Gsig = 47.8 dB); direct measurement of detection-efficiency recovery after a detection event.
- Conditions: 2 K and above; Rn ≫ 50 Ω.
- Main results: current falls with τ = Lk/(50 Ω + Rn) and recovers with τ = Lk/50 Ω; pulse amplitude Vpulse ≈ Ibias × 50 Ω × Gsig; detection efficiency recovers on the Lk/50 Ω time scale; reset time scales with device area.
- Limitations stated: none relevant.

Supporting quotation: "in this limit, the pulse amplitude reduces to: Vpulse ≈ (Ibias − Iret ) × 50Ω × Gsig" (p. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 5: reset time determined by series inductance and readout (45, 46) | Reset is Leff/R | B-04 |
| p. 7–8: amplitude set by bias and load, independent of absorbed power (45, 59) | Amplitude independence | D-03, D-04 |

## 5. Alignment

- Same system? No: NbN meanders with Rn ≫ 50 Ω, not an 8-square bridge with 0.4 kΩ contacts in the loop.
- Same regime? The amplitude result holds in the limit Rn ≫ 50 Ω; in the paper's circuit Rs is not ≫ Rc + Rload for a small resistive region, which the paper's own diversion fractions show (48–89%).
- Same quantity? Yes for both uses.
- The source measures reset as recovery of detection efficiency, not only pulse decay; the paper measures only the pulse decay.
- Opposite result? No.

## 6. Citation verdict

Supports in part: the source supports both statements for conventional SNSPDs in the Rn ≫ load limit; the paper applies the amplitude argument to a circuit outside that limit.

## 7. Consequence

Used in D-04 (Partially Supported) and B-04 (Partially Supported); recorded in their literature checks. No further change.

Citation id in the citations table: C-003
