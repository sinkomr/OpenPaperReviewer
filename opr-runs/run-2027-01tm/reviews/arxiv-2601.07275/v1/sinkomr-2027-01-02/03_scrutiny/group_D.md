# Phase 3: Group D, field sweeps: transport and magnetization

### D-01: Stepwise MR with hysteresis

**Claim (verbatim).** "Transport measurements revealed striking stepwise anomalies in magnetoresistance when crossing phase boundaries, accompanied by pronounced hysteresis loops" (Abstract)

**Internal evidence.** Figs. 2d, 4d and 5a,d show steps of about 1 µΩ·cm near 6 T with loops of 0.2-0.5 T at 24-28 K, and a jump at 11.5 T at 30 K. Steps appear on both field polarities and are absent for B∥ab (Fig. 4d), which serves as a comparison (P-3). At the lowest temperatures the features are faint, and the absolute ρxx of Fig. 5 differs from Figs. 2a and 4d (see the methods topics), neither of which removes the steps.

**Literature.** Hysteretic resistive jumps at first-order metamagnetic transitions are established, for example in UIrSi3 [C-005].

**Alternatives.** A contact problem would not be expected to give steps tied to field direction and temperature in the way Fig. 6 shows.

**Standard practice.** Repeat sweeps would be good to have; not needed for the observation. (P-3, P-7)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; paper: Fig. 5
- **Summary:** Hysteretic resistivity steps are plainly shown between about 20 and 30 K.

### D-02: Size of MR

**Check.** Fig. 2c reads 16.2 ± 0.2 % at ±14 T. The value for B∥c is much smaller than the 53 % of Laha et al. [C-001], a sample difference the paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c shows 16 % at 2 K and 14 T.

### D-03: Low-field asymmetry and domain walls

**Claim (verbatim).** "a slight asymmetry is also noticeable in the low-field MR curves at low temperatures (e.g., T = 26 K). Such an asymmetry is often attributed to the history-dependent pinning and motion of magnetic domain walls [24]" (Sec. III, p. 3, Fig. 2d)

**Internal evidence.** From the vector traces of Fig. 2d, [ρ(+B) − ρ(−B)]/2 is proportional to B, with a slope of about 0.10 µΩ·cm/T at 2 K that stays close to this up to 24 K and is about 0.09 µΩ·cm/T at 32 K, just above the quoted TN1. Scale: the 2 K symmetric part at 14 T equals the 16 % of Fig. 2c (4.75 µΩ·cm). The odd part at 2 K, 14 T is 1.4 µΩ·cm, 17 % of ρyx = 8.3 µΩ·cm (Fig. 4b). This is what a small transverse offset of the voltage contacts produces. The paper calls Fig. 2d "original data".

**Literature.** Ref. [24] concerns a ferromagnetic nanojunction and was not needed for this verdict.

**Alternatives.** Hall mixing accounts for the linear odd term; history-dependent domain walls would not be expected to give a term linear to 14 T that is still present at 32 K.

**Standard practice.** Symmetrize ρxx over both polarities (P-10). (P-3, P-4, P-10)

**Strongest reading.** The raw ρxx contains a Hall admixture; small hysteretic features remain on top of it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; paper: Fig. 4b
- **Would settle it:** ρxx symmetrized with up and down branches paired, as Fig. 2c appears to be.
- **Summary:** The asymmetry is linear in B from 2 K to 32 K with similar slope: Hall-voltage mixing, not domain walls.

### D-04: Irreversibility and first-order transition

**Check.** The sharp hysteretic steps with magnetization kinks (Fig. 5) are consistent with a first-order transition. The separate up and down branches remaining at +14 T for 22 and 26 K, where the sweep reverses and the branches should meet, appear on one polarity only and are more likely drift or a joining of separate runs, which the paper does not test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Fig. 5c,f
- **Would settle it:** Repeated closed loops with logged sample temperature.
- **Summary:** The hysteretic steps indicate first order; the loops left open at 14 T are not evidence of it.

### D-05: Quasi-linear magnetization

**Check.** Vector read of Fig. 3c gives slopes of 0.095-0.10 µB/T from 1 to 14 T, with a small step at low field. Consistent with 0.7 µB at 7 T in Laha et al. [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Summary:** M(B) is close to linear with no saturation.

### D-06: Magnetization at 14 T

**Claim (verbatim).** "reaching approximately 1.8 µB /f.u. at 2 K and 14 T" (Sec. III, p. 3, Fig. 3c)

**Internal evidence.** Fig. 3c prints tick labels 2, 1, 1, 0, −1, −1, −2 at equal spacing. Fig. 5c gives M(−7 T, 24 K) = −0.755 µB, and the Fig. 3c curve at −7 T lies 1.51 tick intervals below zero, so one interval is 0.50 µB and the ticks are 1.5, 1.0, 0.5, 0. The 2 K curve reaches 2.83 intervals at 14 T: 1.41 µB/f.u. The label "2" marks 1.5. The inset value for 2 K at 5 T (0.59 µB) is closer to this calibration (0.55 µB) than to the printed labels (about 0.7 µB).

**Literature.** Laha et al. report 0.7 µB at 7 T [C-001], half of 1.4 at 14 T for a linear M.

**Alternatives.** A different sample between Figs. 3c and 5c would be needed for 1.8; the two agree once the labels are corrected.

**Standard practice.** Correct axis labels (P-8). (P-7, P-8)

**Strongest reading.** M(2 K, 14 T) ≈ 1.4 µB/f.u., about 20 % of the 7 µB saturation moment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Fig. 5c; C-001
- **Would settle it:** A replotted Fig. 3c with one decimal on the axis.
- **Summary:** The y-axis labels of Fig. 3c are misrounded; the curve ends near 1.41 µB, not 1.8.

### D-07: Comparison with the Gd moment

**Check.** 7.94 µB is g[S(S+1)]^0.5, which enters the Curie law. Magnetization saturates at gS = 7 µB, the value Nakano et al. use [C-002]. The qualitative statement stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-002
- **Would settle it:** Replacing 7.94 µB by 7 µB.
- **Summary:** M is far below saturation, but the saturation moment of Gd3+ is 7 µB; 7.94 µB is the effective moment.

### D-08: dM/dB peaks below 28 K

**Check.** Arrows and Fig. 6 points exist at 20, 24, 26 and 28 K. The 2 and 12 K curves show no peaks above the noise. The narrower statement, peaks at 20-28 K, holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Fig. 6
- **Would settle it:** Stating the range as 20-28 K.
- **Summary:** The peaks are visible only from 20 to 28 K, not at 2 or 12 K.

### D-09: Correspondence of M and MR fields

**Check.** Fig. 5 shows the magnetization hysteresis between the same fields as the ρ steps at 24 and 28 K. In Fig. 6 the largest offset is about 0.35 T (B2 at 20 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 6
- **Summary:** Fields from M and ρ agree within a few tenths of a tesla at 20-28 K.

### D-10: 30 K loop without magnetic signature

**Check.** Fig. 2c,d show the 30 K loop and Fig. 3d shows no feature at 30 K. Whether the loop reproduces is not tested (see C-04 and E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Fig. 3d
- **Summary:** The resistive loop and the absence of a visible M feature are both shown.

### D-11: Anomalies decoupled from magnetism in other systems

**Check.** Honda et al., on the uranium antiferromagnet UIrSi3, mostly report jumps that appear in resistivity and magnetization together. They also report one resistivity bump between 0 and 4 T at 2 K with no counterpart in M, Hall resistance or specific heat, and compare it with CePtSn [C-005]. That supports a resistive anomaly without a magnetic counterpart, though a weak one and in a compound the source does not call a heavy-fermion system. The CePtSn paper [C-010] was not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-010
- **Would settle it:** Reading ref. [32], or wording the comparison as a weak resistive anomaly in UIrSi3.
- **Summary:** Ref. [31] reports one resistivity bump with no magnetization counterpart in UIrSi3; ref. [32] was not read.

### D-12: Anisotropy of the transport features

**Check.** Fig. 4c,d show the contrast at 24 K. It holds for the one temperature and one in-plane direction measured, which is how the paragraph frames it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** At 24 K the B∥ab curves show no comparable steps up to 14 T.

### D-13: Hall anomaly from 20 to 30 K

**Check.** Small ρyx steps appear at 24 and 28 K. No Hall data showing them at 20 or 30 K are displayed (Fig. 4b lacks 24 and 28 K and shows straight lines).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b,e; paper: Fig. 4c
- **Would settle it:** ρyx(B) from 20 to 30 K on an expanded scale.
- **Summary:** Hall anomalies are shown at 24 and 28 K only.

### D-14: Moment flopping as cause of hysteresis

**Claim (verbatim).** "accompanied by pronounced hysteresis loops arising from magnetic moment flopping processes" (Abstract)

**Internal evidence.** Fig. 5c,f show weak magnetization hysteresis between B1 and B2, so a magnetic transition is involved. No probe of the moment directions in B∥c is presented, and the size of the change (of order 0.01 µB on 0.65 µB) does not identify a spin flop. The body text words this as "likely" and "may be linked"; the abstract states it.

**Literature.** Nakano et al. determined field-induced textures for B∥[110], not B∥c [C-002]. Nd2Ir2O7, cited as analogue [25], is a different compound; that source was not opened.

**Alternatives.** A change of propagation vector, a single-q to multi-q transition, or domain repopulation would also give hysteretic ρ steps with small ΔM.

**Standard practice.** Neutron or resonant X-ray scattering in field along c is the usual demonstration. (P-4, P-6)

**Strongest reading.** The resistive hysteresis accompanies a first-order-like change of magnetic state whose nature is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-002
- **Would settle it:** REXS or neutron diffraction with B∥c at 24 K across 6 T, both sweep directions.
- **Summary:** The hysteresis goes with small magnetization changes; flopping of moments is not shown.

## Group D summary

- Verdicts: 6 Supported, 6 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05, D-08, D-10
- Registry changes made in this phase: none
