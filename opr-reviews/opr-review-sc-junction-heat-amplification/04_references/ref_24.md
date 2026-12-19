# Reference [24]: Trupiano, De Simoni, Giazotto, arXiv:2603.23400 (2026)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the amplifier (gain formula, stability condition, gap ratio, bandwidth).

## 1. Record

Record check: matches (scripts/verify_citations.py: first author, year and title agree; arXiv:2603.23400v1, 24 Mar 2026).
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2603.23400 (v1).

## 3. What the source reports

- System: asymmetric SIS junction, Al (Δ2 = 0.20 meV) / AlOx / Al-Cu bilayer (Δ1 = 0.10 meV), in series with a load resistor; simulated.
- Method: quasiparticle tunnelling model with BCS DoS plus Dynes broadening; time-domain circuit simulation; noise from shot noise and load Johnson noise.
- Conditions: TH ≃ 1 K on the Al electrode, TB ≃ 20 mK; zero-bias operating point; RL ≈ 1.8 kΩ, rd ≈ -2000 Ω.
- Main results: GV = |rd|/(|rd| - RL), gain > 1 for RL < |rd|; 20 dB gain; 1 dB compression at about 2 µV; THD below -50 dB; input noise about 1 nV/√Hz; -3 dB cutoff about 180 MHz; thermal load of order nanowatts. Comparable performance for gap ratios 0.4-0.8.
- Limitations stated: zero-bias operation requires TH within a window (about 0.9-1.1 K); thermal budget at the nanowatt scale.

Supporting quotation: "The frequency response is broadband from near DC, with a −3 dB cutoff around 180 MHz, set by the RC time constant of the junction." (Abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2, "This load-controlled amplification mechanism was theoretically proposed, including ideal operation without DC junction bias [24]" | the proposal of the mechanism | E-03 |
| p. 3, ratio "close to the value of 0.5 assumed in the theoretical proposal [24]" | ratio 0.5 assumed | A-03 |
| p. 3/App. A4, Eq. A4 "the local circuit gain is [24]" | gain 1/(1 - x) | C-07, C-11 |
| p. 4, LTHD definition "[24]" | distortion metric | D-01 |
| p. 5, "RC-limited cutoff of order 100 MHz … [24]" | bandwidth prediction | E-07 |

## 5. Alignment

- Same system? Same materials and junction type; the experiment uses Δ1/Δ2 ≈ 0.47 and a finite-bias operating point rather than zero bias, which the paper states.
- Same regime? No: the proposal assumes TH ≈ 1 K and RL ≈ 1.8 kΩ with |rd| ≈ 2 kΩ; the experiment has |rd| ≈ 19 kΩ and an unmeasured TH. The gain formula is circuit-level and does not depend on this.
- Same quantity? Yes for gain and cutoff; "of order 100 MHz" is a fair rounding of 180 MHz.
- Theory, used as theory: yes.
- Opposite or null result: no.

## 6. Citation verdict

Supports: the source contains the gain formula, the stability condition, the 0.5 gap ratio and a cutoff of about 180 MHz, as cited.

## 7. Consequence

None. A-03, C-07, C-11 and E-07 keep their verdicts. The comparison also shows that the experiment's figures of merit (noise, compression, bandwidth) are the ones the proposal defines and the experiment does not yet measure (AH-3; E-05).

Citation id in the citations table: C-001
