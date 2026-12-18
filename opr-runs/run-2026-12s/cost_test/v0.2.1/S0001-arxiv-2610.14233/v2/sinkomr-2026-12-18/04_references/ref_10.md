# Reference [10]: Hikami, Larkin and Nagaoka, Prog. Theor. Phys. 63, 707 (1980)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the method used for a headline claim

## 1. Record

Record check: matches. Crossref (api.crossref.org, fetched in this run) gives "Spin-Orbit Interaction and Magnetoresistance in the Two Dimensional Random System", Progress of Theoretical Physics 63(2), 707-710, issued 1 Feb 1980, authors Hikami, Larkin, Nagaoka. This agrees with the paper's reference [10] (volume, page, year) and with doi:10.1143/ptp.63.707.
Notices on the source: none found (Crossref returned no update-to or relation field; no other check was possible).

## 2. Access

Level reached: abstract (the abstract text as held in the OpenAlex record; the paper's PDF was not read). Read at: https://api.openalex.org/works/doi:10.1143/ptp.63.707 (record states open-access status "bronze", with a PDF at academic.oup.com, but the session's network refused academic.oup.com and doi.org, so that PDF could not be fetched). No full text was opened. Everything below under "formula" and "validity" that is not in the abstract is from recall of the HLN literature and is UNVERIFIED.

## 3. What the source reports

- System, material or population: two-dimensional disordered (random-potential) electron system; the abstract mentions MOSFET inversion-layer magnetoresistance data.
- Method: renormalization-group treatment of localization with spin-orbit scattering (per abstract).
- Conditions or regime: not stated in the abstract. From recall only (unverified): diffusive 2D, field small compared with the transport field B_tr = hbar/(2 e l_e^2), no further assumption on the ratio of L_so to L_phi beyond the three limiting cases (no spin-orbit; strong spin-orbit; magnetic scattering).
- Main results (abstract): "localization behaviors are classified three different types depending on symmetry". Recalled, unverified: the magnetoconductance is the sum of ψ-function terms in the fields B_phi, B_so, B_e; in the strong spin-orbit limit (L_so << L_phi) it reduces to one term with the prefactor alpha = -1/2 in units of e^2/(pi h) (conventional form Delta-sigma = alpha e^2/(pi h)[ψ(1/2 + B_phi/B) - ln(B_phi/B)], alpha = +1/2 for weak localization and -1/2 for weak antilocalization). Under that convention, the paper's Eq. 1, written with an explicit minus sign and alpha = +0.5 per channel, has the same sign and magnitude. This match is a judgement from recall, not from the source text. The recalled prefactor e^2/(pi h) = e^2/(2 pi^2 hbar) is the spin-degenerate single-channel value; I could not check from the source what degeneracy it assumes.
- Limitations its authors state: not available at this access level.

Supporting quotation: "localization behaviors are classified three different types depending on symmetry" (abstract, as given in the OpenAlex record).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Analysis of the magnetoconductance using the Hikami-Larkin-Nagaoka (HLN) model [10] enables the extraction of key transport parameters, including the phase coherence length and the number of coherent conduction channels" (Introduction, p. 3) | HLN gives L_phi and a channel count | C-02 |
| "interpreted in the framework of the WAL theory developed by Hikami, Larkin and Nagaoka (HLN Model) [10,59] commonly applied to describe quantum corrections to conductivity from topological surface states [18,60]" (Results, p. 8) | Eq. 1 (alpha, psi, L_phi) is the HLN model | C-02 |
| "The strong spin orbit interaction requires that the phase coherence length L_phi and L_SO satisfy the condition L_phi >> L_SO across the entire measurement range [10,67]" (Results, p. 10) | strong spin-orbit regime requires L_phi >> L_so | D-04, D-05 |
| Eq. 2 and "beta = beta_q + beta_c ... a quadratic correction [59]" (Results, p. 8-9) | quantum part of beta in terms of B_so, B_e, B_phi (cited to [59], not [10]) | D-04 |

## 5. Alignment

- Same system, material or population? No. HLN concerns a generic 2D disordered electron gas (metal films, MOSFET inversion layers); it is not about topological surface states, which the paper's own text acknowledges by calling the application "commonly applied" ([18,60]).
- Same regime? Cannot be checked against the source text. Using the formulae as recalled: the paper's own numbers give B_tr = hbar/(2 e l_e^2) = 4.5 T for l_e = 8.5 nm (my arithmetic; the paper says 4-5 T). The fit range of 2 T is therefore about 0.4-0.5 of B_tr, not far below it. The characteristic fields implied by L_so = 11-17 nm are B_so = hbar/(4 e L_so^2) = 0.6 to 1.4 T, and B_e = hbar/(4 e l_e^2) = B_tr/2 = 2.3 T (l_e = 8.5 nm), so the 2 T fit range extends above B_so and up to about B_e, where the beta B^2 terms matter and the fit is sensitive to them. The ratio L_so/l_e is about 1.2 to 2.1 (11-17 nm over 8-9 nm), so the diffusive-spin-orbit condition l_e << L_so, as I recall it, is at best marginal. Also the paper's thickness (50 nm nominal) is comparable to L_phi (43-134 nm), so strict 2D is not guaranteed (see ref_64). None of this is established from the source itself.
- Same quantity? Yes in kind (magnetoconductance, L_phi, spin-orbit length); the paper reads "2 alpha" as a count of channels, which is the paper's interpretation, not an HLN result (recalled: HLN's alpha is a prefactor fixed by symmetry class, with 1/2 per spin-degenerate set of coherent channels; counting Dirac valleys is an extension [18,61,65,66]).
- Experiment or theory, and does the paper treat it as the right one? Theory, treated as the right one.
- Does the source report the opposite, or a null result? Not at this access level.

## 6. Citation verdict

Could not access. Only the abstract was read; it does not settle the formula, the sign, the validity range or the strong spin-orbit prefactor. The abstract is consistent with the paper's use (a 2D spin-orbit localization theory) and nothing in it contradicts the paper.

## 7. Consequence

None made. What would matter if the full text were read: C-02 (HLN applied in the strong-spin-orbit limit) and D-04/D-05 (L_so of 11-17 nm, L_phi >> L_so) depend on the validity conditions, and my arithmetic shows the paper's field range (2 T) is 40-50 percent of its own B_tr and L_so/l_e is only about 1.2-2. These are checks anyone can do from the paper's own numbers; they should be framed as a caveat on the paper's use (likely Major or Minor, a Phase 3 judgement), not as a finding from [10].

Citation id in the citations table: C-014
