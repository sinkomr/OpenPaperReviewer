# Phase 3: Group C, DFT calculations

### C-01: DOS at EF stays constant

**Check.** Fig. 6 shows about 4.5-5 states/eV at EF from 0 to 14 GPa. Evidence: Fig. 6(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows about 4.5-5 states/eV at EF from 0 to 14 GPa.

### C-02: Conduction-band states accumulate, mostly Nb 4d and Ir 5d

**Check.** The Nb 4d and Ir 5d projections rise most near 0.3 eV. Evidence: Fig. 6(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Nb 4d and Ir 5d projections rise most near 0.3 eV.

### C-03: Electron pockets shrink

**Claim (verbatim).** "Simultaneously, the electron bands (red and green contours) decrease, with the green pockets separating into smaller, distinct segments." (Sec. III B, p.7)

**Internal evidence.** Fig. 5(a,b) shows the red and green bands below EF over most of the zone and above EF inside the crescent contours: these contours enclose empty states, so they are hole pockets. The blue and pink bands dip below EF inside their contours and are electron pockets. The caption and text have the two labels exchanged. As for size (NbIrTe4, Fig. 5(c), areas measured by this review from a 900 dpi render): the red contour grows from 0 to 4 GPa, then shrinks, to about a third of its 0 GPa area at 14 GPa; the outer green crescent is somewhat smaller at 14 GPa than at 0 GPa (about 15%), but new green pockets appear at Γ and near Y, so the total green area is larger. The blue and pink pockets shrink strongly and pink vanishes by 6 GPa.

**Literature.** With the labels exchanged back, the cross-section moves toward holes, the direction of the Hall trend in [C-002].

**Alternatives.** A labelling slip in the caption carried into the text.

**Standard practice.** Give pocket volumes or electron and hole densities versus pressure (P-12). (P-6, P-12)

**Strongest reading.** In this plane the electron (blue, pink) pockets shrink, and the hole (red, green) sheets partly shrink, fragment and gain new pockets.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a-c)
- **Would settle it:** Correct the labels and tabulate DFT electron and hole carrier densities against pressure.
- **Summary:** By Fig. 5(a,b) the red and green contours are hole pockets, not electron pockets, and the total green area does not decrease.

### C-04: DFT interband conductivity matches experiment

**Claim (verbatim).** "The theoretical σ1,inter spectra show good agreement with the experimental results and reflect the important pressure-induced changes" (Sec. III B, p.7)

**Internal evidence.** Fig. 7: theory and experiment both rise with energy above 0.8 eV and increase with pressure. Near 0.25 eV theory has a peak of about 3.2-3.8e3 Ω-1cm-1 where experiment is broad at about 1.8-2.3e3; above 1.5 eV theory is higher by 20-50%. No broadening is stated.

**Literature.** Not applicable.

**Alternatives.** Broadening, local-field or self-energy effects could reduce the peak.

**Standard practice.** Report broadening and quantify differences (P-12). (P-12)

**Strongest reading.** DFT reproduces the overall shape and the sign of the pressure change of σ1,inter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** State the broadening and compare pressure differences, theory against experiment, on one axis.
- **Summary:** The overall shape and direction agree; a sharp calculated peak near 0.25 eV is absent from the data.

### C-05: Drude loss from Fermi-surface topology

**Claim (verbatim).** "it is linked to the topological changes of the Fermi surface [Fig. 5(c)], where the fragmentation and shrinking of the pockets imply a reduction in the Fermi velocity or scattering phase space." (Sec. III B, p.7)

**Internal evidence.** No ωp, vF or pocket volume is computed from the DFT. The plasma frequency is set by ∮vF² over the Fermi surface; scattering changes the Drude width, not ωp (the paper's own formula contains no scattering time). The figure also shows pockets being added, not only shrinking, and has the electron and hole labels exchanged (C-03).

**Literature.** Standard Drude-Boltzmann relation; no outside source needed beyond the paper's equation.

**Alternatives.** L1/Drude trade-off in the fit; correlation or temperature effects.

**Standard practice.** Compute the intraband plasma tensor with the same DFT and compare with Figs. 3(c), 4(c) (P-12). (P-12)

**Strongest reading.** The DFT shows that the Fermi surface changes while N(EF) does not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(c); Sec. III A eq. for ωp
- **Would settle it:** DFT intraband plasma frequency versus pressure along the measured polarisation.
- **Summary:** Neither Fermi velocity nor intraband plasma frequency is calculated, and scattering phase space does not enter ωp.

### C-06: Enhanced interband conductivity from conduction-band states

**Claim (verbatim).** "the calculations identify that the enhanced interband conductivity arises from a pressure-induced accumulation of Nb 4d and Ir 5d states in the conduction band, which increases the joint density of states available for low-energy optical transitions." (Sec. V, p.10)

**Internal evidence.** The conduction-band edge moves down and the DOS at 0.2-0.4 eV rises (Fig. 6). Calculated σ1 rises over almost the whole range (Fig. 7(b,d)), not only near that energy, and the joint DOS is not computed.

**Literature.** Not applicable.

**Alternatives.** Matrix-element changes; overall band broadening under compression.

**Standard practice.** Decompose σ1 by transition or show JDOS (P-12). (P-12)

**Strongest reading.** The calculated DOS and interband conductivity both increase with pressure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. 7
- **Would settle it:** Plot JDOS and the orbital-resolved σ1.
- **Summary:** DOS and conductivity both rise; no joint DOS or matrix-element analysis shows that one causes the other.

### C-07: DFT supports an electronic origin

**Claim (verbatim).** "A predominantly electronic origin of the phase transition is supported by the calculated electronic band structure, Fermi surface, and interband optical conductivity as a function of pressure." (Abstract)

**Internal evidence.** Band structure, Fermi surface and σ1 evolve from 0 to 14 GPa (Figs. 5-7). Fermi-surface topology changes are spread over the range (new pocket at Γ by 4 GPa, pink pocket gone by 6 GPa, new pockets near Y between the 6 and 10 GPa panels). The last brackets Pc, but no panel between 6 and 10 GPa is shown and it is not the only change; the DOS and Fig. 7 vary smoothly. The symmetry and spin-orbit treatment are not stated and no competing structure (for example 1T') has its energy compared, so the calculation cannot rule a structural change out.

**Literature.** A Td to 1T' transition near 2 GPa has been reported for NbIrTe4 with supporting DFT [C-003]; another X-ray study sees no new peaks below about 25 GPa [C-005].

**Alternatives.** A structural change outside the assumed symmetry; continuous evolution without a transition.

**Standard practice.** Locate a calculated anomaly near Pc and compare enthalpies of candidate structures (P-12). (P-12)

**Strongest reading.** DFT in the relaxed structures gives pressure-driven electronic changes of the same sign as the interband data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5-7; Sec. II
- **Would settle it:** Enthalpy comparison of Pmn21 against 1T' and other candidates, and denser pressure steps with a Fermi-surface and Weyl-point analysis around 7-8 GPa.
- **Summary:** The calculations show smooth electronic changes within a relaxed structure, and do not single out 7-8 GPa.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
