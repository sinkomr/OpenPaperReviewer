# Group E: Comparison, mechanism and significance

### E-01: Shared ap window, different c

**Claim (verbatim).** "unlike in pressurized crystals, the superconducting window in epitaxial films diverges significantly in the out-of-plane parameter 𝒄 (or 𝒄/𝒂𝒑 ratio) but remains consistent with the bulk regarding the in-plane parameter 𝒂𝒑" (Abstract)

Film points lie at c > 20.47 Å and bulk superconducting points at c < 20.14 Å, with overlapping ap near 3.75 Å. Literature values were not re-derived here. The same contrast was noted earlier for LaAlO3 films [C-009].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f; C-009
- **Summary:** Superconducting films have elongated c, pressurised bulk has contracted c, and both occur at small ap.

### E-02: Universal ap regime

**Claim (verbatim).** "This establishes a universal in-plane parameter regime (ap < 3.79 Å) within which robust high-Tc superconductivity emerges, irrespective of whether the lattice compression is driven by hydrostatic pressure or epitaxial strain." (p. 8)

Fig. 4d has bulk points near 3.76–3.79 Å with Tc = 0 to about 30 K, and film points near 3.79 Å at 0 and 15 K. High Tc (≳40 K) occurs only below about 3.775 Å. Superconducting data in this plot do not extend above about 3.79 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** State ap < 3.79 Å as necessary in these data, not sufficient for high Tc.
- **Summary:** Points just inside ap < 3.79 Å include Tc from 0 to about 30 K, so the bound is not a regime of robust high Tc.

### E-03: Structural origin of opposite Hall signs

**Claim (verbatim).** "providing a structural origin for the opposite Hall coefficients discussed above" (p. 8-9)

Films and pressurised bulk differ in c, and also in oxygen content, rare earth, thickness, pressure and interface. Within the paper, the LaAlO3 film (c = 20.54 Å, elongated relative to pressurised bulk) has positive RH like the bulk, so elongated c does not by itself give negative RH. RH also changes with oxygen content at fixed substrate [C-005].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,e; C-005; C-009
- **Would settle it:** Vary c at fixed ap and oxygen content and measure RH.
- **Summary:** A correlation of two differences is offered as an origin; no test, and oxygen content is a competing cause.

### E-04: What the DFT reference says

**Claim (verbatim).** "recent DFT calculations45 suggest that conventional Fermi surface topology alone cannot explain these contrasting Hall coefficients, highlighting the need for further theoretical investigation into the role of electronic correlation effects" (p. 9)

Both arXiv versions of reference 45 were read [C-001]. It computes RH from band structures and a uniform scattering rate, attributes the substrate dependence to the appearance or disappearance of the γ pocket, and states that the results are consistent with ARPES and Hall measurements. It does not discuss the Hall coefficient of bulk crystals, does not say Fermi-surface topology is insufficient, and does not call for correlation effects (its only remarks on correlation concern the DFT method, a caveat the authors might cite, which says nothing about the Hall contrast). It also computes negative RH for LaAlO3, where this paper's LaAlO3 film has positive RH, which is not mentioned.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Quote the passage of reference 45 meant, or remove the attribution.
- **Summary:** Reference 45 explains the thin-film Hall sign by Fermi-surface changes and says nothing about correlations or bulk Hall data.

### E-05: Jahn–Teller distortion under strain

**Claim (verbatim).** "both strain and high pressure straighten Ni‑O‑Ni bond angles and suppress local Jahn‑Teller octahedral distortions" (p. 9)

Reference 45 states that biaxial compressive strain elongates the outer apical Ni–O bond so that the Jahn–Teller splitting is strongly enhanced [C-001]: the opposite of 'suppress' for strain. Its bulk calculation finds only that the JT enhancement under pressure is weakened relative to strain, not that pressure suppresses the distortion. Reading 'distortion' as octahedral tilt would be covered by the bond-angle clause, not by these words. Reference 52 supports straightening of Ni–O–Ni angles under compressive strain and says nothing about Jahn–Teller distortion [C-011]. The mechanism paragraph that follows builds on this.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-011
- **Would settle it:** Replace with what the sources report.
- **Summary:** Reference 45 reports that compressive strain strongly enhances the Jahn–Teller splitting; reference 52 supports only the bond-angle part.

### E-06: Both emerge from SDW suppression

**Claim (verbatim).** "while superconductivity in both systems emerges from the suppression of spin-density waves (SDW)" (Abstract; p. 9-10)

No measurement of magnetic order is in the paper, although the conclusion says its comparison with bulk data 'supports' this (p. 10); the comparison is of lattice constants. Reference 12 finds SDW order 'seems more vital' than structure for bulk [C-014]; reference 51 reports SDW melting as a prerequisite in films [C-015]; reference 54 finds superconducting film regions SDW-free [C-016]. Established: superconductivity coexists with loss of SDW order in the reported systems. 'Emerges from' is a hypothesis, and not tested here.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-014; C-015; C-016; paper: whole text
- **Would settle it:** Resonant x-ray or muon measurements of SDW order on these films.
- **Summary:** Literature links SDW loss with superconductivity; the paper measures no SDW and cannot support the causal statement or its own comparison.

### E-07: Correlation landscape as the true driver

**Claim (verbatim).** "both tuning strategies effectively modulate the underlying correlation landscape—the true driver of superconductivity—transcending the constraints of specific Fermi surface topologies" (Abstract)

**Internal evidence.** The data are lattice constants, ρ(T) and RH. None measures correlation strength, effective mass or Fermi surface, and nothing connects any of these to pairing. The discussion words it as 'might primarily modulate' (p. 9); the abstract states it as established. **Literature.** The one theory source cited for it does not say it and explains the thin-film Hall signs by band structure (E-04). **Authors' best reply.** The discussion is hedged and names STM and ARPES as future probes (p. 10); the abstract and summary are not hedged. **Alternatives.** Oxygen content, carrier balance in a multiband metal and interlayer coupling each account for a Hall-sign difference without correlations as driver. **Standard practice.** A tier-3 mechanism claim needs a probe of the proposed cause (P-7). **Strongest reading.** None narrower that still concerns the driver of superconductivity: the statement is a proposal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: abstract, p. 9; no correlation-sensitive measurement; C-001
- **Would settle it:** A measurement of correlation strength (mass renormalisation, spectroscopy) across the series, with Tc, at matched oxygen content.
- **Summary:** No quantity measuring correlation strength or Fermi surface is measured; a Hall sign cannot establish the driver of pairing.

### E-08: Modulates Fermi surface and correlations

**Claim (verbatim).** "we establish a robust paradigm whereby in-plane biaxial strain modulates both Fermi surface topology and electronic correlations" (p. 10)

A Hall-sign change does not determine topology in a multiband metal, and the exponent n does not measure correlation strength. Cited theory and spectroscopy [C-001, C-017] indicate that strain changes band structure and spin excitations, but the claim is that this work establishes it. This conclusion also sits awkwardly with the abstract's 'transcending' Fermi-surface topology.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** ARPES or quantum oscillations and a mass measurement across the series.
- **Summary:** Neither Fermi-surface topology nor correlation strength is measured.

### E-09: Interlayer coupling despite c expansion

**Check.** Reference 50 reports this for La3Ni2O7 on SrLaAlO4 (−2%) [C-017], not for −2.14% or La2PrNi2O7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reference 50 reports a larger bandwidth and enhanced interlayer exchange on SrLaAlO4.

### E-10: Optimal regime from extreme strain

**Claim (verbatim).** "extreme biaxial strain not only mimics the magnetic suppression of high pressure but also creates a uniquely coherent structural and electronic regime inherently optimized for robust 60 K superconductivity in nickelate films" (p. 9)

One representative film each gives 60 K (NdAlO3) and 56 K (SrLaAlO4), within the breadth of the dρ/dT minimum. A published SrLaAlO4 study reports about 63 K [C-004]. 'Uniquely' and 'optimized' are not supported; magnetic suppression is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d; ED Fig. 10; C-004
- **Would settle it:** Statistics of Tc on NdAlO3 against SrLaAlO4 at optimised oxygen content.
- **Summary:** NdAlO3 (60 K) is not shown to beat SrLaAlO4: 56 K here and about 63 K elsewhere.

### E-11: Strange metal not required

**Claim (verbatim).** "T‑linear strange‑metal transport is not a prerequisite for high‑Tc superconductivity in nickelate films" (p. 9-10)

One counterexample suffices for 'not a prerequisite', within the onset criterion used. It does not show that exponent and Tc are unrelated; reference 19 reports near-linear ρ in its highest-Tc films [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d; ED Fig. 10; C-002
- **Summary:** Films with onset near 60 K and super-linear ρ(T) above it are a counterexample.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
