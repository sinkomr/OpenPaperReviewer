# Group C: Model and mechanism

### C-01: PM level scheme and cut

**Claim (verbatim).** "The calculated CEF scheme contains four transitions from the ground doublet below 10 meV, two of which lie close to 4.2 meV … and the calculated energy cut at (1, 1/2, 0) closely reproduces the experimental spectrum" (p.4, Fig. 2(d), 2(g))

**Internal evidence.** Levels 2.51, 4.06, 4.44, 6.78 meV. As a check, five doublets at these energies give a specific-heat maximum of 8.5 J mol⁻¹ K⁻¹ at 15.7 K and S = 18.7 J mol⁻¹ K⁻¹ at 80 K, against 9.3 at about 16 K and about 19 measured.

**Literature.** Yang et al. obtain 2.46, 4.09, 4.45, 6.21 meV [C-002].

**Alternatives.** The parameters behind the scheme need not be unique (P-8); the level energies are still supported.

**Standard practice.** Parameters are in the SM, not seen. (P-8, P-9)

**Strongest reading.** As written for the energies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. 2(g); C-002
- **Summary:** Cut matches the data; levels agree with an independent fit and reproduce the heat-capacity maximum.

### C-02: 5 K cut agreement

**Check.** The curve in Fig. 2(e) tracks the data within a few times the error bars. How the field distribution and broadening were chosen is left to the SM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e)
- **Summary:** Curve follows the data; broadening and weights in the calculation are not described.

### C-03: Model reproduces dispersions and splitting

**Claim (verbatim).** "This framework consistently accounts for the observed excitation dispersions and mode splitting" (Abstract)

**Internal evidence.** Peak positions at all three temperatures are reproduced (Figs. 2(d–f), 3). The calculated upper-mode dispersion is 0.15 versus 0.19–0.28 meV observed at 15 K, and 0.30 versus 0.42–0.45 at 5 K (± 0.07 meV); at 15 K, H = 1, Fig. 2(d) shows the calculated peak at 4.30 meV but Fig. 3(a) at about 4.14 (the two use different incident energies and possibly different integration ranges).

**Literature.** [C-001] already reproduced paramagnetic and 0.2 K spectra with an RPA CEF model, including (00l) and (hhl) data.

**Alternatives.** With nine CEF terms, several exchange constants, DM terms and broadening, agreement along one cut is weak evidence that the parameters are right (P-8).

**Standard practice.** Parameter table, fit procedure and more than one direction are expected (P-12). (P-8, P-12)

**Strongest reading.** The model reproduces energies and splitting well and the dispersion semi-quantitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f), Fig. 3; C-001
- **Summary:** Peak positions and splitting are reproduced; dispersion is somewhat underestimated and shown along one direction only.

### C-04: Failure of the fixed-CEF model

**Claim (verbatim).** "A fixed-CEF model based on the PM parameters cannot reproduce the overall hardening in the ordered phases, even when molecular-field-induced splitting and mixing of the Kramers doublets are included" (p.5)

**Internal evidence.** No fixed-CEF spectrum is in the main text. Molecular fields alone harden transitions out of the ground state: a ground doublet split by Δ0 has its lower member lowered by about Δ0/2 (first order). With Δ0 = 0.87 and 2.31 meV (Fig. 2(g)) that is about 0.43 and 1.16 meV, the same size as the observed shifts (lower pair 2.51 → 3.12 meV centroid on the down site, 0.6 meV). This estimate ignores excited-doublet splitting and level mixing, so it does not decide the question.

**Literature.** Lygouras et al. fitted 10 K and 0.2 K spectra together with one Hamiltonian, one CEF parameter set and molecular fields [C-001]. Their set was fitted jointly and is not 'the PM parameters', so this does not strictly contradict the sentence. It was not fitted to the incommensurate phase.

**Alternatives.** A PM-only fit of nine parameters to about three resolved features is not unique (P-8; [C-001] says the same of three perceptible levels); one such set failing does not show that every set fails. The authors may show the comparison in Note 4 of the SM, which was not available.

**Standard practice.** The rejected model should be shown with its goodness of fit, after a joint fit over all temperatures (P-10). (P-3, P-10)

**Strongest reading.** The paper's particular PM parameter set reportedly does not give enough hardening; this cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; C-001
- **Would settle it:** One joint fit of all three temperatures with a single CEF set, shown with χ² beside the two-set fit.
- **Summary:** No fixed-CEF calculation is shown, and earlier work fitted paramagnetic and commensurate data with one CEF set.

### C-05: CEF parameters must change

**Claim (verbatim).** "an effective renormalization of the local CEF environment" (Abstract; p.5)

**Internal evidence.** Four of nine Stevens parameters are given new values in the ordered phases and the spectra are then fitted. That shows such a description works. The need for it rests on C-04, which is not shown, and no parameter values or uncertainties are in the main text.

**Literature.** A single-set description of paramagnetic and commensurate data exists [C-001]. Phase-dependent CEF parameters have precedent, e.g. in NdFeAsO, where a structural change also occurs [C-010].

**Alternatives.** Molecular-field hardening with a jointly fitted CEF set; anisotropic or multipolar two-ion couplings, which in mean field act like changes of B20 and B22; a parameter change that only compensates a non-unique PM solution.

**Standard practice.** P-10 is not met in what can be seen. (P-8, P-10)

**Strongest reading.** In the authors' parametrization, different effective B values in the ordered phases describe the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p.4–5; C-001
- **Would settle it:** The joint single-CEF fit of C-04; uncertainties and correlations of the eight B values.
- **Summary:** A two-set parametrization fits the data, but that a change of CEF parameters is required has not been shown.

### C-06: Itinerant reconstruction as origin

**Claim (verbatim).** "We therefore regard the reconstruction of the itinerant electronic states as a likely microscopic origin of the effective CEF renormalization" (p.5; Abstract)

**Internal evidence.** The support is exclusion of a structural transition (C-07) and the existence of nesting and RKKY-like exchange. No band-structure, point-charge or DFT estimate of the change in Bnm is given. The wording is hedged ('likely') in the body; the abstract states the association without the hedge, and p.2 calls the renormalization 'itinerant-electron-induced'.

**Literature.** ARPES and DFT report a reconstructed Brillouin zone in the ferrimagnetic state [C-004]. The 5 K phase is where the paper locates the change; that study addresses the ferrimagnetic state.

**Alternatives.** Magnetostriction; two-ion quadrupolar coupling; no change at all (C-05).

**Standard practice.** A tier-3 attribution needs an estimate of the size and sign of the effect (P-5). (P-5)

**Strongest reading.** Itinerant states change with magnetic order and could affect the CEF; that they cause the fitted change is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p.5; C-004
- **Would settle it:** DFT or screened point-charge Bnm for paramagnetic and ordered electronic structures, reproducing the signs and sizes of the fitted changes.
- **Summary:** Band reconstruction by magnetic order is documented, but no measurement or calculation links it to the CEF parameters.

### C-07: Magnetoelastic origin excluded

**Claim (verbatim).** "The absence of a crystallographic transition makes a predominantly magnetoelastic origin unlikely" (p.5)

**Internal evidence.** No lattice-parameter, strain or low-temperature structural data are presented.

**Literature.** The structural refinement in the cited work's preprint is at 100 K, above both transitions [C-003]; the published version was not opened.

**Alternatives.** Isostructural magnetostriction.

**Standard practice.** Thermal expansion or magnetostriction measurements. (P-3)

**Strongest reading.** No symmetry-lowering transition has been reported; the size of magnetoelastic effects on the CEF is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-003
- **Would settle it:** Thermal expansion through T2 and T1 with an estimate of its effect on Bnm.
- **Summary:** Magnetostriction can change CEF parameters without a symmetry change, and the cited preprint shows no structural study across the transitions.

### C-08: Minimal four-parameter variation

**Claim (verbatim).** "we find that allowing only B20, B22, B40, and B42 to vary provides the minimal necessary parametrization" (p.5)

**Internal evidence.** Asserted; no fits with one to three varied parameters are shown in the main text.

**Literature.** No outside source bears on this.

**Alternatives.** Other subsets may fit equally well.

**Standard practice.** Model comparison with χ² and parameter count (P-8). (P-8)

**Strongest reading.** Four varied parameters are sufficient in the authors' fit.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** χ² for the alternative subsets.
- **Summary:** No comparison with smaller parameter sets is shown.

### C-09: Two site types explain the splitting

**Claim (verbatim).** "These fields lift the Kramers degeneracy and produce two distinct sets of local CEF levels … Consequently, the CEF-derived spin excitons split into experimentally resolved branches" (p.5)

**Internal evidence.** Site-resolved curves in Fig. 2(f) reproduce the resolved peaks, with some intensity mismatch at 3.9, 4.5 and 5.0 meV.

**Literature.** [C-001] gives the same two-exchange-field explanation.

**Alternatives.** None as natural given the known order.

**Standard practice.** Met. (P-3)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(f), Fig. 3(c); C-001
- **Summary:** Follows from the up-down-down order, matches the data, and agrees with earlier analysis.

### C-10: Origin of the 0.8 and 2.3 meV modes

**Check.** Fig. 2(g) splittings (0.87 and 2.31 meV) sit at the observed modes; [C-001] assigns them the same way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(f); C-001
- **Summary:** Two exchange fields give two ground-doublet splittings, as reported earlier.

### C-11: Unresolved 5 K magnon response

**Claim (verbatim).** "the continuous distribution of ground-doublet splittings gives rise to a broadened magnon response near 1.8 meV; however, its calculated spectral weight is too weak to be resolved experimentally" (p.5, Figs. 2(g), 3(b))

**Internal evidence.** Fig. 2(g) draws a splitting range of about 0.8–1.9 meV; the calculated map in Fig. 3(b) shows no distinct feature.

**Literature.** [C-001], with 3 meV incident energy, sees broad quasielastic intensity extending above 2 meV in this phase.

**Alternatives.** Quasielastic or relaxational response instead of a mode.

**Standard practice.** Show the isolated calculated intensity. (P-8)

**Strongest reading.** The model predicts broad weak low-energy intensity.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.5; Fig. 2(g); C-001
- **Would settle it:** High-resolution low-energy cuts compared with the calculation.
- **Summary:** A prediction stated not to be observable; the calculated weight is not shown separately.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
