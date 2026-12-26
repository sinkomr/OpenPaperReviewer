# Group E: Theory and comparison

### E-01: Anderson s++

**Check.** Matches established theory [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Fig. 10; C-001
- **Summary:** Established result, reproduced.

### E-02: Nonmagnetic s±

**Check.** In the paper's two-band isotropic model, only interband nonmagnetic scattering gives states, symmetric and inside Δ2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 10k
- **Summary:** Holds in the model for nonmagnetic interband scattering with isotropic gaps.

### E-03: d+id one-sided weight

**Check.** For d+id the on-site anomalous Green function vanishes by angular integration, so particle and hole sectors decouple at r = 0. Cai and Zhang prove the node for single-band chiral states [C-002]. Which sign survives depends on the potential.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 3b
- **Summary:** Follows for intraband scattering from the vanishing local anomalous Green function.

### E-04: Independent of potential form

**Claim (verbatim).** "Importantly, this behavior is independent of the detailed form of the nonmagnetic impurity potential." (p. 7)

**Check.** Fig. 3b (d+id, Vc) and SI Fig. 10(l) show two equal peaks at ±E at the impurity site. With pure interband scattering the bound-state condition is even in Vc, so both signs occur. The one-sidedness holds for intraband-dominated potentials; the paper's fitted potentials give it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b bottom right; SI Fig. 10l
- **Would settle it:** Restate the condition on the potential.
- **Summary:** The paper's own interband d+id calculation gives a symmetric pair at the impurity site.

### E-05: d+id reproduces type I

**Claim (verbatim).** "The background-subtracted local density of states at the impurity center (Fig. 4c) closely reproduces the experimental tunneling spectrum shown in Fig. 2g, including the resonance energies and their relative spectral weights." (p. 7; Fig. 4)

**Internal evidence.** Peak excess above baseline, low : high state, is about 3 in Fig. 2g measured from the off-resonance baseline (2.15 : 0.72) and about 2 from the paper's shaded bases (1.66 : 0.79), against about 1.4 in Fig. 4c (either baseline). Both show the low state stronger. The measured dips and the region between −0.5 and 0 mV differ. The model (circular Fermi surfaces, point potential) also cannot produce the twofold pattern of Fig. 2b,c, which bears on F-02. Fig. 4b takes the 'away' spectrum at 0.4 nm and Fig. 2f at about 0.8 nm.

**Literature.** The one-sided weight agrees with [C-002].

**Alternatives.** Three potentials and DOS asymmetries λ = 0.3, 0.2 (Eq. 25) are free; no fit quality or parameter range is given, and no s-wave mixed-impurity fit is attempted.

**Standard practice.** A stated fit procedure and residuals (P-2).

**Strongest reading.** A d+id model with chosen nonmagnetic potentials gives two positive-bias states near the observed energies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b,c, 2g, 4c, Eqs. (25)–(28)
- **Would settle it:** A fit with residuals, compared with an s-wave mixed potential/exchange fit of equal freedom.
- **Summary:** Energies and the ordering of weights are reproduced with adjusted potentials; the weight ratio and line shape are not closely matched.

### E-06: d+id reproduces type II

**Claim (verbatim).** "The calculated background-subtracted spectrum for the d + id state reproduces both the energy and the pronounced particle-hole asymmetry of the experimental data (Fig. 5g)." (p. 9)

**Check.** The calculated peak (0.42 mV) lies 30–60 µeV above the measured one (0.36–0.39 mV, C-06) and is narrower. The offset is well within the measured peak width (about 0.2 mV), and the one-sided weight is reproduced. The potential is chosen to fit this defect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g
- **Summary:** The plotted calculation matches the measured peak within its width and reproduces the asymmetry.

### E-07: Asymmetric YSR not generic

**Claim (verbatim).** "Although asymmetric YSR resonances are known to exist, as observed for Fe substitution in NbSe2 [47] or Mn adatoms on Nb[46], this behavior does not arise generically." (p. 10)

**Internal evidence.** SI Fig. 11 computes only pure exchange scattering, which in a particle-hole-symmetric model gives equal peaks by construction.

**Literature.** With potential V and exchange J, the phase shifts are tan δ± = πN0(V ± JS/2), the state is at E/Δ = cos(δ+ − δ−), and its particle and hole wave functions carry δ+ and δ− separately [C-001]. Ménard et al. describe their potential as having magnetic and non-magnetic parts [C-009].

**Alternatives (review calculation).** A two-band s++ T-matrix with the paper's gaps and DOS ratio and intraband scattering on FS1, πρU = 1.23, πρJ = 0.93, gives states at ±0.451 meV with weights 5.2 : 1. For states at 0.39 meV the on-site ratio rises continuously from 1 at U = 0: about 3 at πρU = 0.7, 5 at 1.2, 13 at 2 and about 30 at 3.

**Standard practice.** Mixed scattering is the textbook case (P-14).

**Strongest reading.** The paper says (p. 10) that strong asymmetry needs a specific tuning and that all five defects show it. Unequal weight needs only V ≠ 0, and ratios of a few need no fine tuning; a ratio above 10, which the type-II spectrum may require, needs a strong potential. The paper computes no mixed case, so it has not shown how unlikely this is.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001 (Eqs. 6.9, 6.10, 6.16); paper: p. 10, SI Fig. 11
- **Would settle it:** Add s++ and s± calculations with both potential and exchange terms, and state the parameter range that gives the measured ratios.
- **Summary:** No mixed calculation is shown; asymmetry arises for any potential term, and ratios of several need no fine tuning.

### E-08: Asymmetry is intrinsic

**Claim (verbatim).** "strongly suggests that the observed particle-hole asymmetry is an intrinsic consequence of unconventional superconductivity rather than a manifestation of conventional magnetic-impurity physics." (p. 10)

**Internal evidence.** Robust asymmetry across defects is also what moment-carrying defects with potential scattering would give, with sign and size set by V and J.

**Literature.** [C-001].

**Alternatives.** Mixed scattering (E-07) is not excluded; the Kondo test addresses only a Fano line shape (D-01). Normal-state DOS asymmetry alone is addressed in SI Fig. 13.

**Standard practice.** Field dependence or moment identification (P-15).

**Strongest reading.** The asymmetry is not a normal-state or Fano effect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** C-001; paper: SI Figs. 11, 12
- **Would settle it:** Establish the absence of a moment, or compute and exclude mixed scattering.
- **Summary:** Magnetic-plus-potential scatterers of differing strength give the same range of behaviour.

### E-09: Both impurity kinds symmetric in s±

**Claim (verbatim).** "both nonmagnetic and magnetic impurities generate two particle-hole symmetric Imp-BS." (p. 10; SI Figs. 10, 11)

**Check.** In the s± column, nonmagnetic intraband scattering gives no states (10e,h) and magnetic interband scattering gives none (11k). Where states appear they are symmetric.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Figs. 10, 11
- **Summary:** True only for some scattering channels.

### E-10: s± states only below small gap

**Claim (verbatim).** "For an s± superconductor, however, the standard YSR or nonmagnetic Imp-BS energies are expected to lie below the smaller superconducting gap" (p. 10)

**Check.** SI Fig. 11(e), s± with magnetic scattering on FS1, shows peaks near ±0.57 mV, between Δ2 = 0.18 and Δ1 = 0.68 meV; 11(d) shows the same for s++. An intraband moment pair-breaks on its own sheet whatever the relative gap sign [C-001]. The statement holds for nonmagnetic scattering only. The same applies to the p. 8 statement that type II is 'completely incompatible with an s± state'.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. 11(e); C-001
- **Would settle it:** Restrict the statement to nonmagnetic scattering.
- **Summary:** The paper's own s± magnetic calculation shows states between the gaps.

### E-11: Normal-state DOS not the origin

**Check.** Normal-state spectra are flat to within noise, while large λ would be needed. Note that the main d+id fits nonetheless use λ = 0.3 and 0.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 13; Figs. 2h, 5h
- **Summary:** Featureless normal spectra and the model calculation support it over the window measured.

### E-12: s+is unlikely

**Claim (verbatim).** "To date, no experimental evidence for such a double transition has been reported, making this scenario unlikely." (p. 11)

**Check.** Maiti and Chubukov find the s+is state inside the superconducting phase, generically below a first transition [C-010]. No measurement that would detect a second transition is reported for this compound, and the paper says time-reversal breaking has not been probed here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-010
- **Would settle it:** Specific heat or µSR on the same crystals.
- **Summary:** Absence of reports for an unstudied composition is not evidence.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06, E-07, E-10
- Registry changes made in this phase: none
