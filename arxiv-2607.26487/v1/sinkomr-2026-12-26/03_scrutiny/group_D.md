# Phase 3: Group D, ν = 1, loss and mechanism

### D-01: Expected suppression

**Check.** Béri: the conductance with strong spin–orbit scattering "vanishes in the zero temperature, linear response regime" [C-004]. van Ostaay et al. find that with Rashba coupling Andreev reflection in the spin-polarized level vanishes as ε² at low energy [C-005]. Fisher includes phenomenological spin flips, probably spin–orbit mediated, and finds the tunnelling conductance vanishing at low temperature [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004; C-005; C-006
- **Summary:** The sources give low-energy suppression for a single spin-polarized channel; Béri treats spin–orbit coupling explicitly.

### D-02: Map at both fillings

**Check.** Visible in Fig. 4a, with weaker negative regions at ν = 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Both signs are visible in both halves of the map.

### D-03: Andreev reflection at ν = 1

**Claim (verbatim).** "Finally, we observe Andreev reflections in the spin-polarized ν = 1 case" (Abstract)

**Internal evidence.** Deposited data: negative fraction 0.26, 0.22, 0.22, 0.27, 0.43 in the five ranges, mean hole-side magnitude falling from 0.0077 to 0.0023 [C-010].

**Literature.** Negative non-local resistance at ν = 1 was reported for NbN/graphene [C-003].

**Alternatives.** A noise floor explanation is disfavoured at low field, where the hole tail reaches 0.03.

**Standard practice.** No item missing that the claim depends on. (P-3)

**Strongest reading.** Andreev conversion occurs at bulk ν = 1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a,b, S3b; C-010
- **Summary:** Negative spin-up Peh occurs in 22–43% of ν = 1 points across field ranges.

### D-04: Enabled by loss

**Claim (verbatim).** "we observe Andreev reflections in the spin-polarized ν = 1 case, which is enabled by particle loss." (Abstract; pp. 5–6)

**Internal evidence.** For a 2×2 unitary particle-hole symmetric S with det = +1, unitarity gives 2 see* she = 0, so she = 0 (recomputed). The measured signals show a total outgoing weight of a few per cent, so unitarity is strongly broken.

**Literature.** Béri shows dephasing through a voltage probe, a form of non-unitarity, lifts the zero [C-004].

**Alternatives.** Finite temperature or bias: the paper states neither the temperature nor the excitation, so the zero-energy condition is assumed. Extra local channels from doping do not change the number of asymptotic channels.

**Standard practice.** Loss is not varied experimentally (P-3); the argument is theoretical. (P-3, P-11)

**Strongest reading.** Non-unitarity is needed, and loss is its evident source.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (S11); paper: p. 6; C-004
- **Summary:** A lossless single channel forbids zero-energy conversion, and the device is strongly lossy.

### D-05: Similarity of ν = 1 and ν = 2 (experiment)

**Claim (verbatim).** "the distributions for ν = 1 and ν = 2 are nearly identical. They are both asymmetric and decay exponentially on both the electron and hole side." (p. 5; Fig. 4b; conclusion)

**Internal evidence.** Ratio of mean positive Peh, ν = 1 to ν = 2: 0.70, 0.93, 0.66, 0.44, 0.25 from 1.5–1.7 T to 2.3–2.5 T; hole side 0.92, 0.83, 0.49, 0.45, 0.46 (deposited data [C-010]). In the range shown in Fig. 4b the electron-side ratio is 0.70 (95% interval about 0.63–0.80, block resampling of field rows). The paper's own Fig. S3 shows ν = 1 visibly narrower at 2.3–2.5 T.

**Literature.** No outside source bears on it.

**Alternatives.** Different gate windows (37 and 94 points) do not change a scale.

**Standard practice.** State the scales for both fillings in every field range (P-6). (P-6, P-7)

**Strongest reading.** Both fillings give bipolar, exponential-like distributions; hole-side scales are comparable only at 1.5–1.9 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: Fig. S3; C-010
- **Would settle it:** A table of αe and αh at ν = 1 and ν = 2 for all five ranges, with uncertainties.
- **Summary:** Both are two-sided exponentials, but the ν = 1 distribution is narrower, by up to a factor of four.

### D-06: Why the fillings look alike

**Claim (verbatim).** "The presence of one extra channel in the ν = 2 case vs ν = 1 is then insignificant compared to the number of the lossy channels." (p. 6)

**Internal evidence.** The argument predicts that α hardly depends on filling. The measured scales differ by factors of 1.1–4 (D-05).

**Literature.** None.

**Alternatives.** The number of lossy channels, coupling strengths or interface density may differ between fillings.

**Standard practice.** A fit of N or loss at each filling. (P-6)

**Strongest reading.** Loss may reduce the role of the extra channel; it does not make the two fillings equivalent here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 6; paper: Fig. S3; C-010
- **Would settle it:** Fit the model separately at each filling and field and show what N would have to be.
- **Summary:** The explanation predicts matching distributions, which the data do not show at higher fields.

### D-07: Magnon threshold

**Check.** eV = I h/e² = 10 nA × 25.8 kΩ = 258 µV, against gµBB = 232 µeV at 2 T and g = 2, within 11%. [39] gives the threshold |µ| ≥ EZ [C-009]. The line is yellow in the figure and "white" in this sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 4a; C-009
- **Summary:** The threshold matches the Zeeman energy; the inference is hedged as a hint.

### D-08: Doping does not lift the zero

**Check.** Recomputed as in D-04; holds at zero energy for full coherence and the non-topological class.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (S11)
- **Summary:** Local states do not add asymptotic channels, so the 2×2 argument holds.

### D-09: Two interface modes

**Check.** [21] Sec. VI includes Zeeman splitting and finds two spin-split modes per valley, uncoupled without spin–orbit coupling [C-007]. The "even at ν = 1" reading is implicit in its spectrum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** [21] finds both Zeeman-split interface modes in its model without spin–orbit coupling.

### D-10: Mode-coupling picture

**Check.** The picture is compatible with the data and with loss-assisted coupling [C-002], [C-007]. No observable in the paper separates it from other loss-enabled routes; it stands as a proposal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-007; C-002
- **Would settle it:** A calculation or measurement that isolates the second mode.
- **Summary:** A consistent picture that no measurement here tests.

### D-11: Independence of channels

**Claim (verbatim).** "the scattering into the spin-up and the spin-down channels proceed independently, as evidenced by the 2D histograms." (p. 6, Conclusion; Fig. 3b)

**Internal evidence.** Deposited Fig. 3b data: Pearson r = 0.12 (95% interval about 0.08–0.15 with blocks of field rows), Spearman 0.09 [C-010]. The ratio map of Fig. S4c is broad (16th–84th percentile 0.3–1.5 over bins with expected count ≥ 1), which cannot show a correlation of this size.

**Literature.** The simulation gives r = 0.05 [C-011].

**Alternatives.** Residual filter leakage or a common slow factor (loss varying with field) would give positive correlation.

**Standard practice.** A correlation coefficient with an uncertainty (P-2). (P-2)

**Strongest reading.** Nearly independent: less than about 2% of variance shared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, S4; C-010
- **Would settle it:** Quote the correlation coefficient with its interval.
- **Summary:** The channels are weakly but measurably correlated, r ≈ 0.12.

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: D-03, D-04, D-05, D-09
- Registry changes made in this phase: none
