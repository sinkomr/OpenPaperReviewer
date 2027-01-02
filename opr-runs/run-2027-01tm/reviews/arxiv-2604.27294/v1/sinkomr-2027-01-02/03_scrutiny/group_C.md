# Phase 3: Group C, Assignment of the two components

### C-01: other contributions can be ignored

**Claim (verbatim).** "All other contributions towards THz emission can be safely ignored when pumped with circularly polarized light" (p. 4)

**Internal evidence.** SI S3 argues that L2 cos 4α + D cancels at α = 45° and L1 sin 4α vanishes there. Fig. S2 does not state the incidence angle, the detected component or the bias. The cancellation is a property of a fit to a signed peak-to-peak value; terms independent of helicity need not stay cancelled when the gate changes them.

**Literature.** [20] [C-003] reports that gate bias changes the emission under linear pumping by about 30%, attributed there to a photothermal current. Its fitted D percentage also rises with voltage, which [20] ascribes to the fall of C. Lu et al. [C-005] attribute THz emission from Cd3As2 to photothermoelectric currents.

**Alternatives.** Gate-dependent thermal currents; photocarrier and field-assisted currents that are helicity odd and therefore not removed by the fit.

**Standard practice.** The wave-plate fit repeated at each voltage for each component (P-12). (Checklist P-4, P-11, P-12.)

**Strongest reading.** At 0 V, and for the geometry of Fig. S2, L2 and D nearly cancel at circular pumping.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, SI S3; C-003; C-005
- **Would settle it:** Fits of E_Y and E_XZ against wave-plate angle at several gate voltages at 10° incidence.
- **Summary:** The gate dependence of the other terms is not examined, and [20] reports one.

### C-02: helicity term twice the other

**Claim (verbatim).** "the helicity dependent term is about twice the helicity independent term and is of negative value" (SI S3, p. 19)

**Internal evidence.** Fig. S2b: |C| = 1, L2 ≈ 0.56, D ≈ 0.555. |C| is 1.8 times either L2 or D, but only 0.9 times L2 + D, both of which the text calls helicity independent.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Name the term compared. (Checklist P-7.)

**Strongest reading.** |C| is about 1.8 times D alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Would settle it:** A statement of which term is meant.
- **Summary:** True for D alone, not for all helicity-independent terms.

### C-03: shift-current term negligible

**Claim (verbatim).** "at normal incident angle, their contribution towards THz emission is negligible as shown in Figure S2(b)" (SI S3, p. 19)

**Internal evidence.** Fig. S2b shows L1 ≈ −0.30 of |C|, larger than half of L2 or D. It does vanish at α = 45° because sin 4α = 0, which is all the later argument needs.

**Literature.** None.

**Alternatives.** Oblique incidence for Fig. S2 would allow a finite L1; the angle is not stated.

**Standard practice.** Nothing further needed. (Checklist P-7.)

**Strongest reading.** L1 drops out at circular pumping by symmetry of the fit, but is not small.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Would settle it:** State the incidence angle of Fig. S2.
- **Summary:** The cited panel shows a sizeable L1.

### C-04: E_Y measures Berry-curvature anomalous Hall current

**Claim (verbatim).** "making the measured THz emission a direct, isolated probe of the Berry curvature geometry" (p. 4; Abstract ("Berry curvature driven"))

**Internal evidence.** The evidence is a helicity-odd transverse signal (Fig. S2) that is nearly independent of the sign of the incidence angle (Fig. S3b). Neither isolates the intrinsic curvature term from other helicity-odd currents. Eq. (1) is given as a proportionality with an undefined final state f′, and the assertion that the curvature term exceeds the metric term rests on no estimate.

**Literature.** Murotani et al. [C-002] find that field-assisted photocurrent, not Floquet–Weyl curvature, dominates the THz-probe Hall response of Cd3As2 under 9 µm interband driving; that regime differs from this one. Cheng et al. [C-004] see a helicity-odd transverse component from photon drag in PtSe2, but it reverses with incidence angle, unlike Fig. S3b, so drag is not the main source of E_Y here. [20] [C-003] reports gate modulation under linear pumping, where no Floquet state exists, and that result is not mentioned here.

**Alternatives.** Photocarrier anomalous velocity; injection current assisted by built-in or surface fields; gate-dependent screening, scattering or thermal transport. The constancy of E_XZ argues against a common change in outcoupling but does not select among the others.

**Standard practice.** Fluence, photon-energy and azimuth dependence under bias (P-12, P-13). (Checklist P-4, P-12, P-13.)

**Strongest reading.** A transverse, helicity-dependent emission component from this film changes with gate voltage.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4, Figs. S2, S3b; C-002; C-003; C-004
- **Would settle it:** E_Y against fluence, pump photon energy and wave-plate angle at several voltages.
- **Summary:** Gate-dependent helicity-odd signal is not shown to be a Berry-curvature or Floquet current.

### C-05: E_XZ is circular photon drag

**Claim (verbatim).** "The second contribution is the circular photon drag effect24,25,30, which arises from the transfer of photon crystal (linear) momentum to the photoexcited carriers." (p. 5; SI S4)

**Internal evidence.** E_XZ nearly vanishes at normal incidence and inverts between +20° and −20° (Fig. S3a), as expected for a current odd in in-plane momentum. Its dependence on pump helicity, which "circular" requires, is not shown. SI S4 calls the effect angular-momentum transfer, while p. 5 calls it linear momentum.

**Literature.** Cheng et al. [C-004] find E_XZ in PtSe2 insensitive to circular helicity while E_Y flips. [20] [C-003] shows E_X changing between the two circular pumps in a Cd3As2 film.

**Alternatives.** Linear photon drag, and p-polarised surface or photo-Dember currents, also give E_XZ at oblique incidence; the first two reverse with angle.

**Standard practice.** E_XZ for both helicities (P-11). (Checklist P-11.)

**Strongest reading.** E_XZ is an oblique-incidence current odd in angle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S3a, S4; C-004
- **Would settle it:** E_XZ for left, right and linear pumping at 10°.
- **Summary:** Momentum-odd behaviour shown; helicity dependence not shown here.

### C-06: transverse direction independent of incidence angle

**Claim (verbatim).** "the direction of the transverse component, which is a resultant of Floquet band engineering, is independent of the incident angle" (SI S4, p. 22)

**Internal evidence.** Fig. S3b shows the same polarity at −20°, 0° and +20°, with amplitude varying. The Floquet attribution in the quoted clause is judged at C-04.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-11.)

**Strongest reading.** The polarity of the transverse pulse does not depend on the incidence angle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3b
- **Summary:** Shown directly.

### C-07: angle-dependence data of E_XZ

**Claim (verbatim).** "when illuminated by circularly polarized light at normal incidence, the X polarized component of the emitted THz pulse is almost negligible and it increases as the incident angle is increased" (SI S5, p. 23)

**Internal evidence.** Fig. S4 shows this. The three curves are visibly the same as Fig. 4b of [20] [C-003], where the accompanying text says the two polarisations were recorded on a 130 nm film taken for signal to noise. This paper describes only a 40 nm film and does not say the panel comes from [20].

**Literature.** See [C-003].

**Alternatives.** A 40 nm dataset plotted in [20] under a 130 nm description would also explain the match.

**Standard practice.** State the film and source of each panel (P-8). (Checklist P-8.)

**Strongest reading.** E_XZ grows with incidence angle in a Cd3As2 film; which film is unclear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. S4
- **Would settle it:** The film thickness and provenance of Fig. S4.
- **Summary:** The trend is shown, but the panel appears in [20] as 130 nm film data.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
