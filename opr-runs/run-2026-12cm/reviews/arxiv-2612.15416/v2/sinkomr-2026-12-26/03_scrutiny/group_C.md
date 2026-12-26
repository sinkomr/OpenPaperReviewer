# Phase 3: Group C, Finite line length

### C-01: Minimum line length

**Claim (verbatim).** "We further establish the minimum heater line length for undistorted phase and amplitude trends, which amounts to approximately ten and four thermal penetration depths, respectively." (Abstract; Table 1; Sec. 4.3; Sec. 5)

**Check.** The reviewer recomputed the membrane case (line source, offsets 15-100 µm, linear fits). Phase: D_φ is within 0.2 % at l/μ = 10, +4 % at 7, so "ten" holds. Amplitude: at l/μ = 4 (400 µm line, offsets 15-100 µm), D_A is 8 % low and D_φ 19 % high (D_A 5-12 % low for a largest offset of 50-200 µm), so four penetration depths does not give an undistorted amplitude trend at a level comparable to the 5 % the paper uses elsewhere; D_A is within about 3 % from 5 upward, with a small opposite-sign bias up to l/μ ≈ 8. Sec. 4.3 itself words the threshold as "strongly affects the amplitude only for l/μ ≲ 4", which is weaker than the abstract. The paper gives no tolerance, and Fig. 4 samples l only at seven values (l/μ = 0.06, 0.2, 0.6, 2, 6, 21, 64 by the reviewer's division), so 10 and 4 cannot be read from it. Offsets up to 100 µm are a stated condition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. 4.3
- **Would settle it:** A table of slope error against l_pu/μ on a fine grid, with a stated tolerance and offset range.
- **Summary:** Ten holds for phase; four is where amplitude is already biased by about 8 %, not undistorted.

### C-02: Design rule explains both membranes

**Claim (verbatim).** "This material-independent design rule quantitatively explains the low-frequency deviations observed on two membranes with very different diffusivities." (Abstract; Sec. 5)

**Check.** The paper compares only thresholds with onsets; it shows no calculation for either membrane (Fig. 4 uses glass properties at 63 Hz). The reviewer's line-source calculation with the stated 400 µm line gives the right direction and onset on Si, but not the full size: at 63 Hz D_A ≈ 16 mm²/s (read 14), at 1.6 kHz 64 (read about 52). On SiNx at 63 Hz (μ = 60 µm, l/μ = 6.6) it gives D_A +3 % and D_φ +5 %, whereas Fig. 3c shows -20 % and +21 %. Two readings remain. A shorter effective line (a lower-intensity or non-uniform part of the line, not measured in the paper) of about 260 µm roughly halves the Si residual (63 Hz-9 kHz), and about 200 µm reproduces SiNx. Or heat loss adds on SiNx: one rate Γ ≈ 78 s⁻¹ follows the four lowest SiNx frequencies more closely than a short line does (figures/sinx_loss_vs_length.png), but cannot act on Si at these frequencies. The data do not decide between them. Narrower statement that stands: finite line length accounts for the onset and direction of the Si deviation, and may account for SiNx if the effective line is well below 400 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. 3c, Sec. 3.1, Sec. 4.3
- **Would settle it:** A measured intensity profile of the line, the calculation overlaid on both data sets, and SiNx at two line lengths or two pressures.
- **Summary:** Direction and onset fit finite length; the stated 400 µm line does not give the measured size, especially on SiNx.

### C-03: Same penetration depth on both membranes

**Claim (verbatim).** "Thus, despite the very different diffusivities, the low frequency artifacts occur at the same 𝜇, indicating that they are related to a fixed length in the experiment." (Sec. 4.2)

**Check.** Read from Figs. 2f and 3c, both splits set in at μ of about 40-50 µm, and at equal μ (45-60 µm) the two membranes agree within the scatter of the Si points. The collapse of D_product on Si occurs only at μ above about 100 µm, which SiNx (largest μ 60 µm) never reaches, so it is not a difference between the two. A heat loss at a fixed rate would not by itself give the Si onset. The inference is worded as an indication and stands. Which length it is, and whether loss adds on SiNx, is judged under C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. 3c
- **Summary:** Onset and size at equal μ agree within the scatter, as a common length would give.

### C-04: Only length ratios matter

**Claim (verbatim).** "For a single isotropic material, and apart from beam-width effects, the response depends only on the ratios 𝑙pu ∕𝜇 and 𝑥0 ∕𝜇." (Sec. 4.3)

**Check.** Dimensionally correct for a semi-infinite body or thin sheet without heat loss. Loss would add Γ/ω, which C-02 considers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 14
- **Summary:** Correct in the lossless case stated.

### C-05: Gold film does not change the transition

**Claim (verbatim).** "the dimensionality transition is nearly unchanged when a 45 nm thick gold transducer is added on top of the bulk glass sample" (Sec. 4.3, Fig. S5)

**Check.** Fig. S5 is missing, so the reviewer recomputed it: phase and ln A slope ratios to a long line differ by at most about 0.01 between bare and Au-coated glass at l/μ from 2 to 17 (63 and 250 Hz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.3
- **Summary:** Reproduced independently.

### C-06: Lower frequency bound

**Claim (verbatim).** "Equivalently, it sets a lower bound on the modulation frequency, 𝑓min ≈ 100 𝐷∕(𝜋𝑙pu 2 )." (Sec. 5)

**Check.** Setting μ = sqrt(D/(πf)) = l/10 gives this. It is the phase criterion; it inherits the offset-range condition of C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 5
- **Summary:** Algebra is correct.

### C-07: Novelty of line-length analysis

**Claim (verbatim).** "To the best of our knowledge, the impact of the heater length has not yet been analyzed in detail for line-heater beam-offset thermoreflectance." (Sec. 4.1)

**Check.** The line-heater papers read [C-001], [C-004] use a long-line treatment and give no such analysis; one web search found none. A hedged statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-004
- **Summary:** Nothing found that contradicts it.

### C-08: Slower amplitude decay

**Claim (verbatim).** "because the heat flow has lower dimensionality, the amplitude decays much more slowly with offset than for a point-like heater" (Sec. 4.3)

**Check.** Follows from the geometric factors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 5, 6
- **Summary:** Standard result.

### C-09: Conclusion inequality

**Claim (verbatim).** "Within the offset range employed here, the phase and amplitude remain undistorted for 𝑙pu ≳ 10 𝜇, and for 𝑙pu ≳ 4 𝜇, the amplitude slope increases strongly." (Sec. 5)

**Check.** The second inequality is reversed relative to Sec. 4.3 and Fig. 4, where the strong increase is for l/μ ≲ 4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 4.3 against Sec. 5
- **Would settle it:** Replace ≳ 4 μ with ≲ 4 μ.
- **Summary:** Sign of the inequality is reversed.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
