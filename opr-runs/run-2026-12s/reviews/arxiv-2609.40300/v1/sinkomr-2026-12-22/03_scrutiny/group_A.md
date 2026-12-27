# Phase 3: Group A, Material, structure and first-principles defects

### A-01: XRD phase

**Check.** Fig. 1b shows four peaks at the reference-card positions and no other visible reflection. XRD identifies the average rock-salt cell; it does not by itself establish the cation disorder or exclude minor phases below its sensitivity, which the sentence does not claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Four reflections match the cubic reference positions; no extra peaks are visible.

### A-02: Formation energies and offset

**Claim (verbatim).** "the formation energies of both Agi and VAg are negative, with Agi lying ~1.1-1.6 eV below VAg" (2.1, p.4, Fig. 1c)

**Internal evidence.** Fig. 1c shows negative values for Ag_i (about -0.75 to -1.75 eV) and values of about 0 to -1 eV for V_Ag. The E_F at which the 1.1-1.6 eV offset holds is not stated, and the 3D projection does not allow it to be read reliably. The chemical potential is described only as that 'imposed by the device'.

**Literature.** In the usual supercell formalism each formation energy depends on the atomic chemical potentials, E_F and a finite-size correction for charged cells [C-014].

**Alternatives.** The offset could move with mu_Ag (it enters V_Ag and Ag_i with opposite signs, so the difference shifts by 2 delta-mu), with charge-state corrections in a 64-atom cell, or with the functional.

**Standard practice.** State mu_Ag, mu_Bi, mu_S and their bounds, functional, gap, correction scheme (P-16). None is in the main text; the SI is missing.

**Severity note.** The settings are said to be in the SI (Sec. 4) and the Fig. 1c caption names a chemical potential; stating them would close this finding. The consequences of the negative values and of the short defect list are rated under A-03 and A-04.

**Strongest reading.** Under the authors' unstated choice of chemical potentials, the three Ag_i sites lie below most V_Ag sites.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-014
- **Would settle it:** Supplementary computational details with the chemical potentials, E_F and corrections.
- **Summary:** Chemical potentials, Fermi level, functional and corrections are not given; the offset cannot be checked.

### A-03: Frenkel disorder favourable

**Claim (verbatim).** "These results suggest that Ag Frenkel disorder is energetically favourable within the film itself, providing an intrinsic reservoir of mobile Agi species without requiring a continuous supply from the Ag electrode" (2.1, p.4)

**Internal evidence.** Derivation: for a Frenkel pair at one E_F, E_f(Ag_i^+) + E_f(V_Ag^-) = [E(D_i)+E(D_v)-2E(bulk)] + corrections; mu_Ag cancels (+1 atom, -1 atom) and E_F cancels (+1, -1 charge). The paper says both formation energies are negative and that the ionized pair lies 0.32-0.63 eV below the neutral pair. A negative sum, in eV, means the supercell lowers its energy by creating interstitial-vacancy pairs, independently of the chemical potential. Equilibrium defect concentration would then not be small.

**Literature.** Formation energies are differences from the pristine bulk supercell, with atom exchange priced by chemical potentials [C-014].

**Alternatives.** (i) The relaxed SQS is not a ground state and interstitial arrangements are lower, which would need a different structural model than the rock salt that Fig. 1b indexes; (ii) an error or inconsistency in reference energies or corrections; (iii) a real, strongly Ag-disordered lattice. The paper tests none.

**Standard practice.** Report the Frenkel-pair energy, check that the reference cell is the lowest-energy one, and give the implied defect concentration (P-16).

**Strongest reading.** The calculation, as reported, finds Ag displacement cheap in this SQS cell. It does not establish a thermodynamic Ag_i reservoir in the film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: 2.1, p.4; C-014
- **Would settle it:** An explicit Frenkel-pair energy with a structural search on the SQS cell (and, experimentally, an Ag-occupancy measurement).
- **Summary:** A negative Frenkel-pair energy would mean the reference cell is unstable; this is neither checked nor discussed.

### A-04: Ag_i most favourable native defect

**Claim (verbatim).** "First-principles calculations identify Ag interstitials as the energetically most favourable native defect" (Abstract; 2.1)

**Internal evidence.** Formation energies are reported only for V_Ag (16 sites) and Ag_i (3 retained cavities). Bi vacancies appear only as migration references; S vacancies and interstitials, Bi interstitials and antisites are not computed or not shown.

**Literature.** A ranking needs the competing defects evaluated with the same chemical potentials and E_F (reviewer's reasoning from the formation-energy expression [C-014]).

**Alternatives.** S vacancies or cation antisites (natural in a cation-disordered lattice) could be lower; nothing shown excludes it.

**Standard practice.** Compute all native point defects before naming the most favourable one (P-16).

**Strongest reading.** In this cell and under the chosen chemical potential, the retained Ag_i sites have lower formation energy than V_Ag.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c; 2.1 p.4
- **Would settle it:** Formation energies of the S, Bi and antisite defects under the same conditions.
- **Summary:** Only Ag vacancies and Ag interstitials have formation energies; other native defects are absent.

### A-05: Charge states

**Check.** Fig. 1c (bottom) shows the three Ag_i lines keeping q=+1 across the gap, with kinks beyond the CBM plane. The values depend on the functional and corrections, which are in the missing SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** The figure shows the Ag_i +1/0 levels above the CBM plane.

### A-06: Experimental assignment of Ag+

**Claim (verbatim).** "consistent with the experimental assignment of Ag+ as the dominant mobile species" (2.1, p.4)

**Internal evidence.** The paper reports no ion-specific measurement (no EDS or ToF-SIMS profile, no inert-electrode control) and the sentence cites nothing.

**Literature.** No cited source is attached to the sentence.

**Alternatives.** Sulfur vacancies or Ag from the top electrode could be the active species.

**Standard practice.** Cite the experiment or show it (P-5).

**Strongest reading.** Ag+ migration is a reasonable hypothesis suggested by the calculation and the Ag electrode.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.1-2.4 (no species-sensitive measurement)
- **Would settle it:** An Ag depth profile before and after SET, or an inert top electrode.
- **Summary:** No measurement here identifies the mobile ion and no source is cited for the assignment.

### A-07: Low Ag barriers

**Claim (verbatim).** "For migration, 33 Ag-related pathways involving both VAg and Agi yielded activation barriers ranging from 0.08 to 0.53 eV (median ~ 0.24 eV)" (Abstract; 2.1, p.4, Fig. 1d)

**Internal evidence.** Fig. 1d: light-blue profiles peak at or below about 0.52 eV; the highlighted path reaches 0.24 eV. Arrhenius estimate, assuming a 1e13 s^-1 attempt rate: rate = 1e13 exp(-0.24/0.02585) = about 9e8 s^-1 at 300 K, fast on the scale of a voltage sweep.

**Literature.** NEB with improved tangent is the standard tool [50]; the reference was checked by record only and nothing in this verdict rests on it.

**Alternatives.** Energies are plotted from each path's minimum and endpoints differ, so forward and backward barriers differ; the convention is not stated.

**Standard practice.** State image convergence and barrier definition (P-3); in SI.

**Strongest reading.** Many Ag hops in this cell have barriers of a few tenths of an eV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** The profiles show Ag barriers up to about 0.5 eV, well below the three Bi paths.

### A-08: Ag sublattice dominates

**Claim (verbatim).** "ionic transport is dominated by the Ag sublattice, while displacement of the Bi-S framework is energetically much less favourable" (2.1, p.4)

**Internal evidence.** V_Bi barriers of 0.75-0.96 eV (read from Fig. 1d: peaks near 0.78, 0.81, 0.96 eV) exceed the Ag ones. No S path is computed, so 'Bi-S framework' is half tested.

**Literature.** No cited work on S migration in AgBiS2 is offered.

**Alternatives.** Sulfur-vacancy hopping could be competitive; not addressed.

**Standard practice.** Compute the anion paths (P-7).

**Strongest reading.** Ag hops are easier than Bi-vacancy hops.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** NEB for sulfur vacancies.
- **Summary:** Only three Bi-vacancy paths are computed; no sulfur migration is shown.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-07
- Registry changes made in this phase: none
