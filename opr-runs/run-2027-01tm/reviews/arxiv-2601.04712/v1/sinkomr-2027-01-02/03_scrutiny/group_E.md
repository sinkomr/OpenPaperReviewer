# Scrutiny, group E: Interpretation, band structure and data

### E-01: Multigap superconductivity

**Claim (verbatim).** "our results strongly support a multiband superconductivity in PdTe" (Summary; Title; Abstract)

**Internal evidence.** Contacts #2, #3 and #9 are clearly better fitted with two gaps (C-02, D-06). The heat-capacity leg fails as presented (B-02 to B-04).

**Literature.** Independent support: thermal conductivity [C-004] and two-band heat capacity [C-002]; several Fermi sheets exist in calculation.

**Alternatives.** One anisotropic gap; contacts sampling different local Tc.

**Standard practice.** Anisotropic alternative and fit uncertainties (P-7).

**Strongest reading.** PdTe’s spectra show more than one gap scale, consistent with earlier multigap reports.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-004; C-002
- **Would settle it:** Directional PCS or STS on oriented surfaces with an anisotropic-gap comparison.
- **Summary:** Some spectra need two gap scales or an anisotropic gap; the heat-capacity support does not hold as shown.

### E-02: Nodeless gap

**Claim (verbatim).** "our point-contact results seem to favor a nodeless multigap superconductivity" (Discussion; Title)

**Internal evidence.** Only s-wave BTK is fitted. A simple 2D d-wave BTK fit (angle-averaged, contact angle, Δ, Γ, Z free) gives rms 0.0089 on #1 (s-wave 0.0096) and 0.0076 on #3 (single s 0.0145, two s 0.0061); it does worse on #2, #4, #5, #9. This is a toy check, not evidence for nodes.

**Literature.** Thermal conductivity [C-004] supports nodeless gaps; ARPES [C-001] and heat capacity [C-003] report bulk nodes.

**Alternatives.** Nodal gaps (p- or d-like) with contacts in various directions.

**Standard practice.** Fit and compare nodal forms; directional contacts (P-7).

**Strongest reading.** The data are compatible with fully gapped s-wave forms and show no zero-bias anomaly typical of sign-changing gaps probed along suitable directions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results; C-011; C-004
- **Would settle it:** Nodal-model fits to all spectra, and in particular to the low-bias region at the lowest temperature on oriented surfaces.
- **Summary:** s-wave forms describe the spectra, but no nodal model was tried and some single spectra fit a d-wave form comparably.

### E-03: Weak interband scattering

**Claim (verbatim).** "suggesting the larger gap ∆L with 2∆L =3.7 kB Tc and the smaller gap ∆S yielding 2∆S =1.1-2.2 kB Tc with a weak interband scattering" (Abstract; Results; Summary)

**Internal evidence.** The blue curve in Fig. 3(c) is labelled with no parameters. The text’s mechanism is pairing between bands (Suhl, Matthias, Walker, ref. [32]), which it calls scattering; impurity interband scattering is a different effect.

**Literature.** Kogan et al. [C-006] treat interband coupling and interband impurity scattering separately. Ref. [32] was not accessible [C-009].

**Alternatives.** D-03 ambiguity; local Tc variation.

**Standard practice.** State the coupling matrix or scattering rate and fit it (P-11).

**Strongest reading.** The small-gap behaviour is consistent with weak interband coupling, but the abstract’s scattering rate or coupling is not quantified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c), 4(d); C-006
- **Would settle it:** A two-band self-consistent fit with quoted couplings.
- **Summary:** The small gap’s deviation from BCS supports the hedged suggestion, but no coupling model or parameters are given.

### E-04: Variation explained by Fermi-surface anisotropy

**Claim (verbatim).** "The variations of conductance spectra among diﬀerent contacts are proposed to be caused by the anisotropy of Fermi surface topology associated with diﬀerent gaps." (Abstract; Discussion; Summary)

**Internal evidence.** The paper says crystal directions are random and not identified, and calls for further study. So no correlation of spectra with direction exists. The supporting band-character argument fails (E-08).

**Literature.** MgB2 shows such directional variation [C-007].

**Alternatives.** Surface degradation or local Tc variation; contact-dependent Γ and Z with fit degeneracy (C-03).

**Standard practice.** Directional contacts (P-7).

**Strongest reading.** Anisotropy could cause the variation. The paper states the orientation caveat; it does not cover the quasi-2D premise of the proposed mechanism (E-08).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Method, Discussion
- **Would settle it:** PCS on oriented facets.
- **Summary:** One possible explanation; orientations are unknown and other causes are not tested.

### E-05: MgB2 directional analogy

**Check.** Daghero and Gonnelli [C-007] review the directional two-gap spectra of MgB2, including the cited group’s work. Refs [33–35] themselves were checked as records only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Directional variation of MgB2 point-contact spectra is established and reviewed.

### E-06: Four bands cross the Fermi level

**Check.** The deposited EIGENVAL has four band pairs crossing the Fermi level; Chapai et al. [C-002] report four. Ref. [26] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The deposited eigenvalues have four doubly degenerate bands crossing, as ref. [29] reports.

### E-07: Density-of-states shares

**Check.** From the deposited dense-mesh eigenvalues (EF set by electron count, Gaussian widths 0.02–0.1 eV), the two largest band pairs carry 66–73% and 23–27% of N(EF); the others under 4% each. The paper’s figures are reproduced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the deposited eigenvalues: 66–73% and 23–27%.

### E-08: α band is quasi-two-dimensional

**Claim (verbatim).** "Our calculations support that the α band in PdTe shows a quasi-two-dimensional nature, reminiscent of the σ band in MgB2" (Discussion)

**Internal evidence.** For k-columns near EF, the median range of E along kz is 0.92 eV for the 71% pair and 0.93 eV for the 23% pair (10–90%: 0.76–1.87 eV). The 71% pair crosses EF along kz in 59% of (kx,ky) columns, against 28% for the 23% pair. A quasi-2D sheet has weak kz dispersion and rarely crosses along kz. Velocity averages on the dense mesh give ⟨vz²⟩/⟨vx²⟩ ≈ 2 for the 71% pair. The identification of “α” with the largest-share pair follows the paper’s 72%.

**Literature.** Not applicable.

**Alternatives.** The paper may mean a particular sheet section; it shows no Fermi surface in the text.

**Standard practice.** Show the Fermi surface and velocity anisotropy (P-5).

**Strongest reading.** The α band carries most of the density of states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-011
- **Would settle it:** Fermi-surface plot and ⟨vz²⟩/⟨vx²⟩ per sheet.
- **Summary:** In the deposited eigenvalues the dominant band disperses about 0.9 eV along kz, like the second band, and often crosses EF along kz.

### E-09: Band assignment of the two gaps

**Claim (verbatim).** "These results are compatible with our speculations that the larger gap ∆L may originate from the α band in PdTe" (Discussion)

**Internal evidence.** The paper says further investigation is needed.

**Literature.** No source opened assigns gaps to sheets.

**Alternatives.** Either sheet could host either gap.

**Standard practice.** Momentum-resolved gap measurement (P-7).

**Strongest reading.** A speculation, stated as such.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion
- **Would settle it:** ARPES below 1 K or quasiparticle interference.
- **Summary:** Labelled speculation; rests on DOS weight and a two-dimensionality that the calculation does not show.

### E-10: Anisotropic small gap, minimum 0.2 meV

**Claim (verbatim).** "A broad distribution of ∆S gap values from PCS may suggest an anisotropic SC gap with a minimum value of 0.2 meV for the 3D η band in PdTe" (Discussion)

**Internal evidence.** Deposited “smaller gap distribution” spectra give single-gap values of 0.21–0.40 meV, so a spread exists; see C-03 on its uncertainty. The minimum of sampled values is not a measured gap minimum.

**Literature.** Not applicable.

**Alternatives.** Local Tc, degeneracy.

**Standard practice.** Directional data (P-7).

**Strongest reading.** Contacts give small-gap values from about 0.2 to 0.4 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion; C-011
- **Would settle it:** Oriented-contact study.
- **Summary:** The spread is not separated from fit uncertainty or contact variation.

### E-11: Data availability

**Claim (verbatim).** "The data that support the ﬁndings of this article are openly available [37]." (Data availability)

**Internal evidence.** The deposit [C-011] holds resistance, heat capacity, spectra, band files and XRD. Missing: Γ, Z and fit code; the histogram values; temperature series for #6, #8, #9. Heat-capacity values are about 5–13% below Fig. 1(b).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Data and analysis behind the main results (P-13).

**Strongest reading.** Most raw spectra are available.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011
- **Would settle it:** Add the missing files.
- **Summary:** A substantial raw deposit exists, but not the fit parameters, histogram table or several temperature series, and plotted heat capacity differs from it.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
