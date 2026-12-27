# Reference [8] and [43]: Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980)

**Why it is on the reading list.** High priority in Phase 1 | main outside support for claim F-06 | the WAL analysis in D-01, D-02, D-03 and D-05 rests on it. [8] and [43] are the same paper, listed twice.

## 1. Record

Record check: matches in Phase 1 (01_checklist_and_references.md, row "[8] and [43]": the DOI doi:10.1143/PTP.63.707 resolves to "Spin-Orbit Interaction and Magnetoresistance in the Two Dimensional Random System"). This run did not repeat it: the DOI link returned only a redirect to academic.oup.com, which the session's network blocks, so no record from the publisher was read here.
Notices on the source: Could not access (publisher page not reachable). None found in Phase 1.

## 2. Access

Level reached: none. Read at: nowhere. doi.org answered with a redirect to https://academic.oup.com/ptp/article-lookup/doi/10.1143/PTP.63.707; the proxy refused that host (HTTP 403) and the WebFetch tool could not resolve it. No abstract, full text or publisher metadata was opened in this run. academic.oup.com has to be allowed in the session's network settings for a re-check.

## 3. What the source reports

Could not access, so none of the following was checked in this run:
- System, material or population: Could not access
- Method: Could not access
- Conditions or regime (dimensionality, field range relative to the characteristic fields, elastic and spin-orbit scattering regime, non-superconducting disordered films): Could not access
- Main results (the form of the magnetoconductance, the sign and value of the prefactor per coherent channel in the weak-antilocalization limit): Could not access
- Limitations its authors state, including anything on use above Tc: Could not access
- Whether the source defines the phase-coherence length and gives l_phi = sqrt(D tau_phi): Could not access

Supporting quotation: none. No source text was read.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 1, introduction | "the Hikami-Larkin-Nagaoka (HLN) formalism [8] is conventionally invoked to describe the low-field magnetoconductance (MC) cusp" | F-06, D-01 |
| p. 4, Eq. (9) | "The WAL contribution is described by the HLN model [43]": dG_WAL(B) = -(alpha' e^2/(pi h)) [ln(h/(8 pi B e l_phi^2)) - psi(1/2 + h/(8 pi B e l_phi^2))], with alpha' "a dimensionless prefactor that characterizes the number of coherent transport channels" | D-01, D-02, D-03, D-05, F-06 |
| p. 6, Eq. (18) | l_phi = sqrt(D tau_phi), "from [43, 4]" | D-02 (fit parameters), C-02 |
| p. 5, Fig. 2(e-g) text | alpha' of 0.85 at 82 K and 0.15 at 90 K "consistent with transport dominated by weak antilocalization" | D-01, D-03 |

## 5. Alignment

Items that cannot be judged without the source are marked Could not access. One item can be judged from the paper alone.

- Same system, material or population? Could not access. The paper applies the formula to superconducting BSCCO films above Tc, near an SF-dominated window. Whether the source covers superconductors above Tc is not known from this run.
- Same regime (temperature, scale, geometry, dose, population)? Could not access (source's field range and scattering conditions not read). The paper fits over a field window of -0.8 to +0.8 T.
- Same quantity? Could not access. From the paper alone: the digamma bracket in Eq. (9), ln(x) - psi(1/2 + x) with x = h/(8 pi B e l_phi^2), is negative for every x > 0 (checked numerically in this run: -2.69 at x = 0.01, -0.76 at 0.1, -0.036 at 1, -4.2e-4 at 10, -4e-6 at 100). With the printed leading minus sign and a positive alpha', Eq. (9) therefore gives a positive dG that grows with field, not a negative cusp. The paper's data in Fig. 2 and S2 to S6 are negative (dG about -2.6 uS at 0.8 T in Fig. S6). A negative cusp requires either a negative alpha' or the opposite overall sign. This is a sign-convention inconsistency inside the paper (as already recorded as Q-9 in 00_extraction.md). It does not depend on what the source says, but whether the source's own form has the paper's sign was not checked.
- Experiment or theory, and does the paper treat it as the right one? The source is a theory paper for disordered, non-superconducting two-dimensional systems with spin-orbit scattering (title as recorded in Phase 1; its stated conditions were not read). The paper treats it as the right description of a "WAL-like" feature in a superconducting film, and itself adds that "we refer to this feature as WAL-like and to HLN as the functional form that describes it".
- Does the source report the opposite, or a null result? Could not access.

## 6. Citation verdict

Could not access. The publisher page was blocked, so neither the form of the HLN expression, the sign and size of the prefactor, its stated regime, nor the definition of the phase-coherence length could be read.

## 7. Consequence

No Phase 3 verdict changes. The sign mismatch of Eq. (9) is from the paper alone and is not based on this source. D-01, D-02, D-03, D-05 and F-06 keep their Phase 3 confidence; where they depend on "HLN applies to this regime" the review's confidence should stay at the level set without the source. Items to check once the source is reachable: the prefactor per channel and its sign for weak antilocalization, the validity field range, the dimensionality and scattering conditions, any statement on superconductors, and where l_phi is defined.

Citation id in the citations table: C-002
