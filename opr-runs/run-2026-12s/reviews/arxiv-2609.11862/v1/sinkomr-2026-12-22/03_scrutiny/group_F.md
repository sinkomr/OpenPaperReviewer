# Group F: Ni substitution energetics

### F-01: Ni site preference

**Claim (verbatim).** “Ni preferentially fills the Fe(1) site, with substitution on the Fe(2) site only 3 meV/f.u. higher in energy. In contrast, substitution at the Fe(3) site is disfavored and incurs an energy penalty of 62 meV/f.u.” (Sec. VI, p. 9)

**Internal evidence.** Methods: unrelaxed, no SOC, one Ni per primitive cell. Convergence quoted as 1 meV/f.u.; relaxation energies are typically larger than 3 meV.

**Literature.** [44] finds Co on Fe1 favoured over Fe2 by 175 meV/Co and Fe2 over Fe3 by 140 meV/Co [C-002]: same order, very different magnitudes.

**Alternatives.** Relaxation could reverse Fe(1) and Fe(2).

**Standard practice.** Relaxed configurations (P-12).

**Strongest reading.** Ni on Fe(3) is higher in energy than on Fe(1) or Fe(2) in unrelaxed cells.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Sec. VIII; C-002
- **Would settle it:** Relaxed energies for the three sites.
- **Summary:** Fe(3) is disfavoured, but a 3 meV difference from unrelaxed cells does not rank Fe(1) against Fe(2); [44] finds a much larger Fe(1) preference for Co.

### F-02: Moment insensitive to Ni on Fe(1)/(2)

**Claim (verbatim).** “Ni substitution at the energetically favored Fe(1) or Fe(2) sites does not substantially alter the net magnetic moment across the entire unit cell.” (Sec. VI, p. 9, Fig. 7)

**Internal evidence.** Against collinear 8.83 µB: Ni(1) 8.90, Ni(2) 8.18, Ni(3) 7.21. The text says Ni(3) reduces by 1.55 µB; the figure gives 8.83 − 7.21 = 1.62.

**Literature.** None.

**Alternatives.** Higher Ni contents and relaxation untested.

**Standard practice.** Several Ni contents (P-12).

**Strongest reading.** One Ni on Fe(1) leaves the moment unchanged; on Fe(2) lowers it by 7%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Relaxed multi-Ni supercells.
- **Summary:** True for Fe(1) (+0.07 µB); Fe(2) lowers it by 0.65 µB, about 7%.

### F-03: Clustering explains the domains

**Claim (verbatim).** “The observed structural preference to cluster Ni atoms near one another provides a natural explanation for the formation of Ni-rich and Fe-rich domains observed experimentally.” (Sec. VI, p. 10)

**Internal evidence.** Fig. S20 (bilayer, eV): at 30%, 3a(U)+1a(L)+1b(U) = 6.944 lies below the single-layer 3a(U)+2a(U)+3b(U) = 6.947. The supplement says the lowest configurations at 20% and 30% confine Ni to one layer; its own table does not for 30% (the two are degenerate, 1.5 meV/f.u.). The +140 meV quoted is measured against 6.947. Near-neighbour arrangement within a bilayer cell is not lateral separation into ~100 nm domains.

**Literature.** None.

**Alternatives.** Kinetics during vapour transport; miscibility gap from volume mismatch.

**Standard practice.** Cluster expansion or SQS against clustered cells, relaxed, with entropy (P-12).

**Strongest reading.** At 20%, one same-layer arrangement is 84 meV/f.u. below another sampled arrangement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S20; paper: Fig. 8a; paper: supplement Sec. 5
- **Would settle it:** Relaxed formation energies of many configurations, with a free-energy construction at growth temperature.
- **Summary:** Three unrelaxed bilayer configurations per composition cannot establish clustering, and at 30% the supplement's lowest entry has Ni in both layers.

### F-04: Energetic drive for precipitation

**Claim (verbatim).** “The large energy cost associated with homogeneous nickel substitution is found to favor the spontaneous precipitation of the crystallographically and electronically "clean" high-TC phase.” (Abstract)

**Internal evidence.** No calculation of homogeneous alloy against Fe6GeTe2 plus a Ni-rich phase. Cells are fixed to the Fe5GeTe2 structure. Rough scale (calculation, assumption: ideal mixing of Fe and Ni on 5.38 sites at about 1000 K, a growth temperature not stated in the paper): T·S = 5.38 × 0.653 kB × 1000 K ≈ 0.30 eV/f.u., larger than the 0.08–0.14 eV/f.u. differences quoted.

**Literature.** None.

**Alternatives.** Phase separation during cooling or growth kinetics.

**Standard practice.** Convex-hull or free-energy construction (P-12).

**Strongest reading.** Some Ni arrangements are lower in energy than others, and Fe(3) substitution is costly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8a, S20; paper: Sec. VIII
- **Would settle it:** DFT convex hull for the two-phase mixture against special quasirandom structures, plus entropy at the growth temperature.
- **Summary:** Differences between a few Ni arrangements are not the cost of a homogeneous alloy versus two phases; no phase-equilibrium energy or entropy is computed.

### F-05: Coincidence with the 36% onset

**Claim (verbatim).** “Remarkably, experimentally observed phase separation occurs just before this point at 36% Ni.” (Sec. VI, p. 10)

**Internal evidence.** The computed preference appears at 20% and 30%; no calculation near 36–38% is shown. The 37.7% figure is the count for two Ni per cell.

**Literature.** [48] Fig. 4: single phase (Fe-rich) below about 0.3, separation from 0.36 [C-001].

**Alternatives.** Entropy shifts the onset to higher x; not computed.

**Standard practice.** Temperature-dependent phase boundary.

**Strongest reading.** Separation is observed near the composition where Ni would reach two atoms per cell; the paper calls this a 'coincidence' that 'suggests' a tipping point. The energetic gap itself is rated under F-04.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; C-001
- **Would settle it:** Computed phase boundary versus x.
- **Summary:** The calculations favour the clustered arrangements already at 20% and 30%, where [48] reports a single phase, so they do not pick out 36–38%.

### F-06: Ni5GeTe2 is nonmagnetic

**Check.** Supplement Sec. 5 describes relaxing a trigonal Ni5GeTe2; Methods says tetragonal. The label is inconsistent; the nonmagnetic result was not rerun. The same section's relaxed Ni cell is slightly larger than Fe5GeTe2 (a 3.950 against 3.911 Å), unlike the smaller experimental c of the Ni-rich domain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: supplement Sec. 5
- **Summary:** Plausible computed result; the structure is called tetragonal here and trigonal in the supplement.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
