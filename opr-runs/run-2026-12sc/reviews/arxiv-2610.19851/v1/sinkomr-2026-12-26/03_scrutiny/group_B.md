# Group B: spectra and dips

### B-01: maxima and zero-bias minimum

**Claim (verbatim).** "The spectra systematically showed symmetric conductance maxima and a zero-bias minimum, as is typical of fully gapped superconductors" (Abstract)

**Internal evidence.** At the lowest temperature PC1 to PC4 all show symmetric double maxima (PC1 weakly) and a zero-bias dip (Fig. 2). Left–right asymmetry of the digitized PC2 curve below 2.5 mV is about 0.0014 rms in normalized units.

**Literature.** Standard BTK behaviour for low to moderate Z.

**Alternatives.** Maxima set by the dips rather than the gap (the paper says so for PC3). A double peak is also produced by anisotropic nodal gaps (Fig. 8, green and red), so "typical of fully gapped" is not a test of full gapping (see D-02).

**Standard practice.** Four contacts shown; the total measured is not stated (P-14).

**Strongest reading.** The four contacts shown have this shape.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All four displayed contacts show the stated shape; it does not by itself establish a full gap.

### B-02: dip position against resistance

**Check.** Read from Figs. 2 and 4: minima at about 9, 7, 4 and 3 mV for RN = 43.5, 16.4, 13.8 and 2.0 Ω. The order is monotonic as stated. It is not proportional: Vdip/RN ≈ 0.2, 0.4, 0.3 and 1.4 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dip voltage rises monotonically with contact resistance across the four contacts.

### B-03: dips from a resistive transition of the contact

**Claim (verbatim).** "dips at finite voltage Vdip due to the local transition of the contact region to the resistive state." (Abstract)

**Internal evidence.** The dips move to lower bias and weaken on warming, and Eq. 3 added to BTK reproduces the raw PC2 spectra including dips (Fig. 6) with a smooth Ic(T) (Fig. 7b). That fit has four extra parameters per temperature (Ic, n, A/B and B), so it shows sufficiency. The text says the minima occur "at a specific current rather than to a specific voltage"; the dip currents above differ sevenfold, which is compatible only with a fixed current density and contact-dependent size. With a fixed critical current density, a single orifice gives Ic·RN independent of size in the Sharvin limit and ∝ 1/RN in the Maxwell limit (d = ρ/R, Ic ∝ d²), neither of which rises with RN; the explanation on p.5 that the voltage "varies depending on the contact resistance, as observed" needs another ingredient (a self-field limit Ic ∝ d, or parallel microcontacts).

**Literature.** The mechanism is Sheet et al. [39] (not opened) and ref. [21] [C-002], whose authors overlap with this paper's.

**Alternatives.** Proximity effect, Josephson weak links and degraded layer are argued against in the text (p.4–5); the arguments are qualitative.

**Standard practice.** A magnetic-field or contact-pressure series would test the current-driven origin (P-6).

**Strongest reading.** A current-driven series resistance in the contact reproduces the dips and their temperature evolution and is the most plausible of the listed mechanisms.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fit and temperature trend back the standard critical-current explanation; the size-scaling argument is loose.

### B-04: return to the phonon-bottleneck regime above Ic

**Claim (verbatim).** "once the critical current is exceeded, the system simply reverts to the same non-equilibrium phonon bottleneck regime that governs the normal state." (p.5)

**Internal evidence.** High-bias tails merge with the normal-state curve. That shows the conductance above the dips equals the normal-state one. It does not identify the normal-state transport regime.

**Literature.** [28], [29] not opened for the regime's signatures.

**Alternatives.** Diffusive or thermal-assisted normal-state transport gives the same merging.

**Standard practice.** Identification rests on d²I/dV² spectra, not shown (P-12).

**Strongest reading.** Above the dips the contact conducts as in its normal state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5, Fig. 2
- **Would settle it:** d²I/dV² of the normal-state curves.
- **Summary:** Merging tails are shown; the named transport regime is not demonstrated.

### B-05: phonon-mode signature at 6 mV

**Claim (verbatim).** "This reflects a genuine spectroscopic mechanism, i.e. the excitation of the low-energy phonon modes typical of SrPt3P" (p.3)

**Internal evidence.** The text says −d²I/dV² changes slope abruptly at |V| ≃ 6 mV and is constant above, independent of resistance. No second-derivative curve is shown anywhere.

**Literature.** Low-energy (≈5 meV) phonons are predicted by ref. [10] [C-012]; that does not show they appear in these contacts.

**Alternatives.** A smooth change of normal-state curvature of diffusive or thermal origin; features of numerical differentiation.

**Standard practice.** Show the derivative spectra and compare with α²F (P-10).

**Strongest reading.** The normal-state conductance is linear above about 6 mV (visible only qualitatively).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3; no d²I/dV² figure
- **Would settle it:** d²I/dV² for several contacts beside the calculated phonon spectrum.
- **Summary:** The evidence cited for the phonon feature is not shown.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
