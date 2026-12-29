# Scrutiny, group E: Separation, sandwiches, substrates and edge contacts

### E-01: Dipole effect vanishes beyond 5 Å

**Claim (verbatim).** "The effect of the interface dipole diminishes at distances greater than 5 Å, where WF ≈ eWF, indicating the Schottky limit." (Scaling limits, p. 10; Fig. 6a-c)

**Internal evidence.** At 6 A, eWF - WF is about +0.06 eV (Sb/MoS2), -0.01 eV (Pd/MoS2) and 0.00 eV (Sb/WSe2), read ± 0.02 eV.

**Literature.** Standard.

**Alternatives.** None material.

**Standard practice.** Adequate. Items: P-9.

**Strongest reading.** The dipole step is small beyond 5 A.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a-c
- **Summary:** WF and eWF merge at large separation in all three panels.

### E-02: eWF and SBH freeze at short distance

**Claim (verbatim).** "When the interlayer distance is reduced below the optimal value (dint < dopt - 0.5 Å), eWF and SBH become insensitive to further changes in distance, corresponding to FLP." (Scaling limits, p. 11; Fig. 6a-c)

**Internal evidence.** Fig. 6a (Sb/MoS2, dopt about 3.0 A in the panel): from 2.5 to 1.6 A the eWF rises from about 4.4 to 4.8 eV and the barrier from about 0.2 to 0.7 eV, the steepest change in the panel. Fig. 6c (Sb/WSe2) changes by about 0.1-0.2 eV below 2.8 A. Pd/MoS2 (6b) is flat only from about 1.8 to 2.4 A, around dopt (about 2.15 A); below dopt - 0.5 A it still changes by up to about 0.07 eV.

**Literature.** Not needed.

**Alternatives.** A plateau over part of the range could be read as pinning; it does not persist.

**Standard practice.** Not applicable. Items: P-9.

**Strongest reading.** Pd/MoS2 has a weak dependence between about 1.8 and 2.5 A.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; paper: Fig. 6c
- **Would settle it:** Restate with the metals and range for which a plateau exists.
- **Summary:** Fig. 6a shows the largest changes exactly where the text says there are none.

### E-03: Work function oscillations from quantum-well states

**Claim (verbatim).** "WF exhibits quantum oscillations as the Fermi level crosses the peaks of density of states of quantum well states of quasi 2D electron gas." (Scaling limits, p. 11)

**Internal evidence.** The oscillations in Fig. 6 are against metal-TMD separation at fixed 4-layer metal thickness. Quantum-size oscillations of the work function are a function of film thickness. Why separation should move quantum-well levels is not explained and no density of states is shown.

**Literature.** Refs. [26], [33] concern thin-film thickness effects (titles; not opened).

**Alternatives.** Charge spill-out and changing overlap with the TMD as the separation varies; how WF is evaluated at short separation.

**Standard practice.** Needs level positions against separation. Items: P-9.

**Strongest reading.** WF varies weakly and non-monotonically with separation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-c
- **Would settle it:** Show the quantum-well level positions against separation.
- **Summary:** No evidence links the separation dependence to quantum-well states.

### E-04: Pinning persists in metal-2D-metal structures

**Claim (verbatim).** "the electron SBH value slightly changes from 0.738 (Pd/MoS2) to 0.742 eV (Pd/MoS2/Pd), and from 0.096 (Sb/MoS2) to 0.102 eV (Sb/MoS2/Sb)." (Scaling limits, p. 11; Fig. 6e)

**Internal evidence.** Fig. 6e shows 0.738 and 0.742 eV. The Pd/MoS2 value differs from Table 1 (0.80 eV, cell 4/3) without explanation. The accompanying statement that 'the presence of MIGS doubles, causing the system to approach closer to the Bardeen limit' rests on shifts of 4-6 meV and no MIGS analysis.

**Literature.** Not needed.

**Alternatives.** A second contact leaving the barrier unchanged is expected if each interface dipole is local.

**Standard practice.** Adequate for the barrier values. Items: P-10.

**Strongest reading.** A second metal changes the calculated barrier by less than 10 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Summary:** The barrier values are shown; the MIGS-doubling gloss is not supported.

### E-05: Substrate changes the barrier by less than 5%

**Claim (verbatim).** "The SBHs exhibited a change of less than 5% change across these various substrates." (Scaling limits, p. 11; Fig. 6e)

**Internal evidence.** Against vacuum (0.738 eV): hBN -4.6%, Al2O3 -0.7%, HfO2 +5.4%. Full range 0.704-0.778 eV = 74 meV.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Not applicable. Items: P-10.

**Strongest reading.** Substrates change the barrier by up to 40 meV (5.4%).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6e
- **Would settle it:** Say 'about 5%'.
- **Summary:** HfO2 gives +5.4%.

### E-06: Line-dipole potential falls as 1/z

**Claim (verbatim).** "we obtain the 1D dipole potential, V1D(z) = 2kdλ/z, which inversely decreases with distance from the interline." (Edge contact paragraph, p. 12; Fig. 7a)

**Internal evidence.** Integral of k lambda d z/(x^2+z^2)^(3/2) over x from -inf to inf = 2 k lambda d / z. The stated limits '-π to π' are wrong for x. A finite 1 nm top contact (Fig. 7b) is itself a dipole strip whose far potential also decays, so the infinite-sheet contrast is an idealisation.

**Literature.** Textbook.

**Alternatives.** Screening by the metal and the 2D sheet changes the decay.

**Standard practice.** Adequate as an idealised estimate. Items: P-10.

**Strongest reading.** Correct for an ideal infinite line dipole.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 12
- **Summary:** Derivation recomputes; the integration limits are misprinted.

### E-07: Edge contact suppresses pinning (calculation)

**Claim (verbatim).** "where the 0.8 eV electron Schottky barrier height of the Pd top contact increases to 1.2 eV for the Pd edge contact, corresponding to an eWF of 5.4 eV" (Edge contact paragraph, p. 12; Fig. 7b,c)

**Internal evidence.** The paper concludes from this that pinning 'is indeed suppressed'. Pinning is a slope over metals; one metal gives one barrier. The top/edge difference could come from interface chemistry, edge termination (not stated) or relaxation. The calculation uses QuantumATK LCAO-PBE without a stated dispersion correction, and combines its barrier with the VASP affinity (4.2 eV) to get 5.4 eV; that value is not 'as shown in Figure 1a' for Pd (about 5.3 eV).

**Literature.** Ni-MoS2 edge contacts described as pinning-free are reported in [C-009] (abstract).

The authors' best argument is that eWF (5.4 eV) nearly equals the 4-layer Pd work function (5.3 eV), so the dipole step is gone. But that eWF appears to be the barrier plus the affinity, from a different code than the work function, and is for one metal.

**Alternatives.** Edge bonding can move E_F by 0.4 eV without any change in pinning strength.

**Standard practice.** At least two or three metals in edge geometry (P-9). Items: P-9, P-13.

**Strongest reading.** For Pd, the calculated edge geometry gives a barrier about 0.4 eV larger than the top geometry, near the unpinned value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-009
- **Would settle it:** Edge-contact barriers for metals spanning about 1 eV in work function.
- **Summary:** One metal cannot show suppression of pinning; the Pd shift is consistent with it.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
