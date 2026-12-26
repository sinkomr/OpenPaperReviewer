# Group A: Coupling and sensing principle

### A-01: pseudomagnetic field allows laboratory searches

**Check.** Eq. 1 gives a spin coupling to the axion gradient; independent treatments use the same effective field [C-007, C-008, C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard non-relativistic limit of the derivative coupling.

### A-02: size of the pseudomagnetic field (Eq. 2)

**Claim (verbatim).** "≈ 80 aT × gaee / 7 × 10−9 cos(ma t − va · r + ϕa)" (Eq. 2)

**Internal evidence.** From Eq. 1, H = (g_aee/m_e) S·∇a. The electron Zeeman term is (e/m_e) S·B (g_s = 2). Hence B_ps = g_aee ∇a/e = g_aee v_a √(2ρ_DM)/e. Eq. 2 has an extra 1/(2√2). With ρ_DM = 0.4 GeV/cm³ and v_a = 230 km/s (my assumption; the paper gives neither), g_aee = 7e-9: the expression from Eq. 1 gives 225 aT; 225/(2√2) = 80 aT, the printed number.

**Literature.** Gao et al. write H_a = (g_ae/e)√(2ρ_DM) cos(m_a t) v_a, with no 1/(2√2) [C-007]. Terrano et al. 2019 give a Hamiltonian with the same normalization [C-008]. QUAX writes B_a = (g/2e)∇a [C-010], so a factor 1/2 appears in part of the literature; it does not supply the remaining √2.

**Alternatives.** The √2 could be an rms value, but Eq. 2 is written as the amplitude of a cosine. A different ρ_DM or v_a would change the number but not the prefactor.

**Standard practice.** The normalization, ρ_DM and v_a should be stated and follow from the Lagrangian (P-21).

**Strongest reading.** 80 aT is the value under an unstated convention that is smaller than the paper's own Eq. 1 implies. My order-of-magnitude reconstruction of the limit (about 2.5–3.5e-10 with an 80 aT amplitude, against about 4e-10 plotted) indicates the analysis used this scale. If so, the quoted limits on g_aee are weaker than the data allow, by up to 2.8 (about 1.4 under the QUAX convention, 225/2 against 80 aT).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1, 2; C-007; C-008
- **Would settle it:** A stated derivation of B_ps with ρ_DM, v_a and the averaging convention, and the B_aee actually used in Eq. E2.
- **Summary:** Eq. 2 is 2√2 smaller than the paper's own Lagrangian implies; the limit normalization inherits the factor if used.

### A-03: SQUIDs do not see the pseudofield

**Check.** The pseudofield couples to spin, not to charge currents, so it induces no flux in a superconducting loop [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The coupling is to spin only.

### A-04: ferrite converts the pseudofield with factor G − 1

**Claim (verbatim).** "Electron spins in the MnZn rods can be forced to rotate by the axion field, and generate a real magnetic field Ba = (G − 1)Bps at the center" (p. 2)

**Internal evidence.** Appendix A1 shows it by linearity. An independent check with a demagnetizing factor N and susceptibility χ: a real field gives B/B0 = (1+χ)/(1+Nχ) = G; a field acting only on spins gives (1−N)χ/(1+Nχ) = G − 1. The two agree.

**Literature.** A ferrite responds to an exotic electron-spin coupling as to a weak magnetic field [C-005]; Gao et al. develop the same idea [C-007].

**Alternatives.** Orbital magnetization would not respond; in a MnZn ferrite it is expected to be small (not quantified in the paper).

**Standard practice.** Met, given G.

**Strongest reading.** As written, conditional on the finite-element value of G (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from linear magnetostatics.

### A-05: superconducting shields do not screen the signal

**Check.** Kimball et al. conclude that superconducting shields have no effect on the sensitivity to an exotic spin coupling, while soft ferromagnetic shields can respond [C-005]. The other three citations were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by the cited shielding analysis.

### A-06: novelty of the hybrid magnetometer

**Claim (verbatim).** "In this work, a novel superconductor-spin hybrid magnetometer was proposed and realized to search for axion dark matter." (p. 2)

**Internal evidence.** The device is shown (Fig. 1) and was operated.

**Literature.** Using a ferrite flux concentrator to turn an exotic electron-spin field into a measurable magnetic field was raised by Kimball et al. (cited, for shielding only) [C-005] and developed by Gao et al. in 2025 (not cited) [C-007]. SHAFT combined permeable cores and SQUIDs for the axion–photon coupling [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Prior proposals of the principle are cited when novelty is claimed.

**Strongest reading.** A first realization, as far as the sources opened show, of a previously proposed principle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-007
- **Would settle it:** Citation of the prior proposals and a statement of what is new.
- **Summary:** Realized, but the concentrator principle was proposed earlier.

### A-07: axion and muon g−2

**Claim (verbatim).** "recently proposed to contribute to the muon anomalous magnetic moment [14–16]." (p. 1)

**Internal evidence.** Asserted.

**Literature.** [16] is an NA64 search for a semi-visible dark photon as an explanation of g−2, with a re-analysis touching axion-like particles [C-004]; it does not propose that this axion contributes. [14] and [15] are the 1977 Peccei–Quinn papers on CP conservation; their abstracts do not mention the muon moment [C-016, C-017].

**Alternatives.** Not applicable.

**Standard practice.** Cite a work that makes the proposal.

**Strongest reading.** Axion-like particles have been discussed in the g−2 context; these citations do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-016; C-017
- **Would settle it:** A reference proposing an axion contribution to g−2.
- **Summary:** The cited works do not make the proposal attributed to them.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
