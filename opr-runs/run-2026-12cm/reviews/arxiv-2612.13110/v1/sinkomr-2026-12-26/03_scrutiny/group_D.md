# 03 Scrutiny, group D: Back-bias dependence

### D-01: Back-bias gains match between methods

**Claim (verbatim).** "the Split C-V and Hall Effect methods recover the same change in shape and increase in peak mobility, as shown in Fig. 7 (a - c)." (Sec. IV-B2, p. 5)

**Internal evidence.** Peak values read from Fig. 7 (+/- 50 cm2/Vs). Hall 4 K: 850, 1400, 2400 at 0, 2, 4 V, gains 1.65 and 2.8. MOSFET split C-V 20 K: 795, 990, 1900, gains 1.25 and 2.4. Fig. 9c, d also plot MOSFET split C-V at 10 K: about 1090 and 2000 at 2 and 4 V against 795 at 0 V (Fig. 9a), gains 1.37 and 2.5. The text closes the gap with a 1.2x factor from 20 to 4 K (D-03), but Fig. 6b gives 1.06; even with 1.2x, 990 becomes 1190 against 1400 (at 4 V, 2280 against 2400, within reading error). A single factor at all biases cannot change the gain ratios. The next sentence's words are 'the increases in peak mobility with VB are well matched between the two methods'.

**Alternatives.** The difference may be real temperature dependence under forward bias. In Fig. 9 split C-V rises from 20 to 10 K by about 9 % at 2 V and 5 % at 4 V, and hardly at 0 V, and the 2 K estimates are higher still (about 1440 and 2120). So the unmatched temperatures could account for much of the gap; no measurement at a common temperature decides it. The claim is therefore unestablished in size rather than contradicted.

**Standard practice.** Compare at one temperature (P-5).

**Strongest reading.** Both methods show a peak that grows with VB and moves to negative E_eff, with similar shape; the size of the gain is not shown to match.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, 7b, Fig. 6b, Fig. 9c, 9d
- **Would settle it:** Split C-V at 4 K, or Hall at 20 K, at VB = 2 and 4 V on the same die.
- **Summary:** Shape and direction match; gain sizes do not at unmatched temperatures (2 V: 65 percent by Hall, 25 percent by split C-V at 20 K, 37 percent at 10 K).

### D-02: Peaks at the same effective field

**Claim (verbatim).** "well matched between the two methods, as well as the effective field (Eef f ) at which these peaks occur." (Sec. IV-B2, p. 5)

**Internal evidence.** Fig. 7: Hall 2 V near -0.11, 4 V near -0.28; split C-V 2 V near -0.08, 4 V near -0.28 MV/cm. The E_eff formula [34] with eta chosen at 300 K is applied to both, so absolute values carry that choice; the cited work reports difficulty with universality in back-channel inversion [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, 7b; C-009
- **Summary:** Peak positions agree to about 0.05 MV/cm.

### D-03: Factor 1.2 between 20 K and 4 K

**Claim (verbatim).** "Accounting for the ≈ 1.2× increase in mobility between 20 K and 4 K (see Fig. 5)" (Sec. IV-B2, p. 5)

**Internal evidence.** Fig. 6b: Hall 4 K 825, 860, 890 (mean 858); 20 K 800, 815 (mean 808); ratio 1.06, range 1.01 to 1.11. The paper's own 3.4x and 3.1x (p. 5) give 1.10. Fig. 5 has no split C-V at 4 K. The factor matters because D-01 relies on it.

**Alternatives.** The factor could be larger under forward bias: in Fig. 7f, at VB = 4 V, the 4 K peak conductivity (about 0.187) is about 1.19 times the next curve (0.157). That panel mixes 2T and 4T data and does not label the next temperature, and the text cites Fig. 5, which is at VB = 0.

**Standard practice.** Numbers should follow from the figure cited (P-6).

**Strongest reading.** Mobility rises by about 6 to 10 % from 20 to 4 K at VB = 0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5a, 6b
- **Would settle it:** State the data behind 1.2.
- **Summary:** The cited figures give about 1.06.

### D-04: Hall gains at 2 and 4 V

**Claim (verbatim).** "at 4K, the Hall Effect peak at VB = 2 V increases by 64 % compared to its zero back bias value and nearly doubles again yet from VB = 2 V to VB = 4 V." (Sec. IV-B2, pp. 5-6)

**Internal evidence.** 1400/850 = 1.65; 2400/1400 = 1.71.

**Strongest reading.** A further rise of about 70 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Would settle it:** Say 1.7x.
- **Summary:** 64 percent is right; the second step is 1.7x.

### D-05: Linear rise above 2 V for both device types

**Claim (verbatim).** "This linear increase in µmax above VB = 2 V is maintained in the Split C-V results at 20 K and 50 K for both device types." (Sec. IV-B2, p. 6)

**Internal evidence.** Fig. 7b (MOSFET, 20 K) 990, 1470, 1900 is close to linear. Fig. 7c shows both devices at 50 K only. For Hall effect only 2 and 4 V exist, so linearity cannot be tested there.

**Strongest reading.** Near-linear rise for the MOSFET at 20 and 50 K and for the Hall bar at 50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b, 7c
- **Would settle it:** Hall-bar split C-V at 20 K.
- **Summary:** No Hall-bar split C-V at 20 K is shown.

### D-06: TCAD support for the temperature dependence of the gain

**Claim (verbatim).** "As we previously reported [18], room vs. low temperature TCAD simulations support this fact: at peak mobility, the amount of electron density appearing in the back half of the channel under FBB as compared to VB = 0 V increases as temperatures decrease." (Sec. IV-B2, p. 6)

**Internal evidence.** No simulation is shown here.

**Literature.** In [C-002] (preprint), Table II, thin-oxide device: back-half fraction at FBB 2 V minus zero bias is 29 points at 300 K and 40 points at low T. The trend is as stated, for GlobalFoundries 22FDX with 6 nm silicon.

**Standard practice.** The 6.5 nm STMicroelectronics channel and gate stack differ. Naming the device simulated would remove the ambiguity.

**Strongest reading.** Simulations of a similar FD-SOI technology show this trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Say that the simulation is of 22FDX, or simulate this stack.
- **Summary:** The cited simulations are for 22FDX, not the 28 nm FD-SOI devices studied.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
