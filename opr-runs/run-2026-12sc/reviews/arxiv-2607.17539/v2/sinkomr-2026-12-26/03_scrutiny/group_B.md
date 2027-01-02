# Phase 3: Group B: Electronic structure

### B-01: Fermi surface at low x

**Check.** Fig. 2a,b show one weak pocket and Fig. 2c none; Fig. 2g,h show the pocket in separately contrasted inset boxes above a valence band. All three are at 30 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c
- **Summary:** The maps show what is described.

### B-02: Two features at high x

**Check.** The lobes are visible in d-f. They already appear at x = 0.6, which the paper's calculation places on the trivial side (Fig. 2p), so the two lobes by themselves do not mark the topological phase (see B-06, B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f
- **Summary:** Two lobes split along ky are visible and spread slightly from x = 0.6 to 1.

### B-03: Calculated gap closure

**Claim (verbatim).** "reveal a continuous decrease in the gap size Δgap with increasing x and predict gap closure at a critical composition of xc ≈ 0.72 (Fig. 1h)." (pp. 6-7, Fig. 1h)

**Internal evidence.** Methods (p. 19): PBE gives xc ≈ 0.2; HSE06 overestimates the measured gap; HSE03 is chosen because it agrees best, and SOC is then rescaled to reproduce it. So xc runs from about 0.2 to above 0.72 with the functional. The HSE03-based gap is 0.16 eV at x = 0.2 against 0.12 eV measured (Fig. 2h), 33 % high.

**Literature.** Crystal ARPES places the transition near 0.25 [C-006] to between 0.2 and 0.4 [C-005].

**Alternatives.** The high xc may reflect the functional choice and a temperature dependence of IV-VI gaps (shown for the selenide alloy [C-007]) as much as the films.

**Standard practice.** A range for xc across functionals would be expected (P-2).

**Strongest reading.** One choice of method, checked against two measured gaps, gives xc ≈ 0.72; the uncertainty on xc is large and not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 19; Figs. 1h, 2g,h
- **Would settle it:** Gap measurements at x = 0.4 to 1 (two-photon or surface-doped ARPES) at one temperature.
- **Summary:** The number follows from a chosen functional; the paper itself reports xc ≈ 0.2 with PBE.

### B-04: Strain explains xc

**Claim (verbatim).** "This xc value exceeds that reported for Pb1-xSnxTe single crystals15,16, likely due to interfacial strain induced by epitaxial growth" (p. 7)

**Internal evidence.** Fig. 1h gives c = 6.458 Å (x = 0) and 6.321 Å (x = 1), ±0.02 Å, against bulk 6.46 and 6.327 Å [C-005]. The discussion of strain is in the unsupplied SI.

**Literature.** Crystal transitions: xc ≈ 0.25 [C-006].

**Alternatives.** Functional choice (PBE gives 0.2), measurement temperature, or a real small strain below about 0.3 % (0.02/6.4).

**Standard practice.** Strain is normally shown by in-plane and out-of-plane lattice constants (P-14).

**Strongest reading.** The calculated xc is higher than crystal values; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h; C-005
- **Would settle it:** Reciprocal-space maps giving the in-plane lattice constant of the 24-UC films.
- **Summary:** The measured out-of-plane lattice constants equal bulk values within error, so no strain is shown.

### B-05: Calculations reproduce experiment

**Claim (verbatim).** "The experimentally observed evolution is well reproduced by our first-principles calculations (Figs. 2m-p and S6)" (p. 6)

**Internal evidence.** Fig. 2g-j and m-p show similar valence cones and a shrinking gap. Gaps: 0.23/0.23 eV at x = 0, 0.12 measured against 0.16 calculated at x = 0.2; no measured gap for x ≥ 0.4.

**Literature.** None needed.

**Alternatives.** HSE03 was selected because it fits these data, so agreement at x = 0 is not an independent test.

**Standard practice.** A statement of which quantities were fitted (P-6).

**Strongest reading.** Qualitative agreement, with a measured gap at two compositions only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g,h,m,n
- **Would settle it:** Measured unoccupied states at x ≥ 0.4.
- **Summary:** Valence dispersions and gap trend agree qualitatively; agreement was partly built in by the choice of functional.

### B-06: Surface states resolved

**Claim (verbatim).** "Distinct linearly dispersing states emerge within the inverted bulk gap, as marked by the black arrows in Fig. 2k,l." (p. 7, Fig. 2k,l)

**Internal evidence.** In Fig. 2k,l (300 K, chosen to reach states above EF, p. 14) the arrows point at weak, featureless intensity just above EF at the top of the broad valence cone. No distinct linear branch, crossing or Dirac point is visible there, and no momentum or energy distribution curves are shown in the main text (Fig. S7 was not supplied). Fig. 2j (x = 0.6, calculated trivial) looks much the same above EF. The text says the states agree with the calculation (Fig. 2q,r), but agreement cannot be tested on a feature that is not resolved.

**Literature.** In crystals the (001) Dirac cones were resolved as dispersions at 30 K with He Iα [C-006].

**Alternatives.** Thermally populated bulk valence or conduction states; resolution and 300 K broadening; kz-smeared bulk bands.

**Standard practice.** A surface state is normally shown with MDC/EDC fits, photon-energy dependence or a clearly separated dispersion (P-12).

**Strongest reading.** There is spectral weight above EF in the x ≥ 0.6 films that is compatible with, but does not show, surface states. The abstract's statement is judged at B-09; this body claim is evidence for it and is not itself marked headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j-l; C-006
- **Would settle it:** Resolved dispersions with MDC fits, at low temperature with electron doping or by two-photon photoemission, at x = 0.8 and 1.
- **Summary:** No separate linear branch is resolved at the arrows; the panels look like the x = 0.6 data.

### B-07: Calculated Dirac-point energies

**Check.** The values match the labels in Fig. 2q,r. They are calculated, not observed: at 300 K the Fermi occupation is about 1.4 % at +0.11 eV and 0.3 % at +0.15 eV (f = 1/(exp(E/kT)+1), kT = 25.9 meV), so the Dirac points are essentially out of reach of these spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2q,r
- **Summary:** Reported as a calculation and shown in the figure.

### B-08: Direct evidence for the transition

**Claim (verbatim).** "The emergence of these Dirac SSs, together with the observed evolution of the bulk gap and band inversion, provides direct evidence for a topological phase transition in the Pb1-xSnxTe/FeTe bilayers." (p. 7)

**Internal evidence.** The measured gap is given at x = 0 and 0.2 only; at x ≥ 0.4 the conduction band is above EF and unobserved. Band inversion appears only in the calculation. Spectra at x ≤ 0.4 are at 30 K, those at x ≥ 0.6 at 300 K (p. 14).

**Literature.** The TCI phase of SnTe and Sn-rich Pb1-xSnxTe is established [C-004, C-005, C-006], so a transition in these films is likely. IV-VI topology can change with temperature (shown for the selenide alloy [C-007]).

**Alternatives.** The change in the spectra between x = 0.4 and 0.6 coincides with the change of measurement temperature, which the paper made to reach states above EF (p. 14).

**Standard practice.** A composition series at one temperature (P-11).

**Strongest reading.** The spectra are consistent with the known transition; they do not independently establish it in these films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2, p. 14; C-007
- **Would settle it:** All compositions at one temperature with the inverted gap or surface state resolved.
- **Summary:** Neither band inversion nor a resolved surface state is observed, so this is not direct evidence.

### B-09: ARPES tracks trivial to TCI

**Claim (verbatim).** "use angle-resolved photoemission spectroscopy to track the evolution of the Pb1-xSnxTe layer from a trivial insulator to a topological crystalline insulator hosting multiple Dirac surface states." (Abstract)

**Internal evidence.** Fig. 2 shows a clear change from a gapped PbTe-like spectrum with an electron pocket to a two-lobed, hole-like Fermi surface at x ≥ 0.6. The Dirac states themselves are not resolved (B-06).

**Literature.** PbTe is trivial and SnTe a TCI [C-004]; crystals cross near x = 0.25 to 0.4 [C-005, C-006].

**Alternatives.** The two lobes also appear at x = 0.6, calculated trivial, so they are not diagnostic.

**Standard practice.** See P-11, P-12.

**Strongest reading.** ARPES tracks the composition evolution of the near-surface bands; the end phases are those known for PbTe and SnTe, and Sn-rich films are expected to be TCIs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005; C-006
- **Would settle it:** Resolved Dirac dispersion at x = 0.8 and 1.
- **Summary:** ARPES follows the spectral evolution; the TCI identification and Dirac states rest on literature and calculation.

### B-10: Surface states preserved for x ≥ 0.8

**Claim (verbatim).** "demonstrate that the TCI Dirac SSs remain well preserved in these bilayers with x ≥ 0.8." (p. 7)

**Internal evidence.** Rests on the same panels as B-06; 'well preserved' also implies a comparison with a reference film without FeTe, which is not shown.

**Literature.** Expected from the established TCI phase [C-004].

**Alternatives.** As in B-06.

**Standard practice.** P-12; a bare Pb1-xSnxTe reference would be the control (P-3).

**Strongest reading.** Surface states are expected theoretically; the data do not show them clearly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2k,l
- **Would settle it:** As B-06, with a bare-film reference.
- **Summary:** The surface states are not resolved, so their preservation is not shown.

### B-11: Mirror planes and Dirac cones

**Claim (verbatim).** "The Pb1-xSnxTe(001) surface belongs to the C4v point group, in which four mirror planes intersect at Γ̅ and protect the surface Dirac cones" (p. 19)

**Internal evidence.** C4v does contain four mirrors.

**Literature.** Hsieh et al. attribute protection to the {110} mirror planes, which carry the mirror Chern number [C-004].

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** The two {110} mirrors protect the cones; the other two do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 19; C-004
- **Would settle it:** Wording change.
- **Summary:** Only the two {110}-type mirrors protect the (001) Dirac cones in rock-salt TCIs.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
