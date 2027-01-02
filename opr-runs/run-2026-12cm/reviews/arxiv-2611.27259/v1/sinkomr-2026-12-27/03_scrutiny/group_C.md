# Phase 3: Group C, Network quantities

### C-01: Crosslink density from slope

**Check.** For pure PDMS, 4470 Pa/K / (3 x 1.381e-23 J/K) = 1.08e26 m^-3 = 0.108 nm^-3, as plotted. The result is model-dependent (a phantom model gives a different prefactor), which "effective" covers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard affine relation; the arithmetic reproduces the plotted values.

### C-02: Density rises then saturates

**Check.** ζe is dE/dT divided by a constant, so this follows B-05. The two series agree within bars of 0.006-0.027 nm^-3. The physical reading as a strand density carries the caveat of B-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3a shows both series on one saturating trend within the bars.

### C-03: Mesh size trend

**Check.** The trend follows from Eqs. 6-7 and C-02; the absolute values are judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from ξ ∝ (ρpn/ζe)^(1/2).

### C-04: Mesh size values

**Claim (verbatim).** "where l (= 1.64 Å) is the segmental length, Cn (≈ 6.8) is Flory’s characteristic ratio for PDMS, and M0 (= 74.15 g/mol) is the molecular weight of the dimethylsiloxane repeat unit" (Eq. 7, p. 4; Fig. 3b)

**Internal evidence.** Pure PDMS: Me = 1.03e6 g/m^3 x 6.022e23 / 1.079e26 m^-3 = 5.75e3 g/mol; Me/M0 = 77.5; ξ = 0.164 nm x (6.8 x 77.5)^(1/2) = 3.76 nm. Fig. 3b: 6.72 nm (ratio 1.79). The plotted values are reproduced with a length of 0.29 nm and ρ = 1.05 (pure 6.72; SiO2 6.54%: 4.98 nm). Counting two Si-O bonds per repeat unit would give 3.76 x 2^(1/2) = 5.3 nm, still not 6.7.

**Literature.** Not needed: recomputed from the paper.

**Alternatives.** A different segment length or definition than stated; none is given.

**Standard practice.** Equations and constants must reproduce the plotted values (P-8).

**Strongest reading.** The relative trend of ξe is right; its absolute scale does not follow from what is stated. A constant factor leaves the decrease and plateau, the only mesh-size result the Conclusions state, unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 6-7, Fig. 3b
- **Would settle it:** State the length actually used and recompute Figs. 3b and 4d.
- **Summary:** Eq. 7 with these constants gives 3.8 nm for pure PDMS; Fig. 3b plots 6.7 nm.

### C-05: Not nanoparticle-specific

**Claim (verbatim).** "data from both nanocomposite systems overlap, indicating that the results are governed by particle-induced conformational alterations at the interphase, rather than being nanoparticle-specific." (Results, p. 4)

**Internal evidence.** ζe and ξe overlap (bars often ±10-15%). But E at 0.8% SiO2 is 2.74 MPa against about 1.9 for TiO2, and EU differs (0.59 vs about 0.03 MPa). No measurement probes chain conformation.

**Literature.** None needed.

**Alternatives.** Common effects of graft chains or of processing on cure; scatter too large to resolve a difference.

**Standard practice.** A test that separates interphase from cure chemistry, such as free graft chains without particles (P-4).

**Strongest reading.** The T-dependent part of E does not differ detectably between the two fillers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3, Fig. 5c
- **Would settle it:** Controls with free grafted-chain additive and bare particles; smaller slope errors.
- **Summary:** The slopes overlap within wide bars, but the moduli of the two systems differ strongly at equal loading.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
