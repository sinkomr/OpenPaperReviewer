# Group C: Hybridization

### C-01: maxima at +110 and −70 mV

**Check.** Fig. 4a shows these maxima. The valley curve also has a smaller maximum near −60 mV and the hill curve a shoulder near +40 mV (±20 mV), which the text does not mention. Number of spectra is not given (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated main maxima are in Fig. 4a.

### C-02: DFT LDOS agrees well with experiment

**Claim (verbatim).** "The calculated local density of states (LDOS) projected onto N(valley) and N(hill) (see Figure 1a) is shown in Figure 4b and agrees well with experiment" (§2.3, p. 4)

**Internal evidence.** Near-EF maxima: hill −150 meV (DFT) against −70 mV; valley about +100 meV against +110 mV. The largest valley DFT peak, near +400 meV, appears in the data as a weak shoulder near +500 mV. The DFT hill curve has almost no weight above +300 meV, while the measured hill conductance rises there.

**Literature.** Tersoff–Hamann simulation of the vacuum signal is the practice in comparable work [C-002].

**Alternatives.** Agreement of one maximum per curve within 0.1 eV can occur by chance in a metal system with several states near EF; the clean-substrate and vacuum contributions are not computed or measured.

**Standard practice.** LDOS at a tip height above the layer, not only N-projected (P-15).

**Strongest reading.** The ordering of the two near-EF maxima (hill below, valley above EF) agrees; line shapes and relative intensities do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Vacuum LDOS at STM height over hill and valley, compared over −1 to +1 eV.
- **Summary:** Peak ordering agrees; the rest of the line shape does not.

### C-03: antibonding Pt d–N pz state resolved near EF

**Claim (verbatim).** "An antibonding Pt d–N pz hybrid state is resolved near the Fermi level (EF )" (Abstract)

**Internal evidence.** Site-dependent dI/dV features near EF (Fig. 4a) and N-projected DFT LDOS with maxima nearby (Fig. 4b). Pt d character and antibonding character are not shown (no Pt projection, bond-order analysis or charge-density plot). The normalized spectra of Fig. 3a, on the same kind of sites, show no comparably clear peaks near EF; the normalization and set points differ, so this does not by itself refute them.

**Literature.** Ref. 39 [C-004] is cited for the underlying DFT and ARPES. It could not be opened.

**Alternatives.** (a) Pt surface or near-surface states seen through h-BN, which has a ~6 eV gap, so the tunneling current near EF is carried largely by substrate states; their energies can vary with the moiré without any N pz character being sensed. (b) Effects of different tip height at one set point on a corrugated surface. (c) A tip-state feature. No clean-Pt or missing-row spectrum in the −1 to +1 V window is shown; (c) is reduced by the stated reproduction with several tips.

**Standard practice.** Substrate reference in the same window, spatial maps at +110 and −70 mV showing where the weight sits (on N sites or along Pt rows), and a computed vacuum LDOS with orbital decomposition (P-4, P-14, P-15).

**Strongest reading.** Features near EF differ between hill and valley; DFT offers N–Pt hybridization as a consistent explanation. The assignment is not established by the measurements shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 4
- **Would settle it:** dI/dV maps at the two energies with atomic contrast, clean-Pt and missing-row spectra in the same window, and Pt-d/N-pz resolved vacuum LDOS.
- **Summary:** Site-dependent features are shown; their hybrid-state identity rests on the DFT comparison alone.

### C-04: state pushed above EF at strongly coupled sites

**Claim (verbatim).** "and is pushed above EF at strongly coupled sites" (Abstract)

**Internal evidence.** The main maximum is at +110 mV on valleys and −70 mV on hills. Both curves carry a second feature near the other energy (C-01), so the data can also be read as two levels near −60 and +40 to +110 mV whose relative weight changes, not one level moving. The shaded "occupation" area starts at −1 V and includes other states. In DFT the valley has substantial weight on both sides of EF and a second larger peak above.

**Literature.** Depends on ref. 39 for the assignment; not opened.

**Alternatives.** Weight transfer between two nearly fixed features; matrix-element or height effects.

**Standard practice.** Spectra along a hill–valley line in the −1 to +1 V window to follow the peak (P-5). Such a line is shown for the wide window (Fig. 3b) but not for this one.

**Strongest reading.** The dominant near-EF weight is above EF on valleys and below on hills.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** A dense spectroscopic line cut across the moiré showing whether the peak moves continuously through EF.
- **Summary:** Dominant weight changes side; a continuous shift of one state is not shown.

### C-05: partial charge transfer and local bond formation

**Claim (verbatim).** "indicating partial charge transfer and local bond formation." (Abstract)

**Internal evidence.** Charge transfer is not measured; it comes from the Bader result (C-06) and from reading the position of a dI/dV feature. The corrugation and the closer valley distance are consistent with stronger local interaction.

**Literature.** Ref. 39 not opened. Schulz et al. [C-002] find site-dependent hybridization in a weakly bonded h-BN/metal system, so partial hybridization does not by itself establish a bond.

**Alternatives.** Registry-dependent van der Waals and Pauli interaction producing the corrugation with little charge transfer.

**Standard practice.** Charge-density difference or a chemical-sensitive local measurement such as short-range force analysis (P-7).

**Strongest reading.** DFT suggests a small charge transfer and a locally stronger interaction at valleys.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03, C-04
- **Basis:** paper: §2.3
- **Would settle it:** Charge-density-difference maps with per-site values, and a measurement of the site dependence of the short-range force.
- **Summary:** The inference is computational; the experiment does not measure charge or bonding.

### C-06: Bader charge 0.1 e from N to Pt

**Claim (verbatim).** "A Bader analysis [65, 66] shows a moderate partial charge transfer of ≈ 0.1 e from the N towards the Pt" (§2.3, p. 4)

**Internal evidence.** Stated in one sentence. It does not say whether this is per valley N atom, an average, or a cell total, nor the value at hills. For a 10×10 cell these differ by up to two orders of magnitude.

**Literature.** Refs. 65, 66 are the method.

**Alternatives.** Bader partitioning at a weakly bonded interface can give small values sensitive to grid; no convergence is given.

**Standard practice.** A table of charges by site.

**Strongest reading.** A small computed transfer of unstated normalization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3, §4
- **Would settle it:** Per-atom Bader charges for hill and valley N, B and first-layer Pt.
- **Summary:** The number cannot be interpreted without its normalization.

### C-07: the hybrid state upshifts in both regions

**Claim (verbatim).** "the antibonding hybrid state consistently exhibits an upshift in both valleys and hills." (§2.3, p. 5)

**Internal evidence.** An upshift needs a reference energy. None is measured or computed: the state does not exist without h-BN.

**Literature.** None.

**Alternatives.** The "upshift" refers to the bonding–antibonding splitting of Fig. 4c, which is a schematic.

**Standard practice.** State the reference level.

**Strongest reading.** In a two-level picture the antibonding level lies above its parent levels; this is not an observation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3, Fig. 4c
- **Would settle it:** A stated reference energy and a computed or measured shift from it.
- **Summary:** No reference energy is given for the upshift.

### C-08: state localized on N (cited)

**Claim (verbatim).** "the antibonding hybrid state is strongly localized to the N atoms [39]" (§2.3, p. 5)

**Internal evidence.** Not shown in this paper.

**Literature.** Ref. 39 [C-004] could not be opened (publisher refused automated access; no open copy found).

**Alternatives.** Not applicable.

**Standard practice.** A real-space plot of the state.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004 not accessible
- **Would settle it:** The text of ref. 39, or a charge-density plot.
- **Summary:** The cited source was not accessible.

### C-09: everything governed by N–Pt coincidence

**Claim (verbatim).** "not only the geometric corrugation, but in further consequence the position of the surface and interface resonances, the work function and the charge transfer between h-BN and Pt is ultimately governed by the presence or absence of the N-Pt coincidence." (Conclusion, p. 7)

**Internal evidence.** One computed structure in which registry, height and LDOS vary together. No calculation or measurement separates registry from height (for example a rigid layer at varied height or registry), and the experiment does not determine the registry.

**Literature.** Registry-dependent interaction is established for h-BN/Ir(111) [C-002], which makes the picture plausible.

**Alternatives.** B–Pt registry, local Pt relaxation next to missing rows, or height alone.

**Standard practice.** Decomposition by model calculations (P-5).

**Strongest reading.** N–Pt registry correlates with corrugation and computed LDOS in the model structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a, 4b, §3
- **Would settle it:** DFT with registry and height varied independently.
- **Summary:** A correlation in one model structure is stated as the governing cause.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
