# Group D: modelling

### D-01: Model agrees at both ends

**Claim (verbatim).** "The switching current extracted from the calculated I(V )-curves (purple line in Fig. 2) agrees well with experiment in both extreme regimes" (pp. 3-4)

**Internal evidence.** Fig. 2 and 4(e) show agreement at the lowest setpoint and within about 10-20 % at the highest; the middle deviates by up to about a factor of two, as the paper says. A reimplementation of Eq. S43 with a Gaussian of 4.4 uV full width reproduces the purple line (4.7 pA at 0.007 G0, 5e-8 A at 1 G0, 2.3e-6 A at 28.5 G0). The low end is where parameters were set (p. 4: "fixed at the low-conductance spectrum"); the high end is nearly the AB value and insensitive to them.

**Literature.** Model from [C-001].

**Alternatives.** A classical Ivanchenko-Zil'berman curve (no E_C) with the same broadening differs by 9-18 % only.

**Standard practice.** Say which parameters were fitted (P-13).

**Strongest reading.** As written; it is agreement after parameters were set at one end.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 4(e)
- **Summary:** The plotted and recomputed model matches the data at both ends.

### D-02: Parameters taken from Ref. [27]

**Claim (verbatim).** "The only parameter that varies with conductance is the Josephson energy (EJ ∝ GN ); all others are held fixed at the values used previously [27] and listed in the SM" (p. 3)

**Internal evidence.** SM VI lists R_env = 67.32 Ohm, C_J = 1 fF, broadening 4.4 uV. Page 4 says the parameters were fixed at the low-conductance spectrum.

**Literature.** [27] (arXiv v1) lists for the mK-STM R_DC = 269.29 Ohm, C_J = 1 fF and a Gaussian full width of 3.0 ueV [C-003]. 269.29/4 = 67.32, and the J(t) printed there (R_Q = h/2e^2, no factor 2) is normalised four times differently from the standard form used here (R_Q = h/4e^2), so the resistance agrees; this reading is the review's inference. The broadening does not: 3.0 ueV is not 4.4 uV. With R = 67.32 Ohm and 1.5 or 3 uV in the paper's model, I_S at 0.0072 G0 is 13 or 7 pA, against about 4.7 pA measured.

**Alternatives.** A later version of [27], a different dataset or a width convention could explain the broadening; none is stated.

**Standard practice.** Parameters with their origin, fitted or independent (P-3, P-13).

**Strongest reading.** Parameters other than E_J are held fixed across the sweep, with C_J and the resistance as used in [27]; all values are listed in SM VI.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: SM VI
- **Would settle it:** State how the broadening was obtained, its width convention, and the resistance convention relative to [27].
- **Summary:** Parameters are held fixed and the resistance matches [27] after a convention factor of four; the listed broadening differs from [27].

### D-03: E_J/E_C of order one in the crossover

**Claim (verbatim).** "It predicts that EJ /EC ≈ 1 around G0 , precisely in the transition regime where we observe the quadratic-to-linear crossover" (p. 4)

**Internal evidence.** Numerically E_J/E_C = 1 at 1.8 G0 with C_J = 1 fF (Fig. 4(b)). The paper offers this to connect the crossover to the charge-phase competition. In its own model E_C enters only through S, logarithmically, multiplied by rho = 0.0104. Recomputed with C_J = 0.1, 1 and 10 fF (E_J/E_C = 1 at 18, 1.8 and 0.18 G0) the crossover stays at 0.74, 0.72 and 0.70 G0. It moves in proportion with the broadening instead. A classical curve with no E_C gives 0.66 G0.

**Literature.** Overdamped treatment [C-002].

**Alternatives.** Resolution crossover: the smeared peak current rises as G_N^2 and meets the critical current where R I_C is a few broadening widths; not excluded, and it is what the model computes. The paper notes (p. 2) that resolution and temperature shift the crossover, but then presents E_J/E_C = 1 as its location (Fig. 4(b) caption; SM VI).

**Standard practice.** A causal reading needs E_C varied, or the model shown to depend on it (P-5, P-13).

**Strongest reading.** E_J/E_C passes through one within a factor of a few of the observed bend; the two are not shown to be connected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S43; Fig. 4(b); SM VI parameters
- **Would settle it:** Show the model's I_S(G_N) for several C_J and broadening values, or measure junctions with different C_J.
- **Summary:** The numbers coincide for the assumed C_J, but in the paper's model the crossover does not move with E_C.

### D-04: Both quantities cross unity

**Claim (verbatim).** "both quantities cross unity in the same conductance window near GN ≈ G0" (SM VI)

**Internal evidence.** Fig. 4(b): beta_C is about 1e-3 at G0 and 3e-2 at 28.5 G0; it never reaches one. The main text says it "remains well below one". Recomputed: beta_C = 2 pi^2 rho^2 E_J/E_C = 1.2e-3 at G0.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Text and figure agree (P-7).

**Strongest reading.** Only E_J/E_C crosses unity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); p. 4; Eq. S26
- **Would settle it:** Correct the sentence.
- **Summary:** beta_C stays below 0.04 over the whole range.

### D-05: Condition for dropping the Matsubara sum

**Claim (verbatim).** "Furthermore assuming ρβEJ βC ≪ 1, the Matsubara sum can be discarded as well" (SM VI)

**Internal evidence.** Introduces Eq. S35.

**Literature.** The derivation the SM follows states the condition as rho beta E_J << 1, without beta_C [C-001]. With the paper's numbers that product is 2.2 at G0, above one from 0.46 G0. The condition with beta_C matches the time-scale separation of the quantum Smoluchowski treatment [C-002].

**Alternatives.** The final formula may still hold through the quantum Smoluchowski route [C-002].

**Standard practice.** Name the source of each validity condition (P-14).

**Strongest reading.** The formula is justified under the quantum Smoluchowski condition, not under the perturbative derivation as written.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Say that the range beyond 0.46 G0 rests on [43], or show the Matsubara sum is negligible there.
- **Summary:** The cited derivation has a stricter condition than the one stated.

### D-06: Limit of 15 G0

**Claim (verbatim).** "The second condition, i.e. Eq. (S37), applies only to conductances GN < 15 G0" (SM VI)

**Internal evidence.** Eq. S37: beta E_J 2 pi rho beta_C < 1. With T = 10 mK (beta = 1/0.862 ueV), E_J(G0) = 181 ueV, rho = 0.01043, beta_C(G0) = 1.21e-3: product = 210 x 0.0655 x 1.21e-3 = 0.0167 at G0, rising as G_N^2, so it reaches one at 7.7 G0.

**Literature.** Not needed.

**Alternatives.** A different temperature or E_J would move the limit; none is stated.

**Standard practice.** Derived numbers recompute (P-8).

**Strongest reading.** The condition holds below about 8 G0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S37; SM VI parameters
- **Would settle it:** Give the numbers used.
- **Summary:** The paper's parameters give about 8 G0, not 15.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
