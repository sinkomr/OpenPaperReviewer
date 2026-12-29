# Phase 3: Group D, Model and mechanism

### D-01: Ground spin alternates with parity

**Check.** This is the known behaviour of the open S=1 antiferromagnetic chain. Huang et al. state that the sign and strength of the edge exchange are set by chain length [C-002]; Mishra et al. fitted the BLBQ model to these molecules [C-001]; Delgado et al. find the fractional edge spins and a singlet ground state for an even chain [C-007]. At N=3 the two-edge picture is strained: Mishra et al. state that the N=3 zero-bias resonances do not correspond to the emergent S = 1/2 edge states, although the molecule's ground state is still S=1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-007; paper: Supplement S4
- **Summary:** Standard result for open spin-1 chains in the BLBQ model.

### D-02: Two-site model: renormalized Kondo coupling

**Claim (verbatim).** "approaching JK = 0 and JK = 2JK /3 for S = 0 and S = 1 ground states, respectively" (p. 7; Fig. 3c; Eqs. S8-S9)

**Internal evidence.** Recomputed from S8-S9. δE = E_GS + 2∆ - (E_i + ∆) with s = sqrt(J² - J JK + JK²). J→0: δE = 3JK/4. J→+∞: δE→0. J→-∞: δE→JK/2, ratio to 3JK/4 is 2/3. At |J| = JK the ratios are 0.33 (even) and 0.82 (odd), matching Fig. 3c.

**Literature.** A two-impurity model of this kind for triangulene chains on superconductors is used by Huang et al. [C-002]; the single-site superconductor follows von Oppen and Franke [C-003]. Quantum-spin dimers on superconductors are treated in the same approximation by Schmid et al. [C-010].

**Alternatives.** Not applicable.

**Standard practice.** The single-site superconductor neglects Kondo renormalization, which the paper presents as qualitative.

**Strongest reading.** The stated limits are correct for the model. The supplement's explanation that only triplet states with finite Sz couple is not needed for, and does not follow from, the SU(2)-symmetric Hamiltonian; 2/3 follows from projecting each edge spin on the triplet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. S8-S9 recomputed; C-002; C-003
- **Summary:** The limits follow from Eqs. S8-S9.

### D-03: Model reproduces measured binding energies

**Claim (verbatim).** "With these parameters, the model reproduces the experimental evolution well: all odd-length chains host bound YSR states, distributed around the predicted binding energies, while even-length chains show no sub-gap YSR signal" (p. 7; Fig. 3d)

**Internal evidence.** (1) The bands are not computed with the J extracted from the spectra, as the text says. Recomputing Eqs. S8-S9 with JK = 0.4 to 0.8 meV and the BLBQ J of Fig. 3e reproduces the plotted even-N upper edge (0.18 meV at N=12, plotted about 0.175), while the measured J = 0.65 meV would give 0.24 meV. N=14 has no measured J at all. The odd band hardly depends on which J is used, so this matters mainly for even N. (2) The N=11 chain used in Fig. 2 has δE ≈ 0.7 to 0.8 meV (0.8 stated in S2; about 0.74 read from Fig. S2b) against a band of 0.22 to 0.47 meV; reproducing it needs JK ≈ 1.1 to 1.3 meV against the quoted 0.6 ± 0.2. The paper says that a few cases fall outside (Fig. 3 caption), that JK varies from site to site (p. 6) and that the two ends may couple differently (footnote [48]). (3) The odd band is wide (a factor of two), set by the JK interval, so agreement of points within it tests little beyond the scale of JK, which comes from the same kind of measurement. (4) Even-N zeros at N=8, 10 and 12 lie at or below the lower edge; all are below the resolution.

**Literature.** None needed.

**Alternatives.** Any model with an S=1/2-like moment at odd-N ends and JK near 0.6 meV would place points in the band; the data do not separate δE = JK/2 (triplet) from 3JK/4 (free spin) given the JK spread.

**Standard practice.** A test would fit each chain with its own JK, or compare both ends with a measured JK, and report residuals (P-8).

**Defence.** Site-to-site variation of JK, which the paper states, can account for the scatter and for the N=11 outlier. It also means that agreement cannot be tested without a JK for each chain, and the text still presents the comparison as a validation ('We validated this picture', p. 7).

**Strongest reading.** Most odd chains have binding energies of 0.18 to 0.40 meV, the scale expected for JK ≈ 0.6 meV, and short even chains show none; the data do not test the model's J dependence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, 3e; Fig. 2e; Fig. S11; p. 7
- **Would settle it:** Plot the bands with measured J and per-point uncertainties, and measure δE for one chain before and after passivation to test the predicted factor between JK/2 and 3JK/4.
- **Summary:** Qualitative agreement only: the showcase N=11 chain is far outside the band, and the bands use calculated, not measured, J.

### D-04: Spin excitations as independent validation of the mechanism

**Claim (verbatim).** "this alternation arises from the sign and strength of the inter-edge interaction, a mechanism independently validated by extra-gap spin excitations in tunnelling spectra" (Abstract)

**Internal evidence.** The extra-gap steps give an energy |J| at both parities, which confirms an inter-edge coupling that decays with length. Their energies do not carry the sign, but their intensities do: a singlet ground state gives a strong ST step and a triplet ground state a TS step about three times weaker (S4). The data show this alternation plainly, with tall ST peaks at N=4 to 10 even and small TS peaks or shoulders at N=7, 9 and 11 (Figs. S4-S11), and the paper says so (p. 5, p. 9). The ratios are not quantified, and the paper notes that TS is often below one third of ST, which it ascribes to substrate coupling. No temperature or magnetic-field dependence is measured.

**Literature.** Huang et al. state that the sign and strength of the edge exchange are set by chain length [C-002].

**Alternatives.** Not applicable to |J|. For the sign, theory and the intensity alternation are the evidence.

**Standard practice.** A field or temperature dependence, or quantified ST/TS intensity ratios, would test the sign more sharply (P-7); this is an added check, not a missing condition for the claim.

**Strongest reading.** The spectra, independently of the YSR data, confirm the strength of the inter-edge coupling and show the intensity alternation expected from its theoretical sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3e, S3, S5-S13; Supplement S4-S5; C-002
- **Summary:** Excitation energies give the size of J; the ST/TS intensity alternation, shown but not quantified, matches the theoretical sign.

### D-05: Fig. 2 caption: YSR offset from dGSJ

**Check.** Supplement p. 28 gives Ei - EGS = ∆ - 3JK/4, so the offset below ∆ is 3J*K/4. The caption's 'J*K below' should read so.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 28, (Ei(0) − EGS(0)) = ∆ − 3JK/4
- **Summary:** The paper's model gives an offset of 3J*K/4, not J*K.

### D-06: Parity-dependent coupling of edge spins

**Claim (verbatim).** "resolve a parity-dependent coupling of their spin-1/2 edge states to the superconducting condensate by scanning tunnelling spectroscopy" (Abstract)

**Internal evidence.** Odd N=3, 7, 9, 11 and 13 show resolved sub-gap features and even N=4 to 10 show none; ST energies decay smoothly. Fig. S16 removes one spin of an even chain and a YSR state appears. The alternation weakens at N ≥ 12, as the paper says.

**Literature.** Agrees with the length-set sign of the edge exchange and the two-impurity picture of Huang et al. [C-002].

**Alternatives.** Random site-to-site JK: could remove a YSR state on a single chain, not on the alternating sequence of eight and not after passivation.

**Standard practice.** Most lengths are one chain (P-6); N=5 is marginal (B-01).

**Strongest reading.** Within the chains shown, sub-gap states follow chain parity up to N=11.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Figs. S3-S14, S16
- **Summary:** Alternation from N=3 to 11 with a same-chain passivation control, mostly one chain per length.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: splits or merges: none
